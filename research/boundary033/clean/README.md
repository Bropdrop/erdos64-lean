# A short eligible circuit even after grouping triangles

Take a finite nonempty simple cubic graph of girth ten. Count
all ten-cycles as faces. Each edge is on one to three faces,
and at every vertex some turn is on no face. Suppose there is
no simple dyadic cycle. Join wide partners in $H$ as in the
[contact theorem](../../boundary028/triple/README.md). Write O
for one isolated face and T for a two-face component of $H$.

Suppose the components of $H$ have **no internal links**.
Take each whole path or ring for a block, with the following
permitted mergers. Group any disjoint collection of balanced
triangles of T pieces of the
[five types R, S, V, W, X](../../boundary030/short/README.md).
Require exactly the three indicated links internally in each
merger. Suppose the link graph $J$ on these blocks is simple.

Color the bipartite blocks alternately with two colors. The link
sign is the color difference at either endpoint of the shared
mark. Call a simple circuit eligible if it contains a ring block
or its link signs sum to zero modulo two.

**Theorem.** Each component of $J$ has an eligible circuit on
at most **six** blocks. This applies with arbitrarily long
paths, arbitrarily many rings and arbitrarily many triangle
groups. In particular a construction with just one grouped R
and large remaining girth as in the
[cutoff example](../../boundary032/control/README.md) must have
a dyadic cycle regardless of how the external links are chosen.

## Choosing the circuit and the route in each block

The path blocks have a consistent alternating coloring by
successively gluing along wide runs. A triangle group does too
because the triangle is balanced. Each ring is unbalanced with
at least seven faces by the [ring theorem](../../boundary032/rings/README.md).
The minimum degree in $J$ is at least five by the
[mark counts](../exits/README.md). Give arbitrary edge signs
at rings. Taking three neighbors of the end of a longest path
gives a theta, two of whose arms have equal parity. Thus an
eligible circuit exists. Choose a shortest one $C$ and suppose
its order $m$ is at least seven.

