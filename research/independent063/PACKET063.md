# Packet 063 — boundary path spectra, infinite forbidden windows, and quotient packing

14 December 2026. **Partial research theorem.** Extends the canonical exceptional four-ring fragment from [independent packet 062](../independent062/HEPTAGON_THREE_NEIGHBORS.md) at revision df2010c4f96f57677ce1c9b5b98a3cc0c12a4c99. The unrestricted Erdős–Gyárfás conjecture remains open. The finite certificate was executed locally, with an independent NetworkX all-simple-path enumeration and separate bitset convolution cross-check. No Lean or hosted CI verification is claimed.

## Model

Let F be a spanning C5/C7 2-factor of a simple cubic dyadic-cycle-free graph. Suppose the canonical packet 062 fragment S occurs, with central C7 labeled 0..6, triple-linked pentagon P labeled 7..11, double-linked pentagon Q labeled 12..16, and double-linked heptagon R labeled 17..23. Each ring has its usual consecutive and closing edges. The seven links are (0,7), (2,9), (4,11), (1,12), (3,14), (5,17), (6,20). Its ten candidate boundary ports are 8,10,13,15,16,18,19,21,22,23. We use only the edges of this subgraph, even if the ambient graph contains an additional chord.

For distinct ports a,b let S_ab be the set of edge lengths of all simple a-to-b paths in S. An external factor detour starts at a, visits m distinct factor rings outside S in succession, and ends at b, using one matching link between consecutive rings (m+1 links in total). It uses a simple rim arc on each of the m outside rings. The endpoints can be on the same or different leaves. Fix the actual matching links; at each intermediate ring the incoming and outgoing contact sites are distinct by cubicity.

The possible arc-plus-one-link pairs for the five ring/contact types (C5,d=1), (C5,d=2), (C7,d=1), (C7,d=2), (C7,d=3) are respectively (2,5),(3,4),(2,7),(3,6),(4,5). Let their counts be p,q,s,t,h. Then the external path spectrum E is exactly the Minkowski sum of these pairs, shifted by 1. The set S_ab+E consists entirely of lengths of actual simple cycles: the two paths share exactly their endpoints, their intermediate factor rings are distinct and outside S, and all rim arcs are simple. In particular an intersection with the powers of two is a valid contradiction. This reasoning does not assume quotient cycle lengths survive contraction.

## A. Exact finite classification

The checker enumerates all simple internal paths by a visited-vertex DFS. Across all 45 port pairs, it verifies:

- min S_ab <= 7, max S_ab >= 18, and all lengths are in [1,23];
- adjacent sorted spectrum elements differ by at most 5;
- S_ab contains every residue class modulo 3 and modulo 5.

It then enumerates every unordered five-type composition of m for 0 <= m <= 30. Ordering of types cannot affect the Minkowski sum, so this is complete for fixed link choices and direct rim-arc detours. The independent bitset calculation uses only the actual short and long contributions, not a residue criterion.

There are exactly 14,608,440 port-pair/composition cases. Numbers of cases with no dyadic cycle in the two-path spectrum, in order m=0 through 30:

    5,0,4,0,0,0,0,254,1162,770,128,2,0,0,0,254,2584,11450,34068,68438,88190,77116,49784,24299,8579,1966,194,2,0,0,0

Thus m=1, 3..6, 12..14 and 28..30 are impossible for every port pair. At m=7 the only arithmetic survivors join different leaves. At m=2 the four surviving pair/composition cases are exactly:

| Ports | Counts (p,q,s,t,h) |
|---|---|
| 21,22 | (0,0,0,1,1) |
| 21,23 | (1,0,1,0,0) |
| 21,23 | (0,1,0,0,1) |
| 22,23 | (0,0,0,1,1) |

These are arithmetic survivors, not assertions that their ambient cubic completions exist.

At m=0 the only direct-edge survivors are (15,16),(18,19),(21,22),(21,23),(22,23). Four of these are already rim edges. Since the graph is simple, the only possible extra edge within the fragment is the R chord (21,23). If it occurs, those two ports are no longer available as external attachment sites. There are therefore exactly eight or ten external attachments, each an actual matching edge.

## B. Infinite forbidden windows

**Theorem.** For every integer k>=5 and c in {2,3,4}, an external detour through m=2^(k-2)-c distinct outside factor rings forces an actual simple cycle of length exactly 2^k.

Proof. The finite checker proves the exact target (not just some dyadic target) for k=5,6,7, i.e. m=4..6,12..14,28..30. For k>=8, m>=32. Set u=q+h, v=p+t, w=s, D=2p+q+2s+t, T=u+3v+5w. The possible external lengths are

    1+4m-D+i+3j+5l,  0<=i<=u, 0<=j<=v, 0<=l<=w.

For target 2^k=4m+4c, put z=4c-1 (one of 7,11,15). We need an internal path length L in S_ab and increments totaling X=D+z-L. Always 0<=D<=T and T>=m.

If u>=4, the increments cover every integer in [0,T]: start with the u unit increments and insert each remaining increment, at most 5, extending the integer interval without gaps. We need L in the closed interval [z+D-T,z+D]. This interval contains z and has length T>=32. The finite spectrum facts give min S_ab<=z<=max S_ab, with successive gaps at most 5. If either extreme lies in the interval, use it; otherwise the interval is contained between those extremes and cannot avoid all spectrum elements. Thus 0<=X<=T.

