# Packet 088 — mixed two- and four-vertex chain obstruction

15 December 2026. Written structural reduction with two independently implemented finite cycle checks. Not a Lean theorem or a solution of Erdős #64.

## Provenance

Freshly resolved odd-descent HEAD 666770811c5f20e715207462d431ccf3a34af565, cycle-factor-061 HEAD 0b5b63d86bc7df568f1b9e93ec646c266eedbe46, packet 067 draft PR 17 HEAD 3ff9d11db2ad718d61d22459b0fcbde7b86aae83, packet 068 draft PR 18 HEAD 07b9c6d155b161e4079aee3a614175f74f1451d4, packet 086 HEAD 22812900c1c706e1b951d2ac49415b628e0da9f4 and packet 087 HEAD 320a4f05ca562f9c5d34dca0f99353ec11d83ede. Read the starting branch READMEs (which separate Lean path lifting and accounting from written structural theorems), and packets 067, 086, 087. No historical Lean rebuild or full audit of packets 048–061 this run. This attack uses the minimal-shore chain, not a forced occurrence of the unequal-arm fragment.

## Theorem

Under the all-cubic inclusion-minimal four-shore hypotheses of packet 086, any nine consecutive intermediate blocks of order at most four contain a simple C4, C8 or C16. Moreover, any eight consecutive intermediate blocks of order at most four in a dyadic-free completion must ALL have order two. Seven consecutive small blocks can have at most one order-four block. These are actual cycle lengths, not quotient lengths. The theorem is conditional on the existence of the chain.

## A. Exact classification of a small intermediate block

Write L=A_(i-1), W=A_i minus A_(i-1), R=V(K) minus A_i. K is the simple 3-edge-connected cubic core and no marked edges meet W. Both exterior cuts have size three. Each vertex on either side of a nontrivial three-cut has at most one cut edge: moving a vertex with two or more crossing edges would produce a cut of size <=2 while both sides remain nonempty. Thus the cuts are matchings.

For |W|=2, packet 087 proves that W is an edge, with one incidence into L and R at each vertex, and exactly one edge bypassing W from L to R. That bypass cannot bypass another block by packet 086's no-long-bypass identity.

For |W|=4 the identity in 086 forbids a bypass. Hence exactly three edges enter from L and three leave to R; cubic accounting gives exactly three edges internal to W. Each vertex has at most one edge to each exterior side, so every vertex has internal degree >=1. A disconnected simple graph on four vertices with three edges must contain an isolated vertex (or have at most two edges if its components both have two vertices). Thus the induced graph is a tree, either the star K1,3 or the path P4.

In the star, each leaf has one incoming and one outgoing incidence. In P4, both endpoints have one incoming and one outgoing incidence, while its two middle vertices each have one exterior incidence. One middle incidence enters and the other leaves because the incoming and outgoing cut sizes are both three. Reflection allows the incoming port set to be (0,1,3) and outgoing (0,2,3), where 0-1-2-3 is the path. The star has incoming and outgoing set (0,1,2), with center 3.

## B. Exhaustive normalized generation

Maintain three frontier stubs (a left endpoint and a bit denoting whether it has already bypassed a block). Start with three distinct negative external labels. Their edges are not added to the internal graph. All three start fresh, which permits a superset of actual left-boundary states. Relabeling these indistinguishable external labels loses no internal graph. At every step:

- Add a two-vertex block by selecting one fresh stub to bypass, joining the remaining two stubs bijectively to the new vertices (their labels can absorb the permutation), adding their internal edge, and replacing the frontier with the bypass stub flagged old and the two fresh outgoing stubs.
- Add a star by connecting the three stubs to its three leaves, with one arbitrary permutation sufficient by leaf symmetry. Replace the frontier with its three leaves.
- Add a path by connecting the three stubs in every permutation to the incoming port set and replacing the frontier with the outgoing set above. At the initial block all permutations are equivalent because the external labels do not add edges.

A bypass cannot persist across a second block. At a four-block all three stubs must be consumed. Each actual strip has a representation by induction, since these are exactly the block types and all their allowed connections. No identification of distinct real vertices is made, and all edges and lengths are kept unchanged. Ignoring the uncompleted exterior incidences is safe for finding internal cycles. The enumeration may count equivalent labelled configurations and permissive boundary states, but cannot lose an actual induced strip.

A newly created cycle must meet a fresh vertex. The Python verifier deletes that vertex conceptually and searches for a simple path of length k-2 between two distinct neighbors, avoiding the deleted vertex. The C++ verifier independently performs direct closed-cycle DFS with a 64-bit visited set. On finding C4, C8, C16 or C32 the prefix is permanently discarded, since subsequent extensions retain every old vertex and edge. Each possible nine-block strip has at most 36 vertices, so these are all the relevant dyadic lengths. A prefix at any depth may contain at most 4d vertices.

## C. Local replay, exact counts

Columns: depth, tested extensions of surviving prefixes, survivors, first hit C4, C8, C16, C32.

    1   3   3   0   0   0 0
    2  29  23   5   1   0 0
    3 223  51  53 119   0 0
    4 483  79 117 285   2 0
    5 747  97 194 411  45 0
    6 909  64 230 489 126 0
    7 591  19 143 320 109 0
    8 173   2  40  95  36 0
    9  18   0   4  10   4 0

3176 tested prefixes, of which 2838 were discarded (786 C4, 1730 C8, 322 C16). 338 survivors are counted across different intermediate depths; there are zero at depth nine. At depth eight both surviving representations have word 22222222. At depth seven the only surviving words are 2222222 and the seven words obtained by replacing one 2 by P. S denotes the star and P the four-vertex path. Five consecutive four-blocks also cannot survive, since the depth-five positive words all contain a 2. These are local controls, not completed counterexamples.

Both implementations were executed locally with matching aggregate counts:
    
    python3 -I research/independent088/verify_mixed.py
    g++ -O3 -std=c++17 research/independent088/verify_mixed.cpp -o /tmp/mixed088
    /tmp/mixed088 9

The local C++ Git blob 66a4ccce52dfdf6db6fb230eb999497c731ae5b5 matches the connector-reported blob exactly. Python local Git blob 05e6cd761aa0fb29660c6a6afcdfc5c1fc7424a5 differs from reported 4eb85d0928d86c100e935d569590e50a6fb22203 despite visually matching fetched source. Byte-for-byte Python identity is not established; rely on the hash-matched C++ replay for aggregate certification.

## D. All-order consequence

The m intermediate blocks have positive even orders. Every group of nine consecutive blocks has at least one of order >=6. Partition into disjoint groups of nine and a remainder; hence

    sum |W_i| >= 2m + 4 floor(m/9).

This doubles packet 087's excess term. It is valid at every ambient order, without imposing that all intermediate blocks are small. The lower bound 22 for nontrivial four-shore order and the earlier conditional 558 fragment completion bound remain unchanged. No order-independent chain length bound yet: order-six or larger blocks may interrupt the strips. Next classify six-vertex blocks (connected unicyclic under these hypotheses), and test exact passage compatibility without contracting lengths.

No new Lean theorem, external review, or full conjecture resolution. The mixed-degree extension remains restricted to an all-cubic selected shore satisfying packet 086's localized conditions.

Astra run 49378627091 has three terminal failed jobs and three unexpired artifacts, rechecked this run. The credit_balance_exhausted diagnosis is inherited from December 14, not freshly reread. No additional paid API requests, Codex credits, secret access, or merges.
