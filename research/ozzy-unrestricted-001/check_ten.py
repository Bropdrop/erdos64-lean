"""A 2^k - 1 terminal path of length at least 15 in the double theta.
No odd-cycle restrictions. Python 3.10+, standard library.
"""
from collections import Counter
from itertools import product
import sys

ARMS = ('AxrB', 'AzsB', 'ApqB', 'CyRD', 'CzSD', 'CPQD')
PORTS = 'ACrR'
CUBIC = 'ABCDpPrRsS'


def graph(arms):
    g = {}
    for arm in arms:
        for u, v in zip(arm, arm[1:]):
            g.setdefault(u,set()).add(v)
            g.setdefault(v,set()).add(u)
    return g


BASE = graph(ARMS)


def power(n):
    return n >= 2 and not n & (n-1)


def paths(g, a, b):
    todo = [a]
    while todo:
        p = todo.pop()
        if p[-1] == b:
            yield p
        else:
            todo.extend(p+v for v in g[p[-1]] if v not in p)


def close(g,u,radius):
    seen = {u}
    for _ in range(radius):
        seen = seen.union(*(g[v] for v in seen))
    return seen


def eligible(g,radius=7):
    return (close(g,'x',radius) & close(g,'y',radius)) - set('xy'+PORTS)


def room(g,v):
    return v not in 'xyz' and (v not in CUBIC or len(g[v]) < 3)


def attach(g,u,v):
    h = g.copy()
    h[u], h[v] = g[u]|{v}, g.get(v,set())|{u}
    return h


def insert(g,u,v):
    if not (room(g,u) and room(g,v)):
        return
    if any(power(len(p)) for p in paths(g,u,v)):
        return
    h = attach(g,u,v)
    if '--quotient' in sys.argv:
        f = {i:(s-set('xy')) | ({'w'} if s & set('xy') else set())
             for i,s in g.items() if i not in 'xy'}
        f['w'] = g['x']|g['y']
        if any(power(len(p)) for p in paths(f,u,v)):
            return
    else:
        for p in paths(h,'x','y'):
            if power(len(p)-1) and any(t not in BASE.get(s,()) for s,t in zip(p,p[1:])):
                return
    yield h


def link(g,p,target,left,f):
    u = p[-1]
    if left == 0 or u == target:
        if left == 0 and u == target:
            yield g,f
        return
    for v in sorted(g[u]-set(p+'xy')):
        yield from link(g,p+v,target,left-1,f)
    if room(g,u):
        for v in sorted(set(g)-g[u]-set(p+'xy')):
            if (v == target) == (left == 1):
                for h in insert(g,u,v):
                    yield from link(h,p+v,target,left-1,f)
        if left > 1:
            v = chr(256+f)
            assert v not in g
            yield from link(attach(g,u,v),p+v,target,left-1,f+1)


def both(g,v,f):
    for a,b,m in product('Ar','CR',(2,6)):
        for h,i in link(g,v,a,m,f):
            for n in (2,6):
                yield from link(h,v,b,n,i)


def reach(g,s,lengths):
    todo = [s]
    found = set()
    while todo:
        p = todo.pop()
        if len(p)-1 in lengths:
            found.add(p[-1])
        if len(p) <= max(lengths):
            todo.extend(p+v for v in g[p[-1]] if v not in p+'xy')
    return found


def missing(g):
    reachers = {s:reach(g,s,(2,6)) for s in PORTS}
    return eligible(g) - ((reachers['A']|reachers['r']) & (reachers['C']|reachers['R']))


def add_neighbor(g,u,f):
    assert len(g[u]) < 3 and room(g,u)
    for v in sorted(set(g)-g[u]-{u}):
        for h in insert(g,u,v):
            yield h,f
    v = chr(256+f)
    assert v not in g
    h = attach(g,u,v)
    if v in missing(h):
        yield from both(h,v,f+1)
    else:
        yield h,f+1


def distinct(branches):
    seen = set()
    for g,f in branches:
        key = frozenset(u+v for u in g for v in g[u] if u<v)
        if key not in seen:
            seen.add(key)
            yield g,f


def search():
    levels, found = Counter(), Counter()
    def visit(g,f,depth):
        levels[depth] += 1
        sites = eligible(g)
        if len(g)>=17 and any(reach(g,s,(14,)) & sites for s in PORTS):
            found[depth] += 1
            return
        near = eligible(g,6)-set(BASE)
        for u in list('pPsSrRqQ')+sorted(near,key=lambda u:(-len(g[u]),u)):
            if len(g[u]) < 3:
                for h,i in distinct(add_neighbor(g,u,f)):
                    visit(h,i,depth+1)
                return
        for u in sorted(missing(g)):
            for h,i in distinct(both(g,u,f)):
                visit(h,i,depth+1)
            return
        raise AssertionError(('unresolved branch',g))
    visit(BASE,0,0)
    print('Nodes',sum(levels.values()),sorted(levels.items()))
    print('Length 14',sum(found.values()),sorted(found.items()))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    search()


def radius_six_control():
    # Saturate every vertex at distance at most six from BOTH terminals.
    arms = ARMS + ('rs','RS','pa','Pb','qc','Qd','ae','af','bg','bh')
    arms += tuple(chr(256+2*i)+v+chr(257+2*i) for i,v in enumerate('cdefgh'))
    g = graph(arms)
    local = close(g,'x',6) & close(g,'y',6)
    assert len(g)==35 and len(local)==23
    assert all(len(g[v]) == (2 if v in 'xy' else 3+(v=='z')) for v in local)
    assert not (eligible(g,6) & missing(g))
    assert not any(reach(g,s,(14,30)) & eligible(g,6) for s in PORTS)
    assert any(reach(g,s,(14,)) & eligible(g,7) for s in PORTS)
    assert not any(power(len(p)) for u in g for v in g[u] if u<v
                   for p in paths(g,u,v) if len(p)>2)
    def terminal_paths(h):
        return {p for p in paths(h,'x','y') if power(len(p)-1)}
    assert terminal_paths(g)==terminal_paths(BASE)
    print('Radius-six control',len(g),'vertices,',len(local),'in both balls')


if __name__ == '__main__':
    radius_six_control()
