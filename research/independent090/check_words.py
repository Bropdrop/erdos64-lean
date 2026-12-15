"""Retain every size word and verify the unique eight-block metric."""
import verify as t
from collections import defaultdict
keys=defaultdict(set)
for name,b,flag,n,e in t.templates(8):
    D=tuple(t.paths(n,e,a,b) for a,b in t.P)
    E=tuple(t.paths(n,e,a+3,b+3) for a,b in t.P)
    F=tuple(tuple(t.paths(n,e,a+3,b+3,p) for p in t.P) for a,b in t.P)
    keys[b,flag,D,E,F].add(n-6)
state={(-1,0,0,0):{()}}
expected=[4,16,44,66,56,28,8,1,0]
for d in range(1,10):
    nxt=defaultdict(set)
    for s,words in state.items():
        for k,sizes in keys.items():
            a=t.step(s,k)
            if a is not None:nxt[t.canon(a)].update(w+(size,) for w in words for size in sizes)
    allwords=set().union(*nxt.values()) if nxt else set()
    assert len(allwords)==expected[d-1]
    assert all(sum(w)<=16 for w in allwords)
    print(d,len(allwords),max(map(max,allwords),default=0),max(map(sum,allwords),default=0))
    if d==8:
        assert allwords=={(2,)*8} and len(nxt)==1
        s=next(iter(nxt));assert s[0]==0
        mins=[]
        for A in s[1:]:
            vals=[i for i in range(17) if A>>i&1]
            forbidden={k-i for k in (4,8,16) for i in vals if k-i>=0}
            mins.append(min(i for i in range(1,18) if i not in forbidden))
            print(vals,sorted(forbidden))
        assert mins==[8,9,7]
    state=nxt
assert not state
