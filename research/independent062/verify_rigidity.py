"""Packet 062: independent arithmetic and graph-level checks (stdlib only)."""
from itertools import combinations, product
from math import comb

# Counts p,q,s,t,h: C5/d1, C5/d2, C7/d1, C7/d2, C7/d3.
TYPES = ((5, 1), (5, 2), (7, 1), (7, 2), (7, 3))

def classify(p, q, s, t, h):
    r = p + q + s + t + h
    assert r >= 16 and r & (r - 1) == 0
    if q == t == h == 0:
        return True
    u, v, w = q + h, p + t, s
    D = 2*p + q + 2*s + t
    if u >= 4 or (v >= 4 and w >= 2):
        return True
    if w <= 1:
        return any((i + 5*j - D) % 3 == 0
                   for i in range(u+1) for j in range(w+1))
    assert v <= 3
    return any((i + 3*j - D) % 5 == 0
               for i in range(u+1) for j in range(v+1))

def compositions(r):
    for a,b,c,d in combinations(range(r+4),4):
        yield a,b-a-1,c-b-1,d-c-1,r+3-d

def bitset_lift(counts):
    # Independent oracle: directly convolve the two arc lengths + one link.
    bits = 1
    for (n,d), count in zip(TYPES,counts):
        for _ in range(count):
            bits = (bits << (1+d)) | (bits << (1+n-d))
    r = sum(counts)
    return bool(bits & ((1 << (2*r)) | (1 << (4*r))))

def check_counts():
    total = 0
    for r in (4,8,16,32,64):
        checked = bad = 0
        for counts in compositions(r):
            p,q,s,t,h = counts
            direct = bitset_lift(counts)
            if r >= 16:
                assert direct == classify(*counts), (r,counts)
            if not direct:
                bad += 1
                assert p+t >= r-1 or s >= r-3, (r,counts)
            checked += 1
        assert checked == comb(r+4,4)
        total += checked
        print(f'r={r}: {checked} compositions; {bad} without a direct dyadic lift')
    print(f'total: {total} compositions')

def check_contact_sets():
    cases = universal = 0
    for n,d in ((5,1),(7,1),(7,2)):
        for labels in product(range(3), repeat=n):
            # 0 unused, 1 incoming bundle, 2 outgoing bundle
            A = [i for i,x in enumerate(labels) if x == 1]
            B = [i for i,x in enumerate(labels) if x == 2]
            if not A or not B:
                continue
            cases += 1
            if all(min((a-b)%n,(b-a)%n) == d for a in A for b in B):
                universal += 1
                assert min(len(A),len(B)) == 1 and max(len(A),len(B)) <= 2
    print(f'{cases} disjoint nonempty contact-set pairs; {universal} universal')

def graph_control(counts, expected):
    types = [typ for typ,c in zip(TYPES,counts) for _ in range(c)]
    r = len(types)
    edges = set()
    def edge(a,b): return tuple(sorted((a,b)))
    for i,(n,d) in enumerate(types):
        for j in range(n):
            edges.add(edge((i,j),(i,(j+1)%n)))
        edges.add(edge((i,d),((i+1)%r,0)))
    spectrum = set()
    for bits in product((0,1),repeat=r):
        path = []
        for i,((n,d),b) in enumerate(zip(types,bits)):
            arc = range(d+1) if b == 0 else [0,*range(n-1,d-1,-1)]
            path.extend((i,j) for j in arc)
        assert len(path) == len(set(path))
        assert all(edge(a,b) in edges for a,b in zip(path,path[1:]+path[:1]))
        spectrum.add(len(path))
    hits = spectrum & {2*r,4*r}
    assert hits == set(expected), (counts,hits)
    print(f'graph {counts}: {len(edges)} edges, {2**r} simple lifts, dyadic={sorted(hits)}')

if __name__ == '__main__':
    check_counts()
    check_contact_sets()
    graph_control((15,0,0,1,0), ())       # 3-dominant modular failure
    graph_control((0,0,15,1,0), ())       # 5-dominant modular failure
    graph_control((7,0,8,1,0), (64,))     # mixed, no unit switches
    graph_control((16,0,0,0,0), (32,))   # all-short exception
