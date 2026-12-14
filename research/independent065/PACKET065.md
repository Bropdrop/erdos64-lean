# Packet 065 — four equal arms defeat the 3-dominant obstruction

**14 December 2026. Partial written theorem with an independently executable finite check. Not a solution of the unrestricted Erdős–Gyárfás conjecture.**

This is a separate branch from the modular lift classification in [packet 062](https://github.com/Bropdrop/erdos64-lean/blob/40e7ac0b61a4abafe15d0f63e61573103dc494c8/research/independent062/PACKET062.md). It attacks the all-singleton-bundle case by allowing two disjoint passages through a factor ring, instead of insisting on a simple quotient cycle. The parallel odd-descent branch at 666770811c5f20e715207462d431ccf3a34af565 still requires compatible global routing and a general-degree reduction. Other active work, packets 063–064, investigates detours through a different canonical fragment; this branch does not overwrite that work.

## Theorem (four-arm switching)

Let a finite simple graph contain vertex-disjoint C5/C7 factor rings and matching links between them. In the underlying simple quotient suppose distinct vertices X,Y are joined by four internally vertex-disjoint paths P0,P1,P2,P3, each of length m=2^j with j>=3. Fix one actual link per path edge, with distinct contacts on each factor ring. A pair of paths forms a simple quotient cycle of length r=2m. A direct lift of that pair takes one of the two rim arcs at each ring. Call a turn **good** if its arc-length increment is 3: distance 1 on C5 or distance 2 on C7.

Assume that for each of the six pairs, either a direct dyadic lift exists or the selected pair is 3-dominant (at most one turn is not good). Then the original graph contains a simple dyadic cycle. More precisely, if all six direct lifts fail, an actual simple cycle of length 16m exists, using all four arms and two vertex-disjoint rim arcs at each endpoint ring.

The hypotheses do not require all other edges of the graph to be absent or require the displayed quotient subgraph to be induced.

### Proof

Suppose all six direct lifts fail. The good-turn graph on the four contacts at either endpoint is an induced subgraph of the distance-1 C5 or distance-2 C7. Both full distance graphs are single cycles. Their proper four-vertex induced subgraphs have maximum degree 2 and at most three edges.

**1. Every internal turn is good.** If a fixed internal turn on arm i were bad, every pair containing i would already have its one permitted bad turn. Consequently the contact for i at X would need good turns to the three other contacts at X. This contradicts the degree-two bound. (The same argument works at Y.)

**2. Endpoint good graphs are complementary paths.** For every pair of arms, at least one of its two endpoint turns must be good; otherwise the pair would have two bad turns. There are six unordered pairs, and each endpoint good graph has at most three edges. Thus each has exactly three edges, the two edge sets are disjoint, and together they cover K4. Each good graph is a P4, since it is a proper induced subgraph of a cycle with four vertices and three edges. In particular each pair has exactly one bad endpoint.

Each good P4 has a unique perfect matching, taking the first two and last two vertices in its path order. These two matched turns can be realized by disjoint shortest rim arcs: on C5 the contact positions in that order are, up to rotation and reflection, 0,1,2,3; on C7 they are 0,2,4,6. The respective arcs are 0--1 and 2--3, or 0--1--2 and 4--5--6. Let M_X,M_Y be the two perfect matchings on the four arm indices. They have no common edge because the good graphs are complementary. Hence their union is one alternating 4-cycle, not two separate circuits.

**3. The arithmetic obstruction gives the needed congruence.** An internal good turn contributes either (short arc plus one link, increment)=(2,3) for C5 or (3,3) for C7. Put D_i equal to the sum of 4 minus the short arc-plus-link length over the m-1 internal rings of arm i. At an endpoint Z define b_Z=2 for C5 and b_Z=1 for C7 (the hypothetical good-turn deficit). For pair i,j let B_ij=D_i+D_j+b_X+b_Y be the deficit from 4r if both endpoint turns were good.

Exactly one endpoint is actually bad. If its distance is 2 on C5 or 3 on C7, the increment is 1 and the actual deficit is B_ij-1. Otherwise it is distance 1 on C7, the increment is 5 and the actual deficit is B_ij+1. All other increments equal 3. By the exact residue test of packet 062, Theorem A (applicable because r>=16), direct-lift failure in the first case requires (B_ij-1) mod 3=2, since the auxiliary residues are 0,1; in the second it requires (B_ij+1) mod 3=1, since the auxiliary residues are 0,2. Either way B_ij=0 mod 3. The separate 2r test cannot invalidate this necessary implication. Summing the two B_ij over any perfect matching of the four arms yields

    D_0+D_1+D_2+D_3+2(b_X+b_Y) = 0 mod 3.             (1)

**4. Construct one simple cycle of exact length.** Follow the four arms in the order dictated by the alternating matchings M_X and M_Y, use their two disjoint shortest arcs at each endpoint, and independently use either rim arc on every internal ring. All internal factor rings are disjoint, the endpoint arcs have disjoint vertex sets, and each chosen link is used once. Consequently this is a single simple cycle in the original graph, not merely a quotient closed walk.

There are N=4(m-1) internal rings and 4m selected links. Let d_X=3-b_X and d_Y=3-b_Y be the respective good distances. The all-short length A equals

    A = 4N - sum_i D_i + 4 + 2d_X + 2d_Y.

The additional 4 counts the four links not already counted in the N internal arc-plus-link contributions. Thus

    16m-A = sum_i D_i + 2(b_X+b_Y),

which is divisible by three by (1). Every internal long-arc switch increases the length by 3, independently, so all lengths A+3h for 0<=h<=N occur. Since each internal short contribution lies in [2,3] and the total endpoint arc length is in [4,8],

    A <= 3N+12 = 12m <= 16m,
    A+3N >= 5N+8 = 20m-12 >= 16m.

The latter holds for m>=3, hence certainly here. Select exactly (16m-A)/3 internal long arcs. This constructs a simple cycle of length 16m=2^(j+4). QED.

## Corollary: a structural exclusion with no residue hypotheses

In a dyadic-free cubic graph with a spanning C5/C7 2-factor, the simple quotient cannot contain the four equal-arm configuration above if each of its six pair cycles contains at least four pentagons. Indeed packet 062, Corollary B forces every failed direct lift of length r>=16 to be 3-dominant or 5-dominant, and 5-dominance permits at most three pentagons. Apply the four-arm theorem.

In particular, it suffices for each arm to have at least two internal pentagons (or at least one when both endpoints are pentagons). The corollary applies even if every selected bundle is a singleton. It also applies when additional unused matching links or chords exist.

## Executable cross-check

Run `python3 -I verify_four_arms.py` from this directory. The script uses direct bitset convolution of actual short and long lengths, not the modular residue test, for its spectrum comparisons.

Local execution:

    endpoint profiles=144 ordered pairs=20736 compatible=192 distinct distance tuples=48
    four-arm count assignments=196608 all six pair spectra fail=2328; every survivor has length 128
    four-arm control: all six direct spectra fail; actual 128-cycle verified
    three-arm negative control: no dyadic pair spectrum; cut parity excludes other inter-ring cycles; degree-two sites present

The first check fixes each endpoint's first contact to site zero (rotation), enumerates all remaining distinct labeled contact sites, and verifies disjointness of the shortest matched arcs and connectivity of the alternating arm graph. The second check uses all 8^4 assignments of the number of internal C5 good turns on each arm at m=8, for each of 48 distinct compatible endpoint distance tuples. Order within each arm is irrelevant to its independent length convolution. This is a finite check of the stated arithmetic and geometry, not a claim of universal verification for all m. The written proof supplies that quantifier.

### Controls

Take both endpoints to be pentagons, with the four arm sites at X equal to (0,1,2,3) and at Y equal to (1,3,0,2). Each arm has seven internal rings, six C5 with distance 1 and one C7 with distance 2. All six pair spectra fail: the short length is 35 and the increments are fifteen 3s and one 1, which cannot reach 64; length 32 is below the minimum. The four-arm matching instead gives all-short length 68 and twenty internal long-arc switches realize length 128. The script explicitly builds the graph and checks the 128 distinct vertices and all closing/consecutive edges.

Delete the fourth arm. The three remaining pair spectra still fail. There are no other dyadic simple cycles in this selected network: by cut parity a cycle using links must follow each used arm from endpoint to endpoint, and an endpoint ring has only three links, so it uses exactly two of them. Otherwise the cycle is contained in one odd rim. This is a genuine negative control for replacing four arms with three, but the network has degree-two sites and is not a counterexample to the minimum-degree-three conjecture. Both controls are subcubic, not cubic completions.

## Remaining gap

We have not proved that any hypothetical counterexample has four equal dyadic-length arms, or that its six pair cycles cannot lie in the 5-dominant regime. The quotient may have only degree-three vertices in the relevant area, so the four-arm certificate need not exist there. Arbitrary C5/C7-free factors and reduction from general minimum degree three remain open. This is a written proof with local executable checks, not a Lean-formalized result, hosted CI pass, external peer review, or claim of novelty beyond the examined project. No merge is authorized by this packet.
