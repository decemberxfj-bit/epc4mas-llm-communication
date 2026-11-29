#!/usr/bin/env python3
"""Check actual MCTK results, enumerate the intended system and replay its traces.

This is an independent small explicit model, not an SMV parser or a substitute
for MCTK. Graph checking enumerates simple cycles and paths directly.
"""
from collections import defaultdict, deque
from dataclasses import dataclass, replace, asdict
from itertools import permutations, product
from pathlib import Path
import csv
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/m0"
# Bind saved checker output to the current input files, even after relocation.
input_model_count = 0
for record in (OUT / "run_inputs.sha256").read_text(encoding="utf-8").splitlines():
    expected_hash, recorded_path = record.split(None, 1)
    if "/models/m0/" in recorded_path:
        relative = "models/m0/" + recorded_path.split("/models/m0/", 1)[1]
        assert hashlib.sha256((ROOT / relative).read_bytes()).hexdigest() == expected_hash, relative
        input_model_count += 1
assert input_model_count == 9, input_model_count
NODES = ("na", "nb", "nc", "nd")
EMPTY = ("unset",) * 4
CANDIDATES = {
    "propose_one": ("nc", "na", "nb", "nc"),
    "propose_two": ("nb", "nc", "na", "nb"),
    "propose_bad": ("nc", "na", "nb", "na"),
}


def graph_checks(parents):
    """Validate the original six constraints without using SMV orientation formulas."""
    edges = [(source, target, weight) for weight, (source, target) in
             enumerate(zip(parents, NODES), 1) if source in NODES]
    weights = {(source, target): weight for source, target, weight in edges}
    degree = {node: sum(target == node for _, target, _ in edges) for node in NODES}
    c1 = all(value == 1 for value in degree.values())
    c2 = all(isinstance(weight, int) and weight > 0 for _, _, weight in edges)
    c3 = all(weight == NODES.index(target) + 1 for _, target, weight in edges)
    c4 = all(source != "nd" for source, _, _ in edges)
    c5 = False
    for cycle in permutations(NODES, 3):
        arcs = list(zip(cycle, cycle[1:] + cycle[:1]))
        if all(arc in weights for arc in arcs) and sum(weights[arc] for arc in arcs) == 6:
            c5 = True
    c6 = False
    for length in range(3):
        for middle in permutations(("nb", "nc"), length):
            path = ("na",) + middle + ("nd",)
            arcs = list(zip(path, path[1:]))
            if all(arc in weights for arc in arcs) and sum(weights[arc] for arc in arcs) == 9:
                c6 = True
    return [c1, c2, c3, c4, c5, c6]


def valid_graph(parents):
    return all(graph_checks(parents))


@dataclass(frozen=True)
class State:
    turn: str = "t1_turn"
    last_action: str = "no_message"
    terminated: bool = False
    parents: tuple = EMPTY
    student_cycle: bool = False
    student_candidate: str = "no_candidate"
    student_verified: bool = False

    def goal(self):
        return (self.student_cycle and self.student_verified and
                self.student_candidate in ("candidate_one", "candidate_two") and
                valid_graph(self.parents))

    def fields(self):
        result = asdict(self)
        result.pop("parents")
        result.update(dict(zip(("parent_a", "parent_b", "parent_c", "parent_d"), self.parents)))
        return result


INITIAL = State()


def allowed(state):
    if state.terminated:
        return ["absorbing"]
    result = ["explain_cycle", "ask_cycle", "repeat_message", "stop"]
    if state.last_action == "explain_cycle":
        result += list(CANDIDATES)
    if state.last_action in CANDIDATES:
        result.append("verify_candidate")
    return result


def deliver(state, message):
    assert message in allowed(state), (state, message)
    if state.terminated:
        return state
    next_turn = {"t1_turn": "t2_turn", "t2_turn": "t3_turn", "t3_turn": "t1_turn"}[state.turn]
    changes = {"turn": "halt_turn" if message == "stop" else next_turn,
               "last_action": message, "terminated": message == "stop"}
    if message == "explain_cycle":
        changes["student_cycle"] = True
    if message in CANDIDATES:
        changes.update(parents=CANDIDATES[message],
                       student_candidate={"propose_one": "candidate_one", "propose_two": "candidate_two",
                                          "propose_bad": "candidate_bad"}[message],
                       student_verified=False)
    if message == "verify_candidate":
        changes["student_verified"] = state.student_cycle and valid_graph(state.parents)
    return replace(state, **changes)


states = {INITIAL}
edges = {}
pending = deque([INITIAL])
while pending:
    state = pending.popleft()
    edges[state] = {message: deliver(state, message) for message in allowed(state)}
    for successor in edges[state].values():
        if successor not in states:
            states.add(successor)
            pending.append(successor)
