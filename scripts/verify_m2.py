#!/usr/bin/env python3
"""Offline, complete-state comparison of M2 C output with frozen explicit sets."""
from pathlib import Path
import argparse,hashlib,json,re
from m2_cases import get,know,ksafe,ucpre,winning,policy,serialized
from m1_cases import predecessors
from verify_m1 import state_key
ROOT=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def keys(rows):return {state_key(x) for x in rows}
def parse(text):
    result=[]
    for command,body,before,after in re.findall(r'M2_BEGIN ([^\n]+)\n(.*?)M2_END refs_before=(\d+) refs_after=(\d+)',text,re.S):
        sets={}
        for name,raw,end,count in re.findall(r'M1_SET (\w+)\n(.*?)M1_END_SET (\w+) (\d+)\n',body,re.S):
            assert name==end and name not in sets
            rows=[]
            for state in re.split(r'M1_STATE \d+\n',raw)[1:]:
                fields={}
                for k,v in re.findall(r'^\s*([^=\n]+?)\s*=\s*([^\n]+)\s*$',state,re.M):
                    v=v.strip();fields[k.strip()]={'TRUE':True,'FALSE':False,'1':True,'0':False}.get(v,v)
                rows.append(state_key(fields))
            assert len(rows)==int(count) and len(set(rows))==len(rows),(name,count,len(rows))
            sets[name]=set(rows)
        assert 'M2_DOMAIN FIXED_RAW_REACHABLE' in body
        result.append(dict(command=command,body=body,sets=sets,before=int(before),after=int(after)))
    return result

def check_message_refinement():
    old,new=get('graph_original'),get('graph_self_contained')
    refined={'verify_one_pass','verify_two_pass','verify_bad_fail'}
    def label(a):return 'verify_candidate' if a in refined else a
    def key(case,s):
        fields=case['fields'](s);fields['last_action']=label(fields['last_action']);return state_key(fields)
    old_states={key(old,s) for s in old['states']};new_states={key(new,s) for s in new['states']}
    assert old_states==new_states and len(new_states)==len(new['states'])
    def edges(case):return {(key(case,s),label(a),key(case,t)) for s,acts in case['edges'].items() for a,targets in acts.items() for t in targets}
    assert edges(old)==edges(new)
    assert {key(old,s) for s in old['success']}=={key(new,s) for s in new['success']}
    return dict(status='PASS',coarsening='Three verification result messages mapped to verify_candidate',
      bijective_states=len(old_states),matching_label_coarsened_transitions=len(edges(old)),success_preserved=True)

