#!/usr/bin/env python3
"""Independent finite checks of minimal four-shore criterion. Standard library only."""
from itertools import combinations, combinations_with_replacement
from collections import Counter


def cores(n):
    # Enumerate labelled simple cubic graphs with fixed first row (0--1,2,3).
    adj = [set() for _ in range(n)]
    def rec(i):
        if i == n:
            if all(len(x) == 3 for x in adj):
                seen, todo = {0}, [0]
                while todo:
                    for v in adj[todo.pop()] - seen:
                        seen.add(v); todo.append(v)
                if len(seen) == n:
                    yield tuple((u,v) for u in range(n) for v in sorted(adj[u]) if u<v)
            return
        k = 3-len(adj[i])
        choices = [j for j in range(i+1,n) if len(adj[j])<3]
        for js in ((1,2,3),) if i == 0 else combinations(choices,k):
            for j in js: adj[i].add(j); adj[j].add(i)
            yield from rec(i+1)
            for j in js: adj[i].remove(j); adj[j].remove(i)
    yield from rec(0)


def expand(n, edges, marks):
    out = []; p = n
    counts = Counter(marks)
    for i,(u,v) in enumerate(edges):
        for _ in range(counts[i]):
            out.append((u,p)); u=p; p+=1
        out.append((u,v))
    assert p == n+4
    return out


def cut_data(n,edges):
    em = [(1<<u)|(1<<v) for u,v in edges]
    out=[]
    for a in range(1,1<<n):
        m=sum(1<<i for i,b in enumerate(em) if a&b==b)
        c=3*a.bit_count()-2*m.bit_count()
        out.append((a,m,c))
    return out


def predicted(constraints, marks):
    if len(set(marks)) != 4: return False
    mm=sum(1<<i for i in marks)
    return all((m&mm).bit_count()>=k for m,k in constraints)


def direct(n,edges,marks):
    # Actual subdivided shore; all ambient boundaries are 3|U|-2|E(U)|.
    N=n+4; full=(1<<N)-1
    adj=[0]*N
    for u,v in expand(n,edges,marks):
        adj[u]|=1<<v; adj[v]|=1<<u
    cuts=[0]*(1<<N)
    for a in range(1,1<<N):
        b=a&-a; v=b.bit_length()-1; rest=a^b
        c=cuts[a]=cuts[rest]+3-2*(adj[v]&rest).bit_count()
        size=a.bit_count()
        if size>=2 and c<4: return False
        if a!=full and size>=3 and c<5: return False
    return True


def check_chain(n,edges,marks,threecuts):
    em=[(1<<u)|(1<<v) for u,v in edges]
    cuts=[]; partitions=set()
    for a,m in threecuts:
        left=tuple(j for j,i in enumerate(marks) if (m>>i)&1)
        if 0 not in left: continue
        right=tuple(j for j,i in enumerate(marks) if em[i]&a==0)
        assert len(left)==len(right)==2 and set(left+right)==set(range(4))
        cuts.append(a); partitions.add(left)
    assert len(partitions)<=1
    assert all(a&b in (a,b) for a,b in combinations(cuts,2))
    cuts.sort(key=int.bit_count)
    for a,b in combinations(cuts,2):
        w=b^a
        assert w.bit_count()>=2 and w.bit_count()%2==0
        skip=sum(bool(e&a) and bool(e&~b) for e in em)
        assert skip <= (1 if w.bit_count()==2 else 0)
    return len(cuts)


def main():
    # Full coverage at n=4,6 (first row normalization), including repeat marks.
    # At n=8, all first-row-normalized cores for the criterion and chain;
    # direct comparison only on deterministic sampled mark vectors.
    for n in (4,6,8):
        total=positive=direct_tests=chain_max=core_count=0
        for ci,edges in enumerate(cores(n)):
            core_count+=1; data=cut_data(n,edges)
            constraints=[(m,5-c) for a,m,c in data if 3<=a.bit_count()<n and c<5]
            threecuts=[(a,m) for a,m,c in data if c==3 and 3<=a.bit_count()<=n-3]
            for mi,marks in enumerate(combinations_with_replacement(range(len(edges)),4)):
                total+=1; p=predicted(constraints,marks)
                if p:
                    positive+=1
                    chain_max=max(chain_max,check_chain(n,edges,marks,threecuts))
                if n<=6 or (ci%13==0 and mi%97==0):
                    assert p==direct(n,edges,marks),(n,edges,marks,p)
                    direct_tests+=1
        print(n,core_count,total,positive,direct_tests,chain_max,flush=True)


if __name__=='__main__': main()
