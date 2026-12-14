# Packet 066 — unconditional four-equal-arm lifting for C5/C7 rings

14 December 2026. Partial computer-assisted theorem with an all-length arithmetic reduction and exact finite certificate. Not a resolution of Erdős #64.

## Verified starting revisions

- [odd-descent](https://github.com/Bropdrop/erdos64-lean/commit/666770811c5f20e715207462d431ccf3a34af565), draft PR #8: the arbitrary-degree reduction and simultaneous routing remain open. Its research index distinguishes the Lean-checked path/packing implications of packets 048–051 from their written structural arguments.
- [cycle-factor-061](https://github.com/Bropdrop/erdos64-lean/commit/0b5b63d86bc7df568f1b9e93ec646c266eedbe46), draft PR #12: conditional minimum-degree-three simple quotient for primitive cubic C5/C7 factors. The finite local classifications are computer-assisted, not Lean-verified.
- [packet 062](https://github.com/Bropdrop/erdos64-lean/blob/40e7ac0b61a4abafe15d0f63e61573103dc494c8/research/independent062/PACKET062.md): exact modular classification, Corollary B.
- [packet 065](https://github.com/Bropdrop/erdos64-lean/blob/bcb0c429f27fb02b9ab2aeca413d198dcda77eae/research/independent065/PACKET065.md), draft PR #15: written four-arm switching theorem restricted to 3-dominance. Packet 066 is stacked on this revision; it eliminates the remaining 5-dominant and mixed-regime cases.

## Theorem

Let a finite simple graph contain vertex-disjoint pentagonal or heptagonal rings with matching links between rings. In the simple ring quotient let X,Y be distinct vertices joined by four internally vertex-disjoint paths, all of length m=2^j, j>=3. Fix one actual matching link per edge on these paths. Then the graph contains a simple cycle of length 4m, 8m, or 16m.

More precisely, if none of the six pair-of-arm quotient cycles has a direct dyadic lift, the original graph contains a simple 16m-cycle using all four arms, with two vertex-disjoint rim passages at each endpoint. There is no assumption about the number of pentagons, bundle multiplicities, or extra unused edges. The new 5-dominant case uses the finite certificate below; the other cases use written proofs.

## Proof

Use the ring-turn types (p,q,s,t,h) of packet 062, with (short arc plus one link, increment) equal respectively to (2,3),(3,1),(2,5),(3,3),(4,1). A pair cycle has 2m distinct rings. Its direct lifts are simple, with lengths in [4m,14m]. If any direct lift has length 4m or 8m, finish.

**1. Mixed regimes are impossible.** By packet 062 Corollary B every failing pair is either 3-dominant (at most one turn whose increment differs from 3) or 5-dominant (at most three turns whose increment differs from 5). Two pairs sharing an arm also share its m-1 internal turns. If their regimes differ, every shared turn is exceptional in at least one of the two pairs, so m-1<=1+3=4, contrary to m>=8. The graph of the six unordered pairs, adjacent when they share one arm, is connected. Therefore all six have the same regime. In regime 3, the theorem of packet 065 applies and constructs a simple 16m-cycle.

**2. In regime 5, each arm has at most two exceptional internal turns.** A good turn of increment 5 requires adjacency of the two contacts on a heptagon; no pentagon turn is good. At an endpoint each fixed arm contact has at most two good partners among the other three. If arm i had at least three exceptional internal turns, choose a partner with a bad endpoint turn. That pair would have at least four exceptional turns, impossible. Hence the internal data of every arm are completely described, for length computations, by four nonnegative counts (p,q,t,h) with sum <=2, and s=m-1-p-q-t-h. There are 15 such profiles, all realizable as turn-type sequences. Their order is immaterial because internal rings are disjoint and every choice of internal rim arcs is independent.

**3. Periodicity for pair failure.** A pair with at most three exceptional turns has counts (p,q,s,t,h) over its 2m rings. Write u=q+h, v=p+t, w=s, so u+v<=3. The short length is 4m+q+t+2h. A 4m-cycle is possible exactly when q+t+h=0. To reach 8m, the required increment is D=4m-q-t-2h. The possible additional increments are i+3k+5l with 0<=i<=u, 0<=k<=v, 0<=l<=w. For any auxiliary adjustment a=i+3k, we have 0<=a<=9 and 4m-6<=D<=4m. Thus 0<=D-a<=5w: the lower bound follows from m>=8, and the upper bound from 5w>=10m-15>=4m. Consequently the 8m target exists exactly when D mod 5 is one of the residues of i+3k. The entire predicate (5-dominant and neither target exists) depends on m only modulo 5.

**4. Compatible four-arm passages and periodicity of the 16m target.** Enumerate four distinct contacts at each endpoint, fixing the first at site zero by rotation. For each of the three perfect matchings of four arm indices, enumerate both rim arcs for each matched pair, retaining only pairs of arcs with disjoint vertex sets. Record the matching and the sum of arc lengths. This captures every possible two-passage rim routing. Take any such matchings M_X and M_Y that are different. Their union is an alternating 4-cycle on the arm indices. Following the arms in this order gives one simple original-graph cycle, because all internal rings are disjoint and the two passages in each endpoint have disjoint vertex sets.

Across all four arms let p,q,t,h denote the sums of the respective internal counts, b=p+q+t+h<=8, u=q+h, v=p+t, w=4(m-1)-b. Let E be the sum of the four chosen endpoint arc lengths; necessarily 4<=E<=10, since two vertex-disjoint paths on a rim of at most seven vertices have total edge length at most five. With the four links not charged to internal rings included, the all-short combined length is A=8m-4+q+t+2h+E. Thus the required increase D'=16m-A satisfies 8m-22<=D'<=8m. The available increases again equal i+3k+5l. Every auxiliary adjustment a=i+3k is at most 24. Hence D'-a>=8m-46>=0; also D'-a<=8m<=20m-60<=5w for m>=8. Existence of a 16m-cycle for this routing is therefore exactly the residue test D' mod 5 in the residues of i+3k. It too depends only on m mod 5.

**5. Exhaustive finite certificate.** The four values m=8,16,32,64 exhaust the residues of all powers of two modulo five. At each endpoint there are 24 normalized ordered pentagon placements and 120 normalized ordered heptagon placements. The verifier deduplicates the exact profiles (all six turn types plus all possible disjoint matching/length pairs), obtaining 72 profiles. Together with the 15 internal profiles per arm, this is a finite complete domain independent of m. Pair constraints prune the Cartesian product without removing any simultaneous survivor: a,b are taken from the allowed pair 01; c is tested against 02 and 12; d against 03,13,23.

The verifier computes pair and four-arm length spectra by bitset convolution of the actual short/long lengths, not by using the modular tests of steps 3–4 as its oracle. Its local output is:

    8 0 {}
    16 72 {(256,): 48, (128, 256): 24}
    32 12 {(256, 512): 12}
    64 0 {}
    three-arm negative control passed

All 84 normalized surviving tuples have an explicitly attainable 16m target. (Counts are not numbers of distinct graphs or probabilities.) The exact residue equivalence proved in steps 3–4 transports this exhaustive result to every dyadic m>=8. This is an all-length computer-assisted theorem, not an inference from testing a bounded range of graph orders. QED.

Replay: python3 -I verify_four5.py

## Sharp three-arm negative control

Take two C7 endpoints and three internally disjoint quotient paths of length 8, with just one selected matching link per quotient edge and no other edges except the rings. The contacts of arms 0,1,2 are (0,1,6) at X and (0,3,4) at Y. Each of the 21 internal rings is C7; on one internal ring of arm 0 the two contacts have distance 3, and on every other internal ring they have distance 1.

For pairs 01 and 02 there are exactly two h turns and the other 14 are s. Their short lengths exceed 32, and the increment needed for 64 is 28, with residue 3 unavailable from at most two unit increments. For pair 12 there is exactly one t turn and 15 s turns. Its short length exceeds 32, and the increment required for 64 is 31, with residue 1 unavailable from the single increment 3. Thus no pair has a direct dyadic lift. Any simple cycle using links must use a whole quotient arm whenever it uses any edge of that arm (parity of the cut around each internal ring); endpoint cuts are even and have size three, so it uses exactly two arms. Such a cycle is one of the direct lifts already excluded. Cycles using no links are odd rings. This 161-vertex graph has no dyadic cycle but has degree-two sites; it is not a minimum-degree-three counterexample. The finite checker independently confirms the three pair spectra fail.

## Consequence and remaining gap

In any hypothetical dyadic-free cubic graph with a spanning C5/C7 factor, its simple quotient forbids four internally vertex-disjoint equal dyadic-length paths between two distinct vertices, for every length >=8. This removes packet 065's restriction on dominant regime and on pentagon counts. It also excludes the configuration with singleton bundles only. It does not guarantee that any minimum-degree-three quotient contains this structure: for instance a cubic quotient cannot have four internally disjoint paths at a vertex at all. Even quotient minimum degree four does not ensure equal dyadic-length paths. Short arms, unequal arm lengths, non-C5/C7 factors and the arbitrary-degree reduction remain open. No Lean verification, hosted CI or external review is claimed. No merge was performed.
