# The broad reduction: a rigorous obstruction to the available premises

Date: 2026-12-15.

## Result and scope

The twelve-vertex classifications and the three-cut chain results are conditional
on a suitable all-cubic four-edge shore being present. Taking a subgraph minimal
subject to minimum degree three does **not** supply that shore, even after
excluding arbitrarily many initial cycle lengths. Nor does it supply a cubic
subgraph.

**Theorem.** For every integer `T >= 4`, there exists a finite connected simple
graph `G` with all of the following properties:

1. Exactly two vertices have degree four; every other vertex has degree three.
2. `girth(G) > T`.
3. Every proper subgraph of `G` is 2-degenerate. Equivalently, the only nonempty
   subgraph of `G` with minimum degree at least three is `G` itself.
4. `G` contains no cubic subgraph.
5. Every edge cut of size at most four has a shore with at most two vertices.
6. No set of at least three cubic vertices has edge boundary of size at most
   four, regardless of the order of its complement.

Thus bounded-cycle avoidance together with even the strongest ordinary
proper-subgraph minimality cannot imply either cubic regularity or the
all-cubic four-shore needed by the existing block-chain analysis. The construction
also shows that just two higher-degree vertices can defeat both conclusions.

This is **not** a counterexample to the Erdos-Gyarfas conjecture. The quantified
statement is `for every finite T, there exists G_T`; it does not assert that one
finite graph avoids all powers of two. In particular, this theorem does not
refute a proposed reduction which genuinely uses global minimality among
counterexamples avoiding *every* dyadic length. It identifies a precise missing
ingredient in a reduction based only on the currently established local and
minimality conditions.

## 1. Cubic-vertex closure

Write `C` for the vertices of degree exactly three and `H` for the vertices of
degree greater than three in a finite graph of minimum degree at least three.

**Lemma 1.** Suppose `C` is nonempty, `G[C]` is connected, and `H` is independent.
Then the only nonempty subgraph of minimum degree at least three is `G` itself.
If `H` is nonempty, `G` has no cubic subgraph.

**Proof.** A subgraph of minimum degree at least three contains a vertex of `C`:
a subgraph on `H` alone has no edges. Any included vertex of `C` must retain all
three of its original incident edges and therefore all its neighbors.
Connectivity of `G[C]` propagates this requirement to every vertex of `C` and
every edge incident with `C`. Every vertex of `H` has neighbors in `C`, and
there are no edges inside `H`, so this already includes every vertex and every
edge of `G`. If `H` is nonempty, that forced graph is not cubic. Finally, a proper
subgraph cannot contain any subgraph of minimum degree three, which is precisely
2-degeneracy. QED.

For comparison, the same closure argument says that every connected cubic graph
is already inclusion-minimal among nonempty subgraphs of minimum degree three.
Ordinary inclusion-minimality therefore imposes no additional cut restriction
even in the cubic case.

## 2. Replace four edges by two degree-four vertices

Let `F` be a finite connected simple cubic graph that is cyclically
5-edge-connected: no cut of size below five separates two subgraphs each
containing a cycle.

Choose four matching edges `e1,e2,e3,e4`. Assume that the endpoint sets of `e1`
and `e2` are at distance at least two in `F`, and likewise for `e3` and `e4`.
Delete these four edges. Add new vertices `h1,h2`, join `h1` to the four
endpoints of `e1,e2`, and join `h2` to the four endpoints of `e3,e4`. Call the
result `G`. Write `M = {e1,e2,e3,e4}`.

Every old vertex remains cubic; the two new vertices are independent and have
degree four. The graph is simple because the selected edges are a matching.

**Lemma 2.** `F-M` is connected.

**Proof.** Each old vertex loses at most one edge, so every component of `F-M`
has minimum degree at least two and contains a cycle. If there were two or more
components, the boundary of any component in `F` would consist of at most the
four edges of `M`. Both that component and its complement would contain cycles,
contradicting cyclic 5-edge-connectivity. QED.

The old vertices are exactly the cubic vertices of `G`, and they induce `F-M`.
Lemmas 1 and 2 prove properties 1, 3, and 4 of the theorem.

## 3. An exact cut identity

