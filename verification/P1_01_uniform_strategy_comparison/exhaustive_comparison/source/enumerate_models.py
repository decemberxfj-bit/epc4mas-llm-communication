"""P1-01 finite mathematical comparison. Python standard library, no network/tool calls.

This is not an implementation/re-run of Alechina RB+-ATSEL_c or of MCTK.
All masks are subsets of R={0,1,2}; 2 is the absorbing successful terminal.
"""
from __future__ import annotations
import argparse
from collections import Counter
from itertools import product
from pathlib import Path
import hashlib
import json

R = 7
G = 4
PARTITIONS = ((0,0,0),(0,0,1),(0,1,0),(0,1,1),(0,1,2))

def members(mask):
    return [s for s in range(3) if mask & (1 << s)]

def classes(obs):
    return tuple(sum(1 << t for t in range(3) if obs[t] == obs[s]) for s in range(3))

def decode_table(table_id):
    digits = [(table_id >> (3*i)) & 7 for i in range(4)]
    return ((digits[0], digits[1]), (digits[2], digits[3]), (0,0))

def allpost(T, a, X):
    return sum(1 << s for s in (0,1) if T[s][a] and not T[s][a] & ~X)

def certificate(T, obs):
    cl = classes(obs)
    layers = [G]
    while True:
        X = layers[-1]
        added = 0
        for a in (0,1):
            safe = allpost(T,a,X)
            for s in (0,1):
                if not cl[s] & ~safe:
                    added |= 1 << s
        nxt = X | added
        if nxt == X:
            break
        layers.append(nxt)
    rank = [next((k for k,X in enumerate(layers) if X & (1 << s)), None) for s in range(3)]
    permitted = [[],[],[]]
    for s in (0,1):
        k=rank[s]
        if k is not None:
            for a in (0,1):
                if not cl[s] & ~allpost(T,a,layers[k-1]):
                    permitted[s].append(a)
    return layers, rank, permitted

def legal_policies(T, obs):
    """Total current-observation policy on the two nonterminal states.

    The terminal has its separate bot holding step, not a communication action.
    Caller has already checked terminal observability.
    """
    labels = sorted(set(obs[:2]))
    for choices in product((0,1), repeat=len(labels)):
        by_label = dict(zip(labels,choices))
        p = (by_label[obs[0]], by_label[obs[1]])
        if all(T[s][p[s]] for s in (0,1)):
            yield p

def graph_winning(T,p):
    """Independent graph oracle: every reachable pre-goal path must be acyclic
    and have a successor; reaching g ends the reachability obligation.
    """
    result=G
    for start in (0,1):
        done={2:True}
        stack=set()
        def visit(s):
            if s in done:
                return done[s]
            if s in stack:
                return False
            targets=members(T[s][p[s]])
            if not targets:
                done[s]=False
                return False
            stack.add(s)
            ok=all(visit(t) for t in targets)
            stack.remove(s)
            done[s]=ok
            return ok
        if visit(start):
            result |= 1 << start
    return result

def policy_lfp(T,p):
    X=G
    while True:
        Y=X | sum(1 << s for s in (0,1) if T[s][p[s]] and not T[s][p[s]] & ~X)
        if Y==X:
            return X
        X=Y

def current_winners(T,obs):
    cl=classes(obs)
    point=G
    strong=G
    witnesses=[]
    winning_actions=[set(),set(),set()]
    for p in legal_policies(T,obs):
        win=graph_winning(T,p)
        assert win==policy_lfp(T,p), (T,obs,p,win)
        robust=G
        for s in (0,1):
            if not cl[s] & ~win:
                robust |= 1 << s
                winning_actions[s].add(p[s])
        point |= win
        strong |= robust
        witnesses.append(dict(policy=list(p),pointwise_winning=members(win),whole_class_winning=members(robust)))
    return point,strong,witnesses,[sorted(a) for a in winning_actions]

def belief_successors(T,B,a,obs):
    if any(not T[s][a] for s in members(B)):
        return None
    image=0
    for s in members(B):
        image |= T[s][a]
    cells={c for c in classes(obs)}
    return sorted({image & c for c in cells if image & c})

def recall_winners(T,obs):
    """Exact single-controller sure reachability on finite belief states.

    Initial belief is the entire original observation class, goals observable.
    This is the memoryful comparator, not Alechina's full logic/model checker.
    """
    cl=classes(obs)
    beliefs=[B for B in range(1,8) if len({obs[s] for s in members(B)})==1]
    won={B for B in beliefs if not B & ~G}
    layers=[sorted(won)]
    while True:
        new=set(won)
        for B in beliefs:
            if B in won:
                continue
            for a in (0,1):
                nexts=belief_successors(T,B,a,obs)
                if nexts and all(n in won for n in nexts):
                    new.add(B)
        if new==won:
            break
        won=new
        layers.append(sorted(won))
    return sum(1 << s for s in range(3) if cl[s] in won), layers

