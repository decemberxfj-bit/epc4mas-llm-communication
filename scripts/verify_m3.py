#!/usr/bin/env python3
"""Verify native M3 complete sets, edges, CTL exports, and frozen identities."""
from pathlib import Path
import argparse,hashlib,json,re
from m3_extra_cases import get
from m3_cases import certificate,classify,raw_edges,safe_edges,goal_states
from m2_cases import serialized
from verify_m1 import state_key
from check_m3_certificate import check as check_saved_certificate
ROOT=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def keys(rows):return {state_key(r) for r in rows}
def parse(text):
    result=[]
    for command,body,before,after in re.findall(r'M3_BEGIN ([^\n]+)\n(.*?)M3_END refs_before=(\d+) refs_after=(\d+)',text,re.S):
        sets={}
        for name,raw,end,count in re.findall(r'M1_SET (\w+)\n(.*?)M1_END_SET (\w+) (\d+)\n',body,re.S):
            assert name==end and name not in sets
            rows=[]
            for block in re.split(r'M1_STATE \d+\n',raw)[1:]:
                fields={}
                for k,v in re.findall(r'^\s*([^=\n]+?)\s*=\s*([^\n]+)\s*$',block,re.M):
                    fields[k.strip()]={'TRUE':True,'FALSE':False,'1':True,'0':False}.get(v.strip(),v.strip())
                rows.append(state_key(fields))
            assert len(rows)==int(count) and len(set(rows))==len(rows)
            sets[name]=set(rows)
        assert 'M3_DOMAIN FIXED_RAW_REACHABLE' in body
        result.append(dict(command=command,body=body,sets=sets,before=int(before),after=int(after)))
    return result
def export_data(path):
    text=path.read_text(encoding='utf-8')
    def pred(name):return {int(x) for x in re.findall(r'sid = (\d+)',re.search(r'^  '+name+r' := (.*);$',text,re.M)[1])}
    return dict(text=text,term=pred('Term'),goal=pred('Goal'),winning=pred('Certified'),
      initial={int(x) for x in re.findall(r'sid = (\d+)',re.search(r'^INIT (.*)$',text,re.M)[1])},
      ranks={int(s):int(k) for s,k in re.findall(r'^    sid = (\d+) : (-?\d+);',text,re.M)},
      edges={(int(s),int(t)) for s,t in re.findall(r'\(sid = (\d+) & next\(sid\) = (\d+)\)',text)})
def validate_certificate_ids(data):
    W=data['winning'];edges=data['edges'];ranks=data['ranks'];success=data['term']&data['goal']
    assert data['initial']<=W,'Uncovered initial state'
    assert all(s in W and t in W for s,t in edges),'Certificate edge outside W'
    for s in W:
        successors={t for u,t in edges if u==s};assert successors,'Deadlock'
        if s in success:
            assert ranks[s]==0 and successors<=success,'Success not preserved'
        else:
            assert ranks[s]>0 and all(0<=ranks[t]<ranks[s] for t in successors),'Not strict progress'
def graph_truths(data,restricted):
    domain=data['winning'] if restricted else set(data['ranks'])
    edges={(s,t) for s,t in data['edges'] if s in domain and t in domain}
    reach=set(data['initial'])
    while True:
        nxt=reach|{t for s,t in edges if s in reach}
        if nxt==reach:break
        reach=nxt
    success=data['term']&data['goal'];af=set(success)&domain
    while True:
        new=af|{s for s in domain if (ts:={t for u,t in edges if u==s}) and ts<=af}
        if new==af:break
        af=new
    eg=domain-data['term']
    while True:
        new={s for s in eg if any(u==s and t in eg for u,t in edges)}
        if new==eg:break
        eg=new
    total=all(any(u==s for u,t in edges) for s in reach)
    return [data['initial']<=af,all(s not in data['term'] or s in data['goal'] for s in reach),data['initial']<=eg,total],len(reach)
