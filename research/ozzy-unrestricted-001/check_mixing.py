"""Independent search through all connected regions up to size nine in packet 004."""
from collections import Counter, defaultdict
from pathlib import Path
import json
import sys

def bipartite(pairs):
    adj = defaultdict(set)
    for x,y in pairs:
        adj[x].add(y)
        adj[y].add(x)
    color = {}
    for x in adj:
        if x in color:
            continue
        color[x] = 0
        todo = [x]
        while todo:
            u = todo.pop()
            for v in adj[u]:
                if v in color and color[v] == color[u]:
                    return False
                if v not in color:
                    color[v] = 1-color[u]
                    todo.append(v)
    return True

def classify(g,k):
    # Group by length, keeping all possible interior sets.
    cut = [(u,x) for u in k for x in g[u]-k]
    by_level = defaultdict(lambda:defaultdict(set))
    for u,x in cut:
        todo = [(u,1<<u,1)]
        while todo:
            v,mask,d = todo.pop()
            for y in g[v]:
                if y in k:
                    if not mask >> y & 1:
                        todo.append((y,mask|(1<<y),d+1))
                elif (d+1) & d == 0:
                    assert x != y or d == 1
                    if x < y:
                        by_level[d+1][x,y].add(mask)
    assert by_level
    if len(by_level) > 1:
        return 'multiple levels'
    p, pairs = next(iter(by_level.items()))
    if not bipartite(pairs):
        return f'odd at {p}'
    masks = set().union(*pairs.values())
    if any(not a&b for a in masks for b in masks):
        return f'disjoint at {p}'
    assert p >= 8 and len(cut) >= 4 and len(k) >= 2*len(cut)
    return f'single at {p}'

def main():
    if not __debug__:
        raise ValueError("Run without -O")
    path = (Path(sys.argv[1]) if len(sys.argv) > 1 else
            Path(__file__).resolve().parents[1]/'boundary004'/'base_certificates.json')
    counts = Counter()
    for base in json.loads(path.read_text())['bases']:
        g = defaultdict(set)
        for u,v in base['edges']:
            g[u].add(v)
            g[v].add(u)
        assert len(g)==24 and all(len(n)==3 for n in g.values())
        layer = {frozenset((u,)) for u in g}
        for size in range(1,10):
            for k in layer:
                counts[classify(g,k)] += 1
            if size < 9:
                layer = {k|{y} for k in layer for u in k for y in g[u]-k}
    assert counts == {'disjoint at 2': 262, 'disjoint at 4': 14, 'multiple levels': 37337,
                      'odd at 2': 96, 'odd at 4': 62}
    print(dict(sorted(counts.items())))

if __name__ == '__main__':
    main()