For `A` a subset of `V(G)`, put `X = A intersect V(F)`. Each removed edge has
one assigned new vertex, either `h1` or `h2`. Let `q(A)` count removed edges
whose two endpoints are on the same side of `X`, with their assigned new vertex
on the opposite side of `A`. Then

\[
 |\delta_G(A)| = |\delta_F(X)| + 2q(A).                 \tag{1}
\]

Indeed, an old edge crossing `X` is replaced by two edges of which exactly one
crosses `A`. An old edge not crossing `X` is replaced by either zero or two
crossing edges, according to the position of its assigned new vertex. Unchanged
edges contribute equally to the two cuts. Summing gives (1).

**Lemma 3.** If both `X` and its complement in `F` contain at least three
vertices, then `|delta_F(X)| >= 5`.

**Proof.** If both induced shores contain cycles, use cyclic
5-edge-connectivity. Otherwise one shore is a forest on `s >= 3` vertices with
`c >= 1` components. Since `F` is cubic, its boundary has size

\[
 3s - 2(s-c) = s+2c \ge 5.
\]

This also covers disconnected forest shores. QED.

**Lemma 4.** Every cut of `G` of size at most four has a shore of order at most
two. The small shore is a singleton or a pair of adjacent cubic vertices.

**Proof.** Suppose `|delta_G(A)| <= 4`. By (1), `|delta_F(X)| <= 4`. Lemma 3
allows us, by exchanging `A` with its complement if necessary, to assume
`|X| <= 2`.

- If `X` is empty, each included new vertex contributes four crossing edges,
  so at most one new vertex is in `A`.
- If `|X| = 1`, its boundary in `F` has size three. Any included new vertex
  has at least one of its two assigned edges completely outside `X`. Therefore
  `q(A) >= 1`, giving cut size at least five. No new vertex is included, and
  `A` is a singleton.
- If `|X| = 2`, the two old vertices must be adjacent, since otherwise their
  boundary in `F` has size six. Their boundary has size four, so (1) requires
  `q(A)=0`. If a new vertex were included, each of its two assigned edges would
  need an endpoint in `X`. Those endpoints would be adjacent, contradicting
  the required distance of at least two between the two assigned edges.
  Thus no new vertex is included, and `A=X` has order two.

This proves the assertion, including its description of the small shore. QED.

**Corollary 5.** No set `A` of at least three cubic vertices of `G` has boundary
of size at most four.

**Proof.** If such `A` existed, Lemma 4 would make its complement a singleton or
a pair of adjacent cubic vertices. But its complement must contain both `h1`
and `h2`, and these are distinct, independent vertices of degree four. Neither
permitted small-shore form can contain them. QED.

The use of two new vertices is useful here. With only one new degree-four
vertex, the whole set of old cubic vertices would itself have boundary four.
The second vertex eliminates that degenerate all-cubic shore as well.

## 4. Arbitrarily large girth

The existence input is Theorem 5.3 of Karabas, Macajova, Nedela, and Skoviera,
*Girth, oddness, and colouring defect of snarks*, arXiv:2106.12205v3 (2022):
for every integer `g >= 5`, there are infinitely many cyclically
5-edge-connected cubic snarks of girth exactly `g`. Girth at least five also
ensures these graphs have no loops or parallel edges.

Source: <https://arxiv.org/html/2106.12205v3>, Theorem 5.3.

Fix `T >= 4` and choose such an `F` of girth `g = 8T+20`. Let
`v0,v1,...,v(g-1),v0` be a shortest cycle. A shortest cycle is isometric: a path
shorter than the shorter of its two arcs would, together with that arc, contain
a cycle shorter than `g`.

Choose

\[
 e_{j+1}=v_{j(T+2)}v_{j(T+2)+1},\qquad j=0,1,2,3.
\]

These edges lie in a cycle segment of length `3T+7 < g/2`. Isometry shows that
the endpoint sets of any two distinct selected edges are at distance at least
`T+1`. In particular, they form a matching and satisfy the separation needed
in Lemma 4.

Build `G` by the two-vertex construction above. Consider a simple cycle `Z` of
`G`.

- If `Z` avoids `h1,h2`, it is a cycle in `F`, so has length at least `g`.
- If `Z` contains exactly one new vertex, removing that vertex from `Z`
  leaves a path in `F-M` between two selected endpoints. If these endpoints
  belong to the same removed edge, that path together with the removed edge
  is a cycle in `F`, so `|Z| >= g+1`. If they belong to distinct removed edges,
  their distance in `F` is at least `T+1`, so `|Z| >= T+3`.