def main():
    p=argparse.ArgumentParser();p.add_argument('--run-id',required=True);a=p.parse_args()
    assert re.fullmatch(r'[A-Za-z0-9_-]+',a.run_id)
    out=ROOT/'results/m2'/a.run_id;meta=json.loads((out/'execution.json').read_text(encoding='utf-8'))
    for path,expected in meta['input_sha256'].items():assert sha(ROOT/path)==expected,('Changed input',path)
    for path,expected in json.loads((ROOT/'results/m2/pre_implementation/protected.sha256.json').read_text()).items():assert sha(ROOT/path)==expected,('Changed protected M0/M1 file',path)
    fixed_path=ROOT/'models/m2/expected_before_c.json'
    assert sha(fixed_path)==(ROOT/'results/m2/pre_implementation/expected.sha256').read_text().split()[0]
    fixed=json.loads(fixed_path.read_text(encoding='utf-8'))
    for path,expected in fixed['inputs'].items():assert sha(ROOT/path)==expected,('Changed pre-C oracle/model',path)
    count=0;comparisons=0;memberships=0;results=[];seen={}
    def compare(name,q,row):
        nonlocal count,comparisons,memberships
        case=get(name);expect=fixed['models'][name];sets=row['sets'];wanted={'DOMAIN':keys(expect['domain'])}
        assert row['command']=='compute_comm_'+q['op']
        assert re.search(r'^M2_TARGET (.+)$',row['body'],re.M)[1]==q['target']
        assert re.search(r'^M2_TERM (.+)$',row['body'],re.M)[1]=='Term'
        if q.get('agent'):assert 'M2_AGENT '+q['agent']+'\n' in row['body']
        if q.get('action'):assert 'M2_ACTIONS '+q['action']+'\n' in row['body']
        if q['op']=='winning':
            layers=winning(case);assert [serialized(case,z) for z in layers]==expect['layers']
            wanted.update({'LAYER_'+str(k):keys(z) for k,z in enumerate(expect['layers'])})
            wanted['Winning']=keys(expect['layers'][-1])
            for i,agent in enumerate(case['agents']):
                for j,action in enumerate(case['actions']):
                    states=set()
                    for entry in policy(case,layers):
                        if entry['agent']==agent and entry['action']==action:states|=entry['states']
                    wanted['POLICY_'+str(i)+'_'+str(j)]=keys(serialized(case,states))
            assert 'M2_INITIAL_ALL_WINNING '+str(expect['initial_all_winning']).upper()+'\n' in row['body']
            assert 'M2_POLICY_UNIFORM TRUE\n' in row['body']
            assert 'M2_LAYERS '+str(len(layers))+'\n' in row['body']
        else:
            entry=next(x for x in expect['queries'] if x['target']==q['target'])
            target=next(z for expr,z in case['targets'] if expr==q['target'])
            if q['op']=='knowledge':
                wanted['Knowledge']=keys(entry['knowledge'][q['agent']])
                assert wanted['Knowledge']==keys(serialized(case,know(case,q['agent'],target)))
            elif q['op']=='ksafe':
                wanted['KSafe']=keys(entry['ksafe'][q['agent']][q['action']])
                wanted['AllPost']=keys(serialized(case,predecessors(case,q['action'],target)['AllPost']))
                assert wanted['KSafe']==keys(serialized(case,ksafe(case,q['agent'],q['action'],target)))
            else:
                wanted['UCPre']=keys(entry['ucpre']);assert wanted['UCPre']==keys(serialized(case,ucpre(case,target)))
        assert sets.keys()==wanted.keys(),(name,q,sets.keys(),wanted.keys())
        for op,want in wanted.items():
            assert sets[op]==want,(name,q,op,'missing',str(want-sets[op])[:400],'extra',str(sets[op]-want)[:400])
            comparisons+=1;memberships+=len(case['states'])
        count+=1
    for session in meta['sessions']:
        text=(out/(session['label']+'.stdout.log')).read_text(encoding='utf-8')
        err=(out/(session['label']+'.stderr.log')).read_text(encoding='utf-8')
        assert 'M2_ERROR' not in text+err and 'M1_ERROR' not in text+err and 'unknown command' not in err
        actual=parse(text);assert len(actual)==len(session['queries']),(session['label'],len(actual),len(session['queries']),err[-1000:])
        for q,row in zip(session['queries'],actual):compare(session['case'],q,row)
        if session.get('repeat'):assert len({x['after'] for x in actual[5:]})==1,('Reference count grows',[x['after'] for x in actual])
        if session.get('check_ctl'):
            truths=[x=='TRUE' for x in re.findall(r'^(TRUE|FALSE)\s*$',text,re.M)]
            if session['case'].startswith('graph_'):
                expected=[True,False,False,True,True,True,True,True,True,True,True,False,False]
                if session['case']=='graph_self_contained':expected += [True]*5
            else:
                expected=[session['case'] not in ['knowledge_disabled','knowledge_fair'],False,True,False]
                if session.get('diagnostic'):
                    expected += {'knowledge_hidden':[False,False],'knowledge_informed':[True,True],'knowledge_fair':[True,False]}[session['case']]
            assert truths==expected,('CTL mismatch',session['case'],truths,expected)
        name=session['case'];case=get(name);layers=winning(case)
        results.append(dict(session=session['label'],queries=len(actual),referenced_nodes_after=actual[-1]['after']))
        seen[name]=dict(domain=len(case['states']),layer_sizes=[len(x) for x in layers],initial_all_winning=case['initial']<=layers[-1],policy_classes=len(policy(case,layers)))
    if meta.get('reset'):
        rows=parse((out/'reset_reload.stdout.log').read_text(encoding='utf-8'));assert len(rows)==len(meta['reset'])
        for phase,row in zip(meta['reset'],rows):compare(phase['case'],phase,row)
    for test in meta['negative_tests']:
        text=(out/(test['label']+'.stdout.log')).read_text(encoding='utf-8');err=(out/(test['label']+'.stderr.log')).read_text(encoding='utf-8')
        assert 'M2_END refs_' not in text and 'M2_ERROR' in err,(test,err)
        assert test['returncode'] in [0,1],('Crash',test)
    regression=None
    if meta['mode']=='full':
        for path,expected in meta['regression_evidence_sha256'].items():assert sha(out/path)==expected,('Regression evidence changed',path)
        reg=out/'m1_regression';regression=json.loads((reg/'results/m1/regression/summary.json').read_text())
        assert regression['status']=='PASS' and regression['query_count']==361
        assert json.loads((reg/'results/m1/stdio/summary.json').read_text())['status']=='PASS'
        assert sha(reg/'build'/meta['tag']/'MCTK-1.0.1/nusmv/NuSMV')==meta['input_sha256'][meta['binary_relative']]
    if meta.get('raw_sha256'):
        for path,expected in meta['raw_sha256'].items():assert sha(out/path)==expected,('Raw evidence changed',path)
    summary=dict(status='PASS' if meta['mode']=='full' else 'SMOKE_PASS_ONLY',run_id=a.run_id,
      queries=count,set_comparisons=comparisons,state_membership_comparisons=memberships,models=seen,sessions=results,
      negative_tests=len(meta['negative_tests']),reset_queries=len(meta.get('reset',[])),protected_m0_m1_unchanged=True,
      message_refinement=check_message_refinement(),
      m1_regression=regression,scope='C/BDD fixed raw-domain strong epistemic certificate, common action library; not general partial-observation synthesis completeness')
    (out/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(summary['status']+': '+str(count)+' M2 queries; '+str(comparisons)+' complete sets; '+str(memberships)+' memberships; '+str(len(meta['negative_tests']))+' rejections.',flush=True)
if __name__=='__main__':main()
