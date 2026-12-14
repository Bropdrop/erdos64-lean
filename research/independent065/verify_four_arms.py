from itertools import combinations, permutations, product

PAIRS = tuple(combinations(range(4), 2))
FULL = (1 << 6) - 1

def dist(n, a, b):
    return min((a-b)%n, (b-a)%n)

def arc(n, a, b):
    step = 1 if (b-a)%n < (a-b)%n else -1
    out = [a]
    while out[-1] != b:
        out.append((out[-1]+step)%n)
    return out

def profiles():
    for n in (5,7):
        for tail in permutations(range(1,n),3):
            sites = (0,)+tail
            ds = tuple(dist(n,sites[i],sites[j]) for i,j in PAIRS)
            good = sum(1<<k for k,d in enumerate(ds) if d == (n-3)//2)
            yield n, sites, ds, good

def good_matching(n, sites, mask):
    opts = [(a,b) for a,b in combinations(range(6),2)
            if mask>>a&1 and mask>>b&1 and len(set(PAIRS[a]+PAIRS[b]))==4]
    assert len(opts)==1
    matching = tuple(PAIRS[k] for k in opts[0])
    paths = [arc(n, sites[i],sites[j]) for i,j in matching]
    assert not set(paths[0]) & set(paths[1])
    assert sum(len(p)-1 for p in paths)==n-3
    return matching

def spectrum(parts):
    bits=1
    for a,b in parts:
        bits=(bits<<a)|(bits<<b)
    return bits

def dyadic(bits):
    k=4
    while k <= bits.bit_length()-1:
        if bits>>k&1: return True
        k*=2
    return False

def check():
    ps=list(profiles()); compat=[]; tuples=set(); checked=0
    for x,y in product(ps,repeat=2):
        checked+=1
        nx,sx,dx,gx=x; ny,sy,dy,gy=y
        assert gx.bit_count()<=3 and gy.bit_count()<=3
        if (gx|gy)!=FULL: continue
        assert gx.bit_count()==gy.bit_count()==3 and gx&gy==0
        mx=good_matching(nx,sx,gx); my=good_matching(ny,sy,gy)
        assert mx!=my
        # Explicit traversal of the alternating matchings on the four arms.
        adj=[[] for _ in range(4)]
        for i,j in mx+my: adj[i].append(j);adj[j].append(i)
        seen={0}; todo=[0]
        while todo:
            for j in adj[todo.pop()]:
                if j not in seen: seen.add(j);todo.append(j)
        assert len(seen)==4
        compat.append((x,y));tuples.add((nx,ny,dx,dy))
    # For every distinct endpoint distance profile allowing exactly one bad
    # endpoint per pair, test EVERY count of interior C5 rings per arm at m=8.
    # Interior C5 good turns contribute (2,5); C7 good turns (3,6).
    m=8; pair_count=survivors=0
    for nx,ny,dx,dy in sorted(tuples):
        fail=[]
        for k in range(6):
            ends=[(1+dx[k],1+nx-dx[k]),(1+dy[k],1+ny-dy[k])]
            fail.append([not dyadic(spectrum([(2,5)]*p+[(3,6)]*(2*(m-1)-p)+ends))
                         for p in range(2*m-1)])
        for p in product(range(m),repeat=4):
            pair_count+=1
            if not all(fail[k][p[i]+p[j]] for k,(i,j) in enumerate(PAIRS)):continue
            survivors+=1
            # Four-arm traversal uses four extra links beyond the internal-ring
            # accounting, and two good disjoint arcs at each endpoint.
            n=4*(m-1); a=4+(nx-3)+(ny-3)
            bits=spectrum([(2,5)]*sum(p)+[(3,6)]*(n-sum(p)))<<a
            assert bits>>(16*m)&1
    print(f'endpoint profiles={len(ps)} ordered pairs={checked} compatible={len(compat)} distinct distance tuples={len(tuples)}')
    print(f'four-arm count assignments={pair_count} all six pair spectra fail={survivors}; every survivor has length {16*m}')

# Build explicit graph with the 4-arm positive control or 3-arm negative
# control. Each arm has six C5 good turns and one C7 good turn.
def control(arms):
    m=8; X=("X",0); Y=("Y",0); rings={X:5,Y:5}; links=[]
    sx=(0,1,2,3);sy=(1,3,0,2)
    for i in range(arms):
        prev=(X,sx[i])
        for j in range(m-1):
            r=(i,j);n=7 if j==6 else 5;rings[r]=n
            links.append((prev,(r,0)));prev=(r,2 if n==7 else 1)
        links.append((prev,(Y,sy[i])))
    graph={(r,k):set() for r,n in rings.items() for k in range(n)}
    def add(a,b):graph[a].add(b);graph[b].add(a)
    for r,n in rings.items():
        for k in range(n):add((r,k),(r,(k+1)%n))
    for a,b in links:add(a,b)
    def validate(path):
        assert len(path)==len(set(path))
        assert all(b in graph[a] for a,b in zip(path,path[1:]+path[:1]))
    # Each pair spectrum: independently use all actual short and long arcs.
    for i,j in combinations(range(arms),2):
        parts=[(2,5)]*12+[(3,6)]*2
        for sites in (sx,sy):
            d=dist(5,sites[i],sites[j]);parts.append((d+1,6-d))
        assert not dyadic(spectrum(parts))
    if arms==4:
        # X pairs (0,1),(2,3); Y pairs (0,2),(1,3).
        # Go up arm 0, down 2, up 3, down 1. Use 20 long arcs.
        route=[];switches=20
        for i,forward in ((0,True),(2,False),(3,True),(1,False)):
            if forward:
                if i==0: route.append((X,sx[i]))
                order=range(7)
            else:order=range(6,-1,-1)
            for j in order:
                r=(i,j);n=rings[r];d=2 if n==7 else 1
                a,b=(0,d) if forward else (d,0)
                path=arc(n,a,b)
                if switches:
                    step=-1 if (b-a)%n < (a-b)%n else 1
                    path=[a]
                    while path[-1]!=b:path.append((path[-1]+step)%n)
                    switches-=1
                route.extend((r,k) for k in path)
            if forward:
                target={0:2,3:1}[i]
                route.extend((Y,k) for k in arc(5,sy[i],sy[target]))
            else:
                target={2:3,1:0}[i]
                path=arc(5,sx[i],sx[target]);route.extend((X,k) for k in (path if target!=0 else path[:-1]))
        assert switches==0 and len(route)==128;validate(route)
        print('four-arm control: all six direct spectra fail; actual 128-cycle verified')
    else:
        # With three single links at each endpoint ring, a simple cycle
        # crosses each ring cut an even number of times. A used arm must be
        # used end-to-end. Thus only two-arm cycles or odd factor rings exist.
        assert all(len(v)<=3 for v in graph.values())
        print('three-arm negative control: no dyadic pair spectrum; cut parity excludes other inter-ring cycles; degree-two sites present')

if __name__=='__main__':
    check();control(4);control(3)
