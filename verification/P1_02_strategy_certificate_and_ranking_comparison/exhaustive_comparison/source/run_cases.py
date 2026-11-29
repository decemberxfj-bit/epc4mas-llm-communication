"""Three distinct finite arenas, four question labels; no historical runs or APIs."""
from pathlib import Path
from itertools import product
import argparse,hashlib,json
ROOT=Path(__file__).resolve().parents[2]

MODELS={
 'A_multiple_and_nonmax':dict(states=['x','y','g'],initial=['x','y'],goal=['g'],terminal=['g'],
   observation={'x':'x','y':'y','g':'g'},actions=['a','b','c'],
   post={'x':{'a':['g'],'b':['g'],'c':['y']},'y':{'a':['g'],'b':['g'],'c':['y']}}),
 'B_chain_also_D':dict(states=['x','y','g'],initial=['x','y'],goal=['g'],terminal=['g'],
   observation={'x':'o','y':'o','g':'g'},actions=['a','b'],
   post={'x':{'a':['y'],'b':['x']},'y':{'a':['g'],'b':['y']}}),
 'C_action_environment':dict(states=['q','g','d'],initial=['q'],goal=['g'],terminal=['g','d'],
   observation={'q':'q','g':'g','d':'d'},actions=['safe','risky'],
   post={'q':{'safe':['g'],'risky':['g','d']}})
}

def certificate(m):
 S=m['states'];G=set(m['goal']);N=set(S)-set(m['terminal']);o=m['observation'];P=m['post']
 C={s:{t for t in S if o[s]==o[t]} for s in S};Z=[G]
 while True:
  new=Z[-1]|{s for s in N if any(all(t in N and P[t].get(a) and set(P[t][a])<=Z[-1] for t in C[s]) for a in m['actions'])}
  if new==Z[-1]:break
  Z.append(new)
 r={s:next((k for k,v in enumerate(Z) if s in v),None) for s in S}
 permit={s:[a for a in m['actions'] if all(t in N and P[t].get(a) and set(P[t][a])<=Z[r[s]-1] for t in C[s])] for s in N if r[s] is not None}
 permit.update({s:[] for s in N if r[s] is None})
 return dict(layers=[sorted(z) for z in Z],rank=r,permit=permit,initial_covered=set(m['initial'])<=Z[-1])

def graph_success(m,policy):
 # DFS oracle, independent of the certificate fixed point.
 goal=set(m['goal']);terminal=set(m['terminal'])
 def visit(s,anc):
  if s in goal:return True
  if s in terminal or s in anc:return False
  succ=m['post'][s].get(policy[s],[])
  return bool(succ) and all(visit(t,anc|{s}) for t in succ)
 return {s:visit(s,set()) for s in m['states']}

def uniform_policies(m):
 N=[s for s in m['states'] if s not in m['terminal']]
 obs=sorted({m['observation'][s] for s in N});out=[]
 for choices in product(m['actions'],repeat=len(obs)):
  by=dict(zip(obs,choices));p={s:by[m['observation'][s]] for s in N}
  if all(m['post'][s].get(a) for s,a in p.items()):
   win=graph_success(m,p)
   out.append(dict(policy=p,pointwise=win,wins_all_initial=all(win[s] for s in m['initial'])))
 return out

