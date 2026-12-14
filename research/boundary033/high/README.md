# A uniform bound allowing internal links and arbitrary rings

Take a nonempty finite simple cubic graph of girth ten, count all
ten-cycles as faces, assume each edge is on one to three faces and
each vertex has a missing turn. Let $H$ join faces meeting in a
three-edge path. Assume no simple power-of-two cycle. Use the
[contact structure](../../boundary028/triple/README.md) throughout.

**Theorem.** Form blocks by grouping whole components of $H$.
Each block must be connected by face meetings. The links between
blocks are their shared contacts. Suppose the link graph $Q$ is
simple of minimum degree three or more.

1. The girth is at most **40** if each block is either a single
   component of $H$, or a group of components without internal
   links in the individual components, with each constituent
   contributing at most two marks to links inside the group.
   Thus one may merge a doubly linked pair or a whole path or
   circuit of such clean components joined by single links.
   In this case the degree condition follows from simplicity.
2. More generally, for an integer $B\ge7$ also allow any connected
   group of at most $B$ faces. The girth is then at most
   **$4B+21$**, and the bound improves to 45 for $B=7$.

Neither bound limits the order or the internal links of any
single-component block. In the first grouping rule there is
also no bound on the number or sizes of the clean constituents.
These assertions apply within any one connected component
satisfying the conditions.

## Visible exits on a simple route

Recall that $H$ consists of paths and rings. A face with $i$ wide
partners offers $5-2i$ singleton marks and $i$ centers of wide
runs. In a path of order $n$ there are $2n+3$ distinct potential
marks. An internal link consumes two. A ring has $2n$ free marks by
[the ring theorem](../../boundary032/rings/README.md).

For completeness each path has a free mark. At orders up to three
there are no internal links, and at four there is at most one.
For $5\le n\le6$ every internal link accounts for a distinct
pair of faces at distance at least four, by the
[four-face result](../../boundary031/chains/four.md). There
are at most three such pairs. For $n\ge7$ at most six links use
an end singleton, with at most $\lfloor(n+3)/10\rfloor$ others
by [interior separation](../../boundary032/README.md).
This leaves at least three free marks. The [exit theorem](../exits/)
now gives at least five at every order. Each is linked externally,
so simplicity suffices for minimum degree. In the first grouping
rule each clean constituent still has at least three exterior
marks after the merger.

Use the [minimum theta construction](../general/README.md). In an
ordinary block of one component consider the simple incidence route
between the two terminal contacts on the selected pair of arms.
Let $t$ be its number of faces. For a branch block this may be a
path in the three-terminal tree instead of a shortest path.
We count visible external marks before excluding links going to
other theta vertices. Our lower bound is
$$
                           7t/4-12,                            \tag{1}
$$
with at most two units of loss per branch block for an extra internal
meeting. A visible center at a scheduled wide join counts twice,
so lower bounds counting it just once suffice.

To prove this for a path, let $e\le2$ count its end faces visited
on the route, at orders at least two. The one-face case is
immediate. Let $r$ count the internal unit joins on this route.
Break the list of faces there into $r+1$ strings of consecutive
wide partners. Count potential marks separately on each string,
counting its internal wide centers just once each. The total is
$$
          3t+e-(t-1-r)=2t+1+r+e .
$$
Remove the two terminal marks. Remove all marks consumed by links
involving an end singleton. The visited end singletons cost at most
$3e$ and their kind of link can cost at most six partner marks
in all, including those paired to unvisited ends.

For the rest, use the interior spine of the path, including
its two outside centers. The endpoints of all interior links are
at pairwise distance at least eight in spine edges. Indeed a hull
of five faces has its two endpoints at least eight steps apart,
and consecutive hulls have at least five intervening faces by
[disjointness](../../boundary032/spans/README.md) and
[separation](../../boundary032/returns/README.md).
The spine positions on a string of $\ell$ faces, including both
outside centers when present, span at most $2\ell$ steps. Thus
at most $1+\ell/4$ positions are consumed there. Summing gives
at most $r+1+t/4$ more removals. Altogether at least
$$
          2t+1+r+e-2-3e-6-(r+1+t/4)
            =7t/4-8-2e\ge7t/4-12
$$
remain. On a ring there are no internal links, so even $2t-1$
suffices before exceptional meetings.

