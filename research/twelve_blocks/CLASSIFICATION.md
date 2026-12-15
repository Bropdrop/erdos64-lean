# Exact classification of twelve-vertex intermediate blocks

15 December 2026. An exhaustive finite classification supported by structural
proofs and a standard-library enumerator. This is a conditional local result,
not a proof of Erdős #64, a Lean theorem, or an assertion that every listed
shape occurs in a global dyadic-free graph.

## Statement and scope

Let B be a connected simple graph on twelve vertices with fifteen edges,
internal degrees between one and three, no cycles of lengths 3,4,8, and

    3|A|−2|E(B[A])| >= 5   for every A subset V(B) with |A|>=3.

There are exactly **ten** isomorphism classes of such graphs. Every one has
six vertices of degree two and six of degree three; none has a leaf.

These are necessary conditions for an order-twelve intermediate region
under packets 086–091: the ambient region is all-cubic, the two matching
three-cuts have no bypass, the intermediate region has six exterior
incidences, and it meets no marked edge. The classification does not assert
existence of such a chain in an arbitrary counterexample.

The complete representatives, their degree and cycle data, and their stable
identifiers B12-01 through B12-10 are in `representatives.json`.
`classification.json` also contains every normalized raw graph, its source
kernel and edge lengths, and an explicit vertex bijection onto its representative.

## 1. Structural pruning at all orders

The following two observations do not rely on the order being twelve.
Suppose a connected simple subcubic graph B has total cubic deficit six,
positive cyclomatic number, and the displayed local inequality. Suppose
also its 2-core has at least three vertices, as is automatic here.

### At most one vertex lies outside the 2-core

Repeated leaf deletion preserves cyclomatic number. Because a nonempty core
remains and the graph is connected, each deleted vertex has degree exactly
one when removed. If r vertices are removed, exactly r edges are removed.
The induced 2-core C consequently has cubic deficit

    3|V(C)|−2|E(C)| = 6−r.

The local inequality applied to V(C) gives 6−r>=5, hence r<=1.
Thus B is its 2-core or its 2-core with one leaf attached directly to a
degree-two core vertex. No longer tree attachment or multiple leaves are
possible. This is a complete pruning rule, not a heuristic search restriction.

### The 2-core is bridgeless

Suppose a core edge is a bridge, with shores U,V. A simple graph of minimum
degree at least two cannot have a bridge shore of size one or two: a
singleton would have degree one, and in a two-vertex shore the vertex not
incident to the bridge would have degree at most one. Both shores therefore
have at least three vertices. Applying the local inequality to both gives

    3|U|−2e(U) >=5,       3|V|−2e(V) >=5.

Their sum is the deficit of C plus two for the bridge, at most 6+2=8,
a contradiction. Hence C is bridgeless. A connected bridgeless graph of
maximum degree three has no cut vertex: distinct components after deleting
a cut vertex would each need at least two incident edges to avoid a bridge,
requiring degree at least four. Thus C is also 2-connected.

For twelve vertices and fifteen edges, the cyclomatic number is four.
In the core, sum(deg(v)−2)=2(4−1)=6. Exactly six core vertices have degree
three; all others have degree two. Suppressing the maximal degree-two paths
therefore gives a connected cubic multigraph on six vertices and nine edges.
It is bridgeless, and has no loop, since a loop at a cubic kernel vertex
would make its one remaining edge a bridge. Suppression is used only for
enumeration; all original lengths are restored before cycle or cut tests.

The at-most-one-leaf result means the core has order eleven or twelve.
Accordingly there are exactly five or six subdivision vertices allocated
among the nine kernel edges. In the eleven-vertex case, every possible
attachment site of the single restored leaf is a degree-two core vertex.

## 2. Exhaustive kernel and length generation

`classify.py` generates all labeled cubic multigraphs on six vertices by
remaining-degree recursion. At vertex i it chooses every possible loop
count, then every allocation of the remaining degree to later vertices,
respecting their remaining degrees. Edges to earlier vertices are already
fixed. Thus each labeled multigraph is generated exactly once, including
loops and parallel edges. Connectivity is tested explicitly.

The counts are:

| Stage | Count |
|---|---:|
| Labeled cubic multigraphs, connected or not | 4,720 |
| Connected labeled cubic multigraphs | 3,550 |
| Connected kernel isomorphism classes | 17 |
| Bridgeless kernel classes | 5 |

