# A minimal region away from one prescribed terminal

Let $B,H,x,y$ be the [minimum and actual return region](../../boundary034/rotations/BRIDGE.md)
under a hypothetical failure. Write $D$ for total deficit from
degree three. Use the family in [the enlarged selection](../powers/SELECTION.md)
where a vertex-proper subgraph of $H$ with three degree-two ports
and other degrees at least three requires an actual exterior tree
in $B$, but may omit other incidences.

**Theorem.** For either prescribed terminal, say $x$, the graph
$H-x$ contains such a region $F$ with all these properties.

* $|F|\ge7$, its three ports are independent, and every neighbor
  of a port has degree three in $F$. Vertices of degree at least
  four in $F$ are independent.
* Every subgraph of $F$ on at least four but fewer than $|F|$
  vertices has $D\ge4$.
* Adding a center joined to the ports gives a 3-connected graph.
  Deleting any three vertices of it leaves at most one component
  of order greater than three.

This is a choice in the actual graph, separate from minimizing
the order of a repaired graph. In particular it imposes no
minimum size condition on a repaired candidate.

## An exterior tree from the omitted terminal

By [subgraph minimality](../../boundary039/minimum/README.md#subgraph-minimality-while-keeping-the-return)
every nonempty subgraph of $H-x$ has $D\ge3$. Consider **any**
such subgraph $A$ of order at least three with equality. It is
connected by the same inequality on each component. A leaf could
be peeled, decreasing deficit. Thus there are exactly three
degree-two ports, with all other degrees at least three. No
omitted edge of $H[V(A)]$ touches a port, since adding it back
would give $D\le2$.

Each port except possibly $y$ has a neighbor outside $V(A)$ in
$H$. Each component of $H-V(A)$ meeting such a port contains
$x$ or $y$. Otherwise add this component with all its edges to
$A$, including all edges between the two. Its vertices have all
their incidences in $H$ and hence degree at least three, and a
port gains an edge. This contradicts $D\ge3$ since **$x$ is
still omitted**.

Use the components containing the omitted terminals, joined by
the actual $x$–$y$ return in $B$. If $y$ belongs to $A$ it is
itself a port, reached by that return. Attach each other port
by just one edge to the indicated components. This construction
is connected even when both omitted terminals belong to the
same component. Taking a minimal tree through the ports gives
exactly the required leaves with all other vertices outside
$A$. The argument does not assert an automatic exterior tree
for subgraphs containing both terminals.

## Minimizing below the three-deficit threshold

Deleting $x$ gives $D(H-x)\le3$, hence equality. Also $|H|\ge5$,
since in order four the completion would be $K_4$ and $H$
would contain a four-cycle. Choose a subgraph $F$ of $H-x$ of
order at least four and deficit three minimizing order, then
edge count. The preceding construction applies. This proves
the subgraph bound at once. An edge joining two vertices of
degree at least four could be deleted without changing deficit,
so no such edge exists.

By [the completion lemma](../powers/SELECTION.md#the-completion-is-automatic)
the centered graph $J_F$ is 3-connected. If two ports are
adjacent, [one deletion](ADJACENT.md#one-deletion-and-its-forced-costs)
leaves a smaller region of deficit three which is not a
triangle. It has order at least four, a contradiction. This
step uses only the first, structural part of the deletion
argument. Independent ports need at least two other vertices,
so $|F|\ge5$. Deleting a port with a neighbor of degree at
least four would leave at least four vertices and deficit at
most three. Thus all neighbors of ports are cubic in $F$.

Suppose deleting a set $S$ of three vertices in $J_F$ leaves
two components of order greater than three. If the center
survives, choose one such component $U$ away from it. Then
$U$ contains no port. If the center was deleted, choose one
of the large components containing at most one port. Keep
$U$ together with those vertices of $S\cap V(F)$ having at
least two neighbors in $U$, using all edges available in
$F$ on the retained vertices. Each omitted separator vertex
of $F$ costs at most one incidence in $U$, each retained
one has deficit at most one. The cost including old ports
in $U$ is at most three in either case. This contradicts
minimality since the retained order is at least four and
another large component still has omitted vertices of $F$.

## The smallest possible patterns

On $T=V(F)$ minus its three ports draw an auxiliary edge for
each port joining its two neighbors. These three edges form a
simple graph $M$ by four-cycle exclusion. Thus $|T|\ge3$.
Every vertex touched by $M$ has degree $3-d_M(v)$ in $F[T]$.
If $|T|=3$, this requires three degrees one, impossible.
This proves the order bound.

In order seven exactly two patterns remain as possibilities.

1. For a star $M$ the graph $F[T]$ is the triangle on the three
   leaves with the center isolated.
2. For a path $M=1234$, the degrees in $F[T]$ are $2,1,1,2$.
   Thus $F[T]$ is the path with internal vertices $1,4$. The
   option with edges $13,14,24$ creates a four-cycle through
   the port on $12$, so the edges must be $12,14,34$.

Indeed the remaining type for $M$ is a triangle and an isolated
vertex. The latter would need all three other neighbors in
$F[T]$, creating a four-cycle via a port.

The simple path lengths within $F$ for any pair of ports are
$[2,6]\cap\mathbb Z$, except for the two outer ports of type 2
where they are $[3,6]\cap\mathbb Z$. To check type 1 write $u$
for the center and $a_i$ for its leaves in $M$, with port $p_i$
on $ua_i$. Between $p_1,p_2$ use the interiors
$$
  u,\quad a_1a_2,\quad a_1a_3a_2,\quad up_3a_3a_2,\quad
  up_3a_3a_1a_2 .
$$
In type 2 let $A,B',C$ denote the ports on $12,23,34$.
From $A$ to $B'$ use the interiors
$2,12,143,14C3,214C3$, and reflect for $B'$ to $C$.
From $A$ to $C$ use $14,214,2143,12B'34$.
There is no common neighbor in this last case. Seven vertices
give the upper bound. Consequently a genuine exterior return
for any of these pairs must avoid lengths $1$ through $5$
and $10$ through $13$, as adding a suitable internal path
would yield a simple cycle of length four, eight or sixteen.
For a pair with a common neighbor the forbidden lengths
include six and fourteen as well.

## In the cubic alternative

If $B$ is cubic, order seven **requires type 2**. Moreover the
outer ports $A,C$ in that type admit an exterior return of length
$2^j-2$ with $j\ge3$.

Indeed all four nonports are already cubic in the region, and
each port has just one unused incidence. No two ports can be
joined by an extra edge of $B$ since each pair has a path of
length three in $F$. Thus the three extra edges cross to the
outside. Keep them, keep the ports, and replace the four
nonports by three new vertices $u,v,w$. Use as internal edges
a six-cycle alternating these new vertices with the ports,
and the extra edge $uv$. The smaller graph has deficit one
at $w$ and no other deficit. It must have a dyadic cycle by
the choice of $B$.

The replacement itself has only cycle lengths three, five
and six. The forced cycle must use exactly two of the three
edges to the outside, since the number crossing is even.
Its passage between the ports in the replacement has length
in $[2,5]$. Any such length present in the corresponding old
list would transfer the cycle simply, preserving length. The
only missing possibility is length two for $A,C$ in type 2.
This forces the claimed exterior return, with length two for
the return itself already excluded above.
