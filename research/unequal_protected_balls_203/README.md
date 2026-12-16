# Protected exterior balls: arbitrary-degree completion bound 203

16 December 2026. Written proof with exact finite certificates; no Lean proof or external review.

**Theorem (restricted).** A finite simple graph G of minimum degree at least three, containing the exact 46-vertex unequal-arm fragment H of packet 067 as a subgraph, and containing no simple dyadic cycle of length >=4, has at least 203 vertices. Neither inducedness nor maximum-degree restrictions are imposed. This extends PR59, commit c4bb1d3633ce41418fba0a04bfe33828a9e009dc; its selected-set and compatibility proofs are dependencies.

## Protected-ball lemma

For a port p of H, suppose no missing H-edge incident to p can be added without creating a dyadic cycle, and for every distinct q in H and every 2<=l<=2r, H contains a simple p-q path whose length plus l is a power of two >=4. Then in a dyadic-free host no exterior simple p-q path of any such length l exists. In particular p has an exterior neighbor by minimum degree, since its H-degree is two and no extra H-edge is possible.

Let U_p be the radius-r ball about p in the graph induced by {p} union (V(G) minus V(H)). Every nonroot vertex of U_p at distance <r has degree at least three in U_p: any edge to another H vertex would extend a shortest path to a forbidden exterior path of length <=r, and all remaining neighbors lie in U_p. The root has degree at least one. No 4- or 8-cycle occurs in U_p.

The exact spectrum enumeration of all 1035 unordered H vertex pairs certifies protected radii r=6 for p in {4,6,8,22}, and r=4 for p in {17,27}. These six ports are in Q in every PR59 flag case. All have e=f=h=0 in that notation, hence exactly five exterior vertices are charged to each (one A, two B, two selected C). Each charged vertex lies within exterior distance three of its port.

The six exterior balls U_p minus {p} are pairwise disjoint. Otherwise concatenate the paths from their two distinct roots to a common vertex, stopping at the first meeting to obtain a simple exterior path of length <=r_p+r_q<=2 max(r_p,r_q), forbidden by the protection of the larger-radius root. The same argument shows each exterior ball is disjoint from every charged vertex of any other PR59 group: its charged vertices have an exterior path of length <=3 from some other selected root q, so the resulting simple exterior path has length <=r_p+3<=2r_p. This includes both special roots 10,11 and shared charged vertices; choose any root witnessing the charge. No claim about disjointness of the *unselected* neighborhoods of other groups is needed.

## Exact local rooted-ball bounds

Consider a connected rooted simple graph of radius at most r about its root, with root degree >=1, every nonroot vertex at distance <r of degree >=3, and no C4 or C8. The verifier excludes every such graph of order <=8 for r=4 and order <=12 for r=6.

Completeness: delete edges between distance-r vertices (no degree obligations there and all shortest root distances are preserved). Label vertices in BFS discovery order. Process each discovered vertex in that order until the first boundary vertex or the end of the queue. At each step all edges to already processed vertices have been decided. Enumerate every subset of later discovered vertices to which the current vertex has not yet been linked, then every feasible number of new neighbors, labeling those consecutively at depth one greater than the current vertex. This covers every possible graph up to relabeling, without any maximum-degree bound. Reject additions closing a simple path of length 3 or 7; these are precisely new C4/C8. Reject choices violating the current degree obligation or the total vertex cap. The recursion is finite, and the queue property ensures no interior vertex is left unprocessed. Every admissible rooted ball would supply a surviving branch.

Results: radius 4, cap 8, 222 recursive states, no witness; radius 6, cap 12, 45490 recursive states, no witness. Radius 4, cap 9, gives a concrete nine-vertex control, independently checked by direct cycle DFS and distance/degree tests. Thus the radius-four local threshold is sharp in this relaxed model. Sharpness at radius six not established; a search at cap 13 exceeded the time budget and is not used.

Consequently the protected exterior balls contain >=12 exterior vertices each for radius six and >=8 each for radius four. Replace the five charged vertices of each protected root in the PR59 disjoint count by its entire exterior ball, leaving all other groups unchanged. This adds at least 4*(12-5)+2*(8-5)=34 vertices, with no double counting. The inherited five case bounds 174,169,169,170,172 become 208,203,203,204,206. Their minimum proves the restricted 203 theorem conditional on PR59. QED.

## Replay and provenance

Run python3 -I research/unequal_protected_balls_203/verify.py. The exact uploaded bytes (Git blob 94452b473254bd331ca180e0fe4f7756ea39f6ff) were locally replayed and the blob checked. The new path spectra and local graph exclusions are finite certificates; the replacement lemma is written mathematics. Earlier counting proofs and Lean archives were not comprehensively rebuilt. The cubic-only 440 bound is unchanged. Universal occurrence of H is still missing; no unrestricted solution is claimed.

Verified current starting refs: odd-descent 666770811c5f20e715207462d431ccf3a34af565; cycle-factor-061 0b5b63d86bc7df568f1b9e93ec646c266eedbe46; PR59 branch research/unequal-detour-169 c4bb1d3633ce41418fba0a04bfe33828a9e009dc. Retrieved immutable packet067 3ff9d11db2ad718d61d22459b0fcbde7b86aae83 and packet068 07b9c6d155b161e4079aee3a614175f74f1451d4. Astra run 49378627091: three failed jobs and three unexpired artifacts listed; artifact contents not reread. Prior credit exhaustion remains unresolved; no paid request or Codex use. No merge. Public problem status: https://www.erdosproblems.com/64.
