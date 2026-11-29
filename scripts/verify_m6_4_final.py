"""Independent SQL aggregation and original-response rescoring for M6.4 analysis."""
from pathlib import Path
from collections import Counter
import argparse, hashlib, json, sqlite3, sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from runtime.m6_3.scoring import score
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',default='results/m6/m6-4-final-analysis01');a=p.parse_args()
    out=ROOT/a.out;identity=read(out/'input_identity.json')
    for r,h in identity['files'].items():assert hashlib.sha256((ROOT/r).read_bytes()).hexdigest()==h,r
    src=ROOT/'results/m6'/identity['source_run'];units=read(src/'export/units.json');calls=read(src/'export/calls.json')
    meta=read(src/'export/meta.json');assert meta['status']==meta['phase']=='COMPLETE'
    assert read(src/'verification.json')['status']=='PASS'
    analysis=read(out/'analysis.json');slots=read(out/'slots.json');rows=read(out/'units.json')
    byid={c['id']:c for c in calls};byunit={u['unit']['id']:u for u in units};actualslots={(x['unit_id'],x['target']):x for x in slots}
    assert len(actualslots)==len(slots)==360 and len(rows)==120
    db=sqlite3.connect(':memory:')
    db.executescript('CREATE TABLE unit(scope,uid,source,block,arm,original,note,approved,formal,teacher,program,autonomous); CREATE TABLE slot(scope,uid,source,block,arm,target,status);')
    reviewed={r['unit_id'] for r in read(src/'export/reviews.json') if json.loads(r['payload'])['decision']=='APPROVED_NO_INSTANCE_ANSWER'}
    checked=0
    for u in units:
        v=u['unit'];uid=v['id'];c=byid[uid+'/answer/original'];r=json.loads(c['response']) if c['response'] else {}
        assert score(v['task_id'],r.get('content',''),'OK' if r.get('code')=='OK' else 'UNAVAILABLE')==u['original'];checked+=1
        comm=u.get('communication');events=comm['events'] if comm else []
        teacher=sum(e['source']=='teacher_llm' for e in events);program=sum(e['source']=='system_substitute' for e in events)
        assert len(events)==teacher+program
        formal=comm['meta']['status'] if comm else 'NOT_APPLICABLE'
        autonomous=int(formal=='FORMAL_SUCCESS' and len(events)>0 and teacher==len(events))
        scope=['all120']
        if u['measurement_version']=='v2':scope.append('v2_118')
        if u['analysis_stratum']=='v2_complete_blocks':scope.append('primary114')
        row=next(x for x in rows if x['unit_id']==uid)
        assert row['original']==u['original']['status'] and row['teacher_messages']==teacher and row['program_messages']==program
        assert row['communication']==formal and row['autonomous_success']==autonomous
        assert row['note_available']==int(bool(u.get('note'))) and row['note_approved']==int(uid in reviewed)
        if u.get('note'):
            n=u['note'];assert hashlib.sha256(json.dumps(n['text'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()==n['text_sha256']
        for s in scope:db.execute('INSERT INTO unit VALUES(?,?,?,?,?,?,?,?,?,?,?,?)',(s,uid,v['task_id'],v['block'],v['arm'],u['original']['status'],int(bool(u.get('note'))),int(uid in reviewed),formal,teacher,program,autonomous))
        assert set(v['targets'])==set(u['transfers'])
        assert row['transfer_valid']==sum(x['status']=='VALID' for x in u['transfers'].values())
        assert row['transfer_invalid']==sum(x['status']=='INVALID' for x in u['transfers'].values())
        assert row['transfer_unknown']==sum(x['status']=='UNKNOWN' for x in u['transfers'].values())
        assert row['transfer_unmeasured']==sum(x['status'].startswith('NOT_TESTED') for x in u['transfers'].values())
        for target in v['targets']:
            stored=u['transfers'][target];call=byid.get(uid+'/transfer/target-'+target);slot=actualslots[(uid,target)]
            if call:
                response=json.loads(call['response']);assert score(target,response.get('content',''),'OK' if response['code']=='OK' else 'UNAVAILABLE')==stored;checked+=1
                assert slot['response_code']==response['code']
            else:assert not u.get('note') and stored==dict(status='NOT_TESTED_NOTE') and slot['response_code']=='NO_REQUEST_NOTE'
            assert slot['status']==stored['status'] and slot['source']==v['task_id'] and slot['block']==v['block'] and slot['arm']==v['arm']
            assert slot['note_sha256']==(u['note']['text_sha256'] if u.get('note') else '')
            assert slot['violations']==','.join(stored.get('violations',[]))
            for s in scope:db.execute('INSERT INTO slot VALUES(?,?,?,?,?,?,?)',(s,uid,v['task_id'],v['block'],v['arm'],target,stored['status']))
    for scope,n in analysis['partitions'].items():
        assert db.execute('SELECT COUNT(*) FROM unit WHERE scope=?',(scope,)).fetchone()[0]==n
    for name,g in analysis['by_group'].items():
        scope,arm=name.split('/');args=(scope,arm)
        planned=db.execute('SELECT COUNT(*) FROM unit WHERE scope=? AND arm=?',args).fetchone()[0]
        assert g['units']==planned and g['planned_target_slots']==3*planned
        for column,prefix in [('original','original_'),('formal','communication_')]:
            expected=dict(db.execute('SELECT '+column+',COUNT(*) FROM unit WHERE scope=? AND arm=? GROUP BY '+column,args))
            assert {k[len(prefix):]:v for k,v in g.items() if k.startswith(prefix)}==expected
        for column,key in [('note','notes'),('approved','approved_notes'),('teacher','teacher_messages'),('program','program_messages'),('autonomous','autonomous_success')]:
            assert g.get(key,0)==db.execute('SELECT SUM('+column+') FROM unit WHERE scope=? AND arm=?',args).fetchone()[0]
        assert g.get('units_with_program',0)==db.execute('SELECT COUNT(*) FROM unit WHERE scope=? AND arm=? AND program>0',args).fetchone()[0]
        assert g.get('success_with_program',0)==db.execute("SELECT COUNT(*) FROM unit WHERE scope=? AND arm=? AND program>0 AND formal='FORMAL_SUCCESS'",args).fetchone()[0]
        expected=dict(db.execute('SELECT status,COUNT(*) FROM slot WHERE scope=? AND arm=? GROUP BY status',args))
        assert {k[9:]:v for k,v in g.items() if k.startswith('transfer_')}==expected
    states=['VALID','INVALID','UNKNOWN','NOT_TESTED_NOTE','NOT_TESTED_REVIEW']
    for dims in [('scope','source','arm'),('scope','target','arm'),('scope','source','target','arm')]:
        names=','.join(dims);expected={}
        for result in db.execute('SELECT '+names+',status,COUNT(*) FROM slot GROUP BY '+names+',status'):
            key=result[:-2];expected.setdefault(key,dict.fromkeys(states,0))[result[-2]]=result[-1]
        observed=read(out/('_'.join(dims)+'.json'));assert len(observed)==len(expected)
        for row in observed:
            counts=expected[tuple(row[d] for d in dims)];assert all(row[k]==v for k,v in counts.items()) and row['planned']==sum(counts.values())
    details=read(out/'pair_details.json');pairkeys=set()
    for d in details:
        key=(d['scope'],d['source'],d['block'],d['left'],d['right']);assert key not in pairkeys;pairkeys.add(key)
        l=byunit[d['left_unit']];r=byunit[d['right_unit']]
        assert l['unit']['task_id']==r['unit']['task_id']==d['source'] and l['unit']['block']==r['unit']['block']==d['block']
        lvalues=[x['status'] for x in l['transfers'].values()];rvalues=[x['status'] for x in r['transfers'].values()]
        complete=all(x in ['VALID','INVALID'] for x in lvalues+rvalues)
        assert d['complete']==int(complete) and d['left_valid']==lvalues.count('VALID') and d['right_valid']==rvalues.count('VALID')
        assert d['difference']==(lvalues.count('VALID')-rvalues.count('VALID') if complete else None)
    for p in analysis['pair_summaries']:
        n=db.execute('SELECT COUNT(*) FROM unit l JOIN unit r ON l.scope=r.scope AND l.source=r.source AND l.block=r.block WHERE l.scope=? AND l.arm=? AND r.arm=?',(p['scope'],p['left'],p['right'])).fetchone()[0]
        ds=[d for d in details if d['scope']==p['scope'] and d['left']==p['left'] and d['right']==p['right']]
        valid=[d['difference'] for d in ds if d['complete']]
        assert p['planned_pairs']==len(ds)==n and p['complete_pairs']==len(valid) and p['excluded_pairs']==n-len(valid)
        assert p['sum_valid_count_difference']==sum(valid) and p['mean_difference_per_unit']==(sum(valid)/len(valid) if valid else None)
        assert p['left_higher']==sum(x>0 for x in valid) and p['equal']==sum(x==0 for x in valid) and p['right_higher']==sum(x<0 for x in valid)
    assert len(analysis['pair_summaries'])==45 and len(details)==sum(p['planned_pairs'] for p in analysis['pair_summaries'])
    for source,observed in analysis['formal_by_source'].items():
        communications=[u['communication'] for u in units if u['unit']['task_id']==source and u.get('communication')]
        expected=Counter(c['meta']['status'] for c in communications)
        for c in communications:
            events=c['events'];expected.update(e['source'] for e in events)
            expected['autonomous_success']+=int(c['meta']['status']=='FORMAL_SUCCESS' and bool(events) and all(e['source']=='teacher_llm' for e in events))
            if c['meta']['status']=='FORMAL_SUCCESS':expected['success_with_program']+=int(any(e['source']=='system_substitute' for e in events))
        assert observed==dict(expected)
    assert analysis['slots']==dict(db.execute("SELECT status,COUNT(*) FROM slot WHERE scope='all120' GROUP BY status"))
    assert analysis['notes_available']==116 and analysis['unique_note_texts']==len({u['note']['text'] for u in units if u.get('note')})
    for h,items in analysis['note_hash_groups'].items():
        expected=sorted((u['unit']['id'],u['unit']['task_id'],u['unit']['arm']) for u in units if u.get('note') and u['note']['text_sha256']==h)
        assert sorted((x['unit_id'],x['source'],x['arm']) for x in items)==expected
    assert sum(len(items) for items in analysis['note_hash_groups'].values())==116
    for role,r in analysis['requests'].items():
        selected=[c for c in calls if c['role']==role];counts=Counter();tokens={'input_tokens':0,'output_tokens':0};missing=0
        for c in selected:
            x=json.loads(c['response']) if c['response'] else {};counts[x.get('code',c['state'])]+=1
            usage=x.get('usage') or (json.loads(x['response_text']).get('usage') if x.get('response_text') else None)
            if not usage:missing+=1
            else:
                tokens['input_tokens']+=usage['input_tokens'] if 'input_tokens' in usage else usage['prompt_tokens']
                tokens['output_tokens']+=usage['output_tokens'] if 'output_tokens' in usage else usage['completion_tokens']
        assert r['records']==len(selected) and r['codes']==dict(counts) and r['reported_tokens']==tokens and r['missing_usage']==missing
    assert analysis['reserved_CNY']=='41.811968' and analysis['cap_CNY']=='180' and analysis['deadline']==1792565181.4363182
    # Guard against accidental analysis truncation: all 12 frozen target IDs must appear.
    assert len({s['target'] for s in slots})==12 and len({s['unit_id'] for s in slots})==120
    result=dict(status='PASS',rescored_original_and_target_responses=checked,planned_slots=360,group_partitions=3,paired_comparisons=45,
      source_hashes_checked=len(identity['files']),SQL_aggregations_same=True,all_missing_slots_retained=True,new_HTTP=0,new_C=0,new_CTL=0)
    (out/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps(result,ensure_ascii=False))
if __name__=='__main__':main()
