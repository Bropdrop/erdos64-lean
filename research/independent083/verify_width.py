"""Packet 083: finite width-three window certificate, Python 3.10+."""
from itertools import combinations, combinations_with_replacement
from functools import lru_cache
from collections import Counter

@lru_cache(None)
def extensions(inc):
    result=[]
    for mask in range(7): # all internal edge subsets except triangle
        edges=tuple(e for i,e in enumerate(combinations(range(3),2)) if mask>>i&1)
        out=tuple(3-inc[i]-sum(i in e for e in edges) for i in range(3))
        if min(out)<0 or sum(out)<3: continue
        if sum(out)==3 and out!=(1,1,1): continue
        # New vertices may be independently relabeled, so sort columns.
        for cols in combinations_with_replacement(range(1,8),3):
            if tuple(sum(c>>i&1 for c in cols) for i in range(3))!=out: continue
            cross=tuple((i,j) for i in range(3) for j,c in enumerate(cols) if c>>i&1)
            result.append((edges,cross,tuple(c.bit_count() for c in cols)))
    return tuple(result)

def bad(g,roots,targets):
    for a in roots:
        stack=[(a,1<<a,0)]
        while stack:
            v,used,d=stack.pop()
            if d+1 in targets and a in g[v]: return True
            if d+1==max(targets): continue
            for w in g[v]:
                if not used>>w&1: stack.append((w,used|1<<w,d+1))
    return False

def spectrum(g):
    # Separate unrestricted DFS; least vertex is the root of each cycle.
    found=set()
    for a in range(len(g)):
        stack=[(a,1<<a,0)]
        while stack:
            v,used,d=stack.pop()
            if d>=2 and a in g[v]: found.add(d+1)
            for w in g[v]:
                if w>a and not used>>w&1: stack.append((w,used|1<<w,d+1))
    return found

def certificate(targets):
    counts=Counter(); witnesses=[]
    def search(g,inc,n):
        counts[n]+=1
        if n==8:
            witnesses.append(g); return
        k=len(g)-3
        for E,F,ninc in extensions(inc):
            h=[set(x) for x in g]+[set() for _ in range(3)]
            for a,b in [(k+a,k+b) for a,b in E]+[(k+a,k+3+b) for a,b in F]:
                h[a].add(b); h[b].add(a)
            if bad(h,range(k,k+6),targets): continue
            search(h,ninc,n+1)
    # Boundary incoming degrees: all >=1, sum <=6 by outgoing cut >=3.
    for inc in combinations_with_replacement((1,2,3),3):
        if sum(inc)<=6: search([set() for _ in range(3)],inc,1)
    return tuple(counts[n] for n in range(1,9)),witnesses

RADII = {
'00000': (10,8,11,13,8,8,7,6,7,7,6,7,7,6,7,7,6,7,7,6,7,8,7,6,6,7),
'00001': (8,12,6,14,14,11,5,7,6,7,7,6,7,6,5,8,7,6,7,9,5,8,5,6),
'00010': (7,12,6,14,14,11,5,7,6,7,7,6,7,6,5,8,7,6,7,9,5,8,5,6),
'00011': (39,8,12,6,14,14,8,8,7,6,7,6,5,8,7,6,7,9,5,8,5,6),
'00100': (11,12,10,10,12,7,6,7,7,6,7,7,6,7,7,6,7,7,6,7,8,7,6,6,7),
'01000': (7,11,7,11,13,8,8,7,6,7,7,6,7,7,6,7,7,6,7,7,6,7,8,6,6),
'01001': (5,8,12,6,14,14,11,5,7,6,7,7,6,7,6,5,8,6,6,7,10,8,5),
'01010': (5,7,12,6,14,14,11,5,7,6,7,7,6,7,6,5,8,7,6,7,9,8,5),
'01011': (5,39,8,12,6,14,14,11,5,7,6,7,6,5,8,7,6,7,9,8,5),
'01100': (7,9,12,10,10,14,7,6,7,7,6,7,7,6,7,7,6,7,7,6,7,8,6,6),
'10000': (8,10,8,12,12,11,5,7,6,7,7,6,7,7,6,7,8,7,7,6,7,6,9,5,8),
}
# The radii and pair/triple lower bounds are inherited from 081/082.
# This checks arithmetic, not the preceding metric certificate.
def lower(c,r,new):
    if c==1:
        if new: return 11+3*(r-4)+(r-4)//8
        if r==4: return 11
        n=r-5
        return 14+2*n+min(max(4*g,n-2*g-2,0) for g in range(n+1))
    if c==2: return 8+2*(r-4)+(r-4)//4
    assert c==3
    return 33+(r-4)+(r-4)//3

def arithmetic():
    old=[];new=[]
    for key,radii in RADII.items():
        sizes=[c for f,c in zip(key,(2,2,2,3,3)) if f=='1']
        sizes += [1]*(26-sum(sizes))
        assert len(sizes)==len(radii)
        a,b=(46+sum(lower(c,r,k) for c,r in zip(sizes,radii)) for k in (False,True))
        old.append(a);new.append(b);print(key,a,b)
    assert tuple(old)==(549,546,545,571,536,527,527,525,553,515,541)
    print('minimum',min(new),'even',2*((min(new)+1)//2))

if __name__=='__main__':
    small,W=certificate({3,4,8})
    large,Z=certificate({3,4,8,16})
    print('prefix counts C3/C4/C8:',small)
    print('prefix counts C3/C4/C8/C16:',large)
    assert small==(6,16,33,51,54,52,52,52)
    assert large==(6,16,33,51,54,40,8,0)
    assert len(W)==52 and not Z
    for g in W:
        C=spectrum(g)
        assert not C&{3,4,8} and 16 in C
    print('independent unrestricted DFS: all 52 eight-layer prefixes have C16')
    print('example edges:',[(a,b) for a,row in enumerate(W[0]) for b in sorted(row) if a<b])
    arithmetic()
