"""P1-01A finite mathematics only; reads archived P1 evidence, never executes it.

Python standard library. No API, network, MCTK, or historical result writes.
"""
from pathlib import Path
from itertools import product
from collections import Counter
import argparse, hashlib, json

ROOT=Path(__file__).resolve().parents[1]
PARTS=((0,0,0),(0,0,1),(0,1,0),(0,1,1),(0,1,2))
ALL=7; GOAL=4
def bits(m): return [s for s in range(3) if m & (1<<s)]
def mask(ss): return sum(1<<s for s in ss)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def cells(o): return [mask(t for t in range(3) if o[s]==o[t]) for s in range(3)]
def table(n): return tuple(tuple((n>>(3*(2*s+a)))&7 for a in (0,1)) for s in (0,1))+((0,0),)

def certificate(T,C):
    layers=[GOAL]
    while True:
        X=layers[-1]
        nxt=X
        for s in (0,1):
            if any(all(t<2 and T[t][a] and not T[t][a]&~X for t in bits(C[s])) for a in (0,1)):
                nxt|=1<<s
        if nxt==X:break
        layers.append(nxt)
    rank=[next((k for k,X in enumerate(layers) if X&(1<<s)),None) for s in range(3)]
    permit=[[],[],[]]
    for s in (0,1):
        k=rank[s]
        if k is not None:
            permit[s]=[a for a in (0,1) if all(T[t][a] and not T[t][a]&~layers[k-1] for t in bits(C[s]))]
    return layers,rank,permit

def current(T,o,C):
    policies=[p for p in product((0,1),repeat=2) if (o[0]!=o[1] or p[0]==p[1]) and all(T[s][p[s]] for s in (0,1))]
    point=GOAL; common=GOAL; actions=[set(),set(),set()]; witnesses=[]
    for p in policies:
        X=GOAL
        while True:
            nxt=X | mask(s for s in (0,1) if T[s][p[s]] and not T[s][p[s]]&~X)
            if nxt==X:break
            X=nxt
        robust=GOAL
        for s in (0,1):
            if not C[s]&~X:
                robust|=1<<s
                actions[s].add(p[s])
        point|=X;common|=robust
        witnesses.append(dict(policy=list(p),pointwise_winning=bits(X),whole_class_winning=bits(robust)))
    return policies,point,common,witnesses,[sorted(v) for v in actions]

def belief_game(T,o,C,global_legal):
    beliefs=[B for B in range(1,8) if len({o[s] for s in bits(B)})==1]
    available={};edges={}
    for B in beliefs:
        if B==GOAL:continue
        domain=C[bits(B)[0]] if global_legal else B
        available[B]=[a for a in (0,1) if all(T[s][a] for s in bits(domain))]
        edges[B]={}
        for a in available[B]:
            image=0
            for s in bits(B):image|=T[s][a]
            edges[B][a]=sorted({image&c for c in C if image&c})
    layers=[{GOAL}]
    while True:
        X=layers[-1]
        nxt=X | {B for B in available if any(edges[B][a] and all(v in X for v in edges[B][a]) for a in available[B])}
        if nxt==X:break
        layers.append(nxt)
    won=layers[-1]
    rank={B:next((k for k,X in enumerate(layers) if B in X),None) for B in beliefs}
    permits={}
    witness={}
    for B in available:
        k=rank[B]
        permits[B]=[a for a in available[B] if k is not None and all(v in layers[k-1] for v in edges[B][a])]
        assert available[B], 'Eligibility guarantees a fallback action even for losing beliefs'
        witness[B]=permits[B][0] if permits[B] else available[B][0]
    # This total finite belief policy has legal actions at every belief. For the
    # global game, each action is legal in every full original observation class.
    for B in available:
        assert witness[B] in available[B]
        if rank[B] is not None:
            assert all(rank[t] is not None and rank[t]<rank[B] for t in edges[B][witness[B]])
    data=dict(beliefs=beliefs,layers=[sorted(X) for X in layers],
        available_actions={str(k):v for k,v in available.items()},
        successor_beliefs={str(B):{str(a):v for a,v in es.items()} for B,es in edges.items()},
        ranks={str(k):v for k,v in rank.items()},
        decreasing_actions={str(k):v for k,v in permits.items()},
        total_policy_witness={str(k):v for k,v in witness.items()})
    return won,data

def update_legacy_counts(c,T,o,W,mp,mc,pr,permit,wa,policies):
    inv=o[0]!=o[1] or all(bool(T[0][a])==bool(T[1][a]) for a in (0,1))
    enabled=all(T[s][a] for s in (0,1) for a in (0,1))
    c['compared']+=1;c['policy_instances']+=len(policies)
    c['availability_invariant']+=inv;c['all_actions_enabled']+=enabled
    c['full_initial_coverage_I_equal_R']+=W==ALL
    c['W_equals_pointwise_current']+=W==mp;c['W_equals_whole_class_current']+=W==mc
    c['W_equals_whole_class_recall']+=W==pr;c['whole_class_current_equals_recall']+=mc==pr
    c['permit_equals_all_whole_class_current_winning_actions']+=permit==wa
    for prefix,flag in [('availability_invariant',inv),('all_actions_enabled',enabled)]:
        c[prefix+'_W_differs_whole_class_current']+=flag and W!=mc
        c[prefix+'_W_differs_whole_class_recall']+=flag and W!=pr
        c[prefix+'_current_differs_recall']+=flag and mc!=pr
    return inv,enabled

