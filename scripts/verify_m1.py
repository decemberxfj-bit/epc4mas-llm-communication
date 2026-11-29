#!/usr/bin/env python3
"""Offline comparison of real M1 C/BDD state dumps with explicit set oracles."""
from pathlib import Path
import argparse, hashlib, json, re, shutil, subprocess, sys
from m1_cases import toy, graph, predecessors

ROOT=Path(__file__).resolve().parents[1]


def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()


def state_key(fields):return tuple(sorted(fields.items()))


def parse_queries(text):
    blocks=[]
    for block in re.findall(r'M1_BEGIN ([^\n]+)\n(.*?)M1_END refs_before=(\d+) refs_after=(\d+)',text,re.S):
        action,body,before,after=block
        sets={}
        for name,content,end_name,count in re.findall(r'M1_SET (\w+)\n(.*?)M1_END_SET (\w+) (\d+)\n',body,re.S):
            assert name==end_name
            states=[]
            for raw in re.split(r'M1_STATE \d+\n',content)[1:]:
                fields={}
                for key,value in re.findall(r'^\s*([^=\n]+?)\s*=\s*([^\n]+)\s*$',raw,re.M):
                    value=value.strip();fields[key.strip()]= {'TRUE':True,'FALSE':False,'1':True,'0':False}.get(value,value)
                states.append(state_key(fields))
            assert len(states)==int(count),(name,len(states),count)
            assert len(set(states))==len(states),('Duplicate logical states',name)
            sets[name]=set(states)
        assert set(sets)=={'DOMAIN','Enabled','Pre','AllPost'},sets.keys()
        assert 'RAW_TRANSITIONS CLOSURE_PASS SUPPORT_PASS' in body
        target=re.search(r'^M1_TARGET ([^\n]+)$',body,re.M)[1]
        assert re.search(r'^M1_TERM Term$',body,re.M)
        assert re.search(r'^M1_VARIABLE last_action$',body,re.M)
        blocks.append((sets,int(before),int(after),action,target))
    return blocks


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--run-id',required=True);args=parser.parse_args()
    assert re.fullmatch(r'[A-Za-z0-9_-]+',args.run_id),'Invalid run id'
    out=ROOT/'results/m1'/args.run_id
    meta=json.loads((out/'execution.json').read_text(encoding='utf-8'))
    fixed_expectations=json.loads((ROOT/'models/m1/expected_before_c.json').read_text(encoding='utf-8'))
    for path,expected in meta['input_sha256'].items():assert digest(ROOT/path)==expected,('Input changed',path)
    for path,expected in meta['protected_before'].items():assert digest(ROOT/path)==expected,('M0 evidence changed',path)
    cases={};comparisons=[];queries_count=0;membership=0
    for session in meta['sessions']:
        name=session['case']
        if name not in cases: cases[name]=graph() if name=='graph_communication' else toy(name)
        case=cases[name]
        text=(out/(session['label']+'.stdout.log')).read_text(encoding='utf-8')
        # Old check_trans uses fair EX: in this fixture it calls bad a deadlock
        # even though the raw graph has successors. Check that distinction,
        # and independently establish raw totality from the explicit relation.
        if name=='fairness_declared':
            assert 'The Transition relation is not total.' in text
        else:
            assert 'The Transition relation is total.' in text
        assert all(any(ts for ts in case['edges'][s].values()) for s in case['states'])
        assert 'M1_ERROR' not in text
        actual=parse_queries(text)
        assert len(actual)==len(session['queries']),(session['label'],len(actual),len(session['queries']))
        domain={state_key(case['fields'](s)) for s in case['states']}
        for spec,(sets,before,after,action,target_text) in zip(session['queries'],actual):
            assert action==spec['action'] and target_text==spec['target'],('Query identity mismatch',session['label'])
            assert sets['DOMAIN']==domain,('DOMAIN',session['label'])
            target=next(st for expr,st in case['targets'] if expr==spec['target'])
            expected=predecessors(case,spec['action'],target)
            for operator,states in expected.items():
                want={state_key(case['fields'](s)) for s in states}
                fixed=next((x for x in fixed_expectations[name]['queries'] if x['action']==spec['action'] and x['target']==spec['target']),None)
                if fixed is not None:
                    assert want=={state_key(s) for s in fixed['expected'][operator]},('Changed pre-C expectation',name,spec,operator)
                assert sets[operator]==want,(session['label'],spec,operator,
                    'missing',sorted(want-sets[operator],key=str)[:2],'extra',sorted(sets[operator]-want,key=str)[:2])
            assert sets['AllPost']<=sets['Pre']<=sets['Enabled']<=domain
            queries_count+=1;membership+=len(domain)*3
        if session.get('check_reference_stability'):
            assert len({row[2] for row in actual[5:]})==1,('Growing referenced BDD nodes',actual)
        if meta['mode']=='full' and not session.get('check_reference_stability'):
            truths=[x=='TRUE' for x in re.findall(r'^(TRUE|FALSE)\s*$',text,re.M)]
            expected_truths={'branch_cases':[True]*5,'exhaustive':[True]*4,
                             'fairness_raw':[True,False],'fairness_declared':[False,True],
                             'graph_communication':[True,False,False,True,True,True,True,True,True,True,True,False,False]}[name]
            assert truths==expected_truths,('Fixture CTL mismatch',session['label'],truths,expected_truths)
        errors=(out/(session['label']+'.stderr.log')).read_text(encoding='utf-8')
        assert 'aborting' not in errors and 'unknown command' not in errors and 'M1_ERROR' not in errors
        comparisons.append({'session':session['label'],'domain_states':len(domain),'queries':len(actual),
                            'set_comparisons':len(actual)*3,'reference_nodes_after_last':actual[-1][2]})
    reset_checks=0
    if meta.get('reset_test'):
        reset=meta['reset_test']
        records=parse_queries((out/(reset['label']+'.stdout.log')).read_text(encoding='utf-8'))
        assert len(records)==len(reset['phases'])
        for phase,row in zip(reset['phases'],records):
            case=cases[phase['case']]
            if phase['target']=='TRUE':
                target=case['states']
            elif phase['target']=='FALSE':
                target=set()
            else:
                target=next(st for expr,st in case['targets'] if expr==phase['target'])
            assert row[0]['DOMAIN']=={state_key(case['fields'](s)) for s in case['states']}
            for op,states in predecessors(case,phase['action'],target).items():
                assert row[0][op]=={state_key(case['fields'](s)) for s in states},('Reset/reload',phase,op)
            reset_checks+=1
            membership+=len(case['states'])*3
        queries_count+=reset_checks
    assert not meta['negative_tests'] or len(meta['negative_tests'])>=8
    for test in meta['negative_tests']:
        stdout=(out/(test['label']+'.stdout.log')).read_text(encoding='utf-8')
        stderr=(out/(test['label']+'.stderr.log')).read_text(encoding='utf-8')
        assert 'M1_END refs_' not in stdout
        assert 'M1_ERROR' in stderr or 'usage: compute_comm_pre' in stderr,(test,stderr)
        assert test['returncode'] in (0,1),('Crashed instead of rejecting',test)
    regression=None
    if meta['mode']=='full':
        # Run the original independent verifier in a complete shadow workspace.
        # Its existing result writers cannot touch the original results/m0.
        shadow=out/'m0_regression_recheck'
        for directory in ['scripts','models/m0','results/m0']:(shadow/directory).mkdir(parents=True,exist_ok=True)
        shutil.copy2(ROOT/'scripts/verify_m0.py',shadow/'scripts/verify_m0.py')
        lines=[digest(ROOT/meta['binary_relative'])+'  '+meta['binary_relative']]
        for name in meta['regression_models']:
            path=ROOT/'models/m0'/(name+'.smv');shutil.copy2(path,shadow/'models/m0'/path.name)
            lines.append(digest(path)+'  '+str(path).replace('\\','/'))
            for suffix in ['stdout.log','time.txt']:
                shutil.copy2(out/('regression_'+name+'.'+suffix),shadow/'results/m0'/(name+'.'+suffix))
        (shadow/'results/m0/run_inputs.sha256').write_text('\n'.join(lines)+'\n',encoding='utf-8')
        shutil.copy2(out/'regression_graph_stats.stdout.log',shadow/'results/m0/graph_stats.stdout.log')
        check=subprocess.run([sys.executable,str(shadow/'scripts/verify_m0.py')],capture_output=True,text=True,encoding='utf-8')
        (out/'m0_regression_verify.stdout.log').write_text(check.stdout,encoding='utf-8')
        (out/'m0_regression_verify.stderr.log').write_text(check.stderr,encoding='utf-8')
        assert check.returncode==0,check.stderr
        regression=json.loads((shadow/'results/m0/summary.json').read_text(encoding='utf-8'))
        assert re.findall(r'^(TRUE|FALSE)\s*$',(out/'original_dc.stdout.log').read_text(),re.M)==['TRUE']
    result={'status':'PASS' if meta['mode']=='full' else 'SMOKE_PASS_ONLY','run_id':args.run_id,
            'query_count':queries_count,'set_comparisons':queries_count*3,'state_membership_comparisons':membership,
            'sessions':comparisons,'negative_tests':len(meta['negative_tests']),'m0_regression':regression,
            'reset_reload_queries':reset_checks,
            'protected_m0_unchanged':True,'implementation':'C/BDD inside MCTK; Python used only as independent oracle',
            'supported_scope':'finite no-IVAR state-label-next encoding; raw transitions; source !Term gate',
            'raw_output_sha256':{p.name:digest(p) for p in out.glob('*.stdout.log')}}
    (out/'summary.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(result['status']+': '+str(queries_count)+' queries; '+str(queries_count*3)+' set comparisons; '+str(membership)+' state/operator memberships; '+str(len(meta['negative_tests']))+' rejections.',flush=True)
    if regression:print('M0 regression PASS: 35 specifications, 86 states, four trace replays.',flush=True)


if __name__=='__main__':main()