- If `Z` contains both new vertices, deleting them leaves two paths in `F-M`.
  Each path joins endpoints of distinct removed edges assigned to different
  new vertices. Each has length at least `T+1`, giving
  `|Z| >= 2(T+1)+4`.

In all cases `|Z| > T`. This proves property 2 and completes the theorem.

The cubic input `F` itself also demonstrates the purely cubic obstruction:
arbitrary finite cycle exclusions and ordinary subgraph minimality do not
force a nontrivial three- or four-edge cut. The two-vertex construction adds
the independent obstruction to assuming cubic regularity.

## 5. A completely explicit 92-vertex control

The accompanying standard-library verifier uses a 90-vertex cubic graph
specified by LCF data `[17,-9,37,-37,9,-17]^15`. This is a definition of the
graph, not an appeal to a named catalogue entry. Its vertices are `0,...,89`;
include the cycle edges `i -- (i+1 mod 90)` and the chord edges
`i -- (i+s[i mod 6] mod 90)`, with the displayed six-entry shift vector `s`.

Delete `(0,1),(30,31),(4,5),(34,35)`. Add vertex 90 adjacent to `0,1,30,31`
and vertex 91 adjacent to `4,5,34,35`.

Exact results from `mixed_core_obstruction.py`:

| Check | Result |
|---|---:|
| Base graph order / size | 90 / 135 |
| Base graph girth | 10 |
| Base cuts of size 3 / 4 | 90 / 135 |
| Base cuts of size at most 4 with both shores at least 3 | 0 |
| Constructed graph order / size | 92 / 139 |
| Cubic / degree-four vertices | 90 / 2 |
| Constructed graph girth | 9 |
| Constructed cuts of size 3 / 4 | 90 / 133 |
| Constructed cuts of size at most 4 with both shores at least 3 | 0 |
| Single-vertex deletions with empty 3-core | 92 of 92 |
| Single-edge deletions with empty 3-core | 139 of 139 |

The cubic vertices induce a connected graph and the two higher-degree vertices
are independent, certifying the closure lemma. The deletion checks independently
confirm proper-subgraph criticality: every proper subgraph is contained in a
graph obtained by one vertex or one edge deletion.

All small cuts are enumerated exactly. For a spanning tree, the verifier forms
the full fundamental-cycle basis over `GF(2)` and gives every edge its column
vector in this basis. An edge set is a cut vector exactly when the XOR of its
columns is zero, because the cut space is the orthogonal complement of the
cycle space. Weights one, two, and three are checked directly; every weight-four
set is found by a collision between the XORs of two disjoint edge pairs. Each
resulting cut is then checked by deleting its edges, computing the components,
and recomputing the shore boundary. Thus no heuristic cut search or random
sampling enters this certificate.

Girth is computed exactly by deleting each edge and finding a shortest path
between its endpoints. The output stores the complete edge lists, cycle-basis
signatures, every small cut, and explicit cycle witnesses.

The graph has the following 16-cycle:

```
0,17,16,15,14,13,4,3,2,39,38,37,28,29,30,90,0
```

That witness makes the scope concrete: this example refutes the proposed
structural implication from the finite premises, not the Erdos-Gyarfas
conjecture. Its girth nine excludes both 4- and 8-cycles; it does have a
16-cycle.

Reproduce from the repository root:

```sh
python3 -I research/global_gap_20261215/mixed_core_obstruction.py
```

The full receipt is `mixed_core_obstruction.json`; the compact result is
`mixed_core_summary.json`. Both include the verifier's SHA-256 digest. The
mathematical proof above is independent of this finite check. The
two-vertex construction, cut identity, closure argument, and girth cases were
also independently reviewed by the adversarial-review agent in this session.

## 6. The additional condition supplied by global minimality

Ordinary inclusion-minimality compares a graph with its proper subgraphs.
Global minimum order among Erdos-Gyarfas counterexamples compares it with
**every** smaller nonempty finite simple graph of minimum degree at least three.
In particular, it compares it with suitable quotient graphs. A quotient need
not be a subgraph, and contraction changes cycle lengths. This is precisely
where the stronger assumption gives information absent from the construction
above.

