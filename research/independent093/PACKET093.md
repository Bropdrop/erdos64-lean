# Packet 093 — radius-three completion obstruction at order 26

15 December 2026. Conditional written reduction to a small exhaustive certificate. Not Lean-formalized; no claim of a proof of Erdős #64.

## Provenance

Fresh branch heads: odd-descent 666770811c5f20e715207462d431ccf3a34af565; cycle-factor-061 0b5b63d86bc7df568f1b9e93ec646c266eedbe46; short-arms-067 3ff9d11db2ad718d61d22459b0fcbde7b86aae83; eight-block-metric-090 b7519d83b10f8733490226356bf28e1bf7705b52; ten-block-transfer-091 da2af64ea54daad92bb977e3d1f838bc62ea17cd; twelve-block-packing-092 83d8e2128baf977c12d193c651a2534025ddc584 (base). Read 092 and its verifier. Earlier packets are inherited, not comprehensively reaudited; no Lean archive rebuilt. Astra workflow 49378627091 has three completed failed jobs and three unexpired artifacts; credit_balance_exhausted is the inherited sanitized diagnostic, not reread here. No paid calls.

## Theorem (conditional on the primitive block model)

Let B be a connected simple intermediate block of even order, with three input incidences at distinct vertices x,y,z and three output incidences at distinct vertices. An input and output may coincide. Each vertex has three total incidences including its internal edges and its input/output incidences. Assume no simple C3, C4, C8, and for every vertex subset S of order at least three, 3|S|-2e_B(S)>=5.

If all three internal input distances are >=7, then |B|>=24. If in addition d(x,y),d(x,z)>=8, then |B|>=28. If no output is within distance two of any input in the latter setting, then |B|>=34.

In particular, using the incoming pair-distance certificate (8,9,7) from 092, the successor of eight consecutive two-blocks must have order >=28, not merely >=24. The reverse statement follows by interchanging input and output. No successor of order 24 or 26 can satisfy these hypotheses. The argument does not prove existence of an order-28 block.

## 1. Exhaustive local ball table

Use internal distances. For a single input root v let Q_j be its radius-j ball and L_j its distance-j layer. The other inputs are outside Q_3. Let r be the internal root degree, necessarily 1 or 2, and let o be the number of output incidences in Q_2. Because each cut is a matching, there are 2-r outputs at the root, and each other vertex has at most one output incidence.

The following are minima in a relaxation that deletes every edge within L_3 and all edges leading beyond Q_3:

    r    o    minimum |Q_3|    enumerated patterns
    1    1          8                   1
    1    2          5                   3
    1    3          4                   2
    2    0         11                  63
    2    1          9                 198
    2    2          7                 236
    2    3          6                 130

Pattern counts include repeated representations, not isomorphism classes.

Enumeration completeness: assign an output flag to each of the r first-layer vertices. No triangles or squares imply that each has exactly 2 minus its output flag distinct second-layer children, and no second-layer vertex has two parents. Assign output flags to the second layer, then enumerate all possible edges between second-layer vertices of different parents (siblings would form triangles). Enforce internal degrees <=3 minus output flags; the unfilled degrees give the multiset of stubs to L_3. Q_2 has at least three vertices and the cut inequality implies at least 4-o such stubs. No L_3 vertex can receive two edges from children of one parent (C4), so each L_3 vertex receives either one stub or a pair from different parents. Enumerate all such partitions of stubs. All L_3 vertices are represented, since each has a shortest path to the root. The largest possible ball is 1+2+4+8=15, so the local search is exhaustive for arbitrary |B|. Test C3/C4/C8 and the cut inequality on all subsets of the partial graph. Deleting edges cannot create cycles or violate the lower bound on 3|S|-2e(S). Hence every actual ball maps to an accepted partial pattern. The table is a necessary lower bound, not a realizability claim.

