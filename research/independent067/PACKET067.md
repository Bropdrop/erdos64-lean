# Packet 067 — short four-arm scales closed; unequal dyadic arms refuted

14 December 2026. Partial computer-assisted mathematics. No Lean formalization, external peer review, or resolution of Erdős #64 is claimed.

Starting heads independently retrieved:
- odd-descent: 666770811c5f20e715207462d431ccf3a34af565 (packets 048–051; Lean-checked path/packing implications and written structural claims).
- cycle-factor-061: 0b5b63d86bc7df568f1b9e93ec646c266eedbe46 (conditional simple-quotient minimum degree and local finite certificates).
- four-arm-066: bf7301e9acd786f23003f965c20d7ff04bf18d9c (written proofs with finite dependencies). This packet is stacked on that revision.
The packet 066 large-scale result is a dependency, not re-proved or relabeled here.

## Theorem A (missing short scales)

Let a graph contain disjoint C5/C7 rings and selected matching links between them. Suppose the simple ring quotient contains four internally vertex-disjoint paths between two distinct rings X,Y, all of length m=2 or 4. Fix one actual matching edge for each quotient edge. Then their selected union contains a simple cycle of length 4m, 8m or 16m. If all six direct pair-of-arm lifts miss both dyadic targets 4m and 8m, there exists a simple cycle of length exactly 16m traversing all four arms.

### Proof by exhaustive finite certificate

For each internal ring, its two distinct contacts have one of the five (rim size, shorter cyclic distance) types (5,1),(5,2),(7,1),(7,2),(7,3). Charging one link to that ring, the actual short/long contributions are (2,5),(3,4),(2,7),(3,6),(4,5). These choices are independent across disjoint internal rings.

Every arm has m-1 internal rings. Record the counts of its five types; their order does not affect possible lengths, since every internal rim arc is independent. All weak five-part compositions of m-1 are included: 5 for m=2 and 35 for m=4.

At each endpoint ring rotate the first contact to site zero and enumerate every ordered selection of three distinct remaining sites. This includes 24 C5 and 120 C7 placements. Record all six pair-turn types and every feasible two-passage endpoint matching with its total arc length. For each of the three perfect matchings of the four contacts, test all four choices of rim arcs, retaining exactly the pairs with disjoint vertex sets. Deduplicating these complete profiles leaves 72, with no loss of attainable pair or four-arm lengths.

For each ordered pair of endpoint profiles, test all four-arm type compositions. Represent a set of attainable lengths by an integer bitset: bit l means length l. Starting at bit 0, each short/long contribution (a,b) updates B to (B<<a)|(B<<b). For each of the six arm pairs apply both endpoint turns to the two-arm internal spectrum. This is the exact direct-lift spectrum, because the pair uses each quotient ring once. It contains only lengths in [4m,14m], so the only dyadic targets are 4m and 8m. If any is present the theorem holds.

The verifier uses row bitsets of admissible second-arm profiles for each pair's two endpoint turn types to enumerate exactly the assignments failing all six pair tests. The six constraints are checked in order 01,02,12,03,13,23; the intersections discard exactly assignments with at least one successful direct lift.

For a surviving assignment, convolve all four internal spectra. Choose one disjoint two-passage matching at each endpoint. Different matchings on four labels have union a single alternating 4-cycle, so following the matched arms produces one simple cycle rather than two. Each internal ring is used exactly once; the two passages at each endpoint are vertex-disjoint. The total cycle length is the sum of the four internal contributions plus four uncharged links plus both endpoint total arc lengths. The checker takes all such shifts of the internal spectrum and verifies bit 16m is set for every survivor. This is a complete finite proof with the graph realization argument, not extrapolation from sampled graphs.

Results (normalized profiles, not counts of graph isomorphism types):
- m=2: 36 survivors; 24 hit only 32, 12 hit both 16 and 32 among all-four-arm routes.
- m=4: 312 survivors; all hit 64 among all-four-arm routes.
- Zero exceptions to the exact 16m conclusion.

The independent graph-level DFS also checks explicit positive representatives on 38 and 86 vertices. It enumerates simple cycles using the least vertex as root and a visited mask, with no dependence on the length-spectrum formula.

Combining Theorem A with packet 066 gives the equal-dyadic-arm theorem for every m=2^j, j>=1. The m=1 case cannot contain four distinct paths in a simple quotient. This all-scale conclusion is conditional on the proof and certificate of packet 066.

## Theorem B (unequal dyadic arms do NOT suffice)

There exists a 46-vertex simple subcubic graph made of disjoint C5/C7 rings and matching links with four internally vertex-disjoint quotient arms of respective lengths (2,2,2,4), but no dyadic simple cycle.

Construction:
- Endpoint X is C7, with arm contacts in order (0,1,3,5).
- Endpoint Y is C7, with arm contacts in order (0,2,5,6).
- Arms 0,1,2 each contain one C5 with entry site 0 and exit site 1.
- Arm 3 contains two successive C5 rings with entry 0, exit 1, then one C7 with entry 0, exit 2.
- Add one link between consecutive rings on each arm, with the endpoint and internal sites just specified. Include all ring edges and no other edges.

Every ring is disjoint; selected links form a matching. There are 14+25+7=46 vertices, minimum degree 2 and maximum degree 3. The independent graph DFS enumerates the exact simple cycle length set:
{5,7,9,11,12,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,33,34,36,39,42}.
No 4,8,16,32; larger powers exceed the vertex count. This refutes the unconditional extension from equal dyadic arms to independently dyadic but unequal arm lengths, not the minimum-degree-three conjecture.

Additional controls: from the positive m=2 and m=4 representatives, delete the fourth arm's internal rings and links. The resulting 31- and 67-vertex three-arm networks contain no dyadic cycle, confirmed by the same exhaustive graph DFS. Unused contact sites have degree two.

## Replay

Run: python3 -I research/independent067/verify_short_arms.py

Standard library only, deterministic. The local computation produced the above counts and exact cycle lengths. No paid model result was used in these mathematical claims.

## Remaining gap

The quotient of a hypothetical primitive cubic graph need not have four disjoint arms at a vertex, even when its minimum degree is three. The 46-vertex control prevents simply dropping equality of arm lengths. The next meaningful step is a theorem using the extra matching links that eliminate degree-two sites, a three-arm theorem with explicit additional contacts, or a different exact higher-degree reduction. No merge performed.