def verify_rank(m,permit,rank):
 N=set(m['states'])-set(m['terminal']);o=m['observation']
 for s in N:
  assert permit.get(s)
  for t in N:
   if o[s]==o[t]:assert permit[s]==permit[t]
  for a in permit[s]:
   assert m['post'][s][a]
   assert all(rank[t]<rank[s] for t in m['post'][s][a])
 return True

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--output',required=True,type=Path);args=ap.parse_args()
 out=args.output.resolve();out.mkdir(parents=True,exist_ok=True)
 assert not (out/'results.json').exists() and not (out/'counterexamples.json').exists()
 result={}
 for key,m in MODELS.items():
  c=certificate(m);ps=uniform_policies(m)
  result[key]=dict(arena=m,certificate=c,current_uniform_policy_checks=ps)
 A=result['A_multiple_and_nonmax'];B=result['B_chain_also_D'];C=result['C_action_environment']
 assert A['certificate']['permit']=={'x':['a','b'],'y':['a','b']}
 assert verify_rank(A['arena'],A['certificate']['permit'],{'x':1,'y':1,'g':0})
 accepted=[p for p in A['current_uniform_policy_checks'] if all(a in A['certificate']['permit'][s] for s,a in p['policy'].items())]
 assert len(accepted)==4 and all(p['wins_all_initial'] for p in accepted)
 assert sum(p['wins_all_initial'] for p in A['current_uniform_policy_checks'])==6
 broader={'x':['a','b','c'],'y':['a','b']}
 assert verify_rank(A['arena'],broader,{'x':2,'y':1,'g':0})
 A['alternate_rank_certificate']=dict(rank={'x':2,'y':1,'g':0},permit=broader)
 assert B['certificate']['permit']=={'x':[],'y':[]}
 assert B['current_uniform_policy_checks'][0]['policy']=={'x':'a','y':'a'}
 assert B['current_uniform_policy_checks'][0]['wins_all_initial']
 assert verify_rank(B['arena'],{'x':['a'],'y':['a']},{'x':2,'y':1,'g':0})
 B['D_rank_comparison']=dict(pointwise_shortest_distance={'x':2,'y':1,'g':0},
   all_outcome_distance_for_constant_a={'x':2,'y':1,'g':0},
   initial_observation_class_worst_bound=2,
   common_observation_state_rank_impossible_for_a=True,
   belief_chain=[['x','y'],['y'],['g']],belief_rank=[2,1,0],
   alternative_hidden_rank={'x':2,'y':1,'g':0},alternative_common_permission={'x':['a'],'y':['a']})
 assert C['certificate']['permit']=={'q':['safe']}
 C['split_game']=dict(REACH_nodes=['q'],SAFE_nodes=['gate_safe','gate_risky'],
   transitions={'q':['gate_safe','gate_risky'],'gate_safe':['g'],'gate_risky':['g','d'],'d':['d'],'g':['g']},
   admitted_rank={'q':2,'gate_safe':1,'g':0},
   existential_good_successor_for_risky=True,universal_safe_successors_for_risky=False)
 data=dict(study_type='TARGETED_FINITE_COMPARISON_NOT_LARGE_EXHAUSTIVE_SEARCH',
   distinct_arenas=3,question_labels=['A','B','C','D (reuse B)'],models=result,
   checks=dict(A_legal_current_uniform_policies=9,A_winning_current_uniform_policies=6,A_permit_refinements=4,
               B_legal_current_uniform_policies=2,B_winning_current_uniform_policies=1,
               C_legal_current_uniform_policies=2,C_winning_current_uniform_policies=1,
               all_verified=True),new_mctk_runs=0,new_llm_api_calls=0,
   source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
 counter=dict(examples=[
  dict(id='A-slower-winning-action',finding='Successful D1 certificate excludes c at x, although policy x:c,y:a wins; larger nonminimal rank permits it.'),
  dict(id='B-conservative-certificate',finding='Uniform constant a wins from x/y; original-observation first-entry certificate covers neither.'),
  dict(id='C-exists-is-not-forall',finding='Risky has one goal successor but also failing terminal d; it cannot pass AllPost.'),
  dict(id='D-rank-kind-distinction',finding='Same arena as B; pointwise distances differ, a class maximum is a time bound but is not a descending state observation-class rank.')])
 for name,content in [('results.json',data),('counterexamples.json',counter)]:
  with (out/name).open('x',encoding='utf-8') as f:json.dump(content,f,ensure_ascii=False,indent=2);f.write('\n')
 print(json.dumps(dict(status='PASS',distinct_arenas=3,question_labels=4,checks=data['checks'])))
if __name__=='__main__':main()
