# The graph of contacts on one chosen arm per block

Use the notation of [the chain theorem](README.md). A face of a
block has a five-edge path from $x_{i-1}$ or $y_{i-1}$ to $z_i$.
Write $d$ for the first internal vertex of this path. The **arm**
is the four-edge subpath from $d$ to $z_i$. Its five vertices
are precisely those available for intersections with nonconsecutive
blocks on that face.

**Lemma.** Choose one of the two faces per block in any way.
On the indices put an edge when two nonconsecutive chosen faces
have a common vertex. For $n\ne 6$ this graph has maximum degree
two and no triangle.

## Single contacts

Nonconsecutive faces from the orbit can only meet along one edge.
Indeed the cubic vertex $z_i$ has all three neighbors in block $i$.
It cannot coincide with $z_j$ or $d$ from a nonconsecutive block
$j$, since it would have a neighbor among $y_j,x_{j-1},y_{j-1}$
outside block $i$. Thus the entire four-edge arms cannot coincide.

## Three faces through one vertex

Suppose three orbit faces in pairwise nonconsecutive blocks meet at
a vertex. They meet pairwise on single edges, necessarily different
by cubicity. Their union consists of a 24-cycle, the rim, with a
central hub and three spokes to the rim. Write $I$ for their three
indices. Each of these faces has used three of its five available
arm vertices at the hub and the two spoke ends.

Consider a block outside $I$ adjacent in the cyclic order to just
one member $i$ of $I$. Each of its two faces $U$ meets the face
at $i$ along a single edge and this edge includes a protected
center or side vertex of block $i$ or its predecessor. The other
two faces of the triple are in blocks nonconsecutive to the outside
block, so any further contact with them is a single edge. No contact
is on a spoke. Indeed the prescribed contact at $i$ is incident to
the relevant center and side vertex, outside the arm, and an
additional spoke contact would also have to meet the face at $i$
at the hub. If there were no further contact the nine-edge detour
along $U$ gives a 32-cycle.

These additional contacts avoid even the spoke ends. Otherwise
$U$ uses the two rim edges there, one on each of the other faces,
as well as its prescribed edge. This is excluded by the
[rim calculation](../../boundary027/rim/check.py). Specifically
the three-edge patterns passing the girth-ten and 16,32 tests
all have **three separate runs**. That calculation only needs
the three single-edge intersections of this one face with the
rim faces, without restrictions on other faces.

There are thus at most three available additional contact edges,
one per pair of unused arm vertices on a triple face. No such edge
can serve two different outside faces under consideration. They
cannot be in the same or consecutive blocks, since their common
edge would then be in a stem or at a protected vertex. In the
same-block case a common stem edge includes a protected center
or side vertex of their block, unavailable to the triple face.
In nonconsecutive blocks, three faces through one edge would
require two to share a turn, also impossible.

Each block adjacent to just one member of $I$ therefore uses
at least two of at most three available edges. The number of
such blocks is even by counting the six cyclic adjacencies out
of $I$. Hence it is zero, so the three indices alternate with
their complement, forcing $n=6$.

## The chosen arms

Two contacts on the same edge would require a repeated turn, or
protected vertices if the two opposite blocks are consecutive.
Two contacts on consecutive edges of one arm would yield three
faces through one vertex. The two opposite blocks cannot themselves
be consecutive, since then the common vertex would be protected.
Thus for $n\ne6$ the contacts on any chosen arm are disjoint and
there are at most two.

Finally in a triangle of the contact graph the three pairs of
contacts are disjoint. On each of its arms take the intervening
path between the two contact edges, with neither edge included.
This path has length one or two. Join at each common edge using
zero or one step. There are no unintended meetings since the
three intersections are exact and disjoint. This gives a simple
cycle of length at most nine, contradicting girth ten.
