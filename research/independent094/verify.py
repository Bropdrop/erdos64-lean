#!/usr/bin/env python3
"""Independent finite checks for series-balanced dyadic compression.
Python standard library. All labelled simple graphs through n=6 by default.
The theorem itself is proved in PACKET094.md, not by this enumeration.
"""
import argparse
import itertools
import json
import time
from collections import defaultdict


def adj(n, edges):
    a=[[] for _ in range(n)]
    for i,(u,v) in enumerate(edges):
        assert u!=v
        a[u].append((v,i)); a[v].append((u,i))
    return a


def cycle_masks(n, edges):
    """Simple cycles, including two distinct parallel edges if present."""
    a=adj(n,edges); out=set()
    for s in range(n):
        def visit(u,seen,used,depth):
            for v,i in a[u]:
                bit=1<<i
                if used&bit: continue
                if v==s:
                    if depth>=1: out.add(used|bit)
                elif v>s and not seen>>v&1:
                    visit(v,seen|1<<v,used|bit,depth+1)
        visit(s,1<<s,0,0)
    return sorted(out)


def connected_without(n, a, u, v, banned):
    seen=1<<u; todo=[u]
    while todo:
        x=todo.pop()
        if x==v: return True
        for y,i in a[x]:
            if not banned>>i&1 and not seen>>y&1:
                seen|=1<<y; todo.append(y)
    return False


def classes_by_deletion(n, edges):
    """Independently compute a nonbridge's class via 2-edge deletion."""
    a=adj(n,edges); m=len(edges); groups=set(); bridges=[]
    for i,(u,v) in enumerate(edges):
        if not connected_without(n,a,u,v,1<<i):
            bridges.append(i); continue
        group=tuple(j for j in range(m) if j==i or
            not connected_without(n,a,u,v,(1<<i)|(1<<j)))
        groups.add(group)
    return sorted(groups),bridges


def classes_by_cycles(cycles,m):
    sig=[0]*m
    for k,c in enumerate(cycles):
        while c:
            b=c&-c; sig[b.bit_length()-1]|=1<<k; c-=b
    groups=defaultdict(list); bridges=[]
    for i,s in enumerate(sig):
        if s: groups[s].append(i)
        else: bridges.append(i)
    return sorted(tuple(g) for g in groups.values()),bridges


def fundamental(n,edges):
    """Cycle signatures and cycle-components without enumerating simple cycles."""
    a=adj(n,edges); parent=list(range(n)); tree=[[] for _ in range(n)]
    def root(x):
        while parent[x]!=x: x=parent[x]
        return x
    chords=[]
    for i,(u,v) in enumerate(edges):
        ru,rv=root(u),root(v)
        if ru==rv: chords.append(i)
        else:
            parent[ru]=rv; tree[u].append((v,i)); tree[v].append((u,i))
    masks=[]
    for i in chords:
        u,v=edges[i]; todo=[(u,-1,1<<i)]
        while todo:
            x,prev,mask=todo.pop()
            if x==v: masks.append(mask); break
            for y,j in tree[x]:
                if y!=prev: todo.append((y,x,mask|1<<j))
        else: raise AssertionError('forest path missing')
    return masks


def cycle_components(m,cycles):
    p=list(range(m)); active=set()
    def root(x):
        while p[x]!=x: x=p[x]
        return x
    for c in cycles:
        ids=[]
        while c:
            b=c&-c; ids.append(b.bit_length()-1); c-=b
        active.update(ids)
        for j in ids[1:]: p[root(j)]=root(ids[0])
    groups=defaultdict(list)
    for i in sorted(active): groups[root(i)].append(i)
    return sorted(tuple(g) for g in groups.values())


def rank_mod(rows,width,p=101):
    basis={}
    for mask in rows:
        v=[(mask>>i)&1 for i in range(width)]
        for i in range(width):
            if not v[i]: continue
            if i in basis:
                a=v[i]; b=basis[i]
                for j in range(i,width): v[j]=(v[j]-a*b[j])%p
            else:
                z=pow(v[i],-1,p)
                for j in range(i,width): v[j]=v[j]*z%p
                basis[i]=v; break
        if len(basis)==width: break
    return len(basis)


