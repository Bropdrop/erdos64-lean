# Packet 092 — twelve-vertex classification and arbitrary-order terminal-ball packing

15 December 2026. Conditional written mathematical proof plus finite exhaustive certificate; not Lean-formalized, not a complete proof of Erdős #64.

## Provenance and scope

Fresh HEADs: research/odd-descent 666770811c5f20e715207462d431ccf3a34af565; research/cycle-factor-061 0b5b63d86bc7df568f1b9e93ec646c266eedbe46; research/short-arms-067 3ff9d11db2ad718d61d22459b0fcbde7b86aae83; research/eight-block-metric-090 b7519d83b10f8733490226356bf28e1bf7705b52; research/ten-block-transfer-091 da2af64ea54daad92bb977e3d1f838bc62ea17cd (base). Read 090 and 091 including the latter's exact transfer implementation. Earlier 048–068 are inherited dependencies, not comprehensively reaudited here; historical Lean archive not rebuilt.

Use the conditional minimal-shore chain of packets 086–091: simple cubic core K, four distinct marked edges, the local cut criterion, and nested nontrivial three-cuts that are matchings. Intermediate regions W are unmarked, positive even order. For |W|>=4 they are connected, have no bypass, and have cut six; the two-block obeys the restricted bypass rule. Within W there are no C3, C4 or C8 in the primitive dyadic-free setting. For every subset A of W of order >=3, 3|A|-2e(A)>=5, the unmarked local cut criterion. Nothing here establishes those hypotheses for arbitrary counterexamples.

## 1. Complete classification of order twelve under these hypotheses

A 12-block has exactly 15 internal edges and cyclomatic number four. Prune leaves; cyclomatic number is unchanged. In the remaining connected subcubic core of minimum degree two, the degree sum gives exactly six degree-three vertices. Suppression of maximal degree-two chains produces a connected cubic multigraph on six vertices with nine edges, allowing loops and parallel edges. This is only an enumeration device; every edge length is restored before cycles or distances are tested.

Generate all labeled cubic multigraphs recursively. At each vertex i, choose its loop count and the multiset of neighbors with labels greater than i, exhausting its remaining degree and never exceeding a later vertex's remaining degree. This uniquely represents every labeled cubic multigraph by its ordered multiplicities. Filter connectivity and retain the lexicographic representative of each orbit under all 6! permutations. Exactly 17 kernels remain. For each, allocate 0..6 subdivisions over its nine edges by weak compositions, ordering lengths on identical parallel edges without loss. Restore the chains, reject nonsimple graphs and any simple C3/C4/C8. Restore deleted leaves in every possible order up to order twelve with maximum degree three. This covers all pruned-tree attachments because each has a reverse leaf-pruning ordering. Test every subset of order at least three for the local cut criterion. Isomorphism grouping uses exact degree-preserving adjacency/nonadjacency bijections.

The exhaustive result is 134 distinct normalized labeled cores, all already of order twelve; no core of smaller order survives. All 134 pass the local cut test and fall into exactly ten isomorphism classes. In particular every admissible twelve-block has six vertices of degree three and six of degree two, no leaves, and six distinct interface sites. All ten are bridgeless. The two matching cuts partition the six degree-two vertices into disjoint triples. There are 20 ways to choose the input triple and six input labelings, hence 1200 raw twelve-block interface templates with arbitrary output labels up to frontier permutation.