If u<=3, every nonunit type contributes at least one both to D and to T-D. Hence D,T-D>=m-u. For every L in S_ab, the bounds 1<=L<=23 and 7<=z<=15 imply

    X >= m-19 >= 13,
    T-u-X >= m-20 >= 12.

If v>=4 and w>=2, every integer in [10,3v+5w-10] is representable as 3j+5l within the bounds. To see this, fix its residue modulo 3 and use the allowed l values of that residue after multiplication by 5. The smallest is at most 2 and the largest is at least w-2. Consecutive l differ by 3. The corresponding progressions of 3j have step 3 and starts differing by 15; v>=4 makes them gap-free within the residue. Their union starts at most 10 and ends at least 3v+5w-10. The bounds on X put it inside this interval. No units are needed.

If w<=1, choose L with L congruent to D+z modulo 3, using the spectrum residue property. Then X is a nonnegative multiple of 3 and X<=3v+5w-12<=3v. Use j=X/3, i=l=0.

In the remaining case v<=3, choose L with L congruent to D+z modulo 5. Then X is a nonnegative multiple of 5 and X<=3v+5w-12<=5w. Use l=X/5, i=j=0.

Every case constructs the desired two simple paths of total length exactly 2^k. QED.

This excludes infinitely many separated windows of external path lengths: 4..6,12..14,28..30,60..62,124..126,... . It is not a contiguous all-length theorem; for example the finite m=7 survivors prove that a single arbitrary direct detour need not close dyadically.

## C. Quotient packing theorem

Assume additionally the primitive cubic conditions of packet 061: G is 3-connected and every three-edge cut is trivial. By its Corollary F the underlying simple factor quotient H has minimum degree >=3. In this setting:

**If the canonical fragment occurs, G has at least 204 vertices. If its R leaf has no chord, G has at least 244 vertices.**

Proof. Delete the four fragment rings from H to obtain J. Let the roots be the outside factor rings that receive an external matching edge from the fragment. By the m=1 exclusion, no outside ring receives two of those attachments, so the number n of distinct roots is 8 (if the permitted chord exists) or 10 (otherwise). Each root has exactly one actual attachment to the fragment, hence one simple-quotient neighbor in the fragment. Each root has degree at least 2 in J; every nonroot of J has degree at least 3 in J. There are no other attachments by definition.

Two roots may be adjacent only in the m=2 exception table; in particular any such adjacency must be between ports among 21,22,23. These root edges form a matching, because a two-edge path between distinct roots through a third root would have m=3, which is forbidden. Therefore at most one root edge exists, and none if the permitted chord is present.

For each root r, let B_r consist of r and all nonroots reachable from it by a path in J of length at most 2 with every vertex after r a nonroot. Each B_r has at least four vertices. If r has no root neighbor, it has two distinct nonroot neighbors; either neighbor has at least three neighbors in J, none of which can be another root (an m=3 detour), so there is a fourth vertex within distance 2. If r has a root neighbor, it still has one nonroot neighbor, and that neighbor has at least two other nonroot neighbors. This also gives at least four.

The B_r are pairwise disjoint: an intersection would give a simple r-to-s path through nonroots of length 2..4 in J (m=3..5), by trimming intersecting paths if necessary. Likewise any edge between B_r and B_s, except an edge directly joining the roots, would give a simple path of length 2..5 (m=3..6). These lengths are all forbidden by A. These statements remain valid when r and s themselves are adjacent, because the constructed alternate path still exists.

Thus the union of the balls has at least 4n rings. Group balls into singleton groups and, if present, one group formed by the adjacent pair of roots. Each group must have an edge to a vertex of J outside all the balls. Otherwise in the original graph the corresponding union of rings would have exactly one or two actual links leaving it, all going to the four-ring fragment. That contradicts 3-connectivity (in particular edge-connectivity >=3). No other group has an edge to it by the preceding paragraph.

Any outside vertex x not in the balls can be adjacent to at most one ball for each of the three leaves P,Q,R. Indeed, if x meets two balls whose roots originate at the same leaf, joining the two within-ball paths through x yields a simple root-to-root path in J of length 2..6 (m=3..7). The m=3..6 exclusions and the same-leaf m=7 exclusion in A rule this out. Disjointness of the balls guarantees simplicity. Therefore each such x can serve at most three groups. There are at least n-1 groups, so there are at least ceil((n-1)/3) additional rings (three in both cases).

Counting the four fragment rings, H has at least 4+4n+3 rings, i.e. 39 or 47. The total number of factor rings must be even because every ring has odd order and the cubic graph has even order. Thus H has at least 40 or 48 rings. At least two are heptagons, and all others have length at least five. Consequently |V(G)|>=5*40+4=204, or >=5*48+4=244 in the chordless R case. QED.

The proof uses the quotient minimum-degree theorem from 061 and canonical classification from 062 as explicit dependencies, in addition to the finite path certificate here. It does not establish a universal lower bound for all counterexamples.

## Replay and limits

    python3 -I verify_external.py > results.json

The script emits all 45 exact spectra, the case counts for every m, and all m=0,2 exceptions. A separate run with NetworkX all_simple_paths and an independently written type-count convolution agreed with the stated counts. No randomness is used. The infinite-window argument and packing proof are written proofs, not yet Lean formalizations.

Next attack: exploit outside multi-detour cycles or a structural theorem guaranteeing a detour in one of the forbidden windows. Arbitrarily long gaps remain between windows. In particular the packing result is not a contradiction without an independent upper bound or forced path theorem. The general minimum-degree-three conjecture, other factor types, and configurations without a three-neighbor chordless heptagon remain open. No branch has been merged.