PAIRINGS=(('W','Win_MM_sameclass'),('Win_MM_sameclass','Win_PR_sameclass'),
    ('Win_PR_sameclass','Win_PR_strong'),('Win_PR_strong','Win_PR_point'),
    ('Win_PR_sameclass','Win_PRclass_legacy'),('W','Win_PR_point'),
    ('W','Win_PR_strong'),('W','Win_PR_sameclass'))

def add_stats(c,vals):
    c['models']+=1
    for key,v in vals.items():
        c[key+'_winning_state_memberships']+=len(bits(v))
        c[key+'_covers_all_original_initial_states']+=v==ALL
    for left,right in PAIRINGS:
        c[left+'__equals__'+right]+=vals[left]==vals[right]
        c[left+'__strict_subset__'+right]+=vals[left]!=vals[right]
        assert not vals[left]&~vals[right],(left,right,vals)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--output',required=True,type=Path,help='Target dir; existing result files are never overwritten')
    args=ap.parse_args();out=args.output.resolve()
    names=('results.json','models.json','counterexamples.json')
    assert not any((out/n).exists() for n in names),'Refuse to overwrite saved results; choose a fresh directory'
    olddir=ROOT/'evidence/p1_baseline'
    oldfiles={n:sha(olddir/n) for n in ('results.json','counterexamples.json')}
    old=json.loads((olddir/'results.json').read_text(encoding='utf-8'))
    oldcounter=json.loads((olddir/'counterexamples.json').read_text(encoding='utf-8'))
    oldrows={r['id']:r for r in oldcounter['differences']}
    assert len(oldrows)==len(oldcounter['differences'])
    legacy_groups={''.join(map(str,o)):Counter() for o in PARTS}
    reconciled=set();excluded=[];allrows=[];diffrows=[]
    stats={k:Counter() for k in ('all','full_observation','merged_nonterminal_observation','availability_invariant','all_actions_enabled')}
    subsets={k:[] for k in stats}
    for code in range(4096):
        T=table(code);total=all(T[s][0] or T[s][1] for s in (0,1))
        for o in PARTS:
            tag=''.join(map(str,o));c=legacy_groups[tag]
            c['enumerated']+=1;c['no_original_deadlock']+=bool(total)
            if o[2] in o[:2]:c['excluded_terminal_not_observable']+=1;continue
            c['terminal_observable']+=1
            ident=f'{tag}-{code:04d}';C=cells(o)
            policies,mp,mc,pw,wa=current(T,o,C)
            if not policies:
                c['excluded_no_global_legal_uniform_policy']+=1
                c['excluded_with_original_deadlock']+=not total;c['excluded_total_but_no_common_action']+=bool(total)
                excluded.append(dict(id=ident,table_id=code,observation=list(o),reason='DEADLOCK' if not total else 'NO_COMMON_ENABLED_ACTION'))
                continue
            z,r,permit=certificate(T,C);W=z[-1]
            support,supportdata=belief_game(T,o,C,False)
            pr_old=mask(s for s in range(3) if C[s] in support)
            inv,enabled=update_legacy_counts(c,T,o,W,mp,mc,pr_old,permit,wa,policies)
            reasons=[]
            if W!=mp:reasons.append('W_VS_POINTWISE_CURRENT')
            if W!=mc:reasons.append('W_VS_WHOLE_CLASS_CURRENT')
            if W!=pr_old:reasons.append('W_VS_WHOLE_CLASS_RECALL')
            if mc!=pr_old:reasons.append('WHOLE_CLASS_CURRENT_VS_RECALL')
            if permit!=wa:reasons.append('PERMIT_VS_OTHER_WINNING_POLICY_ACTIONS')
            legacy=dict(id=ident,table_id=code,observation=list(o),transition_masks=[T[0][0],T[0][1],T[1][0],T[1][1]],
                reasons=reasons,availability_invariant=inv,W=bits(W),pointwise_current_winning=bits(mp),
                whole_class_current_winning=bits(mc),whole_class_recall_winning=bits(pr_old),layers=[bits(x) for x in z],
                rank=r,permit=permit,all_whole_class_current_winning_actions=wa,policy_witnesses=pw,
                belief_layers=supportdata['layers'])
            if reasons:
                assert legacy==oldrows[ident],('old saved row mismatch',ident)
                reconciled.add(ident)
            glob,gd=belief_game(T,o,C,True)
            point=mask(s for s in range(3) if (1<<s) in glob)
            strong=mask(s for s in range(3) if not C[s]&~point)
            same=mask(s for s in range(3) if C[s] in glob)
            vals=dict(W=W,Win_MM_sameclass=mc,Win_PR_point=point,Win_PR_strong=strong,
                Win_PR_sameclass=same,Win_PRclass_legacy=pr_old)
            if inv:assert same==pr_old
            buckets=['all','full_observation' if o==(0,1,2) else 'merged_nonterminal_observation']
            if inv:buckets.append('availability_invariant')
            if enabled:buckets.append('all_actions_enabled')
            for bucket in buckets:add_stats(stats[bucket],vals);subsets[bucket].append(ident)
            flags=[a+'__strict_subset__'+b for a,b in PAIRINGS if vals[a]!=vals[b]]
            row=dict(id=ident,table_id=code,observation=list(o),transition_masks=legacy['transition_masks'],
                availability_invariant=inv,all_actions_enabled=enabled,
                winning_sets={k:bits(v) for k,v in vals.items()},legacy_pointwise_current_winning=bits(mp),
                certificate=dict(layers=legacy['layers'],rank=r,permit=permit),
                current_policy_witnesses=pw,all_current_sameclass_winning_actions=wa,
                global_belief_game=gd,support_belief_game_legacy=supportdata,
                discrepancies=flags)
            allrows.append(row)
            if flags:diffrows.append(row)
    legacy_groups={k:dict(sorted(c.items())) for k,c in legacy_groups.items()}
    combined=Counter()
    for c in legacy_groups.values():combined.update(c)
    assert legacy_groups==old['by_partition'] and dict(sorted(combined.items()))==old['counts']
    assert reconciled==set(oldrows)
    assert excluded==oldcounter['excluded_terminal_visible_instances']
    assert len(allrows)==old['counts']['compared']==7840
    assert all(sha(olddir/n)==h for n,h in oldfiles.items())
    # Prefer simple fully enabled examples for each quantifier distinction.
    def example(name,predicate):
        eligible=[r for r in allrows if predicate(r)]
        eligible.sort(key=lambda r:(not r['all_actions_enabled'],sum(v.bit_count() for v in r['transition_masks']),r['id']))
        return name,eligible[0]['id'] if eligible else None
    example_ids=dict([
        ('memoryless_chain','001-1290'),('recall_a_then_b','001-2186'),
        example('point_vs_strong',lambda r:r['winning_sets']['Win_PR_point']!=r['winning_sets']['Win_PR_strong']),
        example('strong_vs_sameclass',lambda r:r['winning_sets']['Win_PR_strong']!=r['winning_sets']['Win_PR_sameclass']),
        example('global_vs_support',lambda r:r['winning_sets']['Win_PR_sameclass']!=r['winning_sets']['Win_PRclass_legacy'])])
    ids={r['id'] for r in allrows}
    assert all(v in ids for v in example_ids.values())
    result=dict(schema='P1-01A exact quantifier-aligned three-state mathematical comparison',
        scope=dict(original_models=20480,compared_models=len(allrows),states=[0,1,2],actions=[0,1],I=[0,1,2],R=[0,1,2],
            terminal=[2],success=[2],terminal_holding=[2,'bot',2],fairness=False,
            eligible_partitions=[[0,0,1],[0,1,2]],excluded_terminal_visible=len(excluded),
            transition_encoding=old['scope']['transition_encoding'],
            global_uniform_legality='An action chosen at B must be enabled at every state in the full current original observation class, even after B narrows',
            point='exists one global uniform perfect-recall F, all outcomes from designated s reach goal',
            strong='for every t in original class(s), there exists its own global uniform perfect-recall F_t',
            sameclass='exists one global uniform perfect-recall F for all t in original class(s)',
            legacy='support-legal belief reachability from complete initial class, as stored in P1-01',
            boundary='Single-controller turn abstraction; not execution of RB+-ATSEL_c resources/communications or MCTK'),
        statistics={k:dict(sorted(v.items())) for k,v in stats.items()},
        subset_model_ids=subsets,comparison_pairs=[list(p) for p in PAIRINGS],
        all_discrepant_models=len(diffrows),example_model_ids=example_ids,
        legacy_reconciliation=dict(status='PASS',all_saved_discrepancies=len(reconciled),
            all_excluded_ids_and_reasons=len(excluded),all_partition_and_subset_statistics='PASS',input_sha256=oldfiles),
        source_sha256=sha(Path(__file__)),new_mctk_runs=0,new_llm_api_calls=0,old_data_modified=False)
    out.mkdir(parents=True,exist_ok=True)
    for name,data in [('results.json',result),('models.json',allrows),('counterexamples.json',dict(models=diffrows))]:
        with (out/name).open('x',encoding='utf-8',newline='\n') as f:json.dump(data,f,ensure_ascii=False,indent=2);f.write('\n')
    print(json.dumps(dict(models=len(allrows),discrepant=len(diffrows),statistics=result['statistics'],examples=example_ids),indent=2))

if __name__=='__main__':main()
