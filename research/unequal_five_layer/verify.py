from itertools import combinations
from math import ceil

def graph(n,edges):
 g=[set() for _ in range(n)]
 for a,b in edges:g[a].add(b);g[b].add(a)
 return g

def dyadic(g):
 n=len(g)
 for a in range(n):
  def dfs(u,mask,d):
   if d>=4 and d&(d-1)==0 and a in g[u]:return True
   return any(dfs(v,mask|1<<v,d+1) for v in g[u] if v>a and not mask>>v&1)
  if dfs(a,1<<a,1):return True
 return False

def subsets(items):
 for i in range(1<<len(items)):
  yield [x for j,x in enumerate(items) if i>>j&1]

def assignments(rem,limit):
 # enumerate unordered lists of nonempty neighborhoods, degree <=3
 masks=[tuple(j for j in range(len(rem)) if m>>j&1) for m in range(1,1<<len(rem)) if m.bit_count()<=3]
 def rec(start,r,chosen):
  if not any(r):yield chosen;return
  if len(chosen)+ceil(sum(r)/3)>limit:return
  for i in range(start,len(masks)):
   bits=masks[i]
   if any(r[j]==0 for j in bits):continue
   rr=r[:]
   for j in bits:rr[j]-=1
   yield from rec(i,rr,chosen+[bits])
 yield from rec(0,rem,[])

CORE={'single': ([(0,1),(1,2),(1,3)],[2,3]), 'doubleB': ([(0,2),(1,2),(2,3)],[3]), 'linked': ([(0,1),(0,2),(1,2),(1,3),(2,4)],[3,4]), 'unlinked': ([(0,1),(0,2),(1,3),(1,4),(2,5),(2,6)],[3,4,5,6])}

def reject(kind,target,include_e):
 core,cs=CORE[kind]; base=max(cs)+1; counts=[0,0,0]; c=len(cs)
 for ce in subsets(list(combinations(cs,2))):
  rem=[2-sum(v in e for e in ce) for v in cs]
  if min(rem)<0:continue
  for ds in assignments(rem,target-c-1):
   d=len(ds); ed=core+ce+[(base+i,cs[j]) for i,bits in enumerate(ds) for j in bits];g=graph(base+d,ed);counts[0]+=1
   if dyadic(g):continue
   if not include_e:return False,counts,ed
   pairs=list(combinations(range(base,base+d),2))
   def go(i):
    counts[1]+=1
    stubs=[3-len(g[v]) for v in range(base,base+d)]
    for es in assignments(stubs,target-c-d-1):
     counts[2]+=1
     h=graph(base+d+len(es),[(u,v) for u in range(len(g)) for v in g[u] if u<v]+[(base+d+k,base+j) for k,bits in enumerate(es) for j in bits])
     if not dyadic(h):return [(u,v) for u in range(len(h)) for v in h[u] if u<v]
    for j in range(i,len(pairs)):
     a,b=pairs[j]
     if len(g[a])==3 or len(g[b])==3:continue
     g[a].add(b);g[b].add(a)
     ans=go(j+1) if not dyadic(g) else None
     g[a].remove(b);g[b].remove(a)
     if ans is not None:return ans
   ans=go(0)
   if ans is not None:return False,counts,ans
 return True,counts,None
def boundary():
 ranges=[(0,7),(7,14),(14,19),(19,24),(24,29),(29,34),(34,39),(39,46)]
 links=[(0,14),(15,7),(1,19),(20,9),(3,24),(25,12),(5,29),(30,34),(35,39),(41,13)]
 f=graph(46,[(v,a if v==b-1 else v+1) for a,b in ranges for v in range(a,b)]+links)
 assert not dyadic(f)
 ports=[v for v in range(46) if len(f[v])==2]
 assert len(ports)==26 and all(len(a) in (2,3) for a in f)
 spectra={}
 for a in ports:
  def visit(u,seen,d):
   if u>a and u in ports:spectra.setdefault((a,u),set()).add(d)
   for v in f[u]:
    if not seen>>v&1:visit(v,seen|1<<v,d+1)
  visit(a,1<<a,0)
 short=[(32,43,2),(42,45,3),(10,11,4)]
 expected=set(short+[(16,17,9),(17,18,9),(26,27,9),(27,28,9),(16,18,10),(26,28,10)])
 checked=0; allowed=set()
 for l in range(1,11):
  for a,b in combinations(ports,2):
   if l==1 and b in f[a]:continue
   checked+=1
   if not any((l+d)&(l+d-1)==0 for d in spectra[a,b]):allowed.add((a,b,l))
 assert allowed==expected
 print('boundary profiles',checked,'allowed',sorted(allowed))
 from itertools import product
 bounds=[]
 for x,y,z in product((0,1),repeat=3):
  edges=[(u,v) for u in range(46) for v in f[u] if u<v]; n=46
  for flag,(a,b,l) in zip((x,y,z),short):
   if flag:
    for _ in range(l-1):edges.append((a,n));a=n;n+=1
    edges.append((a,b))
  bad=dyadic(graph(n,edges))
  assert bad==bool(x and (y or z))
  if not bad:
   nA=26-x; nB=52-3*x-2*y-z
   singles=x+2*y+2*z; ordinary=20-2*x-2*y-2*z
   total=46+nA+nB+7*singles+8*ordinary+5*6+5*z
   assert total==314-13*x-4*y+2*z
   bounds.append(total+total%2)
 assert min(bounds)==302
 print('compatible flags',len(bounds),'minimum even order',min(bounds))

if __name__=='__main__':
 boundary()
 for k,t,e in [('single',7,1),('doubleB',5,1),('linked',8,1),('unlinked',10,1),('linked',5,0),('unlinked',6,0)]:
  ok,counts,witness=reject(k,t,e)
  assert ok,(k,t,e,witness)
  print(k,t,e,counts)
 print('all local exclusions passed')
