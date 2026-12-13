# Intersections of edge-disjoint pentagons

**Theorem.** In a finite simple graph take a nonempty family of
pairwise edge-disjoint pentagons. A shared vertex is one belonging
to at least two members of this family. Suppose each pentagon has
five shared vertices, or four or more in a triangle-free graph.
For one exceptional pentagon it suffices to have at least one
shared vertex.
Then there is a simple cycle of length $2^k$ for some $k\ge2$.

For example, the conclusion holds for any graph with at least
one edge, minimum degree at least three and every edge on exactly
one pentagon. There is no degree ceiling. The argument uses
intersections at vertices, extending the use of two arc lengths
in the [disjoint pentagon calculation](../../boundary010/periodic/README.md).
Here a connection costs zero edges, since consecutive pentagons
literally share a vertex.

## The arithmetic

A ring of $n\ge3$ distinct pentagons has a single common vertex
at each consecutive pair. Assume these contacts are all distinct
and there are no other meetings among the pentagons. Each
pentagon can independently contribute either arc between its
two contacts. The resulting cycle is simple, since only adjacent
arcs meet and they do so only at the joining vertex.

Call a turn near if its contacts are adjacent and far otherwise.
The arc lengths are one or four for near, two or three for far.
With $b$ far turns the lengths are precisely
$$
                n+b+3x+y,\qquad 0\le x\le n-b,\quad 0\le y\le b .
$$
Suppose $n-2$ consecutive turns alternate near and far, in either
phase. Then
$$
      \lfloor(n-2)/2\rfloor\le b\le\lceil(n-2)/2\rceil+2 .
$$
For $n\ge6$ we have $b\ge2$, so the lengths include all integers
between $L=n+b$ and $U=4n-b$. For $n=6$ one has $b\le4$,
and for $n\ge7$ one has $b\le(n+3)/2$. Thus $U-2L=2n-3b$
is at least $-1$, sufficient for a power of two.

The small cases follow directly from the same expression.

| $n$ | $b$ | An attained power |
|---|---|---|
| 3 | 1, 2, 3 | 8 |
| 4 | 1, 2, 3 | 8 |
| 5 | 1, 2, 3, 4 | 16 |

For $n=5,b=1$ use $x=3,y=1$, and for $n=4,b=1$ use
$x=1,y=0$. At $n=3,b=1$ use $x=y=1$. All other rows
with $b\ge2$ follow by the interval calculation. The sole
unresolved case in this step is $n=3,b=0$.

## A longest chain without extra meetings

Assume no dyadic cycle exists. Any two of the pentagons have
at most one common vertex. Indeed between two such vertices
each has an arc of length one or two. Two length-one arcs
would share the edge, and two length-two arcs would give a
square, since the middle vertices differ by edge-disjointness.
If one length is one and the other two, take the complementary
three-edge arc of the latter with the single edge, again a square.

Choose a longest list $C_0,\ldots,C_t$ of distinct pentagons
starting at the exception if present, otherwise anywhere,
subject to these rules.

* Consecutive members intersect, and nonconsecutive members
  are disjoint.
* At each internal member $C_i$ take a near turn for odd $i$
  and a far turn for even $i$.

The first member has a shared vertex, so $t\ge1$. At $C_t$
choose a shared vertex $x$ at the required distance from its
arrival vertex $v$. There are two positions at this distance
and at least one is shared. A different pentagon $D$ through
$x$ cannot be in the list, by the intersection rules. It must
meet some earlier $C_j$, $j<t$, or we could extend. Take the
largest such $j$. The list $C_j,\ldots,C_t,D$ is now a ring as
above. Even if $j=t-1$ its three contacts are distinct, since
$x\ne v$ and any two pentagons meet only once. All turns except
at $C_j,D$ have been prescribed.

Thus each possible exit leads to the exceptional case $j=t-1$
and all three turns near. The three contact vertices then form
a triangle, ruling out the triangle-free case. Otherwise both
neighbors $x_1,x_2$ of $v$ on $C_t$ are shared. The two new
pentagons $D_1,D_2$ are distinct since neither can meet $C_t$
twice. Let $y_i$ be the contact of $D_i$ with $C_{t-1}$.
These contacts are neighbors of $v$ on $C_{t-1}$, and
$x_i y_i$ is an edge of $D_i$.

If $y_1=y_2$, the edges $x_1y_1,y_2x_2$ and the two edges
from the $x_i$ to $v$ give a square. Otherwise take the
three-edge arc avoiding $v$ between $x_1,x_2$ on $C_t$ and
likewise between $y_1,y_2$ on $C_{t-1}$. They are disjoint
since those pentagons meet only at $v$. The two edges $x_i y_i$
complete a simple eight-cycle. This proves the theorem.

## A bound for every subfamily

In a triangle-free graph without dyadic cycles, any nonempty
family of pairwise edge-disjoint pentagons has at least one
member with two vertices private to it. In fact if all members
have at least one shared vertex then at least two members have
two or more private vertices. Otherwise one exception in the
theorem would suffice. Removing a member with two private vertices
and iterating down to the last pentagon shows that $m\ge1$
such pentagons use at least $2m+3$ distinct vertices. This
counts the vertices in the union even when several pentagons
pass through a common high-degree vertex.

The shared-vertex assumption cannot simply be inferred from
minimum degree three. The third edge at a cubic vertex can
leave its only pentagon.
