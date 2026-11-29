"""Independent total-belief-policy and bounded-path checker; never imports producer.

Only reads the new results and immutable copied P1 baselines. No API/tool/model runs.
"""
from pathlib import Path
from itertools import product
from collections import Counter
import argparse,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
S={0,1,2};N={0,1};G={2}
PARTS=((0,0,0),(0,0,1),(0,1,0),(0,1,1),(0,1,2))
PAIRS=(('W','Win_MM_sameclass'),('Win_MM_sameclass','Win_PR_sameclass'),
 ('Win_PR_sameclass','Win_PR_strong'),('Win_PR_strong','Win_PR_point'),
 ('Win_PR_sameclass','Win_PRclass_legacy'),('W','Win_PR_point'),('W','Win_PR_strong'),('W','Win_PR_sameclass'))
def ss(m):return {s for s in S if m&(1<<s)}
def mm(x):return sum(1<<s for s in x)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def bounded_goal_distance(start,targets,edges,n):
    # Finite stationary graph: any pre-goal path longer than its n non-goal
    # vertices repeats a vertex, hence exhibits a failing infinite extension.
    front={start};depth=0
    while True:
        front-=targets
        if not front:return depth
        if depth>=n:return None
        if any(not edges.get(v,set()) for v in front):return None
        front=set().union(*(edges[v] for v in front));depth+=1

