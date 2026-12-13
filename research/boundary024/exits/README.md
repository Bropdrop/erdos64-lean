# Opposite endpoint choices and exterior growth

## A condition involving every pair

Let $G$ be a [one-deficit minimum](../../../docs/TERMINAL_SELECTION.md)
with minimum degree at least three and girth at least five. Every
smaller nonempty graph of degree deficit at most one has a simple
dyadic cycle. For **any two distinct vertices** $v,w$ there exist
two simple paths from $v$ to $w$ of power-of-two lengths differing
in both their first and their last edges. The lengths may coincide.
Both are at least four except that one can be two for vertices at
distance two. No upper bound on degrees is needed in the proof.

If $v,w$ have no common neighbor, identify them, removing their
possible mutual edge. The merged vertex has degree at least four.
**Delete any one incident edge there.** Only its far end can have
a deficit, and that deficit is at most one. A forced dyadic cycle
in this smaller graph must switch representatives at the merged
vertex, since it could otherwise lift unchanged. It opens to a
simple $v,w$ path avoiding the specified incidence. The family of
such paths therefore has neither a common first edge nor a common
last edge. If no two differed on both, two differing on the first
would agree on the last, and every other path would have to agree
with that last edge.

If they have a common neighbor $u$, it is unique, and $v,w$ are
nonadjacent. Identify them without deleting any additional edge.
Only $u$ can lose a degree. A forced cycle must switch and cannot
use the edge to $u$, since its representative could be chosen
to avoid a switch. The resulting path uses neither edge of
$v,u,w$, which gives the other choice. At girth ten the long path
cannot visit $u$ internally in a cubic graph, as only one other
edge is incident there.

Here are two consequences in the cubic case.

* Fix $w$. Among vertices outside its closed neighborhood let
  $X$ consist of those admitting no simple path to $w$ of length
  $P-1$ for any power of two $P\ge4$. Then the **open**
  neighborhoods of vertices of $X$ are pairwise disjoint.
  Indeed every $v\ne w$ has two distinct neighbors starting the
  paths above. Neither neighbor can be in $X$, by dropping the
  first edge. A two-step path starts through a neighbor of $w$.
  Hence $v$ has at most one neighbor in $X$, and $w$ has none.
  This gives $3|X|\le n-1$.
* At girth ten, at least $n(n-31)+2U$ **ordered pairs** admit
  a simple path of length a power of two at least 16, where $U$
  counts missing ten-cycle turns. For each start set aside its
  six vertices at distance two and at most 24 vertices reached
  in four steps. Otherwise two paths of length below 16 as in
  the theorem would both have length eight. This violates the
  [path argument](../../boundary022/general/README.md). Each
  missed turn gives back both orientations of a distinct pair
  at distance two. The long path for that pair can have neither
  length four by girth nor length eight by noncoverage.

## A test failed by the 52-vertex example

Use the labels of the [control](../density/control.txt). Although
its missing turns all admit the two requested witnesses at the
same power, **every** internal path from 10 to 26 of power-of-two
length ends through 39. These endpoints are cubic and have no
common neighbor. The [check](check.py) finds exactly the pairs
$(8,39),(16,39),(32,39)$ of length and penultimate vertex by
extending every simple prefix to each unused neighbor. Longer
powers require more vertices. Thus in a cubic minimum containing
this example, an additional path ending at 26 via 25 or 27 must
leave the example.

## A quantitative cost of completing the example

**Theorem (computer-assisted).** Every finite simple cubic graph
of girth ten containing the example and having no cycle of length
16, 32 or 64 has at least **1,582 vertices**. No minimality is
assumed for this count.

Write $B$ for the example. Its 34 vertices of degree two are
ports. An exterior return between distinct ports is a simple path
whose interior lies outside $B$, using only edges outside $B$.
For each port $p$ assign the radius $r_p$ in [check.py](check.py).
For every pair $p,q$ the checker verifies that no exterior return
can have length $1\le d\le\max(1,r_p+r_q)$. Where an edge would
duplicate an edge in $B$ this follows from simplicity. Otherwise
a simple path of $B$ between these ports has length $t$ with
$d+t<10$ or $d+t\in\{16,32,64\}$. The two paths give a simple
forbidden cycle. This checks all 561 pairs and uses integer
arithmetic.

