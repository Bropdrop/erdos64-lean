"""Exact local path and sumset checks; bounded graph controls, not a proof by sampling."""
from itertools import combinations, permutations
from collections import defaultdict
from random import Random

PORTS = tuple(range(2,7))
EDGES = [(0,2),(2,1),(0,3),(3,4),(4,1),(0,5),(5,6),(6,1)]
TYPES = {(2,p):'A' for p in (3,4,5,6)}
TYPES.update({(3,4):'B',(5,6):'B',(3,5):'C',(4,6):'C',(3,6):'D',(4,5):'D'})
COST = {'A':(3,4,6,7),'B':(2,5,6),'C':(3,5,6),'D':(4,5,7)}

def typ(p,q):
    return TYPES[tuple(sorted((p,q)))]

def paths(adj,u,v,seen=frozenset()):
    if u == v:
        yield (u,)
        return
    for w in adj[u]:
        if w not in seen and w != u:
            for tail in paths(adj,w,v,seen|{u}):
                yield (u,)+tail

def dyadic(n):
    return n >= 4 and n & (n-1) == 0

def shift(S,L):
    out=0
    for x in L: out |= S<<x
    return out

def members(S):
    return {i for i in range(S.bit_length()) if (S>>i)&1}

def has_power(S):
    return any((S>>p)&1 for p in (1<<k for k in range(2,S.bit_length().bit_length())))

def mask_interval(lo,hi):
    return ((1<<(hi+1))-1)^((1<<lo)-1)

def bad_m(m):
    return dyadic(3*m+1)

def path_checks():
    adj=[[] for _ in range(7)]
    for u,v in EDGES: adj[u].append(v);adj[v].append(u)
    P={}
    for p,q in combinations(PORTS,2):
        d={}
        for route in paths(adj,p,q): d[len(route)]=route # path edges + one link
        assert tuple(sorted(d))==COST[typ(p,q)]
        P[p,q]=d
        P[q,p]={k:tuple(reversed(v)) for k,v in d.items()}
    return P

def arithmetic_checks(cap=64):
    norm={k:tuple(x-min(v) for x in v) for k,v in COST.items()}
    A,B,C,D=(norm[k] for k in 'ABCD')
    powers={k:[1] for k in 'ABC'}
    for k in powers:
        for _ in range(cap): powers[k].append(shift(powers[k][-1],norm[k]))
    total0=total1=bad0=bad1=0
    for m in range(2,cap+1):
        for a in range(m+1):
            for b in range(m-a+1):
                c=m-a-b
                S=1
                for k,j in [('A',a),('B',b),('C',c)]:
                    for _ in range(j): S=shift(S,norm[k])
                hi=4*a+4*b+3*c
                expected=mask_interval(0,hi)
                if a==1 and b and not c: expected ^=1<<2
                elif not a and c: expected ^=1<<1
                elif not a and not c: expected ^=(1<<1)|(1<<2)|(1<<5)
                assert S==expected,(a,b,c,m,members(S))
                L=3*m-b
                bad=not has_power(S<<L)
                assert bad==(a==b==0 and bad_m(m)),(a,b,c)
                total0+=1;bad0+=bad
        for a in range(m):
            for b in range(m-a):
                c=m-1-a-b
                S=1
                for k,j in [('A',a),('B',b),('C',c),('D',1)]:
                    for _ in range(j): S=shift(S,norm[k])
                hi=4*a+4*b+3*c+3
                expected=mask_interval(0,hi)
                if a==c==0: expected^=1<<2
                assert S==expected,(a,b,c,1,members(S))
                bad=not has_power(S<<(3*m-b+1))
                assert bad==(m==2 and b==1),(a,b,c,1)
                total1+=1;bad1+=bad
    return total0,bad0,total1,bad1

def adjacency(t,links):
    adj=[[] for _ in range(t)]
    for i,((u,p),(v,q)) in enumerate(links):
        assert u!=v
        adj[u].append((v,i,p,q));adj[v].append((u,i,q,p))
    return adj

