# A global circuit argument allowing repeated turns

**Theorem.** Consider a finite nonempty family of simple ten-cycles
in a simple graph. Call them faces. Give them a bipartite incidence
graph $B$ with faces on one side and contacts on the other. Suppose
the following.

* Each contact is incident with at least two faces. The graph $B$
  has girth at least **18**. In particular two faces share at most
  one contact.
* Faces without a common contact are disjoint. Faces at a common
  contact meet in one path of length **one, three or five**, including
  its vertices. At each face the intersections belonging to different
  contacts are contained in pairwise vertex-disjoint subpaths of
  the face, one per contact.
* Each face has at least **three** contacts at which some other
  incident face meets it along a single edge. Call these contacts
  usable at that face.
* Label incidences by bits so that at a contact the sum modulo two
  of the labels of two faces is the difference of their alternating
  vertex colors on the common path. This condition holds automatically
  if each contact has a vertex common to all its faces, by taking the
  color there. It also holds at every two-face contact.

Then the union has a simple cycle of dyadic length at least four.

This theorem permits adjacent shared edges on a face, multiple faces
on one edge and repeated turns. There is no requirement that shared
edges be alternating. The price is a restriction on short circuits
in $B$, measured in **incidences**, not on the order of the graph.
For instance the [path case with multiplicity up to three](../triple/README.md)
gives exactly this representation when the shared components are
single double edges or double–triple–double paths. A wide face can
use its narrow neighbor at a triple edge, and conversely.

## Short connections to a minimum circuit

Call a circuit balanced if its bit sum is zero. Suppress the degree
two contacts, adding labels on each suppressed path. The resulting
graph is simple by girth and has minimum degree at least three.
An endpoint of a longest path and three of its neighbors on that
path give a theta with the middle neighbor as other branch vertex.
Two of its three paths have equal bit sum. Restoring suppressed
contacts gives a balanced circuit. Take a shortest one, $C$, of
length $2m$, $m\ge9$. Flip labels on all edges at a vertex as
needed to make the labels on $C$ zero. Such flips preserve every
circuit sum.

A connector joins distinct vertices of $C$ using no edge of $C$
and with interior outside $C$. We need these facts.

1. There is no connector of length $r$ when $m+r<18$, by closing
   along a shorter arc. Each connector of length at most eight
   is shorter than **both** arcs between its ends, by girth.
   Its sum is one since otherwise replacing the longer arc
   contradicts minimality.
2. For $s\le8$ and $m>2s$, there is **at most one** connector of
   length at most $s$. Two with disjoint interiors must have four
   alternating ends. Indeed identical ends give a short balanced
   circuit. With three ends, replace the two arcs going in opposite
   directions from the common end to the other ends, each avoiding
   the remaining end internally. With four nonalternating ends
   replace the two disjoint arcs joining the specified pairs.
   Either replacement shortens the circuit and changes parity twice.
   For alternating ends the two balanced circuits using both
   connectors and opposite gaps have total length at most $2m+4s$,
   less than $4m$.
3. To complete item 2, suppose the interiors meet. Their union is
   a tree by girth. If distinct, the paths have at least three
   different ends on $C$. The tree paths between any three of
   these ends have interiors off $C$ and lengths at most $2s<m$.
   Each must have sum one by closing along a shorter arc. This
   is impossible since the three sums add to zero.

## Making a simple initial cycle

Traverse the faces in circuit order. At each junction remove the
actual common path from both faces. On face $i$, with incoming
and outgoing path lengths $a,b$, choose one of the two remaining
arcs, of positive lengths $d,10-a-b-d$. At a junction join
the contacts using the whole shared path if they are different,
or use just the common vertex. The length $L$ is even by balance,
counting the color flips on edges of the traversal and the color
changes between faces. Moreover $L\le8m$, since each arc has
length at most $9-a-b$ and each removed path can be used at most
once. Each arc has positive length so $L\ge m$.

An unwanted meeting between circuit faces requires an extra
incidence between a face and contact on $C$, or an outside
contact between two circuit faces. These are connectors of
length one or two. If present there is just one. Protect its
face end (one end suffices if both ends are faces) by taking
the arc avoiding that entire contact interval. This is possible
because that interval is disjoint from the two scheduled intervals.
The scheduled joins cannot visit that interval on the protected
face. The traversal is now simple for all other choices. Different
faces have no other intersections except the intended junctions,
and consecutive arcs use only the prescribed ends there.

We will leave **six consecutive unprotected faces** free. For
every fixing of all other choices we can achieve $8\mid L$.
Indeed [check.py](check.py) calculates the possible residues
in the six positions and their seven bordering and internal
joins. At a step store two residue sets indexed by the last
arc choice, and the width $a$ of the next join. Start with
$\{0\},\varnothing$ at the fixed predecessor. Either ordering
of the two old sets $P,Q$ is possible, depending on which
preceding endpoint coincides with the start of the shorter arc.
The two new sets for outgoing width $b$ are
$$
  (P\cup(Q+a))+d,\qquad (Q\cup(P+a))+(10-a-b-d).
$$
Here additions are modulo eight. Try all widths in $\{1,3,5\}$
and $1\le d\le(10-a-b)/2$. Deduplicate equal triples, which
have identical continuations. Finally take $P\cup(Q+b)$ in
either ordering. After six positions the 54 states give exactly
the masks for all four even or all four odd residues on closure.
The total is even, so some choice works.

## Detours and possible conflicts

