"""Check actual graph edges; DFS witnesses, no lookup of standard answers.

M0's independent reference uses permutations. This implementation enumerates
simple walks by adjacency DFS and grades all six constraints on supplied data.
"""
from dataclasses import dataclass
from .json_contract import ContractError, LIMITS, fields, read_json

NODES = tuple('ABCD')
INCOMING = dict(zip(NODES, (1, 2, 3, 4)))


@dataclass(frozen=True)
class Graph:
    edges: tuple

    def as_dict(self):
        return dict(nodes=list(NODES), edges=[dict(source=s, target=t, weight=w)
                                             for s, t, w in self.edges])


def parse_graph(obj):
    fields(obj, {'nodes', 'edges'})
    nodes, raw_edges = obj['nodes'], obj['edges']
    if (type(nodes) is not list or len(nodes) != 4 or
            any(type(n) is not str for n in nodes) or set(nodes) != set(NODES)):
        raise ContractError('NODE_SET', 'Nodes must be exactly A, B, C, D without duplicates', '$.nodes')
    if type(raw_edges) is not list:
        raise ContractError('FIELD_TYPE', 'Edges must be a list', '$.edges')
    if len(raw_edges) > LIMITS['max_edges']:
        raise ContractError('EDGE_LIMIT', 'Too many edges', '$.edges')
    edges, arcs = [], set()
    for k, edge in enumerate(raw_edges):
        path = f'$.edges[{k}]'
        fields(edge, {'source', 'target', 'weight'}, path=path)
        s, t, w = edge['source'], edge['target'], edge['weight']
        if type(s) is not str or type(t) is not str or s not in NODES or t not in NODES:
            raise ContractError('UNKNOWN_NODE', 'Edge endpoint is not in A-D', path)
        if type(w) is not int:
            raise ContractError('WEIGHT_TYPE', 'Weight must be an integer, excluding booleans', path+'.weight')
        if abs(w) > LIMITS['max_abs_weight']:
            raise ContractError('WEIGHT_LIMIT', 'Weight magnitude exceeds contract limit', path+'.weight')
        if (s, t) in arcs:
            raise ContractError('DUPLICATE_EDGE', 'Repeated directed arc; no silent deduplication', path)
        arcs.add((s, t)); edges.append((s, t, w))
    return Graph(tuple(sorted(edges)))


def grade_graph(graph):
    adjacency = {n: [] for n in NODES}
    degree = dict.fromkeys(NODES, 0)
    for s, t, w in graph.edges:
        adjacency[s].append((t, w)); degree[t] += 1
    cycles, paths = [], []

    def cycle_dfs(start, current, vertices, total):
        for nxt, weight in adjacency[current]:
            if nxt == start and len(vertices) == 3 and total+weight == 6:
                cycles.append(dict(nodes=list(vertices)+(list(vertices[:1])), weight=6))
            elif nxt not in vertices and len(vertices) < 3:
                cycle_dfs(start, nxt, vertices+(nxt,), total+weight)

    def path_dfs(current, vertices, total):
        if current == 'D':
            if total == 9:
                paths.append(dict(nodes=list(vertices), weight=total))
            return
        for nxt, weight in adjacency[current]:
            if nxt not in vertices:
                path_dfs(nxt, vertices+(nxt,), total+weight)

    for start in NODES:
        cycle_dfs(start, start, (start,), 0)
    path_dfs('A', ('A',), 0)
    checks = [all(v == 1 for v in degree.values()),
              all(w > 0 for _, _, w in graph.edges),
              all(w == INCOMING[t] for _, t, w in graph.edges),
              all(s != 'D' for s, _, _ in graph.edges), bool(cycles), bool(paths)]
    return dict(status='VALID' if all(checks) else 'INVALID', valid=all(checks),
                constraints=checks, violations=[f'C{i+1}' for i, ok in enumerate(checks) if not ok],
                witnesses=dict(cycle=cycles[0] if cycles else None, path=paths[0] if paths else None),
                graph=graph.as_dict())


def check_answer(raw):
    """Grade a student's supplied JSON; malformed is distinct from invalid."""
    try:
        return grade_graph(parse_graph(read_json(raw)))
    except ContractError as exc:
        return dict(status='MALFORMED', valid=False, constraints=None, error=exc.as_dict())