def validate_permit(T,obs,layers,rank,permit):
    W=layers[-1]
    cl=classes(obs)
    for s in (0,1):
        if W & (1 << s):
            assert permit[s]
            for t in members(cl[s]):
                assert rank[t] == rank[s]
                assert permit[t] == permit[s]
            expected=[a for a in (0,1) if all(
                T[t][a] and all(rank[u] is not None and rank[u] < rank[s] for u in members(T[t][a]))
                for t in members(cl[s]))]
            assert permit[s] == expected
            for a in permit[s]:
                assert T[s][a]
                for t in members(T[s][a]):
                    assert rank[t] is not None and rank[t] < rank[s]
    # Under arbitrary action switching (even without restricting it to uniform
    # selectors), union of all permitted action successors must be acyclic pre-goal.
    edges={2:[2]}
    for s in (0,1):
        edge_mask=0
        for a in permit[s]:
            edge_mask |= T[s][a]
        edges[s]=members(edge_mask)
    def visit(s,seen):
        if s==2:
            return True
        if s in seen or not edges[s]:
            return False
        return all(visit(t,seen|{s}) for t in edges[s])
    assert all(visit(s,set()) for s in members(W))

def validate_allpost(T):
    for X in range(8):
        target=set(members(X))
        for a in (0,1):
            expected={s for s in (0,1) if len(members(T[s][a]))>0 and set(members(T[s][a])).issubset(target)}
            assert set(members(allpost(T,a,X)))==expected

