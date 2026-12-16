from itertools import combinations,product
from collections import Counter
from math import ceil
def graph(n,edges):
 g=[set() for _ in range(n)]
 for a,b in edges:g[a].add(b);g[b].add(a)
 return g
def fragment():
 g=[]
 def edge(a,b):g[a].add(b);g[b].add(a)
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
def witness(g):
 for r in range(len(g)):
  st=[(r,1<<r,1)]
  while st:
   v,used,d=st.pop()
   for w in g[v]:
    if w==r and dyadic(d):return True
    if w>r and not used>>w&1:st.append((w,used|1<<w,d+1))
 return False
def spectra(g,ports):
 out={}
 for a in ports:
  st=[(a,1<<a,0)]
  while st:
   v,used,d=st.pop()
   if v in ports and v>a:out.setdefault((a,v),set()).add(d)
   for w in g[v]:
    if not used>>w&1:st.append((w,used|1<<w,d+1))
 return out
CORES={
 'single':(4,[(0,1),(1,2),(1,3)],[2,3]),
 'double':(4,[(0,2),(1,2),(2,3)],[3]),
 'linked':(5,[(0,1),(0,2),(1,2),(1,3),(2,4)],[3,4]),
 'unlinked':(7,[(0,1),(0,2),(1,3),(1,4),(2,5),(2,6)],[3,4,5,6])}
def incidence(rem,cap):
 choices=[c for k in range(1,4) for c in combinations(range(len(rem)),k)]
 def go(rem,start,selected):
  if not any(rem):yield selected;return
  if len(selected)+ceil(sum(rem)/3)>cap:return
  for j in range(start,len(choices)):
   c=choices[j]
   if all(rem[i] for i in c):
    nxt=list(rem)
    for i in c:nxt[i]-=1
    yield from go(nxt,j,selected+[c])
 yield from go(rem,0,[])
def intra(g,layer):
 pairs=list(combinations(layer,2))
 def go(start):
  yield g
  for j in range(start,len(pairs)):
   a,b=pairs[j]
   if len(g[a])>=3 or len(g[b])>=3:continue
   g[a].add(b);g[b].add(a)
   if not witness(g):yield from go(j+1)
   g[a].remove(b);g[b].remove(a)
 yield from go(0)
def search(kind,cap,depth=7):
 n,edges,layer=CORES[kind];roots=n-len(layer);cap+=roots
 counts=Counter()
 def go(g,layer,level):
  counts[level]+=1
  if len(g)>cap:return None
  if level==depth:return [sorted(s) for s in g]
  for h in intra(g,layer):
   rem=[3-len(h[v]) for v in layer]
   for inc in incidence(rem,cap-len(h)):
    k=len(h);ext=[set(s) for s in h]+[set() for _ in inc]
    for j,ids in enumerate(inc):
     for i in ids:
      u=layer[i];v=k+j;ext[u].add(v);ext[v].add(u)
    if witness(ext):continue
    ans=go(ext,list(range(k,len(ext))),level+1)
    if ans is not None:return ans
  return None
 return go(graph(n,edges),layer,3),dict(counts)

def main():
 g=fragment();ports={i for i,s in enumerate(g) if len(s)==2};s=spectra(g,ports)
 assert len(g)==46 and len(ports)==26 and len(s)==325 and not witness(g)
 allowed={l:[p for p,ds in sorted(s.items()) if not any(dyadic(l+d) for d in ds)] for l in (11,12,13,14)}
 assert allowed[11]==allowed[12]==allowed[13]==[]
 pairs=allowed[14]
 assert pairs==[(16,17),(17,18),(21,22),(22,23),(26,27),(27,28),(31,32),(32,33),(36,37),(37,38),(42,43),(43,44),(44,45)]
 safe=ports-{v for p in pairs for v in p}
 assert safe=={2,4,6,8,10,11,40}
 print("safe roots",sorted(safe))
 for kind,cap in [('single',13),('double',10),('linked',15),('unlinked',14)]:
  a,c=search(kind,cap)
  assert a is None,(kind,a)
  print(kind,cap,c,"excluded",flush=True)
 for kind,cap in [('single',14),('double',11),('linked',16)]:
  a,c=search(kind,cap)
  assert a is not None,(kind,cap)
  print(kind,cap,"negative control",flush=True)
 bounds=[]
 for x,y,z in product((0,1),repeat=3):
  if x and (y or z):continue
  old=394-18*x-6*y+3*z+(42 if x or z else 30)
  gain=3*(7-2*z)+4*2*z+3*z
  total=old+gain
  bounds.append(total+total%2)
 assert bounds==[446,466,440,460,440],bounds
 print("even bounds",bounds)
if __name__=="__main__":main()
