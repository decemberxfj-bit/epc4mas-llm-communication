"""Independently compare saved M6.2 C sets/edges, CTL, path completeness and timings."""
from pathlib import Path
from itertools import permutations
from math import factorial
from collections import defaultdict
import argparse,csv,json,re,statistics
from m6_2_cases import NAMES,REPRESENTATIVES,expected,specs
from m6_2_io import ROOT,sha,save
from m4_cases import policy_edges
from m3_cases import classify,raw_edges,safe_edges,goal_states
from m2_cases import serialized
from m1_cases import predecessors
from verify_m1 import state_key,parse_queries
from verify_m3 import parse,export_data,validate_certificate_ids

def keys(c,states):return {state_key(c['fields'](s)) for s in states}
def truth_values(text):return [v=='TRUE' for v in re.findall(r'^(TRUE|FALSE)\s*$',text,re.M)]
def load(p):return json.loads(p.read_text(encoding='utf-8'))

def comparison(c,path):
    data=load(Path(str(path)+'.mapping.json'));reverse={state_key(c['fields'](s)):s for s in c['states']}
    mapping={int(k):reverse[state_key(v)] for k,v in data.items()};assert set(mapping.values())==c['states']
    assert set(mapping)==set(range(len(c['states'])))
    text=path.read_text(encoding='utf-8')
    pairs={(mapping[int(s)],mapping[int(t)]) for s,t in re.findall(r'\(sid = (\d+) & next\(sid\) = (\d+)\)',text)}
    initial={mapping[int(s)] for s in re.findall(r'sid = (\d+)',re.search(r'^INIT (.*)$',text,re.M)[1])};assert initial==c['initial']
    for name,states in {'Term':{s for s in c['states'] if c['terminal'](s)},'Goal':goal_states(c),**c['diagnostic']}.items():
        selected={mapping[int(s)] for s in re.findall(r'sid = (\d+)',re.search(r'^  '+name+r' := (.*);$',text,re.M)[1])}
        assert selected==states,(path,name)
    assert re.findall(r'^SPEC (.*)$',text,re.M)==[f for k,f in specs(c)]
    return pairs,text

