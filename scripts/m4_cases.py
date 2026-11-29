"""M4 explicit experiment definitions, separate from C/BDD and SMV parsing."""
from collections import defaultdict
from m1_cases import explore
from m2_cases import classes, winning, serialized
from m3_cases import get as core_get, certificate, raw_edges, safe_edges, goal_states

CORE=['graph_original','graph_self_contained','knowledge_hidden','knowledge_informed',
      'knowledge_disabled','nondeterministic','nonabsorbing_goal']
PARAMETERS=[(l,m,b) for l in [2,4,8] for m in [1,3,5] for b in [1,2]]
FAMILY=[f'chain_l{l}_m{m}_b{b}' for l,m,b in PARAMETERS]
NAMES=CORE+FAMILY
SPECS=[('R1','AF (Term & Goal)'),('R2','AG (Term -> Goal)'),('R3','EG !Term'),
       ('R4','AF Term'),('R5','EF (Term & Goal)'),('R6','AG (Term -> AX Term)'),
       ('D1','AG (EX TRUE)')]
GRAPH_SPECS=[('G1','EF (Term & Goal & SolutionOne)'),('G2','EF (Term & Goal & SolutionTwo)'),
             ('G3','EF (!Term & BadCandidate & EF (Term & Goal))'),('G4','EF (Term & !Goal)')]

def parameters(name):
    import re
    match=re.fullmatch(r'chain_l(\d+)_m(\d+)_b(\d+)',name)
    return tuple(map(int,match.groups()))

def chain(length,teachers,branches):
    # q is hidden, but every nonterminal message identifies its current stage.
    # color changes nondeterministically and is hidden; it does not change Goal.
    initial={(0,0,0,'idle')}
    actions=[f'teach_{k}' for k in range(length)]+[f'repeat_{k}' for k in range(length+1)]+['stop']
    def step(s):
        q,color,turn,last=s
        if q in [-1,-2]:return {'absorbing':{s}}
        nxt=(turn+1)%teachers
        result={f'repeat_{q}':{(q,color,nxt,f'repeat_{q}')},
                'stop':{(-1 if q==length else -2,color,-1,'stop')}}
        if q<length:result[f'teach_{q}']={(q+1,c,nxt,f'teach_{q}') for c in range(branches)}
        return result
    states,edges=explore(initial,step)
    fields=lambda s:dict(q='good' if s[0]==-1 else 'bad' if s[0]==-2 else f'level_{s[0]}',
                         color=f'c{s[1]}',turn='halt_turn' if s[2]<0 else f't{s[2]+1}_turn',last_action=s[3])
    case=dict(states=states,edges=edges,fields=fields,initial=initial,
      terminal=lambda s:s[0]<0,goal=lambda s:s[0]==-1,success={s for s in states if s[0]==-1},
      agents=[f't{k+1}' for k in range(teachers)],actions=actions,
      speaker=lambda s:None if s[2]<0 else f't{s[2]+1}',observe=lambda i,s:(s[2],s[3]),
      parameters=dict(length=length,teachers=teachers,branches=branches))
    return case

def get(name):return chain(*parameters(name)) if name in FAMILY else core_get(name)

def physical_layers(case):
    layers=[set(case['success'])]
    while True:
        more={s for s in case['states'] if not case['terminal'](s) and any(
          ts and ts<=layers[-1] for a,ts in case['edges'][s].items() if a in case['actions'])}
        new=layers[-1]|more
        if new==layers[-1]:return layers
        layers.append(new)

def policy_edges(case,kind,cert=None):
    if kind=='raw':return raw_edges(case)
    cert=certificate(case) if cert is None else cert
    if kind=='epistemic_progress':return safe_edges(case,cert)
    # Preserve ALL original edges out of Success. A nonabsorbing success must
    # remain visible as a failed stopping contract, never clipped into success.
    result={(s,a,t) for s,a,t in raw_edges(case) if s in case['success']}
    if kind=='w_only':
        w=set(cert['rank'])
        for i in case['agents']:
            for group in classes(case,i).values():
                if not group or not group<=w or any(case['speaker'](s)!=i for s in group):continue
                for a in case['actions']:
                    if all((ts:=case['edges'][s].get(a,set())) and ts<=w for s in group):
                        result|={(s,a,t) for s in group for t in case['edges'][s][a]}
    elif kind=='full_information':
        layers=physical_layers(case);rank={s:k for k,z in reversed(list(enumerate(layers))) for s in z}
        for s,k in rank.items():
            if not k or case['terminal'](s):continue
            for a,ts in case['edges'][s].items():
                if ts and ts<=layers[k-1]:result|={(s,a,t) for t in ts}
    else:raise ValueError(kind)
    return result