A direct check of the most improved entry (r,o)=(2,0): let the first-layer vertices be A,B, and their children a,b and c,d respectively. Cross edges in L_2 form a matching, as a common endpoint would make a square. If there are zero cross edges, the eight forward stubs need at least five L_3 vertices: four would have to realize all four cross pairs (no repeat pair because of C4), forming a C8 alternating between L_2 and L_3. If there is one cross edge, say ac, there are six forward stubs. Three L_3 vertices would require the other three distinct cross pairs, ad,bc,bd (ac would give a triangle). Writing X for the shared child of a,d and Y for that of b,c gives the C8 A-a-X-d-B-c-Y-b-A. Thus there are at least four L_3 vertices. If there are two cross edges, say ac,bd, then any shared L_3 vertex between a,d or b,c gives a C8 through the root and both cross edges (for instance v-A-b-d-X-a-c-B-v). Matched cross pairs are forbidden by triangles. Hence all four remaining forward stubs have separate L_3 vertices. In all cases |Q_3|>=11, improving 092's bound 9.

## 2. Disjoint balls and tight remainder completion

The three Q_3 balls are disjoint since 3+3<7. Their output budgets o sum to at most three. The minimum sum of the table entries is 24, established by enumerating the seven possible (r,o) types in triples. This gives the first conclusion.

For the second conclusion write R=B minus the union of the three radius-three balls. The x-ball cannot have an edge to either other ball, since such an edge gives input distance at most 3+1+3=7. Connectedness implies R is nonempty and some R vertex has an edge to another ball. Suppose |B|<=26. Since |R|>=1, the sum of the three lower bounds is <=25. The numerical enumeration shows every such triple spends all three output incidences in Q_2, and each individual type belongs to {(1,1),(1,2),(2,0),(2,1)}. In particular there is no output in L_3(x) or R. No input is there either.

For the x-ball type t, let T(t) be its table entry. Since the other two balls together have at least 24-T(t) vertices, |Q_3(x)|+|R|<=T(t)+2. In any such graph the remaining degree of every L_3(x) vertex must be filled using edges within L_3(x) and to R; it cannot be filled by edges to the other balls or by an exterior incidence. Every R vertex has degree at most three in this partial graph. Some R vertex must have free degree for an edge to another ball. There must also be at least one x-ball--R edge.

Enumerate all Q_3(x) patterns with room for a nonempty R within this budget. Add all possible missing L_3 degrees by taking the first unsaturated L_3 vertex and choosing all distinct neighbors for its missing degree among L_3 and R vertices with spare degree, excluding existing edges and itself. Edges within R are omitted, a relaxation that cannot destroy the representation of a valid graph: deletion preserves all the tested cycle and cut restrictions, and cannot decrease free capacity of R. Check the forbidden cycles after each addition, and the local cut inequality at completion. Require at least one R vertex adjacent to the ball and at least one R vertex with degree below three.

Results:

    x-ball type    ball/remainder prefixes    surviving completions
    (1,1)                     2                        0
    (1,2)                     2                        0
    (2,0)                    56                        0
    (2,1)                    58                        0

The enumeration contradicts |B|<=26. Even order gives |B|>=28. If all o=0, each ball has at least eleven vertices, and nonempty R gives >=34 directly.

## 3. Scope, replay, and remaining gap

Run: python3 -I research/independent093/verify.py

The standalone standard-library verifier was executed locally. Uploaded blob 8f1e92e353241342076db09f48da19cddacef010 equals the local executed Git blob. No arbitrary model-generated code was run. The proof of coverage is written; the finite enumeration is not a Lean theorem or independently replayed by a second implementation. Packet 092's transfer and its hypotheses are inherited, not newly certified here.

The 8-small-block plus large-block group bound rises from 40 to 44 vertices (eight twos plus >=28). The asymptotic 7/2 chain coefficient of 092 does not improve from this fact alone: the seven-small-block case still permits the prior numerical bound. More importantly, no upper bound on arbitrary block order or unrestricted reduction to this primitive chain is established. Those remain the broad logical gaps, not an order-26 enumeration gap. Next test two-sided terminal compatibility for larger blocks and exact length-preserving descent outside the cubic core; do not infer a complete solution from increasingly large necessary lower bounds.