assert all(edges[state] for state in states)


def ef(target):
    result = set(target)
    while True:
        extended = result | {s for s in states if any(t in result for t in edges[s].values())}
        if extended == result:
            return result
        result = extended


def af(target):
    result = set(target)
    while True:
        extended = result | {s for s in states if all(t in result for t in edges[s].values())}
        if extended == result:
            return result
        result = extended


def ag(target):
    return states - ef(states - set(target))


def knowledge(target, observer):
    classes = defaultdict(set)
    for state in states:
        key = (state.turn, state.last_action, state.terminated) if observer == "t1" else state
        classes[key].add(state)
    return set().union(*(group for group in classes.values() if group <= set(target)))


goal = {s for s in states if s.goal()}
term = {s for s in states if s.terminated}
success = goal & term
success_one = {s for s in success if s.parents == CANDIDATES["propose_one"]}
success_two = {s for s in success if s.parents == CANDIDATES["propose_two"]}
rotation = {"t1_turn": "t2_turn", "t2_turn": "t3_turn", "t3_turn": "t1_turn"}
round_robin = {s for s in states if s.terminated or
               all(t.turn in (rotation[s.turn], "halt_turn") for t in edges[s].values())}
baseline_sets = [
    ef(success), ag((states - term) | goal), af(term), ef(success_one), ef(success_two),
    ag({s for s in states if not s.student_verified or valid_graph(s.parents)}),
    ag({s for s in states if not s.terminated or all(t.terminated for t in edges[s].values())}),
    ag(round_robin), ag((states - goal) | knowledge(goal, "s1")),
    ef(goal - knowledge(goal, "t1")),
    ef({s for s in states if s.last_action == "propose_bad"} & ef(success)),
    ag(states - success_one), ag(states - success_two),
]
baseline_expected = [INITIAL in state_set for state_set in baseline_sets]
expected = {
    "ctl_smoke": [True, True, False],
    "knowledge_smoke": [True, False, True],
    "eckl_smoke": [True],
    "graph_communication": baseline_expected,
    "success_one": [True, True, True],
    "success_two": [True, True, True],
    "wrong_then_stop": [True, False, True],
    "premature_stop": [True, False, True],
    "repeat_forever": [True, False, True],
}
summary = {"status": "PASS", "independent_reachable_states": len(states),
           "independent_transitions": sum(len(successors) for successors in edges.values()),
           "deadlocks": 0, "run_input_model_hashes": "PASS", "models": {}}
rows = []
for name, expected_values in expected.items():
    output = (OUT / f"{name}.stdout.log").read_text(encoding="utf-8")
    actual = [value == "TRUE" for value in re.findall(r"^(TRUE|FALSE)\s*$", output, re.M)]
    assert actual == expected_values, (name, actual, expected_values)
    formulas = re.findall(r"^(?:SPEC|ECKLNSPEC)\s+(.+)$",
                          (ROOT / f"models/m0/{name}.smv").read_text(encoding="utf-8"), re.M)
    assert len(formulas) == len(actual)
    reachable = re.findall(r"reachable states:\s*([0-9]+)", output)
    if name == "graph_communication":
        assert reachable and int(reachable[-1]) == len(states), (reachable, len(states))
    assert "The Transition relation is total." in output and "is not total" not in output, name
    metrics = dict(line.split("=", 1) for line in (OUT / f"{name}.time.txt").read_text().splitlines()
                   if "=" in line)
    summary["models"][name] = {"actual": actual, "expected": expected_values,
                              "specifications": formulas,
                              "reported_reachable_states": int(reachable[-1]) if reachable else None,
                              "metrics": metrics}
    for index, (formula, value) in enumerate(zip(formulas, actual), 1):
        rows.append([name, index, formula, str(expected_values[index-1]).lower(), str(value).lower(), "PASS"])

solutions = [parents for parents in product(NODES, repeat=4) if valid_graph(parents)]
assert set(solutions) == {CANDIDATES["propose_one"], CANDIDATES["propose_two"]}
summary["graph_enumeration"] = {"graphs_checked": 256, "valid_graphs": [list(p) for p in solutions],
                                "bad_candidate_constraint_values": graph_checks(CANDIDATES["propose_bad"])}

stats_output = (OUT / "graph_stats.stdout.log").read_text(encoding="utf-8")
dumped_states = set()
for block in re.split(r"------- State\s+\d+ ------", stats_output)[1:]:
    fields = dict(re.findall(r"^\s+([A-Za-z0-9_]+) = (\S+)\s*$", block, re.M))
    parents = tuple(fields[f"parent_{letter}"] for letter in "abcd")
    state = State(turn=fields["turn"], last_action=fields["last_action"],
                  terminated=fields["terminated"] == "1", parents=parents,
                  student_cycle=fields["student_cycle"] == "1",
                  student_candidate=fields["student_candidate"],
                  student_verified=fields["student_verified"] == "1")
    assert (fields["graph_valid"] == "1") == valid_graph(parents)
    assert (fields["Goal"] == "1") == state.goal()
    dumped_states.add(state)
