"""Finite bases for residual-ring chord and short-corridor exclusion.
All graph routes counted in edges, with one outgoing link charged per block.
No dependencies outside the Python standard library.
"""
from itertools import combinations, combinations_with_replacement, product
from collections import Counter

T = dict(a=2,b=3,c=4,d=5,e=6)
TE = [(0,2),(2,1),(0,3),(3,4),(4,1),(0,5),(5,6),(6,1)]
PE = [(i,(i+1)%5) for i in range(5)]
S = dict(A={3,4,6,7}, B={2,5,6}, C={3,5,6}, D={4,5,7}, E={2,5}, F={3,4})

def routes(n, edges, a, b):
    g=[set() for _ in range(n)]
    for u,v in edges: g[u].add(v); g[v].add(u)
    out=set()
    def dfs(v,used,d):
        if v==b:
            out.add(d+1); return
        for w in g[v]-used: dfs(w,used|{w},d+1)
    dfs(a,{a},0)
    return out

def tp(a,b):
    return next(t for t,s in S.items() if s==routes(7,TE,T[a],T[b]))

def pp(a,b):
    return next(t for t,s in S.items() if s==routes(5,PE,a,b))

def add(types):
    z={0}
    for t in types: z={a+b for a in z for b in S[t]}
    return z

def hit(types):
    return any(x>=4 and x&(x-1)==0 for x in add(types))

def pairs(m):
    return [(p,q) for a,b in (['bd','ce'] if m%3==1 else ['be','cd']) for p,q in [(a,b),(b,a)]]

def arc_types(m,p,q,i,j,a,b):
    # p=theta incoming, q=theta outgoing; pentagon incoming=0,outgoing=1.
    f=tp(q,a) if i==0 else pp(1,a)
    r=tp(p,a) if i==0 else pp(0,a)
    left=[f,pp(0,b)]+['E']*(j-i-1)
    right=[r,pp(1,b)]+([tp(p,q)] if i else [])+['E']*(m-j+i-1-bool(i))
    return left,right

def main():
    assert all(tp('a',x)=='A' for x in 'bcde')
    assert {''.join((a,b)):tp(a,b) for a,b in combinations('bcde',2)} == dict(bc='B',bd='C',be='D',cd='D',ce='C',de='B')
    assert all(pp(a,b)==('E' if b-a in (1,4) else 'F') for a,b in combinations(range(5),2))
    # All-scale interval proof bases and exact persistent single hole.
    for t in 'ABCD':
        for n in range(1,6):
            z=add([t,'F']+['E']*n)
            holes=set(range(min(z),max(z)+1))-z
            assert holes==({min(z)+2} if t=='B' else set())
            assert hit([t,'F']+['E']*n)
    for t in 'CD':
        for n in range(0,6):
            z=add([t,'F','F']+['E']*n)
            assert z==set(range(min(z),max(z)+1))
            assert hit([t,'F','F']+['E']*n)==(n>=1)
    for n in range(1,5): assert hit(['F','F']+['E']*n)
    # Complete chord configurations, including sharp exception.
    for m in (4,8,16,32):
        count=0; fail=[]
        for p,q in pairs(m):
            for i,j in combinations(range(m),2):
                if j-i==1 or (i==0 and j==m-1): continue
                for a,b in product(sorted(set(T)-{p,q}) if i==0 else range(2,5),range(2,5)):
                    l,r=arc_types(m,p,q,i,j,a,b); count+=1
                    if not(hit(l) or hit(r)): fail.append((p,q,i,j,a,b))
        expected=[(p,q,1,m-1,2,4) for p,q in pairs(m)] if m%3==1 else []
        assert fail==expected,(m,fail,expected)
        print('chords',m,count,'exceptional',len(fail))
    # Complete short exterior paths. The internal turn types can be any
    # of A..F, unordered since the independent exact sum is commutative.
    for m in (4,8):
        for k in (1,2):
            count=0
            for p,q in pairs(m):
                for i,j in combinations(range(m),2):
                    for a,b,ts in product(sorted(set(T)-{p,q}) if i==0 else range(2,5),range(2,5),combinations_with_replacement(S,k)):
                        l,r=arc_types(m,p,q,i,j,a,b); count+=1
                        assert hit(l+list(ts)) or hit(r+list(ts)),(m,p,q,i,j,a,b,ts)
            print('corridor',m,'internal blocks',k,'profiles',count)
    # Port-count arithmetic: s0=3 (theta), ell0=3; e0<=2.
    # Other groups have ell=3, except endpoints of exceptional chord ell=2.
    for chord in (False,True):
        feasible=[]
        ell=(2,3,2) if chord else (3,3,3)
        for sizes in product(*(range((l+1)//2,l+1) for l in ell)):
            need=8
            for l,s in zip(ell,sizes):
                emax={1:0,2:2,3:5}[s]
                need+=max(0,5*s-l-2*emax)
            # b = 4 ring + 3 theta neighbors + sum sizes + far vertices.
            bmin=7+sum(sizes)+(need+4)//5
            feasible.append(bmin+(bmin%2))
        assert min(feasible)==(16 if chord else 18)
        print('square chord',chord,'even order lower bound',min(feasible))
    print('PASS')
if __name__=='__main__': main()
