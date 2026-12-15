# All-scale residual ring chords, short corridors, and order 88

15 December 2026. Written restricted proof plus exhaustive finite arithmetic certificates. Not a full proof, new Lean theorem, or externally reviewed result.

## Dependencies and scope

Assume a globally minimum-order counterexample among ALL finite simple nonempty minimum-degree-three graphs, with the additional hypotheses of cubicity and a spanning induced pentagon/theta(2,3,3) partition. Let b=P+T, n=5b+2T. The local chord and corridor exclusions themselves need neither global minimality nor cubic saturation: disjoint blocks and matching links suffice.

Pinned parent PR47 b5c29cd0f49fbb6efa498bcca89e3141b6f7885a, especially the triangle restriction, q(u)<=2 for any theta u, even b, and P<=5T-6 for P>=2. PR42 c5c210f7c86ba3adb361657514d30c31d016a30c supplies the mixed dyadic lift classification, bundle multiplicities, and singleton residual cycle links at the theta. These are inherited written/computer-assisted results, not newly Lean-verified. Rechecked branch heads: odd-descent 666770811c5f20e715207462d431ccf3a34af565; cycle-factor-061 0b5b63d86bc7df568f1b9e93ec646c266eedbe46; packet 067 PR17 3ff9d11db2ad718d61d22459b0fcbde7b86aae83; packet 068 PR18 07b9c6d155b161e4079aee3a614175f74f1451d4. Earlier Lean archives and packets 048–061 were not rebuilt. The present result concerns the later spanning cluster attack, not the unequal-arm completion problem directly.

A residual ring of dyadic length m has one theta u (turn C for m=1 mod 3, D for m=2 mod 3) and m-1 pentagons with E turns. Number blocks 0,...,m-1 with u=0; each pentagon enters at port 0 and exits at port 1, using a cyclic relabeling/reflection. The theta has arms u-a-v, u-b-c-v, u-d-e-v (here the internal branch endpoints are merely labels distinct from the quotient vertex). Charged path lengths (internal simple path plus one link) are A={3,4,6,7}, B={2,5,6}, C={3,5,6}, D={4,5,7}, E={2,5}, F={3,4}. Theta pair types: a with any other port A; bc/de B; bd/ce C; be/cd D. Pentagons E adjacent, F nonadjacent. Independent sumsets on a simple quotient cycle give actual simple host cycles because each block occurs once and the links form a matching. We never lift repeated-block walks.

## 1. All-scale chord theorem

For any dyadic residual ring, every chord from its theta is forbidden. Every pentagon-pentagon chord is also forbidden except the single possible chord from P1 port 2 to P_(m-1) port 4 when m is a power of four. This last exception is genuine in the deficient ring-plus-one-chord subgraph, though not necessarily realizable in a saturated host.

Arithmetic facts (sum denotes Minkowski sum, nE denotes n independent E terms):

* For any theta type X, X+F+nE contains a power of two for n>=1. For X=A,C,D, X+F is respectively [6,11], [6,10], [7,11]. Adding E shifts by 2 and 5, preserving a full integer interval. The endpoints after n additions are L+2n,U+5n. The upper endpoint is at least twice the lower for all n>=3 (also for smaller n in some cases); n=1,2 follow by direct substitution. For B, B+F+E={7,8} union [10,15]. Inductively B+F+nE={5+2n,6+2n} union [8+2n,10+5n], since the two translates overlap/abut above the single omitted integer. The missing integer 7+2n is odd, and U>=2L, so a power exists.
* F+F+nE=[6+2n,8+5n] contains a power for n>=1 (U>=2L for n>=4, direct check n=1,2,3).
* For X=C,D, X+F+F+nE is respectively [9+2n,14+5n] or [10+2n,15+5n]. For n>=5 the upper endpoint is at least twice the lower; n=1,2,3,4 directly contain a power. At n=0 neither interval contains a power. All of these statements use the elementary fact that a positive integer interval [L,U] with U>=2L contains a power of two; here L>=4.

For a theta-pentagon chord, its two cycles have pentagon endpoint turns against ports 0 and 1. A third port cannot be adjacent to both, so at least one cycle has F; that cycle has a theta turn X and at least one interior E (a chord joins nonconsecutive vertices). The first arithmetic fact applies at every scale.

For a pentagon-pentagon chord, consider the arc containing the theta and the other arc. If the theta arc has no F turns at the chord endpoints, both endpoints on the other arc have F; the second fact applies. If the theta arc has exactly one F, the first fact applies (the other endpoint is E). If it has two F and at least one other pentagon, the third fact applies. The only remaining case is the theta triangle, so the chord joins P1 and P_(m-1), and its theta triangle has both endpoints F. In the all-pentagon arc, if at least one endpoint is F, the two endpoint spectra sum to a set containing 6 (EF or FF). Choosing minimum 2 for the m-3 interior E turns yields 2m. If both endpoints on this arc are E, their ports must be exactly (2,4) in the prescribed orientation. The all-pentagon cycle has m-1 E turns and lengths 2(m-1)+3k, 0<=k<=m-1. If m=2 mod 3, 4m is attained by k=(2m+2)/3, which is in range for m>=8. If m=1 mod 3, all its lengths are multiples of three, so no power of two is possible. The theta triangle C+F+F=[9,14] has no power either; the residual ring itself has no dyadic lift by the inherited classification.

Sharpness: in this last ring-plus-chord subgraph every block has at most three selected incident links. Any simple host cycle crossing blocks must enter/leave every visited block through two distinct links, hence it cannot revisit a block. Its quotient cycle is one of the three cycles just analyzed. A cycle inside an individual block has length 5 or 6. Thus the subgraph is genuinely dyadic-free, but has unsaturated ports. QED.

