"""Classify local replacements for the double theta. Python 3.10+, stdlib."""
from collections import Counter, defaultdict
from itertools import combinations
from math import comb

A, B = 'rsqRSQ', 'pP'
ARMS = ('AwrB', 'AzsB', 'ApqB', 'CwRD', 'CzSD', 'CPQD')


def old_lengths():
    adj = defaultdict(set)
    for path in ARMS:
        for u, v in zip(path, path[1:]):
            adj[u].add(v)
            adj[v].add(u)
    data = defaultdict(set)
    for a in A+B:
        todo = [a]
        while todo:
            path = todo.pop()
            b = path[-1]
            if b in A+B and a != b:
                data[a+b].add(len(path)-1)
            todo.extend(path+v for v in adj[b] if v not in path)
    return data


OLD = old_lengths()


def min_pairs(n, m):
    # Convexity, m incidences at n vertices.
    d, r = divmod(m, n)
    return n*comb(d, 2)+r*d


def sizes(a, b, budget):
    for n in range(len(a), 15):
        for k in range(max(1, len(b)), 15-n):
            lo = max(3*n-len(a)-budget, 3*k-len(b)-budget)
            if lo <= n*k and min_pairs(n, lo) <= comb(k, 2) and min_pairs(k, lo) <= comb(n, 2):
                yield n, k


def scan(a, b, n, k, budget):
    # n columns (retained A ports first), k rows (retained B ports first).
    counts = Counter()
    degree = int.bit_count
    pool = []
    row_choices = {v:set() for v in b}
    for mask in range(1, 1 << n):
        if degree(mask)+budget < 2:
            continue
        near = [v for i,v in enumerate(a) if mask >> i & 1]
        if any(2 not in OLD[u+v] for u,v in combinations(near, 2)):
            continue
        pool.append(mask)
        for port in b:
            if all(1 in OLD[port+v] for v in near):
                row_choices[port].add(mask)
    compatible = {m:{u for u in pool if degree(m&u) <= 1 and m != u} for m in pool}
    demand = 3*n-len(a)-budget

    def visit(used, choices, left):
        j = len(used)
        if j == k:
            debt = sum(max(0, (2 if i < len(a) else 3)-sum(m >> i & 1 for m in used))
                       for i in range(n))
            if debt > left:
                return
            counts['budget'] += 1
            # Four cyclically ordered rows with four distinct overlaps.
            for i, j2, l, o in combinations(used, 4):
                for u,v,w in ((j2,l,o),(j2,o,l),(l,j2,o)):
                    if degree((i&u)|(u&v)|(v&w)|(w&i)) == 4:
                        return
            counts['no8'] += 1
            if 'q' in a and 'Q' in a:
                qs, Qs = 1 << a.index('q'), 1 << a.index('Q')
                if any(x&y for x in used if x&qs for y in used if y&Qs):
                    return
            counts['survivors'] += 1
            return
        if len(choices) < k-j:
            return
        if j >= len(b):
            top = sorted(map(degree, choices), reverse=True)[:k-j]
            if sum(map(degree, used)) + sum(top) < demand:
                return
        for i, m in enumerate(choices):
            if j < len(b):
                if m not in row_choices[b[j]] or any(x&m for x in used):
                    continue
                pay, tail = max(0, 2-degree(m)), choices
            else:
                pay, tail = max(0, 3-degree(m)), choices[i+1:]
            if pay <= left:
                visit(used+[m], [u for u in tail if u in compatible[m]], left-pay)

    visit([], pool, budget)
    return counts


def main():
    if not __debug__:
        raise RuntimeError('Run without -O')
    assert OLD['qQ'] == {6,8,10}
    assert 2 not in OLD['pP']
    print('omitted / before C8 test / after C8 test / after qQ test')
    for skip, expected in enumerate([(224,16,0), (472,0,0), (66,0,0)]):
        total = Counter()
        for omit in combinations(A+B, skip):
            a,b = [''.join(c for c in side if c not in omit) for side in (A,B)]
            for n,k in sizes(a,b,2-skip):
                total.update(scan(a,b,n,k,2-skip))
        report = total['budget'],total['no8'],total['survivors']
        print(skip,*report,flush=True)
        assert report == expected


if __name__ == '__main__':
    main()
