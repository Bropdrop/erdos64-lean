"""Finite relaxed search in STRICT.md. Python standard library only."""

from itertools import combinations, product


def cases():
    for d in range(1, 4):
        for a,b in product(range(d,7), repeat=2):
            if min(a,b)>=6 or (d==1 and min(a,b)==1) or abs(a-b)>min(d,3-d):
                continue
            yield d,a,b
    for d in (4,5):
        yield d,d,d


def check(d,a,b):
    # z=0, X_i=i (1..a), Y_j=-j (1..b+1).
    x,y,z=a,-b-1,0
    adj={u:set() for u in range(y,x+1)}
    for u in range(y,x):
        adj[u].add(u+1)
        adj[u+1].add(u)
    lo={x:{y:d,z:a},y:{x:d,z:b},z:{x:a,y:b}}
    hi={x:{y:a+b+1,z:d+b+1},y:{x:a+b+1,z:d+a+1},z:{x:d+b+1,y:d+a+1}}
    def valid():
        def paths(u,h):
            if u!=start and u in lo and not (lo[start][u]<=h<=hi[start][u]):
                return False
            used.add(u)
            for v in adj[u]:
                if v not in used and not paths(v,h+1):
                    return False
            used.remove(u)
            return True
        def cycles(u,h):
            if h in (3,7) and start in adj[u]:
                return False
            if h>=7:
                return True
            used.add(u)
            for v in adj[u]:
                if v>start and v not in used and not cycles(v,h+1):
                    return False
            used.remove(u)
            return True
        used=set()
        for start in lo:
            if not paths(start,0):
                return False
        for start in range(y,x+1):
            if not cycles(start,0):
                return False
        return True

    def attach(edges,offset):
        for u,v in edges:
            if u>x: u+=offset
            if v>x: v+=offset
            adj.setdefault(u,set()).add(v)
            adj.setdefault(v,set()).add(u)
    def detach(edges,offset):
        for u,v in edges:
            if u>x: u+=offset
            if v>x: v+=offset
            adj[u].remove(v)
            adj[v].remove(u)
            if not adj[u]: del adj[u]
            if not adj[v]: del adj[v]

    def candidates():
        for i,j in product(range(1,a+1),range(1,b+2)):
            yield ((i,-j),)
        for j in range(1,b):
            yield ((-j,-j-2),)
        for ni,nj in ((1,2),(2,1),(2,2)):
            for ii,jj in product(combinations(range(1,a+1),ni),combinations(range(1,b+2),nj)):
                if (ni==2 and ii[1]-ii[0]<3) or (nj==2 and jj[1]-jj[0]<3):
                    continue
                ls=ii+tuple(-j for j in jj)
                # Straight length limits for each pair of leaves.
                def permitted(i,j,c):
                    if i>0 and j>0:
                        return abs(i-j)==c
                    if i<0 and j<0:
                        return c<=abs(i-j)<=c+1
                    if i<0:i,j=j,i
                    j=-j
                    return i+c+(b+1-j)<=a+d+1 and j+c+(a-i)<=b+d+1
                for sides in ([(0,0,0)] if len(ls)==3 else [(0,0,0,0),(0,0,1,1),(0,1,0,1),(0,1,1,0)]):
                    for middle in (range(1,d+1) if max(sides) else [0]):
                        for arms in product(range(1,d+1),repeat=len(ls)):
                            if not all(permitted(ls[i],ls[j],arms[i]+arms[j]+middle*(sides[i]!=sides[j]))
                                       for i,j in combinations(range(len(ls)),2)):
                                continue
                            edges=[(u,u+1) for u in range(x+1,x+1+middle)]
                            top=x+1+middle
                            for v,arm,s in zip(ls,arms,sides):
                                u=x+1+s*middle
                                for _ in range(arm-1):
                                    top+=1
                                    edges.append((u,top))
                                    u=top
                                edges.append((u,v))
                            yield tuple(edges)

    choices={u:[] for u in range(y,x+1) if u}
    retained=0
    for edges in candidates():
        attach(edges,0)
        if valid():
            retained+=1
            for v in choices:
                if len(adj[v])>1+(v not in (x,y)):
                    choices[v].append(edges)
        detach(edges,0)
    visits=0
    def complete():
        nonlocal visits
        visits+=1
        missing=[v for v in choices if len(adj[v])==1+(v not in (x,y))]
        if not missing:
            raise AssertionError((d,a,b,adj))
        for edges in choices[min(missing,key=lambda v:len(choices[v]))]:
            offset=max(adj)-x
            attach(edges,offset)
            if max(len(adj[x]),len(adj[y]))<=2:
                if valid():
                    complete()
            detach(edges,offset)
    complete()
    return retained,visits


if __name__=='__main__':
    checked=list(cases())
    print("d a b retained visits")
    for d,a,b in checked:
        print(d,a,b,*check(d,a,b),flush=True)
    print(len(checked),"skeletons. No survivor.")
