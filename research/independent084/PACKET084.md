# Packet 084 — four-edge-cut weighted cores and the 20-vertex shore bound

15 December 2026. Written structural proof and exhaustive finite certificate.
Not Lean-formalized, externally reviewed, or a solution of the conjecture.

## Provenance

Checked heads:
- research/odd-descent: 666770811c5f20e715207462d431ccf3a34af565
  (Lean path/packing results; not a proof of the unrestricted conjecture).
- research/cycle-factor-061: 0b5b63d86bc7df568f1b9e93ec646c266eedbe46
  (conditional quotient and certificate work).
- research/short-arms-067: 3ff9d11db2ad718d61d22459b0fcbde7b86aae83
  (written equal-arm lifting with finite dependencies, explicit 46-vertex
  subcubic negative control).
- packet 083 base: d0b897efe1952ab4a7e35a8e70cdb0cf4ce83039.

Read packets 067 and 083 afresh. Earlier results and their classifications
are inherited; the historical Lean archive was not rebuilt. This packet
addresses separators rather than increasing the conditional 558-vertex
completion bound.

## Theorem A — exact weighted reduction

Let G be a finite simple graph of minimum degree at least three,
containing no power-of-two simple cycle. Assume every edge cut with
both shores of size at least two has size at least four (the primitive
cut condition). Let S be a shore of a four-edge cut, with both shores
of size at least three, and assume every vertex of S has degree three
in G. No upper bound on degrees outside S is needed.

Then G[S] is exactly a subdivision of a connected, simple, bridgeless
cubic graph K, with precisely four subdivision vertices. In particular,
there are nonnegative integer edge increments x_e summing to four,
and the simple-cycle length set of G[S] is exactly

    { |C| + sum_{e in C} x_e : C a simple cycle of K }.

Proof.

1. The cut edges have distinct endpoints in S: if a vertex v of S
   had d>=2 cut edges, moving v out of S would give cut size
   4+3-2d<=3, with both shores still of size at least two.
   Thus four vertices have internal degree two, all others degree
   three. The degree sum 3|S|-4 is even, so |S| is even and at least
   four. The shore is connected: each internal component has
   minimum degree two and hence at least three vertices; the
   primitive cut condition would require four cut edges from
   each component, impossible for two components.

2. G[S] has no triangle: its three vertices would have degree three
   in G and the triangle would have a three-edge cut with a
   complement of at least two vertices. Also it has no C4, by
   the dyadic-free hypothesis. G[S] has no bridge: deleting a
   bridge splits it into two components, neither of which can
   be a singleton since internal minimum degree is two. Each
   component must have at least three of the four external cut
   edges to meet the primitive cut condition. This is impossible.

3. If all vertices are ports, G[S] is a connected 2-regular graph
   on four vertices, a C4, contradiction. Otherwise suppress the
   four degree-two vertices. The resulting connected cubic
   multigraph K has even positive order. A loop would consume
   two incidences at its core vertex, making the remaining edge
   a bridge (and thus giving a bridge in the expanded shore).
   Hence no loops. If K has two vertices it consists of three
   parallel edges; their expanded path lengths are positive
   integers summing to seven. The two shortest sum to at most
   four, and their union in the simple expanded shore is a
   triangle or C4, contradiction.

4. Suppose K has at least four vertices and two parallel edges
   between u and v. Their expanded paths form a simple cycle
   of length at least five, using at least three subdivision
   vertices. Let U be the vertices of this cycle. The two
   remaining cubic incidences at u and v lead outside U within
   S (a third parallel edge would disconnect K). Thus S minus U
   has exactly two edges to U, and at most one cut edge to the
   complement of S, since at most one port lies outside U.
   But S minus U contains at least two core vertices, and its
   complement has at least three vertices. This contradicts
   the primitive cut condition. Therefore K is simple.
   The bridge argument already proves K is bridgeless.

5. Every cycle in K expands into a simple cycle in S. Conversely
   a simple cycle in S must traverse complete subdivided edge
   paths, and it visits each core vertex at most once. Since K
   is simple and S is connected with core vertices, it projects
   to a simple cycle in K. Its length is exactly the displayed
   weighted expression. No length-preserving claim about the
   *unweighted* K is made.

