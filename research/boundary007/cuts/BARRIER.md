# Every admissible matching can be blocked while every matching cut misses every dyadic cycle

Here is a limitation of attempts to turn the
[joint shore constraints](README.md) into a universal contradiction.
This is a written construction. It uses the
[high-girth existence result in packet 006](../../boundary006/matching/HIGH_GIRTH.md).

**Theorem.** For every power of two $d\ge4$ there is a finite connected
bridgeless simple graph of minimum degree at least three with all the
following properties.

1. Its nonempty matching cuts are exactly the nonempty even subsets
   of a specified matching of $d$ edges. In particular there are
   $2^{d-1}-1$ such cuts, with $d/2$ that have pairwise disjoint
   endpoint sets.
2. **No simple cycle meeting any matching cut has power-of-two
   length.** In particular this holds after any recombination of
   internally compatible paths on the two sides of any of these cuts.
3. Every nonempty matching of edges lying on no triangle has a
   positive-gap witness with no selected chord. This includes every
   nonempty subset of the specified matching, even if it is not a cut.
4. There is no dyadic cycle of length at most $2d$. There are
   actual dyadic cycles in the graph, all disjoint in edges from the
   specified matching.

The examples have articulation vertices and contain proper subgraphs
of minimum degree at least three. They do not satisfy global
counterexample minimality.

## The core

Arrange $d$ disjoint pieces in a ring. Of these, $d-1$ are triangles
with two named vertices as left and right terminals. The last consists
of two triangles sharing a single vertex, with one terminal away
from the shared vertex in each triangle. Connect each right terminal
to the next left terminal by an edge. These $d$ new edges are the
**links**. They are a matching, and none lies on a triangle.

A simple cycle in the core is either a triangle or crosses all links.
Indeed the boundary of each piece consists of two links, so a cycle
using one must use both. In the latter case it takes a single simple
path across each piece. In each of the $d+1$ triangles this means one
or two edges independently, using the common vertex as the connection
between the two triangles in the last piece. Therefore the crossing
cycle lengths are exactly
$$
 [2d+1,\ 3d+2]\cap\mathbb Z.
$$
As $2d$ and $4d$ are successive powers of two and $3d+2<4d$,
these are all nondyadic.

For any selection of $s\ge1$ links, choose the two-edge route in
exactly $s-1$ of the triangles. The resulting simple cycle has length
$2d+s$. It contains every selected link and has no selected chord.
Contracting the selected links leaves a simple $2d$-cycle.

## Completing degrees and controlling all other cuts

Every terminal of the core has degree three. Its shared triangle vertex
has degree four. The third corner of each triangle has degree two.
At **each** of these last corners identify it with one vertex of a
separate copy of the packet 006 high-girth graph with parameter
$P=2d$ and lower degree bound three. We use the following conclusions
of that result.

* The graph has girth $P+1$ and contains a simple $2P$-cycle.
* Every pair of vertices lies on a simple $2P$-cycle, so it is
  connected. Every edge lies on a $(P+1)$-cycle, so there is no bridge.
* Every nonempty matching has an induced $(P+1)$-cycle meeting it
  in exactly one edge. Consequently there is no nonempty matching
  cut there, by parity.

Each copy touches the rest of the graph in only one vertex. Thus every
simple cycle lies in one copy or in the core, since going between the
two would repeat that vertex. This proves the degree, connectivity
and cycle-length claims. A nonempty admissible matching containing
an edge in some copy retains the induced witness in that copy.
No outside edge can have both endpoints on that witness. Otherwise
the matching is supported on the links, already handled above.

Finally a matching cut restricts to a cut in each attached copy and
so has no edge there. A triangle has an even number of cut edges and
at most one matching edge, so all its vertices are on the same side.
This makes every piece monochromatic. The links switching colors
around the ring form exactly an even subset. Conversely any such subset
defines a coloring of the pieces, extended constantly onto the copies,
which realizes the desired matching cut. This proves all four assertions.

For a completely elementary variant, attach a copy of the complete graph
on four vertices at each designated corner instead. Its edges all lie in
triangles. No matching cut or admissible matching can meet any of those
edges. This gives assertions 1 through 3 with a C4 in each attached
block. The high-girth result is needed here only to obtain assertion 4
in addition to the other three.

## What the construction rules out

Even perfect knowledge that complementary paths across every matching
cut cannot make a dyadic simple cycle is consistent with a witness for
every choice, at arbitrarily large dimension. In fact, for the $d/2$
blocks obtained by pairing the links, every witnessing cycle for any
nonempty union of blocks traverses **each** block twice. The only
different positive gaps are $2,4,\ldots,d$, one for each selection
size. Thus the distinct-row lower bound is attained exactly.

There is no need to allow complicated or sparse spectra for this
obstruction. Remove any nonempty matching cut. The resulting components
are chains of pieces with attached copies. Each has just two incident
cut edges. Between their attachment points the simple paths follow the
chain, since entering an attached copy would force a repeated vertex.
Their lengths form a full integer interval by the independent triangle
choices. Every crossing cycle uses the entire cut, and the two side
pairings are forced by the chains. The two sets of linkage totals in
[the joint bound](README.md) are each intervals. Their shifted sum
starts at $2d+1$, just beyond a power, and realizes every permitted
positive gap up to $d$. Hence the distinct-label bound cannot universally
force a shortage even for interval spectra and unique pairings.

For the whole $d$-link cut, the paths at fixed total length can also be
counted. There are $\binom{d+1}{s-1}$ distinct crossing cycles of length
$2d+s$. If $s$ links are selected, **every one of these** is a witness.
Many such path choices are compatible on the two sides without producing
one forbidden sum. Any further universal argument along this route
must use additional properties, for example restrictions on the graphs
inside the two sides, or stronger consequences of minimality.