def good_cycle(t,links):
    adj=adjacency(t,links)
    def dfs(s,v,seen,route,first_port,entry):
        for w,i,p,q in adj[v]:
            if route and i==route[-1][2]: continue
            if route and typ(entry,p)=='D': continue
            if w==s:
                if not route or typ(q,first_port)=='D': continue
                full=route+[(v,w,i,p,q)]
                kinds=[typ(full[j-1][4],e[3]) for j,e in enumerate(full)]
                if all(k=='C' for k in kinds) and bad_m(len(full)): continue
                return full
            if w>s and w not in seen:
                ans=dfs(s,w,seen|{w},route+[(v,w,i,p,q)],p if not route else first_port,q)
                if ans: return ans
        return None
    for s in range(t):
        ans=dfs(s,s,{s},[],None,None)
        if ans: return ans
    return None

def graph_edges(t,links):
    return {tuple(sorted((7*i+u,7*i+v))) for i in range(t) for u,v in EDGES}|{tuple(sorted((7*u+p,7*v+q))) for (u,p),(v,q) in links}

def realize(t,links,cycle,P):
    choices={0:[]}
    for j,(v,w,i,p,q) in enumerate(cycle):
        enter=cycle[j-1][4]
        choices={s+k:prev+[route] for s,prev in choices.items() for k,route in P[enter,p].items()}
    lengths=[k for k in choices if dyadic(k)]
    assert lengths
    n=min(lengths)
    host=[]
    for (v,w,i,p,q),route in zip(cycle,choices[n]):
        host.extend(7*v+x for x in route)
    assert len(host)==n and len(set(host))==n
    assert all(tuple(sorted((u,v))) in graph_edges(t,links) for u,v in zip(host,host[1:]+host[:1]))
    return n

def exact_spectrum(t,links):
    # Independent original-graph DFS, only used for two small controls.
    adj=[[] for _ in range(7*t)]
    for u,v in graph_edges(t,links): adj[u].append(v);adj[v].append(u)
    out=set()
    def walk(s,u,seen,depth):
        for v in adj[u]:
            if v==s and depth>=3:out.add(depth)
            elif v>s and not (seen>>v)&1:walk(s,v,seen|(1<<v),depth+1)
    for s in range(7*t):walk(s,s,1<<s,1)
    return out

def controls(P):
    pairings=0
    for perm in permutations(PORTS):
        links=[((0,p),(1,q)) for p,q in zip(PORTS,perm)]
        C=good_cycle(2,links);assert C
        n=realize(2,links,C,P)
        assert n in exact_spectrum(2,links)
        pairings+=1
    # Every block uses the same-end pair (3,5).  The 5-block ring has no
    # dyadic cycle at any scale, but its unused ports are degree-two vertices.
    links=[((i,5),((i+1)%5,3)) for i in range(5)]
    assert good_cycle(5,links) is None
    spectrum=exact_spectrum(5,links)
    assert spectrum=={5,6,15}|set(range(17,31)) and not any(map(dyadic,spectrum))
    # Random controls: full port matchings between distinct blocks; not exhaustive.
    rng=Random(20261215);count=0;found=set()
    for t in range(4,22,2):
        for _ in range(16):
            stubs=[(i,p) for i in range(t) for p in PORTS]
            while True:
                rng.shuffle(stubs)
                links=list(zip(stubs[::2],stubs[1::2]))
                if all(u!=v for (u,p),(v,q) in links):break
            C=good_cycle(t,links);assert C
            found.add(realize(t,links,C,P));count+=1
    return pairings,count,sorted(found),sorted(spectrum)

if __name__=='__main__':
    P=path_checks()
    print('Port-pair spectra:',len(P)//2)
    print('Arithmetic profiles (zero D, bad, one D, bad):',arithmetic_checks())
    print('Controls (two-block pairings, random full assemblies, lengths, five-block spectrum):',controls(P))
