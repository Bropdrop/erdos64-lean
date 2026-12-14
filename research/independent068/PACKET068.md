# Packet 068 — exact boundary obstruction for the unequal-dyadic-arm fragment

14 December 2026. Computer-assisted restricted theorem, with a written counting proof. No Lean formalization or external peer review is claimed. The unrestricted Erdős–Gyárfás conjecture remains open.

## Source and hypotheses

Verified starting heads: [odd-descent](https://github.com/Bropdrop/erdos64-lean/commit/666770811c5f20e715207462d431ccf3a34af565), including the Lean path/packing implications of 048–051 and their separate written structural arguments; [cycle-factor-061](https://github.com/Bropdrop/erdos64-lean/commit/0b5b63d86bc7df568f1b9e93ec646c266eedbe46), conditional quotient-degree conclusion and local finite certificates; [short-arms-067](https://github.com/Bropdrop/erdos64-lean/commit/3ff9d11db2ad718d61d22459b0fcbde7b86aae83), the source of the explicit unequal-arm negative control. The earlier four-arm lifting results are not needed for the proof here.

Let F be the 46-vertex graph of packet 067 Theorem B. Label its endpoint heptagons 0..6 and 7..13. The internal rings, in arm order, have labels 14..18, 19..23, 24..28, 29..33, 34..38, and 39..45. Each ring is cyclic in its displayed labels. Endpoint contacts (relative to the ring start) are (0,1,3,5) and (0,2,5,6). The first three arms each use one pentagon, with contacts 0,1. The fourth uses two pentagons with contacts 0,1 and then a heptagon with contacts 0,2. Connect consecutive contacts by the selected matching links. The 26 degree-two vertices are called ports.

## Theorem A — exterior path exclusions

In any finite simple dyadic-free supergraph containing F, an exterior simple path between distinct ports, with all its internal vertices outside F and no edge of F, is subject to the following necessary conditions. For lengths 1 through 12 the list is exact for the union of F and one exterior path.

| Length | Unordered permitted port pairs |
|---:|---|
| 1 | none (existing edges excluded) |
| 2 | (32,43) |
| 3 | (42,45) |
| 4 | (10,11) |
| 5,6,7,8 | none |
| 9 | (16,17), (17,18), (26,27), (27,28) |
| 10 | (16,18), (26,28) |
| 11,12 | none |

Proof: For distinct ports a,b let S(a,b) be the exact lengths of simple a-b paths entirely in F. Concatenating such a path and an exterior path of length ell gives a simple cycle of length d+ell, because their interiors are disjoint. Thus an exterior path is impossible if some d in S(a,b) makes d+ell a power of two at least four. Conversely, the union of F with a single exterior path is dyadic-free if the condition fails: every new cycle must use the entire exterior path, and its complement lies in F. The verifier independently enumerates all simple cycles of F to confirm dyadic exclusion and all simple paths from each of its 26 ports, recording one witness per endpoint and length. For each of the 325 unordered pairs and 12 lengths, excluding 14 existing edges at length 1, it verifies an explicit witness whenever the pair is forbidden, and separately enumerates every simple cycle in each of the nine single-path negative controls. There are 3,877 verified positive witnesses, nine permitted cases and 14 excluded existing edges. These exhaust the finite domain; no assumed arc formula, random sampling or upper limit on the internal path length is used. In particular all 311 possible new edges between ports force a dyadic cycle.

## Theorem B — order lower bound for a cubic completion

Every finite simple cubic dyadic-free graph G containing F as a subgraph has at least 117 vertices.

Proof. The cubic vertices of F already have full degree, and by Theorem A no new edge can join two ports. Thus F is induced in G and each port has precisely one neighbor outside F, with 26 boundary edges. Let A consist of all these exterior neighbors and B consist of vertices outside F and A adjacent to A.

1. Distinct ports with the same exterior neighbor yield an exterior path of length two. By Theorem A this is possible only for (32,43), so |A|>=25 and no exterior vertex has three port neighbors.
2. An edge between distinct vertices of A gives an exterior path of length three between any respective incident ports. The only permitted pair is (42,45). Hence there is at most one edge in G[A] (and a shared neighbor of two ports cannot participate).
3. Since G is cubic, the number of edges between A and B is 3|A|-26-2e(G[A]), hence at least 47.
4. If a vertex of B is adjacent to two distinct vertices of A, choosing their port neighbors gives an exterior path of length four. The sole permitted pair is (10,11); consequently any such vertex of B has exactly two A-neighbors, namely the unique exterior neighbors of these ports. Two B-vertices with that same pair of neighbors would form a square, forbidden in G. Therefore at most one B-vertex receives two A-edges; every other B-vertex receives exactly one. Thus |B| >= |E(A,B)|-1 >=46.

The three disjoint sets V(F), A and B give |V(G)|>=46+25+46=117. By cubic parity the order is even, so in fact |V(G)|>=118. QED.

The theorem is a necessary condition, not an existence claim about a dyadic-free cubic completion of order 118 or greater. It does not apply the same counting argument to arbitrary higher degrees. In a noncubic supergraph new edges can touch originally cubic vertices, and degree counts used above need not hold.

## Replay and status

Run from repository root:

    python3 -I research/independent068/verify_unequal_boundary.py

Locally executed using Python standard library only. The exact old fragment cycle spectrum is reproduced, all 325 terminal path spectra are enumerated, and 3,877 positive witnesses are validated for endpoint, simplicity, edge adjacency and total dyadic length. The nine allowed single-path additions are exact negative controls, still containing degree-two vertices, not minimum-degree-three counterexamples. A first bookkeeping assertion for the witness count was incorrect and was corrected to the actual verified count before the final successful run.

The chosen attack turns the earlier degree-two negative control into a local obstruction to cubic completion. It does not prove that arbitrary primitive cubic C5/C7 factors contain F, or close the exterior routing problem for long paths or multiple simultaneous excursions. The 117 counting bound is not claimed optimal. No merge performed. No paid model output contributed.

## Astra status (separate from the mathematics)

The three jobs of [run 49378627091](https://github.com/Bropdrop/erdos64-lean/actions/runs/49378627091) all completed source collection and received an API response ID, but each response had terminal status failed, error code credit_balance_exhausted, and zero visible output parts. All three uploaded artifacts were listed; no mathematical output is claimed. No new paid requests were sent in this iteration.
