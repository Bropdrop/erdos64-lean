from itertools import combinations
from math import ceil

def fragment():
    g=[]
    def edge(a,b):
        g[a].add(b);g[b].add(a)
    def ring(n):
        a=len(g);g.extend(set() for _ in range(n))
        for i in range(n):edge(a+i,a+(i+1)%n)
        return a
    x,y=ring(7),ring(7)
    for i,arm in enumerate([[(5,1)]]*3+[[(5,1),(5,1),(7,2)]]):
        prev=x+(0,1,3,5)[i]
        for n,d in arm:
            a=ring(n);edge(prev,a);prev=a+d
        edge(prev,y+(0,2,5,6)[i])
    return g

def dyadic(n):return n>=4 and n&(n-1)==0

def spectra(g,ports):
    paths={}
    for a in ports:
        stack=[(a,1<<a,0)]
        while stack:
            v,used,d=stack.pop()
            if v in ports and v>a:paths.setdefault((a,v),set()).add(d)
            for w in g[v]:
                if not used>>w&1:stack.append((w,used|1<<w,d+1))
    return paths

def witness(g):
    for root in range(len(g)):
        stack=[(root,1<<root,(root,))]
        while stack:
            v,used,p=stack.pop()
            for w in g[v]:
                if w==root and dyadic(len(p)):return p
                if w>root and not used>>w&1:stack.append((w,used|1<<w,p+(w,)))
    return None

def path(g,a,b,l):
    for _ in range(l-1):
        v=len(g);g.append({a});g[a].add(v);a=v
    g[a].add(b);g[b].add(a)

# Each template ends at layer 3. Only the last layer is open for expansion.
CORES = {
 'single': (4, [(0,1),(1,2),(1,3)], [2,3]),
 'double': (4, [(0,2),(1,2),(2,3)], [3]),
 'linked': (5, [(0,1),(0,2),(1,2),(1,3),(2,4)], [3,4]),
 'unlinked': (7, [(0,1),(0,2),(1,3),(1,4),(2,5),(2,6)], [3,4,5,6]),
}

def graph(n,edges):
 g=[set() for _ in range(n)]
 for a,b in edges:g[a].add(b);g[b].add(a)
 return g

def incidence(rem, cap):
 # Enumerate multisets of nonempty neighborhoods with size <= 3.
 choices=[c for k in range(1,4) for c in combinations(range(len(rem)),k)]
 def go(rem, start, selected):
  if not any(rem):
   yield selected;return
  if len(selected)+ceil(sum(rem)/3)>cap:return
  for j in range(start,len(choices)):
   c=choices[j]
   if all(rem[i] for i in c):
    nxt=list(rem)
    for i in c:nxt[i]-=1
    yield from go(nxt,j,selected+[c])
 yield from go(rem,0,[])

def intra(g, layer):
 # Every possible within-layer edge set, rejecting only saturated vertices or dyadic cycles.
 pairs=list(combinations(layer,2))
 def go(start):
  yield g
  for j in range(start,len(pairs)):
   a,b=pairs[j]
   if len(g[a])>=3 or len(g[b])>=3:continue
   g[a].add(b);g[b].add(a)
   if witness(g) is None:yield from go(j+1)
   g[a].remove(b);g[b].remove(a)
 yield from go(0)

def below(kind,target,depth):
 n,edges,layer=CORES[kind]; root_count=n-len(layer); cap=target-1+root_count
 counts=[0]*(depth-2)
 def go(g,layer,level):
  counts[level-3]+=1
  if len(g)>cap:return None
  if level==depth:return [sorted(s) for s in g]
  for h in intra(g,layer):
   rem=[3-len(h[v]) for v in layer]
   for inc in incidence(rem,cap-len(h)):
    k=len(h); ext=[set(s) for s in h]+[set() for _ in inc]
    for j,ids in enumerate(inc):
     for i in ids:
      u=layer[i];v=k+j;ext[u].add(v);ext[v].add(u)
    if witness(ext) is not None:continue
    ans=go(ext,list(range(k,len(ext))),level+1)
    if ans is not None:return ans
  return None
 ans=go(graph(n,edges),layer,3)
 return ans,counts

def boundary():
 g=fragment();ports={i for i,s in enumerate(g) if len(s)==2};s=spectra(g,ports)
 assert len(ports)==26 and len(s)==325 and witness(g) is None
 allowed={l: [(a,b) for (a,b),ds in sorted(s.items()) if not (l==1 and b in g[a]) and not any(dyadic(l+d) for d in ds)] for l in range(1,15)}
 assert allowed=={1:[],2:[(32,43)],3:[(42,45)],4:[(10,11)],5:[],6:[],7:[],8:[],9:[(16,17),(17,18),(26,27),(27,28)],10:[(16,18),(26,28)],11:[],12:[],13:[],14:[(16,17),(17,18),(21,22),(22,23),(26,27),(27,28),(31,32),(32,33),(36,37),(37,38),(42,43),(43,44),(44,45)]}
 print('boundary through 14:',allowed,flush=True)

if __name__=='__main__':
 boundary()
 for k,t in [('single',10),('double',8),('linked',12),('unlinked',13)]:
  a,c=below(k,t,6);assert a is None,(k,t,a)
  print(k,t,c,'excluded')
  a,c=below(k,t+1,6);assert a is not None
  print(k,t+1,c,'negative control',a)
 for k,t in [('linked',5),('unlinked',6)]:
  a,c=below(k,t,4);assert a is None,(k,t,a)
  print(k,t,c,'CD excluded')
 from itertools import product
 bounds=[]
 for x,y,z in product((0,1),repeat=3):
  g=fragment()
  for flag,(a,b,l) in zip((x,y,z),[(32,43,2),(42,45,3),(10,11,4)]):
   if flag:path(g,a,b,l)
  assert (witness(g) is not None)==bool(x and (y or z))
  if x and (y or z):continue
  total=46+26-x+52-3*x-2*y-z+10*(x+2*y+2*z)+12*(20-2*x-2*y-2*z)+30+8*z
  assert total==394-18*x-6*y+3*z
  bounds.append(total+total%2)
 assert min(bounds)==376
 print('compatible even bounds',bounds)
