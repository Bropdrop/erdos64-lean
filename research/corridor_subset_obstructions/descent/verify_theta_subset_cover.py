"""Exact actual-graph checks for theta-subset compatibility and controls.

Standard library only. Does not import or execute any predecessor verifier.
The unlimited two-scale result is established in THETA_SUBSET_COVER.md;
these finite checks establish local routing and exact control claims.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb
from pathlib import Path
import json


PORTS = "abcde"
THETA_EDGES = ("ua", "av", "ub", "bc", "cv", "ud", "de", "ev")
CHARGED = {
    "A": {3, 4, 6, 7},
    "B": {2, 5, 6},
    "C": {3, 5, 6},
    "D": {4, 5, 7},
}


def edge(g, x, y):
    assert x != y
    g.setdefault(x, set()).add(y)
    g.setdefault(y, set()).add(x)


def add_theta(g, prefix):
    for x, y in THETA_EDGES:
        edge(g, prefix + x, prefix + y)
    return {prefix + x for x in "abcdeuv"}


def local_paths(g, x, y):
    def walk(path):
        if path[-1] == y:
            yield tuple(path)
            return
        for z in sorted(g[path[-1]] - set(path)):
            yield from walk(path + [z])
    return tuple(walk([x]))


def turn_type(x, y):
    pair = "".join(sorted((x, y)))
    if "a" in pair:
        return "A"
    return {"bc": "B", "de": "B", "bd": "C", "ce": "C",
            "be": "D", "cd": "D"}[pair]


def local_checks():
    g = {}
    add_theta(g, "")
    path_lists = {}
    for x, y in combinations(PORTS, 2):
        ps = local_paths(g, x, y)
        assert {len(p) for p in ps} == CHARGED[turn_type(x, y)]
        path_lists[x, y] = ps
    observed = {}
    pairings = feasible = path_pairs = 0
    details = []
    for four in combinations(PORTS, 4):
        x = four[0]
        for y in four[1:]:
            z, w = sorted(set(four) - {x, y})
            pairs = [(p, q) for p in path_lists[x, y]
                     for q in path_lists[z, w] if not set(p) & set(q)]
            name = "".join(sorted((turn_type(x, y), turn_type(z, w))))
            spectrum = {len(p) + len(q) for p, q in pairs}
            observed.setdefault(name, set()).update(spectrum)
            pairings += 1
            feasible += bool(pairs)
            path_pairs += len(pairs)
            details.append({"contacts": "".join(four), "pairs": [x+y, z+w],
                            "type": name, "spectrum": sorted(spectrum),
                            "path_pairs": len(pairs)})
    assert observed == {"AB": {5, 6}, "AC": {6}, "AD": {7},
                        "BB": {4, 7}, "CC": {6}, "DD": set()}
    assert (pairings, feasible, path_pairs) == (15, 14, 20)
    return {"port_pairs": 10, "four_port_pairings": pairings,
            "feasible_pairings": feasible, "disjoint_path_pairs": path_pairs,
            "details": details}


def canonical_cycle(seq):
    seq = tuple(seq)
    at = seq.index(min(seq))
    forward = seq[at:] + seq[:at]
    reverse = (forward[0],) + tuple(reversed(forward[1:]))
    return min(forward, reverse)


def cycles(g):
    found = set()
    for start in sorted(g):
        def walk(path, used):
            for z in sorted(g[path[-1]]):
                if z == start:
                    if len(path) >= 3 and path[1] < path[-1]:
                        found.add(tuple(path))
                elif z > start and z not in used:
                    walk(path + [z], used | {z})
        walk([start], {start})
    assert all(canonical_cycle(c) == c for c in found)
    return found


def connected(g, omit=None):
    vertices = set(g) - ({omit} if omit is not None else set())
    if not vertices:
        return True
    reached = {min(vertices)}
    stack = list(reached)
    while stack:
        x = stack.pop()
        for y in g[x] & vertices - reached:
            reached.add(y)
            stack.append(y)
    return reached == vertices


def quotient(g, blocks, selected):
    mapping = {x: x for x in g}
    for i in selected:
        for x in blocks[i]:
            mapping[x] = "contract_" + i
    out = {mapping[x]: set() for x in g}
    for x in g:
        for y in g[x]:
            if mapping[x] != mapping[y]:
                edge(out, mapping[x], mapping[y])
    return out, mapping


def image_cycle(cycle, mapping):
    compressed = []
    for x in cycle:
        y = mapping[x]
        if not compressed or compressed[-1] != y:
            compressed.append(y)
    if len(compressed) > 1 and compressed[0] == compressed[-1]:
        compressed.pop()
    if len(compressed) < 3 or len(set(compressed)) != len(compressed):
        return None
    return canonical_cycle(compressed)


def footprint(cycle, blocks):
    one, two, contained = {}, set(), None
    for i, vertices in blocks.items():
        inside = [x in vertices for x in cycle]
        if not any(inside):
            continue
        if all(inside):
            contained = i
            continue
        components = sum(inside[k] and not inside[k-1]
                         for k in range(len(cycle)))
        internal_edges = sum(inside[k] and inside[k-1]
                             for k in range(len(cycle)))
        assert components in (1, 2)
        if components == 1:
            assert 1 <= internal_edges <= 6
            one[i] = internal_edges
        else:
            assert 2 <= internal_edges <= 5
            two.add(i)
    return one, two, contained


def dyadic(n):
    return n >= 4 and n & (n-1) == 0


def all_subsets(items):
    items = sorted(items)
    return [frozenset(items[k] for k in range(len(items)) if mask >> k & 1)
            for mask in range(1 << len(items))]


def bb_ring():
    g = {}
    blocks = {i: add_theta(g, i + "_") for i in ("T0", "T1")}
    for x, y in [("T0_b", "x"), ("x", "T1_b"),
                 ("T1_c", "y"), ("y", "T0_c")]:
        edge(g, x, y)
    return g, blocks


def double_passage_control():
    g = {}
    blocks = {"T": add_theta(g, "T_")}
    for first, last, prefix in [("T_b", "T_d", "x"),
                                ("T_c", "T_e", "y")]:
        path = [first] + [prefix + str(k) for k in range(1, 15)] + [last]
        for x, y in zip(path, path[1:]):
            edge(g, x, y)
    old = "x7"
    assert g[old] == {"x6", "x8"}
    for x in g.pop(old):
        g[x].remove(old)
    blocks["U"] = add_theta(g, "U_")
    edge(g, "x6", "U_b")
    edge(g, "U_c", "x8")
    return g, blocks


def three_d_ring():
    g = {}
    names = ("T0", "T1", "T2")
    blocks = {i: add_theta(g, i + "_") for i in names}
    # The eight macro pieces are T0,T1,T2,x0,...,x4. Every theta uses be.
    pieces = [(i + "_b", i + "_e") for i in names]
    pieces += [("x" + str(k), "x" + str(k)) for k in range(5)]
    for k, (_, outgoing) in enumerate(pieces):
        incoming = pieces[(k+1) % len(pieces)][0]
        edge(g, outgoing, incoming)
    return g, blocks


def check_graph(name, g, blocks, expected_n, expected_e, expected_dyadic):
    assert len(g) == expected_n
    edges = sum(map(len, g.values())) // 2
    assert edges == expected_e
    assert min(map(len, g.values())) >= 2 and max(map(len, g.values())) == 3
    assert connected(g) and all(connected(g, x) for x in g)
    original = cycles(g)
    assert not any(dyadic(len(c)) for c in original)
    # The pentagon-edge components are exactly the displayed theta blocks.
    pentagon_edges = set()
    for c in original:
        if len(c) == 5:
            pentagon_edges.update(tuple(sorted((c[k-1], c[k]))) for k in range(5))
    pg = {}
    for x, y in pentagon_edges:
        edge(pg, x, y)
    pending = set(pg)
    components = []
    while pending:
        reached = {min(pending)}
        stack = list(reached)
        while stack:
            x = stack.pop()
            for y in pg[x] - reached:
                reached.add(y)
                stack.append(y)
        components.append(frozenset(reached))
        pending -= reached
    assert set(components) == {frozenset(v) for v in blocks.values()}
    fs = {c: footprint(c, blocks) for c in original}
    subsets = all_subsets(blocks)
    all_scales = {c: set() for c in original}
    effective = {c: set() for c in original}
    quotient_records = []
    for selected in subsets:
        q, mapping = quotient(g, blocks, selected)
        direct = cycles(q)
        images = set()
        for c in original:
            image = image_cycle(c, mapping)
            if image is not None:
                images.add(image)
                assert all(image[k] in q[image[k-1]] for k in range(len(image)))
            one, two, contained = fs[c]
            expected = (contained is None and not selected & two
                        and dyadic(len(c)-sum(one.get(i, 0) for i in selected)))
            actual = image is not None and dyadic(len(image))
            assert actual == expected, (name, c, selected, one, two, image)
            if actual:
                all_scales[c].add(len(image))
                effective[c].add(frozenset(selected & one.keys()))
        assert images == direct, (name, selected, len(images), len(direct))
        powers = sorted({len(c) for c in direct if dyadic(len(c))})
        assert powers == expected_dyadic[selected], (name, selected, powers)
        quotient_records.append({"selected": sorted(selected), "order": len(q),
                                 "simple_cycles": len(direct),
                                 "cycle_length_counts": dict(sorted(Counter(map(len, direct)).items())),
                                 "dyadic_lengths": powers})
    equality_rows = []
    for c, scales in all_scales.items():
        ordered = sorted(scales)
        assert len(ordered) <= 2
        assert len(ordered) < 2 or ordered[1] == 2*ordered[0]
        a = len(fs[c][0])
        family = effective[c]
        assert frozenset() not in family
        lym = sum((Fraction(1, comb(a, len(s))) for s in family), Fraction(0))
        assert lym <= 2
        bound = (0 if a == 0 else 1 if a == 1 else comb(a, a//2)+comb(a, a//2+1))
        assert len(family) <= bound
        b = len(fs[c][1])
        d = a+b
        inner = sum((Fraction(1, comb(d, len(s))) for s in family), Fraction(0))
        kappa = (Fraction(0) if a == 0 else Fraction(1, b+1) if a == 1
                 else Fraction(a, d)+Fraction(a*(a-1), d*(d-1)))
        assert inner <= kappa
        full_chain_mass = sum((Fraction(1, comb(len(blocks), len(s)))
                               for s in subsets if not s & fs[c][1]
                               and frozenset(s & fs[c][0].keys()) in family), Fraction(0))
        assert full_chain_mass == Fraction(len(blocks)+1, d+1)*inner
        if lym == 2:
            equality_rows.append({"original_length": len(c), "weights": fs[c][0],
                                  "scales": ordered,
                                  "effective_subsets": [sorted(s) for s in sorted(family, key=lambda s:(len(s),sorted(s)))]})
    return {"name": name, "order": len(g), "edges": edges,
            "cubic_deficit": 3*len(g)-2*edges, "two_connected": True,
            "theta_clusters": len(blocks), "simple_cycles": len(original),
            "cycle_length_counts": dict(sorted(Counter(map(len, original)).items())),
            "row_subset_checks": len(original)*len(subsets),
            "quotients": quotient_records, "lym_equality_rows": equality_rows}


def main():
    local = local_checks()
    g, blocks = bb_ring()
    r1 = check_graph("two_theta_BB_ring", g, blocks, 16, 20,
                     {frozenset(): [], frozenset({"T0"}): [8],
                      frozenset({"T1"}): [8], frozenset(blocks): [4]})
    assert any(r["original_length"] == 12 and r["scales"] == [4, 8]
               and r["weights"] == {"T0": 4, "T1": 4}
               for r in r1["lym_equality_rows"])
    g, blocks = double_passage_control()
    r2 = check_graph("incompatible_singleton_witnesses", g, blocks, 41, 46,
                     {frozenset(): [], frozenset({"T"}): [16],
                      frozenset({"U"}): [32], frozenset(blocks): []})
    g, blocks = three_d_ring()
    expected = {s: [16] if len(s) == 1 else [8] if len(s) == 3 else []
                for s in all_subsets(blocks)}
    r3 = check_graph("three_theta_D_ring", g, blocks, 26, 32, expected)
    assert any(r["original_length"] == 20 and r["scales"] == [8, 16]
               and r["weights"] == {i: 4 for i in blocks}
               and sorted(map(len, r["effective_subsets"])) == [1, 1, 1, 3]
               for r in r3["lym_equality_rows"])
    results = {"status": "PASS", "scope": "Local enumeration and three exact actual-graph controls; no unbounded graph search.",
               "local": local, "controls": [r1, r2, r3]}
    output = Path(__file__).with_name("theta_subset_cover_verification.json")
    output.write_text(json.dumps(results, indent=2, sort_keys=True)+"\n")
    print(json.dumps({"status": "PASS", "port_pairs": 10,
                      "four_port_pairings": 15, "disjoint_path_pairs": 20,
                      "controls": [{k:r[k] for k in ("name","order","edges","cubic_deficit","simple_cycles","row_subset_checks")} for r in (r1,r2,r3)],
                      "output": str(output)}, indent=2))


if __name__ == "__main__":
    main()
