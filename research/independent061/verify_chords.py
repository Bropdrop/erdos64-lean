#!/usr/bin/env python3
"""Independent chord and four-link audit for C5/C7 factor components.

The target is a *primitive* cubic graph with a spanning C5/C7 factor.
Results are local necessary conditions; not a proof of Erdős #64.
"""
from itertools import combinations
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_stars import all_stars, three_ring_length_set, make_graph,find_dyadic, validate_cycle,transformations,transform_star


def four_link_audit():
    # Every injection of four heptagon sites into four pentagon sites.
    # A 2-link choice with 4 or 8 edges is already a dyadic witness;
    # in the remaining arrangements a four-link cycle supplies a C8.
    count=bad_two=good_pairs=0
    from verify_stars import bundles, bad_two_link
    allowed=bundles(7,5,4)
    for AA in combinations(range(7),4):
        from itertools import permutations
        for BB in combinations(range(5),4):
            for P in permutations(BB):
                count+=1
                A=tuple(zip(AA,P))
                pair_avoids=all(not bad_two_link(7,5,*pair) for pair in combinations(A,2))
                G=make_graph(7,5,0,A,())
                w=find_dyadic(G)
                assert w and len(w) in (4,8)
                validate_cycle(G,w)
                if pair_avoids:
                    good_pairs+=1
                    assert len(w)==8
                else:bad_two+=1
    assert count==4200 and good_pairs==70 and bad_two==4130
    return dict(all_matching_bundles=count,prior_two_link_forces=bad_two,
                remaining_four_link_C8=good_pairs)


def chord_audit():
    # C7 ring with exactly 5 external connections and one internal
    # chord, split 3+2 among two other ring factors (C5 or C7).
    # Only candidate chord endpoints are the two sites not already
    # used by matching links; a distance-3 chord immediately creates C4.
    total_survivors=0
    orbits_examined=0
    chord_sites=0
    witnesses=[]
    from collections import defaultdict
    results=[]
    for m,p in ((5,5),(5,7),(7,5),(7,7)):
        cases=all_stars(7,m,p,3,2)
        survive={case for case in cases if not ({8,16}&three_ring_length_set(7,m,p,*case))}
        remaining=set(survive)
        per_orbit=[]
        while remaining:
            case=min(remaining)
            O={transform_star(case,7,m,p,gc,gl,gr)
               for gc in transformations(7) for gl in transformations(m) for gr in transformations(p)}
            assert O<=survive
            remaining-=O
            orbits_examined+=1
            A,B=case;sites={i for i,j in A+B}
            left=sorted(set(range(7))-sites)
            assert len(left)==2
            d=min((left[1]-left[0])%7,(left[0]-left[1])%7)
            if d==2:
                G=make_graph(7,m,p,A,B,chord=tuple(left))
                w=find_dyadic(G)
                assert w and len(w) in (4,8)
                validate_cycle(G,w)
                chord_sites+=len(O)
                witnesses.append(dict(types=(m,p),ports=case,chord=left,cycle=w))
            elif d==3:
                # A chord closing the existing three-edge arc yields a C4.
                chord_sites+=len(O)
                G=make_graph(7,m,p,A,B,chord=tuple(left))
                w=find_dyadic(G)
                assert w and len(w)==4
            else:
                # The two unused sites already are adjacent on the
                # factor cycle, so an extra distinct chord is impossible.
                assert d==1
            per_orbit.append((len(O),d))
        total_survivors+=len(survive)
        results.append({'leaves':(m,p),'surviving_stars':len(survive),
                        'orbit_chord_distance':per_orbit})
    assert total_survivors==14420, total_survivors
    assert orbits_examined==12,orbits_examined
    return dict(surviving_stars=total_survivors,
                orbit_representatives=orbits_examined,
                chord_admitting_labeled_stars=chord_sites,
                orbit_details=results,examples=witnesses[:3])


def run():
    import json
    summary={'four_link':four_link_audit(), 'chord_3_plus_2':chord_audit()}
    print(json.dumps(summary,indent=2))
    import os
    if os.environ.get('ERDOS061_CHORDS'):
        with open(os.environ['ERDOS061_CHORDS'],'w') as f:
            json.dump(summary,f,indent=2)
    print('PASS: four-link C5-C7 obstruction and C7 chord double-neighbor audit')

if __name__=='__main__':run()