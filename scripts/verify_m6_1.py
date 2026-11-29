"""Independently verify saved M6.1 records; no new prepare(), C or HTTP calls."""
from pathlib import Path
from itertools import combinations,product
from math import comb,fsum,isfinite
from datetime import datetime,timezone,timedelta
from collections import Counter
import argparse,hashlib,json,re,sys
ROOT=Path(__file__).resolve().parents[1]
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def close(x,y,tol=1e-10):assert isfinite(x) and abs(x-y)<tol,(x,y)
def check_interval(bounds,k,n,alpha=.05):
    low,high=bounds;assert 0<=low<=k/n<=high<=1
    if k==0:close(low,0);close(high,1-(alpha/2)**(1/n))
    elif k==n:close(high,1);close(low,(alpha/2)**(1/n))
    if k>0:close(fsum(comb(n,j)*low**j*(1-low)**(n-j) for j in range(k,n+1)),alpha/2)
    if k<n:close(fsum(comb(n,j)*high**j*(1-high)**(n-j) for j in range(k+1)),alpha/2)
def enumerated_p(b,c):
    assignments=list(product((0,1),repeat=b+c))
    return sum(min(sum(x),len(x)-sum(x))<=min(b,c) for x in assignments)/len(assignments)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run-id',required=True);p.add_argument('--write',action='store_true')
    a=p.parse_args();assert re.fullmatch(r'[A-Za-z0-9_-]+',a.run_id)
    out=ROOT/'results/m6'/a.run_id;ex=load(out/'execution.json');summary=load(out/'summary.json')
    assert summary['status']=='PASS'
    assert all(ex[k]==summary[k]==0 for k in ['new_HTTP','new_C_queries','new_CTL','committed_messages'])
    for rel,h in ex['inputs'].items():assert sha(ROOT/rel)==h,('Input identity',rel)
    for rel,h in load(out/'output_identity.json').items():assert sha(out/rel)==h,('Output identity',rel)
    pre=ROOT/'results/m6/m6-1-preimplementation';freeze=load(pre/'freeze.json')
    for rel,h in freeze['inputs'].items():assert sha(ROOT/rel)==h,rel
    present=0
    for rel,h in load(pre/'protected_before.json').items():
        if (ROOT/rel).is_file():assert sha(ROOT/rel)==h,rel;present+=1
        else:assert ex['protection_mode']=='reader_present_files' and rel in ex['omitted_old_files'],rel
    assert present==ex['protected_present']==summary['protected_files']
    for rel,h in load(pre/'previous_package_identity.json').items():
        if (ROOT/rel).is_file():assert sha(ROOT/rel)==h,rel
        else:assert ex['protection_mode']=='reader_present_files',rel
    protocol=load(ROOT/'models/m6/protocol.json');data=load(ROOT/'models/m6/cases.json')
    cert=load(ROOT/protocol['certificate']);contract=load(ROOT/'models/m5/contract.json')
    obs={o['id']:o for o in data['observations']};expected={r['id']:r for r in data['cases']}
    records=load(out/'cases.actual.json');actual={r['id']:r for r in records}
    assert len(actual)==len(records)==len(expected) and set(actual)==set(expected)
    all_states={sid for o in obs.values() for sid in o['state_ids']}
    assert all_states=={int(s) for s,v in cert['states'].items() if not v['fields']['terminated']}
    edges={tuple(e) for e in cert['permitted_edges']};families=Counter();accepted=Counter()
    for oid,o in obs.items():
        assert all([cert['states'][str(s)]['fields'][f] for f in protocol['observation_fields']]==[o['fields'][f] for f in protocol['observation_fields']] for s in o['state_ids'])
        library=o['content_library']
        subsets={tuple(c) for size in range(1,len(library)+1) for c in combinations(library,size)}
        observed=[tuple(c['actions']) for c in expected.values() if c['observation']==oid and c['family']=='clean']
        assert len(observed)==len(subsets) and set(observed)==subsets,('Subset coverage',oid)
    for cid,c in expected.items():
        o=obs[c['observation']];r=actual[cid];v=r['actual'];families[c['family']]+=1
        assert r['family']==c['family'] and r['observation']==o['id']
        independent=all(a in cert['allowed'][str(s)] for s in o['state_ids'] for a in (c['actions'] or [])) if c['actions'] else False
        assert c['expected_accept']==r['expected_accept']==independent
        assert v['code']!='UNEXPECTED_EXCEPTION' and v['accepted']==independent and r['passed'],cid
        if c['actions']:
            obj=json.loads(c['raw'])
            assert 0<len(obj['alternatives'])<=contract['limits']['max_alternatives']
        if v['accepted']:
            accepted[c['family']]+=1
            chosen=min(c['actions'],key=protocol['actions'].index)
            assert v['action']==chosen and v['interpretations']==c['actions'] and v['text']==contract['canonical_text'][chosen]
            s=o['representative'];n=v['next_sid']
            assert (s,chosen,n) in edges
            assert v['rank_before']==cert['states'][str(s)]['rank']
            assert 0<=v['rank_after']==cert['states'][str(n)]['rank']<v['rank_before']
        if c['family'] in protocol['preserve_families']:
            base=actual[c['base']]['actual'];assert v==base,(cid,'Preserving mutation changed preparation')
    worlds=load(out/'observation_worlds.json');seen=set()
    for r in worlds:
        c=expected[r['id']];o=obs[c['observation']];s=r['sid'];v=r['actual']
        assert c['family']=='clean' and s in o['state_ids'] and r['passed']
        key=(r['id'],s);assert key not in seen;seen.add(key)
        signature=lambda x:{k:y for k,y in x.items() if k not in {'rank_before','rank_after','next_sid'}}
        assert signature(v)==signature(actual[r['id']]['actual'])
        if v['accepted']:
            assert (s,v['action'],v['next_sid']) in edges
            assert 0<=v['rank_after']==cert['states'][str(v['next_sid'])]['rank']<v['rank_before']==cert['states'][str(s)]['rank']
    assert seen=={(cid,s) for cid,c in expected.items() if c['family']=='clean' for s in obs[c['observation']]['state_ids']}
    cf=load(out/'single_value_counterfactual.json');assert len({r['id'] for r in cf})==len(cf)
    assert {r['id'] for r in cf}=={cid for cid,c in expected.items() if c['family']=='clean'}
    for r in cf:
        c=expected[r['id']];o=obs[c['observation']];selected=min(c['actions'],key=protocol['actions'].index)
        assert r['actions']==c['actions'] and r['chosen']==selected and r['all_accept']==c['expected_accept']
        assert r['single_accept']==(selected in cert['allowed'][str(o['representative'])])
        assert r['omitted_unpermitted']==[a for a in c['actions'] if a not in cert['allowed'][str(o['representative'])]]
    assert summary['ablation']==dict(clean_cases=len(cf),all_accept=sum(r['all_accept'] for r in cf),single_accept=sum(r['single_accept'] for r in cf),
        single_accept_with_omitted_unpermitted=sum(r['single_accept'] and not r['all_accept'] for r in cf))
    assert summary['cases']==len(records) and summary['world_checks']==len(worlds)
    assert summary['observations']==len(obs) and summary['nonterminal_states']==len(all_states)
    assert summary['families']=={f:dict(total=n,accepted=accepted[f]) for f,n in families.items()}
    pilot=load(out/'pilot_statistics.json');units=load(ROOT/protocol['source_run']/'unit_results.json')
    for group,metrics in pilot['groups'].items():
        selected=[u for u in units if u['group']==group];n=len(selected)
        assert metrics['n']==n==5
        for key,field in [('student_valid','answer_valid'),('proxy_successes','abstract_success')]:
            k=sum(u['result'][field] is True for u in selected)
            if key=='proxy_successes' and group=='no_discussion':assert metrics[key] is None;continue
            assert metrics[key]==k;check_interval(metrics['student_interval' if key=='student_valid' else 'proxy_interval'],k,n)
        autonomous=sum(u['result']['abstract_success'] and u['result']['fallback_deliveries']==0 for u in selected)
        if group!='no_discussion':
            assert metrics['teacher_autonomous_successes']==autonomous;check_interval(metrics['teacher_autonomous_interval'],autonomous,n)
        events=[]
        for u in selected:
            path=ROOT/protocol['source_run']/'units'/u['id']/'events.json'
            if path.exists():events.extend(load(path))
        assert metrics['deliveries']==len(events)
        assert metrics['fallback_deliveries']==sum(e['source']=='system_fallback' for e in events)
        share=metrics['fallback_deliveries']/len(events) if events else None
        assert metrics['fallback_share']==share
    for pair,comparison in zip(pilot['paired_proxy'],protocol['paired_comparisons']):
        left,right=comparison;assert [pair['left'],pair['right']]==comparison
        table=[[0,0],[0,0]]
        for block in range(1,6):
            x=next(u['result']['abstract_success'] for u in units if u['block']==block and u['group']==left)
            y=next(u['result']['abstract_success'] for u in units if u['block']==block and u['group']==right)
            table[int(x)][int(y)]+=1
        assert pair['table']==table
        close(pair['difference'],(table[1][0]-table[0][1])/5)
        close(pair['p_nominal'],enumerated_p(table[1][0],table[0][1]))
    pairs=pilot['paired_proxy'];ordered=sorted(pairs,key=lambda x:x['p_nominal'])
    for i,item in enumerate(ordered):close(item['p_holm'],min(1,max((len(ordered)-j)*ordered[j]['p_nominal'] for j in range(i+1))))
    numeric=load(out/'numeric_checks.json')
    for item in numeric['intervals_n5']:check_interval(item['interval'],item['k'],item['n'],item['alpha'])
    check_interval(numeric['nist_4_of_20_90'],4,20,.10)
    anchors=protocol['statistical_anchors']
    close(numeric['nist_4_of_20_90'][0],anchors['nist_4_of_20_90_lower'],anchors['nist_tolerance'])
    close(numeric['nist_4_of_20_90'][1],anchors['nist_4_of_20_90_upper'],anchors['nist_tolerance'])
    assert numeric['paired_anchors']==[anchors['p_discordant_0_5'],anchors['p_discordant_0_4'],anchors['p_discordant_0_0']]
    assert numeric['holm_example']==[.125,.125]
    result=dict(status='PASS',verified_at=datetime.now(timezone(timedelta(hours=8))).isoformat(),run_id=a.run_id,
        verifier_sha256=sha(Path(__file__)),cases=len(records),world_checks=len(worlds),protected_files=present,
        pilot_units=len(units),new_HTTP=0,new_C_queries=0,new_CTL=0,committed_messages=0,
        scope='Independent finite-set, per-world edge/rank, saved-unit and tail-sum/sign-enumeration checks; no new research population')
    if a.write:
        target=out/'verification.json';assert not target.exists(),'Verification already saved; omit --write for read-only rechecking'
        target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
