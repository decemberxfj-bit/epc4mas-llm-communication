"""Check the declared finite listener's original-task output on saved models.

Post-experiment semantic supplement, not a new LLM/student measurement. Inputs
and old SMV/C are read only. Constraints are checked here by direct enumeration,
without importing the existing scorer, answer key, or BDD reference operators.
"""
from collections import Counter,defaultdict
import hashlib
from itertools import permutations
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'results/research_alignment/verification-supplement01/goal_bridge'
INPUTS={}


def load(p):
    p=ROOT/p;raw=p.read_bytes()
    INPUTS[p.relative_to(ROOT).as_posix()]=hashlib.sha256(raw).hexdigest()
    return json.loads(raw)


def constraints(task,graph):
    nodes=task['nodes'];arcs={};indeg=Counter();valid_types=True
    for edge in graph['edges']:
        a,b,w=edge['source'],edge['target'],edge['weight']
        valid_types &= a in nodes and b in nodes and type(w) is int and (a,b) not in arcs
        indeg[b]+=1;arcs[a,b]=w
    assert set(graph['nodes'])==set(nodes) and len(graph['nodes'])==len(nodes)
    cycle=False
    for seq in permutations(nodes,task['cycle_length']):
        pairs=list(zip(seq,seq[1:]+seq[:1]))
        if all(p in arcs for p in pairs) and sum(arcs[p] for p in pairs)==task['cycle_weight']:cycle=True;break
    path=False
    for length in range(2,len(nodes)+1):
        for middle in permutations([n for n in nodes if n not in (task['source'],task['sink'])],length-2):
            seq=(task['source'],)+middle+(task['sink'],);pairs=list(zip(seq,seq[1:]))
            if all(p in arcs for p in pairs) and sum(arcs[p] for p in pairs)==task['path_weight']:path=True;break
        if path:break
    return [valid_types and all(indeg[n]==1 for n in nodes),
        valid_types and all(w>0 for w in arcs.values()),
        valid_types and all(w==task['incoming_weights'][b] for (a,b),w in arcs.items()),
        all(a!=task['sink'] for a,b in arcs),cycle,path]


def from_parents(fields,task):
    src={'na':'A','nb':'B','nc':'C','nd':'D'}
    return dict(nodes=list(task['nodes']),edges=[dict(source=src[fields['parent_'+n.lower()]],target=n,weight=task['incoming_weights'][n]) for n in task['nodes']])


def from_canonical(text):
    at=text.index('{');graph,_=json.JSONDecoder().raw_decode(text[at:]);return graph


def main():
    OUT.mkdir(parents=True,exist_ok=False)
    tasks={t['id']:t for t in load('data/m6_3/tasks.json')['tasks']}
    state_rows=[];path_rows=[]
    for partition in ('Monolithic','Threshold','Iwls95CP'):
        p=f'results/m3/m3-release-check03/graph_self_contained_{partition}.safe.smv.certificate.json'
        c=load(p)
        for sid in c['goal']:
            graph=from_parents(c['states'][str(sid)]['fields'],tasks['Q0'])
            checks=constraints(tasks['Q0'],graph);assert all(checks),(p,sid,checks)
            state_rows.append(dict(model=p,sid=sid,task='Q0',terminal=sid in c['terminal'],graph=graph,constraints=checks,decoder='observed parent slots plus task weights'))
    certs=load('results/m6/m6-3-offline-check04/task_certificates.json')
    for key,c in certs.items():
        task_id=c['task_id'];task=tasks[task_id];contract=load(f'data/m6_3/contract_{task_id.lower()}.json')
        for sid in c['goal']:
            fields=c['states'][str(sid)]['fields'];candidate=fields['candidate']
            graph=from_canonical(contract['canonical_text']['propose_'+candidate])
            assert graph==contract['candidates'][candidate]['graph']
            checks=constraints(task,graph);assert all(checks),(key,sid,checks)
            state_rows.append(dict(model=key,sid=sid,task=task_id,terminal=sid in c['terminal'],graph=graph,constraints=checks,decoder='remembered candidate graph received in canonical proposal'))
        succ=defaultdict(list)
        for s,a,t in c['permitted_edges']:succ[s].append((a,t))
        def visit(s,seen,actions,remembered):
            if s in c['terminal']:
                assert s in c['goal'] and remembered is not None
                checks=constraints(task,remembered);assert all(checks)
                candidate=c['states'][str(s)]['fields']['candidate']
                assert remembered==from_canonical(contract['canonical_text']['propose_'+candidate])
                path_rows.append(dict(model=key,task=task_id,states=seen,actions=actions,graph=remembered,constraints=checks))
                return
            assert succ[s],('deadlock',key,s)
            for a,t in succ[s]:
                assert t not in seen,('nonterminal cycle',key,s,a,t)
                memory=from_canonical(contract['canonical_text'][a]) if a.startswith('propose_') else remembered
                visit(t,seen+[t],actions+[a],memory)
        for s in c['initial']:visit(s,[s],[],None)
    summary=dict(status='PASS',goal_states_checked=len(state_rows),terminal_goal_states_checked=sum(r['terminal'] for r in state_rows),
        checks_by_model=dict(Counter(r['model'] for r in state_rows)),
        complete_listener_paths=len(path_rows),path_counts=dict(Counter(r['task'] for r in path_rows)),
        interpretation='Conditional finite receiver decoder D_q; NOT a replacement real-model answer or evidence of general learning',
        preexisting_data_design=True,new_native_MCTK=0,new_C=0,new_HTTP=0,
        scope='Independent six-constraint enumeration on saved Goal states and delivered canonical graphs; no solution-key lookup')
    for name,data in [('state_checks.json',state_rows),('listener_paths.json',path_rows),('input_identity.json',INPUTS),('summary.json',summary)]:
        (OUT/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (OUT/'decoder_source.py').write_bytes(Path(__file__).read_bytes())
    (OUT/'command.txt').write_text('python -B -X utf8 scripts/research_original_goal_bridge.py\n',encoding='utf-8')
    print(json.dumps(summary,ensure_ascii=False))


if __name__=='__main__':main()
