"""Check the 16-edge extension by exposing only edges at path endpoints.

Labels 0..15 are the original path and -1 is the exceptional vertex.
Mode one keeps 15 and the first edge. Mode two keeps the first two edges.
In either mode y = -1 may occur only as the last vertex.
The only additional labeled vertex that the search needs is 16.
"""
from collections import Counter

def closes(g, u, v):
    todo = [(u, {u})]
    while todo:
        t, used = todo.pop()
        if len(used) in (3, 7, 15) and v in g[t]:
            return True
        if len(used) < 15:
            for w in g[t] - used - {v}:
                todo.append((w, used|{w}))
    return False

def paths(g, prefix):
    todo = [(prefix, set(range(prefix+1)))]
    while todo:
        t, used = todo.pop()
        if len(used) >= 15 and (prefix == 2 or 15 in used):
            yield t, used
        if t != -1 and len(used) < 17:
            for w in g[t] - used:
                todo.append((w, used|{w}))

def audit(prefix):
    seen = Counter()
    cuts = Counter()

    def visit(g):
        n = len(g)-1
        assert n <= 17
        seen[n, len(g[-1])] += 1
        low = {}
        for t, used in paths(g, prefix):
            k = len(used)-1
            if k == 16:
                cuts['extended'] += 1
                return
            if t != -1 and len(g[t]) < (3 if t < 16 or prefix == 2 else 2):
                low.setdefault(k, {}).setdefault(t, set(g)).intersection_update(used)
        if not low:
            raise AssertionError(('open branch',g))
        k = max(low)
        u = min(low[k])
        # At length 15 an edge leaving any such path would finish.
        # At length 14 a missing neighbor might be entirely fresh.
        if k == 15:
            choices = low[k][u]
        else:
            assert u < 16
            choices = set(g) | {n}
        for v in sorted(choices - g[u] - {u}):
            if prefix == 2 and v in (0,1) and len(g[v]) >= 2+v:
                cuts['degree'] += 1
                continue
            if v in g and closes(g,u,v):
                cuts['cycle'] += 1
                continue
            h = g.copy()
            h[u],h[v] = g[u] | {v},g.get(v,set()) | {u}
            visit(h)

    g = {v: {v-1,v+1} & set(range(16)) for v in range(16)}
    g[-1] = set()
    visit(g)
    print('Prefix', prefix, sum(seen.values()), sorted(seen.items()), cuts)

if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    audit(1)
    audit(2)
