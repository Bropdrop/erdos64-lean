"""Independent finite checks for DROPS.md. Run with Python >=3.10."""
from collections import Counter
from itertools import chain
from functools import cache


def theta(t):
    a, i, j, q, b, d, f, z = range(t, t + 8)
    ordinary = {(a, i), (i, b), (b, z), (a, j), (j, d), (d, z),
                (a, q), (q, f), (f, z)}
    return ordinary, {(i, d), (j, f)}, (a, b, q)


def base():
    edges, wires, (a, b, q) = theta(0)
    return 8, edges, wires | {(-1, a), (q, b)}, [-1, a, 2, 6, 7, 5, 1, b, q]


def amplify(data):
    n, old_edges, old_wires, path = data
    edges = set(old_edges)
    wires = set()
    prefix = [-1]
    new = {}
    for v in sorted(set(chain.from_iterable(old_wires)) - {-1}):
        e, w, (a, b, q) = theta(n)
        edges.update(e)
        edges.add((v, q))
        wires.update(w)
        wires.add((prefix[-1], a))
        prefix.extend(n + j for j in (0, 2, 6, 7, 5, 1, 4))
        new[v] = q
        n += 8
    new[-1] = prefix[-1]
    for u, v in old_wires:
        wires.add((new[u], new[v]))
    for u, v in zip(path, path[1:]):
        if (u, v) in old_wires or (v, u) in old_wires:
            if u != -1:
                prefix.append(new[u])
            prefix.append(new[v])
        prefix.append(v)
    return n, edges, wires, prefix


def audit(data, k):
    n, e, w, p = data
    m = len(w)
    assert 3*n == 4*(7**(k+1)-1) and 2*m-1 == 7**(k+1)
    assert len(e) == 10*(n//8)-1 and 2*len(e) < 3*n
    assert len(set(chain.from_iterable(w))) == 2*m
    assert len(p) == n+1 and p[0] == -1 and set(p) == set(range(-1, n))
    norm = lambda a: {tuple(sorted(pair)) for pair in a}
    assert len(norm(e | w)) == len(e) + len(w)
    assert norm(w) <= norm(zip(p,p[1:])) <= norm(e | w)
    degree = Counter(chain.from_iterable(e | w))
    assert all(3 <= degree[i] <= 4 for i in range(n))
    M = 1 << (3*n).bit_length()
    P = 1 << (512*49**k-1).bit_length()
    center = P-1-2*(n-m)-(2*m-2)*M
    assert min(M, center) > k+2
    assert 2*n+(2*m-2)*(M-1)+(center-1) == P
    print('level', k, 'vertices', n, 'wires', m, 'sample P', P)


def escapes(data, max_cost):
    """Enumerate truncated-wire ends, allowing the opposite end earlier."""
    n, edges, wires, _ = data
    adj = [set() for _ in range(n+1)]
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    pair = {}
    for u, v in wires:
        pair[u] = v
        pair[v] = u
    counts = Counter()
    states = 0
    for end, far in sorted(pair.items()):
        if -1 in (end, far):
            continue  # breaking the root wire omits every other wire
        required = {i:j for i,j in pair.items() if i not in (end,far)}
        def bit(a):
            return 1 << (n if a == -1 else a)
        need = sum(bit(i) for i in required)
        neighbors = [sum(bit(j) for j in adj[i]) for i in range(n + 1)]
        for i,j in required.items():
            neighbors[i] |= bit(j)
        @cache
        def dfs(v, seen, crossed):
            nonlocal states
            states += 1
            if v == end:
                m = n + 1 - seen.bit_count()
                if m <= max_cost and need & seen == need:
                    return ((m, 1),)
                return ()
            if v in required and not crossed:
                u = required[v]
                return dfs(u, seen | bit(u), True) if not seen & bit(u) else ()
            # The end and all remaining required vertices must still be connected.
            left = need & ~seen | bit(end)
            found, todo = seen, neighbors[v] & ~seen
            while todo and left:
                i = todo.bit_length()-1
                found |= 1 << i
                todo = (todo | neighbors[i]) & ~found
                left &= ~found
            if left:
                return ()
            ways = Counter()
            for u in adj[v]:
                if seen & bit(u):
                    continue
                if u in required and seen & bit(required[u]):
                    continue
                for m,c in dfs(u, seen | bit(u), False):
                    ways[m] += c
            return tuple(ways.items())
        counts.update(dict(dfs(-1, bit(-1), False)))
        dfs.cache_clear()
    print('escape search states', states, 'counts by cost', dict(counts))
    return counts


if __name__ == '__main__':
    t = base()
    for k in range(5):
        audit(t,k)
        if k < 2:
            c = escapes(t,k+1)
            assert min(c) == k+1
        if k < 4:
            t = amplify(t)
