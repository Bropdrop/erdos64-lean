"""Independent enumeration, mixed matching test and physical cover controls."""
from ast import literal_eval
from collections import Counter
from hashlib import sha256
from itertools import combinations, pairwise
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable assertions")

here = Path(__file__).resolve().parent
raw = (here.parent.parent / "boundary042/tree/control.txt").read_bytes()
assert sha256(raw).hexdigest() == "c88d24318ee4ddc7985201c38e13461fe0009839e74805fdcfb3794c05f3b206"
g = [set() for _ in range(106)]
for row in raw.splitlines():
    u, a, b, c, m = map(int, row.split())
    for v, y in zip((a,b,c), (1,2,4)):
        if m & y:
            g[u].add(v)
            g[v].add(u)
g[0].add(24)
g[24].add(0)
assert all(len(row) == 3 for row in g)
source = (here / "Overlap.lean").read_text().split("def paths : ", 1)[1]
arms = [tuple(p) for p in literal_eval(source.split(":= ", 1)[1].split("\n\n", 1)[0])]

# Enumerate the entire set of simple length-16 arms from 0 to 2.
groups = {v: [] for v in g[0]}
def extend(p):
    if p[-1] == 2:
        if len(p) == 17:
            groups[p[1]].append(p)
    elif len(p) < 17:
        for v in sorted(g[p[-1]].difference(p)):
            extend((*p, v))


def compatible(p, q):
    for x in set(p[1:-1]).intersection(q[1:-1]):
        i = p.index(x)
        if p[:i+1] != q[:i+1] and p[i:] != q[i:]:
            return False
    return True


extend((0,))
assert {u: len(a) for u,a in groups.items()} == {24:24, 97:90, 99:85}
mask = {p: sum(1 << x for x in p[1:-1]) for ps in groups.values() for p in ps}
assert len(arms) == len(set(arms)) == 4 and all(p in mask for p in arms)
assert all(not mask[p] & mask[q] for p in arms[:2] for q in arms if p != q)
assert compatible(*arms[2:])
triples = sum(1 for p in groups[24] for q in groups[97] if not mask[p] & mask[q]
              for r in groups[99] if not mask[r] & (mask[p] | mask[q]))
assert triples == 10980
pairs = Counter()
for u, paths in sorted(groups.items()):
    v, w = sorted(set(groups) - {u})
    for p,q in combinations(paths, 2):
        if compatible(p,q):
            used = mask[p] | mask[q]
            pairs[u] += sum(1 for r in groups[v] if not mask[r] & used
                            for s in groups[w] if not mask[s] & (used | mask[r]))
assert pairs == {24:1464, 97:0, 99:6480}
print("0 to 2, length 16: 199 arms,", triples, "triples,", sum(pairs.values()),
      "unordered compatible pairs changing just one arm", dict(pairs))


def inverse(p):
    assert sorted(p) == list(range(len(p)))
    inv = [None] * len(p)
    for i,j in enumerate(p):
        inv[j] = i
    return tuple(inv)


def parts(p, q):
    inv = inverse(p)
    unused = set(range(len(p)))
    while unused:
        x = min(unused)
        orbit = set()
        while x in unused:
            unused.remove(x)
            orbit.add(x)
            x = inv[q[x]]
        assert x == min(orbit)
        yield orbit


def matching(S, R, c, d):
    # Augment along the two available labeled edges from each source.
    mate = {}
    def augment(x, seen):
        for t,p in ((2,c), (3,d)):
            y = p[x]
            if y in R and y not in seen:
                seen.add(y)
                if y not in mate or augment(mate[y][0], seen):
                    mate[y] = (x,t)
                    return True
        return False
    if all(augment(x,set()) for x in sorted(S)):
        assert set(mate) == R
        return dict(mate.values())
    return None


def check(f, cap=39):
    a,b,c,d = f
    blocks = list(parts(a,b))
    tested, hits = 0, []
    for n in range(1,len(blocks)+1):
        for chosen in combinations(blocks,n):
            S = set.union(*chosen)
            if len(S) > cap:
                continue
            R = {a[x] for x in S}
            assert R == {b[x] for x in S}
            match = matching(S,R,c,d)
            tested += 1
            if match is not None:
                assert set(match) == S and {f[match[x]][x] for x in S} == R
                hits.append(match)
    print("tested",tested,"unions, hits by size",dict(Counter(map(len,hits))))
    return tested,hits


