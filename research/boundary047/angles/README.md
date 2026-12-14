# Special angles despite missing exterior passages

Use the [normalized plane graph](../plane/README.md). A primal face
is **special** if it avoids the root, has length five and no marked
boundary edges, and sees four singleton types and one site of order
three. Hubs count as singletons. This is the label $(4,1,0,0)$
of [the gap certificate](../../boundary046/gaps/README.md) with the
additional requirement of no incident mark in the dual.

**Theorem.** Take three special faces inducing a three-vertex path
in the dual. At least one of the two shared edges touches a site
of order three. Thus at any dual vertex of degree $d\ge7$ with
$b$ incident nontriangular faces, the number $a$ of triangular
angles between consecutive special neighbors satisfies
$$
                            5a\le3(d+b).
$$
The latter is the same budget as in the unmarked case. The
point is that a proposed interval of lengths $14,\ldots,17$
can now lose its last two lengths. We show that the two
required losses would themselves force a forbidden cycle.

## Three faces and two denials

Write the faces as $A,B,C$ in path order. Suppose both shared
edges have singleton ends. Their union has simple boundary $K$
of length eleven. Here are details of its shape. At the two
shared edges of $B$ we replace one edge each by the four-edge
path on $A$ or $C$. Neither replacement has an internal vertex
on $B$ by polyhedral face intersection.

If $A,C$ share a vertex $z$ outside $B$, close the two
corresponding dual spokes through the face at $z$ as in
[the mixed separation argument](../../boundary046/irregular/NINE.md#the-one-possible-mixed-separation).
This gives a simple closed curve through $z$ crossing the
two shared edges and otherwise missing the primal graph.
A nonempty vertex set $X$ lies strictly on the side away
from the root, and a nonroot vertex on the other side,
using the two arcs of $B$ after cutting its two edges.
Keep $X$, restoring $z$ exactly when it has at least two
neighbors in $X$. The resulting proper subset off the root
has deficit at most three, charging one per crossed edge
and at most one for $z$. By (2) of the normalization $X$
is a singleton. Its vertex is incident with both crossed
edges, so the two shared edges have a common end. But
$A,C$ would then share this end and $z$, impossible since
their faces meet in at most one vertex or one edge and
they are not adjacent. Thus the replacement paths have
disjoint interiors as claimed.

The three order-three sites $t_A,t_B,t_C$ are distinct on
$K$. They are the only possible sources of requests at
unused marked incidences. The [normalized rule](../plane/README.md#counting-the-actual-lifts)
offers $[14,17-\rho]$, since the eleven vertices are
eight singletons and these three sites. Hence $\rho\ge2$.

By [the adjacent-face claims](../plane/ADJACENT.md#a-chord-or-shared-hub-would-isolate-a-single-vertex),
there is no marked chord or shared off-cycle hub competing
for requests within either $A,B$ or $B,C$. The internal
edges are unmarked by hypothesis. In particular $t_B$
cannot contribute a loss, nor compete with another site.
A single off-cycle hub shared between $t_A,t_C$, including
a suppressed hub, would cost only one. Thus each of
$t_A,t_C$ requests a hub already on $K$. Each such hub
must be private to the opposite end face, by the same
adjacent-face claims. This forces two disjoint exterior
marked chords. In particular each chord joins one order-three
site and one actual hub.

## Three simple cycles made from the two chords

Orient the two four-edge paths from the ends nearer the shorter
connecting arc of $B$ toward the ends nearer the longer one.
The connecting arcs have lengths $s,3-s$ with $s=0$ or $1$.
The zero case uses a common endpoint. On each path the two
chord contacts are among positions $1,2,3$. They occur in
the same order from the near ends, since both chords are on
the exterior side of the same simple cycle and cannot cross.
Call them the near and far chords. Write $a_1<a_2$ for the
positions on the first path and $c_1<c_2$ on the second.

* Use both chords and the two paths between their contacts.
  With $D=(a_2-a_1)+(c_2-c_1)$ the length interval is
  $[D+2,D+4]$. Indeed the cycle has $D+2$ vertices, two
  order-three sites and two marks. There are no further
  requests, since both order-three sites use their marks.
  Thus $D=3$, as $D=2$ permits four and $D=4$ permits eight.
* Use the near chord and the path along the shorter side.
  The cycle has $a_1+c_1+s+1$ vertices. Its length interval
  starts at this number, since the one mark offsets the
  one order-three site. The shorter connecting arc contains
  no other order-three site. One contact gap is two and the
  other one, so $a_1+c_1\le3$. Triangle-freeness and exclusion
  of length four therefore force $s=1$, $a_1+c_1=3$ and
  $a_2=c_2=3$.
* Use the far chord and the path along the longer side.
  The vertex count is now $1+2+1+1=5$. This cycle contains
  the order-three site on the chord and also $t_B$, since
  the latter lies off both shared edges. There is one mark.
  The chord site uses it, and any mark at $t_B$ has its
  request granted as before: no visited hub is new and
  neither chord site makes another request. The resulting
  interval is $[6,8]$, impossible.

All three cycles are simple and avoid the root, by the
boundary description and the absence of interior vertices
on the chords. This proves the first assertion.

## Counting angles

Every dual triangle is facial by the cut hypothesis. Thus
a consecutive run of three or four special neighbors with
triangular angles between them induces a path. Two consecutive
path edges cannot both see an order-three site, because
that site is unique at their common vertex and its triangular
face would join their other ends.

In a run of four, the first and last edges cannot both see
an order-three site either. Indeed the lower endpoint on
the boundary of these four faces would be
$4\cdot6-2(2+1)-2=16$, with no marked boundary edge.
Even if some requests are denied, the lower endpoint
is attained. To check simplicity, the nonconsecutive
special faces cannot share a primal vertex away from the
central primal face, by the same mixed separation argument
above, now through the two spokes of the donor. This
argument also works when the donor is a boundary vertex:
one must check that neither crossed edge touches the root
and that the opposite side contains a nonroot vertex.
Each crossed edge belongs to a special face, so its ends
are both nonroot. In particular both arcs of the central
primal face contain nonroot vertices. A primal vertex
on the central face cannot belong to two nonconsecutive
special neighbors, by polyhedral face intersection. Thus
the union is obtained by gluing successive faces along
single edges, with no further intersections, giving a
simple boundary.

In four consecutive special neighbors exactly the middle
edge must therefore see an order-three site. Two overlapping
runs of four exclude a run of five. Insert one nonspecial
symbol in the cyclic order at every gap. Every special
run of length $j\le4$ gives $j-1$ triangular special angles
and can be charged $j+1$ positions including the next
nonspecial symbol. Summing $5(j-1)\le3(j+1)$ gives the
claimed bound.

The theorem controls a particular donor correction. It
does not verify balances for every small wheel in the
normalized graph.