def main():
    p=argparse.ArgumentParser();p.add_argument('--run-id',required=True);a=p.parse_args();assert re.fullmatch(r'[A-Za-z0-9_-]+',a.run_id)
    out=ROOT/'results/m3'/a.run_id;meta=json.loads((out/'execution.json').read_text(encoding='utf-8'))
    for rel,h in meta['input_sha256'].items():assert sha(ROOT/rel)==h,('Changed input',rel)
    protected=json.loads((ROOT/'results/m3/pre_implementation/protected.sha256.json').read_text())
    for rel,h in protected.items():assert sha(ROOT/rel)==h,('Changed protected evidence',rel)
    frozen=ROOT/'models/m3/expected_before_c.json';assert sha(frozen)==(ROOT/'results/m3/pre_implementation/expected.sha256').read_text().split()[0]
    fixed=json.loads(frozen.read_text(encoding='utf-8'))
    for rel,h in fixed['inputs'].items():assert sha(ROOT/rel)==h,('Changed pre-C input',rel)
    supplemental=json.loads((ROOT/'models/m3/supplement_after_smoke.json').read_text(encoding='utf-8'))
    for rel,h in supplemental['inputs'].items():assert sha(ROOT/rel)==h,('Changed supplemental input',rel)
    fixed['models'].update(supplemental['models'])
    queries=sets_count=memberships=edge_comparisons=0;exports=[];models={};tamper_count=0;ctl_results=[]
    def compare(name,q,row):
        nonlocal queries,sets_count,memberships,edge_comparisons,tamper_count
        c=get(name);v=certificate(c);f=fixed['models'][name]
        assert [serialized(c,z) for z in v['layers']]==f['layers']
        assert row['command']==q['op']
        body=row['body'];sets=row['sets'];wanted={'DOMAIN':keys(f['domain'])}
        assert 'M3_GOAL Goal\n' in body and 'M3_TERM Term\n' in body
        assert 'M3_ACTIONS '+','.join(c['actions'])+'\n' in body
        assert 'M3_LOCAL_VALID '+str(f['local_valid']).upper()+'\n' in body
        assert 'M3_INITIAL_COVERED '+str(f['initial_covered']).upper()+'\n' in body
        assert 'M3_RANK_LAYERS '+str(len(v['layers']))+'\n' in body
        if q['op']=='check_comm_action':
            action=q['action'];expect=f['checks'][action]
            selected={s for s in c['states'] if c['fields'](s)['last_action']=='explain_cycle' and c['fields'](s)['turn']=='t2_turn'} if q.get('select') else c['states']
            wanted['SELECTED']=keys(serialized(c,selected))
            assert 'M3_CANDIDATE '+action+'\n' in body and 'M3_SELECTION '+q.get('select','TRUE')+'\n' in body
            reasons,worlds,posts=classify(c,v,action,selected)
            if q.get('select'):
                expect=dict(reasons={r:serialized(c,z) for r,z in reasons.items()},worlds={f'{c["agents"].index(i)}_{k}':serialized(c,z) for (i,k),z in worlds.items()},posts={f'{c["agents"].index(i)}_{k}':serialized(c,z) for (i,k),z in posts.items()})
            else:assert {r:serialized(c,z) for r,z in reasons.items()}==expect['reasons']
            for r,z in expect['reasons'].items():wanted['REASON_'+r]=keys(z)
            for k,z in expect['worlds'].items():wanted['WITNESS_WORLD_'+k]=keys(z)
            for k,z in expect['posts'].items():wanted['WITNESS_POST_'+k]=keys(z)
        else:
            wanted.update(INITIAL=keys(f['initial']),Winning=keys(f['layers'][-1]))
            previous=set()
            for k,z in enumerate(f['layers']):
                now=keys(z);wanted['RANK_'+str(k)]=now-previous;previous=now
            for i,agent in enumerate(c['agents']):
                for j,action in enumerate(c['actions']):
                    wanted[f'SAFE_{i}_{j}']=keys(f['allowed'][agent][action])
                    assert serialized(c,v['allowed'][agent,action])==f['allowed'][agent][action]
            if q.get('select'):
                selected=keys(serialized(c,{s for s in c['states'] if c['fields'](s)['last_action']=='explain_cycle' and c['fields'](s)['turn']=='t2_turn'}))
                wanted['SELECTED']=selected
                for i,agent in enumerate(c['agents']):
                    for j,action in enumerate(c['actions']):wanted[f'SELECTED_SAFE_{i}_{j}']=wanted[f'SAFE_{i}_{j}']&selected
        extra={k:z for k,z in sets.items() if k.startswith('STATE_')}
        assert sets.keys()==wanted.keys()|extra.keys(),(name,q,sets.keys()-wanted.keys()-extra.keys(),wanted.keys()-sets.keys())
        for k,z in wanted.items():
            assert sets[k]==z,(name,q,k,'missing',str(z-sets[k])[:350],'extra',str(sets[k]-z)[:350])
            sets_count+=1;memberships+=len(c['states'])
        if q['op']=='export_comm_safe':
            mapping={int(k[6:]):next(iter(z)) for k,z in extra.items()};assert len(mapping)==len(c['states']) and all(len(z)==1 for z in extra.values())
            assert set(mapping.values())==keys(f['domain'])
            key=lambda s:state_key(c['fields'](s));reverse={key(s):s for s in c['states']}
            actual={(reverse[mapping[int(s)]],c['actions'][int(ac)] if int(ac)>=0 else 'absorbing',reverse[mapping[int(t)]],int(allow)) for s,ac,t,allow in re.findall(r'^M3_EDGE (\d+) (-?\d+) (\d+) ([01])$',body,re.M)}
            assert {(s,ac,t) for s,ac,t,allow in actual}==raw_edges(c),'C raw graph differs'
            permitted={(s,ac,t) for s,ac,t,allow in actual if allow};assert permitted==safe_edges(c,v),'Safe edge omission/addition'
            safe=export_data(out/q['path']);raw=export_data(out/(q['path']+'.raw.smv'));sid={s:i for i,k in mapping.items() for s in [reverse[k]]}
            assert safe['edges']=={(sid[s],sid[t]) for s,ac,t in permitted}
            assert raw['edges']=={(sid[s],sid[t]) for s,ac,t in raw_edges(c)}
            for data in [safe,raw]:
                assert data['initial']=={sid[s] for s in c['initial']}
                assert data['goal']=={sid[s] for s in goal_states(c)}
                assert data['term']=={sid[s] for s in c['states'] if c['terminal'](s)}
                assert data['winning']=={sid[s] for s in v['rank']}
                assert data['ranks']=={sid[s]:v['rank'].get(s,-1) for s in c['states']}
            assert 'INVAR Certified' in safe['text'] and 'INVAR Certified' not in raw['text']
            assert 'FAIRNESS' not in safe['text']+raw['text']
            validate_certificate_ids(safe);truths,reached=graph_truths(safe,True);assert truths==[True,True,False,True]
            # Negative self-checks on the verifier, starting from actual C output.
            initial=next(iter(safe['initial']));tamper=dict(safe);tamper['edges']=safe['edges']|{(initial,initial)}
            try:validate_certificate_ids(tamper)
            except AssertionError:tamper_count+=1
            else:raise AssertionError('Verifier accepted a nonprogress loop')
            tamper=dict(safe);tamper['ranks']=dict(safe['ranks']);tamper['ranks'][initial]=0
            try:validate_certificate_ids(tamper)
            except AssertionError:tamper_count+=1
            else:raise AssertionError('Verifier accepted a forged rank')
            exports.append(dict(model=name,path=q['path'],domain=len(c['states']),winning=len(v['rank']),initial_ranks=sorted({v['rank'][s] for s in c['initial']}),raw_edges=len(raw_edges(c)),safe_edges=len(permitted),safe_reachable=reached))
            edge_comparisons+=len(raw_edges(c))
            mapping_json={str(i):dict(fields=dict(k),rank=safe['ranks'][i]) for i,k in mapping.items()}
            (out/(q['path']+'.mapping.json')).write_text(json.dumps(mapping_json,ensure_ascii=False,indent=2,sort_keys=True)+'\n',encoding='utf-8',newline='\n')
            allowed={str(sid[s]):[ac for j,ac in enumerate(c['actions']) if any(key(s) in sets[f'SAFE_{i}_{j}'] for i in range(len(c['agents'])))] for s in c['states']}
            certificate_json=dict(case=name,origin='Native C STATE/RANK/SAFE/EDGE records, checked against frozen explicit model',
              states={str(i):dict(fields=dict(k),rank=safe['ranks'][i] if safe['ranks'][i]>=0 else None) for i,k in mapping.items()},
              initial=sorted(safe['initial']),terminal=sorted(safe['term']),goal=sorted(safe['goal']),allowed=allowed,
              original_edges=sorted((sid[s],ac,sid[t]) for s,ac,t,allow in actual),permitted_edges=sorted((sid[s],ac,sid[t]) for s,ac,t in permitted),
              input_sha256={rel:h for rel,h in meta['input_sha256'].items() if rel.startswith(('models/','scripts/m3_cases','scripts/m3_extra_cases','scripts/m2_cases','scripts/m1_cases','scripts/verify_m0'))})
            check_saved_certificate(certificate_json)
            (out/(q['path']+'.certificate.json')).write_text(json.dumps(certificate_json,ensure_ascii=False,indent=2,sort_keys=True)+'\n',encoding='utf-8',newline='\n')
        queries+=1;models[name]=dict(domain=len(c['states']),rank_sizes=[len(z)-(len(v['layers'][k-1]) if k else 0) for k,z in enumerate(v['layers'])],initial_covered=v['initial_covered'],local_valid=v['local_valid'])
    for session in meta['sessions']:
        text=(out/(session['label']+'.stdout.log')).read_text(encoding='utf-8');err=(out/(session['label']+'.stderr.log')).read_text(encoding='utf-8')
        assert not re.search(r'M[123]_ERROR|unknown command|Segmentation',text+err)
        rows=parse(text);assert len(rows)==len(session['queries']),(session['label'],len(rows),len(session['queries']))
        for q,row in zip(session['queries'],rows):compare(session['case'],q,row)
        if session.get('repeat'):assert len({r['after'] for r in rows[-10:]})==1,'Reference count grew'
    if meta.get('reset'):
        rows=parse((out/'reset_reload.stdout.log').read_text(encoding='utf-8'));assert len(rows)==len(meta['reset'])
        for n,row in zip(meta['reset'],rows):compare(n,dict(op='show_safe_actions'),row)
    for ctl in meta['ctl']:
        text=(out/(ctl['label']+'.stdout.log')).read_text(encoding='utf-8');err=(out/(ctl['label']+'.stderr.log')).read_text(encoding='utf-8')
        assert not re.search(r'unknown command|Parser error|syntax error|Segmentation',text+err,re.I)
        values=[s=='TRUE' for s in re.findall(r'^(TRUE|FALSE)\s*$',text,re.M)]
        assert len(values)==4,(ctl['label'],values)
        assert ('The Transition relation is total.' in text)==ctl['total'],ctl['label']
        if 'expected' in ctl:assert values==ctl['expected'],(ctl['label'],values,ctl['expected'])
        elif ctl['variant']=='repeat_loop':assert values==[False,True,True,True],values
        elif ctl['variant']=='premature_stop':assert values==[False,False,False,True],values
        else:assert 'The Transition relation is not total.' in text,'Deadlock must be detected by the raw relation check'
        data=export_data(out/ctl['model']);truths,reach=graph_truths(data,'INVAR Certified' in data['text'])
        if ctl['total']:assert truths==values,('Independent temporal fixpoints',ctl['label'],truths,values)
        else:assert truths[3] is False,'Independent graph must exhibit the deadlock'
        assert next(x for x in meta['commands'] if x['label']==ctl['label'])['original_checker'] is True
        ctl_results.append(dict(label=ctl['label'],variant=ctl['variant'],values=values,transition_total=ctl['total'],independent_graph_total=truths[3],reachable=reach))
    for label in meta['negative_tests']:
        text=(out/(label+'.stdout.log')).read_text(encoding='utf-8')+(out/(label+'.stderr.log')).read_text(encoding='utf-8')
        assert not parse(text) and re.search(r'M[123]_ERROR',text),label
        command=next(x for x in meta['commands'] if x['label']==label)
        assert command['returncode'] in [0,1],('Crash instead of rejection',label)
        specific={'reject_ivar':'IVAR_UNSUPPORTED','reject_hidden_turn':'TURN_PARTITION_OR_OBSERVABILITY',
          'reject_incomplete_export':'ACTION_LIBRARY_INCOMPLETE','reject_existing_file':'OUTPUT_EXISTS_OR_UNWRITABLE',
          'reject_empty_selection':'EMPTY_SELECTION','reject_unknown_action':'UNKNOWN_ACTION_VALUE',
          'reject_unknown_agent':'UNKNOWN_AGENT'}
        if label in specific:assert specific[label] in text,('Wrong rejection reason',label)
    regression=None
    if meta['mode']=='full':
        regression=json.loads((out/'m2_regression/results/m2/regression/summary.json').read_text());assert regression['status']=='PASS' and regression['queries']==1144
        for rel,h in meta['regression_sha256'].items():assert sha(out/rel)==h,('Changed regression evidence',rel)
    for rel,h in meta['raw_sha256'].items():assert sha(out/rel)==h,('Raw evidence changed',rel)
    summary=dict(status='PASS' if meta['mode']=='full' else 'SMOKE_PASS_ONLY',run_id=a.run_id,queries=queries,complete_set_comparisons=sets_count,state_membership_comparisons=memberships,raw_edge_comparisons=edge_comparisons,exports=exports,models=models,original_checker_runs=len(meta['ctl']),ctl_results=ctl_results,negative_tests=len(meta['negative_tests']),verifier_tamper_rejections=tamper_count,protected_files=len(protected),m2_regression=regression,scope='Fixed-raw-domain observation-uniform rank-decreasing certificate; all allowed branches, finite abstract deliveries')
    (out/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(f"{summary['status']}: {queries} M3 queries, {sets_count} complete sets, {memberships} memberships; {len(exports)} native exports; {len(meta['ctl'])} original-checker runs",flush=True)
if __name__=='__main__':main()