def first_cycle(f, allowed, lengths):
    # Suppress 16-edge paths. C and D have the same color and cannot
    # be consecutive even across the closing tip. Left/right tips differ.
    inv = tuple(map(inverse, f))
    def walk(tips, word):
        maps = f if len(word) % 2 == 0 else inv
        for e in allowed:
            if word and min(e,2) == min(word[-1],2):
                continue
            y = maps[e][tips[-1]]
            n = len(word)+1
            if n % 2 == 0 and y == tips[0]:
                if n in lengths and min(e,2) != min(word[0],2):
                    return tips,word+[e]
            elif n < max(lengths) and y not in tips[n%2::2]:
                res = walk(tips+[y],word+[e])
                if res:
                    return res
        return None
    for s in range(len(f[0])):
        res = walk([s],[])
        if res:
            return res
    return None


degree = 65
sheets = range(degree)
A,B,C,D = f = tuple(tuple(p(x) % degree for x in sheets) for p in (
    lambda x: x, lambda x: x+5, lambda x: x+1, lambda x: x-1+5*(5+(x%5 == 4))))
assert any(C[D[x]] != D[C[x]] for x in sheets)
spectra = [sorted(map(len,parts(p,q))) for p,q in combinations(f,2)]
assert spectra == [[13]*5]+[[65]]*5
print("pair orbit lengths AB AC AD BC BD CD",spectra)
# AC and AD alone are connected. CD is one circuit so a complete
# third matching has to be all C or all D.
assert not first_cycle(f, range(4), (4,8))
tested,hits = check(f)
assert tested == 25 and len(hits) == 5
assert {frozenset(x % 5 for x in hit) for hit in hits} == {
    frozenset((r,(r+1)%5)) for r in range(5)}
assert all(set(hit.values()) == {2,3} and len(hit) == 26 for hit in hits)
assert check((A,B,C,tuple((x+6)%degree for x in sheets))) == (25,[])
chosen = next(h for h in hits if set(h) == {x for x in sheets if x%5 in (0,1)})
assert all(chosen[x] == 2+x%5 for x in chosen)

# Construct all physical edges from the four directed base-edge labels.
# Read the 260 lifts back from adjacency without using the expected labels.
special = dict(zip(((0,97), (0,99), (24,34), (24,29)), f))
physical = [set() for _ in range(len(g)*degree)]
for u,row in enumerate(g):
    for v in row:
        if u < v:
            for x,y in enumerate(special.get((u,v), A)):
                i,j = degree*u+x,degree*v+y
                physical[i].add(j)
                physical[j].add(i)
assert len(physical) == 6890 and all(len(row) == 3 for row in physical)
assert all({j//degree for j in row} == g[i//degree] for i,row in enumerate(physical))
lifts = {}
for e,arm in enumerate(arms):
    for x in sheets:
        p = [x]
        for v in arm[1:]:
            y, = (j for j in physical[p[-1]] if j//degree == v)
            p.append(y)
        assert len(set(p)) == 17 and p[-1] == 2*degree+f[e][x]
        lifts[e,x] = p
inner = [v for x in chosen for e in (0,1,chosen[x]) for v in lifts[e,x][1:-1]]
assert len(inner) == len(set(inner)) == 1170
assert not any(v//degree in (0,2) for v in inner)


def expand(tips, word, selection=None):
    n = len(tips)
    assert n % 2 == 0 and len(word) == n
    assert len({(i%2,x) for i,x in enumerate(tips)}) == n
    walk = []
    for i,e in enumerate(word):
        x = tips[i if i%2 == 0 else (i+1)%n]
        if selection is not None:
            assert x in selection and e in (0,1,selection[x])
        p = lifts[e,x][::1 if i%2 == 0 else -1]
        assert p[0] == tips[i]+(i%2)*2*degree
        assert p[-1] == tips[(i+1)%n]+(1-i%2)*2*degree
        walk.extend(p[:-1])
    assert len(walk) == 16*n
    assert all(v in physical[u] for u,v in pairwise(walk + walk[:1]))
    return walk


for extra in (2,3):
    result = first_cycle(f,(0,1,extra),(16,))
    assert result
    ordinary = expand(*result)
    assert len(set(ordinary)) == 256
print("ordinary compressions connected, each also has a simple 16-cycle")
cycle = expand([0,0,60,60,55,55,50,50,45,45,40,41,41,46,46,5],
               [0,1,0,1,0,1,0,1,0,1,2,0,1,0,3,1], chosen)
assert len(set(cycle)) == 256
assert (here / "witness256.txt").read_text() == " ".join(map(str,cycle))+"\n"
bad = expand([0,0,60,60,59,23,23,24],[0,1,0,2,3,0,2,3])
assert len(set(bad)) < 128
print("mixed matching 52 tips, 1170 distinct interiors, 256-cycle verified")
print("rejected 8-tip walk, 128 physical steps,",len(set(bad)),"distinct vertices")