def brute_beliefs(T,o,C,global_rule):
    beliefs=[ss(m) for m in range(1,8) if len({o[t] for t in ss(m)})==1]
    Bids=[mm(B) for B in beliefs];non=[B for B in Bids if B!=4]
    choices={};edges={}
    for B in beliefs:
        bid=mm(B)
        if bid==4:continue
        whole=C[next(iter(B))] if global_rule else B
        choices[bid]=[a for a in (0,1) if all(T[s,a] for s in whole)]
        assert choices[bid]
        edges[bid]={}
        for a in choices[bid]:
            im=set().union(*(T[s,a] for s in B))
            edges[bid][a]=sorted({mm(im&C[t]) for t in im})
    best={B:(0 if B==4 else None) for B in Bids};count=0
    for selected in product(*(choices[B] for B in non)):
        count+=1;p=dict(zip(non,selected))
        graph={B:set(edges[B][p[B]]) for B in non}
        for B in non:
            d=bounded_goal_distance(B,{4},graph,len(non))
            if d is not None and (best[B] is None or d<best[B]):best[B]=d
    won={B for B in Bids if best[B] is not None}
    layers=[sorted(B for B in Bids if best[B] is not None and best[B]<=k) for k in range(max(best[B] for B in won)+1)]
    down={};witness={}
    for B in non:
        down[B]=[a for a in choices[B] if best[B] is not None and all(best[t] is not None and best[t]<best[B] for t in edges[B][a])]
        witness[B]=down[B][0] if down[B] else choices[B][0]
        if best[B] is not None:assert down[B]
    # Verify the stored-type total witness as a whole graph, beyond per-edge rank.
    graph={B:set(edges[B][witness[B]]) for B in non}
    assert all(bounded_goal_distance(B,{4},graph,len(non)) is not None for B in won)
    data=dict(beliefs=Bids,layers=layers,available_actions={str(B):choices[B] for B in non},
      successor_beliefs={str(B):{str(a):v for a,v in edges[B].items()} for B in non},
      ranks={str(B):best[B] for B in Bids},decreasing_actions={str(B):down[B] for B in non},
      total_policy_witness={str(B):witness[B] for B in non})
    return won,data,count

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--results-dir',type=Path,default=ROOT);args=ap.parse_args()
    where=args.results_dir.resolve()
    load=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
    res=load(where/'results.json');allrows=load(where/'models.json');saved=load(where/'counterexamples.json')
    olddir=ROOT/'evidence/p1_baseline';old=load(olddir/'results.json');oldc=load(olddir/'counterexamples.json')
    oldhash={n:digest(olddir/n) for n in ('results.json','counterexamples.json')}
    assert oldhash==res['legacy_reconciliation']['input_sha256']
    rows={r['id']:r for r in allrows};assert len(rows)==len(allrows)
    oldrows={r['id']:r for r in oldc['differences']};oldseen=set();excluded=[]
    counts={k:Counter() for k in ('all','full_observation','merged_nonterminal_observation','availability_invariant','all_actions_enabled')}
    subsets={k:[] for k in counts};oldgroups={''.join(map(str,o)):Counter() for o in PARTS}
    expected_ids=[];diffs=[];policies_checked=0;belief_policies_checked=0
    for code in range(4096):
        T={(s,a):ss((code>>(3*(2*s+a)))&7) for s in N for a in (0,1)}
        total=all(T[s,0] or T[s,1] for s in N)
        for o in PARTS:
            key=''.join(map(str,o));lc=oldgroups[key]
            lc['enumerated']+=1;lc['no_original_deadlock']+=bool(total)
            if o[2] in o[:2]:lc['excluded_terminal_not_observable']+=1;continue
            lc['terminal_observable']+=1;ident=f'{key}-{code:04d}'
            C={s:{t for t in S if o[t]==o[s]} for s in S}
            ps=[p for p in product((0,1),repeat=2) if (o[0]!=o[1] or p[0]==p[1]) and all(T[s,p[s]] for s in N)]
            if not ps:
                lc['excluded_no_global_legal_uniform_policy']+=1;lc['excluded_with_original_deadlock']+=not total
                lc['excluded_total_but_no_common_action']+=bool(total)
                excluded.append(dict(id=ident,table_id=code,observation=list(o),reason='DEADLOCK' if not total else 'NO_COMMON_ENABLED_ACTION'))
                continue
            expected_ids.append(ident);row=rows[ident];policies_checked+=len(ps)
            z=[set(G)]
            while True:
                nxt=z[-1]|{s for s in N if any(all(T[t,a] and T[t,a]<=z[-1] for t in C[s]) for a in (0,1))}
                if nxt==z[-1]:break
                z.append(nxt)
            W=z[-1];rank=[next((k for k,X in enumerate(z) if s in X),None) for s in range(3)]
            permit=[[],[],[]]
            for s in W-G:permit[s]=[a for a in (0,1) if all(T[t,a] and T[t,a]<=z[rank[s]-1] for t in C[s])]
            mp=set(G);mc=set(G);pw=[];wa=[set(),set(),set()]
            for p in ps:
                graph={s:T[s,p[s]] for s in N}
                win={s for s in S if bounded_goal_distance(s,G,graph,2) is not None}
                robust={s for s in S if C[s]<=win};mp|=win;mc|=robust
                for s in robust-G:wa[s].add(p[s])
                pw.append(dict(policy=list(p),pointwise_winning=sorted(win),whole_class_winning=sorted(robust)))
            wa=[sorted(v) for v in wa]
            support,sd,nsp=brute_beliefs(T,o,C,False)
            glob,gd,ng=brute_beliefs(T,o,C,True);belief_policies_checked+=nsp+ng
            pr_old={s for s in S if mm(C[s]) in support}
            point={s for s in S if 1<<s in glob}
            strong={s for s in S if C[s]<=point}
            same={s for s in S if mm(C[s]) in glob}
            inv=o[0]!=o[1] or all(bool(T[0,a])==bool(T[1,a]) for a in (0,1))
            enabled=all(T[s,a] for s in N for a in (0,1))
            if inv:assert same==pr_old
            vals=dict(W=W,Win_MM_sameclass=mc,Win_PR_point=point,Win_PR_strong=strong,Win_PR_sameclass=same,Win_PRclass_legacy=pr_old)
            flags=[a+'__strict_subset__'+b for a,b in PAIRS if vals[a]!=vals[b]]
            expect=dict(id=ident,table_id=code,observation=list(o),transition_masks=[mm(T[s,a]) for s in (0,1) for a in (0,1)],
              availability_invariant=inv,all_actions_enabled=enabled,winning_sets={k:sorted(v) for k,v in vals.items()},
              legacy_pointwise_current_winning=sorted(mp),certificate=dict(layers=[sorted(v) for v in z],rank=rank,permit=permit),
              current_policy_witnesses=pw,all_current_sameclass_winning_actions=wa,global_belief_game=gd,support_belief_game_legacy=sd,discrepancies=flags)
            assert row==expect,('new model mismatch',ident)
            if flags:diffs.append(expect)
            buckets=['all','full_observation' if o==(0,1,2) else 'merged_nonterminal_observation']
            if inv:buckets.append('availability_invariant')
            if enabled:buckets.append('all_actions_enabled')
            for name in buckets:
                subsets[name].append(ident);c=counts[name];c['models']+=1
                for k,v in vals.items():c[k+'_winning_state_memberships']+=len(v);c[k+'_covers_all_original_initial_states']+=v==S
                for a,b in PAIRS:
                    assert vals[a]<=vals[b]
                    c[a+'__equals__'+b]+=vals[a]==vals[b];c[a+'__strict_subset__'+b]+=vals[a]!=vals[b]
            lc['compared']+=1;lc['policy_instances']+=len(ps);lc['availability_invariant']+=inv;lc['all_actions_enabled']+=enabled
            lc['full_initial_coverage_I_equal_R']+=W==S
            lc['W_equals_pointwise_current']+=W==mp;lc['W_equals_whole_class_current']+=W==mc
            lc['W_equals_whole_class_recall']+=W==pr_old;lc['whole_class_current_equals_recall']+=mc==pr_old
            lc['permit_equals_all_whole_class_current_winning_actions']+=permit==wa
            for pre,flag in [('availability_invariant',inv),('all_actions_enabled',enabled)]:
                lc[pre+'_W_differs_whole_class_current']+=flag and W!=mc
                lc[pre+'_W_differs_whole_class_recall']+=flag and W!=pr_old
                lc[pre+'_current_differs_recall']+=flag and mc!=pr_old
            reasons=[]
            if W!=mp:reasons.append('W_VS_POINTWISE_CURRENT')
            if W!=mc:reasons.append('W_VS_WHOLE_CLASS_CURRENT')
            if W!=pr_old:reasons.append('W_VS_WHOLE_CLASS_RECALL')
            if mc!=pr_old:reasons.append('WHOLE_CLASS_CURRENT_VS_RECALL')
            if permit!=wa:reasons.append('PERMIT_VS_OTHER_WINNING_POLICY_ACTIONS')
            if reasons:
                oldrow=dict(id=ident,table_id=code,observation=list(o),transition_masks=expect['transition_masks'],reasons=reasons,
                    availability_invariant=inv,W=sorted(W),pointwise_current_winning=sorted(mp),whole_class_current_winning=sorted(mc),
                    whole_class_recall_winning=sorted(pr_old),layers=expect['certificate']['layers'],rank=rank,permit=permit,
                    all_whole_class_current_winning_actions=wa,policy_witnesses=pw,belief_layers=sd['layers'])
                assert oldrow==oldrows[ident],('legacy row mismatch',ident);oldseen.add(ident)
    assert [r['id'] for r in allrows]==expected_ids
    assert saved==dict(models=diffs)
    assert res['all_discrepant_models']==len(diffs)
    assert res['statistics']=={k:dict(sorted(c.items())) for k,c in counts.items()}
    assert res['subset_model_ids']==subsets
    assert oldseen==set(oldrows)
    assert oldgroups==old['by_partition']
    oldtot=Counter()
    for c in oldgroups.values():oldtot.update(c)
    assert dict(oldtot)==old['counts']
    assert excluded==oldc['excluded_terminal_visible_instances']
    assert digest(ROOT/'source/enumerate_aligned.py')==res['source_sha256']
    init=load(ROOT/'witness_initialization.json')
    assert init['point_initial_memory_masks']=={'0':1,'1':2,'2':4}
    assert init['sameclass_initial_memory_by_partition']=={'001':{'0':3,'1':3,'2':4},'012':{'0':1,'1':2,'2':4}}
    assert init['counterfactual_start_preserves_point_initial_memory'] is True
    assert init['strong_uses_separately_chosen_strategies'] is True
    assert init['empty_or_off_model_history_action_rule']=='any action enabled throughout the current original observation class; bot at terminal'
    assert all(digest(olddir/n)==h for n,h in oldhash.items())
    print(json.dumps(dict(status='PASS',method='enumerate total finite belief policies; bounded-path cycle/deadlock oracle; no producer import',
      compared_models=len(expected_ids),current_policy_instances=policies_checked,total_belief_policy_instances=belief_policies_checked,
      all_new_model_fields_and_witnesses='PASS',all_new_discrepancies=len(diffs),missing_or_extra_discrepancies=0,
      old_saved_rows_reconciled=len(oldseen),old_excluded_ids_reconciled=len(excluded),old_statistics='PASS',
      new_partition_subset_statistics='PASS',initial_memory_conventions='PASS',source_identity='PASS',old_evidence_unchanged=True,
      new_mctk_runs=0,new_llm_api_calls=0),indent=2))

if __name__=='__main__':main()
