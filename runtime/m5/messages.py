"""Controlled candidate abstraction/normalization; no C synthesis or delivery.

An allowlist supplied to prepare_delivery is only a parameter here. M5.2 must
bind it to the existing C certificate before claiming runtime permission.
"""
from dataclasses import dataclass
from .json_contract import CONTRACT, LIMITS, ContractError, fields, integer, read_json, text_input
from .graph_checker import parse_graph, grade_graph

ACTIONS = tuple(CONTRACT['actions'])
TEMPLATES = dict(CONTRACT['canonical_text'])
REVERSE_TEXT = {text: action for action, text in TEMPLATES.items()}
assert len(REVERSE_TEXT) == len(ACTIONS) == 10
CANDIDATES = {parse_graph(value).edges: key for key, value in CONTRACT['candidate_graphs'].items()}
PROPOSALS = {'propose_one', 'propose_two', 'propose_bad'}


@dataclass(frozen=True)
class Analysis:
    actions: tuple
    alternative_count: int
    draft: str | None
    semantics_scope: str = 'contract_semantics'


@dataclass(frozen=True)
class PreparedMessage:
    action: str
    text: str
    interpretations: tuple
    scope: str = 'content_and_caller_supplied_allowlist_only'


def _string_nodes(value, path):
    if type(value) is not list or any(type(x) is not str for x in value):
        raise ContractError('FIELD_TYPE', 'Expected a list of node strings', path)


def _graph(alt):
    graph = parse_graph(alt['graph'])
    if any(w <= 0 for _, _, w in graph.edges):
        raise ContractError('NON_POSITIVE_WEIGHT', 'Message graph weights must be positive')
    action = CANDIDATES.get(graph.edges)
    if action is None:
        raise ContractError('UNMODELLED_CONTENT', 'Graph is outside the three modeled candidates')
    return graph, action, grade_graph(graph)


def _witness(alt, graph):
    cycle, path = alt['cycle'], alt['path']
    _string_nodes(cycle, '$.cycle'); _string_nodes(path, '$.path')
    integer(alt['cycle_weight'], '$.cycle_weight'); integer(alt['path_weight'], '$.path_weight')
    weights = {(s, t): w for s, t, w in graph.edges}
    if len(cycle) != 3 or len(set(cycle)) != 3 or not set(cycle) <= set('ABCD'):
        raise ContractError('INVALID_WITNESS', 'Cycle must have exactly three distinct nodes')
    if not 2 <= len(path) <= 4 or len(set(path)) != len(path) or path[0] != 'A' or path[-1] != 'D':
        raise ContractError('INVALID_WITNESS', 'Path must be a simple A-D path')
    cycle_arcs = list(zip(cycle, cycle[1:]+cycle[:1]))
    path_arcs = list(zip(path, path[1:]))
    if (any(arc not in weights for arc in cycle_arcs+path_arcs) or
            sum(weights[arc] for arc in cycle_arcs) != 6 or alt['cycle_weight'] != 6 or
            sum(weights[arc] for arc in path_arcs) != 9 or alt['path_weight'] != 9):
        raise ContractError('INVALID_WITNESS', 'Directed edges or stated witness weights are incorrect')


