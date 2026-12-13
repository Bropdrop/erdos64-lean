# Deleting one owner at an isolated pair

Use the [A/B hypotheses](../../boundary029/README.md). The graph
is finite, simple and cubic, of girth ten, with every edge on one
to three ten-cycles and a missing turn at every vertex. All
ten-cycles count as faces. Suppose there is no simple dyadic
cycle. The [contact theorem](../../boundary028/triple/README.md)
gives the following terminology.

* A contact is a double edge or a three-edge path with two
  wide owners and a narrow owner of its central edge. Here
  "double" counts the two faces using an edge in a simple graph.
* Face type $F_i$ means $i$ wide runs, $i\in\{0,1,2\}$.
  The face has $5-i$ contacts alternating with private edges.
  Distinct faces meeting one another do so in exactly one
  contact, along either one edge or three.
* In $H$ join the two wide owners of each three-edge contact.
  A component of $H$ on two vertices is an isolated pair.
  In the bipartite incidence graph use a bit coloring alternating
  on each face. Give each incidence the color of a fixed endpoint
  of the contact's central edge. A circuit is balanced if its
  sign sum is zero. Its order counts face vertices.

**Theorem (written proof with finite checks).** Let $S$ be any
nonempty set of faces satisfying the following two conditions.

1. No isolated pair has both members in $S$.
2. The incidence graph restricted to $S$ contains no balanced
   triangle (order three).

Count a contact at $f\in S$ as available if some other face in
$S$ meets $f$ there in **one edge**. Then some $f\in S$ has at
most two available contacts. This holds again on every nonempty
subset of $S$.

This extends the [independent selection theorem](../../boundary030/selection/).
It permits any number of consecutive faces of a longer path
or ring of $H$ to be retained. Retaining two wide faces does
not make their common contact available on either one unless
the narrow partner is also retained.

## A short-circuit lemma independent of exterior choices

Use any family of faces, with all their contact vertices and all
incidences of those faces. If a shortest balanced circuit in this
graph has order **four through eight**, its faces contain both
members of some isolated pair of the original $H$.

Order four follows from the [square classification](../../boundary029/small/).
For the other orders repeat the [five-to-eight calculation](../../boundary029/lifts/).
Only the bound on meetings of an exterior face needs changing.