Assume in this section that `G` is a globally minimum-order actual
counterexample avoiding all cycle lengths `2^k`, `k >= 2`.

### 6.1. Single-edge and matching conditions already in the repository

If an edge `uv` is not in a triangle, contracting it produces a smaller simple
graph of minimum degree at least three. No common neighbor loses degree, and
the merged vertex has degree `deg(u)+deg(v)-2 >= 4`. A dyadic cycle in the
quotient must use the merged vertex with attachments to different preimages;
otherwise it was already a dyadic cycle in `G`. Lifting it therefore gives a
cycle through `uv` of length `2^k+1`, with `k >= 2`.

Consequently every edge of `G` lies on a cycle of length `2^k+1` for some
`k >= 1`: an edge in a triangle has the witness `3=2^1+1`; all other edges have
the stronger witness with `k >= 2`. The triangle distinction matters if the
larger-scale witness is required.

The simultaneous-matching version is already proved in
`docs/CONTRACTION.md` and its linked Lean files. For every nonempty matching
`M` of edges not in triangles, there is a simple cycle `Z` such that

\[
 0<|M\cap E(Z)|
   = |Z|-2^{\lfloor\log_2 |Z|\rfloor},
\]

and the stronger existing statement also excludes any edge of `M` that is a
chord of `Z`. The quotient remains simple with the necessary degree bound
because a duplicated edge would create a triangle containing a selected edge
or a forbidden 4-cycle. These are all-scale witness conditions, not
consequences of excluding only finitely many short cycles.

### 6.2. A further necessary condition from geodesic-path contraction

The same global comparison yields an additional precise statement which does
not require cubic regularity.

**Lemma 6 (geodesic-path witness).** Let `Q` be a nontrivial geodesic path of
`G`, and suppose no edge of `Q` belongs to a triangle of `G`. Then there is a
simple cycle `Z` whose intersection with `Q`, in both vertices and edges, is
one nontrivial contiguous subpath `R`, such that

\[
 |Z|-|R|=P=2^k\quad(k\ge2),\qquad
 1\le |R|<P,
\]

where path lengths count edges. In particular,

\[
 |R|=|Z|-2^{\lfloor\log_2 |Z|\rfloor}.
\]

**Proof.** Every vertex outside `Q` has at most one neighbor on `Q`. If it had
two at path distance one, that edge of `Q` would lie in a triangle; at path
distance two the four vertices would form a 4-cycle; and at path distance at
least three it would give a shortcut contradicting geodesicity. A geodesic
path is induced, so contracting all `d` edges of `Q` gives a simple quotient
in which outside degrees are unchanged. The new vertex has degree

\[
 \sum_{v\in V(Q)}\deg_G(v)-2d
 \ge 3(d+1)-2d=d+3\ge4.
\]

Thus the quotient has minimum degree at least three and is smaller than `G`.
Global minimality supplies a simple cycle of dyadic length `P >= 4` in it.
This cycle must visit the contracted vertex, since otherwise it is already a
dyadic cycle in `G`.

Lift the two incident cycle edges to their unique original endpoints `x,y`
on `Q`. If `x=y`, the same cycle already exists in `G`, again impossible.
Thus `x` and `y` are distinct. Join them by the unique subpath `R` of `Q`.
The rest of the quotient cycle lifts to a simple `x`-`y` path with `P` edges
and no internal vertex on `Q`. Its union with `R` is the required simple
cycle `Z`; it contains no other vertices of `Q`.

Since `R` is a subpath of a geodesic, `|R|` is the graph distance from `x` to
`y`. The complementary path has length `P`, so `|R| <= P`. Equality would
make `|Z|=2P`, another forbidden dyadic cycle. Thus `1 <= |R| < P`, and `P`
is the unique largest power of two below `|Z|`. QED.

For a triangle-free hypothetical counterexample, Lemma 6 applies to every
nontrivial geodesic path. In the general case it applies to geodesic paths
whose selected edges avoid triangles. The statement is a necessary condition;
it does not assert that a path violating it has been found.

