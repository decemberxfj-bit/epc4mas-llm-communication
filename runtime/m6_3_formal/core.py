"""Single trusted executor; fixed original-domain certificates; local SQLite commits.

No mutation of M5, no knowledge recomputation on the executed subgraph, no HTTP.
"""
from pathlib import Path
from contextlib import contextmanager
from dataclasses import dataclass,asdict
import hashlib,json,sqlite3,uuid
from runtime.m5.json_contract import ContractError,read_json,fields
from runtime.m6_3 import measurement as m
from runtime.m6_3.scoring import parse_graph,grade_graph,get_task
ROOT=Path(__file__).resolve().parents[2]
packed=m.packed;digest=m.digest
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def fail(code):raise ContractError(code,'Task-bound execution contract rejected this operation')

class Binding:
    def __init__(self,task_id):
        config=load(ROOT/'data/m6_3_formal/bindings.json')
        if task_id not in config:fail('CROSS_TASK')
        self.identity=config[task_id];self.task_id=task_id
        for p,h in self.identity['files'].items():
            if sha(ROOT/p)!=h:fail('CERTIFICATE_IDENTITY')
        self.cert=load(ROOT/'results/m6/m6-3-offline-check04/task_certificates.json')[self.identity['certificate_key']]
        if digest(self.cert)!=self.identity['certificate_sha256']:fail('CERTIFICATE_IDENTITY')
        self.contract=m.contract_for(task_id);self.task=get_task(task_id)
        if digest(self.contract)!=self.cert['contract_sha256'] or digest(self.task)!=self.cert['task_sha256']:fail('CERTIFICATE_IDENTITY')
        self.states={int(k):v for k,v in self.cert['states'].items()};self.posts={}
        for s,a,t in self.cert['original_edges']:self.posts.setdefault((s,a),set()).add(t)
        # These four prototypes have deterministic concrete transitions. Fail explicitly if expanded.
        if any(len(v)!=1 for v in self.posts.values()):fail('UNSUPPORTED_NONDETERMINISM')
        self.safe={tuple(e) for e in self.cert['permitted_edges']}
        for s,a,t in self.safe:
            if (s,a,t) not in {tuple(e) for e in self.cert['original_edges']}:fail('CERTIFICATE_IDENTITY')
            sf,tf=self.states[s],self.states[t]
            if sf['fields']['terminated']:continue
            agent=sf['fields']['turn'].split('_')[0]
            if s not in self.cert['allowed'][agent].get(a,[]):fail('CERTIFICATE_IDENTITY')
            if not 0<=tf['rank']<sf['rank']:fail('CERTIFICATE_IDENTITY')
            # The same action is permitted throughout the ORIGINAL observation class.
            obs=(sf['fields']['turn'],sf['fields']['last_action'])
            for q,v in self.states.items():
                if (v['fields']['turn'],v['fields']['last_action'])==obs and q not in self.cert['allowed'][agent][a]:fail('CERTIFICATE_IDENTITY')
        self.initial=self.cert['initial'][0]
        if len(self.cert['initial'])!=1 or self.states[self.initial]['rank']!=4:fail('CERTIFICATE_IDENTITY')

    def permits(self,s,a):
        f=self.states[s]['fields'];agent=f['turn'].split('_')[0]
        return s in self.cert['allowed'].get(agent,{}).get(a,[])

    def parse(self,raw):
        x=read_json(raw);fields(x,{'task_id','interpretations'})
        if x['task_id']!=self.task_id:fail('CROSS_TASK')
        items=x['interpretations']
        if type(items) is not list or not 1<=len(items)<=10:fail('EMPTY_INTERPRETATIONS')
        actions=[]
        for item in items:
            if type(item) is not dict:fail('MESSAGE_SCHEMA')
            kind=item.get('kind')
            if kind in ['explain_cycle','ask_cycle','repeat_message','stop']:
                fields(item,{'kind'});actions.append(kind);continue
            if kind not in ['propose','verify']:fail('MESSAGE_SCHEMA')
            fields(item,{'kind','graph'} if kind=='propose' else {'kind','graph','checks'})
            g=parse_graph(self.task,item['graph'])
            label=next((k for k,v in self.contract['candidates'].items() if g==parse_graph(self.task,v['graph'])),None)
            if label is None:fail('UNKNOWN_GRAPH')
            if kind=='propose':actions.append('propose_'+label)
            else:
                actual=grade_graph(self.task,g)['constraints'];checks=item['checks']
                if type(checks) is not list or len(checks)!=6 or any(type(v) is not bool for v in checks) or checks!=actual:fail('WRONG_CHECKS')
                actions.append('verify_'+label+('_pass' if all(actual) else '_fail'))
        return sorted(set(actions),key=self.contract['actions'].index)

    def raw_action(self,a):
        if a.startswith('propose_'):item=dict(kind='propose',graph=self.contract['candidates'][a[8:]]['graph'])
        elif a.startswith('verify_'):
            label=a[len('verify_'):].rsplit('_',1)[0];g=self.contract['candidates'][label]['graph']
            item=dict(kind='verify',graph=g,checks=grade_graph(self.task,parse_graph(self.task,g))['constraints'])
        else:item=dict(kind=a)
        return packed(dict(task_id=self.task_id,interpretations=[item]))

    def prepare(self,s,raw,full):
        actions=self.parse(raw);a=actions[0]
        if full and any(not self.permits(s,x) for x in actions):fail('UNPERMITTED_MEMBER')
        targets=self.posts.get((s,a),set())
        if not targets:fail('DISABLED')
        target=next(iter(targets))
        if full and (s,a,target) not in self.safe:fail('CERTIFICATE_IDENTITY')
        return dict(action=a,interpretations=actions,text=self.contract['canonical_text'][a],next_sid=target,
                    rank_before=self.states[s]['rank'],rank_after=self.states[target]['rank'])

