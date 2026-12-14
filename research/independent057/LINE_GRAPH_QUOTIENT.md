# Independent packet 057 — single-link, high-degree line-graph quotients

**Status:** A self-contained graph-theoretic routing theorem, one independently checked 140-vertex cubic example with an explicit 128-cycle, and a separately sourced claw-free extension. **This does not settle Erdős–Gyárfás.** The qualitative routing theorem itself does not force a dyadic length.

## Theorem: a spanning four-factor in line graphs

Let `B` be any finite, connected, simple graph with minimum degree at least three. Its line graph `L(B)` has a connected spanning 4-regular subgraph `J`, irrespective of the degrees of `B`.

**Proof.** Every vertex of `L(B)` represents an edge `e=uv` of `B`. At each vertex `u` of `B`, cyclically order its `deg_B(u) >= 3` incident edges and keep the corresponding cycle through these vertices of `L(B)`. The edge sets of these star-clique cycles are pairwise disjoint: if two different stars used the same line-graph edge, the corresponding two distinct edges of `B` would share two endpoints, impossible because `B` is simple. Each line-graph vertex `e=uv` lies in precisely two chosen star-clique cycles, one at `u` and one at `v`, and has two neighbors in each cycle. Hence its selected degree is four. The union is connected because `B` is connected and consecutive star-clique cycles share vertices at their common base edges. QED.

The same construction works whenever a graph has a connected family of cliques of size at least three, each graph vertex belongs to exactly two cliques, and distinct cliques intersect in at most one vertex. We call this a **linear two-clique cover**. Each clique contributes one local simple cycle, giving a connected spanning 4-regular subgraph.

## Ring-spanning simple cycle

Let `Q` be a finite simple graph with a spanning family of vertex-disjoint simple factor cycles (rings). Contract the rings and retain links. Suppose the underlying simple quotient contains `L(B)` as a spanning subgraph, for connected simple `B` of minimum degree at least three. Assume each ring site is incident to at most one link (automatic in a cubic graph). Then `Q` contains **one simple cycle meeting every ring**.

**Proof.** Retain one actual connecting edge for each edge of the spanning `L(B)`. The preceding lemma supplies a connected spanning 4-regular quotient subgraph `J`. Each ring has four selected link sites, distinct by hypothesis, in arbitrary cyclic order. There are exactly two ways to pair them by disjoint arcs between consecutive selected sites. Start with arbitrary choices. If more than one resulting circuit exists, connectivity of `J` forces two circuits to share some quotient vertex; at this vertex each uses one of the two pairs. Switching to the other local consecutive pairing joins the two circuits, without affecting another. Repeat until one circuit remains. All its ring arcs are pairwise vertex-disjoint, and each selected link uses distinct ends, so it lifts to one actual simple cycle meeting every ring. QED.

No parallel links are required in the quotient. The degrees of the quotient and the number of vertices can be arbitrarily large. Additional chords within the rings do not affect the proof. The cycle length is the **actual sum of selected links and ring-arc lengths**, not a quotient length. It is not necessarily a power of two.

## Previously known wider sufficient condition (attributed)

Zhi-Hong Chen, Hong-Jian Lai, Weiqi Luo and Yehong Shao, *Spanning Eulerian Subgraphs in Claw-Free Graphs* (JCMCC 59, 2006, pp. 165–171), prove that an essentially 4-edge-connected claw-free graph has a connected spanning Eulerian subgraph of maximum degree four. See https://digitalcommons.butler.edu/facsch_papers/144/ .

Thus, for a **simple**, 4-edge-connected, claw-free quotient, the published theorem supplies a spanning connected `[2,4]`-factor. The same local circuit-switching proof (at degree two the pairing is unique) yields **one simple cycle visiting every factor ring**. We do **not** claim the connected-even-factor theorem as new. The elementary line-graph proof above also covers quotients with arbitrary parallel links as long as the underlying simple quotient has the line-graph spanning subgraph, without invoking the literature.

## Conditional asymptotic consequence and its limitation

