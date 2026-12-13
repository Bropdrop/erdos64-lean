# Triangle groups near one another

This extends the [overlapping triangle argument](../../boundary009/CLUSTERS.md).
It allows some interactions between groups at high vertices.
The following results are written proofs.

Take a nonempty finite simple graph $G$ with total deficit
$D=\sum_v(3-\deg v)_+\le1$ and no dyadic cycle. Call a vertex
high if its degree is at least four. Assume high vertices are
independent, and if there is a degree-two vertex, both its
neighbors are cubic. These properties hold in the
[minimum of least order and then fewest edges](../../../docs/TERMINAL_SELECTION.md).
There is no upper bound on a degree.

A square is forbidden, so triangles sharing an edge are impossible.
Two triangles meeting in a vertex require that vertex to be high.
A **group** consists of all the triangles at a single high vertex
$h$ if there are any. A triangle without a high vertex is called
ordinary and forms its own group. The groups are disjoint.
In a group with high vertex $h$, call the other vertices leaves.
Each leaf is cubic, with one edge leaving the group. An extra edge
among the leaves of different triangles would make a square using
$h$ and the partner of either leaf. Each corner of an ordinary
triangle has at most one edge leaving its group.

## Distinct groups have at most one link

This fact does not require the groups to cover the graph. Suppose
there are two edges joining the same two groups. On either side
the possible route lengths between the two endpoints are as follows.

* Two copies of the high vertex use length zero.
* Two distinct corners in one triangle allow lengths one and two.
* Leaves in different triangles of one group allow every length
  from two to four. Use their common high vertex and optionally
  the partner of each leaf.

The first case cannot apply on both sides by simplicity. When
it applies on just one side take length two on the other, giving
a square. When both sides allow length one take one on each,
again making a square. Otherwise take length four on a side offering
it and length two on the other, giving an eight-cycle.
These cycles are simple by the disjointness of the groups.

## A criterion for eliminating all groups simultaneously

Suppose now that **every vertex is on a triangle**. Form a simple
graph on the high vertices, joining two when an edge goes between
their groups. In each group with high vertex $h$ choose one of
its triangles as central. Erase from the graph on high vertices
each edge whose corresponding link meets a **leaf of a central
triangle** at either end. Write $t_h$ for the number of triangles
containing $h$.

**Theorem.** Suppose a choice can be made so that each connected
component of the remaining graph contains at most one vertex
satisfying
$$
                         \deg_G(h)-t_h\ge3 .                    \tag{1}
$$
Then there is a strictly smaller nonempty simple dyadic-free
graph with total deficit at most one. Thus this situation is
impossible in the minimum above.

Condition (1) fails precisely when $\deg_G(h)=4$ and $t_h=2$,
since $2t_h\le\deg_G(h)$. The criterion includes the two
conditions of packet 009. In particular it requires neither an
upper degree bound nor any separation from groups with degree
four and two triangles when there is at most one other high
vertex.

**A sufficient condition using only the links.** If all neighbors
of each high vertex are on triangles containing it and the graph
on high vertices is a pseudoforest, a choice always exists. Orient
each component away from a root or cyclically around its unique
cycle and then outwards. Each high vertex receives at most one
edge. Its received link lands at a leaf, so choose the triangle
through this leaf as central. Make arbitrary choices where there
is no received edge. This erases every edge. More generally any
orientation of the links that lands at leaves and groups all
incoming links at each vertex on one triangle works as well.

## Proof by expansion

Shrink each ordinary triangle, each central triangle, and each
pair of leaves of a noncentral triangle to its own class. Use
a single edge for each pair of neighboring classes in the quotient
$Q$. The only double incidence giving a single edge of $Q$ is
between a noncentral pair and its own central class, where both
leaves are adjacent to the same high vertex. This follows from
the link property and the absence of extra edges inside a group.

An ordinary class has degree three, or two if it contains the
degree-two vertex. Each pair has degree three, with one central
neighbor and one external link at each leaf. The central class
at $h$ has degree
$$
          2+(t_h-1)+(\deg_G(h)-2t_h)=\deg_G(h)-t_h+1\ge3.
$$
Hence $D(Q)\le1$, and the order has decreased.

Consider a simple cycle of $Q$ of length $m$. Each class on it
offers the following number of original vertices for the lift.

* An ordinary triangle offers two or three.
* A central class with its two links at different corners offers
  two or three. If both links are at the high vertex it contributes
  one. Call the latter a loss. Both links must then come from
  the $\deg_G(h)-t_h-1$ links at $h$ itself, so (1) holds.
* A pair can always supply two vertices. If the link to its
  central class is used, take that link at the leaf opposite
  the one used by the external link. At the central end the
  contact is still $h$. If its central class is absent from the
  cycle, a pair can alternatively supply three vertices by going
  through $h$. Only one pair per absent center may take this option.

We show the number of losses can be matched by **distinct** extra
vertices. Mark on the cycle all ordinary classes and all central
classes at which at least one link uses a leaf of that central
triangle. Each marked class can supply an extra vertex.

If some class is marked, consider each run of unmarked classes
between successive marks in cyclic order, allowing a single mark
on the whole cycle. A step within a group stays at the same
high vertex in the graph on high vertices. A step to a different
group within the run cannot use an erased edge, since that would
mark at least one of its ends. Therefore all the high vertices of
groups represented in the run belong to one remaining component.
The run has at most one loss by hypothesis and the simplicity of
the quotient cycle. Pay for this loss by taking three vertices
at the next marked class.

If no class is marked, all represented groups belong to the
same component, so again at most one loss occurs. A cycle in $Q$
cannot stay inside a single group, whose internal graph in $Q$
is a star. If there is a loss, choose any other represented group.
Its central class must be absent, since a visited central class
would be marked or incur another loss. Use three vertices at
one of its visited pairs.

In either case take two vertices at every remaining class except
the losses. This gives exactly $2m$ vertices with no repetitions,
since the classes are disjoint and an extra high vertex used at
a pair comes from an absent central class. The selected joining
edges and local paths make a simple cycle of length $2m$.
A dyadic cycle in $Q$ would therefore contradict the hypothesis
on $G$, proving the theorem.

The case of uncovered vertices and the case of many high vertices
satisfying (1) in the same component for **every** choice remain
open by this argument.
