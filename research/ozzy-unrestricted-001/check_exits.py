"""Small direct test on the two six-cycle theta blocks. Standard library only.

Each unused edge with both ends on the union is a chord. Every exterior
return is a path with all interior vertices off the union. Common labels
across the two blocks denote the same vertex.
"""
from collections import defaultdict
from itertools import combinations

ARMS = ('AxrB', 'AzsB', 'ApqB', 'CyRD', 'CzSD', 'CPQD')
MAJOR = 'rsqRSQ'
PORTS = MAJOR + 'pP'
CUBIC = 'rsRS'  # p,P,q,Q may all have higher degree in the finite test


def graph(chords=()):
    adj = defaultdict(set)
    for arm in ARMS + tuple(chords):
        for a, b in zip(arm, arm[1:]):
            adj[a].add(b)
            adj[b].add(a)
    return adj


def paths(adj, a, b):
    todo = [a]
    while todo:
        path = todo.pop()
        if path[-1] == b:
            yield path
        else:
            todo.extend(path + v for v in adj[path[-1]] if v not in path)


def power(n):
    return n >= 2 and not n & (n-1)


def forbidden(adj, a, b, length):
    """Insert an a,b path of given length with fresh interior vertices.

    Test precisely the cycles and terminal paths using that insertion.
    """
    for p in paths(adj, a, b):
        n = length + len(p) - 1
        if n >= 4 and power(n):
            return True
    for i,j in ((a,b), (b,a)):
        suffixes = [(set(p), len(p)-1) for p in paths(adj, y, j)]
        for p in paths(adj, x, i):
            for used, n in suffixes:
                if power(len(p)-1 + length + n) and used.isdisjoint(p):
                    return True
    return False


x,y = 'xy'


def survives(chords):
    # Insert the chords one at a time. Every newly formed forbidden cycle
    # or dyadic terminal path first appears upon insertion of its last chord.
    adj = graph()
    for a,b in chords:
        if any(v in CUBIC and len(adj[v]) >= 3 for v in (a,b)):
            return False
        if forbidden(adj, a, b, 1):
            return False
        adj[a].add(b)
        adj[b].add(a)
    return True


def test_exits(chords, allowed_ports):
    adj = graph(chords)
    # A cubic vertex with both block edges and one chord has no exit.
    sites = [v for v in allowed_ports if v not in CUBIC or len(adj[v]) < 3]
    count = 0
    for a,b in combinations(sites,2):
        for length in (2,4,8):
            assert forbidden(adj, a, b, length), (chords, a,b,length)
            count += 1
    return count


def main():
    if not __debug__:
        raise RuntimeError('Run without -O')
    adj = graph()
    candidates = [a+b for a,b in combinations(PORTS,2) if b not in adj[a]]
    assert len(candidates) == 26
    singles = [e for e in candidates if survives([e])]
    assert set(singles) == {a+b for a,b in combinations(MAJOR,2)} | {'pP'}
    pairs = [e for e in combinations(singles,2) if survives(e)]
    assert pairs == [('rs','RS'), ('rq','RQ'), ('rq','SQ'),
                     ('sq','RQ'), ('sq','SQ')]
    # A surviving triple would have to contain three surviving pairs.
    assert not any(all(pair in pairs for pair in combinations(triple,2))
                   for triple in combinations(singles,3))
    print('candidates',len(candidates),'singles',len(singles),'pairs',pairs)
    print('short exits on the six sites',test_exits((),MAJOR))
    print('short exits with two chords',sum(test_exits(e,PORTS) for e in pairs))


if __name__ == '__main__':
    main()
