"""Packet 076: exact multi-excursion tests and boundary packing for packet 067.
Python 3 standard library. Run with python3 -I verify_boundary_joint.py.
"""
from itertools import combinations, product
from collections import Counter

POWERS = (4, 8, 16, 32, 64, 128, 256)
CLUSTERS = ((32,43), (42,45), (10,11), (16,17,18), (26,27,28))


def edge(g,a,b):
    assert a != b and b not in g[a]
    g[a].add(b); g[b].add(a)


def build():
    g = [set() for _ in range(46)]
    for a,n in ((0,7),(7,7),(14,5),(19,5),(24,5),(29,5),(34,5),(39,7)):
        for i in range(n): edge(g,a+i,a+(i+1)%n)
    for i,a in enumerate((14,19,24,29)):
        edge(g,(0,1,3,5)[i],a)
        if i < 3: edge(g,a+1,7+(0,2,5,6)[i])
    edge(g,30,34); edge(g,35,39); edge(g,41,13)
    return g


def validate(g,path,closed=False):
    assert len(set(path)) == len(path)
    assert all(b in g[a] for a,b in zip(path,path[1:]))
    if closed: assert path[0] in g[path[-1]] and len(path) in POWERS


def spectra(g):
    P = {}
    for a in range(len(g)):
        L = [{} for _ in g]; stack = [(a,1<<a,(a,))]
        while stack:
            v,used,path = stack.pop()
            L[v].setdefault(len(path)-1,path)
            for w in g[v]:
                if not used>>w&1: stack.append((w,used|1<<w,path+(w,)))
        for b in range(a+1,len(g)):
            for d,path in L[b].items():
                assert path[0] == a and path[-1] == b and len(path) == d+1
                validate(g,path)
            P[a,b] = L[b]
    return P


def allowed(g,P,l):
    return tuple(pair for pair,S in P.items()
                 if (l != 1 or pair[1] not in g[pair[0]])
                 and not any(q-l in S for q in POWERS))


def addpath(g,a,b,l):
    g = [r.copy() for r in g]; v = a
    for _ in range(l-1):
        w = len(g); g.append(set()); edge(g,v,w); v = w
    edge(g,v,b)
    return g


def cycle_hit(g):
    # Unrestricted simple-cycle search; a positive result is validated.
    for a in range(len(g)):
        stack = [(a,1<<a,(a,))]
        while stack:
            v,used,path = stack.pop()
            for w in g[v]:
                if w == a and len(path) in POWERS:
                    validate(g,path,True); return path
                if w > a and not used>>w&1:
                    stack.append((w,used|1<<w,path+(w,)))
    return None


def partition(ports,flags):
    active = [C for C,f in zip(CLUSTERS,flags) if f]
    return tuple(active+[(p,) for p in ports if not any(p in C for C in active)])


def radius7_bonus(parts,pairs):
    idx = {p:i for i,C in enumerate(parts) for p in C}
    adj = [set() for C in parts]
    for a,b in pairs:
        i,j = idx[a],idx[b]
        if i != j: adj[i].add(j); adj[j].add(i)
    unseen = set(range(len(parts))); best = 0; selected = []
    # Exhaust each connected component of the finite conflict graph.
    while unseen:
        todo = [unseen.pop()]; comp = []
        while todo:
            v = todo.pop(); comp.append(v)
            for w in adj[v]&unseen: unseen.remove(w); todo.append(w)
        mx = -1; choice = []
        for mask in range(1<<len(comp)):
            S = {v for i,v in enumerate(comp) if mask>>i&1}
            if any(adj[v]&S for v in S): continue
            weight = sum(1 if len(parts[v])==3 else 2 for v in S)
            if weight > mx: mx = weight; choice = sorted(S)
        best += mx; selected.extend(choice)
    assert not any(adj[v]&set(selected) for v in selected)
    assert best == sum(1 if len(parts[v])==3 else 2 for v in selected)
    return best,tuple(parts[v] for v in selected)


