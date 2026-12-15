"""Exact three-frontier transfer through all blocks of order at most twelve.

The length convention and recurrence are from packet 091.  New work here:
all classified twelve-vertex shapes, terminal profiles, retained size histories,
and arbitrary-order successor bounds.  Python standard library only.
"""
from collections import Counter
import importlib.util
from itertools import combinations, permutations
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
spec = importlib.util.spec_from_file_location(
    "packet091", ROOT / "research/independent091/verify.py")
t = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t)


def classified_shapes():
    data = json.loads((HERE / "representatives.json").read_text())
    return [(r["id"], 12, tuple(tuple(e) for e in r["edges"]))
            for r in data["representatives"]]


def shapes(maxsize):
    for index, (n, edges) in enumerate(t.shapes(min(maxsize, 10))):
        yield f"B{n}-{index + 1:02}", n, edges
    if maxsize >= 12:
        yield from classified_shapes()


def templates(maxsize):
    for bypass in range(3):
        i, j = [x for x in range(3) if x != bypass]
        yield "B2", 2, bypass, 0, 8, (
            (6, 7, 1), (i, 6, 0), (j, 7, 0),
            (bypass, 3, 0), (6, 4, 1), (7, 5, 1))
    for label, n, edges in shapes(maxsize):
        degree = Counter(v for edge in edges for v in edge)
        both = tuple(v for v in range(n) if degree[v] == 1)
        single = tuple(v for v in range(n) if degree[v] == 2)
        for left in combinations(single, 3 - len(both)):
            ins = both + left
            outs = both + tuple(v for v in single if v not in left)
            assert len(ins) == len(outs) == 3
            for p in permutations(ins):
                weighted = tuple((u + 6, v + 6, 1) for u, v in edges)
                weighted += tuple((i, v + 6, 0) for i, v in enumerate(p))
                weighted += tuple((v + 6, i + 3, 1) for i, v in enumerate(outs))
                yield label, n, -1, -1, n + 6, weighted


def compile_templates(maxsize):
    signatures = {}
    raw_by_order = Counter()
    for label, size, bypass, flag, n, edges in templates(maxsize):
        raw_by_order[size] += 1
        D = tuple(t.paths(n, edges, a, b) for a, b in t.P)
        E = tuple(t.paths(n, edges, a + 3, b + 3) for a, b in t.P)
        F = tuple(tuple(t.paths(n, edges, a + 3, b + 3, pair)
                        for pair in t.P) for a, b in t.P)
        key = bypass, flag, D, E, F
        if key not in signatures:
            signatures[key] = {"sizes": set(), "labels": set(),
                               "representative": (label, size, n, edges)}
        signatures[key]["sizes"].add(size)
        signatures[key]["labels"].add(label)
    return signatures, dict(sorted(raw_by_order.items()))


def forbidden_lengths(state):
    return tuple({power - length for power in (4, 8, 16)
                  for length in range(17)
                  if spectrum >> length & 1 and power > length}
                 for spectrum in state[1:])


