#!/usr/bin/env python3
"""Independent graph-level 16-cycle witnesses for all unconditional stars.

All labeling choices are covered by independent dihedral permutations.
Also verifies equivalence of the two C7+C7 double-link exceptions.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify_stars import all_stars, make_graph, transformations, transform_star, validate_cycle


def find_exact(G,L=16):
    def dfs(root,path,used):
        u=path[-1]
        if len(path)==L:
            return tuple(path) if root in G[u] and path[1]<u else None
        for v in sorted(G[u]):
            if v>root and not used>>v&1:
                r=dfs(root,path+[v],used|1<<v)
                if r:return r
        return None
    for root in sorted(G):
        for second in sorted(G[root]):
            if second>root:
                r=dfs(root,[root,second],(1<<root)|(1<<second))
                if r:return r
    return None


def main():
    controls=[((5,7,7,3,2),5),((7,7,7,3,2),6),((7,5,7,4,2),2)]
    for conf,expected in controls:
        n,m,p,ka,kb=conf
        unseen=all_stars(*conf);count=0;members=0
        while unseen:
            A,B=min(unseen)
            O={transform_star((A,B),n,m,p,gc,gl,gr)
                 for gc in transformations(n) for gl in transformations(m) for gr in transformations(p)}
            assert O<=unseen
            unseen-=O
            w=find_exact(make_graph(n,m,p,A,B),16)
            assert w is not None
            validate_cycle(make_graph(n,m,p,A,B),w)
            members+=len(O);count+=1
        assert count==expected
        print(f'{conf}: {members} labeled stars, {count} orbits, explicit C16 for each')

    # The two remaining C7-C7 double-link exceptions in the same
    # labelled star represent one isomorphism class when equal leaves
    # may be interchanged.
    A=((0,0),(2,2)); B=((3,0),(5,2))
    first=(A,B,(4,3)); second=(A,B,(6,5))
    def act(case,gc,gl,gr,swap):
        A,B,(u,v)=case
        aa,bb=transform_star((A,B),7,7,7,gc,gl,gr)
        x=(gl[0]*u+gl[1])%7;y=(gr[0]*v+gr[1])%7
        return (bb,aa,(y,x)) if swap else (aa,bb,(x,y))
    O={act(first,gc,gl,gr,swap) for gc in transformations(7)
         for gl in transformations(7) for gr in transformations(7)
         for swap in (False,True)}
    assert second in O
    print('C7+C7 double-link exception: two presentations belong to one full orbit')
    print('PASS: independent exact-C16 graph witnesses and exception equivalence')

if __name__=='__main__':main()