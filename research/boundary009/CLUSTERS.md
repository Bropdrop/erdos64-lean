# Overlapping triangles at arbitrarily high degrees

Write $D(B)=\sum_v(3-\deg_B(v))_+$. A dyadic cycle is a simple
cycle of length $2^k$, $k\ge2$. Call a vertex high if its degree
is at least four. This note is a written application of cycle
doubling. The particular partition and counting arguments below are
outside the Lean proof.

**Theorem.** Suppose $B$ is finite nonempty simple, $D(B)\le1$,
and every vertex belongs to a triangle. Either of the following
conditions suffices for a reduction.

1. Distinct high vertices have distance at least four, with no upper
   bound on their degrees or on how many triangles share a vertex.
2. Every high vertex has degree four and lies on two triangles,
   and high vertices are independent.

Then $B$ has a dyadic cycle or there is a strictly smaller nonempty
simple graph $Q$ with $D(Q)\le1$ and no dyadic cycle. Consequently
neither pattern occurs in a minimum failure of the deficit-one
problem. Under the smaller-order comparison, if $B-r$ is dyadic-free,
two distinct neighbors of $r$ in $B$ are joined in $B-r$ by a
simple path of length $2^k-2$.

## The smaller graph

We can assume there is no 4-cycle. Two triangles cannot share an edge.
In both cases high vertices are independent. A vertex on two triangles
is high, so each triangle contains at most one high vertex and each
non-high vertex is on exactly one triangle. This partitions the graph
into ordinary triangles without a high vertex, and groups of triangles
sharing a single high vertex $h$. The latter groups have $t\ge1$
triangles and $2t+1$ vertices. The only edges inside a group are its
triangle edges. An extra edge between leaves of different triangles
would give a triangle sharing an edge with an existing triangle.

Compress each ordinary triangle to one class. In a group choose one
triangle as the central class. If a vertex of degree two occurs among
the leaves, choose its triangle. Make the two leaves of each remaining
triangle a pair class. Take the simple quotient $Q$ on these classes.
There is a single link between a pair class and its own central class,
representing the two edges from its leaves to $h$.

There is no further duplication of links. Every class is a clique.
Two different contacts on both sides would give a 4-cycle. At a
common contact on one side, two edges into a triangle on the other
give a 4-cycle via the third corner. Two edges into a pair would
give a second triangle on its internal edge, unless the common contact
is its own $h$. These arguments also handle contacts between groups.

Every ordinary triangle gives degree three in $Q$, less one if it
contains the possible degree-two vertex. Each pair has degree three,
from its central link and the external edge at each leaf. At a center
put $d=\deg_B(h)$ and let $\epsilon$ indicate whether the degree-two
vertex is one of the chosen leaves. Its degree in $Q$ is
$$
 (d-2t)+(t-1)+2-\epsilon=d-t+1-\epsilon\ge3-\epsilon
$$
since $d\ge4$ and $2t\le d$. Thus $Q$ is smaller, nonempty and has
deficit at most one.

## Lifting every cycle with exact doubling

Consider a simple cycle of length $m$ in $Q$. Use the following
rules for the number of original vertices contributed at a visit.
External links are the actual edges between successive classes.

* In an ordinary triangle the two links have distinct contacts.
  Its direct route contributes two vertices and the detour through
  the third contributes three.
* A pair contributes two vertices. When its central link is absent
  both leaves carry the two used links. When the central link is used,
  choose the leaf **opposite** its used external contact for the edge
  to $h$. This links the two leaves by their internal edge and uses
  the same central vertex $h$ whichever leaf was chosen.
* At a central class the two incident links can use distinct corners,
  contributing two vertices. If both are at $h$, use $h$ just once.
  This is the only way to lose a vertex relative to doubling.

In condition 2 the center has just one link at $h$, namely the link
to the group's one pair. There is no loss. This is the local choice
modeled by [TurnExpansion](../../Erdos64/TurnExpansion.lean).
The port at a pair depends on the other edge of its turn, and at the
central side it is always $h$. Thus the choice works on every turn
without knowing the rest of the cycle.

In condition 1 there are no edges between groups. An edge between
their vertices would put their two high vertices at distance at most
three. The subgraph of $Q$ inside each group is a star, so a cycle
meeting any group visits ordinary triangles too. Between consecutive
ordinary triangle visits cyclically, each nonempty segment of
nonordinary vertices is in a single group and visits its center at
most once. There is therefore at most one loss per segment. For
each loss take the detour in the ordinary triangle immediately
following that segment. These triangle visits are distinct, even
if there is just one ordinary triangle on the cycle. The total
contribution is exactly $2m$.

All classes visited are distinct, every local route is simple, and
the joining edges have the designated endpoints on both sides.
Hence this is a simple cycle of length $2m$ in $B$. In particular
a dyadic cycle in $Q$ gives a dyadic cycle in $B$. If $B-r$ has
none, the cycle necessarily visits $r$. Removing the two incidences
there gives the claimed terminal path, as formalized in
[TerminalOpening](../../Erdos64/TerminalOpening.lean).

This argument requires neither a perfect matching nor a bound on the
cycle length. It leaves open close interactions between different
high vertices in condition 1 and vertices outside triangles in general.