def all_initial_paths(c,labelled):
    # A separate graph traversal of actual native edges; no winning operator.
    succ=defaultdict(list)
    for s,a,t in labelled:succ[s].append((a,t))
    paths=[]
    def visit(s,states,actions):
        if c['terminal'](s):
            assert c['goal'](s);paths.append(dict(states=[c['fields'](t) for t in states],actions=actions));return
        assert succ[s],'Non-success deadlock in native reachable graph'
        for a,t in sorted(succ[s],key=str):
            assert t not in states,'Cycle in native permitted graph'
            visit(t,states+[t],actions+[a])
    for s in c['initial']:visit(s,[s],[])
    lengths=[len(p['actions']) for p in paths]
    assert len(paths)==c['anticipated']['complete_paths']
    assert set(lengths)=={c['anticipated']['initial_bound']}
    if c['parameters']['family']=='curriculum':
        orders={tuple(int(a.split('_')[1]) for a in p['actions'] if a.startswith('learn_')) for p in paths}
        assert orders==set(permutations(range(c['parameters']['n'])))
    else:
        h={s['latent'] for p in paths for s in p['states'] if s['phase']=='pending'}
        assert h=={f'h{j}' for j in range(c['parameters']['branches'])}
        assert all('repair' in p['actions'] and not any(a.startswith('fix_') for a in p['actions']) for p in paths)
    return dict(count=len(paths),shortest=min(lengths),longest=max(lengths),paths=paths)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run-id',required=True);a=p.parse_args();assert re.fullmatch(r'[A-Za-z0-9_-]+',a.run_id)
    out=ROOT/'results/m6'/a.run_id;meta=load(out/'execution.json');pre=ROOT/'results/m6/m6-2-preimplementation'
    for rel,h in meta['input_sha256'].items():assert sha(ROOT/rel)==h,('Input differs',rel)
    fixed_path=ROOT/'models/m6_2/expected_before_run.json';assert sha(fixed_path)==load(pre/'freeze.json')['expected_sha256']
    fixed=load(fixed_path)
    for rel,h in fixed['inputs'].items():assert sha(ROOT/rel)==h,('Frozen input differs',rel)
    protected=load(pre/'protected_before.json');count_old=0
    for rel,h in protected.items():
        if (ROOT/rel).is_file():assert sha(ROOT/rel)==h,('Old evidence differs',rel);count_old+=1
        else:assert meta['protection_mode']=='reader_present_files' and rel in meta['omitted_old_files']
    for rel,h in load(pre/'previous_package_identity.json').items():
        if (ROOT/rel).is_file():assert sha(ROOT/rel)==h,rel
        else:assert meta['protection_mode']=='reader_present_files',rel
    assert count_old==meta['protected_present']
    for rel,h in meta['raw_sha256'].items():assert sha(out/rel)==h,('Raw output differs',rel)
    assert meta['new_HTTP']==meta['real_llm_runs']==0 and meta['C_changed'] is False
    commands={x['label']:x for x in meta['commands']}
    for row in commands.values():
        assert not row.get('timed_out_or_interrupted')
        assert row['returncode']==0 if row['success_expected'] else row['returncode'] in [0,1]
    capacity=load(ROOT/'results/m6/m6-2-capacity-observation/observation.json')['action_limit']
    names={r['case'] for r in meta['source_checks']};cases={n:expected(n) for n in names}
    for name,(c,v,variants) in cases.items():
        f=fixed['models'][name]
        assert serialized(c,c['states'])==f['domain'] and serialized(c,c['initial'])==f['initial']
        assert [serialized(c,z) for z in v['layers']]==f['layers'] and variants==f['variants']
        assert v['initial_covered']==f['initial_covered'] and v['local_valid']==f['local_valid']
        assert len(c['states'])==f['analytic_states']
    counts=dict(native_queries=0,set_comparisons=0,state_memberships=0,labelled_edge_comparisons=0,primitive_queries=0)
    paths={}
    def native(name,label,qs,check_paths=False):
        c,v,variants=cases[name];f=fixed['models'][name]
        text=(out/(label+'.stdout.log')).read_text(encoding='utf-8');errors=(out/(label+'.stderr.log')).read_text(encoding='utf-8')
        assert not re.search(r'M[123]_ERROR|unknown command|syntax error|Segmentation|aborting',text+errors,re.I),(label,errors[-1200:])
        rows=parse(text);assert len(rows)==len(qs),(label,len(rows),len(qs))
        for q,row in zip(qs,rows):
            assert row['command']==q['op'];body=row['body'];actual=row['sets'];want={'DOMAIN':keys(c,c['states'])}
            assert 'M3_LOCAL_VALID '+str(v['local_valid']).upper()+'\n' in body
            assert 'M3_INITIAL_COVERED '+str(v['initial_covered']).upper()+'\n' in body
            if q['op']=='check_comm_action':
                selected={s for s in c['states'] if c['fields'](s)['phase']==('pending' if c['parameters']['family']=='repair' else 'learning')}
                reasons,worlds,posts=classify(c,v,q['action'],selected);want['SELECTED']=keys(c,selected)
                want.update({'REASON_'+key:keys(c,z) for key,z in reasons.items()})
                want.update({f'WITNESS_WORLD_{c["agents"].index(i)}_{k}':keys(c,z) for (i,k),z in worlds.items()})
                want.update({f'WITNESS_POST_{c["agents"].index(i)}_{k}':keys(c,z) for (i,k),z in posts.items()})
            else:
                want.update(INITIAL=keys(c,c['initial']),Winning=keys(c,v['rank']))
                previous=set()
                for k,z in enumerate(v['layers']):want['RANK_'+str(k)]=keys(c,z-previous);previous=z
                for i,agent in enumerate(c['agents']):
                    for j,action in enumerate(c['actions']):
                        assert serialized(c,v['allowed'][agent,action])==f['allowed'][agent][action]
                        want[f'SAFE_{i}_{j}']=keys(c,v['allowed'][agent,action])
            extras={key:z for key,z in actual.items() if key.startswith('STATE_')}
            assert actual.keys()==want.keys()|extras.keys(),(label,actual.keys()-want.keys()-extras.keys(),want.keys()-actual.keys())
            for key,states in want.items():
                assert actual[key]==states,(label,q,key,'missing',str(states-actual[key])[:180],'extra',str(actual[key]-states)[:180])
                counts['set_comparisons']+=1;counts['state_memberships']+=len(c['states'])
            if q['op']=='export_comm_safe':
                assert len(extras)==len(c['states']) and all(len(z)==1 for z in extras.values())
                reverse={state_key(c['fields'](s)):s for s in c['states']}
                mapping={int(key[6:]):reverse[next(iter(z))] for key,z in extras.items()}
                assert set(mapping.values())==c['states']
                labelled=re.findall(r'^M3_EDGE (\d+) (-?\d+) (\d+) ([01])$',body,re.M)
                raw={(mapping[int(s)],c['actions'][int(ac)] if int(ac)>=0 else 'absorbing',mapping[int(t)]) for s,ac,t,ok in labelled}
                permitted={(mapping[int(s)],c['actions'][int(ac)] if int(ac)>=0 else 'absorbing',mapping[int(t)]) for s,ac,t,ok in labelled if ok=='1'}
                assert raw==raw_edges(c) and permitted==safe_edges(c,v),(label,'Labelled relation differs')
                counts['labelled_edge_comparisons']+=len(raw)
                path=out/q['path'];safe=export_data(path);original=export_data(Path(str(path)+'.raw.smv'));validate_certificate_ids(safe)
                sid={s:i for i,s in mapping.items()}
                for d in [safe,original]:
                    assert d['initial']=={sid[s] for s in c['initial']}
                    assert d['term']=={sid[s] for s in c['states'] if c['terminal'](s)}
                    assert d['goal']=={sid[s] for s in goal_states(c)}
                    assert d['ranks']=={sid[s]:v['rank'].get(s,-1) for s in c['states']}
                assert safe['edges']=={(sid[s],sid[t]) for s,ac,t in permitted}
                assert original['edges']=={(sid[s],sid[t]) for s,ac,t in raw}
                if check_paths:paths[name]=all_initial_paths(c,permitted)
            counts['native_queries']+=1
    for session in meta['native']:native(session['case'],session['label'],session['queries'],session['partition']=='Monolithic')
    for session in meta['performance']:
        if not session.get('capacity_rejected'):native(session['case'],session['label'],[dict(op='show_safe_actions')])
    capacity_names={n for n in names if len(cases[n][0]['actions'])>capacity}
    for row in meta['capacity_rejections']+ [r for r in meta['performance'] if r.get('capacity_rejected')]:
        assert row['case'] in capacity_names
        text=(out/(row['label']+'.stdout.log')).read_text(encoding='utf-8')+(out/(row['label']+'.stderr.log')).read_text(encoding='utf-8')
        assert 'M3_ERROR QUERY_REJECTED' in text and not parse(text),row
        if row.get('path'):assert not (out/row['path']).exists()
    for name in capacity_names:
        assert {r['op'] for r in meta['capacity_rejections'] if r['case']==name}=={'show_safe_actions','export_comm_safe'}
    primitive_fixed=load(ROOT/'models/m6_2/primitive_diagnostics_before_run.json')
    assert sha(ROOT/'models/m6_2/primitive_diagnostics_before_run.json')==load(pre/'primitive_freeze.json')['expected_sha256']
    primitive_results=[]
    for q in meta['primitives']:
        c=cases[q['case']][0];rows=parse_queries((out/(q['label']+'.stdout.log')).read_text(encoding='utf-8'));assert len(rows)==1
        sets,_,_,action,target=rows[0];assert action==q['action'] and target==q['target'] and sets['DOMAIN']==keys(c,c['states'])
        target_states={s for s in c['states'] if c['fields'](s)['phase']=='certified'} if q['action']=='repair' else c['success']
        wanted=predecessors(c,q['action'],target_states);f=next(r for r in primitive_fixed['queries'] if r['case']==q['case'])
        for key,z in wanted.items():assert sets[key]==keys(c,z)=={state_key(x) for x in f['expected'][key]},(q,key)
        counts['primitive_queries']+=1
        primitive_results.append(dict(**q,domain=len(c['states']),**{key:len(z) for key,z in wanted.items()}))
    for q in meta['rejections']:
        text=(out/(q['label']+'.stdout.log')).read_text(encoding='utf-8')+(out/(q['label']+'.stderr.log')).read_text(encoding='utf-8')
        assert 'M3_ERROR' in text and not parse(text),q
        assert not (out/q['path']).exists()
    results=[]
    for row in meta['comparisons']:
        c,v,variants=cases[row['case']];wanted=variants[row['variant']]
        pairs,text=comparison(c,out/row['model']);assert pairs=={(s,t) for s,ac,t in policy_edges(c,row['variant'],v)}
        if row['variant']=='epistemic_progress':assert 'INVAR Certified' in text
        stdout=(out/(row['label']+'.stdout.log')).read_text(encoding='utf-8');stderr=(out/(row['label']+'.stderr.log')).read_text(encoding='utf-8')
        assert not re.search(r'unknown command|syntax error|Segmentation|Parser error',stdout+stderr,re.I)
        actual=truth_values(stdout);assert len(actual)==len(specs(c))==9,(row,actual)
        total='The Transition relation is total.' in stdout
        assert total==wanted['total'] and actual==wanted['values'],(row,actual,wanted)
        assert commands[row['label']]['original_checker']
        results.append(dict(**row,actual=actual,**{k:value for k,value in wanted.items() if k!='values'},
            tool_total=total,claim_eligible=total and wanted['observation_uniform'] and actual[:3]==[True,True,False]))
    for row in meta['source_checks']:
        text=(out/(row['label']+'.stdout.log')).read_text(encoding='utf-8')
        assert truth_values(text)==fixed['models'][row['case']]['variants']['raw']['values'] and 'The Transition relation is total.' in text
    resources=[]
    for name in sorted(names):
        samples=[]
        for row in [r for r in meta['performance'] if r['case']==name]:
            timing={k:float(v) for k,v in re.findall(r'^(\w+)=([\d.]+)$',(out/(row['label']+'.time.txt')).read_text(),re.M)}
            text=(out/(row['label']+'.stdout.log')).read_text(encoding='utf-8')+(out/(row['label']+'.stderr.log')).read_text(encoding='utf-8')
            for key,field in [('bdd_peak_nodes','Peak number of nodes'),('bdd_peak_live','Peak number of live nodes'),('bdd_current_nodes','Number of BDD and ADD nodes')]:
                values=re.findall(re.escape(field)+r': (\d+)',text)
                if name in capacity_names:timing[key]=None
                else:assert values,(name,key);timing[key]=int(values[-1])
            assert timing['exit_code'] in ([0,1] if name in capacity_names else [0]);samples.append(dict(label=row['label'],**timing))
        assert len(samples)==(1 if meta['mode']=='smoke' else 3)
        c,v,_=cases[name]
        resources.append(dict(case=name,native_available=name not in capacity_names,parameters=c['parameters'],domain=len(c['states']),winning=len(v['rank']) if name not in capacity_names else None,independent_winning=len(v['rank']),
            actions=len(c['actions']),raw_edges=len(raw_edges(c)),permitted_edges=len(safe_edges(c,v)),initial_covered=v['initial_covered'] if name not in capacity_names else None,
            initial_bound=c['anticipated']['initial_bound'],wall_min=min(r['wall_seconds'] for r in samples),
            wall_median=statistics.median(r['wall_seconds'] for r in samples),wall_max=max(r['wall_seconds'] for r in samples),
            rss_max_kib=max(r['max_rss_kb'] for r in samples),bdd_peak_nodes=None if name in capacity_names else max(r['bdd_peak_nodes'] for r in samples),samples=samples))
    if meta['mode']=='full':
        assert names==set(NAMES) and len(meta['source_checks'])==35 and len(results)==127
        assert len(meta['performance'])==105 and len(paths)==27 and len(meta['rejections'])==5
        assert sum(p['count'] for p in paths.values())==150 and len(meta['primitives'])==4
        assert len(capacity_names)==3 and len(meta['capacity_rejections'])==6
        for n in REPRESENTATIVES:assert {s['partition'] for s in meta['native'] if s['case']==n}=={'Monolithic','Threshold','Iwls95CP'}
    summary=dict(status='PASS_WITH_CAPACITY_BOUNDARY' if meta['mode']=='full' else 'SMOKE_PASS_ONLY',run_id=a.run_id,models=len(names),**counts,
        native_supported_models=len(names-capacity_names),capacity_boundary_models=sorted(capacity_names),capacity_limit=capacity,capacity_rejected_commands=len(meta['capacity_rejections'])+sum(r.get('capacity_rejected',False) for r in meta['performance']),native_exported_models=len(paths),refused_initial_models=len(meta['rejections']),original_checker_comparisons=len(results),
        original_checker_source_runs=len(meta['source_checks']),direct_SPEC_evaluations=9*(len(results)+len(meta['source_checks'])),
        permitted_initial_state_paths=sum(p['count'] for p in paths.values()),protected_files=count_old,
        results=results,resources=resources,primitive_results=primitive_results,
        new_HTTP=0,real_llm_runs=0,C_changed=False,M6_overall_status='IN_PROGRESS',
        start=meta['started_at'],finish=meta['finished_at'],scope='New finite symbolic models; unchanged M3 C and independent original checker; no student learning experiment')
    save(out/'summary.json',summary);save(out/'ALL_PERMITTED_PATHS.json',paths);save(out/'resource_results.json',resources)
    with (out/'specification_results.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['case','variant','spec_id','formula','expected','actual','total','observation_uniform','claim_eligible','model','log'])
        for row in results:
            c=cases[row['case']][0]
            for (key,formula),value in zip(specs(c),row['actual']):
                w.writerow([row['case'],row['variant'],key,formula,fixed['models'][row['case']]['variants'][row['variant']]['values'][[k for k,f in specs(c)].index(key)],value,row['total'],row['observation_uniform'],row['claim_eligible'],row['model'],row['label']+'.stdout.log'])
    print(summary['status'],':',len(names),'models;',summary['direct_SPEC_evaluations'],'direct SPEC;',summary['permitted_initial_state_paths'],'complete native state paths;',count_old,'old files unchanged.',flush=True)
if __name__=='__main__':main()
