"""Standalone exact checks for partial theta contraction windows."""
from itertools import combinations, product
from math import comb

S = ( (3,4,6,7), (2,5,6), (3,5,6), (4,5,7) )
T = {'a':'uv','b':'uc','c':'bv','d':'ue','e':'dv','u':'abd','v':'ace'}

def paths(x,y,seen):
    if x==y:
        return {0}
    return {1+l for z in T[x] if z not in seen for l in paths(z,y,seen|{z})}

def pairtype(x,y):
    if 'a' in (x,y): return 0
    return next(i for i,ps in enumerate(((),('bc','de'),('bd','ce'),('be','cd'))) if ''.join(sorted((x,y))) in ps)

def add(bits, sp):
    out=0
    for k in sp: out |= bits << k
    return out

def profiles(s):
    for a in range(s+1):
        for b in range(s-a+1):
            for c in range(s-a-b+1):
                yield a,b,c,s-a-b-c

def formula(p):
    a,b,c,d=p; s=sum(p)
    L=sum(k*min(z) for k,z in zip(p,S)); U=sum(k*max(z) for k,z in zip(p,S))
    if b==s: holes={L+1,L+2,L+5}
    elif b==s-1 and a+d==1: holes={L+2}
    elif a+d==0 and c: holes={L+1}
    elif d==s: holes={U-1}
    else: holes=set()
    return sum(1<<x for x in range(L,U+1) if x not in holes)

def safe(m,s):
    return s==0 or (m==4 and s>=3) or (m>=8 and (m<=5*s and 3*s<=m or 3*m<=5*s))

def exact_power(bits,m,s):
    bits <<= m-s
    return any(bits&(1<<k) for k in (m,2*m,4*m))

def main():
    for x,y in combinations('abcde',2):
        assert {1+l for l in paths(x,y,{x})}==set(S[pairtype(x,y)])
    prev={(0,0,0,0):1}; tested=0; formula_count=0; controls=0
    for s in range(1,65):
        cur={}
        for p in profiles(s):
            i=next(i for i,x in enumerate(p) if x)
            pred=list(p); pred[i]-=1
            bits=add(prev[tuple(pred)],S[i]); cur[p]=bits
            if s>=3:
                assert bits==formula(p),(p,bits,formula(p)); formula_count+=1
        for m in (4,8,16,32,64):
            if s>m: continue
            bad=[p for p,bits in cur.items() if not exact_power(bits,m,s)]
            tested+=len(cur)
            assert (not bad)==safe(m,s),(m,s,bad[:1])
            if not safe(m,s):
                if m==4: p=(1,0,0,0) if s==1 else (0,2,0,0)
                elif 5*s<m: p=(0,0,s,0)
                else:
                    d=max(0,m-2*s+1); p=(0,0,s-d,d)
                assert p in bad,(m,s,p); controls+=1
            if m==4:
                assert set(bad)==({(1,0,0,0)} if s==1 else {(0,2,0,0),(0,1,1,0),(0,0,1,1)} if s==2 else set())
        prev=cur
    assert formula_count==comb(68,4)-15
    # Doubled B--D bundle on a quotient square with two theta blocks.
    checks=0; failures=0
    for bp in ('bc','de'):
        for dp in ('be','cd'):
            for dports in (dp,dp[::-1]):
                for x,y in product(set('abcde')-set(bp),set('abcde')-set(dp)):
                    turns=[(pairtype(b,x),pairtype(d,y)) for b,d in zip(bp,dports)]
                    fail=all(not exact_power(add(add(1,S[i]),S[j]),4,2) for i,j in turns)
                    assert fail==(set(turns)=={(2,1),(3,2)})
                    checks+=1; failures+=fail
    print('10 local simple-path spectra; %d formula profiles; %d dyadic quotient profiles; %d explicit unsafe count controls; %d doubled-bundle cases (%d survive)'%(formula_count,tested,controls,checks,failures))

if __name__=='__main__': main()
