"""Post-smoke supplemental fixture; original pre-C oracle stays byte-unchanged."""
from m3_cases import get as original_get,NAMES as ORIGINAL_NAMES,certificate,classify,goal_states
from m1_cases import explore
NAMES=ORIGINAL_NAMES+['epistemic_disabled']
def get(name):
    if name!='epistemic_disabled':return original_get(name)
    initial={(h,'work','idle') for h in [False,True]}
    def step(s):
        h,q,last=s
        if q!='work':return {'absorbing':{s}}
        result={'finish':{(h,'good','finish')},'wait':{(h,'work','wait')},'stop':{(h,'bad','stop')}}
        if h:result['partial']={(h,'good','partial')}
        return result
    states,edges=explore(initial,step)
    return dict(states=states,edges=edges,fields=lambda s:dict(h=s[0],q=s[1],last_action=s[2]),
      initial=initial,terminal=lambda s:s[1]!='work',goal=lambda s:s[1]=='good',success={s for s in states if s[1]=='good'},
      agents=['t1'],actions=['partial','finish','wait','stop'],speaker=lambda s:'t1' if s[1]=='work' else None,
      observe=lambda i,s:(s[1],s[2]))
