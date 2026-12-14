# Starting and extending detours without an incidence girth assumption

**Theorem.** Let the faces be all ten-cycles in a finite
nonempty simple cubic graph of girth ten. Assume each edge
lies on one to three faces and at each vertex some pair of
incident edges is on no common face. If there is no simple
dyadic cycle then the contact incidence graph from the
[A/B reduction](../../boundary028/triple/README.md) has a
balanced circuit with at most eight face vertices.

Indeed the reduction provides a balanced circuit. Suppose for
contradiction that a shortest one has length $2m$, $m\ge9$.
Let $C$ be such a circuit. A position is a face on $C$. Each
incidence vertex off $C$ is still either a face or a contact.
Each face has at least three contacts. Each contact consists
of a single double edge or a run $dtd$ with two wide faces and
one narrow face. A face can always choose another face at a
specified contact meeting it in a single edge. Use the narrow
neighbor for a wide face.

The incidence graph is simple, bipartite and linear, so its girth
is at least six. Any theta on fewer than $2m$ edges is impossible
since two paths have equal signs and give a balanced cycle.
In particular distinct cycles of length at most eight cannot
share an edge. Indeed two distinct cycles sharing an edge contain
a theta in their union, using an excursion off the first cycle
together with its two arcs. Switch signs so all edges of $C$
have label zero. A path of length below $m$ between distinct
vertices of $C$ with interior off $C$, using only edges outside
$C$, has sum one by closing along a shorter arc. The same holds
for a simple cycle of length below $m$ based at one vertex of $C$.

## The exceptional connector

Consider connectors between distinct vertices of $C$ with interior
off $C$, no edges of $C$, and lengths at most four. Distinct
connectors have disjoint interiors. For otherwise their union
has at most eight edges. With three or more distinct ends, it
contains a tree joining three of them through the interior
(off $C$) vertices. Its three pair paths must all have sum
one, impossible. With the same two ends two different connectors
have symmetric difference a nonempty even subgraph with label
sum zero. It has at most eight edges, so by girth it is a
single balanced cycle.

