# At most two links between arbitrarily long clean paths

Assume the [contact hypotheses](../../boundary029/README.md).
Throughout, the finite simple graph is cubic of girth ten, every
edge belongs to one to three ten-cycles, at each vertex some
turn is missed by all ten-cycles, and there is no simple dyadic
cycle. All ten-cycles are faces. Two faces are adjacent in $H$
when their intersection is a path of three edges. At such a
contact both are wide and a third face uses the central edge.

A **clean path** is a list of one or more distinct consecutive
faces of $H$ with no other meetings among them. Take two such
lists $A,B$, disjoint as lists of faces, with no wide partnership
between lists. They need not be whole components. A link is a
contact meeting both lists, counted once even if there are two
wide owners on one list. It identifies one edge, including its
endpoints. The union of a clean path is bipartite, by extending
an alternating coloring one face at a time along the shared paths.
The sign of a link is the difference modulo two of the two colors
at either common endpoint.

**Parallel link theorem.** There are at most two links between
$A$ and $B$. Two must have different signs, except when both
lists are entire isolated pairs in $H$. A link-free ring of $H$
and a clean path in a different component have at most one link
between them. Two link-free rings likewise have at most one.

Here link-free on a ring means the prescribed consecutive wide
partnerships are its only internal meetings. No restriction is
placed on contacts elsewhere.

## A balanced circuit with two one-edge joins

We first prove the following extension of the
[clean circuit theorem](../../boundary030/chains/README.md).
Take a balanced incidence circuit with exactly two one-edge
joins. The other joins use the full three-edge paths between
wide owners. The two one-edge joins separate the faces into
two nonempty paths, called the arms. Assume the arms are clean
and have no wide partnership across them. Allow **one further
link** between the arms.

The only possibility is the clean balanced square on two
isolated pairs. With no further link this is precisely the
earlier theorem. The [short circuit classification](../../boundary029/small/README.md)
settles orders three and four, including any further links.
There is no order two by linearity. Suppose henceforth that
there is one further link.

Delete the scheduled common intervals from each face. The
two remaining arcs have lengths $d,e$ summing to ten minus
the two adjacent widths. Choosing one per face and joining
their ends at the common intervals costs zero or the width
at each join. Every such length is even by balance. One end
of the further link is a singleton on a face and lies strictly
inside one of its arcs. Avoiding that arc makes the lift simple,
because the unscheduled meeting is entirely avoided on one side.
Every arc used goes from one contact to another and contains a
private edge. Thus length ten is also forbidden.

### Large orders

Write $m$ for the number of faces. Fix the shorter arc at the
protected position unless it contains the singleton, breaking
ties to avoid it. If forced onto the longer arc then the shorter
has length at least three, since the singleton is strictly
interior. The fixed arc therefore has length at most five.

