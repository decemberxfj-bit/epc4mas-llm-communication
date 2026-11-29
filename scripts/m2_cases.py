"""Independent explicit M2 models. No calls to MCTK and no result writes."""
from dataclasses import replace
from collections import defaultdict
import sys,types
from pathlib import Path
from m1_cases import explore,predecessors

ROOT=Path(__file__).resolve().parents[1]
GRAPH_ACTIONS=['explain_cycle','ask_cycle','propose_one','propose_two','propose_bad',
               'verify_one_pass','verify_two_pass','verify_bad_fail','repeat_message','stop']

def graph(positive=False):
    from m1_cases import graph as original
    old=original()
    initial=next(s for s in old['states'] if s.last_action=='no_message')
    if not positive:
        case=old
    else:
        def step(s):
            if s.terminated:return {'absorbing':{s}}
            actions=['explain_cycle','ask_cycle','repeat_message','stop']
            if s.last_action=='explain_cycle':actions+=['propose_one','propose_two','propose_bad']
            verification={'propose_one':'verify_one_pass','propose_two':'verify_two_pass','propose_bad':'verify_bad_fail'}
            if s.last_action in verification:actions.append(verification[s.last_action])
            result={}
            for a in actions:
                updates=dict(turn='halt_turn' if a=='stop' else {'t1_turn':'t2_turn','t2_turn':'t3_turn','t3_turn':'t1_turn'}[s.turn],last_action=a,terminated=a=='stop')
                if a=='explain_cycle':updates['student_cycle']=True
                if a.startswith('propose_'):
                    updates.update(parents={'propose_one':('nc','na','nb','nc'),'propose_two':('nb','nc','na','nb'),'propose_bad':('nc','na','nb','na')}[a],
                      student_candidate={'propose_one':'candidate_one','propose_two':'candidate_two','propose_bad':'candidate_bad'}[a],student_verified=False)
                if a in verification.values():
                    # State.goal() validates the graph through independent path/cycle enumeration.
                    checked=replace(s,student_verified=True).goal()
                    assert checked==(a!='verify_bad_fail')
                    updates['student_verified']=checked
                result[a]={replace(s,**updates)}
            return result
        states,edges=explore({initial},step)
        case=dict(states=states,edges=edges,fields=lambda s:s.fields(),terminal=lambda s:s.terminated,
                  actions=GRAPH_ACTIONS,targets=[])
    case.update(initial={initial},success={s for s in case['states'] if s.terminated and s.goal()},
      agents=['t1','t2','t3'],speaker=lambda s:s.turn.replace('_turn','') if not s.terminated else None,
      observe=lambda i,s:(s.turn,s.last_action,s.terminated))
    case['targets']=[('FALSE',set()),('TRUE',case['states']),('Goal',{s for s in case['states'] if s.goal()}),('Term & Goal',case['success'])]
    return case

def toy(kind):
    informed=kind=='knowledge_informed'
    disabled=kind=='knowledge_disabled'
    initial={(h,'work',('hint_a' if h else 'hint_b') if informed else 'no_message') for h in [False,True]}
    def step(s):
        h,q,last=s
        if q!='work':return {'absorbing':{s}}
        result={'b':{(h,'bad' if disabled or h else 'good','b')}}
        if not disabled or h:result['a']={(h,'good' if h else 'bad','a')}
        return result
    states,edges=explore(initial,step)
    fields=lambda s:dict(h=s[0],q=s[1],last_action=s[2],turn='t1_turn' if s[1]=='work' else 'halt_turn')
    return dict(states=states,edges=edges,fields=fields,initial=initial,terminal=lambda s:s[1]!='work',
      success={s for s in states if s[1]=='good'},agents=['t1','t2'],speaker=lambda s:'t1' if s[1]=='work' else None,
      observe=lambda i,s:(fields(s)['turn'],s[2]),actions=['a','b'],
      targets=[('FALSE',set()),('TRUE',states),('Goal',{s for s in states if s[1]=='good'}),('h',{s for s in states if s[0]})])

def get(name):return graph(name=='graph_self_contained') if name.startswith('graph_') else toy(name)

def classes(case,agent):
    result=defaultdict(set)
    for s in case['states']:result[case['observe'](agent,s)].add(s)
    return result

def know(case,agent,target):
    return set().union(*(group for group in classes(case,agent).values() if group<=target))

def ksafe(case,agent,action,target):return know(case,agent,predecessors(case,action,target)['AllPost'])

def ucpre(case,target):
    result=set()
    for agent in case['agents']:
        for action in case['actions']:
            result|={s for s in ksafe(case,agent,action,target) if case['speaker'](s)==agent}
    return result

def winning(case):
    layers=[set(case['success'])]
    while True:
        nxt=layers[-1]|ucpre(case,layers[-1])
        if nxt==layers[-1]:return layers
        assert len(nxt)>len(layers[-1])
        layers.append(nxt)

def policy(case,layers):
    # One choice per entire observation class, using a common lower target layer.
    result=[]
    for agent in case['agents']:
        for observation,group in classes(case,agent).items():
            active={s for s in group if not case['terminal'](s) and case['speaker'](s)==agent}
            if not active or not active&layers[-1]:continue
            assert active==group and group<=layers[-1],('Class not uniformly covered',agent,observation)
            layer=next(k for k,z in enumerate(layers) if group<=z)
            assert layer>0
            choices=[a for a in case['actions'] if group<=ksafe(case,agent,a,layers[layer-1])]
            assert choices,('No uniform action',agent,observation)
            result.append(dict(agent=agent,observation=observation,layer=layer,action=choices[0],states=group))
    return result

def serialized(case,states):return sorted([case['fields'](s) for s in states],key=lambda d:str(sorted(d.items())))
