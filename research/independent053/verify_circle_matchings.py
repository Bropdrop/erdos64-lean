"""Exhaustive check of the two consecutive circle matchings, up to 12 sites.

The mathematical proof is in CYCLIC_MATCHING_BOUND.md. This checker does
not prove the unrestricted Erdős–Gyárfás conjecture.
"""
from collections import Counter
import json

def all_matchings(items):
    items = tuple(items)
    if not items:
        yield ()
        return
    x = items[0]
    for j in range(1,len(items)):
        y = items[j]
        for rest in all_matchings(items[1:j] + items[j+1:]):
            yield ((x,y),) + rest

def components(r, outside, rim):
    parent = list(range(2*r))
    def find(x):
        while x != parent[x]:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def join(a,b):
        a,b = find(a),find(b)
        if a != b:
            parent[b] = a
    for a,b in outside+rim:
        join(a,b)
    return len({find(i) for i in range(2*r)})

def run():
    report = []
    for r in range(1,7):
        M0 = tuple((2*i,2*i+1) for i in range(r))
        M1 = tuple(((2*i+1)%(2*r),(2*i+2)%(2*r)) for i in range(r))
        hist = Counter()
        count = 0
        examples = []
        largest = 0
        for P in all_matchings(range(2*r)):
            count += 1
            c0, c1 = components(r,P,M0),components(r,P,M1)
            assert c0+c1 <= r+1
            assert min(c0,c1) <= (r+1)//2
            a = min(c0,c1)
            hist[a] += 1
            if a > largest:
                largest = a
                examples = [P]
            elif a == largest and len(examples) < 3:
                examples.append(P)
        report.append({"r":r,"matchings":count,
                       "largest_min_components":largest,
                       "histogram":dict(hist),
                       "examples":examples})
        print(r,count,largest,dict(hist))
    print("total",sum(x["matchings"] for x in report))
    assert sum(x["matchings"] for x in report)==11464
    return report

if __name__ == "__main__":
    run()
