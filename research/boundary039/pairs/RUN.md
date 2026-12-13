# One simple cycle with many independent changes

Consider a cycle $P$ in $H$ or in the [selected region](REDUCTION.md)
$K$ of a hypothetical one-deficit minimum $B$. The cycle has at
least four vertices. In either graph leave aside components
containing the ends of the missing completion edge. Suppose
$r$ different components off $P$ satisfy all the following.

* Each has at least two vertices.
* Exactly three edges join it to $P$, at three distinct positions.
* One can designate two positions per component so that all
  $2r$ designated positions are different. The third positions
  are unrestricted. In particular they can all coincide.

**Theorem.** For $r\ge1$ there is a single cyclic arrangement
using $s\ge (r/48)^{1/8}$ of the components. Each is used
once between two specified contacts, with its internal route
independently variable. In particular the graph has simple
cycles of **every even length**
$$
               d,\ d+2,\ \ldots,\ d+2\lfloor(s-1)/2\rfloor    \tag{1}
$$
for some even $d$. The same conclusion holds in $B$, possibly
with a different $d$. Neither $P$ nor the resulting cycles
need be longest. There is no size bound on a component, degree
ceiling or density requirement.

In the selected $K$, if $R$ components meet the first two
conditions, [simultaneous assignment](PACKING.md) supplies
$r\ge R/(64\lfloor\log_2\ell\rfloor)$, where $\ell$ is the
longest path length in $K$. Thus for $P$ a longest even cycle
of length $n$, polynomially many such components give a run of
polynomial width. The proof handles a common third position
as well as the case of three separate lists of contacts.

## Route choices at fixed ends

For each component $C$ the three attachment edges have distinct
inner ends. Indeed two vertices could not support the three
edges while retaining minimum degree three on a component of
order two, by summing degrees. For larger order, if at most
two inner ends occurred then deleting them in the 3-connected
completion would separate a remaining vertex of $C$ from $P$.
The deficit in $C$ is at most three and is at least three
by proper-subgraph minimality in $H$. Indeed $C$ avoids any
synthetic vertex and is smaller than $H$. Hence the three
inner ends have degree two and all others have degree at
least three in isolation. It is
2-connected. If deleting one vertex split $C$, some remaining
piece would have at most one of the three inner ends. With
no such end it is already separated. With one, deleting
also its outer contact separates the piece from the remaining
cycle in the completion.

