from itertools import combinations

def fragment():
    g=[]
    def edge(a,b): g[a].add(b); g[b].add(a)
    def ring(n):
        a=len(g); g.extend(set() for _ in range(n))
        for i in range(n): edge(a+i,a+(i+1)%n)
        return a
    x,y=ring(7),ring(7)
    for i,arm in enumerate([[(5,1)]]*3+[[(5,1),(5,1),(7,2)]]):
        prev=x+(0,1,3,5)[i]
        for n,d in arm:
            a=ring(n); edge(prev,a); prev=a+d
        edge(prev,y+(0,2,5,6)[i])
    return g

def spectra(g):
    out={}
    for a in range(len(g)):
        st=[(a,1<<a,0)]
        while st:
            v,used,d=st.pop()
            if v>a: out.setdefault((a,v),set()).add(d)
            for w in g[v]:
                if not used>>w&1: st.append((w,used|1<<w,d+1))
    return out

def dyadic(n): return n>=4 and n&(n-1)==0

def search(radius, limit):
    # Label vertices in BFS discovery order, processing all nonboundary vertices.
    # No boundary-boundary edge is needed to satisfy an interior degree constraint.
    adj=[0]*limit; depth=[0]*limit; calls=0
    def path(a,b,l,used):
        if l==1: return bool(adj[a]>>b&1)
        opts=adj[a]&~(used|(1<<b))
        while opts:
            bit=opts&-opts;opts-=bit
            if path(bit.bit_length()-1,b,l-1,used|bit):return True
        return False
    def add(a,b):
        if path(a,b,3,1<<a) or (limit>=8 and path(a,b,7,1<<a)): return False
        adj[a]|=1<<b;adj[b]|=1<<a;return True
    def remove(a,b):adj[a]^=1<<b;adj[b]^=1<<a
    def dfs(i,n):
        nonlocal calls
        calls+=1
        if i==n or depth[i]==radius:
            return (n,tuple(adj[:n]),tuple(depth[:n]))
        avail=[j for j in range(i+1,n) if not adj[i]>>j&1]
        need=max(0,(1 if i==0 else 3)-adj[i].bit_count())
        for k in range(len(avail)+1):
            for chosen in combinations(avail,k):
                added=[]
                for j in chosen:
                    if not add(i,j):break
                    added.append(j)
                else:
                    for t in range(max(0,need-k),limit-n+1):
                        for j in range(n,n+t):
                            depth[j]=depth[i]+1
                            assert add(i,j)
                        ans=dfs(i+1,n+t)
                        for j in range(n,n+t):remove(i,j)
                        if ans:return ans
                for j in added:remove(i,j)
        return None
    ans=dfs(0,1)
    return calls,ans

def run():
    g=fragment(); P={i for i,s in enumerate(g) if len(s)==2}; S=spectra(g)
    assert len(g)==46 and len(P)==26 and len(S)==1035
    L={l:{p for p,s in S.items() if not any(dyadic(d+l) for d in s)} for l in range(1,13)}
    roots={4:6,6:6,8:6,22:6,17:4,27:4}
    for p,r in roots.items():
        assert p in P
        assert not any(p in e and e[1] not in g[e[0]] for e in L[1])
        assert not any(p in e for l in range(2,2*r+1) for e in L[l])
    print('protected roots',roots,flush=True)
    for r,n,expected in ((4,8,222),(6,12,45490)):
        c,a=search(r,n); print('radius, cap, calls, witness',r,n,c,a,flush=True)
        assert a is None and c==expected
    c,a=search(4,9); assert a is not None
    n,adj,depth=a
    # Independent check of the radius-four negative control.
    assert n==9 and depth[0]==0 and adj[0].bit_count()>=1
    for i in range(n):
        assert not adj[i]>>i&1
        assert all(bool(adj[i]>>j&1)==bool(adj[j]>>i&1) for j in range(n))
        if 0<depth[i]<4:assert adj[i].bit_count()>=3
        if i:assert any(adj[i]>>j&1 and depth[j]==depth[i]-1 for j in range(n))
        assert all(abs(depth[i]-depth[j])<=1 for j in range(n) if adj[i]>>j&1)
    for i in range(n):
        st=[(i,1<<i,0)]
        while st:
            v,used,d=st.pop()
            for j in range(n):
                if not adj[v]>>j&1:continue
                if j==i: assert d+1 not in (4,8)
                elif not used>>j&1:st.append((j,used|1<<j,d+1))
    print('radius-four sharp control',a,flush=True)
    gain=sum(({4:8,6:12}[r]-5) for r in roots.values());assert gain==34
    bounds=[174,169,169,170,172];print('conditional bounds',[b+gain for b in bounds],flush=True)
    assert min(bounds)+gain==203
if __name__=='__main__':run()
