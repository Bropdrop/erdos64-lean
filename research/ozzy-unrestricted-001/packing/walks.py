"""Exact polynomial and graph controls for the no-six-cycle argument."""
if not __debug__:
    raise RuntimeError("run with assertions enabled")


def plus(a,b,scale=1):
    return [x + scale*y for x,y in zip(a,b,strict=True)]


# Literals in ascending degree. The leading coefficient is included.
I = [1]+[0]*16
X = [0,1]+[0]*15
F = [I,X,[-3,0,1]+[0]*14]
for k in range(3,17):
    F.append(plus([0]+F[-1][:-1], F[-2], -2))


def Q(k):
    out = F[k]
    for j in range(0,k,2):
        out = plus(out,F[j],-1)
    return out


Y = Q(8)
assert Y[:9] == [32,0,-128,0,80,0,-16,0,1] and not any(Y[9:])
square = [sum(Y[j]*Y[k-j] for j in range(k+1)) for k in range(17)]
assert square == plus(Q(16),I,512)
assert sum(a*3**i for i,a in enumerate(Y)) == 257
print("Q8^2 = Q16 + 512, Q8(3) = 257, exact integer coefficients")


def trace_test(graph, girth):
    # Direct edge-by-edge count of cyclically nonbacktracking walks,
    # independently of the vertex recurrence below.
    n = len(graph)
    assert all(len(row) == 3 and all(i in graph[j] and i!=j for j in row)
               for i,row in enumerate(graph))
    cyclic = [0]*17
    simple16 = 0
    def walk(path):
        nonlocal simple16
        now = len(path)-1
        if path[0]==path[-1] and path[1]!=path[-2]:
            cyclic[now] += 1
            if now==16 and len(set(path[:-1]))==16:
                simple16 += 1
        if now < 16:
            for y in graph[path[-1]]:
                if y != path[-2]:
                    walk(path+[y])
    for a in range(n):
        for b in graph[a]:
            walk([a,b])
    assert next(k for k,v in enumerate(cyclic) if v) == girth
    traces = [0]*17
    sumsq = 0
    for a in range(n):
        def step(row):
            return [sum(row[x] for x in g) for g in graph]
        start = [int(a==i) for i in range(n)]
        rows = [start,step(start)]
        for k in range(2,17):
            rows.append(plus(step(rows[-1]),rows[-2], -3 if k==2 else -2))
            traces[k] += rows[-1][a]
        y = rows[8]
        for k in (0,2,4,6):
            y = plus(y,rows[k], -1)
        assert sum(y)==257
        if girth>8:
            assert y[a]==-1
        sumsq += sum(x*x for x in y)
    for k in range(2,17,2):
        assert cyclic[k] == traces[k] - sum(traces[2:k:2])
    assert sumsq == 511*n + cyclic[16]
    assert simple16 == cyclic[16] if girth>8 else simple16 < cyclic[16]
    print(n,"vertices, girth",girth,"cyclic NB16",cyclic[16],"simple rooted directed",simple16)


# Complete bipartite graph K3,3 and the Heawood and Harries graphs.
trace_test([{j for j in range(6) if (i+j)%2} for i in range(6)],4)
heawood = [set() for _ in range(14)]
for i in range(7):
    for j in (i,(i+1)%7,(i+3)%7):
        heawood[i].add(7+j)
        heawood[7+j].add(i)
trace_test(heawood,6)
offsets = [-29,-19,-13,13,21,-27,27,33,-13,13,19,-21,-33,29] * 5
trace_test([{(i-1)%70,(i+1)%70,(i+k)%70} for i,k in enumerate(offsets)],10)
