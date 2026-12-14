#!/usr/bin/env python3
"""Exhaustively verify the odd-ring antipodal contact-pair lemma for m<=7."""
from itertools import combinations
import json

def run():
    cases=[]
    for m in range(1,8):
        L=2*m+1
        c=0
        for contacts in combinations(range(L),m+1):
            assert any(min((a-b)%L,(b-a)%L)==m
                       for a,b in combinations(contacts,2))
            c+=1
        cases.append({"m":m,"ring_length":L,"subsets_checked":c})
    assert sum(row["subsets_checked"] for row in cases)==8787
    print(json.dumps({"tested":cases,"total_subsets":8787},indent=2))

if __name__=="__main__":run()
