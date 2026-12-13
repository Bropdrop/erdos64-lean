# Wide-contact rings are odd, isolated from each other and have no internal links

Work under the [A/B hypotheses](../../boundary029/README.md) on
a finite simple cubic graph of girth ten without dyadic simple
cycles. Faces are **all** simple ten-cycles. Every edge is on one
to three faces and every vertex has a missing turn. In $H$ a pair
of faces is adjacent if its intersection is a three-edge path.

**Theorem.** Every cycle component of $H$ is an unbalanced ring
of odd order at least seven, with no internal links. In the graph
on all faces that joins any two meeting faces, a shortest path
between two different rings of orders $m,n$ has a number $r$ of
interior faces satisfying
$$
           r\ge d(m)+d(n)\ge \frac{41}{6},\qquad
           d(m)=\begin{cases}
                 (35m-163)/24& m\le71,\\
                 (35m-297)/24& m>71.
                \end{cases}
$$
These claims about a path apply when the two rings are in the
same connected component.

Write $A$ for the total number of ring faces and $b$ for the
number of their singleton runs that meet two exterior wide owners.
In each connected component of the original graph the numbers
of faces and vertices satisfy
$$
                     F\ge 3A+b,\qquad |V|\ge22A+6b .
$$
The proof uses the [finite calculations](check.py) below. It does
not assume any bound on the order or number of the rings.

## No internal links

