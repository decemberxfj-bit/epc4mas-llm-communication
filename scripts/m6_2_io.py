"""M6.2 source/diagnostic rendering and identities; no process calls."""
from pathlib import Path
import hashlib,json
from m6_2_cases import specs
from m3_cases import goal_states
ROOT=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf-8',newline='\n')
def model(name):return ROOT/'models/m6_2'/(name+'.smv')
def query(c,op='show_safe_actions',action=None,path=None,select=None):
    bindings=';'.join(i+':turn = '+i+'_turn' for i in c['agents'])
    text=op+' -v last_action -a "'+','.join(c['actions'])+'" -b "'+bindings+'" -t Term -p Goal'
    if action is not None:text+=' -c '+action
    if path is not None:text+=' -o "'+str(path)+'"'
    if select is not None:text+=' -s "'+select+'"'
    return text
def sid_mapping(c):return {s:i for i,s in enumerate(sorted(c['states'],key=lambda s:json.dumps(c['fields'](s),sort_keys=True)))}
def predicate(states,sid):return 'FALSE'+''.join(' | sid = '+str(sid[s]) for s in sorted(states,key=lambda s:sid[s]))
def diagnostic(c,sid):return '\n'.join('  '+key+' := '+predicate(states,sid)+';' for key,states in c['diagnostic'].items())
def render(c,edges,path):
    sid=sid_mapping(c)
    lines=['-- M6.2 independent comparative relation. Knowledge is never recomputed here.',
        'MODULE main','VAR sid : 0..'+str(len(sid)-1)+';','DEFINE',
        '  Term := '+predicate({s for s in c['states'] if c['terminal'](s)},sid)+';',
        '  Goal := '+predicate(goal_states(c),sid)+';',diagnostic(c,sid),
        'INIT '+predicate(c['initial'],sid),'TRANS FALSE']
    lines+=[' | (sid = '+str(s)+' & next(sid) = '+str(t)+')' for s,t in sorted({(sid[s],sid[t]) for s,a,t in edges})]
    lines+=['-- '+key+'\nSPEC '+formula for key,formula in specs(c)]
    path.write_text('\n'.join(lines)+'\n',encoding='utf-8',newline='\n')
    save(Path(str(path)+'.mapping.json'),{str(i):c['fields'](s) for s,i in sid.items()})
    return sid
def augment(c,source,target,sid):
    prefix=source.read_text(encoding='utf-8').split('SPEC ',1)[0]
    target.write_text(prefix+'\nDEFINE\n'+diagnostic(c,sid)+'\n'+
        '\n'.join('-- '+key+'\nSPEC '+formula for key,formula in specs(c))+'\n',encoding='utf-8',newline='\n')
    save(Path(str(target)+'.mapping.json'),{str(i):c['fields'](s) for s,i in sid.items()})
