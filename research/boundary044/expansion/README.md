# Chains with arbitrarily many rails

Let a finite simple graph have no simple cycle of length a power of two.
Consider a sequence of subgraphs $G_1,\ldots,G_m$ of total order
$N=\sum_i |V(G_i)|$. Fix disjoint sets $S_0,\ldots,S_m$ each of size
$r\ge2$. The boundaries of piece $G_i$ are $S_{i-1},S_i$. Consecutive
pieces intersect exactly on their common boundary in vertices, and
nonconsecutive pieces are vertex-disjoint. Impose two conditions.

* Each nonempty subset of the interior of a piece (vertices off both
  boundaries) has at least three neighbors outside that subset in the piece.
* Each piece has $r$ vertex-disjoint paths between its boundaries, each of
  length at least three.

Then for absolute constants $c,C>0$,
$$
                 m\le C r^2 N\exp(-c\sqrt{\log N}).              \tag{1}
$$
The construction only uses edges of the pieces. In particular neither a
degree bound nor a bound on the lengths of the individual paths is needed.
See [the volume consequence](DIAMETER.md).

## Local choices

Label the paths, called rails, consistently across the pieces by following
them across their common endpoints. They exhaust the boundary vertices.
No component lacks rails by the first condition, and none contains just
one rail since its nonempty interior would have at most two neighbors.
Each component satisfies the first condition separately. Completing all
its boundary vertices to a clique gives a 3-connected graph since any
component cut away from the clique by at most two deletions would violate
the first condition.

For **each** chosen label $i$ in a piece record one set of two or three
labels containing $i$. If its component has exactly two rails, record
that pair. The component then has at least four interior vertices and
meets all hypotheses of the [two-rail result](../../boundary036/path/README.md).

Otherwise record a triple in this component admitting the central
operation of [the three-rail identity](../../boundary041/corridor/SWITCH.md).
Here is why the operation exists with $i$ prescribed. Delete the other
rails, leaving a graph $A$ in this component. Let $U$ be the union of
vertices of all paths in $A$ between the endpoints of rail $i$. Each
component of $A-U$ has at most one neighbor in $U$. Indeed the union
of the paths plus an edge between the endpoints is 2-connected. After
one deletion every surviving vertex can still reach a surviving endpoint
and the two endpoints if present are joined. Adding an ear between distinct
neighbors through a component preserves 2-connectivity. A cycle through
an ear edge and the endpoint edge then gives, upon opening, a forbidden
extension of $U$.

Take a path in the original component from $U$ to the other rails, with no
internal visits to either. Denote its first edge by $wz$, where $w\in U$.
Replace rail $i$ by a path through $w$ in $A$. If $z$ is on another rail,
we have a unit edge between two rails and record these two with any third
in the component. Otherwise the component $D$ of $A-U$ containing $z$
consists entirely of interior vertices. All exits from $D$ go to $w$
or to the other rails. Even after deleting $w$ and any one more vertex
except $z$, there is a path from $z$ to the other rails with interior
in $D$. Otherwise the surviving part reachable from $z$ in $D$ would
have at most two neighbors in the piece. By the fan form of Menger's
theorem there are two paths avoiding $w$ from $z$ to distinct points
on the other rails, disjoint except at $z$, with interiors in $D$.
If their ends are on one rail, replace the segment between them by the
path through $z$, disjoint from $U$, obtaining a unit edge as above.
If on two different rails, the two paths and $wz$ give a three-armed
tree with unit arm on $i$, otherwise off the three rails apart from
the attachment points. Record those three labels. All replacements
preserve the boundary endpoints.

## A common pair for travel and closure

Each piece records at least $r/3$ distinct label sets, so some fixed set
occurs in $s\ge m/(3r^2)$ pieces. Fix two of its labels as the base pair.
In gaps we can always travel straight on this pair. A linkage of a region
of consecutive pieces will consist of two disjoint paths taking the base
pair on its left to the base pair on its right in either order. Require
that no other vertices of its two exterior boundaries are used. A cap
on either side joins the two base vertices on that side and must avoid
all non-base vertices of the exterior boundaries.

