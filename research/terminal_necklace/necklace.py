"""Exact arithmetic/graph checks for NECKLACE_TRANSFER.md; no third-party packages."""
from collections import Counter, deque
from functools import reduce
from itertools import combinations
from math import gcd
from pathlib import Path
import json

def convolution(bits, values):
    return reduce(int.__or__, (bits << v for v in values), 0)

def powers_hit(bits):
    p = 4
    while p < bits.bit_length():
        if (bits >> p) & 1:
            return True
        p *= 2
    return False

def repeated_sum(values, t):
    bits = 1
    for _ in range(t):
        bits = convolution(bits, values)
    return bits

def period_data(values):
    m = min(values)
    h = reduce(gcd, (x-m for x in values), 0)
    g = reduce(gcd, values, 0)
    return h,g

def constructive_copy_count(values):
    m, M = min(values), max(values)
    h,g = period_data(values)
    if not h:
        return 3, 'singleton'
    d = h
    while not d%2:
        d //= 2
    if d>1:
        return d, 'odd_period'
    if g<h:
        return 3, 'two_adic_residue'
    if M<2*m:
        k=2
        while True:
            p=1<<k
            t=p//m+1
            if t>=3 and p*(2*m-M)>m*M:
                assert p<t*m<=t*M<2*p
                return t, 'narrow_spectrum'
            k+=1
    return None,None

def bulk_certificate(values):
    h,g=period_data(values)
    assert h==g and h>0 and h&(h-1)==0
    A=sorted(v//h for v in values)
    a,b=min(A),max(A)
    assert b>=2*a
    D=b-a
    Q=sorted({v-a for v in A}-{0,D})
    steps=[None]*D
    weights=[None]*D
    steps[0]=weights[0]=0
    todo=deque([0])
    while todo:
        r=todo.popleft()
        for x in Q:
            s=(r+x)%D
            if steps[s] is None:
                steps[s]=steps[r]+1
                weights[s]=weights[r]+x
                todo.append(s)
    assert all(x is not None for x in steps)
    B=max(weights)
    C=max(D*k-v for k,v in zip(steps,weights))
    T=max(3,(2*B+C+b-2*a-1)//(b-2*a)) if b>2*a else None
    return A,B,C,T

def eventual_power_residues(modulus):
    seen={}
    residues=[]
    r=1%modulus
    while r not in seen:
        seen[r]=len(residues)
        residues.append(r)
        r=(2*r)%modulus
    return set(residues[seen[r]:])

def semigroup_gaps(values,limit):
    positive=sorted(set(values)-{0})
    reach=[False]*max(1,limit)
    reach[0]=True
    for x in range(1,limit):
        reach[x]=any(v<=x and reach[x-v] for v in positive)
    return [x for x in range(limit) if not reach[x]]

def boundary_certificate(values):
    A,B,C,_=bulk_certificate(values)
    a=min(A)
    assert max(A)==2*a
    Q=[v-a for v in A]
    Qprime=[2*a-v for v in A]
    lower_gaps=semigroup_gaps(Q,B)
    upper_gaps=semigroup_gaps(Qprime,C)
    Ea=eventual_power_residues(a)
    E2a=eventual_power_residues(2*a)
    active_lower=[x for x in lower_gaps if x%a in Ea]
    active_upper=[y for y in upper_gaps if -y%(2*a) in E2a]
    T0=max(3,B+C+1,2*a)
    witness=None
    if active_lower:
        x=active_lower[0]
        P=4
        while (P-x)%a or (P-x)//a<T0:
            P*=2
        witness=(P-x)//a
    elif active_upper:
        y=active_upper[0]
        P=4
        while (P+y)%(2*a) or (P+y)//(2*a)<T0:
            P*=2
        witness=(P+y)//(2*a)
    finite_failures=[t for t in range(3,T0) if not powers_hit(repeated_sum(A,t))]
    return {'A':A,'B':B,'C':C,'T0':T0,'lower_gaps':lower_gaps,'upper_gaps':upper_gaps,
        'active_lower_gaps':active_lower,'active_upper_gaps':active_upper,
        'infinite_family_witness_t':witness,'finite_failing_t_before_T0':finite_failures}

def all_cycles(n,edges):
    adj=[[] for _ in range(n)]
    for a,b in edges:
        adj[a].append(b);adj[b].append(a)
    out=[]
    for root in range(n):
        path=[root]
        def dfs(v,mask):
            for w in adj[v]:
                if w==root:
                    if len(path)>=3 and path[1]<path[-1]:
                        out.append(tuple(path))
                elif w>root and not ((mask>>w)&1):
                    path.append(w)
                    dfs(w,mask|(1<<w))
                    path.pop()
        dfs(root,1<<root)
    return adj,out