def main():
    g = build(); ports = tuple(i for i,r in enumerate(g) if len(r)==2)
    assert len(ports)==26 and max(map(len,g))==3 and not cycle_hit(g)
    P = spectra(g); assert len(P)==1035
    A = {l:allowed(g,P,l) for l in range(1,15)}
    pp = {l:tuple((a,b) for a,b in D if a in ports and b in ports) for l,D in A.items()}
    expect = {2:((32,43),),3:((42,45),),4:((10,11),),9:((16,17),(17,18),(26,27),(27,28)),10:((16,18),(26,28))}
    assert all(pp[l]==expect.get(l,()) for l in range(1,14))
    assert pp[14]==((16,17),(17,18),(21,22),(22,23),(26,27),(27,28),(31,32),(32,33),(36,37),(37,38),(42,43),(43,44),(44,45))
    print('all-vertex pair spectra:',len(P),'port pairs:',len(list(combinations(ports,2))))
    print('permitted short port paths:',expect,'length 14:',pp[14])

    # Distinct clusters cannot share an excursion vertex, by the proof.
    short = [(a,b,l) for l in range(2,14) for a,b in pp[l]]
    cluster = {p:i for i,C in enumerate(CLUSTERS) for p in C}
    forbidden_cluster_pairs = {(0,1),(0,2),(0,3),(0,4),(2,3),(2,4)}
    counts = Counter()
    for x,y in combinations(short,2):
        if cluster[x[0]]==cluster[y[0]]: continue
        assert not set(x[:2])&set(y[:2])
        h = addpath(addpath(g,*x),*y); route = cycle_hit(h)
        bad = tuple(sorted((cluster[x[0]],cluster[y[0]]))) in forbidden_cluster_pairs
        assert bool(route)==bad,(x,y,route)
        if route:
            assert len(route)==32
            counts['C32']+=1
        else: counts['negative']+=1
    assert counts=={'C32':14,'negative':16},counts
    print('joint distinct-cluster excursions:',dict(counts))

    # Packet 069 gives these radius-six bounds, conditional on primitive cubic.
    # Apply the stronger partition forced by actual short excursion existence.
    results = []
    for flags in product((False,True),repeat=5):
        if any(flags[i] and flags[j] for i,j in forbidden_cluster_pairs): continue
        parts = partition(ports,flags)
        assert sorted(p for C in parts for p in C)==list(ports)
        base = 46+sum({1:16,2:12,3:35}[len(C)] for C in parts)
        bonus,chosen = radius7_bonus(parts,pp[14])
        results.append((base+bonus,base,bonus,flags,chosen))
        print('active', ''.join(str(int(f)) for f in flags), 'radius6',base,'radius7 bonus',bonus,'total',base+bonus)
    assert len(results)==11 and min(x[1] for x in results)==416
    worst = min(results)
    assert worst[:4]==(446,416,30,(False,True,False,True,True)),worst
    print('primitive cubic lower bound:',worst[0])

    # Higher-degree ambient graphs: all vertices, not only ports, can receive edges.
    chords = A[1]
    assert chords==((5,13),(13,44),(35,43))
    for a,b in combinations(chords,2):
        route = cycle_hit(addpath(addpath(g,*a,1),*b,1))
        assert bool(route)==(a==(13,44) and b==(35,43))
        if route: assert len(route)==32
    safe = {k:tuple(p for p in ports if not any(p in pair for l in range(1,k+1) for pair in A[l])) for k in (1,2,3)}
    assert safe[3]==(4,6,8,10,11,17,22,27,40)
    r3 = set(safe[3])-{11}; r2 = set(safe[2])-set(safe[3]); r1 = {2,31,32,33,36,38}
    radii = {**dict.fromkeys(r3,3),**dict.fromkeys(r2,2),**dict.fromkeys(r1,1)}
    assert len(r3)==8 and len(r2)==8 and len(r1)==6
    assert set(radii)<=set(safe[1])
    for (a,r),(b,s) in combinations(radii.items(),2):
        assert all(tuple(sorted((a,b))) not in pp[l] for l in range(2,r+s+1))
    lower = 46+5*len(r3)+3*len(r2)+len(r1)
    tf = 46+7*len(r3)+3*len(r2)+len(r1)
    assert (lower,tf)==(116,132)
    print('arbitrary min-degree bounds:',lower,'triangle-free:',tf)
    print('safe radius3 ports:',sorted(r3),'radius2:',sorted(r2),'radius1:',sorted(r1))

if __name__=='__main__': main()
