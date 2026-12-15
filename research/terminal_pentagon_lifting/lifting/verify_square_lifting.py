#!/usr/bin/env python3
"""Exact finite certificates for square lifting and K4,4 dyadic rigidity.

Standard library only. The K4,4 two-level lemma is scale-free: it checks all
2^9 possible signs in a basis of the nine-dimensional cycle affine span.
The K3,3 check is a bounded independent cross-check of an unlimited proof.
"""

from fractions import Fraction
from itertools import combinations, permutations, product
from collections import Counter
import hashlib
import json
from pathlib import Path


def dyadic(x):
    return isinstance(x, int) and x > 0 and x & (x - 1) == 0


def row_triangle(v):
    a, b, c = sorted(v)
    return b == c


def inverse_rectangles(r):
    """4W=(2I-J)R(2I-J), evaluated without division until the end."""
    s = sum(map(sum, r))
    rs = list(map(sum, r))
    cs = [sum(r[i][j] for i in range(3)) for j in range(3)]
    q = [[s - 2 * rs[i] - 2 * cs[j] + 4 * r[i][j]
          for j in range(3)] for i in range(3)]
    assert all(x % 4 == 0 for row in q for x in row)
    return tuple(tuple(x // 4 for x in row) for row in q)


def rectangles(w):
    return tuple(tuple(sum(w[k][l] for k in range(3) if k != i
                           for l in range(3) if l != j)
                       for j in range(3)) for i in range(3))


def relabel(r):
    return {tuple(tuple(r[i][j] for j in pc) for i in pr)
            for pr in permutations(range(3)) for pc in permutations(range(3))}


def transpose(r):
    return tuple(zip(*r))


def square_forms(levels=7):
    ps = [4 << k for k in range(levels)]
    rows = [t for t in product(ps, repeat=3) if row_triangle(t)]
    checked = 0
    actual = set()
    for r in product(rows, repeat=3):
        if min(x for row in r for x in row) != 4:
            continue
        if not all(row_triangle([r[i][j] for i in range(3)]) for j in range(3)):
            continue
        checked += 1
        w = inverse_rectangles(r)
        if min(x for row in w for x in row) <= 0:
            continue
        assert rectangles(w) == r
        actual.add(r)

    form_a = set()
    # Minimum is a, so normalized a=4.
    a = 4
    for m in ps:
        for b in ps:
            for c in ps:
                if a <= b <= m and a <= c <= m:
                    r = ((a, b, b), (c, m, m), (c, m, m))
                    form_a |= relabel(r)
    form_b = set()
    # Minimum is r, so normalized r=4. Strict inequalities keep this
    # family disjoint from A and make the exceptional columns distinct.
    r = 4
    for a in ps:
        for t in ps:
            for m in ps:
                if r < a <= t < m:
                    x = ((a, a, r), (t, m, m), (t, m, m))
                    form_b |= relabel(x)
                    form_b |= relabel(transpose(x))
    assert not form_a & form_b
    assert actual == form_a | form_b
    for r in actual:
        w = inverse_rectangles(r)
        assert len(set(w)) < 3 or len(set(transpose(w))) < 3
    return {"rectangle_levels": ps, "row_column_profiles": checked,
            "positive_profiles": len(actual), "form_A": len(form_a),
            "form_B_and_transpose": len(form_b)}


def rref(matrix):
    a = [list(map(Fraction, row)) for row in matrix]
    pivots = []
    row = 0
    for col in range(len(a[0])):
        pick = next((i for i in range(row, len(a)) if a[i][col]), None)
        if pick is None:
            continue
        a[row], a[pick] = a[pick], a[row]
        f = a[row][col]
        a[row] = [x / f for x in a[row]]
        for i in range(len(a)):
            if i != row and a[i][col]:
                f = a[i][col]
                a[i] = [x - f * y for x, y in zip(a[i], a[row])]
        pivots.append(col)
        row += 1
        if row == len(a):
            break
    return a, pivots


def inverse(a):
    n = len(a)
    x, pivots = rref([list(row) + [int(i == j) for j in range(n)]
                     for i, row in enumerate(a)])
    assert pivots[:n] == list(range(n))
    assert [row[:n] for row in x] == [[Fraction(int(i == j))
                                     for j in range(n)] for i in range(n)]
    return [row[n:] for row in x]


def matvec(a, v):
    return tuple(sum(x * y for x, y in zip(row, v)) for row in a)


def hamilton_masks():
    out = set()
    for pr in permutations(range(4)):
        for pc in permutations(range(4)):
            e = set()
            for k in range(4):
                e.add((pr[k], pc[k]))
                e.add((pr[(k + 1) % 4], pc[k]))
            out.add(tuple(int((i, j) in e) for i in range(4) for j in range(4)))
    return sorted(out)


def edge_gauge(i, j):
    def e(a, b):
        return int((a, b) == (i, j))
    return tuple(e(a, b) - e(a, 3) - e(3, b) + e(3, 3)
                 for a in range(3) for b in range(3))


def hamilton_two_level():
    hs = hamilton_masks()
    assert len(hs) == 72
    assert all(tuple(1 - x for x in h) in hs for h in hs)
    b = [tuple(2 * h[4 * i + j] - 1 for i in range(3) for j in range(3))
         for h in hs]
    _, ids = rref(list(zip(*b)))
    assert len(ids) == 9
    basis = [b[i] for i in ids]
    inv = inverse(basis)
    all_z = set()
    accepted_signs = []
    for signs in product((-1, 1), repeat=9):
        z = matvec(inv, signs)
        if all(v in (-1, 1) for v in matvec(b, z)):
            all_z.add(z)
            accepted_signs.append(signs)
    expected = {tuple(s * x for x in edge_gauge(i, j))
                for i in range(4) for j in range(4) for s in (-1, 1)}
    assert all_z == expected
    assert len(all_z) == 32
    return {"hamilton_cycles": len(hs), "affine_rank": len(ids),
            "basis_indices": ids, "basis_matrix": basis,
            "sign_assignments": 512, "accepted": len(all_z),
            "accepted_signs": accepted_signs,
            "accepted_normalized_gauges": [list(map(int, p))
                                            for p in sorted(all_z)]}


def all_rectangles_dyadic(w):
    return all(dyadic(sum(w[i][j] for i in rr for j in cc))
               for rr in combinations(range(len(w)), 2)
               for cc in combinations(range(len(w[0])), 2))


def controls():
    k33 = ((11, 3, 1), (1, 1, 3), (1, 1, 3))
    assert all_rectangles_dyadic(k33)
    total = sum(map(sum, k33))
    sixes = sorted(total - sum(k33[i][p[i]] for i in range(3))
                   for p in permutations(range(3)))
    assert sixes == [10, 10, 18, 18, 22, 22]
    # These controls refute two tempting but false extensions of K3,3.
    false_repeat_row = ((1, 1, 1, 3), (1, 1, 1, 11), (3, 3, 3, 1))
    false_one_exceptional_column = ((3, 1, 1, 1), (3, 1, 1, 1), (5, 23, 7, 7))
    assert all_rectangles_dyadic(false_repeat_row)
    assert len(set(false_repeat_row)) == 3
    assert all_rectangles_dyadic(false_one_exceptional_column)
    assert len(set(zip(*false_one_exceptional_column))) == 3
    # A square-only K4,4 control, rejected by a Hamiltonian cycle.
    k44 = tuple((u, u, u, v) for u, v in zip((1, 1, 1, 3), (3, 11, 3, 1)))
    assert all_rectangles_dyadic(k44)
    hvalues = sorted(set(sum(w * bit for w, bit in zip(sum(k44, ()), h))
                         for h in hamilton_masks()))
    assert any(not dyadic(x) for x in hvalues)
    # Check the final unlimited arithmetic argument on a broad finite grid.
    positive = 0
    for x in range(1, 65):
        for y in range(1, 2 * x):
            if 3 * x - 2 * y <= 0:
                continue
            positive += 1
            if dyadic(8 * x) and dyadic(4 * (x + y)):
                assert x == y
    return {"K33_weak_control": k33, "K33_six_cycle_weights": sixes,
            "false_K3n_repeat_row_control": false_repeat_row,
            "false_single_exceptional_column_control": false_one_exceptional_column,
            "K44_square_only_control": k44,
            "K44_hamilton_weights": hvalues,
            "final_arithmetic_grid_cases": positive}


def main():
    report = {"status": "PASS", "K33_bounded_crosscheck": square_forms(),
              "K44_scale_free_finite_lemma": hamilton_two_level(),
              "controls": controls(),
              "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    out = Path(__file__).with_name("square_lifting_verification.json")
    out.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"status": report["status"],
                      "K33_bounded_crosscheck": report["K33_bounded_crosscheck"],
                      "K44_scale_free_finite_lemma": {
                          k: report["K44_scale_free_finite_lemma"][k]
                          for k in ("hamilton_cycles", "affine_rank", "sign_assignments", "accepted")},
                      "controls": report["controls"], "report": str(out)}, indent=2))


if __name__ == "__main__":
    main()