def uniform(case,edges):
    actions=defaultdict(set)
    for s,a,t in edges:actions[s].add(a)
    for i in case['agents']:
        for group in classes(case,i).values():
            active={s for s in group if case['speaker'](s)==i}
            if active and len({tuple(sorted(actions[s])) for s in active})>1:return False
    return True

def semantics(case,edges):
    domain=case['states'];succ={s:set() for s in domain}
    for s,a,t in edges:succ[s].add(t)
    reached=set(case['initial'])
    while True:
        new=reached|set().union(*(succ[s] for s in reached))
        if new==reached:break
        reached=new
    term={s for s in domain if case['terminal'](s)};goal=goal_states(case);success=term&goal
    def ef(target):
        z=set(target)
        while True:
            new=z|{s for s in domain if succ[s]&z}
            if new==z:return z
            z=new
    def af(target):
        z=set(target)
        while True:
            new=z|{s for s in domain if succ[s] and succ[s]<=z}
            if new==z:return z
            z=new
    z=domain-term
    while True:
        new={s for s in z if succ[s]&z}
        if new==z:break
        z=new
    total=all(succ[s] for s in reached)
    values=[case['initial']<=af(success),not bool(reached&(term-goal)),case['initial']<=z,
            case['initial']<=af(term),case['initial']<=ef(success),
            all(succ[s]<=term for s in reached&term),total]
    if len(case['agents'])==3 and hasattr(next(iter(domain)),'student_candidate'):
        one={s for s in success if s.student_candidate=='candidate_one'}
        two={s for s in success if s.student_candidate=='candidate_two'}
        bad={s for s in domain-term if s.student_candidate=='candidate_bad'}
        values += [case['initial']<=ef(one),case['initial']<=ef(two),
                   case['initial']<=ef(bad&ef(success)),case['initial']<=ef(term-goal)]
    return dict(values=values,total=total,reachable=len(reached),edges=len(edges),
                observation_uniform=uniform(case,edges))

def expected(name):
    c=get(name);v=certificate(c)
    variants=['raw','w_only','full_information']
    if v['local_valid'] and v['initial_covered']:variants+=['epistemic_progress']
    # W-only has no legal continuation if initial is outside W. Do not pretend
    # that an empty continuation proves universal success in the old checker.
    if not v['initial_covered']:variants.remove('w_only')
    return c,v,{k:semantics(c,policy_edges(c,k,v)) for k in variants}

def smv_chain(length,teachers,branches):
    qvalues=[f'level_{k}' for k in range(length+1)]+['good','bad']
    turns=[f't{k+1}_turn' for k in range(teachers)]+['halt_turn']
    actions=['idle']+[f'teach_{k}' for k in range(length)]+[f'repeat_{k}' for k in range(length+1)]+['stop']
    lines=['-- M4 synthetic communication family; generated from parameters, not C output.',
      '-- Teachers observe turn and last_action only; q/color/rank are not observations.',
      'MODULE main','VAR','  q : {'+', '.join(qvalues)+'};','  color : {c0, c1, c2, c3};',
      '  turn : {'+', '.join(turns)+'};','  last_action : {'+', '.join(actions)+'};']
    lines += [f'  t{k+1} : view(turn, last_action);' for k in range(teachers)]
    lines += ['DEFINE','  Term := q = good | q = bad;','  Goal := q = good;',
      'INIT q = level_0 & color = c0 & turn = t1_turn & last_action = idle','TRANS',
      '  (Term & next(q) = q & next(color) = color & next(turn) = turn & next(last_action) = last_action) |',
      '  (!Term & (','    (next(last_action) = stop & next(turn) = halt_turn & next(color) = color &',
      f'     next(q) = case q = level_{length} : good; TRUE : bad; esac) |',
      '    (next(turn) = case '+ ' '.join(f'turn = t{k+1}_turn : t{(k+1)%teachers+1}_turn;' for k in range(teachers))+' TRUE : halt_turn; esac & (']
    clauses=[]
    for k in range(length):
        clauses.append(f'(q = level_{k} & next(last_action) = teach_{k} & next(q) = level_{k+1} & ('+
                       ' | '.join(f'next(color) = c{b}' for b in range(branches))+'))')
    for k in range(length+1):clauses.append(f'(q = level_{k} & next(last_action) = repeat_{k} & next(q) = q & next(color) = color)')
    lines+=['      '+' |\n      '.join(clauses),'    ))))']
    lines+=['SPEC '+formula for key,formula in SPECS]
    lines+=['MODULE view(ObsPrm_turn, ObsPrm_last_action)','DEFINE observing := TRUE;']
    return '\n'.join(lines)+'\n'