Graph6 representatives (vertex labels in ascending order, exact strings):

    KsOi@COAG_?`
    KsOaHOOAG_?`
    KsOi?C`E?_?`
    KqGS?D@H?o@_
    KoO[a?`H?_@@
    KoSSa?DG?Oc_
    KcOtB?O?GO`_
    KcOdB?OAGg@_
    KcOtA?`C?O`_
    K_GTC`GP@GB?

A separate local NetworkX check covered each of the 134 raw graphs by exactly one representative, checked absence of C3/C4/C8 via directed simple-cycle enumeration, and found all representatives bridgeless. Their diameters have distribution 3:1, 4:6, 5:3; the maximum sum of three pair distances among degree-two ports is eleven. This cross-check shares the raw generator and is not a wholly independent enumeration.

## 2. Exact three-frontier transfer

Use 091's exact cap-16 recurrence and size-word retention. A simple cycle crossing a three-edge frontier crosses exactly twice. A new simple output path can make at most one excursion into the old prefix. The zero-weight virtual edge representing that excursion is required to be traversed and can then be replaced by a simple old-prefix path disjoint from the new block. Outgoing unfinished edges weigh one, incoming continuations zero; physical lengths are preserved. Nonnegative weights justify truncation at 16. Canonicalization permutes all three spectra and the bypass flag. The initial empty three-terminal prefix is permissive and covers arbitrary consecutive runs. All lower-order shapes and the two-block bypass restriction are inherited from 089–091.

At maximum block order twelve the 2265 raw templates reduce to 1773 exact signatures. Results:

    depth   tested   accepted   states   size words   max total order
    1         1773       1773      211            6                12
    2       374102       1023      320           28                18
    3       567229        518      174           60                18
    4       308402        209       74           72                18
    5       131157         79       28           56                16
    6        49624         27       11           28                16
    7        19496          7        5            8                16
    8         8861          1        1            1                16
    9         1772          0        0            0                 0

Total 1,462,416 compressed transitions, 3637 accepted before canonicalization; not counts of distinct graphs. All size words are retained. Every consecutive run of blocks of order <=12 has at most 18 vertices in total and at most eight blocks. No run of five or more such blocks contains a twelve-block. The sole surviving eight-block word is eight twos and its canonical state is (0,65232,130848,130440). At maximum order ten the new standalone implementation reproduces all 091 counts exactly.

## 3. New arbitrary-order theorem: terminal-ball packing

This is a written argument, independent of exhaustive classification of larger blocks. Let B be a connected intermediate block with no bypass and with the same local cut criterion and girth >=5. Its three distinct input terminals are x,y,z. All six exterior incidences belong to the two matching cuts. In particular each vertex has at most one input and at most one output incidence, and all other incidences are internal, totaling three per vertex.

**Lemma.** If the three input pair distances are all >=7, then |B|>=22. If one input has distance >=8 to each other input, then |B|>=24 (using even order). If in the latter case every output terminal is at distance >=3 from every input terminal, then |B|>=28.

Proof. Use distances internal to B. Radius-three balls centered at the three inputs are pairwise disjoint because the pair distances are >=7. No other input occurs in any of these balls. For an input root v, write L_j for its distance-j layer and Q_j for the ball of radius j. Let o be the number of output incidences in Q_2. Across the three roots the o's sum to at most three since the Q_2's are disjoint.

The root's internal degree r is either two or one: it has one input incidence and at most one output incidence. Each neighbor of the root has no input incidence, and has degree three or two according as it has no output incidence or one. The absence of triangles and four-cycles implies the children of distinct first-layer vertices in L_2 are distinct; every L_2 vertex has a unique parent. If r=2, then |Q_2|>=7-min(o,2). If r=1, one output incidence is already at the root, so o>=1, and |Q_2|>=4-min(o-1,1). In particular |Q_2|>=3 in either case.

Apply the local cut criterion to Q_2. Its ambient cut has size >=5. Exactly one input incidence and o output incidences leave B from Q_2, so at least 4-o edges run internally from L_2 to L_3. A vertex of L_3 has at most one neighbor in L_2 per first-layer branch: two children of the same parent with a shared neighbor in L_3 form a C4. Thus each L_3 vertex receives at most r of those edges. This proves
    |Q_3| >= |Q_2| + ceil((4-o)/r).
For the special case r=1,o=1, Q_2 consists of the root, its unique neighbor and two second-layer vertices. Both second-layer vertices have internal degree three and no edge between them (that would be a triangle). Their four forward edges go to four distinct third-layer vertices, since a shared neighbor would be a C4. Hence |Q_3|>=8 in this case.

Taking the weaker of the two root-degree cases for each possible o gives the table
    o                 0   1   2   3
    lower |Q_3|       9   8   5   4
The minimum sum of three entries subject to sum(o)<=3 is 22 (attained in the numerical relaxation for allocations 0,0,3 and 0,1,2). Disjointness proves |B|>=22.

If one input, say x, has distances >=8 to both others, the radius-four ball about x is still disjoint from the other radius-three balls (4+3<8). Connectedness and either distance >=8 ensure at least one vertex in L_4(x). Hence |B|>=23, which rounds to >=24 because the order of an intermediate block is even. If no output lies in any input's radius-two ball, all three o's are zero, so |B|>=3*9+1=28. QED.

Application: the unique cap-16 state after eight consecutive two-blocks gives incoming pair distance lower bounds (8,9,7), since each prohibited internal path length would close with a prefix path to create a cycle of length 4,8 or16. The new lemma applies with input 0 as x. Consequently the following block has order >=24, improving the prior >=14 by ten vertices; the same holds for a preceding block by reversing the chain. Every possible successor of orders 14,16,18,20,22 is thereby eliminated without enumerating any of them. All smaller orders were already excluded by the exact transfer search. The >=28 refinement holds for successors satisfying the indicated output-separation condition. These are necessary, not sufficient, conditions on larger blocks; no claim that an order-24 successor exists. The ball lemma itself does not rely on the C8 exclusion except insofar as the distance constraints are obtained from a dyadic-free prefix.

## 4. Stronger global chain inequality

Let m count the intermediate blocks, w_i their orders. Divide them into runs of r small blocks (orders <=12), each followed by a large block (>=14), plus a possible trailing small run. By section 2, r<=8. For r<=7 a completed group's order is >=2r+14 >= (7/2)(r+1). For r=8, the small blocks are eight twos, so by section 3 the next block is >=24 and the group has order >=40 >= (7/2)*9. The final run has order >=2r >= (7/2)r-12. Thus
    sum_i w_i >= ceil((7m-24)/2).
Also every disjoint group of nine contains a block >=14, giving sum_i w_i >=2m+12 floor(m/9). Take the maximum with 2m. The asymptotic coefficient improves from 13/4 in 091 to 7/2. This is conditional on the minimal-shore chain; it does not force arbitrary-size blocks to disappear or prove an unrestricted length-preserving reduction.

## 5. Replay and remaining uncertainty

    python3 -I research/independent092/verify.py 10 12

Both configurations ran locally; uploaded verifier blob 283985daf14f5f1aeb339b77214e4c3c6228847d matches the executed local Git blob. The numerical packing table is checked in the script; the graph-theoretic packing proof is written mathematics, not a Lean theorem. The NetworkX cross-check described above was run separately and is not included in the standard-library verifier. The transfer recurrence is inherited, not independently reimplemented at all 1.46 million transitions. No graph-level exhaustive cross-check of those transitions, new Lean proof, merge, or external peer review.

Next investigate stronger ball estimates using the missing C8 condition and two-sided terminal compatibility, especially seven-two runs; then seek an arbitrary-size exact length-preserving reduction. The remaining obstruction is global compatibility and unbounded intermediate blocks, not the order-twelve classification.

Astra run 49378627091 freshly checked: all three jobs completed with failure; three unexpired artifacts remain. The terminal credit_balance_exhausted diagnostic is inherited from December 14, not reread here. No new paid submissions, Codex credits, secret access or permission changes.
