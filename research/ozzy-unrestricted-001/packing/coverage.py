"""Try to retain known full targets under the reader's local reductions.

Only forbidden-cycle cuts and packing are disabled here. Pick arbitrary
pivots, continue until saturated and actually perform the twin swaps.
"""
from collections import Counter
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("enable assertions")

rng = Random(133)
stats = Counter()


def exercise(blocks, ring_size):
    v = len(blocks)
    at = {p:{i for i,B in enumerate(blocks) if p in B} for p in range(v)}
    assert all(len(row)==3 for row in at.values())
    assert all(len(B)==3 for B in blocks)
    assert all(len(A & B)<=1 for A,B in combinations(blocks,2))
    def extend(xs,used):
        if len(xs)==ring_size:
            a,b = xs[-1],xs[0]
            for i in sorted(at[a] & at[b] - set(used)):
                yield xs,used+[i]
        else:
            for i in sorted(at[xs[-1]] - set(used)):
                for x in sorted(blocks[i] - set(xs)):
                    yield from extend(xs+[x],used+[i])

    def retained(xs,ordered):
        labels = xs[:]
        for i in ordered:
            b, = blocks[i]-set(xs)
            labels.append(b)
        assert len(set(labels)) == 2*ring_size
        used = set(ordered)
        if ring_size==3:
            d, = at[labels[0]]-used
            labels.extend(sorted(blocks[d]-set(labels)))
            normalized = tuple(sorted(labels.index(y) for y in blocks[d]))
            assert normalized in ((0,4,6),(0,6,7))
            root = 1 if normalized==(0,4,6) else 2
            used.add(d)
        else:
            root = 3
        def snapshot():
            return {i:frozenset(labels.index(x) for x in blocks[i]) for i in used}
        while len(used)<v:
            p = rng.choice([i for i,x in enumerate(labels) if at[x]-used])
            stats["pivots"] += 1
            stats["pivots64"] += p==64
            point = labels[p]
            lower = -1
            while at[point]-used:
                m = len(labels)
                pos = {x:i for i,x in enumerate(labels)}
                def key(i):
                    return min([pos[x] for x in blocks[i]-{point} if x in pos]+[m])
                chosen = min(sorted(at[point]-used), key=key)
                # Eligibility uses only present incidence. No future block
                # is needed to identify a class of interchangeable twins.
                hist = [at[x] & used for x in labels]
                elig = [i for i in range(lower+1,m)
                        if i!=p and len(hist[i])<3 and not hist[i] & hist[p]]
                kept = [i for i in elig if len(hist[i])!=1 or
                        all(hist[j]!=hist[i] for j in elig if j<i)]
                for x in sorted(blocks[chosen]-{point}):
                    if x in pos and pos[x] not in kept:
                        i = pos[x]
                        assert i in elig and len(hist[i])==1
                        j = next(j for j in kept if hist[j]==hist[i])
                        assert lower < j < i and labels[j] not in blocks[chosen]
                        before = snapshot()
                        labels[i],labels[j] = labels[j],labels[i]
                        assert before==snapshot() and labels[p]==point
                        stats["swaps"] += 1
                labels.extend(sorted(blocks[chosen]-set(labels)))
                q,r = sorted(labels.index(x) for x in blocks[chosen]-{point})
                assert lower < q < r < v and (q in kept or q==m)
                assert r in kept or r==m or (q,r)==(m,m+1)
                assert all(key(i)>lower for i in at[point]-used)
                lower = q
                used.add(chosen)
                stats["steps"] += 1
                stats["continued"] += bool(at[point]-used)
        assert len(labels)==v and len(used)==v and all(at[x]<=used for x in labels)
        return root

    rings = [(xs,ids) for x in range(v) for xs,ids in extend([x],[])]
    # One hundred ordered rings per root suffice to stress the scheduler.
    rng.shuffle(rings)
    byroot = Counter()
    for xs,ids in rings:
        if ring_size==3:
            unused, = at[xs[0]] - set(ids)
            kind = 1 if (blocks[ids[1]] - set(xs)) & blocks[unused] else 2
        else:
            kind = 3
        if byroot[kind]<100:
            assert retained(xs,ids)==kind
            byroot[kind] += 1
    assert set(byroot)==({3} if ring_size==5 else {1} if v==7 else {1,2})
    print("side",v,"ordered rings",len(rings),"targets retained",dict(sorted(byroot.items())))


for n in (7,8,11,64,65,66,67,68):
    exercise([{i,(i+1)%n,(i+3)%n} for i in range(n)],3)
offsets = [-29,-19,-13,13,21,-27,27,33,-13,13,19,-21,-33,29] * 5
exercise([{((i-1)%70)//2,((i+1)%70)//2,((i+offsets[i])%70)//2}
          for i in range(1,70,2)],5)
assert min(stats[k] for k in ("pivots64","swaps","continued"))>0
print(dict(stats))
