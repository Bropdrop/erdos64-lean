"""Independent exact K4,4 Hamilton two-level certificate.

No import from the construction agent's verifier. Enumerates all eight-edge
subsets of K4,4, recognizes connected 2-factors, and then exhausts signs in
an independently chosen full-rank gauge basis. No weight bound is imposed.
"""

from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import hashlib
import json


def hamiltons():
    answer = []
    for edges in combinations(range(16), 8):
        adj = [set() for _ in range(8)]
        for e in edges:
            i, j = divmod(e, 4)
            adj[i].add(4 + j)
            adj[4 + j].add(i)
        if any(len(ns) != 2 for ns in adj):
            continue
        seen = {0}
        todo = [0]
        while todo:
            u = todo.pop()
            for v in adj[u] - seen:
                seen.add(v)
                todo.append(v)
        if len(seen) == 8:
            answer.append(sum(1 << e for e in edges))
    return answer


def select_basis(rows):
    pivots = {}
    basis = []
    indices = []
    for n, row in enumerate(rows):
        work = list(map(F, row))
        for i in sorted(pivots):
            coefficient = work[i]
            if coefficient:
                work = [a - coefficient * b for a, b in zip(work, pivots[i])]
        pivot = next((i for i, x in enumerate(work) if x), None)
        if pivot is not None:
            coefficient = work[pivot]
            pivots[pivot] = [x / coefficient for x in work]
            basis.append(row)
            indices.append(n)
    return basis, indices


def inverse(matrix):
    n = len(matrix)
    work = [[F(x) for x in row] + [F(i == j) for j in range(n)]
            for i, row in enumerate(matrix)]
    determinant = F(1)
    for i in range(n):
        k = next(k for k in range(i, n) if work[k][i])
        if k != i:
            work[k], work[i] = work[i], work[k]
            determinant = -determinant
        pivot = work[i][i]
        determinant *= pivot
        work[i] = [x / pivot for x in work[i]]
        for k in range(n):
            if k != i:
                coefficient = work[k][i]
                work[k] = [x - coefficient * y for x, y in zip(work[k], work[i])]
    assert all(work[i][j] == (i == j) for i in range(n) for j in range(n))
    return [r[n:] for r in work], determinant


def main():
    cycles = hamiltons()
    assert len(cycles) == len(set(cycles)) == 72
    assert all(h ^ 65535 in cycles for h in cycles)
    rows = [[2 * ((h >> (4 * i + j)) & 1) - 1
             for i in range(3) for j in range(3)] for h in cycles]
    basis, indices = select_basis(rows)
    assert len(basis) == 9
    inv, determinant = inverse(basis)
    solutions = set()
    for target in product((-1, 1), repeat=9):
        z = tuple(sum(a * b for a, b in zip(row, target)) for row in inv)
        values = [sum(a * b for a, b in zip(row, z)) for row in rows]
        if all(x == 1 or x == -1 for x in values):
            solutions.add(z)
    generators = []
    for i in range(9):
        generators.append(tuple(F(i == j) for j in range(9)))
    for i in range(3):
        generators.append(tuple(F(j // 3 == i) for j in range(9)))
        generators.append(tuple(F(j % 3 == i) for j in range(9)))
    generators.append((F(1),) * 9)
    expected = {tuple(sign * x for x in g) for g in generators for sign in (-1, 1)}
    assert len(expected) == 32
    assert solutions == expected
    # Independent comparison with the other agent's saved result; no code import.
    source = Path(__file__).with_name("square_lifting_verification.json")
    receipt = json.loads(source.read_text())["K44_scale_free_finite_lemma"]
    assert solutions == {tuple(map(F, p)) for p in receipt["accepted_normalized_gauges"]}
    result = {
        "status": "PASS",
        "scope": "Exact two-level Hamilton gauge classification; no bounded weight search",
        "eight_edge_subsets": 12870,
        "connected_two_factors": 72,
        "all_complements_connected": True,
        "exact_gauge_rank": 9,
        "independent_basis_indices": indices,
        "independent_basis": basis,
        "basis_determinant": str(determinant),
        "normalized_basis_signs_checked": 512,
        "accepted_gauges": 32,
        "accepted_forms": "plus/minus one unit, one row indicator, one column indicator, or the all-ones matrix",
        "construction_receipt_agrees": True,
        "construction_receipt_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "audit_script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    destination = Path(__file__).with_name("k44_independent_audit.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
