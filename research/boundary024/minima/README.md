# Two simultaneous projections from a binary adjacency matrix

This is a written necessary condition on the **cubic** branch of a
[one-deficit minimum](../../../docs/TERMINAL_SELECTION.md). It uses
neither a covering by shortest cycles nor a chosen cycle factor.
Write $G$ for the minimum, $n$ for its order, $g$ for its girth,
and assume $g\ge5$. Assume throughout that it has no simple cycle
of length $2^k$ for $k\ge2$. Every nonempty simple graph of order
less than $n$ with total deficit at most one therefore has such a cycle.

**Theorem.** There exists a nonempty proper vertex set $S$ with
$m=|S|\le(2n+1)/3$ having all the following properties.

* $G[S]$ consists of disjoint induced cycles and possibly isolated
  vertices. At least one cycle is present.
* Link pairs of vertices of $S$ through common neighbors outside
  $S$, using distinct neighbors as middle vertices. Together with
  $G[S]$ these links use **every incidence** at vertices of $S$
  except possibly one.
* On $S$ make two simple graphs with these links as edges in both.
  In $H$ retain the original edges of $G[S]$. In $Q$ replace
  these edges by **all distance-two pairs** on each induced cycle.
  Both graphs have degree three except possibly the same single
  vertex of degree two. Both are connected without bridges.
* Each graph contains a simple dyadic cycle. Every such cycle in
  $H$ must mix ordinary and link edges. Every such cycle in $Q$
  must use two distance-two pairs whose middle vertices are
  consecutive on an induced cycle of $G[S]$.
* The union $F$ of $G[S]$ with the actual two-step links contains
  two **different odd cycles** of lengths $a,b$ at distance $d$
  in $F$, with $a+b+2d\le 2P$ for **each** dyadic length $P$
  occurring in $Q$. The pair can depend on $P$.

In particular if $g=10$, $Q$ has girth at least five and no
8-cycle. Its forced dyadic length $P$ is at least 16. If it is
16, then $F$ has an odd cycle of length 11, 13 or 15. These tests
apply simultaneously to one set $S$. They supply adjacent
conflicts even in graphs with many missing turns.

## Choosing the set and pairing the contacts

Work over the two-element field with the adjacency matrix $A$.
For a nonempty $S$ write $x$ for its indicator column. Choose $S$
of **minimum cardinality** with $Ax$ of Hamming weight zero or one.
There is such a choice. For singular $A$ use a nonzero kernel vector,
and otherwise solve $Ax=e_v$ for any coordinate $v$. Since
$x^T A x=0$, the possible exceptional coordinate of $Ax$ lies
outside $S$. Thus every vertex of $S$ has zero or two neighbors
there. The assertion about induced components follows.

At each vertex $z$ pair its neighbors from $S$ if it has two.
If there is an exceptional $z$, it has either one or three neighbors
in $S$. Leave one unmatched there, pairing the other two when
present. All choices work. Create an edge of $Q$ for each pair
and label it by $z$. Different labels give different pairs since
$G$ has no four-cycle. The labels in $S$ give precisely the
distance-two pairs. The others give the two-step links. Each
label is used at most once and a label never equals an endpoint
of its own edge. If $\epsilon=|\operatorname{supp}(Ax)|$, then
$$
       3m-\epsilon=2|E(Q)|\le 2n .
$$
Every vertex of $S$ uses all three incidences, apart from the
single possible omission. This proves the degree and size bounds
and in particular $m<n$. For $H$ the same conclusions hold,
since the two cycle edges at each nonisolated vertex replace
its two distance-two pairs. No link duplicates an original edge
by triangle exclusion.

## Why a minimum choice gives no bridge

