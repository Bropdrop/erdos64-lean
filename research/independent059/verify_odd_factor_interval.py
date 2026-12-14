#!/usr/bin/env python3
"""Check the odd-factor unit-increment interval lemma and C7 modular trap."""
from itertools import product
import json

def sums(weights):
    a={0}
    for w in weights:a|={x+w for x in a}
    return a

def run():
    count=0
    for n in range(1,9):
        for weights in product((1,3,5),repeat=n):
            D=max(weights)
            if weights.count(1)<D-1:continue
            assert sums(weights)==set(range(sum(weights)+1)),weights
            count+=1
    bad={4+sum(arcs) for arcs in product((2,5),repeat=4)}
    assert bad=={12,15,18,21,24}
    assert all(x%3==0 and x&(x-1)!=0 for x in bad)
    report={"gap_filling_weight_sequences_tested":count,
            "C7_distance2_quotient_C4_lengths":sorted(bad),
            "warning":"only direct ring lifts; this is not a cubic counterexample"}
    print(json.dumps(report,indent=2))

if __name__=="__main__":run()
