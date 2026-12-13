# Forcing the choice of lengths from detours on one shortest path

A geodesic $X=x_0\ldots x_n$ is a shortest path in a finite
simple graph $G$. Write $D_i$ for $1\le i<n$ for the
maximum of the following distances.

1. From $x_{i-1}$ to $x_{i+1}$ after removing $x_i$ and
   optionally **one arbitrary further vertex** other than
   those two endpoints.
2. When $i+2\le n$, from $x_{i-1}$ to $x_{i+2}$ after
   removing $x_i,x_{i+1}$.

Disconnection gives infinite distance. Distances count
edges. A dyadic cycle means a simple cycle of length $2^j$
for $j\ge2$.

**Theorem.** For every fixed $C$ and all sufficiently large
$n$ in terms of $C$, if
$$
                         \sum_{i=1}^{n-1}D_i^2\le Cn,
$$
then $G$ contains a dyadic cycle. In fact the [first moment theorem](TRANSFER.md) proves
the same result under just $\sum_i D_i\le Cn$.
There is no requirement on vertices near the geodesic,
their degrees, or the order of $G$ relative to $n$.

This removes the neighborhood condition in the
[earlier geodesic theorem](../../boundary041/corridor/README.md)
and allows unbounded individual costs. Only the surviving
vertices **on** the axis have to stay connected in the
limit. For example the auxiliary paths can consist mostly
of degree-two vertices. Nor do we assume that distinct
detours can be used simultaneously. The construction derives
compatible changes and contacts even when the detours overlap.

## The finite certificate needed for a contradiction

Here is the slightly more general version. There cannot be
a sequence of dyadic-free graphs with geodesics of lengths
$n\to\infty$ and subgraphs $H$ of order $O(n)$ containing
the geodesic, such that the $D_i$ **measured in $H$** are
tight at a uniform random interior index. This means that
for every $\epsilon>0$ there is a finite $b$ for which at
most $\epsilon n$ indices have $D_i>b$ for all sufficiently
large members of the sequence. No connectivity after deletions
is required at exceptional indices.

Indeed write $a_i,b_i$ for the maxima in 1 and 2 respectively
in $G$, with $b_{n-1}=0$. If $\sum_i(a_i^2+b_i)=O(n)$,
keep the axis and choose at each $i$ a shortest bypass
in 1 avoiding just $x_i$. For every internal vertex of this
bypass keep another bypass avoiding that vertex as well.
The first or one of the alternatives survives every allowed
deletion, so the total length needed here is at most $a_i^2$.
Keep also one path of length $b_i$ when required. Their union
has order $O(n)$ and the recorded distances remain bounded
by the same $a_i,b_i$. Tightness follows by counting the
indices above any fixed threshold. The displayed hypothesis
of the theorem suffices.

## A stationary graph with a protected axis

Suppose the more general version fails. Keep the axis
component of each $H$. Use [the layer sampling argument](../../boundary041/corridor/LIMIT.md#sampling-the-layers)
with these graphs. Label levels by distance from $x_0$,
put the axis vertex first in each level it meets and shift
by a uniform index in $[0,n]$. Each shifted level has
expected size $O(1)$. Diagonal convergence of finite
window probabilities and the first moment bound give
a stationary law of graphs on finite levels indexed by
$\mathbb Z$. Invariance is under shifting the origin by one.
Every edge changes level by at most one, and the level
sizes have finite mean. The distinguished vertices
$x_i$ at level $i$ form a doubly infinite geodesic.
Almost surely there is no dyadic cycle, since every
finite cycle occurs in a finite window.

For each fixed $b$, the test $D_i\le b$ is visible in
the levels $[i-b-3,i+b+3]$. Every candidate path of that
length lies in those levels. Deleting a further vertex
outside them has no effect. Hence by tightness the limiting
$D_i$ are almost surely finite, simultaneously at every
integer index. Retain just the axis component, relabelling
each level in the original order. This commutes with shifts
and preserves the tests.

After any two vertex deletions, the surviving axis vertices
belong to one component. Consecutive survivors are adjacent
or separated by one or two deleted vertices on the axis.
In the latter two cases tests 1 and 2 respectively supply
the missing connection, avoiding the entire deletion set.

## What now forces compatibility

[The rail construction](RAILS.md) gives three disjoint
oriented paths between the two directions. Finite changes
to two of them can be concatenated in order, leaving one
rail vacant. Let $g$ be the least positive difference of
two costs at fixed outer pairs of rails, allowing finite
changes of any extent. Repetition makes this a divisor of
every such difference.

* If two of the rails meet the axis, the [switch argument](RAILS.md#two-rails-meet-the-axis)
  gives $g\mid2$.
* Otherwise take the axis itself as one rail. A [gap in
  its contacts](GAP.md) gives two crossing connections
  whose four possible routings again force $g\mid2$.
* In the remaining case every axis position has a contact.
  The [cost calculation](PERIOD.md) then supplies every
  needed residue **by changing where the two paths close**,
  even if $g$ is large.

[The final density argument](PLACE.md) now forces a dyadic
simple cycle in a finite part of a realization, the required
contradiction.

## What is still possible

In fact for each fixed $C$ there is a **fixed cutoff** $K$
such that every sufficiently long geodesic in a dyadic-free
graph satisfies
$$
                     \sum_{i=1}^{n-1}\min(D_i,K)>Cn .
$$
See [uniform truncation](MEAN.md#uniform-truncation).
Even discarding a vanishing fraction of the indices cannot
keep the average bounded. The [two controls](CONTROLS.md)
show the need for both kinds of deletion in this argument.

We have no general upper bound on this average. If the
diameter is bounded there need not even be a long geodesic.
The result leaves the unrestricted minimum-degree-three
problem open.