If the separately written packet-048 uniform disjoint-path coverage theorem is correct, every dyadic-free primitive cubic `Q` admitting one such factor quotient has bounded order by an absolute non-effective constant. More precisely, write `N=|V(Q)|` and `p=#factor rings`. Opening each factor ring gives `p` disjoint simple paths covering all `N` sites. Packet 048's bound at coverage one gives `N <= C_1(1+p)`. Thus for large `N`, `p >= N/(2 C_1)`. The ring-spanning simple cycle above has at least `p` vertices, so opening it gives a **single** path meeting at least the fraction `1/(2 C_1)` of all sites. Applying packet 048 again yields `N <= 2 C_{1/(2 C_1)}`. This is a finite-size obstruction, **conditional on the unformalized packet-048 theorem**; it neither proves a dyadic cycle directly from the connected 4-factor nor settles the unrestricted conjecture.

## Independent 140-vertex certificate

Take `B=K_{4,5}`. Its line graph has 20 vertices and 70 ordinary edges, each vertex of degree seven. Use a ring of length seven at each line-graph vertex, one site for every incident link. The resulting `Q` has 140 vertices, 210 edges, degree three everywhere, and **only one link between each neighboring ring pair**. A seeded independent constructor takes a connected 4-factor `J` (40 edges), chooses cyclic orderings of all link sites, and switches ring pairings to build one simple circuit of length **128=2^7**.

The certificate contains all 210 original edges and the ordered list of 128 distinct vertices. Its verifier checks each successive edge and that no vertex is repeated. A separate C++ cut checker enumerates every pair of deleted edges and every bridge of the remainder, which discovers **all** 3-edge cuts. The result is exactly **140** three-edge cuts, each isolating one vertex. An independent NetworkX vertex-connectivity check gives three. Thus this particular 140-vertex example is a primitive cubic graph with an explicitly witnessed dyadic cycle. It is not a counterexample and it does not prove every such graph has the same length.

Reproduction in the attached packet:

```sh
python certify_line_graph.py
python verify_certificate.py
g++ -O3 -std=c++17 -o verify_threecuts verify_threecuts.cpp
./verify_threecuts < all_edges140.txt
```

The construction uses Python's standard library and NetworkX 3.6.1, with seed `1`. The full ordered cycle is in `cycle128_certificate.json`. The cut checker is independent of the dynamic search for the dyadic cycle.

## Known obstruction and next task

The line-graph/claw-free condition is **not** guaranteed for a general 4-edge-connected factor quotient. A quotient can be triangle-free with many high-degree junctions or have a large induced claw. The natural target is to find, for some spanning factor quotient in every large primitive dyadic-free carrier, a connected spanning even selection with sublinear component cost, or to show that repeated failures of the clique-cycle construction force smaller permissible reductions. Do not assume a minor preserves actual cycle lengths.

A local computational sanity check also found assignments of cyclic contact orders on a single `K_4` or `K_5` star-clique that avoid every 8-cycle arising **solely** from its triangles. Thus the ring-spanning theorem is not a disguised proof that an 8-cycle is forced by one clique. No claim about other 8-cycle configurations is made.
## Further independent construction tests

The standalone `verify140_pure.py` includes the full 70-link list,
ordered 128-cycle, exhaustive checks of all 9,870 vertex deletions of
sizes one or two, and all 140 three-edge cuts, using only Python's
standard library. It also checks that the simple quotient is **exactly**
`L(K_{4,5})` with one link per quotient adjacency.

The independent `verify_general_linegraph.py` tested 320 randomly
seeded connected regular base graphs (orders 8, 10, 12, 14 and
admissible degrees at least three), each with random cyclic link orders.
All 320 constructions gave one simple ring-spanning cycle after
at most five local switches. The tests reached quotient degree **24**,
**91** quotient vertices and **2,184** sites in the cubic expansion.
This supports the construction but does not replace its proof.

The certificate is a controlled **positive witness**, not a general
search result for dyadic-free graphs. Its existence does not settle
whether a primitive cubic graph *without* a line-graph or claw-free
quotient can avoid all powers of two.

The constructive theorem does **not** require any edge-connectivity assumption on the quotient: it remains valid even when the base graph has a bridge (so the line graph has a cut vertex). Fifty additional random cyclic-order tests on two copies of `K_4` joined by one bridge all passed. This is different from the attributed 4-edge-connected claw-free theorem: the new argument is elementary and uses the line-graph star-clique structure directly.
