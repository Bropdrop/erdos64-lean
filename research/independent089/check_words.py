"""Retain all type words rather than one representative per frontier state."""
import sys
from pathlib import Path
from collections import defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parent))
import verify_transfer as t

t.CAP=16;t.LIMIT=(1<<17)-1;t.POWERS=(1<<4)|(1<<8)|(1<<16)
states={(-1,0,0,0):{''}}
templates=t.compile_templates(6)
expected=[5,21,52,71,57,28,8,1,0]
for d in range(1,10):
    nxt=defaultdict(set)
    for a,words in states.items():
        for k in templates:
            b=t.advance(a,k)
            if b is not None:
                nxt[t.canon(b)].update(w+k[0] for w in words)
    allwords=set().union(*nxt.values()) if nxt else set()
    print(d,len(allwords),max((sum(c in 'HF' for c in w) for w in allwords),default=0))
    assert len(allwords)==expected[d-1]
    if d==7:
        assert allwords=={'2'*7}|{'2'*i+'P'+'2'*(6-i) for i in range(7)}
    if d==8:assert allwords=={'2'*8}
    states=nxt
assert not states
