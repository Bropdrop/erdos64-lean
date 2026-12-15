#!/usr/bin/env python3
"""Finite independent checks for variable-scale classifications. Stdlib only."""
from itertools import combinations, permutations, product
from collections import Counter


def dyadic_ratio(value, length):
    if value % length:
        return False
    a = value // length
    return a > 0 and a & (a - 1) == 0


def k4():
    # Index triangles by their omitted vertex. Index each of the 3 opposite
    # edge pairs by one member incident to vertex 0. A square omits one pair.
    E = tuple(combinations(range(4), 2))
    pairs = (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)))
    cycles = [set(e for e in E if v not in e) for v in range(4)]
    squares = [set(E) - set(p) for p in pairs]
    count = Counter()
    for Q in product([4 << i for i in range(9)], repeat=3):
        if any(2 * q >= sum(Q) for q in Q):
            continue  # opposite pair has positive weight
        total = sum(Q) // 2
        Tvals = [3 << i for i in range(13) if (3 << i) < total]
        for T in product(Tvals, repeat=4):
            if sum(T) != 2 * total:
                continue
            count['sum_consistent'] += 1
            W = {}
            for i, pair in enumerate(pairs):
                for e in pair:
                    a, b = (v for v in range(4) if v not in e)
                    twice = T[a] + T[b] - Q[i]
                    if twice <= 0 or twice % 2:
                        break
                    W[e] = twice // 2
            if len(W) != 6:
                continue
            # Independently recompute all seven actual cycle lengths.
            assert [sum(W[e] for e in C) for C in cycles] == list(T)
            assert [sum(W[e] for e in C) for C in squares] == list(Q)
            m = min(W.values())
            assert dyadic_ratio(m, 1)
            if len(set(W.values())) == 1:
                count['uniform'] += 1
            else:
                count['exceptional'] += 1
                assert sorted(W.values()) == [m]*4 + [4*m,10*m]
                heavy = [e for e in W if W[e] > m]
                assert not set(heavy[0]) & set(heavy[1])
    return dict(count)


def k33():
    # Rectangle matrix R[i][j] is the actual sum of the four edges
    # outside row i and column j. Enumerate all positive power-of-two
    # rectangle profiles with min 4 and max 256, using the necessary
    # strict triangle inequalities in each row and column.
    P = [4 << i for i in range(7)]
    patterns = [(a,a,a) for a in P] + [tuple(a if i==j else b for i in range(3)) for a in P for b in P if a<b for j in range(3)]
    patterns_set = set(patterns)
    perms = list(permutations(range(3)))
    count = Counter()
    for R in product(patterns, repeat=3):
        if min(map(min, R)) != 4 or any(c not in patterns_set for c in zip(*R)):
            continue
        count['row_column_profiles'] += 1
        rs = list(map(sum,R)); cs = list(map(sum,zip(*R))); S = sum(rs)
        W = tuple(tuple(S//4-rs[i]//2-cs[j]//2+R[i][j] for j in range(3)) for i in range(3))
        if min(map(min,W)) <= 0:
            continue
        count['positive_weights'] += 1
        assert all(R[i][j] == sum(W[a][b] for a in range(3) for b in range(3) if a!=i and b!=j) for i in range(3) for j in range(3))
        # Every Hamiltonian cycle is the complement of a perfect matching.
        H = [sum(W[i][j] for i in range(3) for j in range(3) if j!=p[i]) for p in perms]
        if all(dyadic_ratio(h,6) for h in H):
            count['all_cycle_scaling'] += 1
            assert W == ((1,1,1),)*3
    return dict(count)

if __name__ == '__main__':
    print('K4:', k4())
    print('K3,3:', k33())