Indeed all extra meetings between circuit faces occur in
the restricted incidence graph. The [shortcut lemma](../../boundary028/triple/README.md#extra-contacts-of-a-shortest-balanced-circuit)
uses only shortestness there. Hence there is at most one extra
meeting, a shortcut of length one or two whose sign after
switching the circuit to zero is one. The same widths, arc
positions, orientations, core tests and simultaneous tilings
apply. A face **outside the family** need not satisfy the
two-site bound of that calculation.

Run from the repository root

~~~sh
python3 -B research/boundary032/mixed/verify.py
~~~

An optional argument 5, 6, 7 or 8 runs that order. The
[driver](verify.py) reuses the earlier checker, inserting
[an arbitrary-site search](more.inc) before rejecting any
unsatisfied site in a tiling. Its output is compared in full
with the [original rows](../../boundary029/lifts/counts.txt).

A site is the path shared by the exterior face with a single
contact in the core, of visible length one or three. All such
sites lie among the required sites of the actual tiling, even
when two exterior wide faces are needed at the same visible
edge. Distinct meetings by a single exterior face have disjoint
sets of core owners by linearity. Start at the demanded site in
one fixed direction. For at least three sites the search tries
every order of further sites with disjoint owner masks, both
orientations of each, and all positive gap lengths giving total
ten. In particular the first new gap leaves room for the next
site, a further gap and site, and a closing gap. At most five
sites are possible.

The gaps have fresh disjoint interiors. A gap by itself against
the old core cannot make a cycle of length at most ten or 16
or 32. At length ten such a cycle would require a private edge,
so would be a constituent core face or the exterior face, yet
it uses one new gap and omits another. Each new gap contains a
private edge between contact runs. The function `allowed`
caches this necessary test on the unchanged core. The search
also inserts the gaps successively and tests every new simple
cycle up to length 32 by taking the new gap together with an
old simple path. Only the last gap can produce a ten-cycle,
and only the prescribed one. Every gap in the new search has
length at most five, since the other two gaps and three sites
cost at least five. The earlier tests for one or two sites are
unchanged.

The resulting table is identical even with the larger search
space. There are 18 surviving cores at order five, 24 at six,
and none at seven or eight. All tilings give an isolated pair
except eight entries of order six with short word 111441, width
mask 34, and no shortcut.

For these entries repeat the [two-partner proof](../../boundary029/six/).
The second wide runs required there have starting indices
16, 40, 20 or 24. An outside partner at one of them already
uses three edges. For **every** such index at each of the eight
masks, `extra_sites` checks the remaining seven edges with two
or more further sites. It tries all vertex-disjoint paths of
length one or three with degree-two ends in the core as sites,
in all orders and directions, filling the gaps by the same
positive lengths rule. It tests each gap separately against
the core and any surviving complete choice by the earlier
simple-cycle checker. None passes. The original one- and two-site
checks thus suffice, and their 24 simultaneous placements all
fail. This proves the lemma.
The old checker also prints a second six-face pattern subject
to its original shortestness hypothesis. That conclusion is
not needed here.

## A triangle with a wide-wide join

If any incidence triangle, of either sign, uses a contact at
which the two scheduled faces are wide, those two faces form
an isolated pair. To see this, `triangle` uses the original
[three-face core test](../../boundary029/small/check.py) with
the parity filter disabled. Put the wide-wide join first. Of
504 placements, eight pass. Their contact letters are LUX or
LYU and their gap pairs in order are $(3,3),(3,3),(4,4)$.
Thus on each of the two wide faces the other scheduled run is
a singleton, and in either three-edge gap only a single
one-edge run fits between the two obligatory private edges.
Both wide faces have type $F_1$. No assumption on exterior
faces or shortestness is involved.

## Passing to the selected incidence graph

Suppose, contrary to the theorem, every selected face has at
least three available contacts. Form the incidence graph on
$S$, dropping contacts with fewer than two selected owners.
If both wide owners are retained, at least one has type $F_2$
by condition 1. It has just three contacts, so the narrow owner
is also retained. Consequently **every remaining incidence is
at an available contact**. Each remaining contact is either
a one-edge meeting of two faces, or a complete triple.

This graph records all meetings of selected faces. It is still
linear and bipartite with girth at least six. Suppressing its
degree-two contact vertices gives a simple graph of minimum
degree at least three. Indeed no two faces have two common
contacts. The endpoint of a longest path has three neighbors
on the path, giving a theta with the middle neighbor as its
other end. Restore the suppressed vertices. Two of the three
paths agree in sign, so a balanced circuit exists. Choose a
shortest such circuit $C$ in the selected incidence graph.
By condition 2 and the short-circuit lemma its order $m$ is
at least nine. By the triangle calculation **no triangle in
this graph uses a wide-wide join**.

## Detours in the selected graph

Apply the [long-circuit argument](../../boundary029/long/) inside
the selected incidence graph. Here are the details of which
parts transfer, since some original contacts have disappeared
and a triple may now be a one-edge meeting.

Switch labels so every edge of $C$ has sign zero. The connector
and theta restrictions in that argument are purely graph
statements. In particular every exterior path between circuit
vertices of length below $m$ has sign one. Here the interior
is off $C$ and the path uses no circuit edge. The same holds
for a cycle of length below $m$ based on $C$. Distinct cycles
of length at most eight cannot share an edge. Among connectors
of length at most four there is at most one shorter than both
circuit arcs between its ends. Mark its endpoints exceptional.
An extra meeting of scheduled faces requires just such a
connector. At a face end $p$ choose the arc avoiding that
meeting. Otherwise choose a shorter arc at $p$, taking $p$ at
an exceptional face if possible or beside an exceptional contact
if both ends are contacts. Its length is at most five. All the
lifts with this protection are simple since every possible
meeting of their faces is recorded.

At three consecutive positions avoiding $p$ and exceptional
vertices, including the two intervening contacts, the
[start argument](../../boundary029/long/README.md#a-single-position-or-two-neighboring-positions)
applies. For a contact of degree two the two faces share one
edge, even if they were originally wide and narrow. This is
exactly what the double case needs. A contact of degree three
has its spare owner, as in the triple case. Each face has a
spare available contact, and no unused contact is needed beyond
the retained ones. Thus one can fix a single arc, or prescribe
the join cost at two neighbors with both complementary choices
retained. In the latter case the cost is zero or one at width
one, or three at width three. In either case one exterior
selected face meets the resulting simple cycle in just one edge
and its ends.

The [extension bound](../../boundary029/long/README.md#the-extension-bound)
gives $D=\lceil m/2\rceil-2$ successive replacements of one edge
by nine with fresh interior, including the first. In that proof
a tip has at least two remaining contacts with a single-edge
neighbor, and all obstructions to continuing with one of those
neighbors are visible in the selected graph. The graph argument
for two blocked continuations gives either a shorter balanced
circuit or a triangle formed from the last chain edge and an
alternative route. In the original proof three contacts at
the tip imply type $F_2$, used to ensure the opposite meeting
in this triangle is along one edge. Three retained contacts need
not imply that type here, but the triangle calculation above
gives the required one-edge meeting outright. Thus the exchange
of tips and the contradiction from the two returns near the
antipode still apply. Every prefix of the chain gives a simple
cycle.

The [length calculation](../../boundary029/arithmetic/) now
applies unchanged, including the two disjoint triples of
available positions used at order 15. The initial pair of arc
lengths at a position still sums to ten minus the two actual
join widths. No information on omitted contacts enters that
calculation. Only order 16 needs a separate argument in place
of the count of original runs.

## Order sixteen

Number the positions from $p=0$, reversing direction if needed
so that positions 1 through 6 and their intervening contacts
avoid the possible other exceptional vertex. This is possible
because at most one exceptional vertex away from $p$ and its
incident contacts needs to be avoided.

Choose a spare contact of position 3 and a one-edge neighbor
$Z$ there. If it meets no other part of $C$, use the single
start at this odd distance from $p$. Otherwise a connector
through $Z$ returns to $C$. Its length is three or four and
it closes with a circuit arc no longer than that. It cannot
return to position 3 by linearity. The short cycle has length
at least six.

If the intervening contact next to position 3 along that arc
has degree three, its spare face supplies the neighboring start
as in the start argument. If the return is to an adjacent face,
the meeting there with $Z$ has length one by the triangle
calculation. The start using exactly one of the two meeting
edges of $Z$ then gives complementary choices at width one.
Both kinds of neighboring start already suffice. In using
$Z$ here and below, it has no third meeting with $C$. Three
different contacts would give three legs to $C$ of length at
most two with pairwise negative sign sums, which is impossible.
The unused contact at position 3 is not incident to another
scheduled face, since 3 is not exceptional.

In the remaining case the short arc has length three or four
in incidences. It passes through the intervening face $v$ at
position 2 or 4, and ends at the next scheduled contact or the
next face. Choose a spare contact at $v$ and a one-edge neighbor
$Y$ there. This gives a single start. Any obstruction would
give a different short cycle sharing an edge at $v$ with the
one just found. In particular $Y$ is different from $Z$.

Arrange a start at $Z$ at the same time as the one at $Y$.
For a return to a face, choose its arc avoiding the contact
with $Z$, even if that contact is wide. Use the arc at 3
containing its meeting with $Z$. For a return to a scheduled
contact, $Z$ is its spare face. If it is narrow, choose zero
join cost there, avoiding its middle edge and both ends, and
again use the meeting at 3. If it is wide, choose zero join
cost there and avoid its meeting at 3. Now $Z$ meets the lift
just in the lateral edge used by the scheduled wide arc and
its ends. In either case the arc fixed at $v$ to start at $Y$
is compatible, since the choice at the face beyond that contact
is free to enforce the join cost.

Only positions 1 through 5 and position 0 have been restricted.
By the [six-choice theorem](../../../Erdos64/OddJoins.lean),
six consecutive free positions with fixed boundary bits let
us make the initial length divisible by eight. Extend the start
at $Y$ to six successive replacements. The face $Z$ cannot
occur on this chain since only the first chain face meets $C$.
It cannot meet the chain either. Otherwise from $Z$ one has
two direct legs to $C$ of length at most two and a third route
through the chain back to $v$ of length at most fourteen. Take
the first chain meeting so the third route is simple. Neither
direct leg can overlap this route internally, since a contact
of either direct leg on a chain face would give an additional
meeting of the chain with $C$. The three ends on $C$ are
distinct. Each pair of routes closes with an arc of at most
four incidences along $C$ to a cycle shorter than 32. Their
three sign sums cannot be pairwise different.

Thus the separate replacement at $Z$ remains available after
all six replacements, as in the [unit-width argument](../../boundary030/selection/README.md#a-seventh-replacement-at-order-sixteen).
Every increment $8j$ for $0\le j\le7$ is possible. The initial
length is at most $8m=128$ and divisible by eight, so these
increments reach a power of two. This contradiction completes
the proof.

## Consequence for global selection

Keep all faces outside isolated pairs, including every entire
long path and ring. Retain one owner of each isolated pair in
such a way as to avoid the directed balanced triangles, for
example by the [selection construction](../../boundary030/selection/count.md).
Start with the omitted faces marked. An unmarked face of type
$F_i$ can next be marked whenever at least $3-i$ of its
original contacts have lost all one-edge neighbors among the
unmarked faces. **Every such marking process must exhaust the
component**, for every permitted initial choice. Otherwise the
remaining family contradicts the theorem. This is a necessary
condition, and the argument does not show that an initial choice
always leaves a nonempty family unmarked.

## A simultaneous obstruction on the isolated pairs

There is a finite necessary condition involving just Boolean
variables and the incidences at the isolated pairs. Work in a
connected component. Introduce one variable per isolated pair,
specifying the retained face. Retain all other faces. Make a
list of forbidden partial assignments as follows.

* For each balanced triangle forbid retaining its three faces.
  By the [triangle classification](../../boundary029/small/README.md#the-other-wide-faces-on-a-triangle)
  these are three distinct isolated pairs, and the three
  selections are fixed. The directed triangles of pairs are
  vertex-disjoint since the unique narrow owner at each pair's
  center determines the outgoing arrow if there is one.
* For each face $f$ of type $F_i$ and each choice of $3-i$
  distinct contacts of $f$, forbid keeping $f$ while losing
  all one-edge neighbors at the chosen contacts. Drop an
  impossible condition. In particular a contact where $f$ is
  narrow cannot be lost since both wide owners could not have
  been omitted. Every other contact has just one relevant
  neighbor, which must be an omitted member of an isolated pair.
  Losing the chosen contacts specifies distinct variables.
  One omitted face cannot meet $f$ twice, and two opposite
  members of one pair cannot both be omitted. Keeping $f$
  specifies one further variable only if $f$ belongs to an
  isolated pair, in which case $i=1$. Its mate is never a
  one-edge neighbor. Thus these conditions specify at most
  three variables.

Remove duplicates. **There must exist a nonempty sublist on
$r$ variables with more than $r$ distinct conditions, in which
each of those variables is specified in both ways.** In
particular, no matching can assign the conditions to distinct
variables they mention. A condition of the second kind must
occur in this sublist, since the disjoint triangles alone do
not have this property.

Indeed every choice realizes one of the listed partial
assignments. Otherwise it gives a triangle-free selection in
the balanced sense with at least three available contacts at
every retained face. Take an inclusion-minimal sublist still
covering every choice. Each involved variable must occur with
both specifications, since otherwise choosing the opposite
value would leave a smaller sublist covering every choice.

For completeness, for a sublist $A$ let $N(A)$ be its set of
variables. A matching of all conditions to distinct variables
would allow us to violate each condition at the assigned
variable. Hence by Hall's theorem the maximum of
$|A|-|N(A)|$ is positive. Let $A$ attain this maximum. For
every sublist $B$ of the remaining conditions,
$|N(B)\setminus N(A)|\ge |B|$ by maximality applied to
$A\cup B$. Thus we can violate all remaining conditions at
distinct variables outside $N(A)$. It follows that $A$ alone
already covers every choice, so it is the entire minimal
sublist. This proves the assertion.

This obstruction tests the **initial** deletion thresholds.
It does not replace the stronger requirement that every
triangle-avoiding choice must start a deletion process which
continues all the way to exhaustion.
