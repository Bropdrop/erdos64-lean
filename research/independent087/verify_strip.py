"""Packet 087: exhaustive exact cycles of the two-vertex three-cut strip."""
from itertools import product


def strip(word):
    n = len(word) + 2
    adj = [set() for _ in range(2*n)]
    def edge(a, b):
        assert a != b and b not in adj[a]
        adj[a].add(b)
        adj[b].add(a)
    for i in range(n):
        edge(2*i, 2*i+1)
    # Incoming direct uses 0, incoming skip uses 1. For internal
    # blocks, bit 1 means outgoing direct also uses 0.
    for i, bit in enumerate('1' + word + '1'):
        d = int(bit == '0')
        if i+1 < n:
            edge(2*i+d, 2*(i+1))
        if i+2 < n:
            edge(2*i+1-d, 2*(i+2)+1)
    assert max(map(len, adj)) <= 3
    return adj


def witness(adj, length):
    # Enumerate simple paths with a least start vertex; accept closure.
    for s in range(len(adj)):
        path = [s]
        def dfs(v, seen):
            if len(path) == length:
                return tuple(path) if s in adj[v] else None
            for u in sorted(adj[v]):
                if u > s and not (seen >> u & 1):
                    path.append(u)
                    hit = dfs(u, seen | (1 << u))
                    path.pop()
                    if hit is not None:
                        return hit
            return None
        hit = dfs(s, 1 << s)
        if hit is not None:
            assert len(set(hit)) == length
            assert all(b in adj[a] for a,b in zip(hit, hit[1:]+hit[:1]))
            return hit
    return None


def main():
    expected = [2,3,3,3,3,1,0]
    for k, count in enumerate(expected, 1):
        survivors = []
        excluded = {4:0, 8:0, 16:0}
        for bits in product('01', repeat=k):
            w = ''.join(bits)
            adj = strip(w)
            for length in excluded:
                if length <= len(adj) and witness(adj,length):
                    excluded[length] += 1
                    break
            else:
                survivors.append(w)
        assert len(survivors) == count
        print(k, 2**k, excluded, survivors)
        if k == 3:
            assert survivors == ['001','010','100']
    # Three length-seven words not already excluded by a triple.
    for w in ('0010010','0100100','1001001'):
        adj = strip(w)
        hit = witness(adj,16)
        assert hit is not None
        print('16 witness', w, hit)
    # Check all 3-bit local obstructions directly, with exact witnesses.
    for w in ('000','011','101','110','111'):
        adj = strip(w)
        hit = witness(adj,4) or witness(adj,8)
        assert hit is not None
        print('local witness',w,hit)


if __name__ == '__main__':
    main()