def _action(alt, previous):
    if type(alt) is not dict or type(alt.get('type')) is not str:
        raise ContractError('FIELD_TYPE', 'Alternative needs a string type')
    kind = alt['type']
    if kind in {'ASK_CYCLE', 'REPEAT', 'STOP'}:
        fields(alt, {'type'})
        return {'ASK_CYCLE': 'ask_cycle', 'REPEAT': 'repeat_message', 'STOP': 'stop'}[kind]
    if kind == 'EXPLAIN_CYCLE':
        fields(alt, {'type','cycle_nodes','incoming_weights','cycle_weight','d_out_degree'})
        _string_nodes(alt['cycle_nodes'], '$.cycle_nodes')
        fields(alt['incoming_weights'], {'A','B','C'}, path='$.incoming_weights')
        for key, value in alt['incoming_weights'].items():
            integer(value, '$.incoming_weights.'+key)
        integer(alt['cycle_weight'], '$.cycle_weight'); integer(alt['d_out_degree'], '$.d_out_degree')
        if (len(alt['cycle_nodes']) != 3 or set(alt['cycle_nodes']) != set('ABC') or
                alt['incoming_weights'] != {'A':1,'B':2,'C':3} or
                alt['cycle_weight'] != 6 or alt['d_out_degree'] != 0):
            raise ContractError('FALSE_CLAIM', 'Cycle explanation contradicts the fixed task')
        return 'explain_cycle'
    if kind == 'PROPOSE':
        fields(alt, {'type','graph'}, {'claimed_valid'})
        graph, action, result = _graph(alt)
        if 'claimed_valid' in alt:
            if type(alt['claimed_valid']) is not bool:
                raise ContractError('FIELD_TYPE', 'claimed_valid must be boolean')
            if alt['claimed_valid'] != result['valid']:
                raise ContractError('FALSE_CLAIM', 'Claimed validity contradicts actual graph')
        if previous != 'explain_cycle':
            raise ContractError('PROTOCOL_DISABLED', 'Proposal requires the preceding cycle explanation')
        return action
    if kind == 'VERIFY':
        # Check basic fields before selecting the exact PASS/FAIL schema.
        if 'graph' not in alt or 'result' not in alt:
            raise ContractError('MISSING_FIELD', 'VERIFY requires graph and result')
        if alt['result'] == 'PASS':
            fields(alt, {'type','graph','result','cycle','path','cycle_weight','path_weight'})
        elif alt['result'] == 'FAIL':
            fields(alt, {'type','graph','result','violations'})
        else:
            raise ContractError('FALSE_VERIFICATION', 'result must be PASS or FAIL')
        graph, proposal, result = _graph(alt)
        if (alt['result'] == 'PASS') != result['valid']:
            raise ContractError('FALSE_VERIFICATION', 'Verification result contradicts actual graph')
        if alt['result'] == 'PASS':
            _witness(alt, graph)
        else:
            violations = alt['violations']
            if type(violations) is not list or any(type(x) is not str for x in violations):
                raise ContractError('FIELD_TYPE', 'violations must be a list of constraint IDs')
            if len(set(violations)) != len(violations) or set(violations) != set(result['violations']):
                raise ContractError('FALSE_VERIFICATION', 'Failure reasons do not match the graph')
        if previous not in PROPOSALS:
            raise ContractError('PROTOCOL_DISABLED', 'Verification requires the preceding proposal')
        if proposal != previous:
            raise ContractError('PREVIOUS_MESSAGE_MISMATCH', 'Verified graph differs from preceding proposal')
        return {'propose_one':'verify_one_pass','propose_two':'verify_two_pass',
                'propose_bad':'verify_bad_fail'}[proposal]
    raise ContractError('UNKNOWN_TYPE', 'Unknown controlled message type')


def analyze_candidate(raw, previous_action='no_message'):
    obj = read_json(raw)
    fields(obj, {'schema_version','alternatives'}, {'draft'})
    if obj['schema_version'] != CONTRACT['candidate_schema']:
        raise ContractError('SCHEMA_VERSION', 'Unsupported candidate schema version')
    if type(previous_action) is not str or previous_action not in ('no_message',)+ACTIONS:
        raise ContractError('INVALID_CONTEXT', 'Unknown previous delivered action')
    if previous_action == 'stop':
        raise ContractError('COMMUNICATION_TERMINATED', 'No new communication after stop')
    alts = obj['alternatives']
    if type(alts) is not list:
        raise ContractError('FIELD_TYPE', 'alternatives must be a list')
    if not alts:
        raise ContractError('EMPTY_INTERPRETATION', 'No candidate interpretation')
    if len(alts) > LIMITS['max_alternatives']:
        raise ContractError('ALTERNATIVE_LIMIT', 'Too many alternatives')
    draft = obj.get('draft')
    if 'draft' in obj:
        if type(draft) is not str:
            raise ContractError('FIELD_TYPE', 'draft must be a string')
        if len(draft) > LIMITS['max_draft_chars']:
            raise ContractError('DRAFT_LIMIT', 'draft character limit exceeded')
        try:
            draft.encode('utf-8')
        except UnicodeError as exc:
            raise ContractError('INVALID_UTF8', 'draft contains unpaired Unicode surrogates') from exc
    # No invalid or unknown alternative may be dropped before the all-check.
    selected = {_action(alt, previous_action) for alt in alts}
    return Analysis(tuple(a for a in ACTIONS if a in selected), len(alts), draft)


def render_delivery(action):
    if type(action) is not str or action not in TEMPLATES:
        raise ContractError('UNKNOWN_ACTION', 'Cannot render an unknown action')
    return TEMPLATES[action]


def parse_delivery(text):
    value = text_input(text)
    if value not in REVERSE_TEXT:
        raise ContractError('NON_CANONICAL_DELIVERY', 'Delivery must match one exact controlled text')
    return REVERSE_TEXT[value]


def prepare_delivery(raw, previous_action, permitted_actions):
    analysis = analyze_candidate(raw, previous_action)
    if not isinstance(permitted_actions, (list, tuple, set, frozenset)) or any(
            type(a) is not str or a not in ACTIONS for a in permitted_actions):
        raise ContractError('INVALID_ALLOWLIST', 'Caller must supply a known-action collection')
    allowed = set(permitted_actions)
    if not set(analysis.actions) <= allowed:
        raise ContractError('ACTION_NOT_PERMITTED', 'At least one interpretation is not permitted')
    chosen = analysis.actions[0]  # Public fixed action order, never hidden state.
    text = render_delivery(chosen)
    if parse_delivery(text) != chosen or chosen not in allowed:
        raise ContractError('NORMALIZATION_MISMATCH', 'Final delivery failed rechecking')
    return PreparedMessage(chosen, text, analysis.actions)
