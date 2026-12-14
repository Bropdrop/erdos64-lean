"""Non-exhaustive deterministic verification of packet 056 (20,000 candidates).
Proof is in DISCONNECTED_CORE.md; this test is not a proof of the conjecture.
"""
import json, random

def components(edges, subset):
    parent = {x:x for x in subset}
    def find(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]]
            x=parent[x]
        return x
    for u,v in edges:
        if u in parent and v in parent:
            parent[find(u)]=find(v)
    return len({find(v) for v in parent})

def circuits(edges, orders, phase):
    p=list(range(len(edges)))
    def find(x):
        while p[x]!=x:
            p[x]=p[p[x]]
            x=p[x]
        return x
    for v, inc in orders.items():
        assert len(inc)%2==0 and len(inc)>=2
        for i in range(len(inc)//2):
            a=inc[(2*i+phase[v])%len(inc)]
            b=inc[(2*i+1+phase[v])%len(inc)]
            p[find(a)]=find(b)
    lab=[find(i) for i in range(len(edges))]
    return len(set(lab)), lab

def check(edges, orders):
    V=set(orders)
    W={v for v in V if len(orders[v])<=4}
    if not W: return None
    R=V-W
    cW=components(edges,W)
    mu=sum(u in R and v in R for u,v in edges)-len(R)+components(edges,R)
    assert mu>=0
    phase={v:0 for v in V}
    flips=0
    while True:
        count, lab=circuits(edges,orders,phase)
        target=None
        for v in W:
            if len(orders[v])==4:
                inc=orders[v]
                a,b=(inc[0],inc[2]) if phase[v]==0 else (inc[1],inc[3])
                if lab[a]!=lab[b]:
                    target=v
                    break
        if target is None:
            assert count<=cW+mu, (count,cW,mu)
            return dict(n=len(V), cycles=count, cW=cW, muR=mu, flips=flips)
        phase[target]^=1
        new,_=circuits(edges,orders,phase)
        assert new==count-1
        flips+=1

def run():
    rng=random.Random(9813)
    results=[]
    for _ in range(20000):
        n=rng.randrange(6,45)
        edges=[(i,(i+1)%n) for i in range(n)]
        for _ in range(rng.randrange(0,int(1.8*n))):
            cycle=rng.sample(range(n),rng.randrange(3,min(n,7)+1))
            edges += [(cycle[i],cycle[(i+1)%len(cycle)]) for i in range(len(cycle))]
        orders={v:[] for v in range(n)}
        for i,(u,v) in enumerate(edges):
            orders[u].append(i)
            orders[v].append(i)
        for inc in orders.values(): rng.shuffle(inc)
        x=check(edges,orders)
        if x:results.append(x)
    report=dict(candidates=20000,accepted=len(results),
      W_disconnected=sum(x['cW']>1 for x in results),
      R_cycle_rank_positive=sum(x['muR']>0 for x in results),
      both=sum(x['cW']>1 and x['muR']>0 for x in results),
      max_n=max(x['n'] for x in results),
      max_flips=max(x['flips'] for x in results),
      max_muR=max(x['muR'] for x in results), failures=0)
    assert report == dict(candidates=20000,accepted=11553,
      W_disconnected=6831,R_cycle_rank_positive=9602,
      both=6727,max_n=44,max_flips=6,max_muR=372,failures=0)
    print(json.dumps(report,indent=2))

if __name__=='__main__':run()