Kernel isomorphism uses exact individualization and refinement. Neighbor
multiplicities into every current color class refine the partition. When
it is not discrete, every vertex of a chosen nonsingleton class is tried
as a singleton; the least resulting full adjacency matrix is retained.
Consequently refinement equality alone is never treated as isomorphism.
The same method later classifies the restored simple graphs and returns
an explicit raw-to-representative vertex map.

For each of the five bridgeless kernels, enumerate every weak nine-part
composition of five or six. Add one to obtain the edge path lengths.
Lengths of consecutive identical parallel edges may be required to be
nondecreasing, because permuting such indistinguishable edges does not
change the expanded graph. Every expanded isomorphism class is still
represented. Every kernel circuit is enumerated, including loops and
two-edge circuits on parallel edges. Reject an assignment if a circuit's
restored length is 1,2,3,4,8. Lengths one and two exactly detect an
unsubdivided loop, a twice-traversed single subdivision, or duplicate unit
parallel edges; the expanded simple-graph check is also performed directly.

The source kernels and their fully enumerated results are:

| Kernel ID | Description | Length assignments | Cycle-free order-eleven cores | Cycle-free order-twelve cores |
|---|---|---:|---:|---:|
| K6-11 | Triangular prism | 4,290 | 0 | 54 |
| K6-12 | K3,3 | 4,290 | 0 | 78 |
| K6-15 | One parallel pair | 3,003 | 0 | 2 |
| K6-16 | Three parallel pairs | 1,432 | 0 | 0 |
| K6-17 | Two parallel pairs | 2,083 | 0 | 0 |
| Total | | 15,098 | 0 | 134 |

These counts concern this enumerator's kernel-normalized labels. They are
not counts of all labeled twelve-vertex graphs. No eleven-vertex core
survives, so the leaf-restoration branch contributes no final graphs.

## 3. Final graph checks and representatives

For every one of the 134 raw graphs, a separate simple-graph DFS enumerates
its entire simple-cycle spectrum and checks that 3,4,8 are absent. All 4,095
nonempty vertex subsets are considered by an independent induced-edge-count
recurrence; every subset of size at least three passes the local inequality.
The exact canonicalizer partitions the 134 graphs into ten classes.

The following table gives one kernel-length presentation for each class.
The length tuple uses the corresponding kernel's edge order in
`classification.json`; all entries are path lengths, not subdivision counts.

| Representative | Kernel | Nine path lengths | Raw graphs in class |
|---|---|---|---:|
| B12-01 | K6-11 | 1,1,1,1,1,3,1,3,3 | 6 |
| B12-02 | K6-12 | 1,1,1,1,2,3,2,1,3 | 36 |
| B12-03 | K6-11 | 1,2,1,1,1,3,1,2,3 | 12 |
| B12-04 | K6-11 | 1,2,1,1,1,2,1,2,4 | 12 |
| B12-05 | K6-11 | 1,1,2,1,1,3,2,1,3 | 6 |
| B12-06 | K6-11 | 1,2,1,2,1,2,1,3,2 | 6 |
| B12-07 | K6-11 | 1,1,1,1,1,2,1,3,4 | 12 |
| B12-08 | K6-12 | 1,1,2,1,3,1,3,2,1 | 36 |
| B12-09 | K6-15 | 1,1,4,1,2,1,2,2,1 | 2 |
| B12-10 | K6-12 | 1,2,2,2,1,2,2,2,1 | 6 |

Six classes are subdivisions of the triangular prism, three of K3,3, and
one of the kernel with a single parallel pair. The last class is the only
one without a five-cycle. Every class has six degree-two sites. For transfer
purposes, choose any three as incoming sites and the other three as outgoing
sites, then all six incoming permutations. This gives 20*6=120 raw templates
per shape, or 1,200 new order-twelve templates before signature deduplication.
Some assignments may fail extra ambient conditions; including all of them
is safe for an exhaustive obstruction test because it enlarges the family.

## 4. Reproduction and evidence boundary

Run:

    python3 -I research/twelve_blocks/classify.py

This writes `classification.json` and `representatives.json` beside the
script. The local run completed in approximately 1.23 seconds. The exact
result data, rather than runtime, determine the certificate.

An independently authored checker and audit are separate files in this
directory when available. This classification establishes only the local
family just stated. It does not prove that a larger block has a dyadic cycle,
that every counterexample has one of these regions, or that suppressing a
kernel preserves dyadic lengths without its recorded edge weights.