For $\varnothing\ne T\subsetneq S$, the vector $A\mathbf 1_T$
is the sum over the binary field of the coordinate vectors indexed
by labels of edges of $Q$ crossing from $T$ to $S\setminus T$,
plus the coordinate vector of the exceptional row if its omitted
neighbor is in $T$. Indeed a complete pair within $T$ contributes
twice to the same coordinate. Hence a cut of size at most one
would give a smaller admissible set by taking the side avoiding
the omitted neighbor, either side if there is no omission.
This proves the assertion for $Q$.

Every distance-two edge of $Q$ lies on a cycle of distance-two
edges. In $H$ the corresponding ordinary edges likewise lie on
cycles. Each link has an alternative route in $Q$ using other
edges. Replacing distance-two edges by their two ordinary edges
gives a walk in $H$ still avoiding this link. The same expansion
gives connectivity of $H$.

## What the forced cycles actually give

Minimality supplies a dyadic cycle in both smaller graphs.
In $H$, expanding the links of a simple cycle is always simple,
since the middle vertices lie outside $S$ and are distinct.
A cycle of length $L$ with $j$ links gives length $L+j$.
Thus if $L$ is dyadic then $0<j<L$.

In $Q$, expand each edge to its two-step path in $G$, including
the distance-two pairs. For a simple cycle of length $L$ this
gives a closed walk of length $2L$ simple in the bipartite double
cover of $F$. In fact mark the vertices of the cycle by bit zero
and the middle labels by bit one. No vertex repeats within
either list before closure. In particular a return to the same
vertex in $G$ before closure must be across different bits.

For dyadic $L$ the projection must repeat a vertex $z$, as a
simple projection would be a dyadic cycle of $G$. Thus $z$ is
both a vertex of the $Q$-cycle and the label of an edge of that
cycle. The latter puts $z$ on an induced cycle of $G[S]$, proving
that at least one such component exists. At $z$ there is at most
one link in $Q$, so at least one of the two incident cycle edges
is a distance-two pair. Its label is adjacent to $z$ in $G[S]$.
This proves the adjacent-conflict condition. Conversely adjacent
labels on the same induced cycle do force a repetition under
projection, because each is an endpoint of the other's pair.

As in the [double-cover argument](../../boundary005/bipartite/README.md),
the two arcs between the repeated occurrences project to odd
closed walks, each containing an odd simple cycle. The cycles
cannot have identical edge sets. Otherwise both lifts of every
edge of that odd cycle are traversed. Those lifts already form a
single simple cycle of twice an odd length, which cannot be
contained in the simple cycle of dyadic length $2L$ in the cover.
If the two odd cycles are disjoint, the projected walk must also
travel between them in both directions, costing at least $2d$
additional edges. This gives the claimed inequality with $P=L$.

In particular every dyadic $P$ in $Q$ is strictly larger than the
odd girth of $F$. For arbitrary $L$ a projection is either a
simple cycle of length $2L$, or the two odd closed walks each
have length at least $g$. Thus $Q$ has girth at least
$\lceil g/2\rceil$. At $g=10$ the odd girth bound excludes 8,
and at $P=16$ the shorter odd cycle has length at most 15.

## Scope of the reduction

Even without minimizing $|S|$, every nonempty solution with
$|\operatorname{supp}(Ax)|\le1$ satisfies the same cycle and
size conclusions for every possible pairing. Only the assertions
about connectivity and bridges used that minimization. In
particular we can demand that the induced cycles avoid any one
prescribed vertex $v$. For invertible $A$ use $Ax=e_v$. For
singular $A$, the alternating matrix has even rank, as follows
by isolating one nonsingular two-by-two alternating block at a
time by a change of basis. The order is even by cubicity.
Thus the kernel has dimension at least two and has a nonzero
vector with coordinate $v$ zero. This avoidance describes the
induced cycles only. The vertex $v$ can still label a link.

The obstruction left here is to obtain a dyadic cycle of $Q$
avoiding all adjacent conflicts, or use their simultaneous presence
to force a dyadic cycle by a different route. The simple cycle
upstairs in the double cover alone does not settle this.
