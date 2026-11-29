"""M4 model rendering/identity helpers; no subprocess calls."""
from pathlib import Path
import hashlib,json
from m4_cases import SPECS,GRAPH_SPECS,FAMILY,policy_edges
from prepare_m4 import model
from verify_m1 import state_key
ROOT=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
def bindings(c):
    if 'parameters' in c:return ';'.join(i+':turn = '+i+'_turn' for i in c['agents'])
    from run_m3 import binding
    return binding(c)
def query(c,op='show_safe_actions',action=None,path=None,select=None):
    s=op+' -v last_action -a "'+','.join(c['actions'])+'" -b "'+bindings(c)+'" -t Term -p Goal'
    if action is not None:s+=' -c '+action
    if path is not None:s+=' -o "'+str(path)+'"'
    if select is not None:s+=' -s "'+select+'"'
    return s
def specs(case):
    return SPECS+(GRAPH_SPECS if hasattr(next(iter(case['states'])),'student_candidate') else [])
def sid_mapping(case):return {s:k for k,s in enumerate(sorted(case['states'],key=lambda s:json.dumps(case['fields'](s),sort_keys=True)))}
def render(case,edges,path,mapping=None):
    sid=sid_mapping(case) if mapping is None else mapping
    pred=lambda states:'FALSE'+''.join(' | sid = '+str(sid[s]) for s in sorted(states,key=lambda s:sid[s]))
    term={s for s in case['states'] if case['terminal'](s)}
    from m3_cases import goal_states
    lines=['-- M4 explicit comparative model. Knowledge was evaluated in original R, never here.',
      'MODULE main','VAR sid : 0..'+str(len(sid)-1)+';','DEFINE','  Term := '+pred(term)+';',
      '  Goal := '+pred(goal_states(case))+';']
    if len(specs(case))>len(SPECS):
        for name,value in [('SolutionOne','candidate_one'),('SolutionTwo','candidate_two'),('BadCandidate','candidate_bad')]:
            lines+=['  '+name+' := '+pred({s for s in sid if s.student_candidate==value})+';']
    lines+=['INIT '+pred(case['initial']),'TRANS FALSE']
    lines+=[' | (sid = '+str(s)+' & next(sid) = '+str(t)+')' for s,t in sorted({(sid[s],sid[t]) for s,a,t in edges})]
    lines+=['-- '+key+'\nSPEC '+formula for key,formula in specs(case)]
    path.write_text('\n'.join(lines)+'\n',encoding='utf-8',newline='\n')
    save(Path(str(path)+'.mapping.json'),{str(i):case['fields'](s) for s,i in sid.items()})
    return sid
def augment_native(case,source,target,mapping):
    # Preserve original C transition/invariant/initial text byte-for-byte up to
    # its specifications; add only DEFINE diagnostics and expanded CTL list.
    text=source.read_text(encoding='utf-8');prefix=text.split('SPEC ',1)[0]
    if len(specs(case))>len(SPECS):
        pred=lambda states:'FALSE'+''.join(' | sid = '+str(mapping[s]) for s in sorted(states,key=lambda s:mapping[s]))
        extra='DEFINE\n'
        for name,value in [('SolutionOne','candidate_one'),('SolutionTwo','candidate_two'),('BadCandidate','candidate_bad')]:
            extra+='  '+name+' := '+pred({s for s in mapping if s.student_candidate==value})+';\n'
        prefix+=extra
    target.write_text(prefix+'\n'+'\n'.join('-- '+key+'\nSPEC '+f for key,f in specs(case))+'\n',encoding='utf-8',newline='\n')
