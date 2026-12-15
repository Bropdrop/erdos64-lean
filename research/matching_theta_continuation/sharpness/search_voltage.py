"""Search cyclic covers of a complete bipartite base for high-girth controls.

Exploration only; final graph certificates are checked separately.
"""
from itertools import product
from math import gcd
from functools import reduce
from random import Random
from pathlib import Path
import json
import sys


def constraints(rows=3, cols=5, maximum=10):
    rank = (rows - 1) * (cols - 1)
    adj = [[] for _ in range(rows + cols)]
    for i in range(rows):
        for j in range(cols):
            k = (i - 1) * (cols - 1) + j - 1 if i and j else None
            adj[i].append((rows + j, k, 1))
            adj[rows + j].append((i, k, -1))
    counts = {}
    all_rows = set()
    for length in range(4, maximum + 1, 2):
        result = set()
        raw_walks = 0
        for start in range(rows):
            def walk(v, previous, first, depth, coefficients):
                nonlocal raw_walks
                if depth == length:
                    if v == start and previous != first:
                        raw_walks += 1
                        common = reduce(gcd, map(abs, coefficients))
                        assert common, (length, coefficients)
                        vec = tuple(x // common for x in coefficients)
                        if next(x for x in vec if x) < 0:
                            vec = tuple(-x for x in vec)
                        result.add(vec)
                    return
                for w, k, sign in adj[v]:
                    if w == previous:
                        continue
                    following = coefficients if k is None else tuple(
                        x + (sign if t == k else 0) for t, x in enumerate(coefficients))
                    walk(w, v, w if depth == 0 else first, depth + 1, following)
            walk(start, None, None, 0, (0,) * rank)
        counts[length] = {"closed_cyclic_nonbacktracking_walks": raw_walks,
                          "distinct_primitive_constraints": len(result)}
        all_rows.update(result)
    return sorted(all_rows), counts


def is_prime(p):
    return p >= 2 and all(p % q for q in range(2, int(p ** .5) + 1))


def search(rows, cols, maximum, primes, seed=15641, attempts=20000):
    forms, counts = constraints(rows, cols, maximum)
    print("forms",len(forms),"counts",counts,flush=True)
    rng = Random(seed)
    # Fix the final voltage by excluding the values forced by each form.
    independent = [v[:-1] for v in forms if not v[-1]]
    dependent = [(v[:-1], v[-1]) for v in forms if v[-1]]
    rank = (rows - 1) * (cols - 1)
    for p in primes:
        assert is_prime(p) and p > maximum
        dep = [(v, pow(c % p, -1, p)) for v, c in dependent]
        for trial in range(attempts):
            prefix = [rng.randrange(p) for _ in range(rank - 1)]
            if any(sum(a * b for a, b in zip(v, prefix)) % p == 0 for v in independent):
                continue
            forbidden = {(-sum(a * b for a, b in zip(v, prefix)) * inverse) % p
                         for v, inverse in dep}
            if len(forbidden) == p:
                continue
            last = next(i for i in range(p) if i not in forbidden)
            voltage = prefix + [last]
            assert all(sum(a * b for a, b in zip(v, voltage)) % p for v in forms)
            matrix = [[0] * cols for _ in range(rows)]
            for i in range(1, rows):
                for j in range(1, cols):
                    matrix[i][j] = voltage[(i - 1) * (cols - 1) + j - 1]
            result = {"rows": rows,"cols": cols,"maximum_forbidden_macro_length": maximum,
                      "prime": p,"matrix": matrix,"seed": seed,"trial": trial,
                      "constraint_count": len(forms),"closed_walk_counts": counts}
            file = Path(__file__).with_name(f"voltage_{rows}_{cols}_girth{maximum+2}.json")
            file.write_text(json.dumps(result,indent=2)+"\n")
            print(json.dumps(result,indent=2),flush=True)
            return result
        print("no result at",p,"after",attempts,"trials",flush=True)
    return None


if __name__ == "__main__":
    search(3,5,10,[211,251,307,401,503,701,1009],attempts=3000)