def successor_metric(state, baseline=0):
    """A necessary, globally minimized tree-metric relaxation.

    Each pair path in a minimum terminal Steiner tree avoids the forbidden
    lengths. Its three pair lengths are positive, obey triangle inequalities,
    and have even sum. (17,17,18) always works, so total <=52 is exhaustive.
    The proved deficit-six bound is N >= 2*tau-2 = pair_sum-2.
    """
    forbidden = forbidden_lengths(state)
    first = tuple(next(d for d in range(1, 18) if d not in f)
                  for f in forbidden)
    graph_answer = None
    for graph_total in range(3, 52):
        for a in range(1, graph_total // 2 + 1):
            if a in forbidden[0]:
                continue
            for b in range(1, graph_total // 2 + 1):
                c = graph_total - a - b
                if (1 <= c <= graph_total // 2 and
                        b not in forbidden[1] and c not in forbidden[2]):
                    graph_answer = a, b, c
                    break
            if graph_answer is not None:
                break
        if graph_answer is not None:
            break
    assert graph_answer is not None  # (17,17,17) is feasible.
    mono_answer = None
    for mono_total in range(6, 55, 2):
        for a in range(2, mono_total // 2 + 1, 2):
            if a in forbidden[0]:
                continue
            for b in range(2, mono_total // 2 + 1, 2):
                c = mono_total - a - b
                if (2 <= c <= mono_total // 2 and
                        b not in forbidden[1] and c not in forbidden[2]):
                    mono_answer = a, b, c
                    break
            if mono_answer is not None:
                break
        if mono_answer is not None:
            break
    assert mono_answer is not None  # (18,18,18) is feasible.
    for total in range(4, 53, 2):
        answer = None
        for a in range(1, total // 2 + 1):
            if a in forbidden[0]:
                continue
            for b in range(1, total // 2 + 1):
                c = total - a - b
                if (1 <= c <= total // 2 and b not in forbidden[1]
                        and c not in forbidden[2]):
                    answer = a, b, c
                    break
            if answer is not None:
                break
        if answer is not None:
            # FAMILY_EXCLUSIONS.md proves N >= 2*floor(s/2) for a
            # cyclic deficit-six successor. This concerns actual graph
            # distances, not the three path lengths in a Steiner tree.
            cyclic_bound = 2 * (graph_total // 2)
            needed = max(baseline, total - 2, cyclic_bound)
            strong_forbidden = set(range(1, 7)) | set(range(8, 12))
            homogeneous = all(strong_forbidden <= f for f in forbidden)
            tail_bound = max(total - 1, cyclic_bound + 1)
            if homogeneous:
                # FAMILY_EXCLUSIONS.md Section 4 excludes equality at
                # N=24,D=6 using the local cut bound, and N=25,D=5 for a
                # whole tail whose three incoming terminals have degree 2.
                needed = max(needed, 26)
                tail_bound = max(tail_bound, 27)
            return {"forbidden_lengths": [sorted(f) for f in forbidden],
                    "shortest_distance_lower_bounds": first,
                    "minimum_graph_distance_sum": graph_total,
                    "minimizing_graph_metric": graph_answer,
                    "minimum_tree_pair_sum": total,
                    "minimizing_tree_metric": answer,
                    "steiner_order_bound": total - 2,
                    "cyclic_metric_order_bound": cyclic_bound,
                    "bipartite_order_bound": max(baseline, total),
                    "same_bipartition_order_bound": max(baseline, mono_total),
                    "homogeneous_strong_profile": homogeneous,
                    "whole_tail_order_bound": tail_bound,
                    "bipartite_whole_tail_order_bound": total + 1,
                    "same_bipartition_whole_tail_order_bound": mono_total + 1,
                    "successor_scope": "packet086 cyclic intermediate block, D=6, local cut bound; N>=6",
                    "successor_order_bound": needed}
    raise AssertionError("universal feasible triple was missed")


def profile_report(signatures):
    states = {}
    labels = {}
    for key, record in signatures.items():
        if 12 not in record["sizes"]:
            continue
        state = t.canon((-1,) + key[3])
        states.setdefault(state, set()).update(record["labels"])
        for label in record["labels"]:
            if label.startswith("B12-"):
                labels.setdefault(label, set()).add(state)
    profiles = []
    for index, (state, owners) in enumerate(sorted(states.items()), 1):
        profile = {"id": f"T{index:03}", "state": state,
                   "shapes": sorted(owners), **successor_metric(state)}
        profile["existing_path_lengths"] = [
            [d for d in range(17) if mask >> d & 1] for mask in state[1:]]
        profiles.append(profile)
    return {"profile_count": len(profiles), "profiles": profiles,
            "profiles_per_shape": {k: len(v) for k, v in sorted(labels.items())}}


def search(signatures, maxsize, depth_limit=20):
    states = {(-1, 0, 0, 0): {()}}
    baseline = maxsize + 2
    rows = [{"depth": 0, "states": 1, "minimum_completed_order": baseline}]
    all_states = []
    terminal = False
    for depth in range(1, depth_limit + 1):
        nxt = {}
        tested = accepted = 0
        for state, words in states.items():
            for signature, record in signatures.items():
                if signature[0] >= 0 and signature[0] == state[0]:
                    continue
                tested += 1
                out = t.step(state, signature)
                if out is None:
                    continue
                accepted += 1
                canonical = t.canon(out)
                nxt.setdefault(canonical, set()).update(
                    word + (size,) for word in words for size in record["sizes"])
        states = nxt
        words = set().union(*states.values()) if states else set()
        row = {"depth": depth, "tested": tested, "accepted": accepted,
               "states": len(states), "size_words": len(words),
               "maximum_run_order": max(map(sum, words), default=0),
               "largest_block_order": max((max(w) for w in words), default=0)}
        if words:
            row["maximal_words"] = sorted(w for w in words
                                          if sum(w) == row["maximum_run_order"])
            candidates = []
            for state, history in states.items():
                metric = successor_metric(state, baseline)
                low = min(map(sum, history))
                candidates.append((low + metric["successor_order_bound"], low,
                                   metric["successor_order_bound"], state, metric))
                all_states.append({"depth": depth, "state": state,
                                   "orders": sorted(set(map(sum, history))),
                                   "words": sorted(history), **metric})
            best = min(candidates)
            row.update(minimum_completed_order=best[0],
                       minimizing_run_order=best[1], following_block_bound=best[2],
                       minimizing_state=best[3], minimizing_metric=best[4])
        rows.append(row)
        print(json.dumps({k: v for k, v in row.items()
                          if k not in ("maximal_words", "minimizing_metric")}),
              file=sys.stderr, flush=True)
        if not states:
            terminal = True
            break
    return {"rows": rows, "exhausted": terminal, "state_records": all_states}


def main():
    maxsize = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    signatures, raw = compile_templates(maxsize)
    print(f"compiled raw={raw}, distinct={len(signatures)}", file=sys.stderr, flush=True)
    result = {"maximum_block_order": maxsize, "cap": 16,
              "raw_templates_by_order": raw,
              "distinct_signatures": len(signatures),
              "terminal_profiles": profile_report(signatures),
              **search(signatures, maxsize)}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
