# Packet 064 — infinite-scale multi-detour rigidity

**14 December 2026. Partial result, not a solution of Erdős–Gyárfás #64.**
Extends [packet 063](../independent063/PACKET063.md) (base eb49251969c3fc94a42889a1f838364392a24b7d) and the canonical four-ring fragment of [packet 062](../independent062/HEPTAGON_THREE_NEIGHBORS.md). The following is a written proof with finite dependencies independently replayed in Python and JavaScript during this iteration. No Lean build or external review is claimed.

## Setup

Use the four disjoint factor rings and seven links of packet 063, with center 0..6, leaves P=7..11, Q=12..16, R=17..23. Ports are 8,10,13,15,16,18,19,21,22,23. Let S_ab be the exact lengths of simple internal paths between distinct ports a,b. Work in a simple cubic graph with a C5/C7 2-factor and no dyadic simple cycle. A direct external detour uses m distinct outside rings, one fixed matching link between each successive pair, one link to each of a,b, and one of the two arcs in each ring. Different detours are called disjoint here only when their outside factor rings and their attachment ports are all disjoint. We ignore additional ambient edges; a cycle in the selected subgraph suffices.

In packet 063 notation let (p,q,s,t,h) count the five ring/turn types with arc-plus-link pairs (2,5),(3,4),(2,7),(3,6),(4,5). Define

    m=p+q+s+t+h
    D=2p+q+2s+t
    T=3p+q+5s+3t+h
    A=1+4m-D
    B=A+T.

The direct external path length set E is A plus every subset sum of the T total available increments (each increment is 1, 3 or 5). The extra 1 accounts for the remaining link. A simple internal path and an external path are vertex-disjoint except for their endpoints, so their sum is an actual simple cycle length.

## A. Interval saturation for arbitrary detour length

The exact internal path computation on 24 vertices gives, for each of the 45 terminal pairs, min S_ab <=7, max S_ab in [18,23], and the three inclusions

    S_ab + {0,1} contains [10,14],
    S_ab + {0,3} contains [16,21],
    S_ab + {0,5} contains [13,18].

All intervals here are integer intervals. The checker enumerates every simple internal path by visited-vertex DFS, deduplicating by vertex mask. A mask determines the length and disjointness, so this does not discard any information needed for these tests.

For any m>=1, use one available increment d as a seed. The corresponding interval above has at least five integers. Inserting any additional increment e<=5 preserves contiguity of that interval and increases its upper endpoint by e: the original and shifted intervals overlap or touch. Consequently the actual cycle spectrum contains the following interval, according to the selected seed:

    d=1: [A+10, B+13]
    d=3: [A+16, B+18]
    d=5: [A+13, B+13].

In particular [A+16,B+13] is contained in the spectrum whenever nonempty (certainly for m>=3).

**Parallel-link corollary.** Fix an outside quotient path and fixed attachment ports, allowing arbitrary independent internal bundle choices. For m>=7, let A_min be the minimum short-arc path length and B_max the maximum long-arc path length, over all link choices. Then every integer in [A_min+16,B_max+13] is realized by some simple cycle. Indeed changing a single bundle choice changes at most two short-arc contributions, each between 2 and 4, so A changes by at most 4. Each choice's guaranteed interval has endpoint difference T-3>=m-3>=4. Neighboring choice intervals therefore overlap. The Cartesian product of the nonempty finite bundle choices is connected under single-bundle changes; the union of these intervals is the asserted interval. This is stronger than testing a single arbitrarily chosen link assignment. Both extrema can in principle be optimized by a min/max transfer recurrence along the path (state is the previously selected link).

## B. Exact near-power classification, all j>=3

**Theorem.** For m=2^j-1, j>=3, the selected single-detour spectrum contains no dyadic length if and only if

    D <= min S_ab - 4.                                             (1)

The checker independently convolves actual arc-plus-link choices at m=7 and m=15 and checks (1) on all 189,270 terminal-pair/type compositions. At each scale exactly 254 survive; their port and first-four-type counts agree bijectively.

For j>=5, m>=31. The relevant target is P=4(m+1)=2^(j+2). If D>=13, A+16<=P and B+13>=P (every long contribution is at least 4). A gives the desired cycle. If D<=12, h>=m-D>=19. The unit increments cover an interval of at least four units, and all other increments are at most five. Their subset sums therefore cover all integers in [0,T]. If (1) fails, L=min S_ab satisfies L<=D+3. The required increment total X=D+3-L lies in [0,14], hence in [0,T] since T>=m. This realizes P.

Conversely if (1) holds, the shortest cycle A+min S_ab exceeds P. Since min S_ab<=7, D<=3. Every long contribution is at most 5 plus its contribution to D, so B<=5m+1+D. The maximum cycle length is at most 5m+27<8(m+1)=2P for m>=7. Thus no dyadic length occurs. QED (with the finite bases for 7 and 15).

Consequences for every surviving detour at these scales:

- D<=3, hence at least m-3 of its outside turns are heptagons of short cyclic distance three (type h).
- Its endpoints must be in different leaves: two sites on the same ring have a rim path of length <=3, violating (1).
- There are at most three outside pentagons, with a stronger weighted bound (1).
- All possible normalized survivor types remain exactly the 254 base types: retain p,q,s,t and increase h by m-7. No further enumeration at large scales is necessary.

If every link selection on the same quotient detour fails, set d0=min S_ab-4 (at most 3). A ring is exceptional if any choice has a non-h turn. Each fixed choice has at most d0 such rings. Any collection of nonadjacent intermediate rings has disjoint incident bundles, so their exceptional turns can be selected simultaneously. The even and odd index classes each contain at most d0 exceptional rings. Thus at most 2d0 intermediate rings are exceptional across **all** link selections. Every other ring is a C7 and its incoming/outgoing contact sets have every pair at cyclic distance three. The distance-three graph is a C7: it has degree two and no K2,2. The two bundles therefore each have size at most two, and at least one is a singleton. This is a new path-level rigidity constraint, independent of quotient-cycle lifting.

