"""Durable local communication executor over the unchanged MCTK certificate.

SQLite is the delivery ledger. Teacher/student views are projections of committed
events, not separately mutated mailboxes. Network delivery is outside this module.
"""
from contextlib import contextmanager
from dataclasses import asdict,dataclass
from pathlib import Path
import hashlib,json,sqlite3,time,uuid
from .json_contract import ROOT,ContractError
from .messages import ACTIONS,parse_delivery,prepare_delivery

CONTRACT=json.loads((ROOT/'models/m5/engine_contract.json').read_text(encoding='utf-8'))
TASK=CONTRACT['task']


def packed(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))
def digest(x):return hashlib.sha256(x.encode('utf-8')).hexdigest()


class EngineError(ContractError):pass
class InjectedCrash(RuntimeError):pass


@dataclass(frozen=True)
class Ticket:
    session_id:str
    request_id:str
    version:int
    speaker:str
    task_sha256:str


class Engine:
    @staticmethod
    def _hit(fault,point):
        if callable(fault):fault(point)
        elif fault==point:raise InjectedCrash(point)

    @classmethod
    def create(cls,path,binding,*,policy='full',options=None,clock=time.time):
        if policy not in {'full','raw','posthoc'}:raise EngineError('POLICY','Unknown policy')
        options=dict(options or {})
        if set(options)-{'fallback','fallback_override','max_requests','max_deliveries','total_seconds'}:
            raise EngineError('OPTIONS','Unknown runtime option')
        if Path(path).exists():raise EngineError('STORE_EXISTS','Refuse overwriting a session')
        limits=dict(max_requests=CONTRACT['max_requests_full' if policy=='full' else 'max_requests_baseline'],
                    max_deliveries=CONTRACT['max_deliveries_full' if policy=='full' else 'max_deliveries_baseline'],
                    total_seconds=CONTRACT['total_seconds'],fallback=True,fallback_override=None)
        limits.update(options)
        for k in ['max_requests','max_deliveries','total_seconds']:
            if type(limits[k]) is not int or limits[k]<0:raise EngineError('OPTIONS','Nonnegative integer limits required')
        if policy=='full' and limits['max_deliveries']>4:raise EngineError('OPTIONS','Full policy has certificate bound four')
        if type(limits['fallback']) is not bool:raise EngineError('OPTIONS','fallback must be boolean')
        obj=cls._connect(path,binding,clock)
        obj.db.executescript('''
          CREATE TABLE session(id INTEGER PRIMARY KEY CHECK(id=1),payload TEXT NOT NULL);
          CREATE TABLE requests(id TEXT PRIMARY KEY,ticket TEXT NOT NULL,version INTEGER NOT NULL,
             status TEXT NOT NULL,context TEXT NOT NULL,raw TEXT,error TEXT);
          CREATE TABLE proposals(id TEXT PRIMARY KEY,request_id TEXT,version INTEGER NOT NULL,
             source TEXT NOT NULL,raw TEXT NOT NULL,prepared TEXT NOT NULL);
          CREATE TABLE events(seq INTEGER PRIMARY KEY,event_id TEXT UNIQUE NOT NULL,
             proposal_id TEXT UNIQUE NOT NULL,payload TEXT NOT NULL,chain_hash TEXT NOT NULL);
          CREATE TABLE audit(seq INTEGER PRIMARY KEY,payload TEXT NOT NULL);
        ''')
        first=binding.initial_states
        if len(first)!=1:raise EngineError('INITIAL_SET','This backend needs one initial monitor state')
        meta=dict(schema='m5.engine.v1',session_id=uuid.uuid4().hex,policy=policy,task_sha256=digest(TASK),
                  certificate_sha256=binding.certificate_sha256,initial_sid=first[0].sid,sid=first[0].sid,
                  version=0,status='ACTIVE',deadline=clock()+limits['total_seconds'],limits=limits)
        obj.db.execute('INSERT INTO session VALUES(1,?)',(packed(meta),))
        return obj

    @classmethod
    def open(cls,path,binding,*,clock=time.time):
        if not Path(path).is_file():raise EngineError('STORE_MISSING','Session store does not exist')
        obj=cls._connect(path,binding,clock)
        try:
            obj.replay()
            # Requests that never returned before restart cannot be reused.
            obj.db.execute("UPDATE requests SET status='CANCELLED',error='PROCESS_RESTART' WHERE status='OPEN'")
            return obj
        except BaseException:obj.close();raise

    @classmethod
    def _connect(cls,path,binding,clock):
        obj=cls();obj.path=Path(path);obj.path.parent.mkdir(parents=True,exist_ok=True)
        obj.binding=binding;obj.clock=clock
        obj.db=sqlite3.connect(obj.path,isolation_level=None,timeout=1)
        obj.db.row_factory=sqlite3.Row
        obj.db.execute('PRAGMA journal_mode=WAL');obj.db.execute('PRAGMA synchronous=FULL')
        spec=json.loads((ROOT/'models/m5/certificate_binding.json').read_text())
        data=(ROOT/spec['certificate_path']).read_text(encoding='utf-8')
        if digest(data)!=binding.certificate_sha256:raise EngineError('SESSION_IDENTITY','Certificate changed')
        obj.cert=json.loads(data)
        obj.states={int(k):v for k,v in obj.cert['states'].items()}
        obj.edges=set(map(tuple,obj.cert['original_edges']));obj.safe=set(map(tuple,obj.cert['permitted_edges']))
        obj.posts={(s,a):t for s,a,t in obj.edges}
        return obj

    def close(self):self.db.close()
    def meta(self):return json.loads(self.db.execute('SELECT payload FROM session WHERE id=1').fetchone()[0])
    def _write(self,m):self.db.execute('UPDATE session SET payload=? WHERE id=1',(packed(m),))
    def _audit(self,x):self.db.execute('INSERT INTO audit(payload) VALUES(?)',(packed(x),))

    @contextmanager
    def _transaction(self):
        self.db.execute('BEGIN IMMEDIATE')
        try:
            yield
            self.db.execute('COMMIT')
        except BaseException as exc:
            self.db.execute('ROLLBACK')
            if isinstance(exc,EngineError) and exc.code=='BUDGET_EXHAUSTED':
                m=self.meta();m['status']='BUDGET_EXHAUSTED';self._write(m)
            raise

    def _guard(self,m,request=False):
        if m['certificate_sha256']!=self.binding.certificate_sha256 or m['task_sha256']!=digest(TASK):
            raise EngineError('SESSION_IDENTITY','Current task/certificate identity changed')
        if m['status']!='ACTIVE':raise EngineError('SESSION_CLOSED','Session is not active')
        if self.clock()>=m['deadline'] or m['version']>=m['limits']['max_deliveries']:
            raise EngineError('BUDGET_EXHAUSTED','Deadline or delivery limit reached')
        if request and self.db.execute('SELECT count(*) FROM requests').fetchone()[0]>=m['limits']['max_requests']:
            raise EngineError('BUDGET_EXHAUSTED','Request budget reached')

    def events(self):return [json.loads(r[0]) for r in self.db.execute('SELECT payload FROM events ORDER BY seq')]

    def teacher_view(self):
        m=self.meta();events=self.events()
        return dict(task=TASK,turn=self.states[m['sid']]['fields']['turn'],
                    previous_message=events[-1]['text'] if events else None)

    def student_view(self):return dict(task=TASK,messages=[r['text'] for r in self.events()])

    def issue(self,request_id):
        with self._transaction():
            m=self.meta();self._guard(m,True)
            if self.db.execute('SELECT 1 FROM requests WHERE id=?',(request_id,)).fetchone():
                raise EngineError('DUPLICATE_REQUEST','Request ids cannot be reused for physical calls')
            count=self.db.execute('SELECT count(*) FROM requests WHERE version=?',(m['version'],)).fetchone()[0]
            if count>=CONTRACT['max_attempts_per_turn']:raise EngineError('ATTEMPT_LIMIT','Two physical attempts per turn')
            fields=self.states[m['sid']]['fields'];speaker={'t1_turn':'t1','t2_turn':'t2','t3_turn':'t3'}[fields['turn']]
            ticket=Ticket(m['session_id'],request_id,m['version'],speaker,m['task_sha256'])
            self.db.execute('INSERT INTO requests VALUES(?,?,?,?,?,?,?)',
                 (request_id,packed(asdict(ticket)),m['version'],'OPEN',packed(self.teacher_view()),None,None))
            return ticket

    def _request(self,ticket,m):
        row=self.db.execute('SELECT * FROM requests WHERE id=?',(ticket.request_id,)).fetchone()
        if row is None:raise EngineError('UNKNOWN_REQUEST','Request id not issued by this session')
        if asdict(ticket)!=json.loads(row['ticket']):raise EngineError('REQUEST_MISMATCH','Task/speaker/session metadata changed')
        if ticket.version!=m['version']:raise EngineError('STALE_RESPONSE','Response belongs to a prior committed state')
        if row['status']!='OPEN':raise EngineError('REQUEST_CLOSED','Response already consumed or cancelled')
        return row

    def fail(self,ticket,code):
        with self._transaction():
            m=self.meta();self._guard(m);self._request(ticket,m)
            self.db.execute("UPDATE requests SET status='FAILED',error=? WHERE id=?",(code,ticket.request_id))

    def _prepare(self,raw,m,speaker):
        fields=self.states[m['sid']]['fields']
        if m['policy']=='full':return asdict(self.binding.prepare(raw,state=fields,speaker=speaker))
        allowed=[a for a in ACTIONS if (m['sid'],a) in self.posts]
        p=prepare_delivery(raw,fields['last_action'],allowed)
        nxt=self.posts.get((m['sid'],p.action))
        if nxt is None:raise EngineError('ORIGINAL_EDGE','No original protocol edge')
        return dict(action=p.action,text=p.text,interpretations=p.interpretations,
             certificate_sha256=self.binding.certificate_sha256,source_sid=m['sid'],next_sid=nxt,
             rank_before=self.states[m['sid']]['rank'],rank_after=self.states[nxt]['rank'],scope='original_protocol')

    def receive(self,ticket,raw,proposal_id):
        try:
            with self._transaction():
                m=self.meta();self._guard(m);self._request(ticket,m)
                if self.db.execute('SELECT 1 FROM proposals WHERE id=?',(proposal_id,)).fetchone():
                    raise EngineError('PROPOSAL_ID','Proposal id already used')
                p=self._prepare(raw,m,ticket.speaker);self._guard(m)
                raw=raw.decode('utf-8') if isinstance(raw,bytes) else raw
                self.db.execute('INSERT INTO proposals VALUES(?,?,?,?,?,?)',
                    (proposal_id,ticket.request_id,m['version'],'teacher_fixture',raw,packed(p)))
                self.db.execute("UPDATE requests SET status='STAGED',raw=? WHERE id=?",(raw,ticket.request_id))
                return p
        except ContractError as exc:
            row=self.db.execute('SELECT ticket FROM requests WHERE id=?',(ticket.request_id,)).fetchone()
            if row and json.loads(row[0])==asdict(ticket):
                bounded=raw[:16384].decode('utf-8',errors='replace') if isinstance(raw,bytes) else str(raw)[:16384]
                self.db.execute("UPDATE requests SET status='FAILED',raw=?,error=? WHERE id=? AND status='OPEN'",
                                (bounded,exc.code,ticket.request_id))
            self._audit(dict(kind='rejection',request_id=ticket.request_id,code=exc.code))
            raise

    def fallback(self,proposal_id):
        with self._transaction():
            m=self.meta();self._guard(m)
            rows=list(self.db.execute('SELECT status FROM requests WHERE version=?',(m['version'],)))
            if len(rows)<CONTRACT['max_attempts_per_turn'] or any(r[0] in {'OPEN','STAGED'} for r in rows):
                raise EngineError('FALLBACK_PRECONDITION','Exhaust completed attempts before fallback')
            if not m['limits']['fallback']:raise EngineError('FALLBACK_UNAVAILABLE','Fallback disabled')
            if m['policy']=='full':
                choices=self.binding.allowed_for_state(self.states[m['sid']]['fields'])
                if not choices:raise EngineError('FALLBACK_UNAVAILABLE','No common permitted fallback')
                action=choices[0]
            else:action='explain_cycle'
            fixtures=json.loads((ROOT/'models/m5/message_cases.json').read_text(encoding='utf-8'))['cases']
            name=m['limits']['fallback_override'] or CONTRACT['fallback_candidate_ids'][action]
            raw=next(r['raw'] for r in fixtures if r['id']==name)
            speaker={'t1_turn':'t1','t2_turn':'t2','t3_turn':'t3'}[self.states[m['sid']]['fields']['turn']]
            p=self._prepare(raw,m,speaker);self._guard(m)
            self.db.execute('INSERT INTO proposals VALUES(?,?,?,?,?,?)',
                 (proposal_id,None,m['version'],'system_fallback',raw,packed(p)))
            return p

    def commit(self,proposal_id,event_id,*,_fault=None):
        with self._transaction():
            old=self.db.execute('SELECT proposal_id,payload FROM events WHERE event_id=?',(event_id,)).fetchone()
            if old:
                if old[0]!=proposal_id:raise EngineError('EVENT_ID_CONFLICT','Event id used for another proposal')
                return dict(event=json.loads(old[1]),idempotent=True)
            m=self.meta();self._guard(m)
            row=self.db.execute('SELECT * FROM proposals WHERE id=?',(proposal_id,)).fetchone()
            if row is None:raise EngineError('UNKNOWN_PROPOSAL','No stored checked candidate')
            if row['version']!=m['version']:raise EngineError('STALE_PROPOSAL','State changed since preparation')
            if self.db.execute('SELECT 1 FROM events WHERE proposal_id=?',(proposal_id,)).fetchone():
                raise EngineError('STALE_PROPOSAL','Proposal already committed')
            speaker={'t1_turn':'t1','t2_turn':'t2','t3_turn':'t3'}[self.states[m['sid']]['fields']['turn']]
            p=self._prepare(row['raw'],m,speaker)
            if packed(p)!=row['prepared']:raise EngineError('PROPOSAL_MISMATCH','Prepared record changed')
            if parse_delivery(p['text'])!=p['action']:raise EngineError('PROPOSAL_MISMATCH','Noncanonical delivery')
            self._guard(m)
            event=dict(seq=m['version']+1,event_id=event_id,proposal_id=proposal_id,request_id=row['request_id'],
               task_sha256=m['task_sha256'],certificate_sha256=m['certificate_sha256'],speaker=speaker,
               source=row['source'],raw_sha256=digest(row['raw']),action=p['action'],text=p['text'],
               interpretations=list(p['interpretations']),source_sid=m['sid'],next_sid=p['next_sid'],
               rank_before=p['rank_before'],rank_after=p['rank_after'])
            self._hit(_fault,'before_event')
            if _fault=='persistence':raise sqlite3.OperationalError('Injected persistence failure')
            prev=self.db.execute('SELECT chain_hash FROM events ORDER BY seq DESC LIMIT 1').fetchone()
            chain=digest((prev[0] if prev else '')+packed(event))
            self.db.execute('INSERT INTO events VALUES(?,?,?,?,?)',(event['seq'],event_id,proposal_id,packed(event),chain))
            self._hit(_fault,'after_event')
            if row['request_id'] is not None:
                self.db.execute("UPDATE requests SET status='COMMITTED' WHERE id=?",(row['request_id'],))
            m['sid']=p['next_sid'];m['version']+=1
            if self.states[m['sid']]['fields']['terminated']:
                m['status']='SUCCESS' if m['sid'] in self.cert['goal'] else 'STOPPED_FAILURE'
            self._write(m)
            self._hit(_fault,'after_state')
        self._hit(_fault,'after_commit')
        return dict(event=event,idempotent=False)

    def abort(self,reason):
        with self._transaction():
            m=self.meta()
            if m['status']=='ACTIVE':m['status']='ABORTED';self._write(m)
            self._audit(dict(kind='abort',reason=reason))

    def replay(self):
        m=self.meta()
        if (m['schema']!='m5.engine.v1' or m['task_sha256']!=digest(TASK) or
            m['certificate_sha256']!=self.binding.certificate_sha256 or m['initial_sid']!=self.cert['initial'][0]):
            raise EngineError('SESSION_IDENTITY','Task/certificate/initial identity changed')
        sid=m['initial_sid'];version=0;chain=''
        for row in self.db.execute('SELECT * FROM events ORDER BY seq'):
            e=json.loads(row['payload']);version+=1
            p=self.db.execute('SELECT * FROM proposals WHERE id=?',(row['proposal_id'],)).fetchone()
            if p is None:raise EngineError('REPLAY_MISMATCH','Missing original candidate')
            at=dict(m,sid=sid,version=version-1,status='ACTIVE')
            try:prepared=self._prepare(p['raw'],at,e['speaker'])
            except ContractError as exc:raise EngineError('REPLAY_MISMATCH','Invalid original candidate') from exc
            expected=dict(seq=version,event_id=row['event_id'],proposal_id=p['id'],request_id=p['request_id'],
              task_sha256=m['task_sha256'],certificate_sha256=m['certificate_sha256'],speaker=e['speaker'],
              source=p['source'],raw_sha256=digest(p['raw']),action=prepared['action'],text=prepared['text'],
              interpretations=list(prepared['interpretations']),source_sid=sid,next_sid=prepared['next_sid'],
              rank_before=prepared['rank_before'],rank_after=prepared['rank_after'])
            expected_speaker={'t1_turn':'t1','t2_turn':'t2','t3_turn':'t3'}[self.states[sid]['fields']['turn']]
            chain=digest(chain+packed(expected))
            if e!=expected or e['speaker']!=expected_speaker or row['seq']!=version or row['chain_hash']!=chain:
                raise EngineError('REPLAY_MISMATCH','Event sequence/content/chain changed')
            if p['version']!=version-1 or packed(prepared)!=p['prepared']:
                raise EngineError('REPLAY_MISMATCH','Candidate version/content changed')
            sid=prepared['next_sid']
        if sid!=m['sid'] or version!=m['version']:
            raise EngineError('REPLAY_MISMATCH','Cached state differs from committed events')
        term=self.states[sid]['fields']['terminated'];goal=sid in self.cert['goal']
        if (term and m['status']!=('SUCCESS' if goal else 'STOPPED_FAILURE')) or (not term and m['status'] in {'SUCCESS','STOPPED_FAILURE'}):
            raise EngineError('REPLAY_MISMATCH','Outcome differs from committed state')
        return dict(events=version,sid=sid,status=m['status'])

    def export(self,directory):
        out=Path(directory);out.mkdir(parents=True,exist_ok=True)
        data={'events.json':self.events(),'teacher_view.json':self.teacher_view(),
              'student_view.json':self.student_view(),'monitor.json':self.meta(),
              'requests.json':[dict(r) for r in self.db.execute('SELECT * FROM requests ORDER BY rowid')],
              'audit.json':[json.loads(r[0]) for r in self.db.execute('SELECT payload FROM audit ORDER BY seq')]}
        if self.meta()['policy']=='posthoc':
            data['posthoc.json']=[dict(seq=e['seq'],complete_permitted=self.binding.permits(self.states[e['source_sid']]['fields'],e['action'])) for e in self.events()]
        for name,value in data.items():(out/name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