At any chosen circuit face $u$ with no unwanted contact at that
face, take an unused usable contact and a single-edge neighbor
$z$ there. Force the option at $u$ containing this edge. This
does not constrain any other option. At $z$ there are at least
two different further usable contacts. Each gives a candidate
second step to another face $w$. In $B$ the chain through $z$
to $w$ has length four. It does not backtrack. The two choices
use different contacts after $z$.

If the selected extra faces have no unwanted meetings with the
circuit faces or with each other, any first step and then its
optional second step add eight apiece. Replace the selected edge
by the other nine edges of $z$, which contain the next slot,
then do the same with $w$ if desired. Every added path has
fresh interior, so the cycles remain simple. With $p$ first
steps and $q$ compatible second steps we obtain **all** increases
$8j$, $0\le j\le p+q$, taking first steps before second steps.

For clarity, the following are the distance tests for these
meetings. They apply before choosing the six free arcs.

* To exclude an extra face meeting $C$ anywhere except the
  intended start, exclude connectors from the start of length
  at most four for a first step and six for a second. Indeed
  the chain reaches the face in two or four incidences. Another
  contact with a circuit face takes at most two more. Stop at
  first return to $C$, even if it is at a circuit contact. A
  return to the start, or a repeated internal vertex of such a
  walk, is excluded by girth after removing any backtracking.
  In particular if the incoming contact itself is shared with
  another circuit face, truncate there and continue directly
  to that face. The designated parent meeting is allowed.
* Once these tests pass, a conflict between two starts gives a
  connector of length at most six for two first steps, eight
  for first against second, ten for two second steps. Follow the
  two chains to their meeting faces, adding the two incidences
  through a common contact if the faces are distinct. Trimming
  any repeated portion leaves a connector. Within one chain an
  extra contact would violate girth. Thus **no conflict** with
  bound $b$ is possible if the two starts are at cyclic distance
  $j$ in face positions and $2j+b<18$.

We give the counts to reach the least power $P\ge L$.
The required number $t=(P-L)/8$ is an integer and
$t\le m-1$ since $P<2L$.

### Nine to twelve faces

There is no unwanted circuit contact. Fix the $m-6$ consecutive
positions outside the six free ones as first steps. They are
compatible since $2(m-7)+6<18$ and $m+4<18$.
For $m=9,10$ take second steps from all these positions. We have
$m+6<18$ and $2(m-7)+10<18$. At ten this supplies eight,
and $t\le7$ because $L\le80$. At nine it supplies six.
The only way to need seven is $L=72$. Equality in the length
bound requires the omitted arcs to have length one and all
joins to be used. (The bound sums to $9m-\sum a$, so the
widths are in fact all one.) Change just one of the six free
choices. This drops the length by eight to 64.

At eleven take second steps from the two central adjacent
positions of the five starts (positions 2 and 3). The same
tests exclude conflicts. At twelve use one second step at
position 3 of the six starts, at distance at most three from
each of the others. The only possible obstruction is a connector
of length six back to $C$. Its end must be antipodal by girth.
At most one of the two candidate extensions can have such
a return. Two distinct routes to that antipode would make a
cycle of length at most twelve, and the routes differ after
their common first step. Thus we obtain seven steps at either
order, enough since $L\le96$.

### Thirteen to sixteen faces

Again $t\le7$. There is at most one connector of length at most
six. At thirteen its length must be at least five, so it cannot
block an individual first step. If it could cause a conflict
between two first steps, put one of those ends among the six
free positions. Use the remaining seven as first steps.
At fourteen or fifteen there is no chord or extra circuit
contact of length one or two. Put one face end of the possible
connector among the six free positions if any face end exists,
and skip the other end as a start. At sixteen skip both ends
as starts and choose the six free positions away from any
protected end. This leaves at least seven first steps in each
case.

### Seventeen or more faces

There is at most one connector of length at most eight.
Skip its face ends as starts. This costs at most two positions,
leaving a run of at least seven consecutive available starts.
Reserve seven in a row for two steps each, and take the six
free positions elsewhere, away from a protected end if one
exists. To see the spacing, if there is a protected end, take
the longer available run on either side of the skipped ends.
It abuts the protected end on one side. Put the seven next to
that end, leaving at least nine consecutive positions on the
other side of the seven, excluding the protected end. With no
protected end the complement of the seven is itself a run of
at least ten.

Use every available position outside the six as a first step.
There are at least $m-8$. All first steps are compatible, and
no candidate second step on the reserved seven meets $C$ or
conflicts with a different first step. These conflicts would
require the excluded connector of length at most eight.

For second against second only pairs at distance at least four
among the seven can conflict. For each such pair at most **one**
of the four combinations is forbidden. Indeed a conflict gives
a length-ten path between the starts, since any shorter path
has even length at most eight. This uses both full chains.
Two different conflicting combinations would give distinct
paths, since the choices of second steps diverge after the
first extra face. The first two and last two edges agree, so
removing these common segments leaves two different paths of
length six between the same ends, impossible by girth.

Index the seven positions from zero. The potential conflicting
pairs are
$$
                   04,05,06,15,16,26 .
$$
Orient the four-cycle on $0,5,1,6$ cyclically and the two
pendant edges outwards to $4,2$. Each vertex has at most one
incoming constraint. There choose the alternative different
from the forbidden value for that incoming edge, independently
of the tail choice. This avoids all forbidden combinations at
once. We obtain at least $m-8+7=m-1$ steps, sufficient.
This finishes the proof.