Consequences at arbitrary order: every dyadic core cycle must
meet the support of x, every core triangle must contain at least
two units of x, and every core 4-cycle must contain between one
and three units. These follow from the exact identity and
exclusion of C3,C4,C8 in the shore. For a core cycle of length
2^k >= 8, its total increment cannot be zero, and any positive
increment <=4 cannot itself reach the next power of two. Other
core lengths can impose additional restrictions. This is a
four-unit weighted obstruction rather than a graph-minor lift.

## Theorem B — every such shore has at least 20 vertices

The finite certificate excludes all connected simple cubic cores
of orders 4,6,8,10,12,14, with every placement of the four
subdivision vertices, even without requiring the core to be
bridgeless. It tests exactly the expanded forbidden lengths
3,4,8,16 (32 is also included in the code, but is unreachable
at these orders). All expanded shores have order at most 18.

Coverage of normalized core generation:
Process vertices in order. Before adding edges from vertex i
to vertices j>i, group the eligible future vertices by their
identical already-fixed adjacency to earlier vertices. Members
of a group are interchangeable via a permutation fixing the
earlier vertices and i. For each group enumerate every count
of neighbors to select and choose its first such members.
Choose counts whose sum equals the remaining degree of i.
This covers at least one labeling of every simple cubic graph:
at each step a relabeling inside each group normalizes any
desired next row without changing earlier rows. The feasibility
prune discards a row only when some future vertex has fewer
available future vertices than its remaining degree. At the
last row all degrees must equal three. Connectivity is checked
after generation. Counts are normalized labeled prefixes
completed to graphs, not graph-isomorphism counts.

For each connected core enumerate every nondecreasing four-tuple
of edge indices, allowing repeated edges. This represents every
nonnegative increment vector summing to four. There are
binomial(3n/2+3,4) assignments per core. Enumerate all simple
cycles by least-vertex DFS with a visited-vertex bit mask; store
each cycle's edge mask. For a cycle of length l, store all
forbidden increments t-l in [0,4] for targets t in {3,4,8,16,32}.
For each tuple count how many of its four indices lie in the
cycle mask, with repetitions counted separately. Reject exactly
when the increment is forbidden. Theorem A gives exactness.
No sampling, ambient order assumptions, or unweighted smoothing
is used.

Actual completed run:

 core order  normalized cores  connected cores   assignments  survivors
 4                     1                1               126          0
 6                     3                3              1485          0
 8                    25               24             32760          0
 10                  256              250            765000          0
 12                 3057             2999          17949015          0
 14                42509            41856         444761856          0

Total tested assignments: 463510242. These are not distinct
isomorphism classes of expanded graphs. A separate local Python
implementation of the row-normalized generator and cycle-mask
convolution agreed through core order 12; the order-14 certificate
was run with the C++ implementation only. An attempted order-16
extension timed out and is not part of the result.

Hence the smallest possible core order is at least 16, and
|S|>=20. In a primitive cubic graph, this applies to both shores
of every four-edge cut having shores of at least three vertices.
A cut with a two-vertex shore is not covered. This is a local
separator restriction, not a new global lower bound for the
conjecture. It also applies to all-cubic shores in mixed-degree
ambient graphs under the stated cut hypothesis.

## Replay

    g++ -O3 -std=c++17 research/independent084/verify_cut.cpp -o /tmp/cut084
    /tmp/cut084 14

The verifier reports survivor counts; the expected six rows are
above. Actual local run completed in about 3.3 seconds in the
available environment. Git blob SHA
5845299697abbd0ebe0908ac8bbc8b00c04196cf, SHA256
27f7063eafe2256cd9454a4ea645529dcab5fec77fc786d3b11ec3af434a9474.
The GitHub connector returned the same blob SHA.

## Limits and next target

The result removes small all-cubic shores of matching four-edge
cuts. It does not exclude larger ones or ensure the existence
of a four-edge cut. The exact weighted reduction does not allow
one to apply a minimum-counterexample argument to an unweighted
core and immediately lift its dyadic cycle. The next target is
a compatible two-shore weighted routing theorem, or a certificate
for the four-unit obstruction at larger core orders using
symmetry and hitting-set pruning.

Astra workflow 49378627091 was rechecked: three completed failed
jobs, three unexpired artifacts listed. The previously recorded
credit_balance_exhausted diagnosis remains unresolved; artifact
contents were not reread this iteration. No new paid request,
Codex usage, key inspection or merge.