The [meeting argument](../../boundary030/long/README.md#meeting-restrictions)
uses only simplicity, signs and minimality. Thus $C$ has at
most one chord and none if it contains a ring. At a block off
the chord at most two outside neighbors have another neighbor
on $C$. Every other exterior neighbor is called fresh.

In each block join the incoming and outgoing marks by the
following route in the incidence graph of faces and contacts.

* In a path use the intervening stretch of its spine. Attach
  singleton marks at their face and centers at their wide
  contact. Two singletons on the same face use just this face.
* In a triangle group use the same rule inside one T if possible.
  Otherwise cross the direct link between the two T pieces
  bearing the marks and use the path rule in each. The third T
  is unused and the two visited T pieces have no further link.
* In each ring use the shorter of the two spine arcs, except
  that in one designated ring either arc may be chosen. Fix
  the other routes first. The two options at this ring differ
  in incidence sign by the unbalanced ring. Choose the option
  giving even total parity. A short arc omits at least two
  faces, since the ring order is at least seven.

This gives a simple incidence circuit on $s$ faces. With no
ring it is balanced by the definition of $C$, and otherwise
by the choice just made. The number $k$ of one-edge joins is
$m$ plus the number of triangle groups using a crossing. No
two triangle groups can be adjacent by the
[return test](../../boundary030/merged/README.md#returning-along-one-link),
which uses just their specified intersections. Hence
$$
                         m\le k\le3m/2,\qquad s\ge k .
$$

For $m=8,k=12$ the blocks alternate between triangle groups
and O or T. Indeed no longer path or ring can meet a triangle
group. A mark of such a meeting is visible on three consecutive
faces forming a P piece. At a center include both wide owners.
At a singleton use its face as the middle of the window or,
for an end face, as the corresponding end. The meeting with the group is just
that link by simplicity. The [P return test](../../boundary031/doubles/README.md#meetings-with-short-blocks)
excludes this single link. The test uses only the edges within
the three faces and the group. The outer centers still have
degree two in the three-face subgraph even if there are other
faces of the same path beyond them. In particular no two
width-three joins on this circuit are consecutive.

## Protecting one position

Use the [one-arc lift](../../boundary029/lifts/README.md#scheduled-contacts).
Choose one of the two arcs on each face remaining between its
scheduled common paths. Pay each common path in full when the
selected endpoints differ, otherwise identify the common endpoint.
The resulting length is even. We prescribe a single arc at $p$
to ensure simplicity.

* For a chord choose its singleton side. At most one side can
  be a wide center. If the singleton face is visited, prescribe
  its arc avoiding this unscheduled mark.
* A long arc at the designated ring may create one extra meeting
  across the omitted gap. Use the
  [ring cut](../../boundary032/parallel/README.md#cutting-a-ring).
  If the omitted incidence span has length one or two and
  there is a further meeting, prescribe the arc on its face end
  avoiding the unused wide run. There is no chord in this case.

If no protection is necessary prescribe a shorter arc at an
arbitrary position. Write $a,c$ for the widths incident to $p$.
In all cases the prescribed length is at most $7-a-c$. Indeed
the omitted arc contains the unscheduled edge strictly inside
it or is a longer arc of length at least three. The only
possible extra meetings have now been avoided on one side.
Scheduled contacts are disjoint and all unscheduled vertex
identifications between visited faces occur at contacts.
Consequently every lift is a simple cycle in the original graph.

## Forcing a fresh edge without losing the length choices

For $m=7$ use the refinements in the
[seven-block calculation](../lengths/SEVEN.md), including
the direct test without detours if $s=7$ and the separate
start choices at $s=8,9$. Otherwise proceed as follows.

Choose a starting block $u$ away from the chord ends, the block
of $p$ and the designated ring, if present. Normally choose a
block outside the triangle groups. There are at least four
such blocks, and at most three exclusions since a chord and a
designated ring cannot coexist. When $m=k=8$, choose $u$ at
**odd** cyclic distance from the block of $p$, now allowing a
triangle group. At least one of the four choices remains.
In that case any group visited uses just one T.

We give at least three different spare marks at $u$, each
available individually with one of the following limited
prescriptions. At least one therefore has a fresh neighbor,
since distinct links go to distinct neighbors. The routes
always exclude the unused ends of the terminal marks. In
the discussion write $j$ for the number of faces of the route
at $u$.

**At least two faces.** Each visited face has at least three
potential marks, of which two are scheduled. A spare mark
in a remaining contact is inside one arc. Prescribing that
arc makes the mark available at arc cost at least three.
These marks on different faces are distinct. For $j\ge3$
this suffices. For $j=2$ one can also prescribe the adjacent
pair of arcs to pay the common width-three join, using its
center. The two outer joins are unit. For a T inside a triangle,
the two faces together have five free marks. In the opposite
rail case at most one of the three spares is its center.
The same alternatives work. For a standalone T in this case
there are four spare singletons, so the two-arc option is
never needed at $k=12,m=8$.

**One face.** Any spare mark on the face is available by
prescribing one arc. An O has three. At an ordinary face with
a wide run take also one wide partner across that run. It is
absent from the route and has at least two further marks.
Together the two faces thus offer at least three spares. For
a T inside a triangle count just its five external marks,
leaving three spares. To reach a spare on the partner use
one of the following modifications.

1. At an unscheduled wide run prescribe the arc containing the
   run and replace its three edges by the other seven on the
   partner. This adds four.
2. At a scheduled center $bc$ of a wide run $abcd$, prescribe
   an arc leaving the center along $ba$, relabeling the ends
   if necessary. Start instead at $c$, follow $cd$, cross the
   other seven-edge path from $d$ to $a$ and continue from
   $a$. This adds seven to the arc and reverses the endpoint
   bit at the unit join, for net increase six or eight. The
   same construction works backwards at an outgoing center.

In either case the partner has no other meeting with the
scheduled face. There is no extra intersection elsewhere.
At $u$ we avoid chord ends, we use at most one T in a triangle
group and a one-face span in a ring leaves the opposite side
of the ring unused. The new path uses the desired spare in
full. In the second modification $d$ lay on the other arc,
and $b$ is avoided inside the block. This verifies simplicity
even when the incoming join is traversed. The resulting cost
is that of one prescribed arc plus a constant $0,4$ or $7$,
with an incident orientation reversed in the last case.
In particular its sum before joins is at least three.

## Combining the lengths

Fix the selected fresh mark and use the [chain lemma](chain.md)
starting at its neighbor. At every further step allow exits on
common cycles of length 10, 14 or 18 with the entering mark,
as justified by the [exit theorem](../exits/README.md).
Replace a marked edge by the other edges of such a cycle, then
continue at the exit mark. This adds 8, 12 or 16 and at any
step one can instead add eight and stop. The induced path of
blocks has no other meeting with $C$. Consecutive blocks share
only the marked edge with its ends, so every replacement keeps
the cycle simple. All the prescribed lifts have the **same**
available sequence of increments, in multiples of four with
gaps at most eight, including eight.

For $m\ge9$ the sequence extends to at least $8(m-2)$. Use the
[length lemma](../lengths/README.md) with two fixed arcs and
the stated shift, or three fixed arcs including an adjacent
pair and zero shift. In the latter case $s\ge m+1\ge10$.
For $m=8$ the sequence reaches at least 32. Use the
[order-eight calculation](../lengths/EIGHT.md), including the
ordinary family in which only $p$ was prescribed. The three-arc
option has a paid width-three join and unit outer joins.
When just six free positions remain, either $s=8$ or $s=9$
with that extra width-three join. Necessarily $k=8$, and
collapsing the pair if present leaves one position per block.
Thus both strings of free positions have even size by the
choice of $u$. The exclusion at $k=12$ was checked above.

For $m=7$ the sequence reaches at least 24, and the
[seven-block calculation](../lengths/SEVEN.md) gives the
same conclusion. In every case one obtains a simple cycle of power-of-two length,
contrary to assumption. This proves the theorem.

## After grouping every balanced triangle

Suppose the initial graph on the clean components was simple.
The [short-circuit classification](../short/README.md), including
[its extension to rings](../short/ring.md), says that every
eligible triangle is one of the specified triangles of T pieces.
They are pairwise disjoint. Group all of them. If the resulting
graph is still simple, the shortest eligible circuit has order
**four through six**. Indeed a triangle of unmerged blocks
would already have been grouped. A new triangle must use a
group, whose two neighbors can only be O or T by the return
tests above. This is impossible by the
[ordinary triangle product calculation](../../boundary030/regroup/README.md)
on these three blocks alone. There are no extra meetings to
protect in this product. Simplicity after grouping is an
additional condition, as a pair of different T pieces might
have had links to the same exterior O.


The [square test](../square/README.md) excludes an eligible
square using a triangle group too. Thus if the minimum is
four, it is precisely the Q configuration of three O and one
T with the specified chord. If the minimum is five or six,
the [face count](../lengths/SEVEN.md#the-residual-orders-five-and-six)
gives at most thirteen faces in the chosen incidence circuit.
Its proof uses the route, parity and protection arguments
above at orders five and six, where the one-chord bound still
holds. It gives no bound on the unvisited portions of the blocks.
