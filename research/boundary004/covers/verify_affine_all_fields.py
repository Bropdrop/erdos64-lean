#!/usr/bin/env python3
"""Check the symbolic identities underlying AFFINE_ALL_FIELDS_PROOF.txt.

No finite-field library and no search are used. Sheet coordinates are formal
integer coefficient vectors in (x,a,b,c). Thus the equalities checked here
are valid over every field. The proof separately handles odd characteristic,
choice of x, and the four small-field reflection cases.
"""
import json
from pathlib import Path

SHIFTS = {(1,2):(0,1,0,0), (1,3):(0,0,1,0), (2,3):(0,0,0,1)}
W8 = [0,1,2,3,0,1,3,2]
W16 = [0,1,2,0,1,2,0,3,1,0,2,1,0,2,1,3]
R16 = [0,1,2,0,1,3,0,2,3,0,1,2,0,1,3,2]


def advance(u,v,z,m):
    if u == 0 or v == 0:
        return z
    e = SHIFTS[tuple(sorted((u,v)))]
    return tuple(m*a + (b if u < v else -m*b) for a,b in zip(z,e))


def lift(word,m,start):
    states = [start]
    for u,v in zip(word,word[1:]):
        states.append(advance(u,v,states[-1],m))
    final = advance(word[-1],word[0],states[-1],m)
    return states, final


def canonical_sign(v):
    leading = next((x for x in v if x),0)
    return tuple(-x for x in v) if leading < 0 else v


def differences(word,states):
    return {tuple(a-b for a,b in zip(states[i],states[j]))
            for i in range(len(word)) for j in range(i) if word[i] == word[j]}


def direct_edge(u,v,p,t):
    i,x = u
    j,y = v
    if i > j:
        i,j,x,y = j,i,y,x
    if i == 0:
        return j in (1,2,3) and x == y
    d = {(1,2):0,(1,3):1,(2,3):t}
    return (i,j) in d and (x+y-d[(i,j)]) % p == 0


def verify():
    s8,f8 = lift(W8,1,(0,0,0,0))
    # Substitute b=-a, retaining coefficient slots for (x,a,b,c).
    sub = lambda z:(z[0],z[1]-z[2],0,z[3])
    s8 = list(map(sub,s8))
    assert sub(f8) == (0,0,0,0)
    d8 = {canonical_sign(d) for d in differences(W8,s8)}
    assert d8 == {(0,1,0,0),(0,1,0,1)}

    st,ft = lift(W16,1,(0,0,0,0))
    assert ft == (0,0,0,0)
    dt = {canonical_sign(d) for d in differences(W16,st)}
    assert dt == {(0,1,0,0),(0,2,0,0),(0,0,1,0),
                  (0,1,-1,0),(0,1,1,0),(0,2,-1,0)}

    sr,fr = lift(R16,-1,(1,0,0,0))
    assert fr == (1,0,0,0)
    dr = differences(R16,sr)
    same = {canonical_sign(d)[1:] for d in dr if d[0] == 0}
    assert same == {(1,-1,0),(1,0,-1),(0,1,-1)}
    opposite = [d for d in dr if d[0] != 0]
    assert all(d[0] in (-2,2) for d in opposite)
    bad2x = {tuple((-d[0]//2)*x for x in d[1:]) for d in opposite}
    assert bad2x == {(1,0,0),(2,-1,0),(1,-1,1),(2,-2,1),(1,-2,2)}

    small = [
      (3,2,[(0,0),(1,0),(2,0),(3,2),(0,2),(2,2),(1,1),(3,0)]),
      (5,2,[(0,0),(1,0),(3,1),(0,1),(2,1),(1,4),(3,2),(2,0)]),
      (5,3,[(0,0),(1,0),(2,0),(3,3),(1,3),(0,3),(2,3),(3,0)]),
      (5,4,[(0,0),(1,0),(2,0),(3,4),(0,4),(2,4),(1,1),(3,0)]),
    ]
    assert {(p,t) for p,t,w in small} == {(3,2),(5,2),(5,3),(5,4)}
    for p,t,w in small:
        assert len(w) == len(set(w)) == 8
        assert all(0<=i<4 and 0<=x<p for i,x in w)
        assert all(direct_edge(u,v,p,t) for u,v in zip(w,w[1:]+w[:1]))
    return {
      "status":"PASS",
      "symbolic_words_checked":3,
      "translation_C8_collision_forms":sorted(d8),
      "translation_C16_collision_forms":sorted(dt),
      "reflection_same_sign_forms":sorted(same),
      "reflection_bad_2x_forms":sorted(bad2x),
      "small_reflection_cases_checked":4,
      "formalization":"Integer coefficient identities plus explicit small cases; see written proof"
    }


if __name__ == "__main__":
    result = verify()
    Path(__file__).with_name("affine_all_fields_symbolic_audit.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))