def small_cases():
    specs={
        'same_observation_memoryless_chain':(((2,1),(4,2),(0,0)),(0,0,1)),
        'perfect_recall_strictly_more':(((2,1),(2,4),(0,0)),(0,0,1)),
        'permit_not_all_winning_actions':(((4,2),(4,2),(0,0)),(0,1,2)),
        'nondeterministic_bad_successor':(((5,4),(2,4),(0,0)),(0,1,2)),
        'empty_successor_rejected':(((0,4),(0,4),(0,0)),(0,1,2)),
        'safe_loop_not_progress':(((1,4),(2,4),(0,0)),(0,1,2)),
    }
    out={}
    for name,(T,obs) in specs.items():
        z,r,p=certificate(T,obs)
        mm,cm,w,wa=current_winners(T,obs)
        pr,b=recall_winners(T,obs)
        out[name]=dict(T=[[members(v) for v in row] for row in T],observation=list(obs),
            W=members(z[-1]),layers=[members(x) for x in z],ranks=r,permit=p,
            pointwise_current=members(mm),whole_class_current=members(cm),whole_class_recall=members(pr),
            whole_class_current_winning_actions=wa,policies=w,belief_layers=b)
    assert out['same_observation_memoryless_chain']['W']==[2]
    assert out['same_observation_memoryless_chain']['whole_class_current']==[0,1,2]
    assert out['perfect_recall_strictly_more']['whole_class_current']==[2]
    assert out['perfect_recall_strictly_more']['whole_class_recall']==[0,1,2]
    assert out['permit_not_all_winning_actions']['permit'][0]==[0]
    assert out['permit_not_all_winning_actions']['whole_class_current_winning_actions'][0]==[0,1]
    assert out['nondeterministic_bad_successor']['permit'][0]==[1]
    assert out['empty_successor_rejected']['permit'][0]==[1]
    return out

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=Path(__file__).resolve().parents[1])
    args=parser.parse_args()
    output=args.output.resolve()
    output.mkdir(parents=True,exist_ok=True)
    groups={''.join(map(str,o)):Counter() for o in PARTITIONS}
    differences=[]
    unsupported=[]
    for tid in range(4096):
        T=decode_table(tid)
        validate_allpost(T)
        total=all(T[s][0] or T[s][1] for s in (0,1))
        for obs in PARTITIONS:
            key=''.join(map(str,obs))
            c=groups[key]
            c['enumerated']+=1
            c['no_original_deadlock']+=bool(total)
            term_visible=obs[2] not in obs[:2]
            z,r,p=certificate(T,obs)
            if not term_visible:
                c['excluded_terminal_not_observable']+=1
                continue
            c['terminal_observable']+=1
            policies=list(legal_policies(T,obs))
            if not policies:
                c['excluded_no_global_legal_uniform_policy']+=1
                c['excluded_with_original_deadlock']+=not total
                c['excluded_total_but_no_common_action']+=total
                unsupported.append(dict(id=f'{key}-{tid:04d}',table_id=tid,observation=list(obs),
                    reason='DEADLOCK' if not total else 'NO_COMMON_ENABLED_ACTION'))
                continue
            validate_permit(T,obs,z,r,p)
            mm,cm,w,wa=current_winners(T,obs)
            pr,belief_layers=recall_winners(T,obs)
            W=z[-1]
            assert not W & ~cm, ('unsound',T,obs,W,cm)
            assert not cm & ~mm
            assert not cm & ~pr
            if obs==(0,1,2):
                assert W==mm==cm==pr
            for s in (0,1):
                assert set(p[s]).issubset(wa[s])
            c['compared']+=1
            c['policy_instances']+=len(policies)
            invariant=all(bool(T[0][a])==bool(T[1][a]) for a in (0,1)) if obs[0]==obs[1] else True
            c['availability_invariant']+=invariant
            c['all_actions_enabled']+=all(T[s][a] for s in (0,1) for a in (0,1))
            c['full_initial_coverage_I_equal_R']+=W==R
            c['W_equals_pointwise_current']+=W==mm
            c['W_equals_whole_class_current']+=W==cm
            c['W_equals_whole_class_recall']+=W==pr
            c['whole_class_current_equals_recall']+=cm==pr
            c['permit_equals_all_whole_class_current_winning_actions']+=p==wa
            c['availability_invariant_W_differs_whole_class_current']+=invariant and W!=cm
            c['availability_invariant_W_differs_whole_class_recall']+=invariant and W!=pr
            c['availability_invariant_current_differs_recall']+=invariant and cm!=pr
            c['all_actions_enabled_W_differs_whole_class_current']+=all(T[s][a] for s in (0,1) for a in (0,1)) and W!=cm
            c['all_actions_enabled_W_differs_whole_class_recall']+=all(T[s][a] for s in (0,1) for a in (0,1)) and W!=pr
            c['all_actions_enabled_current_differs_recall']+=all(T[s][a] for s in (0,1) for a in (0,1)) and cm!=pr
            reasons=[]
            if W!=mm: reasons.append('W_VS_POINTWISE_CURRENT')
            if W!=cm: reasons.append('W_VS_WHOLE_CLASS_CURRENT')
            if W!=pr: reasons.append('W_VS_WHOLE_CLASS_RECALL')
            if cm!=pr: reasons.append('WHOLE_CLASS_CURRENT_VS_RECALL')
            if p!=wa: reasons.append('PERMIT_VS_OTHER_WINNING_POLICY_ACTIONS')
            if reasons:
                differences.append(dict(id=f'{key}-{tid:04d}',table_id=tid,observation=list(obs),
                    transition_masks=[T[0][0],T[0][1],T[1][0],T[1][1]],
                    reasons=reasons,availability_invariant=invariant,
                    W=members(W),pointwise_current_winning=members(mm),
                    whole_class_current_winning=members(cm),whole_class_recall_winning=members(pr),
                    layers=[members(x) for x in z],rank=r,permit=p,
                    all_whole_class_current_winning_actions=wa,policy_witnesses=w,
                    belief_layers=belief_layers))
    cases=small_cases()
    groups={k:dict(sorted(v.items())) for k,v in groups.items()}
    counts=Counter()
    for g in groups.values():
        counts.update(g)
    source=Path(__file__).read_bytes()
    results=dict(schema='P1-01 mathematical exhaustive comparison v1',
        scope=dict(states=[0,1,2],communication_actions=[0,1],I=[0,1,2],R=[0,1,2],
            terminal=[2],success=[2],holding_transition=[2,'bot',2],
            observation_partitions=[list(o) for o in PARTITIONS],transition_tables=4096,
            total_models=20480,transition_encoding='table_id = Post(0,0) + 8 Post(0,1) + 64 Post(1,0) + 512 Post(1,1); subset bitmask',
            epistemic_domain='fixed original R, never restrict to policy-reachable states',
            current_policy='globally legal deterministic observation-uniform memoryless, terminal bot',
            pointwise_semantics='for each source s exists a global policy winning from s',
            whole_class_semantics='for each class C exists one global policy winning from every s in C',
            recall_semantics='one-controller finite belief sure reachability from entire original observation class; no resource constraints; actions legal at all states consistent with the observed play; on availability-invariant subset this is also extendable to a globally uniform legal strategy',
            excluded='terminal-invisible partitions; absence of any globally legal current-observation policy',
            comparison_boundary='Not the full RB+-ATSEL_c model checker or its communication/resource semantics'),
        counts=dict(sorted(counts.items())),by_partition=groups,
        differences_count=len(differences),unsupported_visible_models_count=len(unsupported),
        checks=dict(graph_cycle_oracle_vs_policy_lfp='PASS',allpost_set_vs_bitset='PASS',
            permit_first_rank_action_completeness='PASS',permit_nonempty_all_successors='PASS',
            permit_observation_uniformity='PASS',permit_arbitrary_switching_no_bad_cycle_or_deadlock='PASS',
            W_subset_whole_class_current='PASS',whole_class_current_subset_recall='PASS',
            full_observation_equal_winners='PASS',named_cases='PASS'),
        named_cases=cases,source_sha256=hashlib.sha256(source).hexdigest(),
        new_mctk_runs=0,new_llm_api_calls=0,historical_data_modifications=0)
    counterexamples=dict(schema='All discrepancies within the declared compared scope',
        encoding=results['scope']['transition_encoding'],
        differences=differences,excluded_terminal_visible_instances=unsupported)
    for name,value in [('results.json',results),('counterexamples.json',counterexamples)]:
        (output/name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(counts=results['counts'],by_partition=groups,
        differences_count=len(differences),checks=results['checks']),ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()
