#!/usr/bin/env python3
"""Independent finite-base checks for the all-scale theta-region argument."""

from collections import defaultdict
from itertools import combinations
import json
from pathlib import Path


def sumsets(left, right):
    return {x + y for x in left for y in right}


def paths(graph, start, end):
    out = []

    def visit(path):
        v = path[-1]
        if v == end:
            out.append(tuple(path))
            return
        for w in sorted(graph[v]):
            if w not in path:
                visit(path + [w])

    visit([start])
    return out


def main():
    graph = defaultdict(set)
    for walk in ("uabv", "ucdv", "uwv"):
        for u, v in zip(walk, walk[1:]):
            graph[u].add(v)
            graph[v].add(u)
    types = {
        "A": {frozenset(x) for x in ("ab", "cd")},
        "B": {frozenset(x) for x in ("ac", "bd")},
        "C": {frozenset(x) for x in ("ad", "bc")},
        "D": {frozenset(("w", v)) for v in "abcd"},
    }
    expected = {
        "A": {2, 5, 6}, "B": {3, 5, 6},
        "C": {4, 5, 7}, "D": {3, 4, 6, 7},
    }
    port_spectra = {}
    for u, v in combinations("abcdw", 2):
        name = next(k for k, ps in types.items() if frozenset((u, v)) in ps)
        # A path on p vertices has p-1 internal edges; adding one external
        # edge gives the passage length p.
        got = {len(p) for p in paths(graph, u, v)}
        assert got == expected[name], (u, v, got)
        port_spectra[u + v] = {"type": name, "lengths": sorted(got)}

    def mixture(a, b, d):
        result = {0}
        for count, name in ((a, "A"), (b, "B"), (d, "D")):
            for _ in range(count):
                result = sumsets(result, expected[name])
        return result

    base = []
    for k in range(2, 6):
        common = None
        cases = 0
        for a in range(k + 1):
            for d in range(k - a + 1):
                b = k - a - d
                if a + d == 0:
                    continue
                got = mixture(a, b, d)
                required = {8 if k == 2 else 16} if k < 5 else set(range(16, 31))
                assert required <= got, (a, b, d, sorted(required - got))
                common = got if common is None else common & got
                cases += 1
        base.append({"k": k, "non_B_mixtures": cases,
                     "common_sumset": sorted(common)})
    assert sum(x["non_B_mixtures"] for x in base) == 48

    checked = 0
    exceptional_k = []
    for k in range(2, 41):
        b_only = mixture(0, k, 0)
        assert b_only == set(range(3 * k, 6 * k + 1)) - {3 * k + 1}
        for a in range(k + 1):
            for d in range(k - a + 1):
                b = k - a - d
                got = mixture(a, b, d)
                dyadic = [x for x in got if x >= 4 and x & (x - 1) == 0]
                exceptional = a == d == 0 and (3 * k + 1) & (3 * k) == 0
                assert bool(dyadic) != exceptional, (a, b, d)
                if a + d and k >= 5:
                    assert set(range(3 * k + 1, 6 * k + 1)) <= got
                if exceptional:
                    exceptional_k.append(k)
                checked += 1
    assert checked == 12337
    result = {
        "status": "passed",
        "scope": "Finite bases and corroboration of the separately proved all-scale induction",
        "port_spectra": port_spectra,
        "finite_induction_bases": base,
        "corroboration_k_range": [2, 40],
        "corroboration_type_count_triples": checked,
        "exceptional_B_only_k_in_range": exceptional_k,
        "external_theorem": "Anders Yeo (1997), DOI 10.1006/jctb.1997.1728",
    }
    path = Path(__file__).with_name("theta_passage_checks.json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": "passed", "finite_base_cases": 48,
                      "corroboration_cases": checked,
                      "exceptional_k": exceptional_k}, sort_keys=True))


if __name__ == "__main__":
    main()
