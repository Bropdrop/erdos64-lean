# Packet 069 — disjoint exterior neighborhoods and two-sided layer cuts

14 December 2026. Restricted computer-assisted mathematics, not a solution to Erdős #64. No Lean formalization or external peer review is claimed.

## Inputs

The current heads independently retrieved in this iteration were:
- odd-descent: 666770811c5f20e715207462d431ccf3a34af565. Packet 051's verification archive distinguishes the Lean link-chain/path-packing theorems from its separate written structural claims and finite routing certificates. In particular minor lifts do not preserve dyadic cycle lengths.
- cycle-factor-061: 0b5b63d86bc7df568f1b9e93ec646c266eedbe46. Its quotient minimum-degree result is conditional and computer-assisted.
- short-arms-067: 3ff9d11db2ad718d61d22459b0fcbde7b86aae83.
- unequal-boundary-068: 07b9c6d155b161e4079aee3a614175f74f1451d4 (base of this branch).

Let F be precisely the labeled 46-vertex fragment of packet 067 Theorem B, with the labeling of packet 068. Assume G is a finite simple cubic graph containing F, with no simple cycle of length 2^k (k>=2). By packet 068, F is induced in G and its 26 ports have exactly one edge each to the exterior H=G-V(F). All other vertices of F are saturated.

**Theorem A.** If G is triangle-free, its order is at least 318.

**Theorem B.** If G is primitive cubic (3-connected and every three-edge cut is trivial), its order is at least 376. In particular, for any G satisfying the hypotheses of Theorem A or B but below the respective order threshold, there is a simple dyadic cycle.

## 1. Terminal clusters

The independent path enumeration in verify_expansion.py recomputes the complete internal simple-path length sets for all 325 unordered pairs of ports. For each length 1..12 it rejects an exterior path if concatenating it with an internal simple path gives a dyadic cycle. The two interiors are disjoint. The permitted lists are exactly those of packet 068, with 3886 tested pair-length instances (14 existing edges excluded). Partition the ports into:
- 14 singleton clusters: 2,4,6,8,21,22,23,31,33,36,37,38,40,44.
- Three pair clusters: (32,43), (42,45), (10,11), with only possible exterior path lengths <=12 equal to 2,3,4 respectively.
- Two triple clusters: (16,17,18), (26,27,28), with only possible exterior path lengths <=12 equal to 9 or 10.

For a cluster C and integer r>=1, let B_r(C) be the set of exterior vertices reachable by a path of length at most r from a member of C with every subsequent vertex in H. If B_r(C) and B_s(D) intersect for distinct clusters C,D, the two paths yield a simple exterior path of length <=r+s between their initial ports, by removing repetitions in the resulting walk. For r+s<=12 this is prohibited. Thus all cluster neighborhoods of radii at most six are disjoint. Within a triple cluster the three individual radius-four neighborhoods are disjoint by the length<=8 exclusion. For each p in a singleton or triple cluster no other port has exterior distance <=8 from p. In particular the neighborhood out to exterior depth four from p has no edge into F except its initial edge; for a singleton this also holds out to depth six. These are necessary conditions only: they do not assert that the permitted paths are simultaneously realizable.

## 2. Local cubic ball certificate

In a triangle-free cubic G without C4 or C8, consider such an isolated port p (no other port within exterior path distance eight). The exterior breadth-first layers at distances 1,2,3 from p have sizes 1,2,4. Indeed the initial neighbor has two unused edges, the next two sites cannot be adjacent (triangle), and their other neighbors are distinct (triangle and square exclusions). No other port can intervene.

Label p=0, the first neighbor 1, the next layer 2,3, and the third layer 4,5 with parent 2 and 6,7 with parent 3. Edges within layer three form a matching between the two sibling pairs: within a sibling pair they produce a triangle, and two cross edges at a single site produce a square. Each fourth-layer vertex is adjacent to one or two third-layer vertices, at most one from each sibling pair, since shared children of siblings produce a square. A cross pair cannot have two common fourth-layer children (another square). No additional edges back to earlier layers are possible by BFS and saturation. Once the cross matching and the subset of cross pairs sharing fourth-layer children are specified, the remaining degree deficits in layer three are filled by distinct private children. Finally enumerate every possible set of edges inside layer four, with degree at most three. There are no other edges in the induced rooted radius-four neighborhood.

The checker enumerates all subsets of the four cross pairs, both for the matching and for shared children, and every subset of possible fourth-layer edges. A new edge is rejected precisely if it violates the degree bound or closes a simple path of length 2,3,7 (creating C3,C4,C8). Every surviving configuration is separately checked by graph-level cycle DFS. All local graphs satisfying the hypotheses have a labeling of this form, and no rejection can discard a feasible configuration. The counts are labeled construction profiles, not isomorphism classes.

Let n be the number of exterior vertices in the radius-four ball, and t the sum of remaining degree deficits over layer four in the induced rooted ball. Every remaining edge leads to layer five; each fifth-layer vertex receives at most three such edges. Therefore the radius-five size is at least n+ceil(t/3). Exact finite results:

| n | Surviving induced profiles | Minimum n+ceil(t/3) |
|---:|---:|---:|
| 11 | 14 | 13 |
| 12 | 40 | 14 |
| 13 | 132 | 15 |
| 14 | 456 | 17 |
| 15 | 817 | 17 |

