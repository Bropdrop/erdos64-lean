#!/usr/bin/env python3
"""Exact small controls and constructive all-subset matching certificates."""
from itertools import combinations
from pathlib import Path
import hashlib
import json


def edge(a,b): return tuple(sorted((a,b)))
def power(n): return n > 0 and n & (n-1) == 0
def edges_of(c): return {edge(c[i],c[(i+1)%len(c)]) for i in range(len(c))}
def adjacency(n,es):
    a=[set() for _ in range(n)]
    for x,y in es: a[x].add(y);a[y].add(x)
    return a


def cycles(n,es):
    a=adjacency(n,es);out=[]
    for root in range(n):
        path=[root];used={root}
        def go(v):
            for w in sorted(a[v]):
                if w==root and len(path)>=3:
                    if path[1]<path[-1]: out.append(tuple(path))
                elif w>root and w not in used:
                    used.add(w);path.append(w);go(w);path.pop();used.remove(w)
        go(root)
    return out


def contract(n,es,sel):
    p=list(range(n))
    for u,v in sel:p[v]=u
    reps=sorted(set(p));ids={v:i for i,v in enumerate(reps)}
    mp=[ids[p[v]] for v in range(n)]
    q=[]
    for u,v in es:
        if mp[u]!=mp[v]:q.append(edge(mp[u],mp[v]))
    assert len(q)==len(set(q))
    return len(reps),set(q),mp


def signature(c,m):
    ce=edges_of(c);cv=set(c);l=len(c);r=l-(1<<(l.bit_length()-1))
    a={i for i,e in enumerate(m) if e in ce}
    b={i for i,(u,v) in enumerate(m) if u in cv and v in cv and (u,v) not in ce}
    return r,a,b


def theta(p):
    es={edge(0,1)};paths=[];n=2
    for l in (p,p+1):
        path=[0]+list(range(n,n+l-1))+[1];n+=l-1
        es.update(edge(a,b) for a,b in zip(path,path[1:]));paths.append(path)
    return n,es,paths


def false_positive(p):
    n,es,paths=theta(p);cs=cycles(n,es)
    assert sorted(map(len,cs))==[p+1,p+2,2*p+1]
    assert all(not power(len(c)) and len(c)!=5 for c in cs)
    outcomes=[]
    for which in (0,1):
        e=edge(paths[which][2],paths[which][3]);m=[edge(0,1),e]
        assert len({v for x in m for v in x})==4
        sig=[signature(c,m) for c in cs]
        result=[]
        for mask in (1,2,3):
            si={i for i in range(2) if mask>>i&1};sel=[m[i] for i in si]
            raw=any(r>0 and len(a&si)==r for r,a,b in sig)
            exact=any(r>0 and len(a&si)==r and not b&si for r,a,b in sig)
            qn,qe,_=contract(n,es,sel);ql=sorted(map(len,cycles(qn,qe)))
            actual=any(power(l) for l in ql)
            assert exact==actual
            assert raw
            if which==0: assert actual==(mask!=3)
            else: assert actual
            result.append({'mask':mask,'raw':raw,'exact':exact,'quotient_cycles':ql})
        outcomes.append({'selected_branch':p+which,'matching':m,'subsets':result})
    return {'P':p,'N':n,'D':3*n-2*len(es),'cycles':sorted(map(len,cs)),'outcomes':outcomes}


def chain_control(p):
    t=3 if p%3==1 else 4;r=(p-t+2)//3
    assert r>=2 and p==3*r+t-2
    es=set();short=[];long=[];n=0
    for j in range(r):
        a,x,b,y,z=range(n,n+5);n+=5
        short.append([a,x,b]);long.append([a,z,y,b])
        es.update(edges_of((a,x,b,y,z)))
    connectors=[]
    for j in range(r-1):
        e=edge(short[j][-1],short[j+1][0]);es.add(e);connectors.append(e)
    close=[short[0][0]]+list(range(n,n+t-1))+[short[-1][-1]];n+=t-1
    close_edges=[edge(a,b) for a,b in zip(close,close[1:])];es.update(close_edges)
    m=connectors+[close_edges[0],close_edges[2]]
    cover={a for a,b in connectors}|{close[1],close[3]}
    assert len(m)==r+1==len(cover)
    assert len({v for e in m for v in e})==2*len(m)
    cs=cycles(n,es)
    assert len(cs)==r+2**r
    assert all(not power(len(c)) for c in cs)
    pent_edges=set().union(*(edges_of(c) for c in cs if len(c)==5))
    f=es-pent_edges
    assert f==set(connectors+close_edges)
    assert all(a in cover or b in cover for a,b in f)
    assert all(e in f for e in m)
    assert 5*len(m)>n and 26*len(m)>5*n
    assert max(map(len,adjacency(n,es)))==3
    for removed in range(n):
        remaining=set(range(n))-{removed};seen={next(iter(remaining))};todo=list(seen)
        adj=adjacency(n,es)
        while todo:
            v=todo.pop()
            for w in adj[v]-{removed}-seen:seen.add(w);todo.append(w)
        assert seen==remaining
    subset_checks=0
    for mask in range(1,1<<len(m)):
        sel=[m[i] for i in range(len(m)) if mask>>i&1]
        j=len(sel)-1
        route=[]
        for k in range(r):
            route.extend(long[k] if k<j else short[k])
        c=route+list(reversed(close))[1:-1]
        assert len(c)==len(set(c))==p+len(sel)
        assert edges_of(c)<=es and set(sel)<=edges_of(c)
        qn,qe,mp=contract(n,es,sel)
        q=[]
        for v in c:
            if not q or q[-1]!=mp[v]:q.append(mp[v])
        if q[0]==q[-1]:q.pop()
        assert len(q)==len(set(q))==p and edges_of(q)<=qe
        if p<=16: assert any(power(len(z)) for z in cycles(qn,qe))
        subset_checks+=1
    return {'P':p,'r':r,'t':t,'N':n,'D':3*n-2*len(es),
            'matching_number_F':len(m),'cycle_count':len(cs),
            'cycle_lengths':sorted(set(map(len,cs))),
            'all_nonempty_subsets_checked':subset_checks,
            'matching':m,'vertex_cover_F':sorted(cover),'edges':sorted(es)}


def main():
    report={'status':'PASS','chord_controls':[false_positive(p) for p in (8,16,32)],
            'maximum_matching_cube_controls':[chain_control(p) for p in (8,16,32)],
            'verifier_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    out=Path(__file__).with_name('matching_control_verification.json')
    out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'status':'PASS','chord_parameters':[8,16,32],
                     'maximum_matching_controls':[{k:v for k,v in x.items() if k not in ('edges','matching','vertex_cover_F')}
                        for x in report['maximum_matching_cube_controls']]},indent=2))


if __name__=='__main__':main()
