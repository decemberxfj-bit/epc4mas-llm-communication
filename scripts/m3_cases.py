"""Explicit M3 certificates; enumerate successors/observations, never call C."""
from m2_cases import get as m2_get,winning,classes,know,serialized
from m1_cases import explore,predecessors

NAMES=['knowledge_hidden','knowledge_informed','knowledge_disabled','knowledge_fair',
       'graph_original','graph_self_contained','nondeterministic','nonabsorbing_goal']
REASONS=['TERMINATED','UNCERTIFIED','DISABLED','NOT_KNOWN_ENABLED','NOT_KNOWN_SAFE','NO_STRICT_PROGRESS','SAFE']

def get(name):
    if name not in ['nondeterministic','nonabsorbing_goal']:return m2_get(name)
    if name=='nondeterministic':
        actions=['go','finish','stay','stop'];initial={('start','idle')}
        def phase(s):return 'start_phase' if s[0]=='start' else 'middle_phase' if s[0].startswith('mid_') else 'terminal_phase'
        def step(s):
            q,last=s
            if q in ['good','bad']:return {'absorbing':{s}}
            go={'mid_one','mid_two'} if q=='start' else {'good' if q=='mid_one' else 'bad'}
            return {'go':{(x,'go') for x in go},'finish':{('bad' if q=='start' else 'good','finish')},'stay':{(q,'stay')},'stop':{('bad','stop')}}
        fields=lambda s:dict(q=s[0],last_action=s[1],phase=phase(s))
        terminal=lambda s:s[0] in ['good','bad'];goal=lambda s:s[0]=='good'
        observe=lambda i,s:(phase(s),s[1])
    else:
        actions=['advance','reopen'];initial={('start','advance')}
        def step(s):return {'advance':{('done','advance')}} if s[0]=='start' else {'reopen':{('start','reopen')}}
        fields=lambda s:dict(q=s[0],last_action=s[1]);terminal=lambda s:s[0]=='done';goal=terminal
        observe=lambda i,s:s
    states,edges=explore(initial,step)
    return dict(states=states,edges=edges,fields=fields,initial=initial,terminal=terminal,goal=goal,
      success={s for s in states if terminal(s) and goal(s)},agents=['t1'],actions=actions,
      speaker=lambda s:None if terminal(s) else 't1',observe=observe)

def goal_states(case):
    if 'goal' in case:return {s for s in case['states'] if case['goal'](s)}
    if len(case['agents'])==3:return {s for s in case['states'] if s.goal()}
    return {s for s in case['states'] if case['fields'](s)['q']=='good'}

def certificate(case):
    layers=winning(case)
    rank={s:next(k for k,z in enumerate(layers) if s in z) for s in layers[-1]}
    allowed={}
    for i in case['agents']:
        for a in case['actions']:
            allowed[i,a]=set()
            for group in classes(case,i).values():
                if not group or any(case['speaker'](s)!=i for s in group):continue
                if not group<=rank.keys():continue
                rs={rank[s] for s in group}
                assert len(rs)==1,'Observation class has nonuniform rank'
                k=next(iter(rs))
                if k and all(case['edges'][s].get(a,set()) and all(t in rank and rank[t]<k for t in case['edges'][s][a]) for s in group):
                    allowed[i,a]|=group
    covered=set().union(*allowed.values())
    success_closed=all(case['edges'][s] and all(t in case['success'] for ts in case['edges'][s].values() for t in ts) for s in case['success'])
    local=success_closed and covered==layers[-1]-case['success']
    return dict(layers=layers,rank=rank,allowed=allowed,local_valid=local,initial_covered=case['initial']<=layers[-1])

def classify(case,cert,action,selected=None):
    selected=case['states'] if selected is None else selected
    result={r:set() for r in REASONS};worlds={};posts={}
    for s in selected:
        if case['terminal'](s):r='TERMINATED'
        elif s not in cert['rank']:r='UNCERTIFIED'
        else:
            i=case['speaker'](s);group=classes(case,i)[case['observe'](i,s)]
            if not case['edges'][s].get(action,set()):r='DISABLED'
            elif any(not case['edges'][t].get(action,set()) for t in group):r='NOT_KNOWN_ENABLED'
            elif any(not case['edges'][t][action]<=cert['rank'].keys() for t in group):r='NOT_KNOWN_SAFE'
            elif s not in cert['allowed'][i,action]:r='NO_STRICT_PROGRESS'
            else:r='SAFE'
        result[r].add(s)
    for i in case['agents']:
        for k in range(1,len(cert['layers'])):
            rejected={s for s in selected if cert['rank'].get(s)==k and case['speaker'](s)==i and s not in result['SAFE']}
            possible=set().union(*(classes(case,i)[case['observe'](i,s)] for s in rejected)) if rejected else set()
            bad={s for s in possible if not case['edges'][s].get(action,set()) or not case['edges'][s][action]<=cert['layers'][k-1]}
            worlds[i,k]=bad
            posts[i,k]=set().union(*(case['edges'][s].get(action,set())-cert['layers'][k-1] for s in bad)) if bad else set()
    return result,worlds,posts

def raw_edges(case):
    return {(s,a,t) for s,acts in case['edges'].items() for a,ts in acts.items() for t in ts}

def safe_edges(case,cert):
    return {(s,a,t) for s,a,t in raw_edges(case) if
       (s in case['success'] and t in case['success']) or
       (not case['terminal'](s) and s in cert['allowed'].get((case['speaker'](s),a),set()))}
