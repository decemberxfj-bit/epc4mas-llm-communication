"""M6.2 mathematical transitions and separate SMV templates; no model processes."""
from math import factorial
from m1_cases import explore
from m2_cases import serialized
from m3_cases import certificate,raw_edges,safe_edges
from m4_cases import policy_edges,semantics,SPECS

CONFIGS={}
for n in [2,3,4,5]:
    for m in [1,3,5]:CONFIGS[f'curr_n{n}_m{m}_informed']=dict(family='curriculum',n=n,teachers=m,mode='informed')
for n in [2,3,4]:CONFIGS[f'curr_n{n}_m3_aliased']=dict(family='curriculum',n=n,teachers=3,mode='aliased')
for l in [2,6,12]:
    for m in [1,3,5]:
        for b in [2,4]:CONFIGS[f'repair_l{l}_m{m}_b{b}_robust']=dict(family='repair',length=l,teachers=m,branches=b,mode='robust')
for mode in ['disabled','risky']:CONFIGS[f'repair_l2_m3_b2_{mode}']=dict(family='repair',length=2,teachers=3,branches=2,mode=mode)
NAMES=list(CONFIGS)
REPRESENTATIVES=['curr_n2_m3_informed','curr_n2_m3_aliased','repair_l2_m3_b2_robust','repair_l2_m3_b2_disabled','repair_l2_m3_b2_risky']

def curriculum(n,teachers,mode):
    full=(1<<n)-1;informed=mode=='informed'
    learn=lambda j,new:f'learn_{j}_m{new}' if informed else f'learn_{j}'
    echo=lambda mask:f'echo_m{mask}' if informed else 'echo'
    actions=[]
    if informed:
        for mask in range(full+1):
            for j in range(n):
                if not mask&(1<<j):actions.append(learn(j,mask|(1<<j)))
    else:actions=[learn(j,0) for j in range(n)]
    actions+=list(dict.fromkeys(echo(mask) for mask in range(full+1)))+['stop']
    initial={(0,'learning',0,'idle')}
    def step(s):
        mask,phase,turn,last=s
        if phase!='learning':return {'absorbing':{s}}
        nxt=(turn+1)%teachers
        out={echo(mask):{(mask,'learning',nxt,echo(mask))},'stop':{(mask,'good' if mask==full else 'bad',-1,'stop')}}
        for j in range(n):
            if not mask&(1<<j):
                new=mask|(1<<j);a=learn(j,new);out[a]={(new,'learning',nxt,a)}
        return out
    states,edges=explore(initial,step)
    fields=lambda s:dict(progress=f'm{s[0]}',phase=s[1],turn='halt_turn' if s[2]<0 else f't{s[2]+1}_turn',last_action=s[3])
    c=dict(states=states,edges=edges,initial=initial,fields=fields,actions=actions,
        agents=[f't{i+1}' for i in range(teachers)],speaker=lambda s:None if s[2]<0 else f't{s[2]+1}',
        observe=lambda i,s:(s[2],s[3]),terminal=lambda s:s[1]!='learning',goal=lambda s:s[1]=='good',
        success={s for s in states if s[1]=='good'},parameters=dict(family='curriculum',n=n,teachers=teachers,mode=mode),
        diagnostic=dict(Complete={s for s in states if s[0]==full},Incomplete={s for s in states if s[0]!=full}),
        anticipated=dict(initial_covered=informed,initial_bound=n+1 if informed else None,
            complete_paths=factorial(n) if informed else None))
    return c

