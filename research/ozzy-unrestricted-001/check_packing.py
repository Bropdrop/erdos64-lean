"""All labelled reduced return choices on 3..6 positions, Python 3.10+."""
from itertools import combinations, permutations
from collections import Counter


def check(n):
    vertices = tuple(range(n))
    bit = {e: 1 << i for i,e in enumerate(combinations(vertices, 2))}
    bit.update({(v,u): b for (u,v),b in list(bit.items())})
    full = (1 << (n*(n-1)//2)) - 1

    def cycles(k):
        for subset in combinations(vertices, k):
            for order in permutations(subset[1:]):
                if order[0] < order[-1]:
                    walk = (subset[0],) + order + (subset[0],)
                    yield sum(bit[e] for e in zip(walk, walk[1:]))

    squares = list(cycles(4))
    odd = [c for k in range(3,n+1,2) for c in cycles(k)]

    # Verify D(n) independently using all labelled graphs on each order.
    # Below order 7 only squares can be dyadic cycles.
    inc = [sum(bit[u,v] for v in vertices if u != v) for u in vertices]
    for mask in range(full+1):
        if not any(c & mask == c for c in squares):
            assert sum(max(0,3-(i & mask).bit_count()) for i in inc) >= 3

    counts = Counter()
    best, best_tri, best_gap = 0,0,0

    def enumerate_choices(start, blocks, union):
        nonlocal best,best_tri,best_gap
        # A square using two edges of one block cannot lift automatically.
        # For every other square record which singleton offers complete it.
        bad = [c & ~union for c in squares
               if all((c & b).bit_count() <= 1 for b in blocks)]
        rest = full ^ union
        singles = rest
        while True:
            counts['tried'] += 1
            if not any(b & singles == b for b in bad):
                counts['accepted'] += 1
                score = singles.bit_count() + 2*len(blocks)
                tri = score - sum(b.bit_count() > 3 for b in blocks)
                best = max(best,score)
                best_tri = max(best_tri,tri)
                if singles != rest:
                    best_gap = max(best_gap,score)
            if not singles:
                break
            singles = (singles-1) & rest
        for i in range(start,len(odd)):
            if not odd[i] & union:
                enumerate_choices(i+1, blocks+[odd[i]], union|odd[i])

    enumerate_choices(0,[],0)
    assert best <= 2*n-3 and best_gap <= 2*n-4
    if n >= 5:
        assert best <= 2*n-4
    print(n,counts['tried'],counts['accepted'],best,best_tri,best_gap)


def sharp_control():
    # Triangle of offered pairs 01,12,20 from a single star centre, and
    # independent subdivided edges 03,13,23 through three different centres.
    # X = 0..3. Interior vertices 4..7 each give a separate region.
    neighbors = [{0,1,2},{0,3},{1,3},{2,3}]
    adj = [set() for _ in range(8)]
    for i,ns in enumerate(neighbors,4):
        for v in ns:
            adj[v].add(i)
            adj[i].add(v)
    lengths = set()

    def extend(path):
        for v in adj[path[-1]]:
            if v == path[0] and len(path) >= 3:
                lengths.add(len(path))
            if v not in path:
                extend(path+[v])

    for v in range(8):
        extend([v])
    assert lengths == {6}
    assert sum(len(ns)-1 for ns in neighbors) == 5
    print('sharp control t=4, score=5, cycle lengths', sorted(lengths))


if __name__ == '__main__':
    sharp_control()
    print('t tried accepted max max_triangle max_missing')
    for n in range(3,7):
        check(n)