Call a connector long if both arcs of $C$ between its ends are
strictly longer than the connector itself. There is at most one
long connector. Two give the usual
[shortcut contradiction](../../boundary028/triple/README.md#extra-contacts-of-a-shortest-balanced-circuit).
Indeed in the nonalternating case replace two disjoint longer
arcs, also valid for one common end. In the alternating case
the balanced circuits using both connectors and opposite gaps
have total length at most $2m+16<4m$. All other connectors
together with their shorter arc are cycles of length at most
eight. These short cycles share no edges.

Any unwanted intersection among scheduled faces of $C$ gives
a connector of length one or two, necessarily long by girth.
Protect a face end $p$ by choosing its arc avoiding the unwanted
contact, as in the [incidence lift](../../boundary028/incidence/README.md#making-a-simple-initial-cycle).
If there is no such intersection, $p$ may be chosen freely.
Call the two ends of the possible long connector exceptional.

## A single position or two neighboring positions

Take three consecutive positions and the two intervening
contacts, none exceptional or equal to $p$. We can arrange
one of the following kinds of start to a detour chain.

* One of the positions has a contact outside the two scheduled
  ones. Choose a neighboring face $z_1$ there with one-edge
  intersection, and force the arc containing this edge.
  The chosen face meets no other face or contact of $C$.
* Two neighboring positions can prescribe their join cost
  and still use **both complementary choices** realizing that
  cost. The join has width one (cost zero or one) or width
  three (cost three). An outside face $z_1$ meets each such
  lift exactly in a single edge, and has no other meetings
  with $C$ beyond the specified ones below.

In both cases replacing the edge by the other nine edges of
$z_1$ gives an increase of eight. The outside face is fixed
independently of the rest of the lift.

To prove this, first try a single start at each of the three
positions. A failure at the middle face $u$ gives a connector
through the chosen contact $e$ and neighbor $z_1$ back to $C$.
Indeed $e$ is outside $C$ and has no other scheduled face by
nonexceptionality at $u$. Any unwanted meeting gives a connector
of length three (back to a scheduled contact) or four (through
another contact to a scheduled face). It ends at a different
vertex by linearity. Take its short cycle. The shorter arc on
$C$ begins through one of the two intervening contacts $c$.
Its length is at least two, since girth excludes a cycle of
length below six.

If $c$ is a triple contact, take its third face as $z_1$ instead.
It is off $C$ and cannot have another meeting with $C$. Otherwise
a connector from $c$ of length at most three would exist, by
following the third face to an additional contact or through
one to a scheduled face. This would be another short cycle
sharing an edge at $c$ with the first one, since both circuit
edges there already lie in the first cycle. If the scheduled
faces are both wide, use the full three-edge join, so the spare
face meets the lift on its central edge. For a mixed contact
use join cost zero. The spare wide face meets the lift in just
the lateral edge used by the scheduled wide arc adjoining the
chosen common endpoint. Either complementary choice works.

Otherwise $c$ is a double contact. Let $v$ be the next face
across $c$. If the short arc continues beyond $v$, every unused
contact at $v$ gives a single start there. A blockage would
require another short cycle sharing a circuit edge at $v$.
If it ends at $v$ then the connector has length four through
$e,z_1$ and a contact at $v$. Unless $v$ itself offers a single
start, its attempted start must give this very connector, since
any short cycle starting through that same outside contact
would share its incidence at $v$. In particular the contact
between $v$ and $z_1$ is a single-edge meeting. The exterior
face $z_1$ has no further contact with $C$. Indeed three different
connections to $C$ from this face of length at most two would
give three pairwise negative sums, impossible. For repeated
ends linearity rules out a cycle of length at most four.
Force the arc at $u$ containing its meeting edge and that at
$v$ avoiding its meeting edge, or reverse both. In either case
the same join cost is prescribed and only the intended edge
of $z_1$ is used. This proves the alternatives.

## The extension bound

For any of these starts put $D=\lceil m/2\rceil-2$. We can
take $D$ successive single-edge detours, including the first.
An admissible chain begins with the chosen $z_1$ and continues
to new faces through distinct contacts, each meeting the preceding
face in one edge. From the second outside face onward no other
meeting with the circuit or an earlier face is allowed. Each
prefix gives a simple cycle since the next contact is on the
nine-edge replacement and the next replacement has fresh interior.

For counting, take as root $r$ the starting position or, in the
case of the spare face of a scheduled contact, that contact itself.
For a two-position start via an outside face adjacent to both,
take the first position as root and remember the other attachment
to $C$. Tracing the chain from $r$ to its $k$th face takes
at most $2k$ incidences.

Suppose a longest chain stops at $k<D$, at tip $t=z_k$.
For $k=1$ in the case with two separate attachments of $z_1$
to $C$, choose any third contact there and a single-edge
neighbor. A blockage would give a third route to $C$ of length
at most four. Together with the two original two-step routes
this contradicts the sign rule. More precisely stop the third
route on first hitting either original route or $C$. Hitting
an internal vertex of an original route gives a cycle of length
at most five, impossible. Otherwise the three routes have all
pairwise sums one, even for coinciding ends on $C$.

In all other cases at least two contacts remain at the tip.
At each choose a single-edge neighbor. Each blockage gives a
return path of at most four incidences to $C$ or to the earlier
chain off $C$. Follow the contact and its chosen neighbor,
stopping on first return or continuing through the contact
responsible for an unwanted meeting. An additional contact
with the predecessor is excluded by linearity. A return to the
tip itself would contradict girth.

Two such paths from distinct tip contacts cannot both reach the
earlier chain off $C$. They give distinct cycles sharing the
last chain edge, hence a forbidden theta on at most $2k+8<2m$
edges. Nor can both reach $C$. Together with the original route
to $r$ this would give three pairwise negative sums, since
$\max(8,2k+4)<m$. To justify disjointness in this last test,
suppose the two new routes meet internally. At the first
common vertex along one route the two initial portions are
internally disjoint. Both have length at most three, so girth
forces length three for both, leaving one edge each. These
portions form an unbalanced cycle. Substituting one for the
other preserves the length and reverses the sign, impossible
on combining each with the route to $r$. For two returns with
different kinds of target, sharing an internal vertex would
likewise allow this substitution, giving two routes back to
the earlier chain off $C$ and the forbidden theta above.
Consequently there are exactly
two available contacts and the tip has three contacts in total,
so is of type $F_2$.

One route reaches $C$ at $b$, the other returns to the earlier
chain at $a$ via a path of length $s\le4$. Let $d$ be the chain
distance from $a$ to $t$. Then $d+s$ is even by bipartiteness
and at least six by girth. The shortcut from $a$
to $t$ changes the sign since the small cycle it creates is
unbalanced. Taking the original route from $r$ to the tip and
on to $b$ gives sum one, so taking the shortcut would give sum
zero. Unless $s>d$ the shortcut still has length at most
$2k+4<m$ from $r$ to $b$, impossible. Hence $d=2,s=4$.
Here $a=z_{k-1}$ and the alternative route from $a$ to $t$
passes through a face $x$. The three faces $a,t,x$ form an
incidence triangle. Its contact between $a,x$ cannot be wide-wide
by the [short triangle restriction](../short/README.md) at
the opposite face $t$.

Replace the last chain face $t$ by $x$. The contact at $a$
is now known to be a one-edge meeting. The new tip has no
other meeting with the earlier chain or $C$. Such a meeting
would give another return along the route from $t$ through
$x$, of length at most four. For a meeting with $C$ this
contradicts the two-return test above. For a meeting with the
chain it gives a second cycle sharing an edge of the triangle,
on a union of at most $2k+8$ edges. The exchanged chain is
therefore admissible and maximal in length.

Write $P$ for the length of the original route from $r$ via
$t$ to $b$. Taking the two-edge-longer shortcut gives a
balanced closure with a shorter circuit arc. Hence
$$
          P+2+\operatorname{dist}_C(r,b)\ge2m,
     \qquad P\le 2k+4\le m-1 .
$$
Thus $b$ lies within one incidence of the antipode of $r$.
Apply the same reasoning to the exchanged tip $x$. Its return
through $t$ to $a$ is the earlier-chain return, so there is
another return to $C$ ending at $b'$ within one incidence of
the same antipode. Here the return through $t$ may be taken as
the chosen blockage since $t,x$ meet in one edge.

The paths from $a$ through the two tips to $b,b'$ have lengths
at most six each and equal signs by the common prefix from $r$.
They meet only at $a$ and possibly the common end. A further
meeting of the two returns would give a path between $t,x$
off the triangle of length at most eight, forming a forbidden
theta with that triangle. Neither return can revisit the
triangle internally since this gives another short cycle
sharing edges with the triangle. Thus their union, closed by
at most two incidences along $C$ if necessary, gives a balanced
cycle of length at most fourteen. This contradiction proves
the extension bound.

## Matching the arithmetic cases

Apply the [length calculation](../arithmetic/README.md) to the
circuit lift with the choices above. The reserved position $p$
has chosen length at most five. Indeed when avoiding a contact,
the discarded arc contains at least one contact edge with at
least one step on either side. When unrestricted choose the
shorter arc. The actual common paths at the scheduled contacts
have widths one and three. The arcs at a two-position start can
be switched simultaneously. There is no restriction on the other
positions. The chord protection ensures simplicity for all these
choices. Balance gives an even cycle for each choice.

Choose $p$ at a face end of the long connector when possible,
at the required end for protection if necessary. If both ends
are contacts take $p$ next to one of them. Thus in a run of
positions avoiding $p$ there is at most one further exceptional
face or intervening contact to avoid. After deleting $p$ there
is a run of at least three consecutive available positions even
at $m=9$, since the other exception splits the remaining positions
into at most two runs with at least $m-2$ positions in total.

The length calculation handles every complementary two-position
start. For a single start there is no spacing restriction except
at orders 15 and 16. At order 15 avoid also the two
neighbors of $p$. There are still two disjoint available triples
of consecutive positions. Indeed at least $m-4$ positions remain
in at most two runs. This supplies either a complementary pair
or two distinct single starts, each nonadjacent to $p$, as
required. Each is available on its own. There is no need to
perform detours at two different starts simultaneously.

### Order sixteen

Call a position odd if it is an odd number of positions from
$p$. A single start at an odd position suffices. Suppose there
is no such start, no complementary pair and no solution yet.
Fix one available single start, say $u$. By the length calculation
we may assume the following for the free positions (all but
$p,u$).

* Every join between two free positions has width one.
* No free position has an arc of length at least six.
* No adjacent free positions both have an arc of length at least
  five.

Avoid $p,u$ and the possible other exceptional position or
contact. At least thirteen positions remain in at most three
runs. Choose an odd position $w$ with two available positions
on each side in the same run. This is immediate if any run
has length at least six. Otherwise some run has length five.
It must have an end next to $p$ or $u$, since just one other
exception cannot bound it at both ends. That end is odd as
$p,u$ are even, so its center is odd, as required.

Every contact at $w$ apart from its two scheduled ones is
blocked, giving its own short cycle as in the starting argument.
Each cycle uses a different one of the two circuit incidences
at $w$. In particular $w$ has at most four contacts. A spare
contact cannot be a triple where $w$ is narrow. Either of its
two wide neighbors could be used, and two blockages would give
distinct short cycles sharing the same incidence. The first
scheduled contact along a blocking cycle must be a double,
since a triple there would give a complementary pair.

If $w$ has three contacts, its runs have lengths $3,3,1$.
At least one scheduled contact is a double, so the other is
wide at $w$. The join there has width one, so the two free
arcs at $w$ have lengths two and six (one lateral edge is kept
at each end of the wide run). This is excluded. Hence $w$ has
four contacts, with runs $3,1,1,1$. Its two scheduled contacts
must both be doubles, since the two blockages use different
sides. Its arcs have odd lengths summing to eight, hence three
and five. One spare is an isolated double since the spare
one-edge run cannot be narrow at a triple.

Take the blocking connector for this spare double. It has
length three or four, starting through the double and an
outside face $z$. Its companion arc along $C$ goes through
the scheduled double to a neighbor $v$ of $w$. If it ends at
$v$, we have an incidence triangle containing two double
contacts. By the [triangle list](../short/README.md) its last
contact is also a double. Thus $z$ meets $v$ along one edge,
and the complementary-pair construction applies even if $v$
itself offers a single start. If the companion arc has length
three, it ends at a triple contact of $v$, since an incidence
is needed from outside the circuit. This gives an incidence
triangle with exactly two doubles, again impossible.

So the companion arc has length four. Both scheduled contacts
at $v$ are internal to it and must be doubles, since a triple
there gives a complementary pair. Both positions on either side
of $w$ were kept available for this reason. With two scheduled
doubles the arcs at $v$ are odd, hence one has length at least
five. The adjacent free positions $w,v$ contradict the last
arithmetic restriction.

Thus every case gives an initial length whose gap to a power of
two can be filled by a prefix of the constructed chain. This
contradicts the absence of a simple dyadic cycle.