def repair(length,teachers,branches,mode):
    actions=[f'teach_{k}' for k in range(length)]+[f'echo_{k}' for k in range(length+1)]+[
        'inspect','pending_echo','repair']+[f'fix_{h}' for h in range(branches)]+['cert_echo','stop']
    initial={('level_0',0,0,'idle')}
    def step(s):
        phase,h,turn,last=s
        if phase in ['good','bad']:return {'absorbing':{s}}
        nxt=(turn+1)%teachers
        out={'stop':{('good' if phase=='certified' else 'bad',h,-1,'stop')}}
        if phase.startswith('level_'):
            k=int(phase[6:]);a=f'echo_{k}';out[a]={(phase,h,nxt,a)}
            if k<length:a=f'teach_{k}';out[a]={(f'level_{k+1}',h,nxt,a)}
            else:out['inspect']={('pending',v,nxt,'inspect') for v in range(branches)}
        elif phase=='pending':
            out['pending_echo']={(phase,h,nxt,'pending_echo')}
            if mode!='disabled' or h!=0:
                out['repair']={('certified',0,nxt,'repair')}
                if mode=='risky' and h!=0:out['repair'].add(('bad',h,-1,'repair'))
            for j in range(branches):
                a=f'fix_{j}';out[a]={('certified',0,nxt,a)} if h==j else {('bad',h,-1,a)}
        else:out['cert_echo']={(phase,h,nxt,'cert_echo')}
        return out
    states,edges=explore(initial,step)
    fields=lambda s:dict(phase=s[0],latent=f'h{s[1]}',turn='halt_turn' if s[2]<0 else f't{s[2]+1}_turn',last_action=s[3])
    return dict(states=states,edges=edges,initial=initial,fields=fields,actions=actions,
        agents=[f't{i+1}' for i in range(teachers)],speaker=lambda s:None if s[2]<0 else f't{s[2]+1}',
        observe=lambda i,s:(s[2],s[3]),terminal=lambda s:s[0] in ['good','bad'],goal=lambda s:s[0]=='good',
        success={s for s in states if s[0]=='good'},parameters=dict(family='repair',length=length,teachers=teachers,branches=branches,mode=mode),
        diagnostic=dict(Checkpoint={s for s in states if s[0]=='pending'},NeedsRepair={s for s in states if s[0]=='pending' and s[1]!=0}),
        anticipated=dict(initial_covered=mode=='robust',initial_bound=length+3 if mode=='robust' else None,
            complete_paths=branches if mode=='robust' else None))

def get(name):
    p=CONFIGS[name];return curriculum(p['n'],p['teachers'],p['mode']) if p['family']=='curriculum' else repair(p['length'],p['teachers'],p['branches'],p['mode'])

def specs(c):
    return SPECS+([('C1','EF (!Term & Complete & EX (Term & Goal))'),('C2','EF (!Term & Incomplete & EX (Term & !Goal))')]
        if c['parameters']['family']=='curriculum' else [('B1','EF (NeedsRepair & EF (Term & Goal))'),('B2','EF (Checkpoint & EX (Term & !Goal))')])

def semantic(c,edges):
    result=semantics(c,edges);states=c['states'];succ={s:set() for s in states}
    for s,a,t in edges:succ[s].add(t)
    def ef(target):
        z=set(target)
        while True:
            new=z|{s for s in states if succ[s]&z}
            if new==z:return z
            z=new
    bad={s for s in states if c['terminal'](s) and not c['goal'](s)}
    if c['parameters']['family']=='curriculum':
        success_step={s for s in c['diagnostic']['Complete'] if not c['terminal'](s) and succ[s]&c['success']}
        failure_step={s for s in c['diagnostic']['Incomplete'] if not c['terminal'](s) and succ[s]&bad}
        extra=[c['initial']<=ef(success_step),c['initial']<=ef(failure_step)]
    else:
        repairable=c['diagnostic']['NeedsRepair']&ef(c['success'])
        failure_step={s for s in c['diagnostic']['Checkpoint'] if succ[s]&bad}
        extra=[c['initial']<=ef(repairable),c['initial']<=ef(failure_step)]
    result['values']+=extra;return result

def expected(name):
    c=get(name);v=certificate(c)
    assert v['initial_covered']==c['anticipated']['initial_covered'],(name,'Independent analytic coverage disagrees')
    if v['initial_covered']:assert max(v['rank'][s] for s in c['initial'])==c['anticipated']['initial_bound']
    variants=['raw','full_information']
    if v['initial_covered'] and v['local_valid']:variants=['raw','w_only','full_information','epistemic_progress']
    return c,v,{kind:semantic(c,policy_edges(c,kind,v)) for kind in variants}

