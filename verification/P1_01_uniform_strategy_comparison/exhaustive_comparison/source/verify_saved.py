"""Read-only independent checks of the generated P1-01 mathematics artifacts.

Uses sets and pre-goal bad-cycle/backward closure, not the producer DFS.
No imported producer module, network, compiler, MCTK, or historic input writes.
"""
from pathlib import Path
from itertools import product
from collections import Counter
import hashlib
import json

ROOT=Path(__file__).resolve().parents[1]
res=json.loads((ROOT/'results.json').read_text(encoding='utf-8'))
saved=json.loads((ROOT/'counterexamples.json').read_text(encoding='utf-8'))
S={0,1,2}; N={0,1}; goal={2}
parts=((0,0,0),(0,0,1),(0,1,0),(0,1,1),(0,1,2))
actual={v['id']:v for v in saved['differences']}
assert len(actual)==len(saved['differences'])
expected_diffs=set()
expected_excluded=[]
by_partition={''.join(map(str,o)):Counter() for o in parts}
policy_count=0
compared=0
excluded=0

def setof(m):
    return {s for s in S if m & (1<<s)}

def maskof(B):
    return sum(1<<s for s in B)

for code in range(4096):
    T={(s,a):setof((code >> (3*(2*s+a))) & 7) for s in N for a in (0,1)}
    total=all(T[s,0] or T[s,1] for s in N)
    for obs in parts:
        key=''.join(map(str,obs))
        c=by_partition[key]
        c['enumerated']+=1
        c['no_original_deadlock']+=bool(total)
        if obs[2] in obs[:2]:
            c['excluded_terminal_not_observable']+=1
            continue
        c['terminal_observable']+=1
        ident=key+f'-{code:04d}'
        C={s:{t for t in S if obs[t]==obs[s]} for s in S}
        policies=[p for p in product((0,1),repeat=2)
                  if (obs[0]!=obs[1] or p[0]==p[1]) and all(T[s,p[s]] for s in N)]
        if not policies:
            excluded+=1
            c['excluded_no_global_legal_uniform_policy']+=1
            c['excluded_with_original_deadlock']+=not total
            c['excluded_total_but_no_common_action']+=bool(total)
            expected_excluded.append(dict(id=ident,table_id=code,observation=list(obs),
                reason='DEADLOCK' if not total else 'NO_COMMON_ENABLED_ACTION'))
            continue
        compared+=1
        policy_count+=len(policies)
        c['compared']+=1
        c['policy_instances']+=len(policies)
        layers=[set(goal)]
        while True:
            nxt=layers[-1] | {s for s in N if any(all(t in N and T[t,a] and T[t,a]<=layers[-1]
                for t in C[s]) for a in (0,1))}
            if nxt==layers[-1]:break
            layers.append(nxt)
        W=layers[-1]
        ranks={s:next((k for k,X in enumerate(layers) if s in X),None) for s in S}
        permit=[[],[],[]]
        for s in W-goal:
            k=ranks[s]
            permit[s]=[a for a in (0,1) if all(T[t,a] and T[t,a]<=layers[k-1] for t in C[s])]
        point=set(goal); robust=set(goal); win_actions=[set(),set(),set()]
        policy_witnesses=[]
        for p in policies:
            # With two pre-goal states, all simple directed cycles are the two
            # self-loops and the length-two cycle. Reachability of any such cycle
            # or deadlock is exactly the existence of an unsuccessful maximal path.
            bad={s for s in N if not T[s,p[s]] or s in T[s,p[s]]}
            if 1 in T[0,p[0]] and 0 in T[1,p[1]]:bad |= N
            while True:
                nxt=bad | {s for s in N if T[s,p[s]] & bad}
                if nxt==bad:break
                bad=nxt
            win=S-bad
            point |= win
            policy_robust=set(goal)
            for s in N:
                if C[s]<=win:
                    robust.add(s)
                    policy_robust.add(s)
                    win_actions[s].add(p[s])
            policy_witnesses.append(dict(policy=list(p),pointwise_winning=sorted(win),
                whole_class_winning=sorted(policy_robust)))
        beliefs=[setof(m) for m in range(1,8) if len({obs[s] for s in setof(m)})==1]
        BW={frozenset(B) for B in beliefs if B<=goal}
        belief_layers=[sorted(maskof(B) for B in BW)]
        while True:
            new=set(BW)
            for B in beliefs:
                if B<=goal:continue
                for a in (0,1):
                    if not all(T[s,a] for s in B):continue
                    image=set().union(*(T[s,a] for s in B))
                    succ={frozenset(image&C[t]) for t in image}
                    if succ and succ<=BW:new.add(frozenset(B))
            if new==BW:break
            BW=new
            belief_layers.append(sorted(maskof(B) for B in BW))
        recall={s for s in S if frozenset(C[s]) in BW}
        wacts=[sorted(x) for x in win_actions]
        invariant=obs[0]!=obs[1] or all(bool(T[0,a])==bool(T[1,a]) for a in (0,1))
        all_enabled=all(T[s,a] for s in N for a in (0,1))
        c['availability_invariant']+=invariant
        c['all_actions_enabled']+=all_enabled
        c['full_initial_coverage_I_equal_R']+=W==S
        c['W_equals_pointwise_current']+=W==point
        c['W_equals_whole_class_current']+=W==robust
        c['W_equals_whole_class_recall']+=W==recall
        c['whole_class_current_equals_recall']+=robust==recall
        c['permit_equals_all_whole_class_current_winning_actions']+=permit==wacts
        c['availability_invariant_W_differs_whole_class_current']+=invariant and W!=robust
        c['availability_invariant_W_differs_whole_class_recall']+=invariant and W!=recall
        c['availability_invariant_current_differs_recall']+=invariant and robust!=recall
        c['all_actions_enabled_W_differs_whole_class_current']+=all_enabled and W!=robust
        c['all_actions_enabled_W_differs_whole_class_recall']+=all_enabled and W!=recall
        c['all_actions_enabled_current_differs_recall']+=all_enabled and robust!=recall
        reasons=[]
        if W!=point:reasons.append('W_VS_POINTWISE_CURRENT')
        if W!=robust:reasons.append('W_VS_WHOLE_CLASS_CURRENT')
        if W!=recall:reasons.append('W_VS_WHOLE_CLASS_RECALL')
        if robust!=recall:reasons.append('WHOLE_CLASS_CURRENT_VS_RECALL')
        if permit!=wacts:reasons.append('PERMIT_VS_OTHER_WINNING_POLICY_ACTIONS')
        if reasons:
            expected_diffs.add(ident)
            row=actual[ident]
            expected_row=dict(id=ident,table_id=code,observation=list(obs),
                transition_masks=[maskof(T[s,a]) for s in (0,1) for a in (0,1)],
                reasons=reasons,availability_invariant=invariant,W=sorted(W),
                pointwise_current_winning=sorted(point),whole_class_current_winning=sorted(robust),
                whole_class_recall_winning=sorted(recall),layers=[sorted(X) for X in layers],
                rank=[ranks[s] for s in range(3)],permit=permit,
                all_whole_class_current_winning_actions=wacts,
                policy_witnesses=policy_witnesses,belief_layers=belief_layers)
            assert row==expected_row, ('saved discrepancy row mismatch',ident)
        assert W<=robust<=recall
        if obs==(0,1,2):assert W==point==robust==recall

