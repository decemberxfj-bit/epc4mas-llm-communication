#!/usr/bin/env python3
"""Audit M4 full native sets/edges and every actual CTL result against frozen experiments."""
from pathlib import Path
import argparse,json,re,csv,statistics
from m4_io import ROOT,sha,save,specs
from m4_cases import NAMES,CORE,FAMILY,get,expected,policy_edges,semantics
from m3_cases import classify,raw_edges,safe_edges,goal_states
from m2_cases import serialized
from verify_m1 import state_key
from verify_m3 import parse,export_data,validate_certificate_ids

def values(text):return [x=='TRUE' for x in re.findall(r'^(TRUE|FALSE)\s*$',text,re.M)]
def keys(case,states):return {state_key(case['fields'](s)) for s in states}
def table_edges(path,case):
    data=json.loads(Path(str(path)+'.mapping.json').read_text(encoding='utf-8'))
    reverse={state_key(case['fields'](s)):s for s in case['states']}
    assert set(map(int,data))==set(range(len(case['states'])))
    mapping={int(k):reverse[state_key(v)] for k,v in data.items()}
    assert len(set(mapping.values()))==len(case['states'])
    text=path.read_text(encoding='utf-8')
    pairs={(mapping[int(s)],mapping[int(t)]) for s,t in re.findall(r'\(sid = (\d+) & next\(sid\) = (\d+)\)',text)}
    initial={mapping[int(s)] for s in re.findall(r'sid = (\d+)',re.search(r'^INIT (.*)$',text,re.M)[1])}
    assert initial==case['initial']
    for name,wanted in [('Term',{s for s in case['states'] if case['terminal'](s)}),('Goal',goal_states(case))]:
        selected={mapping[int(s)] for s in re.findall(r'sid = (\d+)',re.search(r'^  '+name+r' := (.*);$',text,re.M)[1])}
        assert selected==wanted,(path,name)
    assert [f for f in re.findall(r'^SPEC (.*)$',text,re.M)]==[f for k,f in specs(case)]
    return pairs,text

