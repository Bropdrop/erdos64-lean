#!/usr/bin/env python3
"""Verify the four literal graph/subdivision certificates used for transfer."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path

def verify():
    rows=json.loads(Path(__file__).with_name('base_certificates.json').read_text())['bases']
    assert {r['index'] for r in rows}==set(range(4))
    answer=[]
    for row in rows:
        edges={frozenset(e) for e in row['edges']}
        assert len(edges)==len(row['edges'])==36 and row['n']==24
        assert all(len(e)==2 and all(0<=v<24 for v in e) for e in edges)
        assert Counter(v for e in edges for v in e)==Counter({v:3 for v in range(24)})
        branches=set(row['branches']);seen=set();pairs=[]
        for path in row['paths']:
            assert len(path)==row['length']+1 and len(set(path))==len(path)
            assert path[0] in branches and path[-1] in branches and path[0]!=path[-1]
            interior=set(path[1:-1])
            assert not interior&branches and not interior&seen
            seen|=interior
            assert all(frozenset((a,b)) in edges for a,b in zip(path,path[1:]))
            pairs.append(frozenset((path[0],path[-1])))
        if row['kernel']=='theta':
            assert row['index']==0 and row['length']==8 and len(branches)==2
            assert len(pairs)==3 and len(set(pairs))==1
        else:
            assert row['kernel']=='K4' and row['length']==4 and len(branches)==4
            assert len(pairs)==6 and set(pairs)=={frozenset(x) for x in combinations(branches,2)}
        answer.append(dict(base=row['index'],kernel=row['kernel'],length=row['length'],passed=True))
    return dict(passed=True,certificates=answer)

if __name__=='__main__':print(json.dumps(verify(),indent=2))
