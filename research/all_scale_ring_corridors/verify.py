"""All-scale residual ring corridors, exact finite bases. Standard library.
Run python3 -I verify.py. No host enumeration claimed.
"""
from itertools import combinations, combinations_with_replacement, product
from functools import lru_cache
from collections import Counter

T = dict(a=2,b=3,c=4,d=5,e=6)
TE = [(0,2),(2,1),(0,3),(3,4),(4,1),(0,5),(5,6),(6,1)]
PE = [(i,(i+1)%5) for i in range(5)]
S = dict(A=(3,4,6,7),B=(2,5,6),C=(3,5,6),D=(4,5,7),E=(2,5),F=(3,4))

def routes(n, edges, a, b):
    g=[set() for _ in range(n)]
    for u,v in edges:g[u].add(v);g[v].add(u)
    out=set()
    def dfs(v,used,d):
        if v==b:out.add(d+1);return
        for w in g[v]-used:dfs(w,used|{w},d+1)
    dfs(a,{a},0)
    return tuple(sorted(out))

TP={tuple(sorted((a,b))):next(t for t,s in S.items() if s==routes(7,TE,T[a],T[b])) for a,b in combinations(T,2)}
PP={tuple(sorted((a,b))):next(t for t,s in S.items() if s==routes(5,PE,a,b)) for a,b in combinations(range(5),2)}

def tp(a,b):return TP[tuple(sorted((a,b)))]
def pp(a,b):return PP[tuple(sorted((a,b)))]

@lru_cache(None)
def spectrum(s):
    z={0}
    for t in s:z={a+b for a in z for b in S[t]}
    return tuple(sorted(z))

@lru_cache(None)
def exact_hit(s,n):
    # h+2n+3j with 0<=j<=n; check without expanding long progressions.
    H=spectrum(s); x=4
    while x<=max(H)+5*n:
        if any(0<=x-2*n-h<=3*n and (x-2*n-h)%3==0 for h in H):return True
        x*=2
    return False

@lru_cache(None)
def long_hit(s,d,residue):
    H=spectrum(s)
    # For m>=1024, n=m-d, d<=100: the only candidates are 2m,4m.
    assert 2<=d<=100 and max(H)<=49
    return any(0<=2*d-h and (2*d-h)%3==0 for h in H) or any((2*residue+2*d-h)%3==0 for h in H)

def bases(m,i,j,a,b,p,q):
    f=tp(q,a) if i==0 else pp(1,a)
    r=tp(p,a) if i==0 else pp(0,a)
    return (f+pp(0,b),j-i-1),(r+pp(1,b)+(tp(p,q) if i else ''),m-j+i-1-bool(i))

def expected(m,k,i,j,a,b,s):
    # Small exceptions k>=3 are separately recorded, not asserted excluded.
    if k==3 and m>=8:
        return (i,j,a,b,s)==(1,m-1,2,4,'DEE' if m%3==1 else 'EEF')
    if k==4 and m==16:return (i,j,a,b,s)==(1,9,3,3,'DFFF')
    return False

def cases(m,k,tail=False):
    p,q='bd' if m%3==1 else 'be'
    # All ordered pairs are equivalent under arm swap and reversal.
    # For two pentagon endpoints, only distance j-i affects the spectra.
    for i in (0,1):
        for j in range(i+1,m):
            for a,b in product(sorted(set(T)-{p,q}) if i==0 else range(2,5),range(2,5)):
                (l,n),(r,o)=bases(m,i,j,a,b,p,q)
                if tail and min(n,o)>=98:continue
                for ts in combinations_with_replacement(S,k):
                    s=''.join(ts); L=''.join(sorted(l+s));R=''.join(sorted(r+s))
                    assert max(spectrum(L))<=49 and max(spectrum(R))<=49
                    assert any(sum(t!='E' for t in z)>=2 for z in (L,R))
                    if tail:
                        if n>=98 and sum(t!='E' for t in L)>=2:bad=False
                        elif o>=98 and sum(t!='E' for t in R)>=2:bad=False
                        elif n<98:
                            bad=not(exact_hit(L,n) or long_hit(R,m-o,m%3))
                        else:
                            assert o<98
                            bad=not(exact_hit(R,o) or long_hit(L,m-n,m%3))
                    else:bad=not(exact_hit(L,n) or exact_hit(R,o))
                    yield (i,j,a,b,s),bad

def main():
    assert TP=={tuple(x):t for x,t in dict(ab='A',ac='A',ad='A',ae='A',bc='B',bd='C',be='D',cd='D',ce='C',de='B').items()}
    assert all(t==('E' if b-a in (1,4) else 'F') for (a,b),t in PP.items())
    # Non-E spectra have >=2 residues mod 3, hence two have all three.
    assert all(len({x%3 for x in S[t]})>=2 for t in 'ABCDF')
    for a,b in product('ABCDF',repeat=2):assert len({(x+y)%3 for x,y in product(S[a],S[b])})==3
    count=0
    for m in (4,8,16,32,64,128,256,512,1024,2048):
        tail=m>=1024
        for k in (1,2,3,4):
            fail=[]; total=0
            for row,bad in cases(m,k,tail):
                total+=1
                if bad:fail.append(row)
                if not((m==4 and k>=3) or (m==8 and k==4)):assert bad==expected(m,k,*row),(m,k,row,bad)
            if m==4 and k>=3:assert len(fail)=={3:34,4:11}[k]
            if m==8 and k==4:assert len(fail)==20
            count+=total
            print('tail' if tail else 'finite',m,'internal',k,'profiles',total,'exceptions',len(fail),flush=True)
    print('TOTAL',count,'PASS')

if __name__=='__main__':main()
