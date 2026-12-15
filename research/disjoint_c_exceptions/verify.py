from itertools import combinations, product

A, B, C, D, E, F = ((3,4,6,7),(2,5,6),(3,5,6),(4,5,7),(2,5),(3,4))

def add(x,y):
    return {a+b for a in x for b in y}

def powers(s):
    return {x for x in s if x >= 4 and x & (x-1) == 0}

def turn(x,y):
    p = frozenset((x,y))
    if 'a' in p: return A
    if p in (frozenset('bc'),frozenset('de')): return B
    if p in (frozenset('bd'),frozenset('ce')): return C
    return D

# Independent path DFS in actual theta graph.
g = {v:set() for v in 'u v a b c d e'.split()}
for x,y in ('ua','av','ub','bc','cv','ud','de','ev'):
    g[x].add(y); g[y].add(x)
def paths(x,y,p):
    if x == y:
        yield p
    else:
        for z in g[x]-set(p):
            yield from paths(z,y,p+(z,))
for x,y in combinations('abcde',2):
    assert {len(p) for p in paths(x,y,(x,))} == set(turn(x,y))
# The B splice uses two actual vertex-disjoint paths across the two C pairs.
assert 'c' in g['b'] and 'e' in g['d']
assert not set('bc') & set('de')
for x,y in product('bd','ce'):
    z = next(k for k in 'ce' if k != y)
    assert {turn(x,y),turn(x,z)} == {B,D}

# Exact normalized C^k and two-switch spectra (bounded regression).
c = {0}
for k in range(201):
    if k >= 2:
        assert c == ({3*k+i for i in range(3*k+1)}-{3*k+1})
    bb = add(add(B,B),c)
    assert powers(bb)
    if k:
        assert powers(add(add(B,D),c))
        assert add(add(B,B),c) == set(range(4+3*k,13+6*k))-{5+3*k}
        assert add(add(B,D),c) == set(range(6+3*k,14+6*k))
    c = add(c,C)
# Every possible switch pattern at two shared vertices. The alternative
# path flips both endpoint turns. If mixed, use a long arc (>=3).
checks=0
for n in range(5,101):
    for l in range(1,n):
        for t1,t2 in product((B,D),repeat=2):
            choices = [(l,t1,t2),(n-l,D if t1==B else B,D if t2==B else B)]
            assert any(x==y==B or (x!=y and a>=3) for a,x,y in choices)
            checks+=1
# At a single shared vertex, choose the next dyadic power above the
# larger exceptional cycle's missing length. Check exact actual sums.
ms=[(4**j-1)//3 for j in range(2,6)]
for m,n in combinations(ms,2):
    for x,y in ((m,n),(m,m),(n,n)):
        r=x+y-2
        target=2*(3*max(x,y)+1)
        lo,hi=3*(x+y)-2,6*(x+y)-8
        assert lo+2 <= target <= hi and target & (target-1)==0
        # C^r exact by the induction in the proof; compute explicit
        # counts of 2- and 3-increments to exhibit the target.
        d=target-lo
        assert any((d-3*b)%2==0 and 0 <= (d-3*b)//2 <= r-b for b in range(min(r,d//3)+1))
# For a pentagon, any triple has a nonadjacent pair; F + each theta
# turn contains 8. At least four theta-facing contacts allow a corridor
# to different theta neighbours, even if any neighbour uses two ports.
adj=lambda i,j: (i-j)%5 in (1,4)
assert all(any(not adj(i,j) for i,j in combinations(p,2)) for p in combinations(range(5),3))
assert all(8 in add(F,s) for s in (A,B,C,D))
port_cases=0
for k in (4,5):
    for p in combinations(range(5),k):
        for labels in product(range(k),repeat=k):
            if max(labels.count(i) for i in labels)>2: continue
            assert any(adj(p[i],p[j]) and labels[i]!=labels[j] for i,j in combinations(range(k),2))
            port_cases+=1
print('10 local spectra; 201 arithmetic profiles;',checks,'switch cases;',port_cases,'pentagon contact cases; all passed')
