# Many five-edge shores force many four-edge shores

Continue in a [primitive cubic graph](README.md) $Q$. Let
$S\subseteq V(Q)$ have $n>0$ vertices and $b$ outgoing edges.
Take $p$ pairwise disjoint four- or five-edge shores wholly
inside $S$. Their orders and separations are arbitrary. Let
$r$ be the largest number of disjoint four-edge shores inside
$S$ each containing a chosen shore and meeting each chosen
shore wholly or not at all.

**Theorem.** For every $\epsilon>0$ there are $\delta>0$ and
$N<\infty$ such that if $n\ge N$, $p\ge\epsilon n$ and
$$
                           b+r\le\delta n ,
$$
the graph $Q[S]$ contains a simple dyadic cycle.

In particular a large dyadic-free region with small boundary
and linearly many disjoint five-edge shores has linearly many
disjoint four-edge shores containing them. In a cyclically
5-edge-connected cubic graph this is impossible. There is no assumption on the graph
induced by uncovered vertices. For a mixed collection
the test is useful when the number of four-edge shores is small,
since any chosen four-edge shore already counts towards $r$.

In a cyclically 5-edge-connected cubic graph, for a whole
graph or an induced region with $b=o(n)$ and no dyadic cycle,
only $o(n)$ vertex-disjoint pentagons are possible.
Indeed a pentagon has no chord in a sufficiently large such
graph. A chord would leave at most three outgoing edges from
a five-vertex set with nonsingleton complement. Thus every
pentagon gives a five-edge shore. Every four-edge shore has
cycles on both sides, so $r=0$. Even the **total** number of
pentagons is $o(n)$, since a maximal disjoint family meets
every pentagon and only a bounded number pass through any
given vertex in a cubic graph.

## Repairing the terminal cuts

We prove the claim by excluding a sequence with $n\to\infty$,
$p\ge\epsilon n$, $b+r=o(n)$ and no dyadic cycle in $Q[S]$.
Existence of uniform constants follows by taking $N\to\infty$
and $\delta\to0$ if the theorem fails.

If there are one to three vertices outside $S$, enlarge $S$
to the whole graph. This increases the maximum packing count $r$
by at most three.
Indeed any additional disjoint four-edge shores not previously
eligible must meet the added vertices. We will restore this
omission in the path argument.

Contract the chosen shores to marks. If there is an exterior,
contract it to one further mark $z$. For a whole graph take $z$
to be any chosen mark. Use the resulting loopless multigraph $G$
and call the set of marks $T$. Every cut separating marks has
size at least four, by lifting its sides to $Q$. The exterior
need not be connected. We use its contraction only as a formal
identification and discard $z$ before lifting any path.

Consider the inclusion-minimal vertex sets $A$ in $G$ that
miss $z$, contain a mark and have exactly four edges out.
They are disjoint. If two distinct such sets have a common
mark, submodularity of the edge boundary gives size four for
both intersection and union, contradicting minimality. If
they have no common mark and intersect, use instead
$$
 d(A-B)+d(B-A)\le d(A)+d(B)
$$
for the edge boundary $d$, obtained directly by counting edges.
Both differences separate marks and again have size four.
Each minimal set lifts to a four-edge shore in $S$ containing
a chosen shore. Each side contains a full mark of order at
least four, so the [port and connectivity facts](README.md)
apply. Thus there are at most $r$ such sets.

Add an auxiliary edge from a mark of each such set to $z$.
Every cut separating marks now has size at least five.
Indeed the side of an original four-edge cut missing $z$
contains a minimal set. No larger cut can decrease.

Now apply the [five-edge terminal theorem](FIVE.md).
All unmarked vertices still have degree at most three.
We obtain a connected even subgraph spanning the marks.
Each unmarked vertex it visits has degree two there.

## Removing every auxiliary use

Call $z$ and all marks incident to auxiliary edges exceptional.
There are $O(1+r)$ such marks. Their total degree, even before
discarding unused edges, is $O(1+b+r)$ by counting at most five
original edges per chosen mark, at most $b$ at the exterior and
two ends per auxiliary edge.

Take an Euler tour. At each nonexceptional mark in turn cut
the tour there, which gives an outside matching of its two
or four incidences. Rejoin them in the original shore by
disjoint simple paths preserving a single circuit. At degree
two this uses connectivity and at degree four the two available
pairings by 2-connectivity. Later operations can reverse
segments while leaving their unordered pairs unchanged.
Exceptional marks need no internal realization.

Erase all occurrences of exceptional marks from this trail.
Every auxiliary edge disappears. The remaining portions lift
to at most $O(1+b+r)$ disjoint simple paths inside $S$,
allowing singletons. In this operation expand the chosen paths
at each good mark **even if the preceding and following links
were both erased**. Every good mark then contributes at least
one vertex. The paths are simple and disjoint because the
interiors at the good marks were disjoint, each visited unmarked
vertex has degree two on the tour, and all other surviving edges
are original. Undoing the optional initial enlargement removes
at most three vertices from this packing and adds at most three
path fragments.

This leaves $o(n)$ disjoint simple paths covering at least
$p-o(n)$ vertices in the original region. By the
[local path theorem](../../boundary048/local/REDUCTION.md#uniformity-and-applications)
this is impossible with $b=o(n)$ and no dyadic cycle. This
proves the theorem. No cycle of the auxiliary graph was used
as a length witness.

## Larger individual pieces

The theorem also holds if some chosen shores are replaced by
connected pieces of order at least four with six or seven
outgoing edges, **provided** each passes the
[universal routing tests](../ports/README.md) for every
nonempty even subset of its outlets and every outside matching.
Use seven in the exceptional degree accounting. A nonexceptional
mark may now be visited three times and its matching is handled
by the same Euler tour argument using the stated local property.
The cuts, the repair and the required number of disjoint paths
are unchanged.
