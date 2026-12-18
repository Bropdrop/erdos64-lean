"""All exterior pairings and exclusions for four local comparisons."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations as choose
from copy import deepcopy
import sys

ports='rsqpRSQP'


def graph(*arms):
    G=defaultdict(set)
    for arm in arms:
        for a,b in zip(arm,arm[1:]):
            G[a].add(b)
            G[b].add(a)
    return G


def paths(G,a,b):
    todo=[a]
    while todo:
        path=todo.pop()
        if path[-1]==b:
            yield path
        else:
            todo.extend(path+v for v in G[path[-1]] if v not in path)


F=graph('AwrB','AzsB','ApqB','CwRD','CzSD','CPQD')
H=graph('AxrB','AzsB','ApqB','CyRD','CzSD','CPQD')


def candidate(i,swap):
    if swap:
        rows=['Qj','qi','RSQ','rqj','rsi',i.upper()+'ij']
    else:
        rows=['qi','Qj','rsq','RQi','RSj',i+'ij']
    return graph(*(r+c for r,s in zip('PpABCD' if swap else 'pPABCD',rows) for c in s))


def dyadic(n):
    return n>=4 and not n&(n-1)


@cache
def pairings(s):
    if not s:
        return [()]
    return [((s[0],b),)+rest for i,b in enumerate(s[1:],1)
            for rest in pairings(s[1:i]+s[i+1:])]


def table(G):
    # Follow prescribed exterior pairs in any order and orientation, always
    # connecting consecutive pairs via simple, mutually disjoint local paths.
    bit={v:1<<k for k,v in enumerate(sorted(G))}
    def mask(seq):
        return sum(bit[v] for v in seq)
    routes={a+b:[(mask(p[1:-1]),len(p)-1) for p in paths(G,a,b)]
            for a in ports for b in ports if a!=b}
    out={}
    for d in (2,4,6,8):
        for sites in choose(ports,d):
            reserves=''.join(z for z in 'qQ' if z not in sites)
            for M in pairings(''.join(sites)):
                total=set()
                def visit(cur,used,rest,t):
                    if not rest:
                        for B,j in routes[cur+M[0][0]]:
                            if not used&B:
                                total.add((t+j,(used|B)&mask(reserves)))
                        return
                    for i,(a,b) in enumerate(rest):
                        tail=rest[:i]+rest[i+1:]
                        for u,v in [(a,b),(b,a)]:
                            for B,j in routes[cur+u]:
                                if not used&B:
                                    visit(v,used|B,tail,t+j)
                visit(M[0][1],mask(sites),M[1:],0)
                for h in range(len(reserves)+1):
                    for omit in choose(reserves,h):
                        out[''.join(a+b for a,b in M),''.join(omit)]={j for j,B in total if not mask(omit)&B}
    return out


def placements(M,W):
    # Insert internally visited ports into the oriented exterior paths.
    pairs=tuple(M[i:i+2] for i in range(0,len(M),2))
    def go(P,w):
        if not w:
            yield P
            return
        for k,p in enumerate(P):
            for j in range(1,len(p)):
                yield from go(P[:k]+(p[:j]+w[0]+p[j:],)+P[k+1:],w[1:])
    yield from go(pairs,W)


def compositions(n,k):
    if k==1:
        if n>0:
            yield (n,)
    else:
        for i in range(1,n-k+2):
            for t in compositions(n-i,k-1):
                yield (i,)+t


def edge(a,b):
    return ''.join(sorted((a,b)))


def allowed(edges,lengths,chords):
    # Add the chosen chords and exterior paths to both old graphs, rejecting
    # a new dyadic cycle immediately as its last edge is inserted.
    for T in (F,H):
        g=deepcopy(T)
        def insert(a,b):
            if b in g[a] or any(dyadic(len(p)) for p in paths(g,a,b)):
                return False
            g[a].add(b)
            g[b].add(a)
            return True
        for a,b in chords:
            if not insert(a,b):
                return False
        for j,((a,b),n) in enumerate(zip(edges,lengths)):
            if n==1:
                if edge(a,b) not in chords:
                    return False
            else:
                line=a+''.join(chr(500+20*j+i) for i in range(n-1))+b
                if not all(insert(u,v) for u,v in zip(line,line[1:])):
                    return False
        if any(len(g[z])>3 for z in 'rsRSpP'):
            return False
    return True


def short_possible(gaps,chords):
    for (M,W),totals in gaps.items():
        for d in totals:
            for target in (4,8):
                for state in placements(M,W):
                    edges=[(a,b) for p in state for a,b in zip(p,p[1:])]
                    for lengths in compositions(target-d,len(edges)):
                        if allowed(edges,lengths,chords):
                            return True
    return False


def main():
    if not __debug__:
        raise ValueError('Run without -O')
    a,b=table(F),table(H)
    assert len(a)==1300
    # From check_exits.py, exact possibilities for added chords.
    major='rsqRSQ'
    choices=[()]+[(edge(u,v),) for u,v in choose(major,2)]+[('Pp',)]
    choices += [tuple(edge(*v) for v in pair.split())
                for pair in ('rs RS','rq RQ','rq SQ','sq RQ','sq SQ')]
    remaining=set(choices)
    print('patch pairing reserved F-only-missing both-missing')
    for i in 'rs':
        for swap in (False,True):
            name=i.upper() if swap else i
            G=candidate(i,swap)
            assert len(G)==14 and sum(max(0,3-len(G[v])-int(v in ports)) for v in G)==2
            assert not any(dyadic(len(p)) for u in G for v in G[u] for p in paths(G,u,v))
            t=table(G)
            gaps={}
            for k in sorted(t):
                f=t[k]-a[k]
                either=f-b[k]
                if f:
                    print(name,k[0],k[1] or '-',','.join(map(str,sorted(f))),
                          ','.join(map(str,sorted(either))) or '-')
                if either:
                    assert len(k[0])<=6 and min(either)>=3 and max(either)<=11
                    gaps[k]=either
            fail={c for c in choices if short_possible(gaps,c)}
            # In a state without internally visited ports, any prescribed
            # chord at a cubic endpoint must be its exterior path.
            for c in remaining-fail:
                for (m,w),lengths in gaps.items():
                    if 11 not in lengths:
                        continue
                    assert not w
                    pairs={edge(*m[j:j+2]) for j in range(0,len(m),2)}
                    assert any(any(v in 'rsRSpP' and v in m for v in chord)
                               and chord not in pairs for chord in c), (name,c,m)
            remaining &= fail
            print(name,len(gaps),Counter(len(m)//2 for m,w in gaps),'short possible',sorted(fail),file=sys.stderr)
    assert not remaining,remaining


if __name__=='__main__':
    main()
