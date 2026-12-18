"""Short shifted paths from the terminals. Python 3.10+, standard library.
Run without -O. A failed or incomplete search raises, never certifies.
"""
import argparse
from collections import Counter
from itertools import islice

# In each list of contacts the first and third neighbor x, the others y.
# The third field lists sites that may not be raised above degree three.
DATA = [
    (('xambyd54321cx',), 'abcd', 'ambd54321c', 'm'),
    (('cxambyd','c12345d','c67890d'), 'abcd', 'ambdc', 'm'),
    (('AxrB','AzsB','ApqB','CyRD','CzSD','CPQD'), 'ACrR', 'rRsSpPABCD', 'B')
]


def graph(strings):
    g = {}
    for row in strings:
        for u,v in zip(row,row[1:]):
            g.setdefault(u,set()).add(v)
            g.setdefault(v,set()).add(u)
    return g


def paths(g,a,b):
    todo = [a]
    while todo:
        p = todo.pop()
        if p[-1] == b:
            yield p
        else:
            todo.extend(p+u for u in g[p[-1]] if u not in p)


def power(n):
    return n >= 2 and not n & (n-1)


def close(g,u):
    seen = {u}
    for _ in range(6):
        seen = seen.union(*(g[v] for v in seen))
    return seen


def control():
    """19 vertices. Independent check directly from cycles and terminal paths."""
    g = graph(DATA[0][0]+('mEFGH1','H5','GJ3','ELKH'))
    lengths = Counter(len(p) for u in g for v in g[u] for p in paths(g,u,v)
                      if len(p)>=3 and min(p)==p[0] and p[1]<p[-1])
    assert lengths == {6:4,9:4,10:3,11:2,12:1,13:8,14:2,18:2}
    assert {p for p in paths(g,'x','y') if power(len(p)-1)} == {'xamby','xc12345dy'}
    for v in set(g)-set('xyabcd'):
        for t,other in ('xy','yx'):
            assert any(len(p) in (4,8) and other not in p for p in paths(g,t,v))
    assert len(g)==19 and sum(max(0,3-len(g[v])) for v in g)==12
    print('Control, cycle counts', sorted(lengths.items()))


def run(idx, quotient=False):
    strings, ports, cubic, root = DATA[idx]
    base = graph(strings)
    a,b,c,d = ports
    assert base['x']=={a,c} and base['y']=={b,d}
    pairs = [(a,b),(c,d),(a,d),(c,b)]
    counts, blocked = Counter(), Counter()

    def room(v,g):
        return v not in 'xy' and (v not in cubic or len(g[v]) < 3)

    def bad_edge(g,h,u,v):
        if quotient:
            # Independent check of the insertion. Merge x,y in the graph
            # before uv. A new dyadic cycle must use the edge uv.
            f = {i:(s-set('xy')) | ({'w'} if s & set('xy') else set())
                 for i,s in g.items() if i not in 'xy'}
            f['w'] = g['x']|g['y']
            return any(power(len(p)) for p in paths(f,u,v))
        return any(power(len(q)-1) and any(t not in base.get(s,()) for s,t in zip(q,q[1:]))
                   for q in paths(h,'x','y'))

    def extend(g,p,dest,left,fresh,small):
        """Finish p in K. Try an old edge, a chord or one new vertex.
        small tracks the shortest odd cycle so far, capped at 99.
        """
        u = p[-1]
        if not left:
            if u == dest:
                yield g,p,fresh,small
            return
        if u == dest:
            return
        for v in sorted(g[u]-set(p+'xy')):
            yield from extend(g,p+v,dest,left-1,fresh,small)
        if not room(u,g):
            return
        for v in sorted(set(g)-g[u]-set(p+'xy')):
            if (v == dest) != (left == 1) or not room(v,g):
                continue
            odd = small
            for q in paths(g,u,v):
                n = len(q)  # vertex count of q = length after adding uv
                if power(n) or (n%2 and n+odd<=16):
                    break
                if n%2:
                    odd = min(n,odd)
            else:
                h = g.copy()
                h[u], h[v] = g[u]|{v}, g[v]|{u}
                if bad_edge(g,h,u,v):
                    continue
                yield from extend(h,p+v,dest,left-1,fresh,odd)
        if left > 1:
            v = chr(256+fresh)
            assert v not in g
            h = g.copy()
            h[u], h[v] = g[u]|{v}, {u}
            yield from extend(h,p+v,dest,left-1,fresh+1,small)

    def both(g,z,f,odd):
        for u,v in pairs:
            for m in (2,6):
                for h,_,i,j in extend(g,z,u,m,f,odd):
                    for n in (2,6):
                        for k,_,t,o in extend(h,z,v,n,i,j):
                            yield k,t,o

    def missing(g):
        def reach(u):
            todo = [u]
            found = set()
            while todo:
                p = todo.pop()
                if len(p) in (3,7):
                    found.add(p[-1])
                if len(p)<7:
                    todo.extend(p+v for v in g[p[-1]] if v not in p+'xy')
            return found
        seen = {u:reach(u) for u in ports}
        done = set.union(*(seen[u]&seen[v] for u,v in pairs))
        return (close(g,'x') & close(g,'y')) - set(ports+'xy') - done

    def no_third_edge(g,u,f,odd):
        # A possible chord is enough to abandon this pruning test.
        if len(g[u])!=2:
            return False
        for v in set(g)-g[u]-{u}:
            if next(extend(g,u,v,1,f,odd),None) is not None:
                return False
        t = chr(256+f)
        assert t not in g
        h = g.copy()
        h[t], h[u] = {u}, g[u]|{t}
        assert t in close(h,'x') & close(h,'y')
        return next(both(h,t,f+1,odd),None) is None

    def exclude(g,f,odd,depth):
        counts[depth] += 1
        if idx == 0 and depth >= 2:
            for u in '24':
                if no_third_edge(g,u,f,odd):
                    blocked[u] += 1
                    return
        opts = missing(g)
        if not opts or depth>=4:
            raise AssertionError(('open branch',idx,depth,opts,g))
        # Probe only to choose the next site. Never truncate a selected list.
        best = None
        for k in sorted(opts,key=lambda v:(-len(g[v]),v)):
            cand = list(islice(both(g,k,f,odd), len(best) if best else 50))
            if not cand:
                return
            if not best or len(cand)<len(best):
                best,loc = cand,k
            if len(best)==1:
                break
        if len(best)==50:
            best = both(g,loc,f,odd)
        for h,i,j in best:
            exclude(h,i,j,depth+1)

    assert root in missing(base)
    for g,f,odd in both(base,root,0,99):
        exclude(g,f,odd,1)
    print('Shape',idx+1,'levels',sorted(counts.items()),'third-edge exclusions',sorted(blocked.items()),flush=True)
    assert counts == ({1:26,2:19,3:6},{1:29,2:4},{})[idx]
    assert blocked == ({'2':10,'4':1} if idx==0 else {})


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quotient',action='store_true',help='test added edges in H/(x=y)')
    args = parser.parse_args()
    control()
    for i in range(3):
        run(i,args.quotient)