The [bipartite deficit-three result](../../boundary011/POLYNOMIAL.md#both-orientations-in-an-arbitrary-bipartite-graph)
shows that $C$ is nonbipartite. A four-cycle is excluded.
A double subdivision of a graph of deficit at most one is
also impossible, since the represented graph is smaller than
$B$ and the expansion would give a simple dyadic cycle.
Thus **both parities** of path are possible between any
two inner ends. Use disjoint links from them to an odd
cycle, trimmed to distinct first contacts and allowing
zero-length links, and use the two opposite arcs.

For the same fixed pair there are also two paths whose
lengths differ by **one or two**. This follows from the
[spacing theorem](../minimum/SPACING.md) with the third
inner end as the only spare degree-two vertex, or directly
on a triangle. Append the two prescribed edges. All these
choices have their interiors in $C$. In the selected $K$
there is in addition a power-length choice for **every**
pair by the reduction, taking the third contact as $x$.
Use the stronger interior conclusion for one edge to $x$.

## The ordering argument

Only contact positions and component disjointness matter
here. Call a set usable if it has a simple cycle formed
from segments of $P$ and one passage per member between
two chosen contacts, using no other part of the components.
We are free to change which pair we choose. Replacing any
passage independently by a path at those ends through its
component keeps a simple cycle. Let $s\ge1$ be the largest
number usable.

In any linear opening of $P$, a family of disjoint closed
intervals between two contacts of different members
(one interval per member) has size at most $s$. Simply
replace each segment by the passage through its component.
Also any list of pairwise disjoint-end pairs in the order
$$
                     A_1,\ldots,A_j,B_1,\ldots,B_j
$$
around the cycle, with $A_i,B_i$ contacts of member $i$,
has size at most $s+1$. Drop one if needed to make $j$ odd.
Join consecutive positions in the displayed list in pairs
(first to second, third to fourth, and so on) using $P$.
Together with the $A_i$–$B_i$ passages this is **one**
cycle. After contracting each passage the joins are
$1$–$2$, $3$–$4$, and so on on the first side, $j$–$1$
across the middle, then $2$–$3$, $4$–$5$, and so on on
the second. For $j=1$ just close by the intervening arc.

### Many members sharing a third contact

Fix a position $h$ occurring as the third contact.
Open the cycle at $h$. The intervals between the other
two contacts have distinct ends. They can be pierced by
at most $s$ points since at most $s$ are disjoint. In
detail, take the earliest right endpoint, remove every
interval containing it and repeat. The intervals that
supplied the points are disjoint.

For a group pierced by one point, list its members by
increasing left ends. For a subsequence of $j\ge2$ whose
right ends are monotone **in either direction**, there
is a cycle using all $j$. Start at $h$ and go through
member 1 to its left end. Travel along the left ends from
1 to 2, pass through member 2 to its right end if $2<j$,
then travel along the right ends to 3 and continue,
alternating sides. At member $j$ go directly through that
member back to $h$. For $j=2$ use just the left segment
and the two passages at $h$. On either side the segments
join disjoint consecutive pairs in that side's order, so
are disjoint. The two sides are separate since each left
end precedes every right end, and neither side contains
$h$. Thus the shared contact is used only for closure.

The longest increasing and decreasing subsequence lengths
ending at each list entry form distinct pairs, each coordinate
at most $s$. Hence the group has size at most $s^2$.
At most $s^3$ members have third contact $h$, for any $h$.

### Disjoint triples

Each position is now in at most $s^3+1$ triples since
designated ends were distinct. Greedily keep disjoint
triples, losing at most $3(s^3+1)$ members per kept triple.

In a fixed opening write each kept triple in increasing
order as $A,B,C$. Pierce the intervals $[A,B]$ with at most
$s$ points, and independently the intervals $[B,C]$ with at
most $s$ points. Group by a choice of these two points.
Within a group all $A$ positions precede all $B$ positions,
which precede all $C$ positions, using distinctness. For
each member record three ranks, one for each pair of lists
$AB,AC,BC$. A rank is the length of a longest sequence
ending at this member increasing in both lists of the pair.
Each rank is at most $s+1$ by the odd crossing construction.
Any two members occur in the same relative order in at least
two lists, so the later one in that pair has strictly larger
rank for it. The three ranks therefore distinguish all
members. This proves
$$
       r\le 3(s^3+1)s^2(s+1)^3\le48s^8,
$$
as claimed. No simultaneous
monotonicity across three lists is assumed.

## Taking the even lengths

In $s-1$ components use the two close choices at their
respective ends. Pair the changes of one edge, leaving at
most one unused. Each pair can independently add two edges,
as can each change of two edges by itself. The last component
can choose either parity, so first arrange an even starting
length. This proves (1) since there are at least
$\lfloor(s-1)/2\rfloor$ independent increments.

If the chosen graph is $K$ and the constructed cycle uses
$z$, both its incident edges are used in a fixed part on
$P$. Replace this section by the exterior tree route in
$B$ **before** choosing the parity. Its interior is outside
the entire real region, so simplicity and all increments
survive. If $z$ is absent no replacement is needed.

A dyadic-free graph requires the whole run (1) to lie strictly
between successive powers of two. This is an exact placement
constraint. Width alone does not establish the intersection.
A singleton exterior vertex has just a two-edge passage between
each pair and is excluded for a reason. More than three
attachment edges can also destroy the fixed-pair spacing proof.

## Why the incidence condition matters

Here is a control for the local implication with three contacts
but arbitrary incidence. On a 24-cycle mark $x,y,h$ at spacings
eight. Add two adjacent vertices $d,e$ and exactly the four
edges $xd,dh,he,ey$. Each added vertex is cubic. The unique
$x$–$y$ route internally in this component is $x,d,e,y$ of
length three. Using the third contact gives $x,d,h,e,y$ of
length four but spends $h$. Two such changes at a common $h$
would therefore conflict.

This example itself is dyadic-free. Any use of a marked arc
requires all eight of its edges, because the seven intermediate
vertices have degree two. Using all three arcs gives length
24. Using one or two requires between two and four additional
edges, since a simple cycle uses at most four incidences at
$d,e$ and there is no extra edge between marks. Thus the
lengths are in $[10,12]$ or $[18,20]$. With no arc only the
triangle remains. The 24-cycle is longest. The 21 intermediate
vertices of degree two prevent this local control from being
a counterexample to the full problem.
