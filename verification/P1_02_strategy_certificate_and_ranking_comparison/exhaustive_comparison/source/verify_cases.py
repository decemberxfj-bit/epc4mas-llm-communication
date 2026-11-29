"""Independent set iteration checks saved targeted cases; never imports producer."""
from pathlib import Path
from itertools import product
import argparse,hashlib,json
ROOT=Path(__file__).resolve().parents[2]
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--results-dir',type=Path,default=ROOT/'exhaustive_comparison');a=ap.parse_args()
 data=json.loads((a.results_dir/'results.json').read_text(encoding='utf-8'))
 assert data['source_sha256']==hashlib.sha256((ROOT/'exhaustive_comparison/source/run_cases.py').read_bytes()).hexdigest()
 checked=0;fixed_rank_maps=0
 for label,row in data['models'].items():
  m=row['arena'];S=set(m['states']);G=set(m['goal']);N=S-set(m['terminal']);o=m['observation'];P=m['post']
  def pred(X,act):return {s for s in N if P[s].get(act) and set(P[s][act])<=X}
  def interior(X):return {s for s in S if {t for t in S if o[t]==o[s]}<=X}
  Z=[G]
  while True:
   new=Z[-1]|set().union(*(interior(pred(Z[-1],act))&N for act in m['actions']))
   if new==Z[-1]:break
   Z.append(new)
  rank={s:next((i for i,X in enumerate(Z) if s in X),None) for s in m['states']}
  permit={s:[act for act in m['actions'] if rank[s] is not None and s in interior(pred(Z[rank[s]-1],act))] for s in N}
  assert row['certificate']==dict(layers=[sorted(z) for z in Z],rank=rank,permit=permit,initial_covered=set(m['initial'])<=Z[-1])
  policies=[]
  obs=sorted({o[s] for s in N})
  for choices in product(m['actions'],repeat=len(obs)):
   by=dict(zip(obs,choices));pol={s:by[o[s]] for s in m['states'] if s in N}
   if not all(P[s].get(act) for s,act in pol.items()):continue
   X=set(G)
   while True:
    Y=X|{s for s in N if set(P[s][pol[s]])<=X}
    if Y==X:break
    X=Y
   policies.append(dict(policy=pol,pointwise={s:s in X for s in m['states']},wins_all_initial=set(m['initial'])<=X))
  assert row['current_uniform_policy_checks']==policies
  checked+=len(policies)
  if row['certificate']['initial_covered']:
   # Enumerate all nonempty action-set maps on observation classes and compare
   # each descending map against the saved greatest fixed-rank permissions.
   subsets=[{v for j,v in enumerate(m['actions']) if k&(1<<j)} for k in range(1,2**len(m['actions']))]
   for sets in product(subsets,repeat=len(obs)):
    Q=dict(zip(obs,sets));fixed_rank_maps+=1
    good=all(P[s].get(act) and all(rank[t] is not None and rank[s] is not None and rank[t]<rank[s] for t in P[s][act]) for s in N for act in Q[o[s]])
    if good:assert all(Q[o[s]]<=set(permit[s]) for s in N)
  for key in ['alternate_rank_certificate']:
   if key in row:
    alt=row[key];r=alt['rank'];q=alt['permit']
    assert all(q[s] for s in N)
    assert all(o[s]!=o[t] or q[s]==q[t] for s in N for t in N)
    assert all(P[s].get(act) and all(r[t]<r[s] for t in P[s][act]) for s in N for act in q[s])
 B=data['models']['B_chain_also_D'];m=B['arena'];P=m['post'];D=B['D_rank_comparison']
 # Independently compute existential shortest distances and worst bound of a.
 for all_successors,expected in [(False,D['pointwise_shortest_distance']),(True,D['all_outcome_distance_for_constant_a'])]:
  r={'g':0}
  for k in range(1,4):
   old=set(r)
   for s in ['x','y']:
    tests=[set(P[s]['a'])<=old] if all_successors else [bool(set(v)&old) for v in P[s].values()]
    if s not in r and any(tests):r[s]=k
  assert r==expected
 assert max(D['all_outcome_distance_for_constant_a'][s] for s in ['x','y'])==D['initial_observation_class_worst_bound']
 belief={'x','y'};seq=[sorted(belief)]
 while belief!={'g'}:
  image=set().union(*(set(P[s]['a']) for s in belief))
  branches=[{t for t in image if m['observation'][t]==obs} for obs in {m['observation'][t] for t in image}]
  nonterminal=[v for v in branches if v!={'g'}]
  assert len(nonterminal)<=1
  # Saved chain is the longest branch. An earlier singleton goal branch ends
  # its obligation; it must not be merged into an impossible mixed observation.
  belief=nonterminal[0] if nonterminal else {'g'};seq.append(sorted(belief))
  assert len(seq)<=3
 assert seq==D['belief_chain'] and D['belief_rank']==list(reversed(range(len(seq))))
 rho=D['alternative_hidden_rank'];q=D['alternative_common_permission']
 assert q['x']==q['y']==['a']
 assert all(rho[t]<rho[s] for s in ['x','y'] for t in P[s]['a'])
 C=data['models']['C_action_environment'];split=C['split_game'];r=split['admitted_rank']
 assert all(r[t]<r[s] for s in ['q','gate_safe'] for t in (['gate_safe'] if s=='q' else split['transitions'][s]))
 assert 'd' in split['transitions']['gate_risky'] and C['certificate']['permit']['q']==['safe']
 report=dict(status='PASS',distinct_arenas=3,question_labels=4,policy_maps_checked=checked,
  fixed_rank_permission_maps_checked=fixed_rank_maps,all_saved_certificate_and_policy_fields='PASS',
  distances_belief_chain_and_alternate_ranks='PASS',split_game_quantifiers='PASS',
  method='independent set fixed points, all policy maps, all nonempty permission maps; no producer import',
  old_experiments_executed=0,new_mctk_runs=0,new_llm_api_calls=0)
 print(json.dumps(report,indent=2))
if __name__=='__main__':main()