assert expected_diffs==set(actual)
assert saved['excluded_terminal_visible_instances']==expected_excluded
assert len({x['id'] for x in expected_excluded})==excluded
assert res['unsupported_visible_models_count']==excluded
independent_partition={k:dict(sorted(c.items())) for k,c in by_partition.items()}
assert res['by_partition']==independent_partition
counts=Counter()
for c in independent_partition.values():counts.update(c)
assert res['counts']==dict(sorted(counts.items()))
assert compared==counts['compared']
assert excluded==counts['excluded_no_global_legal_uniform_policy']
assert policy_count==counts['policy_instances']
assert hashlib.sha256((ROOT/'source/enumerate_models.py').read_bytes()).hexdigest()==res['source_sha256']
assert len(expected_diffs)==res['differences_count']
print(json.dumps(dict(status='PASS',compared_models=compared,policy_instances=policy_count,
    all_saved_discrepancies_verified=len(expected_diffs),missing_discrepancies=0,spurious_discrepancies=0,
    source_hash='PASS',saved_model_identity_fields='PASS',all_policy_witnesses='PASS',
    all_belief_layers='PASS',excluded_model_ids_and_reasons_verified=excluded,
    complete_partition_statistics='PASS',complete_subset_statistics='PASS',
    recomputed_counts=dict(sorted(counts.items())),recomputed_by_partition=independent_partition,
    method='independent set construction and pre-goal cycle/backward closure'),indent=2))
