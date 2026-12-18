"""Exact endpoint tests on a path with 16 vertices. Python 3.10+, stdlib.
Any surviving branch is an assertion failure. Additional edges need
only be exposed when an endpoint has too small a degree.
"""
from collections import Counter

VERTICES = set(range(16))


def endpoints(g, start, length):
    """All endpoints of paths of exact edge length, with a fixed start."""
    todo = [(start, {start})]
    while todo:
        u, used = todo.pop()
        if len(used) == length+1:
            yield u
            continue
        for v in sorted(g[u]-used, reverse=True):
            todo.append((v, used|{v}))


def lengths(g, start, target):
    todo = [(start, {start})]
    while todo:
        u, used = todo.pop()
        if u == target:
            yield len(used)-1
        else:
            for v in g[u]-used:
                todo.append((v, used|{v}))


def initial():
    return {v: {v-1,v+1} & VERTICES for v in VERTICES}


def audit(fixed):
    visited = Counter()
    reasons = Counter()

    def visit(g, depth):
        if fixed and any(i in (3,7) for i in lengths(g,0,15)):
            reasons['short'] += 1
            return
        visited[depth] += 1
        # In fixed mode only edge 01 at the origin is ever needed.
        # Any edge to 0 from the other endpoint closes a 16-cycle.
        starts = (0,) if fixed else (0,15)
        u = next((v for t in starts for v in endpoints(g,t,15)
                  if len(g[v]) < (2 if v==0 else 3)), None)
        if u is None:
            raise AssertionError(('open branch',g))
        for v in VERTICES - g[u] - {u}:
            if not fixed and v==0 and len(g[0])==2:
                continue
            if any(i in (3,7,15) for i in lengths(g,u,v)):
                reasons['cycle'] += 1
                continue
            h = g.copy()
            h[u],h[v] = g[u]|{v},g[v]|{u}
            visit(h,depth+1)

    visit(initial(),0)
    print('Fixed start' if fixed else 'Either end',sum(visited.values()),
          sorted(visited.items()),reasons)


def control():
    # Witness that fixing the start unconditionally is too strong
    # for the local argument. It has a three-step alternative.
    g = initial()
    for u,v in [(0,5),(2,15),(3,11),(4,14),(10,15)]:
        assert not set(lengths(g,u,v)) & {3,7,15}
        g[u].add(v)
        g[v].add(u)
    ends = set(endpoints(g,0,15))
    assert ends and all(len(g[t])>=3 for t in ends)
    assert 3 in set(lengths(g,0,15))
    # Supply the missing incident edges to private leaves. The only
    # new vertices are leaves and none can extend at a reachable end.
    for u in range(1,16):
        if len(g[u])==2:
            g[16+u]={u}
            g[u].add(16+u)
    assert len(g[0])==2 and all(len(g[u])==3 for u in range(1,16))
    assert all(g[t]<=VERTICES for t in ends)
    assert not list(endpoints(g,0,16))
    print('Rooted control endpoints',sorted(ends))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    audit(False)
    audit(True)
    control()
