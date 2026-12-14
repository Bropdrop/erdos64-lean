"""Constructive test of line-graph 4-factors and ring-lifting for random base graphs."""
import random,itertools,json
from collections import defaultdict
import networkx as nx

def test(B,seed):
 r=random.Random(seed)
 assert nx.is_connected(B) and min(dict(B.degree()).values())>=3
 base_edges=sorted(tuple(sorted(e)) for e in B.edges())
 m=len(base_edges);which={e:i for i,e in enumerate(base_edges)}
 star=[]
 J=nx.Graph();J.add_nodes_from(range(m))
 H=nx.Graph();H.add_nodes_from(range(m))
 for b in B:
  incident=[which[tuple(sorted(e))] for e in B.edges(b)]
  assert len(incident)>=3
  for u,v in itertools.combinations(incident,2):H.add_edge(u,v)
  r.shuffle(incident)
  for u,v in zip(incident,incident[1:]+incident[:1]):
   assert not J.has_edge(u,v)
   J.add_edge(u,v)
 assert nx.is_connected(J) and set(dict(J.degree()).values())=={4}
 assert all(J.has_edge(u,v) for u,v in J.edges())
 edgesH=sorted(tuple(sorted(e)) for e in H.edges())
 links={e:i for i,e in enumerate(edgesH)}
 slots=defaultdict(dict)
 for v in H:
  l=sorted((links[tuple(sorted((v,w)))],w) for w in H[v]);r.shuffle(l)
  for p,(idx,w) in enumerate(l):slots[v][idx]=p
 selected=sorted(tuple(sorted(e)) for e in J.edges())
 contacts={v:[] for v in H}
 for id,e in enumerate(selected):
  for v in e:
   indx=links[e];contacts[v].append((slots[v][indx],id))
 contacts={v:sorted(xs) for v,xs in contacts.items()}
 assert all(len(x)==4 for x in contacts.values())
 def circuits(phase):
  parent=list(range(len(selected)))
  def find(x):
   while parent[x]!=x:
    parent[x]=parent[parent[x]];x=parent[x]
   return x
  for v,x in contacts.items():
   for i in range(2):
    a=x[(phase[v]+2*i)%4][1];b=x[(phase[v]+2*i+1)%4][1]
    parent[find(a)]=find(b)
  return {find(i) for i in range(len(parent))}
 ph={v:0 for v in H};cnt=len(circuits(ph));steps=0
 while cnt>1:
  for v in H:
   ph[v]^=1
   k=len(circuits(ph))
   if k<cnt:
    assert k==cnt-1
    cnt=k;steps+=1;break
   ph[v]^=1
  else:
   raise AssertionError('no connected matching available')
 ringgraph=nx.Graph();nvertices=0
 for u,v in selected:
  i=links[(u,v)]
  ringgraph.add_edge((u,slots[u][i]),(v,slots[v][i]))
 for v,x in contacts.items():
  d=H.degree(v)
  for k in range(2):
   a=x[(ph[v]+2*k)%4][0];b=x[(ph[v]+2*k+1)%4][0]
   p=a
   while p!=b:
    ringgraph.add_edge((v,p),(v,(p+1)%d));p=(p+1)%d
 assert set(dict(ringgraph.degree()).values())=={2}
 assert nx.number_connected_components(ringgraph)==1
 assert {v for v,p in ringgraph.nodes}==set(H.nodes)
 return dict(base_n=B.number_of_nodes(),base_edges=B.number_of_edges(),
  quotient_n=m,quotient_m=H.number_of_edges(),expansion_sites=sum(dict(H.degree()).values()),max_quotient_degree=max(dict(H.degree()).values()),
  selected_edges=len(selected),switches=steps,cycle_length=ringgraph.number_of_nodes())

def run():
 out=[];seeds=0
 for n in (8,10,12,14):
  for d in range(3,n):
   if n*d%2:continue
   for j in range(10):
    try:B=nx.random_regular_graph(d,n,seed=1000+n*50+d*10+j)
    except nx.NetworkXError:continue
    if nx.is_connected(B):
     out.append(test(B,seed=1600+n*50+d*10+j))
     seeds+=1
 report={'accepted_models':len(out),'max_quotient_degree':max(x['max_quotient_degree'] for x in out),
 'max_rings':max(x['quotient_n'] for x in out),
 'max_switches':max(x['switches'] for x in out),
 'max_expansion_vertices':max(x['expansion_sites'] for x in out),
 'min_lifted_cycle_length':min(x['cycle_length'] for x in out),
 'max_lifted_cycle_length':max(x['cycle_length'] for x in out),
 'violations':0}
 with open('/mnt/data/erdos64_057/general_test_results.json','w') as f:json.dump({'summary':report,'cases':out},f,indent=2)
 print(json.dumps(report,indent=2))
if __name__=='__main__':run()