## C. Two-detour theorem at every near-power scale

For external pairings e={(a,b),(c,d)} on four distinct ports, let R_e be the exact total lengths of two **vertex-disjoint** internal simple paths whose pairing is one of {(a,c),(b,d)} or {(a,d),(b,c)}. Joining either such pair with the two disjoint external detours produces one simple cycle, not two separate cycles. The checker computes R_e for all 630 choices of four terminals and external pairing; every R_e is nonempty. Internal paths use at most 24 vertices combined, so each total is at most 22.

Assume two individually surviving disjoint detours each have m=2^j-1, with deficits D_1,D_2<=3. Since each has h>=m-3>=4, both increment sets are complete intervals. Their combined external spectrum is also an interval, from 8m+2-D_1-D_2 to B_1+B_2. The combined cycle spectrum contains the target 2P=8(m+1) exactly when

    min R_e <= 6+D_1+D_2.                                         (2)

Indeed for any internal length L the required increment sum is 6+D_1+D_2-L, nonnegative exactly when L is no larger than the right side of (2). It is at most 12, within T_1+T_2>=2m>=14. The combined spectrum cannot meet any other dyadic target: its minimum is at least 8m-4>P for m>=7, and its maximum is at most 10m+8+22<4P. This proves (2), including necessity, for every scale.

**Hand corollary (no finite classification of four terminals needed).** If two surviving detours join the same unordered pair of leaves, join their endpoints by the shorter rim arc on each of those two leaves. The two arcs are disjoint, and their combined length is at most 2+3=5, because at most one leaf is a C7. Thus (2) holds and there is an actual simple cycle of length 2^(j+3).

There are just three leaf-pair types P-Q,P-R,Q-R. Therefore at most three mutually disjoint near-power detours can coexist. If three exist, they must use all three leaf-pair types, and in particular consume both ports of P. **Four disjoint detours of this size are forbidden at every scale.**

The exact 254 normalized single-detour types give 20,022 unordered disjoint pairs; 680 survive (2). Since the right side of (2) and R_e are independent of m, the entire pair-compatibility graph is identical at every scale. It has 584 triangles and no four-clique. These counts are checked separately against actual bitset-convolved spectra at m=7.

## D. Three-detour exact classification

For three disjoint external detours, enumerate all perfect matchings of their six endpoints for the internal pairing. Retain only matchings whose union with the external pairing is connected (a single alternating cycle). For each retained matching enumerate every triple of pairwise vertex-disjoint internal paths using their exact vertex masks. This constructs an exact total-length spectrum for internal routes that join the three detours into one simple cycle.

At m=7, the 584 pairwise compatible triples reduce to 132 when actual three-detour cycles are tested. The 452 rejected triples force a 128-cycle (the combined cycle lengths lie above 64 and below 256). The surviving types are:

| Outside ring composition across all three detours | Number |
|---|---:|
| 21 heptagons, all short distance 3 | 4 |
| 20 heptagons (short distance 3), 1 pentagon (distance 2) | 112 |
| 19 heptagons (short distance 3), 2 pentagons (distance 2, one on each of two detours) | 16 |

Thus the three-detour constraint is sharply stronger than the two-detour tests at this smallest scale. One exact negative control has detours joining (8,15), (10,18), (16,22), each with seven C7 distance-three turns. It is not a counterexample to the conjecture: unused sites have degree two.

At m=15, all 584 pair-compatible triples survive the three-detour test. At m>=31 this follows directly from the bounds: the total length of any such three-detour cycle is at least 12m+3-9 > 8(m+1), and at most 15m+3+9+21 <16(m+1). The 21 is the maximum sum of three vertex-disjoint internal path lengths on 24 vertices. There is no dyadic target strictly between those consecutive powers. We do not extrapolate the 132 count to large scales.

In a union consisting solely of the canonical fragment and the selected disjoint ring chains, these tests are exhaustive for cycles using those chains: a simple cycle using any external chain link must traverse the whole chain, because each intermediate ring has exactly two external sites in this selected subgraph and each intervening cut must be crossed an even number of times. It then uses exactly one rim arc on each intermediate ring, and disjoint internal path systems with a connected alternating pairing. Cycles using none of the chains remain inside an odd factor ring or the canonical fragment. Additional ambient edges may of course create other cycles.

## Reproduction

    node research/independent064/verify_multidetour.js

The dependency-free checker was executed before commit. It enumerates 5,468 distinct internal path masks over 45 terminal pairs, verifies interval seeds, checks 189,270 base cases, computes all 630 cross-pairing spectra, checks 20,022 disjoint pairs, and tests all 584 compatible triples at m=7 and m=15. See results.json. An independent Python calculation produced the same 254/680/584/132 counts, including four all-heptagon negative controls. Both use exact integer bitsets and exhaustive simple paths, not sampling.

## Remaining gap / next attack

The results constrain detours when present. No theorem yet guarantees a near-power detour, much less four disjoint ones, in an arbitrary primitive cubic factor quotient. Detours sharing intermediate rings require additional vertex-disjoint routing constraints; counting overlapping paths as disjoint would invalidate the argument. Neither the C5/C7 factor assumption nor the occurrence of the canonical three-neighbor heptagon configuration has been established for a general minimum counterexample.

A concrete next target is a forced-path theorem or a smaller-counterexample replacement using the finite port states. The interval saturation and uniform all-choice bounds permit efficient exact evaluation of many reroutings, but do not by themselves establish global path existence. Main is unchanged. No Lean formalization or external peer review has been completed.