## 2. Exact short exterior corridor certificate

For m=4 and m=8, no simple quotient path of length 2 or 3 between distinct ring vertices can have all its interior blocks outside the ring. Its two concatenations with the ring arcs are simple quotient cycles; the local turn sets give actual host cycles.

The verifier exhausts both choices of residual theta pair and both orientations (four ordered pairs), all unordered distinct endpoints i<j, all three unused contacts at each endpoint, and all multisets of one or two internal turn types among A..F. The order of internal types cannot affect independent sumsets. Each endpoint orientation is handled explicitly: on the forward ring arc i uses its outgoing and j its incoming contact; on the reverse arc the other contacts are used. The theta turn is included separately only when i>0 on the reverse arc. Both sums are computed exactly, without relying on interval overapproximations. In every case at least one sum contains a dyadic length. The verifier derives all local path sets from actual simple-path DFS.

Counts: m=4, length 2: 1296; length 3: 4536. m=8, length 2: 6048; length 3: 21168. Total 33048 exact finite profiles, no failures. This is an exhaustive certificate over turn choices, NOT an enumeration of host graphs. It is intentionally limited to these two scales; no claim here for longer corridors or arbitrary m.

Consequently, the exterior neighbor sets A_i of the ring blocks are pairwise disjoint, and there is no quotient edge between distinct A_i. A common neighbor would give a forbidden length-two path; a cross edge would give a forbidden length-three path.

## 3. Square case: b>=16 (b>=18 without the exceptional chord)

Let m=4. The residual C theta has five singleton bundles (PR46/47 and the pinned port refinement); hence A_0 has size 3 and exactly three actual links to u. Let R be all blocks outside the ring and all A_i. There are no links between distinct A_i, nor from A_i to any other ring vertex.

The graph induced by A_0 has at most two actual links. Any edge inside A_0 forms a triangle with u, so its endpoints must both be pentagons (PR47 no triangle with two theta vertices). It is a singleton. Three such edges would give a triangle on A_0 and three distinct squares through u, contrary to q(u)<=2 (indeed one square already comes from the ring). Therefore the five ports at each of the three vertices in A_0 imply at least 15-3-2*2=8 links to R.

For a pentagon ring vertex P_i let ell_i be its number of actual links to A_i. The all-scale chord theorem and singleton ring links give ell=(3,3,3) without a chord, or (2,3,2) with the exceptional chord. Let s_i=|A_i|; ceil(ell_i/2)<=s_i<=ell_i by multiplicity at most two. At most emax(s_i) links join vertices inside A_i, where emax(1)=0, emax(2)=2, emax(3)=5. For three vertices, if a pair is absent then at most four links exist; otherwise the three form a quotient triangle and at most one vertex is theta, so at most two pairs are doubled and the total is at most five. Hence at least max(0,5s_i-ell_i-2emax(s_i)) links go to R.

All these links must use ports of R. Consequently, with N=8+sum_i max(0,5s_i-ell_i-2emax(s_i)),

    b=7+sum_i s_i+|R| >= 7+sum_i s_i+ceil(N/5).

The verifier exhausts the at most eight size triples in either case and rounds up to even b. The minimum is 18 without a chord and 16 with a chord. Alternatively, in the chord case sum s_i>=4, N>=16 (two endpoints contribute at least three each and the middle at least two), so b>=15, hence 16. Without a chord, sum s_i>=6 and N>=14; if sum s_i=6, N=17 gives b>=17 hence 18; otherwise sum s_i>=7 gives b>=17 hence 18. QED.

## 4. Larger residual rings and strengthened restricted bound

For m=8 there are no chords, every ring block has three links to the exterior and at least two distinct exterior neighbors. By the length-two corridor exclusion these neighbor sets are disjoint. Thus b>=8+16=24.

For m>=16 use only the all-scale chord theorem: at most one singleton chord exists, so at least 3m-2 actual links leave the ring. The outside capacity is 5(b-m), so b>=ceil((8m-2)/5)>=26. (If no chord, use 3m instead.) No unproved long-corridor assertion is used.

Global minimality supplies a residual dyadic quotient cycle. These cases exhaust its possible lengths, giving b>=16. The inherited pentagon degeneracy bound P<=5T-6 for P>=2 yields T>=4 (otherwise b<=12); for P<2 the same conclusion follows directly from b>=16. Therefore

    n=5b+2T >= 88.

More precisely, residual m=8 implies T>=5, n>=130; m>=16 implies T>=6, n>=142 (if P<2 these inequalities remain immediate). This improves PR47's restricted lower bound 78; it is NOT an unconditional bound on a minimum counterexample. It does not establish a spanning partition, cubic reduction, mixed-degree result, or complete conjecture solution.

## 5. Replay and limitations

Run python3 -I research/residual_ring_corridors/verify.py. Local replay passed: 20 local port pairs; finite arithmetic bases; chord checks at m=4,8,16,32 (72/720/3744/16704 profiles, respectively, with 4/0/4/0 exceptional labeled contacts); 33048 corridor profiles; finite group-capacity arithmetic. The all-scale chord proof is written above, not inferred from these samples. No Lean compilation or external review. The next target is longer exterior corridors and the remaining square case (especially its one sharp chord); do not infer arbitrary-scale corridor exclusion from the finite certificate.

Astra workflow 49378627091 rechecked: all three jobs completed with failure; three unexpired artifacts. Prior sanitized diagnostics credit_balance_exhausted, zero visible output; no new paid request, Codex Cloud, or permissions/secrets changes. The investigation chose residual ring chord/corridor analysis to preserve exact simple lifts and avoid quotient-cycle ambiguity. No merge.