In particular each port has exactly one neighbor off $B$. In
the graph induced by that port and the vertices outside $B$
take the ball of radius $r_p$ about it and omit the port. These
balls are disjoint. A common vertex would give a return by
cutting at a first intersection. Every layer strictly inside
the radius has all its outward edges available, since an edge
to another port would also give a forbidden return. All vertices
already cubic in $B$ have no other neighbors.

Number the layers starting with the outside neighbor $u$ at
level one. The first five layers, when present, have sizes
$1,2,4,8,16$ by girth. The 32 forward steps from level five
reach level six. Coincidences must occur across the two branches
at $u$, since a coincidence within one branch makes a cycle of
length at most eight. Each coincidence gives a distinct ten-cycle
through the same turn at $u$. By the [five-face lemma](../../boundary023/README.md#at-most-five-faces-through-a-turn)
there are at most five. Level six therefore has at least 27
vertices.

For radius seven, at least $3\cdot27-32=49$ incidences remain
at level six. We claim that at most 16 edges lie within this
level. Such an edge joins the two different branches and
neither endpoint can be a coincidence. Otherwise its endpoints
could be reached within one branch, giving a cycle of length at
most nine. Thus each endpoint is a unique leaf with a binary
address of length four from the corresponding level-two root.

For two such edges let $i,j$ be the common prefix lengths on
the two sides. Their two tree paths and the edges make a simple
cycle of length $18-2(i+j)$, allowing a trivial tree path at
one end. Hence $i+j\ne1$ and $i+j\le4$. Group the edges by
the two first bits, giving a two-by-two table.

* Within a cell group further by the two second bits. Each such
  smaller cell has at most two edges. A pair in it must differ
  in both third bits, since $i+j\le4$.
* If both cells of a row are occupied, all their first-side
  second bits coincide, since a different choice across cells
  would give $i+j=1$. The same rule holds by columns.

At most two occupied cells therefore give at most $2\cdot8=16$
edges. With three occupied cells the bounds are $2,4,4$, and
with four they are $2,2,2,2$. This proves the claim.

In fact at least seven vertices are needed in level seven. With
at most four coincidences, level six has at least 28 vertices,
giving at least $3\cdot28-32-2\cdot16=20$ incidences forward.
Otherwise there are five coincidences. View each as two leaf
addresses joined at cost zero. These addresses are distinct on
each side. A pair of coincidences gives a simple cycle of length
$16-2(i+j)$ by the two tree paths. Their interiors are in
layers one through five and the two common leaves are distinct.
Thus $1\le i+j\le3$. The five first-bit cells counted with
multiplicity must lie in one row or one column, since opposite
cells violate the lower bound. No cell contains more than four
as they must have different second-bit pairs. So two cells in
that row or column occur.

More than fourteen horizontal edges would require exactly two
opposite occupied first-bit cells, since two cells in the same
row or column allow at most eight. At least one of the five
coincidences lies in an occupied cell. A horizontal edge and a
coincidence give a simple cycle of length $17-2(i+j)$ by the
same tree paths. They cannot have the same first two bits on
both sides, as this would make the length at most nine. Thus
one smaller cell of capacity two is lost, leaving at most
fourteen edges after all. This gives at least $49-28=21$
forward incidences in the five-coincidence case.

Consequently the lower bounds for radii zero through seven are
$0,1,3,7,15,31,58,65$. The assigned balls require at least
1,529 vertices in addition to $B$. This gives 1,581 vertices
before rounding up to even order by cubicity. This rules out small cubic
extensions. It does not exclude extensions of arbitrary order.

Run `python3 research/boundary024/exits/check.py` to check the
endpoint choices, radius assignments, return lengths and sum.
