# Forced continuations on the shortest cycles

This is a written result. It uses no supplied decomposition.
A turn is a pair of different incident edges. Call an edge or turn
**covered** if it occurs on a shortest cycle. We study which exits are
forced *simultaneously* over all shortest cycles. The
[dyadic path fan](../../../Erdos64/PathFan.lean) is the underlying
intersection principle. We give the proof needed here.

## A restriction at every girth, with no degree ceiling

Let $G$ be a finite simple graph of finite girth $g$. Write $P$
for the greatest power of two strictly below $g$, and assume $G$
contains no simple cycle of length $2P$. Thus $P<g<2P$. Set
$$
                    s=g-P,\qquad d=\lfloor g/2\rfloor .
$$
On every shortest cycle there is a path of length **$s+1$**
along which both overlapping length-$s$ segments have a forced
continuation into the full path. More precisely, every shortest
cycle containing the first segment must use the final edge, and
every shortest cycle containing the last segment must use the first
edge. If the segments are traversed along the path the specified edge
is the immediate continuation at the relevant end.

There is a bounded way to find such a path. Traverse the shortest
cycle in either direction. At any length-$s$ segment with more than
one possible preceding edge on shortest cycles, within at most
$d-s+1$ advances by one edge one encounters the asserted pair
of forced continuations.

### Proof

On each oriented length-$s$ segment, all the pairs of preceding
and following edges seen on shortest cycles agree in at least
one fixed coordinate. Indeed the complementary paths all have
length $P$. If two of them differ at both ends and have disjoint
interiors their union is a simple $2P$-cycle. At a shared internal
vertex their two prefixes are different and so are their suffixes.
Each pair contains a cycle in its union, giving $2P\ge2g$,
impossible. Thus any two pairs agree in some coordinate. Once
two first coordinates differ, the second coordinate is common
to the entire family.

Call a segment left-branching when there is more than one preceding
edge. Its following edge is forced. If the segment one step later
is left-branching as well, the same holds there. Starting with two
cycles with different preceding edges, all the forced extensions
are common to those two cycles. A common path has length at most
$d$, since the two remaining paths are different and their union
contains a cycle of length at most twice their length.
Consequently a run of left-branching segments has length at most
$d-s$. At its end we have a forced following edge and the next
segment has a forced preceding edge, as required. If there is
no left-branching segment but there is right branching, reverse
the cycle. With no branching either way every pair works.

The same reasoning holds for any **nonempty subfamily** of the
shortest cycles, with all continuation tests relative to that
subfamily. The bound is particularly strict when $g$ is close to
$2P$. At $g=2P-1$ no length-$s$ segment can belong to two
different shortest cycles.

## Girth one more than a power of two

Now $g=P+1$. Assume $P\ge4$. At each vertex $v$ form a graph
$T_v$ on its incidences, joining two if their turn is covered.
The preceding result says that every shortest cycle uses an
**isolated edge of some $T_v$**, meaning that these two incident
edges are one another's only covered partners at $v$.
If $v$ is cubic its third edge is therefore uncovered.

A stronger local assertion concerns distance along the cycle.
Each covered edge can branch at only one end, where branching
means having at least two covered partners. If viewed towards
the other end, either the next turn is isolated in its local
graph or the outgoing edge branches and forces the next step
in turn. Thus on every shortest cycle made of cubic vertices
each edge is within $d$ steps along the cycle of a vertex with
an uncovered third edge.

In particular a finite simple cubic graph of girth $P+1$ in
which every edge lies on a shortest cycle has a simple cycle
of length $2P$. This works for all $P$ as above. It differs
from the [girth-six exclusion](../../boundary010/shell/STRICT.md),
which uses a signed graph of hexagons.

## How many uncovered edges and turns?

Suppose $G$ is cubic of order $n$ and girth $g=P+1$ and
contains no $2P$-cycle. Let $I$ denote the number of uncovered
edges and $U$ the number of uncovered turns. Then
$$
          I\ge\frac{n}{2(2^d-1)},\qquad
          U\ge\begin{cases}
               n & g=5,\\
               \displaystyle\frac{3n}{4-3\cdot2^{1-g/3}} & g\ge9 .
          \end{cases}
$$
For instance at girth nine the second bound gives $12n/13$.
Disconnected graphs are allowed. Only shortest cycles in the
whole graph are counted.

Write $z,a,m,f$ for the numbers of vertices with respectively
zero, one, two and three covered turns. There are
$$
          2I=3z+a,\qquad U=3z+2a+m=n+2z+a-f .
