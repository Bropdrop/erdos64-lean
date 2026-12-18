"""Compressed endpoint orders. Test only genuine edges at marked sites."""
from collections import Counter
from itertools import combinations, product


def paths(g, u, v, lengths):
    todo = [(u, (u,))]
    while todo:
        w, p = todo.pop()
        if len(p) in lengths and v in g[w]:
            yield p + (v,)
        if len(p) < max(lengths):
            for a in g[w]:
                if a != v and a not in p:
                    todo.append((a,p+(a,)))


def theta(g, arms):
    for x,y in combinations((u for u in g if len(g[u]) >= 3),2):
        options = {k: [set(p[1:-1]) for p in paths(g,x,y,{k})] for k in set(arms)}
        for a,b,c in product(*(options[k] for k in arms)):
            if not (a&b or a&c or b&c):
                return True
    return False


def escape(g, E):
    order = tuple(g)
    seen = {order}
    todo = [order]
    while todo:
        p = todo.pop()
        for w in g[p[-1]] - {p[-2]}:
            i = p.index(w)+1
            if p[i] not in E:
                return True
            r = p[:i] + p[i:][::-1]
            if r not in seen:
                seen.add(r)
                todo.append(r)
    return False


def audit(m):
    count = Counter()

    def search(g,E):
        count['nodes'] += 1
        if escape(g,E):
            count['escape'] += 1
            return
        e = max((v for v in E if len(g[v]) < 3),default=None)
        if e is None:
            if m in (4,5) and theta(g,(3,3,3)):
                count['333'] += 1
            elif m == 5 and theta(g,(1,5,5)):
                count['155'] += 1
            else:
                raise AssertionError((E,g))
            return
        for w in sorted(set(g)-{e}-g[e]):
            if next(paths(g,e,w,{3,5,7} if m==6 else {3,7}),None):
                count['cycle'] += 1
                continue
            g[e].add(w)
            g[w].add(e)
            search(g,E)
            g[e].remove(w)
            g[w].remove(e)

    for gaps in product((1,2,3),repeat=m-1):
        E = {1+sum(gaps[:i]) for i in range(m)}
        g = {i:set() for i in range(2+sum(gaps))}
        for i in range(1,len(g)):
            if i in E or i-1 in E:
                g[i].add(i-1)
                g[i-1].add(i)
        search(g,E)
    print(m,dict(count))


if __name__=='__main__':
    for m in range(1,7):
        audit(m)