@dataclass(frozen=True)
class Ticket:
    session_id:str
    request_id:str
    version:int
    task_sha256:str
    certificate_sha256:str
    turn:str

class Engine:
    @classmethod
    def create(cls,path,binding,arm):
        if arm not in ['raw','posthoc','full_with_template','full_without_template']:fail('ARM')
        path=Path(path)
        if path.exists():fail('EXISTING_SESSION')
        path.parent.mkdir(parents=True,exist_ok=True)
        e=cls.__new__(cls);e.b=binding;e.path=path;e.db=sqlite3.connect(path,isolation_level=None);e.db.row_factory=sqlite3.Row
        e.db.executescript('PRAGMA journal_mode=DELETE; PRAGMA synchronous=FULL; CREATE TABLE meta(payload TEXT); CREATE TABLE requests(id TEXT PRIMARY KEY,ticket TEXT,status TEXT); CREATE TABLE proposals(id TEXT PRIMARY KEY,version INTEGER,request_id TEXT,source TEXT,raw TEXT,prepared TEXT); CREATE TABLE events(seq INTEGER PRIMARY KEY,event_id TEXT UNIQUE,proposal_id TEXT UNIQUE,payload TEXT,chain_hash TEXT);')
        e.db.execute('INSERT INTO meta VALUES(?)',(packed(dict(schema='m6.3.engine.v1',session_id=uuid.uuid4().hex,
          task_id=binding.task_id,task_sha256=binding.cert['task_sha256'],certificate_sha256=digest(binding.cert),arm=arm,
          initial_sid=binding.initial,sid=binding.initial,version=0,status='ACTIVE')),))
        return e
    @classmethod
    def open(cls,path,binding):
        e=cls.__new__(cls);e.b=binding;e.path=Path(path);e.db=sqlite3.connect(path,isolation_level=None);e.db.row_factory=sqlite3.Row
        e.replay();return e
    def close(self):self.db.close()
    @contextmanager
    def tx(self):
        self.db.execute('BEGIN IMMEDIATE')
        try:yield;self.db.execute('COMMIT')
        except BaseException:self.db.execute('ROLLBACK');raise
    def meta(self):return json.loads(self.db.execute('SELECT payload FROM meta').fetchone()[0])
    def write(self,v):self.db.execute('UPDATE meta SET payload=?',(packed(v),))
    def guard(self,v):
        if v['task_id']!=self.b.task_id or v['task_sha256']!=self.b.cert['task_sha256'] or v['certificate_sha256']!=digest(self.b.cert):fail('CERTIFICATE_IDENTITY')
        if v['status']!='ACTIVE':fail('NOT_ACTIVE')
        if v['version']>=(4 if v['arm'].startswith('full_') else 8):fail('MESSAGE_CAP')
    def events(self):return [json.loads(r[0]) for r in self.db.execute('SELECT payload FROM events ORDER BY seq')]
    def teacher_view(self):
        v=self.meta();events=self.events()
        return m.teacher(self.b.task_id,self.b.states[v['sid']]['fields']['turn'],events[-1]['text'] if events else None)
    def issue(self,request_id):
        with self.tx():
            v=self.meta();self.guard(v)
            rows=[json.loads(r[0]) for r in self.db.execute('SELECT ticket FROM requests')]
            if sum(r['version']==v['version'] for r in rows)>=2:fail('ATTEMPT_CAP')
            if self.db.execute("SELECT 1 FROM requests WHERE status IN ('OPEN','STAGED')").fetchone():fail('REQUEST_OPEN')
            ticket=Ticket(v['session_id'],request_id,v['version'],v['task_sha256'],v['certificate_sha256'],self.b.states[v['sid']]['fields']['turn'])
            self.db.execute('INSERT INTO requests VALUES(?,?,?)',(request_id,packed(asdict(ticket)),'OPEN'))
            return ticket,self.teacher_view()
    def receive(self,ticket,raw,proposal_id,source='teacher_llm'):
        if source not in ['teacher_llm','simulation_teacher']:fail('SOURCE')
        with self.tx():
            v=self.meta();self.guard(v)
            row=self.db.execute('SELECT ticket,status FROM requests WHERE id=?',(ticket.request_id,)).fetchone()
            if row is None or row[0]!=packed(asdict(ticket)) or ticket.version!=v['version'] or row[1]!='OPEN':fail('STALE_TICKET')
            try:p=self.b.prepare(v['sid'],raw,v['arm'].startswith('full_'))
            except ContractError as ex:
                self.db.execute("UPDATE requests SET status=? WHERE id=?",('REJECTED:'+ex.code,ticket.request_id))
                return dict(accepted=False,code=ex.code)
            self.db.execute('INSERT INTO proposals VALUES(?,?,?,?,?,?)',(proposal_id,v['version'],ticket.request_id,source,raw,packed(p)))
            self.db.execute("UPDATE requests SET status='STAGED' WHERE id=?",(ticket.request_id,))
            return dict(accepted=True,prepared=p)
    def fail_request(self,ticket,code):
        with self.tx():
            v=self.meta();row=self.db.execute('SELECT ticket,status FROM requests WHERE id=?',(ticket.request_id,)).fetchone()
            if row is None or row[0]!=packed(asdict(ticket)) or row[1]!='OPEN' or ticket.version!=v['version']:fail('STALE_TICKET')
            self.db.execute('UPDATE requests SET status=? WHERE id=?',('FAILED:'+code,ticket.request_id))
    def substitute(self,proposal_id):
        with self.tx():
            v=self.meta();self.guard(v)
            if v['arm']!='full_with_template':fail('NO_SUBSTITUTE')
            rows=[(json.loads(r[0]),r[1]) for r in self.db.execute('SELECT ticket,status FROM requests')]
            at=[s for t,s in rows if t['version']==v['version']]
            if len(at)!=2 or any(s in ['OPEN','STAGED'] for s in at):fail('ATTEMPTS_REQUIRED')
            choices=[a for a in self.b.contract['actions'] if self.b.permits(v['sid'],a)]
            if not choices:fail('NO_SUBSTITUTE')
            raw=self.b.raw_action(choices[0]);p=self.b.prepare(v['sid'],raw,True)
            self.db.execute('INSERT INTO proposals VALUES(?,?,?,?,?,?)',(proposal_id,v['version'],None,'system_substitute',raw,packed(p)))
            return p
    def commit(self,proposal_id,event_id,fault=None):
        with self.tx():
            old=self.db.execute('SELECT proposal_id,payload FROM events WHERE event_id=?',(event_id,)).fetchone()
            if old:
                if old[0]!=proposal_id:fail('EVENT_CONFLICT')
                return json.loads(old[1])
            v=self.meta();self.guard(v)
            row=self.db.execute('SELECT * FROM proposals WHERE id=?',(proposal_id,)).fetchone()
            if row is None or row['version']!=v['version']:fail('STALE_PROPOSAL')
            p=self.b.prepare(v['sid'],row['raw'],v['arm'].startswith('full_'))
            if packed(p)!=row['prepared']:fail('MATERIAL_TAMPER')
            event=dict(seq=v['version']+1,event_id=event_id,proposal_id=proposal_id,task_id=self.b.task_id,
              task_sha256=v['task_sha256'],certificate_sha256=v['certificate_sha256'],source=row['source'],
              speaker=self.b.states[v['sid']]['fields']['turn'],source_sid=v['sid'],raw_sha256=digest(row['raw']),**p)
            previous=self.db.execute('SELECT chain_hash FROM events ORDER BY seq DESC LIMIT 1').fetchone()
            chain=digest((previous[0] if previous else '')+packed(event))
            self.db.execute('INSERT INTO events VALUES(?,?,?,?,?)',(event['seq'],event_id,proposal_id,packed(event),chain))
            if fault=='after_event':raise RuntimeError('Injected precommit fault')
            v.update(sid=p['next_sid'],version=v['version']+1)
            if self.b.states[v['sid']]['fields']['terminated']:v['status']='FORMAL_SUCCESS' if v['sid'] in self.b.cert['goal'] else 'STOPPED_FAILURE'
            elif v['version']>=(4 if v['arm'].startswith('full_') else 8):v['status']='TRUNCATED'
            self.write(v)
            if row['request_id']:self.db.execute("UPDATE requests SET status='COMMITTED' WHERE id=?",(row['request_id'],))
            if fault=='after_state':raise RuntimeError('Injected precommit fault')
        return event
    def abort(self,reason):
        with self.tx():
            v=self.meta()
            if v['status']=='ACTIVE':v.update(status='INTERRUPTED',reason=reason);self.write(v)
    def replay(self):
        v=self.meta();sid=self.b.initial;chain=''
        if v['schema']!='m6.3.engine.v1' or v['initial_sid']!=sid or v['task_sha256']!=self.b.cert['task_sha256'] or v['certificate_sha256']!=digest(self.b.cert) or v['task_id']!=self.b.task_id:fail('CERTIFICATE_IDENTITY')
        rows=list(self.db.execute('SELECT * FROM events ORDER BY seq'))
        for n,row in enumerate(rows,1):
            e=json.loads(row['payload']);p=self.db.execute('SELECT * FROM proposals WHERE id=?',(row['proposal_id'],)).fetchone()
            if p is None or p['version']!=n-1:fail('MATERIAL_TAMPER')
            if p['source'] not in ['teacher_llm','simulation_teacher','system_substitute'] or (p['source']=='system_substitute' and v['arm']!='full_with_template'):fail('MATERIAL_TAMPER')
            prepared=self.b.prepare(sid,p['raw'],v['arm'].startswith('full_'))
            expected=dict(seq=n,event_id=row['event_id'],proposal_id=p['id'],task_id=self.b.task_id,task_sha256=v['task_sha256'],certificate_sha256=v['certificate_sha256'],source=p['source'],speaker=self.b.states[sid]['fields']['turn'],source_sid=sid,raw_sha256=digest(p['raw']),**prepared)
            chain=digest(chain+packed(expected))
            if e!=expected or row['chain_hash']!=chain or p['prepared']!=packed(prepared):fail('MATERIAL_TAMPER')
            sid=prepared['next_sid']
        if v['sid']!=sid or v['version']!=len(rows):fail('MATERIAL_TAMPER')
        term=self.b.states[sid]['fields']['terminated']
        if term and v['status']!=('FORMAL_SUCCESS' if sid in self.b.cert['goal'] else 'STOPPED_FAILURE'):fail('MATERIAL_TAMPER')
        if not term and v['status'] not in ['ACTIVE','INTERRUPTED','TRUNCATED']:fail('MATERIAL_TAMPER')
        return dict(events=len(rows),sid=sid,status=v['status'])
    def material(self):
        self.replay();v=self.meta()
        events=[dict(action=e['action'],text=e['text'],source=e['source'],committed=True) for e in self.events()]
        return m.answer(self.b.task_id,v['arm'],events)