def check(n,edges,full_rank=True):
    cycles=cycle_masks(n,edges)
    groups,bridges=classes_by_deletion(n,edges)
    assert (groups,bridges)==classes_by_cycles(cycles,len(edges))
    fc=fundamental(n,edges)
    assert (groups,bridges)==classes_by_cycles(fc,len(edges))
    assert cycle_components(len(edges),fc)==cycle_components(len(edges),cycles)
    # Projection to one representative per class. Every cycle is constant
    # on a class, so rank here equals the full real cycle-incidence rank.
    reps=[g[0] for g in groups]
    compressed=[sum(((c>>i)&1)<<j for j,i in enumerate(reps)) for c in cycles]
    if full_rank: assert rank_mod(compressed,len(reps))==len(reps)
    # Explicit intersection witnesses independent of elimination.
    # For each class, two simple cycles have exactly the class in common.
    for g in groups:
        mask=sum(1<<i for i in g); relevant=[c for c in cycles if c&mask]
        assert any(a&b==mask for a in relevant for b in relevant)
    return len(cycles),len(groups),sum(len(g)>1 for g in groups),len(bridges)


def subdivide(n,edges,weights):
    out=[]; nxt=n
    for (u,v),w in zip(edges,weights):
        assert w>=1
        for _ in range(w-1): out.append((u,nxt)); u=nxt; nxt+=1
        out.append((u,v))
    assert len(set(tuple(sorted(e)) for e in out))==len(out)
    return nxt,out