$$
Orient each covered edge that branches from the branching end
towards the forced end. Leave all other edges unoriented.
The vertices counted by $f$ have three outgoing edges. At a
vertex counted by $m$, the common edge of its two turns is
its unique outgoing edge. These $3f+m$ oriented edges are
distinct. There are $(2a+3m+3f)/2$ covered edges in all, hence
$$
                            3f\le m+2a.                         \tag{1}
$$

Starting along any oriented edge, continue as long as possible
on oriented edges. On arrival the incoming edge is forced, so
at an $m$ vertex the common edge is indeed the forced continuation.
There can be no arrival at an $f$ or $z$ vertex. The path reaches
an $a$ vertex in at most $d-1$ edges by the run bound. In
particular each vertex outside $z$ has an oriented path to an
$a$ vertex at distance at most $d-1$, allowing distance zero.
Each vertex has at most two incoming edges, so at most
$1+2+\cdots+2^{d-1}=2^d-1$ vertices can reach any one such
destination within that bound. Thus $n-z\le(2^d-1)a$, proving
the claim on $I$.

### The three shared paths at a fully covered vertex

For each of the three exits of each $f$ vertex, send
$2^{-l}$ units to the $a$ vertex where its oriented path ends,
where $l$ is the path length. At most one unit arrives at
each $a$ vertex. Indeed in the reversed tree of incoming
edges each node has at most two children. The branches stop
at $f$ vertices, since those have no incoming edges. One can
unfold the tree with separate copies for different paths.
A node at depth $j$ has capacity $2^{-j}$, enough for the sum
of its children's capacities. The depth bound makes this finite.

Fix one $f$ vertex. Choose a shortest cycle for each of its
three turns. These are three different cycles. For each exit
$i$ the two cycles using it share at least $l_i+1$ edges,
since both have to continue along its oriented path **and**
through the forced turn at the destination. No edge occurs
on all three cycles. To see this, a vertex other than the
starting vertex lying on all three would be joined to it in
each cycle by an arc of length at most $d$. Such arcs must be
identical because $2d<g$. But no initial edge is common to
all three. In particular the three shared paths, counted in
pairs, have disjoint edges.

The symmetric difference of these three cycles has even degrees
and an odd number of edges, so it contains at least one cycle.
Its size is therefore at least $g$. Counting the shared edges
twice gives
$$
              g\le3g-2\sum_{i=1}^3(l_i+1),\qquad
              l_1+l_2+l_3\le g-3 .
$$
When $g=5$ this rules out even one $f$ vertex. Otherwise
the arithmetic-geometric mean inequality gives
$$
              a\ge 3\cdot 2^{1-g/3} f .
$$
Put $c=3\cdot 2^{1-g/3}\le1$. We have $U\ge n-(1-c)f$
and $3f\le U$ by (1). Eliminating $f$ proves the second bound.

## Implications for the one-deficit minimum

Use a [one-deficit minimum](../../../docs/TERMINAL_SELECTION.md)
of girth $P+1$, $P\ge4$. In the cubic case **each uncovered
turn** $x,v,y$ lies on an odd simple cycle of length $Q+1$
with $Q$ a power of two at least $2P$. Delete $v$ and add
$xy$. The edge was absent by girth. This smaller graph has
total deficit one, so a dyadic cycle is forced and uses $xy$.
Replace that edge by $x,v,y$. The lift is simple, and an
uncovered turn rules out $Q=P$, while girth rules out smaller
$Q$. Thus the lower bounds on $U$ count turns requiring this
larger scale, without assuming a partition of the graph.

In the irregular case the local forced-continuation theorem
still holds everywhere. Every shortest cycle must contain
a vertex of degree other than three or a cubic vertex with an
uncovered third edge. **Each uncovered edge** belongs to a
simple cycle of length $Q+1$ with $Q\ge2P$, regardless of
degrees. Indeed contracting that edge creates no parallel
edges by girth. Its merged degree is at least $2+3-2=3$,
and no other degree changes. The forced dyadic cycle in the
smaller graph must use both original endpoints at the
contraction, since otherwise it lifts unchanged. Inserting
the edge yields the claimed simple cycle.
This argument prescribes the edge. It need not prescribe
both turns involving the edge at an adjacent cubic vertex.

These conclusions do not yet force the larger odd cycles to
meet compatibly, or imply an upper bound on the powers that
can occur. The full conjecture remains open.