def smv(name):
    p=CONFIGS[name];c=get(name);m=p['teachers']
    turns=[f't{i+1}_turn' for i in range(m)]+['halt_turn']
    nxt='case '+' '.join(f'turn = t{i+1}_turn : t{(i+1)%m+1}_turn;' for i in range(m))+' TRUE : halt_turn; esac'
    lines=['-- M6.2 generated finite symbolic model; no LLM or fallback.',
        '-- Observations: turn, last_action. Goal is a declared synthetic target.', 'MODULE main','VAR']
    clauses=[]
    if p['family']=='curriculum':
        n=p['n'];full=(1<<n)-1;informed=p['mode']=='informed'
        lines+=['  progress : {'+', '.join(f'm{k}' for k in range(full+1))+'};','  phase : {learning, good, bad};']
        holding='next(progress) = progress & next(phase) = phase'
        clauses+=['(next(last_action) = stop & next(progress) = progress & next(turn) = halt_turn & next(phase) = case progress = m'+str(full)+' : good; TRUE : bad; esac)']
        for mask in range(full+1):
            a=f'echo_m{mask}' if informed else 'echo'
            clauses.append(f'(progress = m{mask} & next(last_action) = {a} & next(progress) = progress & next(phase) = learning & next(turn) = {nxt})')
            for j in range(n):
                if mask&(1<<j):continue
                new=mask|(1<<j);a=f'learn_{j}_m{new}' if informed else f'learn_{j}'
                clauses.append(f'(progress = m{mask} & next(last_action) = {a} & next(progress) = m{new} & next(phase) = learning & next(turn) = {nxt})')
        definitions=['  Term := phase = good | phase = bad;','  Goal := phase = good;',f'  Complete := progress = m{full};',f'  Incomplete := progress != m{full};']
        init='progress = m0 & phase = learning'
    else:
        l=p['length'];b=p['branches'];mode=p['mode']
        lines+=['  phase : {'+', '.join([f'level_{k}' for k in range(l+1)]+['pending','certified','good','bad'])+'};',
            '  latent : {'+', '.join(f'h{h}' for h in range(b))+'};']
        holding='next(phase) = phase & next(latent) = latent'
        clauses.append('(next(last_action) = stop & next(latent) = latent & next(turn) = halt_turn & next(phase) = case phase = certified : good; TRUE : bad; esac)')
        for k in range(l+1):
            clauses.append(f'(phase = level_{k} & next(last_action) = echo_{k} & next(phase) = phase & next(latent) = latent & next(turn) = {nxt})')
            if k<l:clauses.append(f'(phase = level_{k} & next(last_action) = teach_{k} & next(phase) = level_{k+1} & next(latent) = latent & next(turn) = {nxt})')
        clauses.append(f'(phase = level_{l} & next(last_action) = inspect & next(phase) = pending & ('+' | '.join(f'next(latent) = h{h}' for h in range(b))+f') & next(turn) = {nxt})')
        clauses.append(f'(phase = pending & next(last_action) = pending_echo & next(phase) = phase & next(latent) = latent & next(turn) = {nxt})')
        guard=' & latent != h0' if mode=='disabled' else ''
        clauses.append(f'(phase = pending{guard} & next(last_action) = repair & next(phase) = certified & next(latent) = h0 & next(turn) = {nxt})')
        if mode=='risky':clauses.append('(phase = pending & latent != h0 & next(last_action) = repair & next(phase) = bad & next(latent) = latent & next(turn) = halt_turn)')
        for h in range(b):
            clauses.append(f'(phase = pending & next(last_action) = fix_{h} & next(phase) = case latent = h{h} : certified; TRUE : bad; esac & next(latent) = case latent = h{h} : h0; TRUE : latent; esac & next(turn) = case latent = h{h} : {nxt}; TRUE : halt_turn; esac)')
        clauses.append(f'(phase = certified & next(last_action) = cert_echo & next(phase) = phase & next(latent) = latent & next(turn) = {nxt})')
        definitions=['  Term := phase = good | phase = bad;','  Goal := phase = good;','  Checkpoint := phase = pending;','  NeedsRepair := phase = pending & latent != h0;']
        init='phase = level_0 & latent = h0'
    lines+=['  turn : {'+', '.join(turns)+'};','  last_action : {'+', '.join(['idle']+c['actions'])+'};']
    lines += [f'  t{i+1} : view(turn, last_action);' for i in range(m)]
    lines+=['DEFINE']+definitions+['INIT '+init+' & turn = t1_turn & last_action = idle','TRANS',
        f'  (Term & {holding} & next(turn) = turn & next(last_action) = last_action) |',
        '  (!Term & (\n    '+' |\n    '.join(clauses)+'\n  ))']
    lines+=['-- '+key+'\nSPEC '+formula for key,formula in specs(c)]
    lines+=['MODULE view(ObsPrm_turn, ObsPrm_last_action)','DEFINE observing := TRUE;']
    return '\n'.join(lines)+'\n'