def explicit_controls():
    # Cubic quotient from two K4 minus an edge joined by a matching 2-cut.
    edges=[(u,v) for a in (0,4) for u,v in itertools.combinations(range(a,a+4),2)
           if (u,v)!=(a,a+1)]+[(0,4),(1,5)]
    weights=[2]*(len(edges)-2)+[1,3]
    groups,bridges=classes_by_deletion(8,edges)
    assert not bridges and tuple(range(len(edges)-2,len(edges))) in groups
    for g in groups: assert sum(weights[i] for i in g)==2*len(g)
    qc=cycle_masks(8,edges)
    n,es=subdivide(8,edges,weights); hc=cycle_masks(n,es)
    ql=sorted(c.bit_count() for c in qc); hl=sorted(c.bit_count() for c in hc)
    assert [2*l for l in ql]==hl
    assert all(len(x)==3 for x in adj(8,edges))
    # Mixed-degree example, different factors on two cyclic blocks;
    # the bridge weight is arbitrary.
    e2=[(u,v) for a in (0,4) for u,v in itertools.combinations(range(a,a+4),2)]+[(0,4)]
    w2=[2]*6+[4]*6+[3]
    q2=cycle_masks(8,e2)
    n2,es2=subdivide(8,e2,w2); h2=cycle_masks(n2,es2)
    target=sorted(sum(w2[i] for i in range(len(e2)) if c>>i&1) for c in q2)
    assert target==sorted(c.bit_count() for c in h2)
    assert all((c & ((1<<6)-1)==c) or (c & (((1<<6)-1)<<6)==c) for c in q2)
    # A single cycle-component can have variable dyadic ratios.
    # K_{2,3}: paths of edge lengths (1,1), (1,1), (3,3).
    e3=[(0,2),(2,1),(0,3),(3,1),(0,4),(4,1)]
    w3=[1,1,1,1,3,3]; c3=cycle_masks(5,e3)
    ratios=sorted(sum(w3[i] for i in range(6) if c>>i&1)//c.bit_count() for c in c3)
    assert ratios==[1,2,2] and len(cycle_components(6,c3))==1
    n3,es3=subdivide(5,e3,w3)
    assert sorted(c.bit_count() for c in cycle_masks(n3,es3))==[4,8,8]
    # Negative perturbation of the first control: class sum no longer 4.
    bad=weights[:-1]+[4]
    badcycles=[c.bit_count() for c in qc if sum(bad[i] for i in range(len(edges)) if c>>i&1)!=2*c.bit_count()]
    assert badcycles
    return {'cubic_nonuniform':{'quotient_vertices':8,'host_vertices':n,'quotient_cycles':len(qc),'host_cycles':len(hc),'weights':weights,'quotient_edges':edges,'series_classes':groups,'quotient_cycle_lengths':sorted(set(ql)),'host_cycle_lengths':sorted(set(hl))},'blockwise_mixed_degree':{'quotient_vertices':8,'host_vertices':n2,'cycles':len(q2),'weights':w2,'host_cycle_lengths':sorted(set(target))},'variable_ratio_theta':{'quotient_cycle_lengths':[4,4,4],'host_cycle_lengths':[4,8,8],'ratios':ratios},'negative_perturbation_failed_cycles':len(badcycles)}


def packet067():
    # Labels and contact assignments from 067, 068. Independently rebuild.
    rings=[(0,7),(7,7),(14,5),(19,5),(24,5),(29,5),(34,5),(39,7)]
    e=[(s+i,s+(i+1)%r) for s,r in rings for i in range(r)]
    e += [(0,14),(15,7),(1,19),(20,9),(3,24),(25,12),
          (5,29),(30,34),(35,39),(41,13)]
    a=adj(46,e)
    assert sorted(map(len,a))==[2]*26+[3]*20
    cy=cycle_masks(46,e)
    assert sorted(set(c.bit_count() for c in cy))==[5,7,9,11,12,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,33,34,36,39,42]
    branch=[v for v in range(46) if len(a[v])==3]; idx={v:i for i,v in enumerate(branch)}
    q=[]; w=[]; used=set(); paths=[]
    for s in branch:
        for t,i in a[s]:
            if i in used: continue
            used.add(i); path=[s,t]; prev=s
            while t not in idx:
                (u,j),= [(u,j) for u,j in a[t] if u!=prev]
                assert j not in used; used.add(j); prev,t=t,u; path.append(t)
            assert s!=t
            q.append((idx[s],idx[t])); w.append(len(path)-1); paths.append(path)
    assert len(used)==len(e) and len(q)==30
    qc=cycle_masks(len(branch),q)
    assert sorted(sum(w[i] for i in range(len(q)) if c>>i&1) for c in qc)==sorted(c.bit_count() for c in cy)
    groups,bridges=classes_by_deletion(len(branch),q)
    assert (groups,bridges)==classes_by_cycles(qc,len(q))
    parallel=[]
    for i,j in itertools.combinations(range(len(q)),2):
        if set(q[i])==set(q[j]):
            parallel.append({'branch_labels':[branch[x] for x in q[i]],'path_lengths':[w[i],w[j]],'cycle_weight':w[i]+w[j]})
    assert len(parallel)==6 and sorted(p['cycle_weight'] for p in parallel)==[5]*5+[7]
    return {'order':46,'host_cycles':len(cy),'quotient_order':len(branch),'quotient_edges':len(q),'quotient_cycles':len(qc),'parallel_pairs':parallel,'series_classes':len(groups),'bridges':len(bridges),'quotient_edges_labeled':[[branch[u],branch[v],weight] for (u,v),weight in zip(q,w)]}


def main():
    p=argparse.ArgumentParser(); p.add_argument('--max-n',type=int,default=6); args=p.parse_args()
    assert 1<=args.max_n<=6
    t=time.monotonic(); rows=[]
    for n in range(1,args.max_n+1):
        possible=list(itertools.combinations(range(n),2)); sums=[0]*4
        for mask in range(1<<len(possible)):
            es=[e for i,e in enumerate(possible) if mask>>i&1]
            result=check(n,es)
            sums=[a+b for a,b in zip(sums,result)]
        rows.append({'n':n,'graphs':1<<len(possible),'cycles':sums[0],'nonbridge_series_classes':sums[1],'nonsingleton_series_classes':sums[2],'bridges':sums[3]})
    print(json.dumps({'enumeration':rows,'controls':explicit_controls(),'packet067':packet067(),'elapsed_seconds':round(time.monotonic()-t,3)},indent=2))

if __name__=='__main__': main()