Total: 35 attachment configurations, 1459 induced configurations, no forbidden cycle in any survivor. Consequently each individual radius-four exterior ball contains at least 11 vertices; each isolated singleton radius-five ball contains at least 13. The bound at radius four is attained by an explicit local subcubic control with cross matching (4,6),(5,7) and four private children. This is not a cubic completion and the radius-five lower bounds are not claimed attained.

## 3. Short pair clusters

For each short pair C={p,q}, B_4(C) has at least eight exterior vertices. If there is no exterior path of length <=8 between p,q, each port meets the local ball hypotheses and already has at least 11 vertices. Otherwise take an exterior path of the only permitted length for that pair:

- Length 2: p-r-q. The cubic r has one further neighbor x. The two other neighbors of x are distinct sites a,b, and they have four distinct further neighbors: triangles exclude an edge between siblings and squares exclude a shared child. Earlier saturated sites cannot be reused. All eight sites r,x,a,b and the four children are within distance four of p or q.
- Length 3: p-r-s-q. Each of r,s has one further neighbor, a,b respectively; they are distinct by triangle-freeness. The two additional neighbors of each of a,b are distinct from these four sites and each other: an a-b edge gives exterior length 5, a common child gives length 6, both forbidden. Earlier saturated sites cannot be reused. This gives eight sites.
- Length 4: p-r-x-s-q. The extra neighbors of r,s are a,b, distinct because otherwise there is a square. The third neighbor y of x is distinct from a,b by triangle-freeness. The two remaining neighbors of a are distinct from r,x,s,b,y: r is its already counted neighbor, x gives a triangle, s is saturated, b gives an exterior path of length 5, and y gives a square r-x-y-a-r. Thus r,x,s,a,b,y and the two additional neighbors of a are eight distinct exterior sites.

In all cases a new neighbor cannot be a different port of F: such an edge would give a forbidden cross-cluster path of length at most five. The two original ports have exhausted their exterior incidences; originally cubic vertices of F are saturated. This proves the bound with no assumption that these local pair patterns actually extend to a dyadic-free graph.

## 4. Triangle-free counting proof

Use radius five for singleton clusters, radius four for the other clusters. All are disjoint from F and from each other by Section 1. For a triple, sum its three disjoint radius-four balls. Therefore

|V(G)| >= 46 + 14*13 + 6*11 + 3*8 = 318.

This proves Theorem A, without a connectivity assumption.

## 5. Two-sided layer cuts in a primitive cubic graph

Such a G is triangle-free: a triangle would have exactly three edges leaving it, separating it from at least 43 other vertices, contradicting primitivity. More generally every vertex set S with at least two vertices on each side has at least four edges in its edge boundary. This follows from 3-edge-connectivity and the absence of nontrivial three-edge cuts.

For a cluster C of size c in {1,2,3}, write t_r for the number of edges from B_r(C) to H-B_r(C), for r=4,5,6. The only edges from B_r(C) to F are the c initial port edges: another port neighbor would give a forbidden cross-cluster exterior path of length <=7. Each side of the cut has at least two vertices, by the radius-four bounds and the presence of all of F in the complement. Therefore

t_r + c >= 4, so t_r >= 4-c.

Let m=|B_(r+1)(C)-B_r(C)| for r=4 or 5. All edges counted by t_r or t_(r+1) touch this new layer, and the two sets of edges are disjoint. (An edge from B_r to outside B_(r+1) is impossible by the distance definition.) Cubicity yields

3m >= t_r+t_(r+1) >= 2(4-c).

Thus a singleton or pair cluster gains at least two exterior vertices in each additional layer; a triple gains at least one.

A singleton actually has |B_5|>=14: if |B_4|>=12, this follows from the finite table. If |B_4|=11, the local table gives ceil(t_4/3)>=2, hence t_4>=4. Since t_5>=3, the two-sided inequality forces at least three new vertices. In either case |B_6|>=16. Each pair has |B_6|>=8+2+2=12. Each triple has |B_6|>=33+1+1=35. All radius-six cluster neighborhoods are mutually disjoint, so

|V(G)| >= 46 + 14*16 + 3*12 + 2*35 = 376.

This proves Theorem B. It improves the intermediate one-sided layer bound 342; the final proof counts the incoming and outgoing incidences at the same new layer. Neither result is claimed optimal.

## Replay, limitations, next target

Run from the repository root:

    python3 -I research/independent069/verify_expansion.py

Locally executed successfully, with 3886 terminal tests, 35 attachment and 1459 induced configurations, and a graph-level local equality control. The committed verifier has Git blob c4e648f32bafdc036804541219baf03da06577b8, identical to the locally executed file. The counting and coverage arguments are written proofs; the small finite universes are exhaustive certificates; this is not a new Lean theorem.

The restrictions are substantial: this applies only to supergraphs containing exactly the prescribed F as a subgraph, and to triangle-free cubic or primitive cubic completions. It does not establish that a minimal counterexample contains F, does not cover arbitrary higher-degree vertices, and does not rule out all larger completions. No historical priority claim. The next mathematically relevant target is to generalize terminal-cluster packing to other bad quotient-cycle fragments and obtain a contradiction from the number of required exterior ports/cut incidences rather than just an order lower bound.

No paid model requests were sent; the prior Astra run 49378627091 remains failed on all three tracks. No merge performed.
