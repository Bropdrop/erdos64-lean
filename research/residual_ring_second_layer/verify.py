"""Exact necessary local quotient tests and square corridor spectra."""
from itertools import combinations, permutations, product, combinations_with_replacement


def count_groups(ell, s, t, root):
    # Vertex 0 = ring root, A = first layer, R = second layer.
    # Deliberately omit R-R edges and edges leaving root or R.
    n = 1+s+t
    A, R = range(1,1+s), range(1+s,n)
    pairs = list(combinations(A,2))+list(product(A,R))
    feasible = tested = 0
    for links in product((1,2), repeat=s):
        if sum(links)!=ell: continue
        for weights in product(range(3), repeat=len(pairs)):
            w = {(0,a):v for a,v in zip(A,links)}
            w.update({p:v for p,v in zip(pairs,weights) if v})
            deg = [sum(v for p,v in w.items() if i in p) for i in range(n)]
            if any(deg[i]!=5 for i in A) or any(not 1<=deg[i]<=5 for i in R): continue
            tested += 1
            double = {i for p,v in w.items() if v==2 for i in p}
            def adj(i,j): return tuple(sorted((i,j))) in w
            triangles = [p for p in combinations(range(n),3) if all(adj(i,j) for i,j in combinations(p,2))]
            squares = []
            for p in combinations(range(n),4):
                for q in permutations(p[1:]):
                    if q[0]>q[-1]: continue
                    c = (p[0],)+q
                    if all(adj(c[i],c[(i+1)%4]) for i in range(4)): squares.append(c)
            for bits in product(range(2),repeat=n-1):
                typ = (root,)+bits # 1 = theta, 0 = pentagon
                if any(v==2 and not any(typ[i] for i in p) for p,v in w.items()): continue
                if any(sum(typ[i] for i in p)>1 for p in triangles): continue
                if any(sum(typ[i] for i in p)!=1 or any(typ[i] and i in double for i in p) for p in squares): continue
                if any(typ[i] and sum(i in p for p in squares)>2 for i in range(n)): continue
                feasible += 1
    return tested, feasible


S = dict(A=(3,4,6,7),B=(2,5,6),C=(3,5,6),D=(4,5,7),E=(2,5),F=(3,4))


def paths(edges,a,b):
    g = {}
    for u,v in edges:
        g.setdefault(u,set()).add(v); g.setdefault(v,set()).add(u)
    out = set()
    def dfs(v,used,d):
        if v==b: out.add(d+1); return
        for w in g[v]-used: dfs(w,used|{w},d+1)
    dfs(a,{a},0)
    return tuple(sorted(out))


def turns(edges,ports):
    return {tuple(sorted((a,b))):next(t for t,z in S.items() if z==paths(edges,a,b)) for a,b in combinations(ports,2)}


def hit(word):
    z = {0}
    for t in word: z = {a+b for a in z for b in S[t]}
    return any(x>=4 and x&(x-1)==0 for x in z)


def square_profiles():
    T = turns([('u','a'),('a','v'),('u','b'),('b','c'),('c','v'),('u','d'),('d','e'),('e','v')],'abcde')
    P = turns([(i,(i+1)%5) for i in range(5)],range(5))
    def turn(i,a,b): return (T if i==0 else P)[tuple(sorted((a,b)))]
    failures = {}
    checked = 0
    # Ordered C-pair bd represents all orientations under theta automorphisms.
    for i,j in combinations(range(4),2):
        for a,b in product('ace' if i==0 else (2,3,4),(2,3,4)):
            L = turn(i,'d' if i==0 else 1,a)+turn(j,0,b)+'E'*(j-i-1)
            R = turn(i,'b' if i==0 else 0,a)+turn(j,1,b)+('' if i==0 else 'C')+'E'*(4-j+i-1-(i!=0))
            for ts in combinations_with_replacement(S,3):
                checked += 1
                word = ''.join(ts)
                if not(hit(L+word) or hit(R+word)):
                    failures.setdefault((i,j,a,b),set()).add(word)
    assert {(i,j) for i,j,a,b in failures}=={(0,2),(1,3)}
    assert {b for i,j,a,b in failures if (i,j)==(0,2)}=={3}
    assert failures[1,3,4,2]=={'DFF'}
    print('Square corridor profiles',checked,'failures',sum(map(len,failures.values())))


def main():
    # Necessary lower bounds on |R|, not realizability claims.
    rows = [(2,1,0,2),(2,2,0,2),(3,2,0,2),(3,2,1,3),(3,3,0,4),(3,3,1,4)]
    total = 0
    for ell,s,root,lb in rows:
        for t in range(lb):
            tested, feasible = count_groups(ell,s,t,root)
            total += tested
            assert feasible==0,(ell,s,root,t,feasible)
        print('Group',ell,s,root,'second layer >=',lb)
    # Nonvacuity checks: relax to the threshold in two cases.
    assert count_groups(3,2,2,0)[1]==8
    assert count_groups(3,2,3,1)[1]>0
    print('Degree-feasible weight patterns checked below thresholds:',total)
    square_profiles()
    print('PASS')


if __name__=='__main__': main()