By the [earlier ring tests](../../boundary030/chains/README.md#rings),
a ring with any internal link must have at least three links and
order $m\ge10$. Consider two of the links as chords on the
subdivided ring with $2m$ positions alternating faces and contacts.
All four ends are distinct. If the two pairs do not alternate,
take a gap between consecutive ends of the same link. Its length
is at least eight by the earlier minimum span bound. If they
alternate, take a longest gap, of length at least
$\lceil 2m/4\rceil\ge5$.

Either way, delete all faces strictly inside the gap. There are at
least two. Keep the complementary interval of faces, including
its two outer incident contacts as in the [disjoint spans
theorem](../spans/README.md). All four ends remain. In the first
case the span of one link encloses the other, and in the second
case the two spans cross. Both contradict that theorem. Thus
there is no link, and the earlier tests give unbalance and $m\ge7$.

## The strip model

Each wide contact is a rung of length three. Each face joins the
two ends of one rung to the two ends of the next by rails of
lengths one and three. This follows from the
[contact description](../../boundary028/triple/README.md).
There are no other identifications in the ring. The available
**marks** are the middle edge of each rung and the middle edge of
each longer rail. They are disjoint, and each meeting with an
exterior face consists of one or more such marks. At a rung one
exterior face uses the center as a singleton run. A rail mark
meets one singleton or the two wide owners of an exterior triple.

Along any open strip, label sides consistently so that each rail
joins equal sides. A route using one rail per face switches sides
by traversing the intermediate rung whenever necessary. One may
also prescribe a fixed starting and finishing side and use either
boundary rung as needed. All such paths are simple. On each rung
give the ends opposite colors, reversing the two colors on the
next rung. This is an alternating coloring along all edges.
Following the labeling around the ring either preserves sides
or exchanges them. As every one-rail-per-face circuit is odd
by unbalance, the exchange bit plus $m$ is odd. Thus in the
unwrapped strip two copies of the same point one turn apart
have opposite colors. In particular the two directions between
two specified mark endpoints give path parities that differ.

### A strip estimate

In $N\ge10$ consecutive faces, with prescribed sides at both
boundary rungs, the routes just described attain every length
of their parity in
$$
                         [2N+6,5N-6].                         \tag{1}
$$
For ten faces the function `strip` checks the stronger interval
$[24,47]$ for either finishing side and all $2^{10}$ words of
rail lengths. The first side is fixed by symmetry. The starting
masks contain costs zero and three. At each face shift by the
two rail lengths and permit a switch of cost three.

For $u=N-10>0$ reserve the first ten faces with both boundary
rungs. The side of arrival of that strip is the side of the
first subsequent rail. On the remaining $u$ faces make every
internal switch empty and take the cheaper of the complementary
choices, counting also the final boundary rung. The mean is
$2u+3/2$, so one cost is at most $2u+1$. Making every internal
switch full gives mean $5u-3/2$, with one cost at least $5u-1$.
Move between the two assignments by single rail changes. Each
change costs at most eight in absolute value. The translated
intervals supplied by the first ten overlap in the required
parity and give (1).

## Excluding short paths between different marks

Call a path fresh if it uses no edge of the ring and has no
internal vertex on it. Fix two distinct marks. Among the four
pairs of endpoints **at most one** permits a fresh path of
length at most eight. For that pair the only possible length
is seven or eight. Moreover, if seven is possible, the opposite
endpoint pair does not permit length nine.

Here is the proof and the coverage of the finite tests. A ring
path of length $c$ between the same endpoints and a fresh path
of length $d$ give a simple cycle. We forbid $c+d\le10$ and
powers of two. Equality to ten is forbidden because an internal
path between distinct marks uses a private ring edge, so it
cannot belong to any ten-cycle using the fresh path.

Use the direction for which $c$ has the same parity as $d$.
There are $q$ complete faces between the marks in this direction.
A mark on a long rail has one additional endpoint face, while
a mark on a rung has none. Denote the two indicators of endpoint
faces by $a,b$, and set $f=q+a+b$. Then $f\le m$. In particular
if $f=m$, the two outer boundary rungs of this segment are one
physical rung. The constructions below respect that identification.

* **Near cases.** For $q\le5$ and $f\le6$ the function `near`
  constructs all rail choices on these $f$ faces. We may reverse
  the order to put a single rail mark first. Number consecutive
  rungs from zero. On rung $i$ the vertices are $6i$ through
  $6i+3$ in order. The next long rail has internal vertices
  $6i+4,6i+5$. In addition to the graph of the segment, at each
  outer boundary one may join the two sides by going out $t>0$
  faces, taking the rung there and coming back on the other rail.
  This adds an available path of length $4t+3$ regardless of
  twists. Use extension sizes totaling at most $6-f$, so an
  untouched face always separates the two extensions and their
  interiors are disjoint from each other and from the segment.
  The function `costs` traces all simple paths in this weighted
  graph, never reusing a vertex. A used added edge expands to
  its specified simple path. The tests leave only single-pair
  exceptions, all with $q=0$ and $d=7$ or $8$. In this case
  the test includes $d=9$ as well. There can be at most one
  direction with $q=0$. Switching both ends to their mates on
  the two marks preserves the parity of the ring path in this
  direction. Hence a seven exception excludes nine for the
  opposite pair.
* **Far masks.** For $6\le q\le40$, and also $q=5$ with two
  rail marks, use `far`. A rung endpoint gives costs $(1,2)$
  or $(2,1)$ to reach the two sides. From a rail mark let
  $d'=1$ or $2$ be the distance to the inward rung along its
  long rail. Costs to reach that side and the other side are
  $(d',d'+3)$. When **both** ends are rail marks, permit one
  end to go the other way on its own long rail, take the outer
  rung and come back by the short rail. The cost to reach the
  opposite side is $3-d'+3+1=7-d'$, and the original side can
  then be reached for $10-d'$. Only one such excursion is used
  so that even for $f=m$ the outer rung is never used twice.
  With one rung mark the other end takes no excursion, avoiding
  the same issue. Two distinct rung marks have $f<m$.
  The two masks track the side at the end of the most recent
  rail. Try both orders of lengths one and three, allowing a
  switch of cost three between successive faces. Store a second
  pair permitting the initial excursion. Close against both
  final sides with the choices just specified. The tests find
  no exceptions.
* **Long strips.** For $q\ge41$ use just the short rail of
  the first and last complete faces, reached directly from
  the mark endpoints at cost at most five each, as above.
  Reserve the other $N=q-2$ complete faces with their boundary
  rungs. With the exterior length $d\le8$ the fixed cost $C$
  is at most 20. By (1) all even lengths from $2N+6+C$
  through $5N-6+C$ occur. Since $N\ge39$ the interval
  reaches twice its lower endpoint.

All mask operations use union and translation of length sets,
represented by the bits of nonnegative integers. In `far` and
`odd_returns`, componentwise supersets can be discarded at the
same step and with the same boundary data. Subsequent operations
preserve inclusion and the compared masks at closure have a
common parity, also preserved under the prescribed extension.
For the fresh-path tests the forbidden mask through 512 suffices
since at most 40 complete faces and bounded endpoint paths are
used. This proves the fresh-path assertion.

## The exterior faces and exclusion of even orders

An exterior face meeting two or more distinct marks would have
a fresh gap of length at most four between successive marks by
averaging around the face. Thus each exterior face meets at most
one mark.

Faces $X,Y$ at **different** marks are disjoint. Otherwise their
shared path has width $w=1$ or $3$ and is disjoint from the
ring. In each face the two arcs from its ring mark to the shared
path have total length $9-w$. Combine the arcs of $X,Y$ at the
same end of the shared path and do the same at its other end.
These two fresh paths use opposite endpoint pairs of the marks,
and their lengths sum to $18-2w\le16$. The shorter therefore has
length at most eight. If it is seven then the other has length
at most nine, and if it is eight then the other also has length
eight. Both alternatives violate the fresh-path assertion.

An even-order ring would exchange the two sides on one lap, so
the union of both rails in every face is a single simple cycle
of length $4m$. It contains every longer rail mark. At each
one we can use the complementary nine-edge path in a neighboring
exterior face for an increase of eight. These changes are
independent by the disjointness just proved. Since $4m$ is
divisible by eight and the next power of two at or above $4m$
is less than $8m$, the resulting lengths include a power of two.
This rules out even orders.

## Even returns inside an odd ring

For any mark on a ring of odd order $m$, every even number in
$$
                   [2m+8,5m-12]                              \tag{2}
$$
is the length of a simple path between its ends avoiding the
mark edge. For $7\le m\le71$ we have the stronger interval
$$
                   [2m+4,5m-3].                             \tag{3}
$$
All these returns come from one-rail-per-face circuits using
the mark, with its edge removed.

For the finite calculation `odd_returns`, take the first rail
pair with lengths three on top and one below. Since $m$ is odd
and the ring unbalanced, sides are preserved on one lap.
The four masks $x,y,u,v$ keep both starts, respectively
top-to-top, top-to-bottom, bottom-to-top and bottom-to-bottom,
before the final join. To use the long rail mark in the first
face, close $x$ with no switch or $y$ with a switch, subtracting
one for the mark itself. For the center of the closing rung
use $y$ or $u$ with a switch, again subtracting one. Rotation
and interchange of the sides cover every mark. This proves (3).

For $m>71$ and a rail mark, fix its long rail. The remaining
$m-1$ faces use (1) with those prescribed boundary sides. The
return length adds two to the cost on that strip. For a rung
mark, fix the two adjacent rails to arrive at opposite ends
of this rung. Their total length can be chosen at most four by
taking the cheaper of the complementary assignments. Use (1)
on the remaining $m-2$ faces and add between four and six
for the two fixed rails and the rung minus the mark. All resulting
returns are even by unbalance. This proves (2).

## Separation of distinct rings

Take rings of orders $m,n$, put $S=m+n$, and minimize the
number $r$ of interior faces on a path between them in the
graph joining any two meeting faces. We produce cycles of lengths
$$
                       D+x+y,                               \tag{4}
$$
where $x,y$ are any of the preceding returns on the respective
rings, at the indicated marks.

* If $r=0$, the rings have at most one common mark by the
  [parallel link theorem](../parallel/README.md). They meet
  exactly on that edge, so use the two returns together with
  $D=0$.
* If $r\ge1$, write $X_1,\ldots,X_r$ for the interior faces.
  These need not form a path in $H$. By minimality only the
  first and last meet the respective rings, each in a single
  mark by the exterior-face result. Nonconsecutive interior
  faces are disjoint. Write $w_i$ for the length, one or three,
  shared by $X_i,X_{i+1}$. The outer boundary of this chain is
  a simple cycle with both marks. Indeed, adjoining one face
  at a time replaces its shared path on the boundary by its
  complementary arc with fresh interior. At an internal face
  the successive shared paths are disjoint by minimality.
  The two marks are also disjoint from their neighboring shared
  paths. Replacing the two marks by the two returns therefore
  gives (4), with
  $D=10r-2\sum_i w_i-2\le8r$.

In both cases $D$ is even. By (2) these lengths include every
even number in
$$
                 [2S+16+D,5S-24+D].
$$
For $S\ge56+8r$ this interval reaches twice its lower endpoint,
a contradiction. This proves the linear inequality.

### Orders too small for that inequality

It remains to rule out $r\le3$ when $14\le S\le78$.
Here both orders are at most 71. The possible values of $D$
are $0,8,12,16,20,24$. By (3) the available interval of even
lengths is now $[2S+8+D,5S-6+D]$. The function `pairs` checks
that the only misses are the following six.

| $S$ | $D$ | Number of extra detours | Loss on smaller return |
|---|---|---|---|
| 18 | 24 | 3 | 4 |
| 20 | 20 | 2 | 2 |
| 20 | 24 | 2 | 6 |
| 22 | 16 | 1 | 0 |
| 22 | 20 | 1 | 4 |
| 24 | 12 | 1 | 6 |

In a miss $r$ is two or three. Let the larger ring be first,
of order $m\ge9$. Take return $5m-3$ there. On the second
take $5n-3$ minus the loss in the table. This is still in (3)
since $n\ge7$. On the first ring, before removing the mark edge,
the chosen circuit has length $5m-2$. It uses at least
$\lceil(4m-2)/3\rceil$ marks. Indeed it starts with a cost
of one per face, charges two for each longer rail and three
for each switch, and both charges correspond to distinct
traversed marks. Thus there are at least eleven available
marks besides the one used by $X_1$.

At each of these choose one exterior face for the first ring.
These faces are pairwise disjoint and avoid $X_1$. None meets
the second ring, since that would give $r\le1$. At most eight
of them meet the remaining $X_i$. Each such $X_i$ has at most
five contacts, each meeting at most one candidate because any
two faces at the same contact intersect. At least one contact
on each $X_i$ with $i>1$ is unavailable. For $X_2$ use its
contact with $X_1$, and for $X_3$ if present use its contact
with the second ring. Hence at least three choices have fresh
interiors for replacing their mark by nine edges. Use the
indicated number of these disjoint detours. The final length
is $5S-6+D$ minus the indicated loss plus eight per detour,
which equals 128 in every row. This proves $r\ge4$.

### Extra detours on both returns

We now have $r\ge4$ for every pair. For each of the two orders
write $a_m=4,c_m=3$ when $m\le71$ and $a_m=8,c_m=13$
when $m>71$, and similarly for $n$. Put $a=a_m+a_n$ and
$c=c_m+c_n$. By (2) and (3) the lengths in (4) cover every
even number between
$$
                  L=D+2S+a,\qquad U=D+5S-c.
$$
In particular $U-L\ge6$ since each return interval contributes
at least $3\cdot7-7=14$ to this difference.

For each of $U,U-2,U-4,U-6$ choose a pair of returns
realizing that length. By the same mark count as before, their
two circuits together traverse at least
$\lceil(4S-c-4)/3\rceil$ marks, including the two removed
edges. At each of the remaining traversed marks choose one
exterior face. Choices on the same ring are disjoint.
A choice on the first ring cannot meet the second ring or
a choice made on it, by $r\ge4$. It also avoids $X_1$ by
disjointness at different marks. If it met $X_i$ for $i\ge3$,
it could replace the first $i-1$ faces in the chain, violating
minimality. Thus only $X_2$ can obstruct first-ring choices.
Of its at most five contacts two distinct ones are used by
$X_1,X_3$, which avoid all first-ring choices. Each other
contact can meet at most one choice. This blocks at most
three and likewise at most three at the second ring.

Consequently there are at least
$$
                   h=\left\lceil\frac{4S-c-4}{3}\right\rceil-8
$$
independent detours of cost eight on each of these four
cycles. All even lengths from $L$ through $U+8h$ occur,
since the last four base lengths meet all even residues
modulo eight. The least power of two at least $L$ is at
most $2L-2$. Therefore $U+8h\le2L-4$, giving
$$
 8r\ge D\ge S-c-2a+4+8h
       \ge \frac{35S-11c-6a-212}{3}
       =8\big(d(m)+d(n)\big).
$$
This proves the stated separation. In particular $r\ge7$.
In the graph joining meeting faces, the neighborhoods of
radius $\lfloor d(m)\rfloor$ around all rings of order $m$,
with the radius taken separately for each order, are pairwise
disjoint, since the distance is $r+1$. At radii
$\lfloor d(m)-1/2\rfloor$ even the underlying unions of
original graph vertices are pairwise disjoint. Otherwise two
faces from different neighborhoods would coincide or meet.

## Global count and verification

A ring of order $m$ has $6m$ vertices, from its $m$ four-vertex
rungs and two extra vertices in each rail pair. At each of
$2m$ marks there is either one exterior face, contributing
eight further vertices, or a pair of wide owners, contributing
fourteen further vertices since they share a path on four vertices.
The latter alternative occurs only at a rail mark. Distinct
marks have disjoint exterior families, and the separation theorem
ensures the ring with all its exterior faces is vertex-disjoint
from every other such union. Summing gives
$F\ge3A+b$ and $|V|\ge22A+6b$ as asserted.

Run `python3 -B research/boundary032/rings/check.py` at repository
root. The five stages check 312 near cases (six single-pair
exceptions), 48,432 far masks, 1,024 ten-face strips, 2,976
odd return masks and 198 small pair cases (six detour rows).
These are external finite calculations with the coverage proofs
above.
