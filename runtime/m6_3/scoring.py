"""Grade supplied graphs by adjacency DFS, never by researcher solution lookup."""
from pathlib import Path
import json
from runtime.m5.json_contract import ContractError, fields, read_json

ROOT=Path(__file__).resolve().parents[2]
TASKS={t['id']:t for t in json.loads((ROOT/'data/m6_3/tasks.json').read_text(encoding='utf-8'))['tasks']}

def get_task(task_id):
    if type(task_id) is not str or task_id not in TASKS:
        raise ContractError('UNSUPPORTED_TASK','Task is not in the frozen M6.3 bank')
    return TASKS[task_id]

def parse_graph(task,obj):
    fields(obj,{'nodes','edges'})
    nodes,edges=obj['nodes'],obj['edges']
    if type(nodes) is not list or len(nodes)!=len(task['nodes']) or any(type(n) is not str for n in nodes) or set(nodes)!=set(task['nodes']):
        raise ContractError('NODE_SET','Nodes must match this task without duplicates')
    if type(edges) is not list or len(edges)>len(nodes)**2:
        raise ContractError('EDGE_LIMIT','Edges must be a list within the finite no-parallel-arc bound')
    result=[];seen=set()
    for k,e in enumerate(edges):
        fields(e,{'source','target','weight'},path=f'$.edges[{k}]')
        a,b,w=e['source'],e['target'],e['weight']
        if type(a) is not str or type(b) is not str or a not in task['nodes'] or b not in task['nodes']:
            raise ContractError('EDGE_NODE','Edge endpoint outside this task')
        if type(w) is not int or abs(w)>1000000:
            raise ContractError('EDGE_WEIGHT_TYPE','Integer weight, excluding booleans, within absolute limit 1000000 required')
        if (a,b) in seen:raise ContractError('DUPLICATE_EDGE','No silent deduplication of directed arcs')
        seen.add((a,b));result.append((a,b,w))
    return tuple(sorted(result))

def grade_graph(task,edges):
    nodes=task['nodes'];adj={n:[] for n in nodes};degree={n:0 for n in nodes}
    for a,b,w in edges:adj[a].append((b,w));degree[b]+=1
    cycle=None;path=None
    def cycle_dfs(start,current,vertices,total):
        nonlocal cycle
        for nxt,w in adj[current]:
            if nxt==start and len(vertices)==task['cycle_length'] and total+w==task['cycle_weight']:
                cycle=dict(nodes=list(vertices)+[start],weight=total+w);return
            if cycle is None and nxt not in vertices and len(vertices)<task['cycle_length']:
                cycle_dfs(start,nxt,vertices+(nxt,),total+w)
    def path_dfs(current,vertices,total):
        nonlocal path
        if current==task['sink']:
            if total==task['path_weight']:path=dict(nodes=list(vertices),weight=total)
            return
        for nxt,w in adj[current]:
            if path is None and nxt not in vertices:path_dfs(nxt,vertices+(nxt,),total+w)
    for start in nodes:
        if cycle is None:cycle_dfs(start,start,(start,),0)
    path_dfs(task['source'],(task['source'],),0)
    checks=[all(x==1 for x in degree.values()),all(w>0 for a,b,w in edges),
            all(w==task['incoming_weights'][b] for a,b,w in edges),
            all(a!=task['sink'] for a,b,w in edges),cycle is not None,path is not None]
    return dict(status='VALID' if all(checks) else 'INVALID',valid=all(checks),constraints=checks,
        violations=[f'C{i+1}' for i,ok in enumerate(checks) if not ok],witnesses=dict(cycle=cycle,path=path))

def score(task_id,raw,availability='OK'):
    try:
        task=get_task(task_id)
        if availability not in ['OK','TIMEOUT','UNAVAILABLE','NO_ANSWER']:
            raise ContractError('AVAILABILITY_CODE','Unknown availability code')
        if availability!='OK':
            return dict(status='UNKNOWN',valid=False,constraints=None,reason_kind='UNAVAILABLE',reason=availability)
        obj=read_json(raw);edges=parse_graph(task,obj)
        result=grade_graph(task,edges)
        result['graph']=dict(nodes=task['nodes'],edges=[dict(source=a,target=b,weight=w) for a,b,w in edges])
        return result
    except ContractError as exc:
        return dict(status='UNKNOWN',valid=False,constraints=None,reason_kind='FORMAT_OR_SCOPE',error=exc.as_dict())