This lemma was independently checked by both the root and adversarial-review
agents. In particular, the unchanged lift when both attachments land at the
same original vertex is explicitly excluded before asserting that `R` is
nontrivial. Contracting `Q` is a valid strict reduction: it has at least one
edge, and the displayed boundary bound also ensures that `Q` is not the whole
graph.

The finite-cap constructions in Sections 1-5 have not been shown to satisfy
these global quotient conditions. They cannot be substituted for hypothetical
all-power counterexamples in a contraction argument.

## 7. A diameter bound with higher-degree vertices

The general geodesic theorem in `LARGE_CORES.md`, Section 1, says that a
connected simple subcubic graph with no cycles of lengths 3, 4, or 8 satisfies

\[
 7d+15\le3N+4D
\]

for the distance `d` between distinct vertices of degree at most two, where
`N` is its order and `D` is its total deficit from degree three. The root's
following extension to graphs of higher degree has been independently checked
by the global-reduction agent.

**Proposition 7.** Let `G` be a finite connected simple graph of minimum degree
at least three, with no cycles of lengths 3, 4, or 8. Write

\[
 n=|V(G)|,\qquad E=\sum_{v\in V(G)}(\deg_G(v)-3).
\]

Then

\[
 7\operatorname{diam}(G)\le3n+4E+1.                 \tag{2}
\]

**Proof.** Choose a diametral geodesic `P` with distinct endpoints `p,q`, and
preserve all its edges. Start from `G` and repeatedly choose a vertex whose
current degree exceeds three, deleting one of its incident edges outside `P`.
Such an edge always exists: a path uses at most two edges at any vertex.

The nonnegative potential

\[
 \Phi=\sum_v\max\{\deg(v)-3,0\}
\]

starts at `E` and decreases by at least one at every deletion. Thus at most
`E` deletions produce a spanning subcubic graph. A different endpoint of a
deleted edge is allowed to fall below degree three, and the graph is allowed
to disconnect; neither affects this potential argument.

If an endpoint of `P` still has degree three, delete one further incident edge
outside `P`. At most two more deletions make both endpoints have degree at
most two. If `r <= E+2` edges have been deleted in total, the total deficit
across the resulting spanning graph is exactly

\[
 D_{\rm total}
 =3n-2(|E(G)|-r)
 =-E+2r
 \le E+4.
\]

Every component has nonnegative deficit because the graph is now subcubic.
Let `H` be the component containing `P`. Consequently

\[
 |V(H)|\le n,\qquad D_H\le D_{\rm total}\le E+4.
\]

Deleting edges has not created a shorter path, and `P` survives, so the
`p`-`q` distance in `H` is still `d=diam(G)`. As a subgraph of `G`, `H` has no
cycles of lengths 3, 4, or 8. Its endpoints have degree at most two, so the
subcubic geodesic theorem gives

\[
 7d+15
 \le3|V(H)|+4D_H
 \le3n+4(E+4).
\]

Rearranging proves (2). QED.

When `E=0`, this recovers the cubic diameter bound `7 diam(G) <= 3n+1`.
The proof needs neither global counterexample minimality nor exclusions at
all dyadic scales. The triangle-free assumption is explicit; dyadic freeness
alone does not exclude triangles. The bound controls diameter in terms of
order and degree excess, but does not impose an upper bound on order or
eliminate the mixed-degree branch.

## 8. What a successful global bridge still has to do

The repository already has an exact two-branch terminal formulation in
`docs/TERMINAL_SELECTION.md`. Its mixed-degree branch R cannot be removed by
the ordinary subgraph-minimality argument: the construction above is a direct
obstruction to that inference. The cubic branch C likewise cannot be assumed
to have a nontrivial small cut using only finitely many forbidden lengths.

The matching-contraction obligations in `docs/CONTRACTION.md` are stronger.
They use global minimality among actual counterexamples and force witnesses
at every relevant dyadic scale. The present construction does not establish
that its graphs satisfy those obligations. A valid route may exploit them to
exclude the mixed-degree branch, force an appropriate shore, or prove the
terminal selection assertions directly. That would be an additional theorem;
it is not supplied by the finite block classification.

Consequently, the global reduction has not been proved here. What has been
closed is the ambiguity about its available premises: bounded dyadic
exclusion, minimality under taking subgraphs, and having only two exceptional
degrees can all hold while there is neither a cubic subgraph nor any
all-cubic four-shore of order at least three.