For a repeated pair take each occurrence as one region, using its
two-rail component. Use all linkage costs $A$ (sums of path lengths)
in that component. With $a=\min A$ and $g=\gcd(A-a)$, the two-rail
result gives $g\in\{1,2,3,4,6\}$ and left and right cap lengths
$l,u$ with
$$
                       l+u-a\equiv2^k\pmod g                    \tag{2}
$$
for every odd $k\ge3$. Other boundary labels lie in other components.

For a repeated triple group successive occurrences in disjoint groups
of eleven, ignoring any final remainder. A region extends from the first
through the eleventh, including all gaps. Use occurrences numbered
$2,4,6,8,10$ for operations. All intervening gaps use the two currently
active labels straight through. The first and last occurrences are
also straight on the base pair. Thus operations never share a boundary.
Their paths may use additional boundary vertices locally, since the
adjoining straight portions meet their boundary only at the two active
ends. In particular the required exterior restrictions hold.

In each ordinary operation the three original rails are in one connected
component. The graph on their labels defined by connections with interiors
off the three rails is connected by tracing successive rail visits.
Other labels may be used freely. The state is the vacant label. One
can stay, or swap the vacancy along a connection by using an initial
part of one rail and a final part of the other, with the third straight.
In two successive ordinary operations every state becomes reachable,
as a nonempty proper reachable set grows at each step. This works in
reverse as well.

Use two ordinary operations on each side of the central sixth occurrence.
Fix one prefix per entering state and one suffix per exiting state.
In the center use the recorded replacement rails and mark their points
of attachment, choosing any point on an unaffected rail. As in the
[identity](../../boundary041/corridor/SWITCH.md#cancellation-of-all-other-costs),
the cost of a change from vacancy $v$ to $w$ has form
$q_{vw}=P_v+Q_w+d_{vw}$, with $d$ the connection length or zero for
an unchanged state. For a unit edge $ij$ this gives
$q_{ij}+q_{ji}-q_{ii}-q_{jj}=2$. For a unit arm on $i$ and the other
arms on $j,h$ it gives $q_{ji}+q_{ih}-q_{jh}-q_{ii}=2$.

Use these four costs together with the straight base linkage cost $a'$
as $A$. Thus $g=\gcd(A-a)$ divides two. Join the two original base
rails in the sixth occurrence by a path with interior off both rails,
possible by connectivity. Together with the original base segments to
the left and right ends of the entire region this gives two separately
usable caps with $l+u=a'+2d$, where $d$ is the joining length.
Thus (2) holds here as well.

## Counting the possible regions

In either case the number $p$ of regions is at least $s/11-1$. Use a
minimum linkage in each region and the base rails elsewhere as baseline.
Total cost is at most $N$. In a region all costs and both cap lengths
are at most its sum of piece orders. Put $b=\lfloor N^{1/4}\rfloor$.
Discard regions of order sum above $b$ from consideration as marks,
losing at most $N/b$, but keep their baseline linkages. Mark each remaining
region by its cumulative baseline cost $z_i$ strictly before it, and
retain a largest class agreeing in $g,z_i\bmod g,l_i\bmod g$.

For two retained marks in order, of rank difference $d\ge2$, use the
right cap of the first, left cap of the last and all intervening
linkages and straight gaps. This is a single simple cycle by disjointness
and the boundary restrictions. Its baseline length is
$$
                    z_j-z_i+C_{ij},\qquad C_{ij}=u_i+l_j-a_i.
$$
It agrees modulo $g$ with every odd-exponent power of two from eight on,
and $|C_{ij}|\le2b$. Each intervening retained region independently
offers increments $(A-a)/g$ in units of $g$, of gcd one, containing zero
and bounded by $b$. Hence every increment $gt$ with $b^2\le t\le d-1$
is attainable by the [sumset calculation](../../boundary036/path/README.md#repeated-choices-give-actual-intervals).
In particular these increasing marks in $[0,N]$ satisfy exactly exclusion
(3) there. The [counting argument](../../boundary036/path/README.md#counting-at-the-allowed-scales)
applies verbatim with $N$ in place of $M$. It bounds the retained count
by $O(N\exp(-c\sqrt{\log N}))$. The residue losses are absolute, and
$N/b$ is absorbed in that estimate. This proves (1).
