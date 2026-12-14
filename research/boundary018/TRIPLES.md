# Three path lengths at each pair of triangle contacts

Suppose $G$ is a cubic one-deficit minimum and $C$ a triangle.
Let $H=G-C$ and write $x,y,z$ for the three outside contacts.
These vertices are distinct and pairwise nonadjacent by square
exclusion. In $H$ they have degree two, and all other vertices
have degree three.

For **each** choice of the pair $x,y$ the following table holds.
All lengths are for simple paths entirely in $H$. The powers
in different rows and for different pairs can be different.

| Length for a power $P\ge4$ | Requirement |
|---|---|
| $P-2$ | Must occur for some $P$ |
| $P-1$ | Must occur for some $P$ |
| $P$ | Must occur for some $P$ if $x,y$ have no common neighbor |
| $P-3$ or $P-4$ | Forbidden for every $P$ |

The first assertion is the [split at the third contact](README.md#3-a-triangle-forces-a-path-for-each-pair).
For the second, add $xy$ to $H$. The graph now has total deficit
one, so a dyadic cycle is compulsory and must use $xy$. Removing
that edge proves the claim. This is the usual terminal completion
argument, also used in [earlier work](../boundary007/rooted/ROUTES.md).

For the third, identify $x,y$ in $H$. The merged vertex has
degree four with no lost incidences, so again the deficit is one.
A forced dyadic cycle must pass through the merged vertex using
an edge from each original. Otherwise it already existed in $H$.
Opening the merged vertex therefore gives a simple path of the
same length. Finally, paths in $H$ may close through either arc
of the original triangle at cost three or four edges. Both lifts
are simple even if the path visits the third exterior contact.

Thus the original even-gap control misses a necessary condition.
In particular $H$ cannot be bipartite. In fact the two paths of
opposite parity between each pair have an odd cycle in their
union, by decomposing their symmetric difference into cycles.

## Even three consecutive choices can miss all powers

The following control satisfies **every row** even with the same
power in the three positive rows for each pair. It has maximum
degree three, but vertices of degree two in the exterior.

Choose distinct powers $8\le P<Q<R$. Start with the
[three-gap control](README.md#a-sharp-obstruction-to-using-just-the-three-paths).
Along each gap of length $p-2$, counting from one endpoint,
give edges number 2 and 4 a detour of length two through a fresh
vertex, retaining those edges. The chosen edges are disjoint
and miss all three contacts. These six independent triangles
give paths of lengths $p-2,p-1,p$ through each gap. Contacts
remain cubic with no common neighbor in the exterior.

There is no dyadic cycle. A cycle contained in one detour
triangle has length three. Any other cycle using a detour
passes through both of its ends and cannot use the direct edge.
Replacing each such detour by its edge gives a simple cycle
of the base graph. Consequently the full list is covered by
these ranges.

* The original central triangle has length three.
* Going around the whole outside gives lengths from
  $P+Q+R-6$ to $P+Q+R$. They are strictly between $R$ and $2R$.
* Crossing to the central triangle and using one gap gives
  lengths from $p+1$ to $p+4$, strictly between $p$ and $2p$.
* With two gaps of powers $p<q$ the lengths are from
  $p+q-1$ to $p+q+4$, strictly between $q$ and $2q$ since
  $q\ge2p$ and $p\ge8$.

The [independent traversal](control.py) tests $8,16,32$,
including all paths between each pair of outside contacts in
the exterior. There are six extra degree-two vertices on detours
and also degree-two vertices along the base cycle. These defects
are essential to the scope of the example. It is not a candidate
counterexample to Erdős 64.

A next step must use more than the listed pairwise lengths. The
contacts in the actual exterior have degree two and **every**
other vertex there has degree three. For example, at an interior
degree-two vertex of this construction a path has no third
incidence that could be followed to force a conflicting return.
