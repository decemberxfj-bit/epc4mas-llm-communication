"""Pure explicit fixtures/oracle for M1; no model-checker calls or output writes."""
from collections import deque
from itertools import product
from pathlib import Path
import sys
import types

ROOT = Path(__file__).resolve().parents[1]
ACTIONS = ['explain_cycle', 'ask_cycle', 'propose_one', 'propose_two',
           'propose_bad', 'verify_candidate', 'repeat_message', 'stop']


def explore(initial, successors):
    states = set(initial)
    todo = deque(initial)
    edges = {}
    while todo:
        s = todo.popleft()
        edges[s] = successors(s)
        for ts in edges[s].values():
            for t in ts:
                if t not in states:
                    states.add(t)
                    todo.append(t)
    return states, edges


def toy(kind):
    if kind == 'branch_cases':
        qs = ['mixed', 'good_only', 'bad_only', 'disabled', 'multi_good', 'good', 'bad', 'terminal']
        initial = {(q, 'no_message') for q in qs}
        next_a = {'mixed': {'good', 'bad'}, 'good_only': {'good'}, 'bad_only': {'bad'},
                  'disabled': set(), 'multi_good': {'good', 'good_only'}, 'good': {'good'}, 'bad': {'bad'}}
        def step(s):
            q, last = s
            if q == 'terminal':
                return {'absorbing': {s}}
            return {'a': {(t, 'a') for t in next_a[q]}, 'b': {('terminal', 'b')}}
        fields = lambda s: dict(q=s[0], last_action=s[1])
        terminal = lambda s: s[0] == 'terminal'
        targets = [('FALSE', set()), ('TRUE', None), ('q = good', lambda s:s[0]=='good'),
                   ('q = good | q = good_only', lambda s:s[0] in {'good','good_only'})]
    elif kind == 'exhaustive':
        initial = {(False, 'a')}
        def step(s):
            return {'a': {(False, 'a'), (True, 'a')}, 'b': {(not s[0], 'b')}}
        fields = lambda s: dict(bit=s[0], last_action=s[1])
        terminal = lambda s: False
        targets = []
    else:
        initial = {('start', 'no_message')}
        def step(s):
            q, last = s
            if q == 'start':
                return {'a': {('good', 'a'), ('bad', 'a')}, 'b': {('good', 'b')}}
            return {'a': {(q, 'a')}, 'b': {(q, 'b')}}
        fields = lambda s: dict(q=s[0], last_action=s[1])
        terminal = lambda s: False
        targets = [('FALSE', set()), ('TRUE', None), ('q = good', lambda s:s[0]=='good')]
    states, edges = explore(initial, step)
    if kind == 'exhaustive':
        ordered = sorted(states)
        for mask in range(1 << len(ordered)):
            selected = {s for i,s in enumerate(ordered) if mask & (1 << i)}
            terms = ['(bit = '+('TRUE' if s[0] else 'FALSE')+' & last_action = '+s[1]+')' for s in sorted(selected)]
            targets.append((' | '.join(terms) if terms else 'FALSE', selected))
    resolved = [(expr, states if value is None else ({s for s in states if value(s)} if callable(value) else value))
                for expr,value in targets]
    return dict(states=states, edges=edges, fields=fields, terminal=terminal, targets=resolved, actions=['a','b'])


def graph():
    path = ROOT / 'scripts/verify_m0.py'
    source = path.read_text(encoding='utf-8')
    # Exclude ALL original I/O, hash checking and result writers. Import only
    # standard-library imports and the pure graph/state/transition definitions.
    imports = source[:source.index('ROOT =')]
    definitions = source[source.index('NODES ='):source.index('\ndef ef(target):')]
    module = types.ModuleType('m1_explicit_graph')
    sys.modules[module.__name__] = module
    exec(compile(imports + definitions, str(path), 'exec'), module.__dict__)
    states = module.states
    targets = [('FALSE', set()), ('TRUE', states), ('Goal', {s for s in states if s.goal()}),
               ('Term & Goal', {s for s in states if s.terminated and s.goal()}),
               ('student_cycle', {s for s in states if s.student_cycle}),
               ('student_candidate = candidate_one', {s for s in states if s.student_candidate=='candidate_one'})]
    edges = {s:{a:{t} for a,t in acts.items()} for s,acts in module.edges.items()}
    return dict(states=states, edges=edges, fields=lambda s:s.fields(), terminal=lambda s:s.terminated,
                targets=targets, actions=ACTIONS)


def predecessors(case, action, target):
    # Direct set operations on independently listed successors, no BDD formulas.
    enabled, pre, allpost = set(), set(), set()
    for s in case['states']:
        if case['terminal'](s):
            continue
        successors = case['edges'][s].get(action, set())
        if successors:
            enabled.add(s)
            if successors & target:
                pre.add(s)
            if successors <= target:
                allpost.add(s)
    return dict(Enabled=enabled, Pre=pre, AllPost=allpost)