Here a mark counted in two different strings at one wide contact
would be an extra meeting. There is no such meeting on a shortest
route. On a branch route there is at most one, between two faces
at distance two from the tree center, at an unscheduled contact,
as proved in the [protection argument](../general/README.md#extra-meetings-and-protections).
Discard both copies, which also covers any duplication in the
removal counts. No terminal has an extra incidence. Each remaining
mark occurs on a single face or at a scheduled wide join.

In fact for an ordinary **interior** block with $t\ge6$ we have
$$
                             W_{\rm local}\ge t-4 .           \tag{2}
$$
For a path the partner of a visited end singleton, if present on
the route, can occur only at a scheduled internal unit join,
since the route is shortest. Thus in addition to the $3e$
end singletons the partner losses cost at most
$2e+3(2-e)=6-e$. This gives $7t/4-8-e$, enough for $t\ge7$ by
integrality. At $t=6$ it also suffices unless both ends occur
and all four possible partner losses occur. Then $r\ge3$ since
only one link can join the two end faces. There are at least
four strings, so each has length at most three. Each loses at
most one position to interior links, saving $t/4=1.5$ in total.
This proves (2). For rings the earlier bound already suffices.

**Groups of clean components in rule 1.** There is a second
count for such a merged block. Again cut the route into $r+1$
strings at its internal unit joins. Each string lies in a
single constituent and has at most two marks consumed by links
within the group. Count separately on the strings even if some
constituent is visited several times. As in (1), after the two
terminal marks are removed the visible weight is at least
$$
                2t+1+r-2(r+1)-2\ge t-2 .
$$
This is before excluding links to the theta, and again allows
two units of loss per branch for an unscheduled meeting.
Any consumed marks counted on two strings are charged separately
to both.

## Fixing the short passages before choosing the circuit

Suppose that $Q$ has girth at least 41 in case 1 or $4B+22$ in
case 2. Use the theta construction with the actual girth $g$.
Its parameters satisfy $R\ge8$ in case 1 and $R\ge B+3$ in case
2. Indeed $g\ge6d_0+4$ permits depth $d_0$, and in case 2
we can take $d_0=\lceil(2B+7)/3\rceil$.
On every arm of length at least $g/2$ reserve ten
consecutive interior blocks avoiding the endpoints of the possible
short exterior connector, then shorten this reservation to the
least prefix with a total of at least ten faces on the ordinary
shortest routes. Leave the branch blocks
and any such endpoints ordinary too. On any two arms **at most
24** blocks have been set aside.

Elsewhere fix every block requiring the extra allowance of rule 2.
For single components fix precisely the shortest routes with
$t\le5$ and for the clean groups of rule 1 those with $t\le3$.
In each case use a path through a spare mark, which necessarily
leads off the theta since there is no extra edge at that block.
The choices are made on all arms before determining their parities.

* On a single component the shortest incidence route gives a
  path costing at most $4t$ edges. Make all interior joins empty
  and take the cheaper of the two complementary choices, whose
  mean arc cost is at most four per face. The
  [route lemma](../exits/README.md#routes-and-other-pieces)
  gives a path through a spare mark of length at most $4t+15\le35$.
* In a clean group the same route argument works from the
  entering constituent. Of four exits on cycles of length at most
  18, at most two are consumed by group links and at most one
  is the other terminal. The remaining spare is exterior. Apply
  the last-intersection argument to the whole block, giving cost
  at most $4t+15\le27$.
* A block requiring rule 2 has at most $8B+2$ vertices. Start
  with ten and add faces meeting the preceding union along at
  least one edge. Its graph is 2-connected, since each added
  cycle meets the preceding union in at least two vertices.
  A simple path between the marks through a specified third mark
  exists. Contract the two terminal edges, whose endpoints have
  degree two inside the block. This preserves 2-connectivity.
  Deleting a contracted vertex leaves a connected graph because
  deleting both ends of a degree-two-ended edge leaves one
  connected remainder (after deletion of the first, the other
  is a leaf). Deleting any other vertex commutes with contraction.
  Add a new vertex adjacent to the two contracted vertices and
  subdivide the third edge. Both operations preserve 2-connectivity.
  A cycle through the new vertices exists by the two disjoint
  paths theorem. Removing the added vertex and undoing the
  subdivision gives the desired path. Its lift omits one endpoint
  at each terminal and uses no terminal edge, so costs at most
  $8B-1$.

## Summing the inequalities

Use the balanced choice guaranteed by the
[fixed path version of the theta bound](../general/README.md).
Let $m\ge g$ count its blocks. Write $q$ for the fixed blocks,
$h$ for their total length, $p$ for the total ordinary faces,
$k$ for all unit joins. Let $Y=a+2b$ be the retained exit weight in equation (2) there. As $z\le4$ we must have
$$
                    p+2q+8Rq+4RY-4k-h<62.                   \tag{3}
$$
Charge every unit join to its preceding position. A fixed block
contributes at least $8R-2$ minus its path length, hence at least
27 in case 1 and at least 23 in case 2.

Away from the at most 24 blocks set aside, every ordinary block
either has one component and $t\ge6$ or is a clean group with
$t\ge4$. All its counted visible weight survives in $Y$. Indeed it has no theta neighbor other than
its two scheduled neighbors, is not incident to the short
connector and has no protection. Reserve the ten consecutive
faces of the length argument wholly within a reserved run of
ordinary blocks. No wide join crosses a block boundary.
Thus the removed faces and joins cannot affect this weight.
Each such ordinary block, charging at most $t$ unit joins,
contributes at least
$$
                -3t+4R(t-4)\ge -18+8R\ge46
   \quad\text{or}\quad
  -3t+4R(t-2)\ge -12+8R\ge52 ,
$$
respectively.

For each of the 24 possible exceptions a block requiring rule 2
costs at most $3B$. For an unrestricted single-component
block we claim its cost is at most 25. A ring has only wide
joins internally, so this is immediate. For a path let $r$ be
the number of internal unit joins. Deleting the $e\le2$ visited
end faces deletes at most $2e$ of these joins, leaving $j$ unit
joins in at most $e+1$ pieces. Each remaining unit join uses a
different singleton face on the route. In each piece successive
such joins also need at least five intervening faces. Indeed in
the interior spine the disjoint hulls are connected only by
the intervening spine intervals. A simple path using the links
in two different hulls must cross the entire gap, and these
gaps are disjoint for successive links along the path. None
of those intervening faces supplies a singleton to one of the
used links. This applies to branch routes too. Hence
$$
 t-e\ge j+5(j-e-1),\qquad
 6r\le t+16e+5\le t+37 .
$$
Charging also the outgoing unit join gives a cost at most
$\min(3t,86/3-t/3)$. This is at most 25 for integral costs,
using the first term through $t=8$ and the second thereafter.

On each reserved prefix all blocks before the last cost at most
27 in total since they have at most nine faces between them.
There are two prefixes at most, two branch blocks and at most
two further connector endpoints. This leaves at most six
individual exceptions after charging 54 for the two prefixes
apart from their last blocks.

For a clean group among these six, let $c$ be the discarded
weight in its bound $t-2$, so the retained weight is at least
$\max(0,t-2-c)$. Its cost is at most
$$
              3t-4R\max(0,t-2-c)\le6+3c .
$$
Across the groups the sum of $c$ is at most 68. Indeed the
[detour exclusions](../general/README.md#length-calculation)
discard at most 56, and extra internal meetings at the two
branches cost at most four. Excluding links to other theta
vertices costs at most eight more. There are at most two
incidences along the omitted arm at its ends, and two more
at the possible exterior connector of length one, each of
weight at most two.

Let $M=25$ in case 1 and $M=\max(25,3B)$ in case 2. If no
clean group is among the six their cost is at most $6M$.
Otherwise it is at most $5M+6+3\cdot68$, since each clean group
costs at most six before charging the lost weight. Thus the
total cost of the exceptions is at most
$54+\max(6M,5M+210)$.

In case 1 the left side of (3) is at least
$27(41-24)-389=70$. In case 2 it is at least
$$
        23(4B-2)-54-\max(6M,5M+210).
$$
At $B=7$ this is 209 and the bound increases with $B$ since
$M$ increases by at most three per step. Both cases contradict
(3), proving the theorem. The same estimates in case 2 give
45 instead of 49 for $B=7$ since $g=46$ already gives $R=10$
and $23(46-24)-389=117$. No optimality is claimed.