For $m\ge50$ reserve the next ten faces, including the boundary
joins. Apply the [ten-position calculation](../../boundary030/chains/README.md#the-length-interval)
with mean arc sum $M$ on this block. The mean arc sum on the
whole circuit is $2m+4$. On the remaining string first ignore
the protection. Make the internal joins empty, choosing the
cheaper complementary assignment. Or fill all these joins,
choosing the more expensive assignment. The first outside cost
is at most $2m+4-M$, the second at least $5(m-10)-3$.
Fixing the protected arc at the end of this string changes either
cost by at most nine, since the arc difference is at most six
and only one internal join changes. Interpolate by changing one
other position at a time. Each change alters the outside cost
by at most eight. For any assignment the ten positions give all
costs of the required parity from $\min(40,M+4)$ through 47.
Thus all even totals from
$$
                        2m+18 \quad\text{through}\quad 5m-16
$$
occur. The extra slack accounts for rounding at both ends.
The interval spans a factor of two for $m\ge52$. At $m=50,51$
it contains 128.

### Finite calculation

Run `python3 -B research/boundary032/parallel/check.py`.
The [checker](check.py) uses the length pairs, monotone mask
pruning and core cycle search of [packet 030](../../boundary030/chains/check.py).
With incoming and outgoing widths $a,b$, allow every split of
$10-a-b$ into two positive arc lengths, except the split $2,2$
at two wide runs where the gaps are one and three.

In `masks` put the protected face first and start with masks
$(2^u,0)$ for the fixed length $u$ just described. The two masks
index the previous arc and bit $i$ represents cost $i$. Across
width $a$ pass from $x,y$ to
$$
          ((x\cup (y+a))+d,\ (y\cup(x+a))+e)
$$
where addition shifts a set of lengths. Also interchange $x,y$
to allow the other twist. Track the starting and next widths
and the number of one-edge joins. Under the same key a pair of
subsets suffices in place of any superset by monotonicity.
Close at the starting width in both directions, requiring two
one-edge joins. The nonempty closed masks have constant parity.
Every even mask hits a forbidden length from orders 8 through
49 inclusive.

For orders five to seven the routine `small` puts the one-edge
joins before faces zero and $j$, $1\le j\le\lfloor m/2\rfloor$,
by rotation and reflection. Start with the shorter arc first,
and at every later position order the arcs so equal choices pay
zero at the preceding join. Try both length orders there.
The closing twist is forced by even parity of the all-zero
choice. Try every binary word of arc choices.

A hit of length at most ten or 16 survives any single additional
identification. Indeed even if a lift traverses both copies of
the identified edge, its image is cyclically nonbacktracking.
The neighboring edges of a traversed copy lie outside the shared
edge. The two identified copies have disjoint ends before gluing
and the only new identifications are between these copies.
Only the two copies of the mark are identified as edges by the
full intersection rule. Two consecutive edges therefore cannot
collapse to the same edge.
A repetition would split the walk into two nonempty internally
nonbacktracking closed walks, each containing a cycle of length
at least ten. A simple ten-cycle is excluded by private edges.

For any longer hit, both copies must have been visited or the
lift stays simple. At an arc the extra link lies on a strictly
interior edge of that arc. This includes the middle edge of
a wide run with a partner outside the two arms. At a scheduled
three-edge join only its middle edge can be identified, and
this is visited only when the join is paid. No other sites
exist. Enumerate all pairs of such sites on opposite arms
visited in every hit, or all pairs if there are no hits.
Two scheduled three-edge joins cannot share their centers.
Consecutive faces cannot meet again, so reject sites having
such owners. Try both directions of gluing. The core now
contains all the intersections of the listed faces. Trace
simple cycles through length 32 from their least vertex in
both directions. Reject any length below ten, 16, 32, or an
additional ten-cycle. A new ten-cycle in this union could
have no private edge, while every ten-cycle has one.

| $m$ | $j$ | Length and twist words | After short hits | Gluings tested | Left |
|---|---:|---:|---:|---:|---:|
| 5 | 1 | 400 | 0 | 0 | 0 |
| 5 | 2 | 750 | 0 | 0 | 0 |
| 6 | 1 | 800 | 8 | 320 | 0 |
| 6 | 2 | 1500 | 20 | 800 | 0 |
| 6 | 3 | 1500 | 18 | 852 | 0 |
| 7 | 1 | 1600 | 203 | 0 | 0 |
| 7 | 2 | 3000 | 430 | 2 | 0 |
| 7 | 3 | 3000 | 411 | 4 | 0 |

This proves the extension.

## Minimizing the two arms

A link touches one face or two consecutive faces in each list.
Represent its support by the rectangle of those two index sets
in $A\times B$. Every cell specifies a pair of meeting faces.
Different rectangles are disjoint since a pair meets at only
one contact. A rectangle has at most two cells.

Suppose two links have the same sign. Over all such pairs choose
two cells, one in each link, at minimum Manhattan distance.
Use the index intervals between the two cells as the two arms.
These arms give a balanced circuit. Indeed, if a link uses a
wide pair, its chosen face is the nearest one along that arm,
so the pair's other face is outside the arm. If both chosen
faces on one arm coincide, that arm has just one face. Thus
no scheduled width-three contact is used again by either chosen
link. Balance follows by the consistent coloring on each arm.

Consider the box spanned by these cells. Every other link meeting
both arms has a cell in the box. Its sign must be opposite to
the chosen sign. Otherwise its distances to both chosen corners
would have to be at least the minimum, yet they sum to that
positive minimum. If two additional links occur, their cells
must themselves be at minimum distance. This forces the other
two corners of a nondegenerate box, since the original corners
are occupied. The four corners then give a balanced incidence
square with all four joins of width one. Indeed the contacts
are distinct and each sign occurs twice. This contradicts the
[square classification](../../boundary029/small/README.md).
Thus at most one additional link occurs.

The previous section now forces the two isolated pairs. These
are entire components of $H$, so the original two lists must
be exactly these pairs. They have at most two links by the
[pair classification](../../boundary029/pieces/README.md).
In all other cases equal signs have been excluded, proving the
path assertion.

## Cutting a ring

A link-free ring of order $r$ has $r\ge7$ and is unbalanced
by [packet 030](../../boundary030/chains/README.md#rings).
Every interval of $r-2$ consecutive faces is a clean path.
Each link to an external clean path is visible in at least
$r-2$ such intervals. Each interval sees at most two links,
so the total is at most $2r/(r-2)<3$.

Suppose there are two. The external path joins their attachment
nodes by a unique span in the subdivided path, as in the
minimum-distance construction. On the ring the two attachment
nodes are distinct, since each degree-two face has just one
singleton and each wide contact has just one narrow partner.
There are two spans between these nodes in the subdivided ring.
Each gives a simple incidence circuit with two one-edge joins.
Their symmetric difference is the unbalanced ring, so exactly
one is balanced.

The only possible extra meeting comes from the omitted ring
span. If it has at least three incidence edges there is no
such meeting. At two edges between contact nodes the intervening
face is omitted and again there is none. The other two cases
are a single incidence or two edges between faces. A face end
of this omitted span uses a singleton link and a scheduled wide
run, leaving an unscheduled wide run shared with the other
end face or with the wide owner at the other scheduled link.
These are precisely the [one extra wide meeting cases](../../boundary030/chains/README.md#one-extra-meeting)
of packet 030. The clean case cannot be the exceptional square
since the ring faces have degree two in $H$. Thus two links
are impossible.

Finally cut one of two link-free rings in the same way. Each
retained interval has at most one link to the other ring.
Averaging gives at most $r/(r-2)<2$ links in total, as claimed.
