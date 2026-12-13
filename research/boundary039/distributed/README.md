# Disjoint cycles even when second contacts collide

Use the [distinct-bridge theorem](../../boundary038/metric/CONSEQUENCES.md)
including its return and parity hypotheses in the case of a
longest terminal path. Thus $G$ is a finite simple 3-connected
graph or one with an edge deleted, in the indicated settings,
and is dyadic-free. The host $P$ has $n$ vertices and is a
longest even cycle or the indicated longest terminal path.
Use the span cutoff $a$ and parameters
$$
       5\le a\le\exp(b(\log n)^{1/3}),\qquad
       m=\lfloor n^{c/\log a}\rfloor,\qquad
       M=n\exp(-K(\log a)^2)
$$
from that theorem. We decrease the absolute positive constants
$b,c$ if necessary so that $m^2=o(M)$ uniformly. For instance
take $2c/\log 5<1/2$ and use $(\log a)^2=o(\log n)$.

A full return is a chord or a simple path between distinct
positions of $P$ with interior in an exterior component.
Its bridge is long if the attachment span of that bridge
exceeds $a$. A packing here consists of vertex-disjoint
full returns in **different long bridges**. The two chosen
ends in a component need not realize its whole span.

**Theorem.** For sufficiently large $n$ in this range, at
least one of the following holds.

* There is a packing of size at least $\lfloor m/3\rfloor$.
* There are at least $M/2$ vertex-disjoint simple cycles,
  each contained in a different long exterior component
  together with just one private position of $P$.

In **both** cases $G$ has
$\Omega(m/\log(2+m))$ pairwise vertex-disjoint simple cycles.
In the first case these may all be taken within the union of
the packing and $P$. The bound accounts for all crossing
orders at once. None of the cycle lengths is prescribed.
The [cut consequences](CUT.md) give sufficient conditions
for the first case even with unbounded degrees. A further
[order and close-pair test](BALLS.md) forces the first case
if $|V(G)|\le n^{2-\delta}$ and close inactive pairs are
sufficiently scarce. The [separator test](REPEATED.md) in
the actual graph controls disjoint returns even when multiple
uses of a single bridge are allowed.

## The private positions

Take any inclusion-maximal packing of size $k$, and write $T$
for its $2k$ positions on $P$. Each unused long exterior
component has at most one contact outside $T$. Otherwise
a path through the component between two such positions
extends the packing. Likewise every long chord meets $T$.

Suppose $3k\le m$. Specify $T$ and the at most $k$ exterior
components used in the packing. By the
[combined coverage bound](../../boundary038/metric/CONSEQUENCES.md#counting-the-surviving-positions)
at least $M$ positions touching long bridges lie outside $T$,
have no long chord to $T$, and have no neighbor in any of
the specified components. Each therefore meets an unused
long exterior component $Z_i$. These are different components
for different positions $x_i$, and all contacts of $Z_i$
other than $x_i$ belong to $T$.

Discard the at most two components containing an end of
the possibly deleted edge. Each remaining component has at
least three contacts by 3-connectivity of the original graph,
as deleting two positions cannot separate it from the rest.
Each vertex of the component has degree at least three in
$G$. Discard any such component having a vertex adjacent
to two distinct vertices of $T$. This loses at most
$\binom{2k}{2}$ components, since the same unordered pair
cannot have two common neighbors by four-cycle exclusion.

This leaves a list of size
$$
                    r\ge M-2-\binom{2k}{2}\ge M/2.           \tag{1}
$$
In the graph induced by $Z_i\cup\{x_i\}$ every vertex other
than $x_i$ has degree at least two. Indeed all its missing
neighbors lie in $T$ and there is at most one of those.
The induced graph is connected of order at least two, so
it cannot be a tree, which would have two distinct leaves.
It contains a simple cycle. The $r$ vertex sets used are
pairwise disjoint and avoid $T$. This proves the second case
when $3k\le m$. It does not require the components to have
the same contacts in $T$.

## Arbitrary crossing order in the packing

The next argument works in any finite graph with $k\ge1$
vertex-disjoint full returns, without a minimum degree or
a span requirement. Start with just $P$ and the $k$ paths.
The resulting graph has maximum degree at most three and
cycle rank $k$ for a path, $k+1$ for a cycle. Here the rank
is edges minus vertices plus number of connected components.
Each new path adds one more edge than new vertices.

At any positive remaining rank $r'$ delete vertices of
degree at most one repeatedly. This preserves rank. A component
which is a cycle can be taken and deleted at cost one unit
of rank. Otherwise the remaining nonempty components have
degrees two and three. Suppress degree-two chains to edges,
allowing loops and parallel edges. This yields a cubic
multigraph on at most $2r'$ vertices by the degree sum and
the rank formula. It has a cycle of at most
$2\lceil\log_2(2r'+1)\rceil+1$ edges. A loop or parallel
pair suffices. In a simple cubic graph, if there is no cycle
that short, a breadth-first search to radius
$\lceil\log_2(2r'+1)\rceil$ gives a tree with more than
$2r'$ vertices, impossible.

Expand this cycle back through the chains. It is one simple
cycle, also for a suppressed loop or pair of parallel edges,
since the chains have disjoint interiors and the original
graph is simple. If there are $j$ cubic vertices on it, at
most $j$ edges beyond the cycle edges are incident with
the deleted vertices. Deleting the expanded cycle thus costs
at most $j+1$ units of rank, allowing a whole component to
disappear. Repeat until rank zero. All cycles taken are
vertex-disjoint, and each step costs $O(\log(2+k))$ rank.
This gives $\Omega(k/\log(2+k))$ cycles.

Apply this to $k\ge\lfloor m/3\rfloor$ (or take just that
many returns). Together with (1) this proves the claim.
