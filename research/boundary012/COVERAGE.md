# Forcing compatible shortenings from overlapping arcs

**Chord theorem.** Let $C$ be a simple cycle of length $3M$ in a
simple graph, $M$ a power of two. Mark every vertex of every arc of
$C$ whose ends are joined by a chord and whose length in edges is
$1+2^j$ for some $j\ge0$. Include both ends of each arc. Either
orientation is allowed. If at most **two** vertices remain unmarked,
the graph has a simple cycle of power-of-two length at least four.

No disjointness condition is imposed on the arcs. Crossings and
overlaps are allowed, as are extra edges and vertices of high degree.

**Sharpness.** For $M\ge2$ partition all but three successive
vertices of a $3M$-cycle into $M-1$ consecutive triples. Join the
first and third vertex of each triple by a chord. A simple cycle
either uses both alternatives on one triple, giving a triangle,
or goes around the ring using one alternative per triple.
In the latter case the length belongs to $[2M+1,3M]$. Exactly
three vertices are unmarked, since the opposite orientation of a
chord would require $3M-3$ to be a power of two. This example has
degree-two vertices.

## A general bound including paths outside the cycle

Let $m\ge3$ be odd and let $C$ have length $mM$. Assume no simple
cycle in the graph has odd part smaller than $m$. Consider any
family of proper arcs, each with a specified simple replacement
path between its ends, using no cycle edge and with interior
outside $C$. Call the saving in edge count $w$. Permit two types.

1. A chord with saving one. Call this a triangle arc.
2. A power-of-two saving $w\ge4$ with replacement length at most
   $w/2-1$.

Require that replacements for **vertex-disjoint** arcs have disjoint
interiors. No compatibility is required for overlapping arcs.
Let $U$ be the union of the vertex sets of the arcs.

**Theorem.** We have $|U|\le3(M-1)$. If there are only chords and
no triangle arcs in the family then
$$
                         |U|\le\tfrac52(M-1).                  \tag{1}
$$

This implies the chord theorem. In a failure its minimum odd part
would be three. A chord saving two would already give a four-cycle
via its three-edge arc. Every chord of saving $w\ge4$ satisfies the
length bound.

One may also mark every arc of length $2+2^j$ for $j\ge3$ whose
ends have a common neighbor outside $C$ with at most three neighbors
on $C$. Two such paths on vertex-disjoint arcs cannot have the same
middle vertex, since that would require four different neighbors
on $C$. These marks can be combined with the chord marks without
any global degree ceiling.

## Proof

Any single replacement gives a simple cycle on closing along the
complement. A collapse to two edges would require a chord which
was a cycle edge. Hence $w<M$, since otherwise $M\mid w$ and the
new length would be a smaller positive multiple of $M$. Every
allowed arc therefore has length strictly below half the circumference.
For a triangle arc this uses $M\ge2$. Otherwise the arc has length
at most $3w/2-1$ with $w\le M/2$.

First take a finite subfamily covering $U$, possible since $C$ is finite.
Retain an inclusion-minimal subfamily covering the same $U$.
Each arc has a private vertex. Order these vertices cyclically.
Only consecutive arcs can meet, since each arc is confined between
the preceding and following private vertices, both excluded. With
at most three arcs the ordering assertion is automatic.

Form a conflict graph on the retained arcs. Join two if they
share a cycle edge, or if they share a vertex and neither replacement
is a chord. Thus its components are paths, including singletons,
or there is one cycle using the entire list. In the cyclic case
the union covers every vertex of $C$. In fact each gap between
consecutive private vertices is covered by the two corresponding
meeting arcs. They cannot meet around the other side past another
private vertex.

Any independent set gives simultaneous changes. The arcs have
disjoint edges, and if two share a junction at least one replacement
is a chord. All replacement interiors are disjoint. A two-edge
collapse using two replacements is impossible since two arcs shorter
than half the circumference cannot cover $C$. Unchanged edges fill
the gaps as fixed paths. Thus every subcollection produces a
simple cycle. For the [Lean formulation](../../Erdos64/DetourRing.lean)
label each arc and its replacement by the same index, omitting the
last vertex of each, which belongs to the next path.

Every independent set has total saving below $M$. Otherwise
[weighted selection](ARITHMETIC.md) gives a nonempty subsum
divisible by $M$, and [descent](../../Erdos64/OddDescent.lean)
gives a shorter positive multiple of $M$, contradicting the
minimum odd part. Write weight for total saving in what follows.

Two triangle arcs cannot conflict. Sharing an edge would give a
four-cycle using the two chords and the nonshared edges of their
three-edge union. Identical arcs have already been removed.
Thus in any nonsingleton component, each triangle arc shares at
least two vertices with a nontriangle. It adds at most one vertex
to the union of the nontriangles. Each nontriangle covers at most
$3w/2$ vertices. Consequently a nonsingleton component of weight
$W$ covers at most $3W/2$ vertices.

In a path component let $A$ be the maximum weight of an independent
set. Alternating along the path gives $W\le2A$. Even a singleton
triangle costs only $3A$ covered vertices. Independent sets in
distinct components combine, so in the path case the total coverage
is at most three times the combined maximum weight, at most $3(M-1)$.

A cyclic component is impossible. Remove an arc of least weight
$u$. Both alternate sets of the remaining path have weight a
multiple of $u$ below $M$, hence at most $M-u$. It follows that
$W\le2M-u$. The coverage would be strictly less than $3M$,
contradicting full coverage of $C$. Divisibility here prevents the
rounding loss on odd cycles of overlaps.

Finally, for (1) every component is a path of chords of weight
at least four each. Each arc covers $w+2$ vertices and after the
first shares at least two with the previous arc. Thus a component
covers at most $W+2\le2A+2\le5A/2$ vertices. Summation proves (1).

## A degree consequence

Suppose $C$ has length $3M$ in a triangle-free graph of minimum
degree at least three. In the absence of a dyadic cycle, at least
$(M+5)/2$ vertices lie outside **all** the specified chord arcs
by (1). Each has at least one further incidence. If $b$ edges
leave $C$ and $z$ chords have **neither** cyclic distance of the
form $1+2^j$, then
$$
                         b+2z\ge (M+5)/2 .
$$
In particular a Hamilton cycle of this length requires at least
$\lceil(M+5)/4\rceil$ such chords. Forcing enough of the remaining
incidences to give compatible savings is a further problem.
