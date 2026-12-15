#!/usr/bin/env python3
"""Exact local port check, independent of the mixed-lifting implementation."""
from itertools import combinations, combinations_with_replacement
from collections import Counter
from pathlib import Path
import hashlib
import json


def dyadic(n):
    return n > 0 and n & (n - 1) == 0


def paths(adj, start, end):
    found = set()
    stack = [(start, frozenset({start}), 0)]
    while stack:
        v, used, length = stack.pop()
        if v == end:
            found.add(length)
        else:
            for w in adj[v] - used:
                stack.append((w, used | {w}, length + 1))
    return found


def partitions(ports):
    if not ports:
        yield ()
        return
    first = ports[0]
    for tail in partitions(ports[1:]):
        yield ((first,),) + tail
    for i in range(1, len(ports)):
        remaining = ports[1:i] + ports[i + 1:]
        for tail in partitions(remaining):
            yield ((first, ports[i]),) + tail


def main():
    adj = {v: set() for v in "uvabcde"}
    for u, v in ("ua", "av", "ub", "bc", "cv", "ud", "de", "ev"):
        adj[u].add(v)
        adj[v].add(u)
    types = {}
    for pair in combinations("abcde", 2):
        word = "".join(pair)
        types[pair] = "A" if "a" in pair else (
            "B" if word in ("bc", "de") else
            "C" if word in ("bd", "ce") else "D")
    costs = {"A": {3,4,6,7}, "B": {2,5,6}, "C": {3,5,6},
             "D": {4,5,7}, "E": {2,5}, "F": {3,4}}
    pair_receipt = {}
    for pair, name in types.items():
        actual = {x + 1 for x in paths(adj, *pair)}
        assert actual == costs[name]
        pair_receipt["".join(pair)] = {"type": name, "charged_lengths": sorted(actual)}
    failures = []
    for x, y in combinations_with_replacement(costs, 2):
        sums = {a+b for a in costs[x] for b in costs[y]}
        if not any(dyadic(n) for n in sums):
            failures.append((x,y))
    assert set(failures) == {("B","D"), ("D","E")}

    raw = list(partitions(tuple("abcde")))
    assert len(raw) == 26
    accepted = []
    residual_counts = Counter()
    for partition in raw:
        doubles = [p for p in partition if len(p) == 2]
        if any(types[p] not in ("B", "D") for p in doubles):
            continue
        singles = [p[0] for p in partition if len(p) == 1]
        degree = len(partition)
        residual = []
        for pair in combinations(singles, 2):
            name = types[tuple(sorted(pair))]
            if name not in ("C", "D"):
                continue
            residual.append({"ports": list(pair), "type": name,
                             "quotient_lengths": "4^j, j>=1" if name == "C" else "2*4^j, j>=1"})
            residual_counts[degree, name] += 1
        if degree == 3:
            assert len(singles) == 1 and not residual
            assert {types[p] for p in doubles} in ({"B"}, {"D"})
        elif degree == 4:
            assert len(doubles) == 1
            if types[doubles[0]] == "B":
                assert not residual
            else:
                assert len(residual) == 1 and residual[0]["type"] == "D"
                assert set(residual[0]["ports"]) == set("bcde") - set(doubles[0])
                assert set(singles) - set(residual[0]["ports"]) == {"a"}
        else:
            assert degree == 5 and len(residual) == 4
        accepted.append({"bundles": partition, "degree": degree,
                         "double_types": [types[p] for p in doubles], "residual_turns": residual})
    degree_counts = Counter(x["degree"] for x in accepted)
    assert degree_counts == {3: 2, 4: 4, 5: 1}
    assert residual_counts == {(4,"D"): 2, (5,"C"): 2, (5,"D"): 2}
    result = {"status": "PASS", "dependency_commit": "c5c210f7c86ba3adb361657514d30c31d016a30c",
              "scope": "Local path spectra, digon sumsets, and five-port bundle partitions only",
              "theta_path_pairs": pair_receipt, "digon_profiles": 21,
              "digon_failures": failures, "raw_port_partitions": 26,
              "allowed_port_partitions": len(accepted), "degree_counts": dict(degree_counts),
              "residual_pair_counts": {f"degree{d}_{t}": n for (d,t), n in residual_counts.items()},
              "partitions": accepted,
              "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    Path(__file__).with_name("mixed_residual_ports_check.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k not in ("partitions", "theta_path_pairs")}, indent=2))


if __name__ == "__main__":
    main()