def main():
    p=argparse.ArgumentParser();p.add_argument('--run-id',required=True);a=p.parse_args()
    assert re.fullmatch(r'[A-Za-z0-9_-]+',a.run_id)
    out=ROOT/'results/m4'/a.run_id;meta=json.loads((out/'execution.json').read_text(encoding='utf-8'))
    for rel,h in meta['input_sha256'].items():assert sha(ROOT/rel)==h,('Changed input',rel)
    frozen_path=ROOT/'models/m4/expected_before_m4_run.json'
    assert sha(frozen_path)==(ROOT/'results/m4/pre_experiment/expected.sha256').read_text().split()[0]
    frozen=json.loads(frozen_path.read_text(encoding='utf-8'))
    for rel,h in frozen['inputs'].items():assert sha(ROOT/rel)==h,('Changed frozen input',rel)
    protected=json.loads((ROOT/'results/m4/pre_experiment/protected.sha256.json').read_text(encoding='utf-8'))
    for rel,h in protected.items():assert sha(ROOT/rel)==h,('Changed old evidence',rel)
    for rel,h in meta['raw_sha256'].items():assert sha(out/rel)==h,('Changed raw evidence',rel)
    commands={x['label']:x for x in meta['commands']}
    for cmd in meta['commands']:
        assert not cmd.get('timed_out')
        if cmd['success_expected']:assert cmd['returncode']==0,cmd
        else:assert cmd['returncode'] in [0,1],cmd
    counts=dict(native_queries=0,set_comparisons=0,state_memberships=0,labelled_edge_comparisons=0)
    def compare_case(name,label,qs):
        c,v,variants=expected(name);f=frozen['models'][name]
        assert serialized(c,c['states'])==f['domain']
        assert [serialized(c,z) for z in v['layers']]==f['layers']
        assert v['initial_covered']==f['initial_covered'] and v['local_valid']==f['local_valid']
        assert variants==f['variants']
        stdout=(out/(label+'.stdout.log')).read_text(encoding='utf-8');stderr=(out/(label+'.stderr.log')).read_text(encoding='utf-8')
        assert not re.search(r'M[123]_ERROR|unknown command|syntax error|Segmentation',stdout+stderr,re.I),(label,stderr[-1000:])
        rows=parse(stdout);assert len(rows)==len(qs),(label,len(rows),len(qs))
        for q,row in zip(qs,rows):
            assert q['op']==row['command']
            body=row['body'];actual=row['sets'];wanted={'DOMAIN':keys(c,c['states'])}
            assert 'M3_LOCAL_VALID '+str(v['local_valid']).upper()+'\n' in body
            assert 'M3_INITIAL_COVERED '+str(v['initial_covered']).upper()+'\n' in body
            if q['op']=='check_comm_action':
                chosen={s for s in c['states'] if s.last_action=='explain_cycle' and s.turn=='t2_turn'}
                reasons,worlds,posts=classify(c,v,q['action'],chosen)
                wanted['SELECTED']=keys(c,chosen)
                wanted.update({'REASON_'+r:keys(c,z) for r,z in reasons.items()})
                wanted.update({f'WITNESS_WORLD_{c["agents"].index(i)}_{k}':keys(c,z) for (i,k),z in worlds.items()})
                wanted.update({f'WITNESS_POST_{c["agents"].index(i)}_{k}':keys(c,z) for (i,k),z in posts.items()})
            else:
                wanted.update(INITIAL=keys(c,c['initial']),Winning=keys(c,set(v['rank'])))
                previous=set()
                for k,z in enumerate(v['layers']):wanted['RANK_'+str(k)]=keys(c,z-previous);previous=z
                for i,agent in enumerate(c['agents']):
                    for j,action in enumerate(c['actions']):
                        assert serialized(c,v['allowed'][agent,action])==f['allowed'][agent][action]
                        wanted[f'SAFE_{i}_{j}']=keys(c,v['allowed'][agent,action])
            extras={k:z for k,z in actual.items() if k.startswith('STATE_')}
            assert actual.keys()==wanted.keys()|extras.keys(),(label,actual.keys()-wanted.keys()-extras.keys(),wanted.keys()-actual.keys())
            for k,z in wanted.items():
                assert actual[k]==z,(label,q,k,'missing',str(z-actual[k])[:200],'extra',str(actual[k]-z)[:200])
                counts['set_comparisons']+=1;counts['state_memberships']+=len(c['states'])
            if q['op']=='export_comm_safe':
                assert len(extras)==len(c['states']) and all(len(z)==1 for z in extras.values())
                reverse={state_key(c['fields'](s)):s for s in c['states']}
                mapping={int(k[6:]):reverse[next(iter(z))] for k,z in extras.items()}
                assert set(mapping.values())==c['states']
                rows_edges=re.findall(r'^M3_EDGE (\d+) (-?\d+) (\d+) ([01])$',body,re.M)
                original={(mapping[int(s)],c['actions'][int(ac)] if int(ac)>=0 else 'absorbing',mapping[int(t)]) for s,ac,t,ok in rows_edges}
                permitted={(mapping[int(s)],c['actions'][int(ac)] if int(ac)>=0 else 'absorbing',mapping[int(t)]) for s,ac,t,ok in rows_edges if ok=='1'}
                assert original==raw_edges(c),'Native raw labelled edge mismatch'
                assert permitted==safe_edges(c,v),'Native safe labelled edge mismatch'
                counts['labelled_edge_comparisons']+=len(original)
                path=out/q['path'];safe=export_data(path);raw=export_data(Path(str(path)+'.raw.smv'))
                validate_certificate_ids(safe)
                sid={s:i for i,s in mapping.items()}
                assert safe['edges']=={(sid[s],sid[t]) for s,ac,t in permitted}
                assert raw['edges']=={(sid[s],sid[t]) for s,ac,t in original}
                for d in [safe,raw]:
                    assert d['initial']=={sid[s] for s in c['initial']}
                    assert d['term']=={sid[s] for s in c['states'] if c['terminal'](s)}
                    assert d['goal']=={sid[s] for s in goal_states(c)}
                    assert d['ranks']=={sid[s]:v['rank'].get(s,-1) for s in c['states']}
            counts['native_queries']+=1
    for session in meta['native']:compare_case(session['case'],session['label'],session['queries'])
    for perf in meta['performance']:compare_case(perf['case'],perf['label'],[dict(op='show_safe_actions')])
    for rej in meta['rejections']:
        text=(out/(rej['label']+'.stdout.log')).read_text(encoding='utf-8')+(out/(rej['label']+'.stderr.log')).read_text(encoding='utf-8')
        assert re.search(r'M3_ERROR',text) and not parse(text),rej
        assert not (out/'native'/(rej['case']+'_Monolithic.safe.smv')).exists(),rej
    results=[]
    for row in meta['comparisons']:
        c,v,variants=expected(row['case']);want=variants[row['variant']]
        pairs,text=table_edges(out/row['model'],c)
        assert pairs=={(s,t) for s,ac,t in policy_edges(c,row['variant'],v)}
        if row['variant']=='epistemic_progress':assert 'INVAR Certified' in text
        original=commands[row['label']];assert original['original_checker']
        stdout=(out/(row['label']+'.stdout.log')).read_text(encoding='utf-8');stderr=(out/(row['label']+'.stderr.log')).read_text(encoding='utf-8')
        assert not re.search(r'unknown command|syntax error|Parser error|Segmentation',stdout+stderr,re.I)
        actual=values(stdout);assert len(actual)==len(specs(c)),(row['label'],actual)
        # Original mcMc.c trans_is_total intersects reachable_states_bdd when
        # computed. setup always computes it; these models have no fairness.
        tool_total='The Transition relation is total.' in stdout
        assert tool_total==want['total'],(row['label'],'Reachable total',tool_total,want['total'])
        if want['total']:
            assert actual==want['values'],(row['label'],actual,want['values'])
        # For partial ablation relations, retain observed old-tool vacuity;
        # do not treat it as successful certification or change the oracle.
        results.append(dict(**row,actual=actual,independent=want['values'],reachable_total=want['total'],
          tool_reachable_total=tool_total,**{k:v for k,v in want.items() if k not in ['values','total']},
          claim_eligible=want['total'] and want['observation_uniform'] and actual[:3]==[True,True,False] and actual[5]))
    for row in meta['source_checks']:
        stdout=(out/(row['label']+'.stdout.log')).read_text(encoding='utf-8')
        assert values(stdout)==frozen['models'][row['case']]['variants']['raw']['values']
        assert 'The Transition relation is total.' in stdout
    performance=[]
    for name in sorted({p['case'] for p in meta['performance']}):
        rows=[]
        for p in [p for p in meta['performance'] if p['case']==name]:
            timing={k:float(v) for k,v in re.findall(r'^(\w+)=([\d.]+)$',(out/(p['label']+'.time.txt')).read_text(),re.M)}
            raw=(out/(p['label']+'.stdout.log')).read_text(encoding='utf-8')+(out/(p['label']+'.stderr.log')).read_text(encoding='utf-8')
            for key,field in [('bdd_peak_nodes','Peak number of nodes'),('bdd_peak_live','Peak number of live nodes'),('bdd_current_nodes','Number of BDD and ADD nodes')]:
                matches=re.findall(re.escape(field)+r': (\d+)',raw);assert matches,(p,key)
                timing[key]=int(matches[-1])
            assert timing['exit_code']==0
            rows.append(dict(label=p['label'],**timing))
        c,v,_=expected(name)
        assert len(rows)==(1 if meta['mode']=='smoke' else 3)
        performance.append(dict(case=name,**c['parameters'],domain=len(c['states']),winning=len(v['rank']),
          raw_edges=len(raw_edges(c)),safe_edges=len(safe_edges(c,v)),initial_bound=max(v['rank'][s] for s in c['initial']),
          wall_median=statistics.median(r['wall_seconds'] for r in rows),wall_min=min(r['wall_seconds'] for r in rows),wall_max=max(r['wall_seconds'] for r in rows),
          user_median=statistics.median(r['user_seconds'] for r in rows),system_median=statistics.median(r['system_seconds'] for r in rows),
          rss_max_kib=max(r['max_rss_kb'] for r in rows),bdd_peak_nodes=max(r['bdd_peak_nodes'] for r in rows),bdd_peak_live=max(r['bdd_peak_live'] for r in rows),samples=rows))
    if meta['mode']=='full':
        assert set(s['case'] for s in meta['native'])==set(NAMES)
        assert len(meta['performance'])==54 and len(meta['source_checks'])==18
    summary=dict(status='PASS' if meta['mode']=='full' else 'SMOKE_PASS_ONLY',run_id=a.run_id,**counts,
      core_cases=len({s['case'] for s in meta['native'] if s['case'] in CORE}),scale_cases=len(performance),
      original_checker_comparisons=len(results),original_checker_source_runs=len(meta['source_checks']),
      export_refusals=len(meta['rejections']),protected_files=len(protected),results=results,performance=performance,
      evidence_window=dict(start=meta['started_at'],finish=meta['finished_at']),
      source='Unchanged M3 native tool and separate original MCTK; explicitly generated ablations')
    save(out/'summary.json',summary)
    cols=['case','variant','R1','R2','R3','R4','R5','R6','D1','reachable_total','tool_reachable_total','observation_uniform','reachable','edges','claim_eligible']
    with (out/'specification_results.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=cols);w.writeheader()
        for r in results:
            obj={k:r[k] for k in cols if k in r};obj.update(dict(zip(['R1','R2','R3','R4','R5','R6','D1'],r['actual'])));w.writerow(obj)
    save(out/'resource_results.json',performance)
    print(summary['status'],':',len(results),'policy/CTL comparisons;',len(performance),'scale points;',len(protected),'old files unchanged',flush=True)
if __name__=='__main__':main()