assert dumped_states == states, (len(dumped_states), len(states), dumped_states ^ states)
summary["reachable_state_set_comparison"] = "PASS"
summary["bdd_statistics"] = {key: int(re.search(re.escape(key) + r":\s*(\d+)", stats_output).group(1))
                             for key in ("Memory in use", "Peak number of nodes", "Peak number of live nodes",
                                         "Number of BDD variables", "Number of BDD and ADD nodes")}
summary["bdd_statistics_scope"] = "separate process: compilation, reachability and state printing; no specifications"


def parse_traces(output):
    traces = {}
    current = None
    values = {}
    pending_loop = False
    fields = set(INITIAL.fields())
    for line in output.splitlines():
        if "loop starts here" in line:
            pending_loop = True
        header = re.match(r"-> State (\d+)\.(\d+) <-", line.strip())
        if header:
            trace_id, position = map(int, header.groups())
            if position == 1:
                values = {}
                traces[trace_id] = {"states": [], "loop_start": None}
            current = traces[trace_id]
            if pending_loop:
                current["loop_start"] = position - 1
                pending_loop = False
            current["states"].append(dict(values))
        assignment = re.match(r"\s+([A-Za-z0-9_]+) = (\S+)\s*$", line)
        if assignment and current and assignment.group(1) in fields:
            key, value = assignment.groups()
            if key in ("terminated", "student_cycle", "student_verified"):
                value = value in ("1", "TRUE")
            values[key] = value
            current["states"][-1][key] = value
    return traces


traces = parse_traces((OUT / "graph_communication.stdout.log").read_text())
assert set(traces) == {1, 2, 3, 4}, set(traces)
for trace_id, trace in traces.items():
    sequence = []
    for fields in trace["states"]:
        assert set(fields) == set(INITIAL.fields()), (trace_id, fields)
        parents = tuple(fields[f"parent_{letter}"] for letter in "abcd")
        other = {k: v for k, v in fields.items() if not k.startswith("parent_")}
        sequence.append(State(parents=parents, **other))
    assert sequence[0] == INITIAL
    for source, target in zip(sequence, sequence[1:]):
        message = "absorbing" if source.terminated else target.last_action
        assert deliver(source, message) == target, (trace_id, source, message, target)
    if trace_id == 1:
        assert sequence[-1].terminated and not sequence[-1].goal()
    elif trace_id == 2:
        assert trace["loop_start"] is not None
        assert sequence[trace["loop_start"]] == sequence[-1]
        assert all(not s.terminated for s in sequence)
    else:
        assert sequence[-1].terminated and sequence[-1].goal()
        assert sequence[-1].parents == CANDIDATES["propose_one" if trace_id == 3 else "propose_two"]
    trace["delivered_messages"] = [s.last_action for s in sequence[1:]]
    trace["transition_replay"] = "PASS"

repeat_sequence = [INITIAL]
for _ in range(4):
    repeat_sequence.append(deliver(repeat_sequence[-1], "repeat_message"))
assert repeat_sequence[1] == repeat_sequence[-1]
traces["explicit_repeat_lasso"] = {"states": [s.fields() for s in repeat_sequence],
                                    "loop_start": 1, "source": "independent explicit model",
                                    "transition_replay": "PASS"}
ordered_states = sorted(states, key=lambda s: json.dumps(s.fields(), sort_keys=True))
ambiguous_ready = next(s for s in ordered_states if s.goal() and s.last_action == "repeat_message"
                       and s not in knowledge(goal, "t1"))
ambiguous_unready = next(s for s in ordered_states if not s.goal() and
                        (s.turn, s.last_action, s.terminated) ==
                        (ambiguous_ready.turn, ambiguous_ready.last_action, ambiguous_ready.terminated))
traces["epistemic_pair"] = {"source": "independent explicit model",
                            "ready": ambiguous_ready.fields(), "unready": ambiguous_unready.fields()}
summary["mctk_traces_replayed"] = 4

with (OUT / "spec_results.csv").open("w", newline="", encoding="utf-8") as stream:
    writer = csv.writer(stream)
    writer.writerow(["model", "spec_index_1based", "formula", "expected", "actual", "validation"])
    writer.writerows(rows)
(OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(OUT / "traces.json").write_text(json.dumps(traces, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"M0 PASS: {len(rows)} specifications; {len(states)} reachable states; "
      f"{summary['independent_transitions']} transitions; identical state sets; "
      "4 MCTK traces replayed; 256 graphs enumerated.")
