# A balanced circuit and a quantitative exit bound for arbitrary blocks

Use the [contact hypotheses](../../boundary029/README.md).
The graph is finite simple cubic of girth ten, with all simple ten-cycles
counted as faces. Each edge belongs to one to three faces and at each
vertex some turn belongs to none. Suppose there is no simple dyadic
cycle. Join wide partners by an edge of $H$. As in the
[contact description](../../boundary028/triple/README.md), two faces
meeting at all share precisely one contact. A contact is either a
one-edge double, or a three-edge path with two wide owners and a narrow
owner at the middle edge. Different contacts have disjoint vertices.

Partition the faces into blocks, each consisting of whole components
of $H$ and connected in the graph of meeting faces. A contact between
blocks is a **link**, joining exactly two blocks. They share its mark,
the middle edge in the three-edge case or the edge itself otherwise.
Assume the resulting graph $Q$ on blocks is simple, has minimum degree
at least three and has girth $g\ge41$. There is no size, parity or
cleanness assumption on the individual blocks.

**Theorem.** Every minimum-edge theta in $Q$ gives, by the construction
below, a balanced simple incidence circuit with $p\ge g$ faces and $k$
one-edge joins. Let $W$ count visible exits from this circuit to blocks
outside the theta, with the following weights.

* Count a link once if its contact occurs on exactly one circuit face.
* Count it twice if the circuit uses the contact as a three-edge join.
* Count no other links.

With
$$
     D=\lfloor(g-1)/3\rfloor,\qquad
     d=\lfloor(D-1)/2\rfloor,\qquad R=\lfloor(3d-1)/2\rfloor
$$
we have
$$
          p+4R\max(0,W-56)<4k+60.                       \tag{1}
$$
In particular $p<4k+60$ and $W<56+(3p+60)/(4R)$. Thus even
with arbitrarily many one-edge joins, an unbounded-girth sequence
would require vanishing visible exit density on these circuits.
The bound concerns visible links, not the full degrees of the blocks.
We do not derive such a density lower bound here for arbitrary blocks.

**Fixed paths allowed.** Write $z\le4$ for the number of protected
faces defined below. In any allowed choice of fixed paths on interior
blocks of arms, the construction gives a balanced circuit with

* $p$ face positions including the $z$ protections,
* $q$ additional fixed positions, one per fixed block on the circuit,
  of total path length $h$ excluding the incident marks,
* $k$ unit joins among **all** $p+q$ joins, including those touching
  fixed paths, and
* $a$ single-face exits and $b$ exits on three-edge joins after
  exclusions as specified in the length calculation below.

Then
$$
       p+2q+8Rq+4R(a+2b)<4k+14+12z+h.                     \tag{2}
$$
The paths are chosen before deciding which two arms to use.
When $q=0$ the constant 14 improves to 12 and we obtain (1).

## A minimum theta

A theta consists of three internally vertex-disjoint paths between
two distinct vertices. It exists by taking an endpoint of a longest
path and three neighbors in order along the path, with the middle
neighbor the opposite end of the theta. Choose a theta with fewest
edges. Call its paths arms.

There is **at most one** simple connector of length at most $D$
between distinct theta vertices, with its interior off the theta
and using only edges off the theta. In fact its ends must be interior
vertices of two arms and the third arm must have length at most $D$.

If the ends lie on one arm, the arm segment has length at least
$g-D>D$ by girth. Replacing it shortens the theta. For ends in
different arm interiors, use the connector with the cycle made
of these arms to get another theta. Thus the third arm has length
at most the connector length. There cannot be two arms of length
at most $D$.

Suppose there are two connectors. Call the two long arms $A,B$,
directed from the same branch vertex $s$ to the other $t$, and
the short arm length $c$. The connectors cannot have the same
two ends, since their union would contain a cycle of length at
most $2D$.

They are internally disjoint. Otherwise choose, interchanging
the arms if needed, distinct endpoints $x,x'$ in that order on
$A$. Write $y$ for the endpoint in $B$ of the connector from $x$.
The connectors contain a tree on $x,x',y$ with all other vertices
off the theta, using at most $2D$ edges. Indeed the interiors meet,
so use both portions to the common vertex from $x,x'$ together
with the remaining portion to $y$, taking a minimal subtree.
The cycle $A\cup B$ and this tree form a subdivision of $K_4$.
The arc $x$ to $y$ through $s$ has length at least $g-D$ by girth
against the connector from $x$. Deleting this arc leaves a theta,
strictly shorter than the original since $g-D>2D$.

If the two connectors occur in the same order, allowing one
common end, keep the prefixes ending at the later connector and
both connectors. These give a theta between the ends of the
earlier connector. The two removed tails have total length at
least $g-D$ by girth with the later connector. This more than
pays for both connectors.

Otherwise the endpoints are $x,x'$ in order along $A$ and $y,y'$
in order along $B$, with connectors from $x$ to $y'$ and $x'$ to
$y$. They alternate on the cycle of $A,B$, so the connectors and
this cycle form a subdivision of $K_4$. Let $u$ be the length
from $x$ to $y$ through $s$, and $v$ the length from $x'$ to
$y'$ through $t$. Close each connector to a cycle using the short
arm. The two routes for closure have total length $u+v+2c$,
so $u+v+2c\ge2(g-D)$ by girth. Delete the longer of the arcs of
lengths $u,v$ from the subdivision, leaving a theta. The short
arm has also disappeared. The saving of at least
$\max(u,v)+c\ge g-D>2D$ exceeds the cost of both connectors,
again contradicting minimality.

## Choosing routes with consistent parity

Use the bipartite incidence graph of faces and contacts. Within
each block include all its face nodes, all their contact nodes
and only the incidences of these faces. Two neighboring blocks
therefore share a single terminal contact node. The three arms
specify two terminals at each interior block and three at each
branch block. In each ordinary interior block use a shortest incidence
path between these terminals. In each branch block choose a
minimum-edge tree spanning its three terminals. These choices
exist by connectedness.

One may instead make any subset of interior blocks **fixed**, as
follows. Never fix an endpoint of the possible exterior connector of
length at most $D$. On each arm of length at least $g/2$ leave a run
of consecutive interior blocks ordinary that supplies at least
ten face positions in total and avoids that connector's ends.
For instance take ten consecutive interior blocks avoiding the
ends. These exist before fixing since the arm has at least
twenty interior blocks and at most one is an endpoint. Pick
shortest incidence routes for these ten blocks before fixing.
One may then reserve just the shortest prefix supplying ten or
more faces, leaving later blocks eligible to be fixed.
In each fixed block take any simple path in the union of its faces
from an endpoint of the incoming mark to an endpoint of the outgoing
mark, using neither mark edge. Require that it use a mark edge
linking this block to a vertex off the theta. The path cannot meet
the other endpoint of either terminal mark since the mark endpoints
have degree two inside the block. Fixed blocks may be consecutive.

For each pair of arms take their circuit in $Q$. Use the corresponding
terminal-to-terminal path in the chosen incidence path or tree at
every ordinary block, including the branch blocks. In the fixed
blocks use the prescribed paths. No scheduled contact node repeats.
Indeed any chord of the quotient circuit is either the omitted
arm of length one or the unique exterior connector of length one.
A shared contact node could cause a repetition only if used
internally on **both** block incidence paths. This is impossible
since one side has only one incident face at the link. Each ordinary
block contributes at least one face. Each pair of arms includes one
of length at least $g/2$ by girth, so each circuit has a reserved
ordinary run as above.

For parity label the endpoints of the middle edge of each contact
zero and one, once for all, including contacts internal to a block.
The bit on an incidence is the alternating color in that face of
the endpoint labeled zero. Use the sum of these bits on an incidence
path. For a fixed path use its length plus the two endpoint labels,
modulo two. These are consistent parity rules. Indeed on an ordinary
route the sum of incidence bits equals the length modulo two plus
the labels of the endpoints used at its two terminal marks, by
telescoping the alternating colors along each face and the common
paths. Across a block boundary the join costs exactly the sum modulo
two of the incident endpoint labels.

The three circuit sums add to zero modulo two. Each interior route
occurs twice, and each branch tree edge is used in exactly two
terminal-to-terminal paths. Thus at least one circuit is balanced,
regardless of odd cycles inside the blocks. Fix any such circuit with
parameters $p,q,k,h$ as above. Without fixed paths it is a simple
incidence circuit and $p\ge g$.

### Extra meetings and protections

Fixed paths have no further meetings since they avoid the endpoints
of quotient chords. On each scheduled face delete its two scheduled
common paths of widths one or three. The two remaining arcs have positive
lengths summing to ten minus these widths. Choose one arc at
each position, traversing the common path between consecutive
arcs if their endpoints differ and joining at their common
endpoint otherwise. These [one-arc lifts](../../boundary029/lifts/README.md#scheduled-contacts)
have even length by balance. We can ensure every lift is simple
by prescribing at most four individual arc choices, as follows.

On a shortest path inside a block, an additional meeting would
give a shortcut of length one from a face to a scheduled contact
or length two between faces through a new contact. Either would
strictly shorten the path by bipartiteness and linearity. This
includes any extra incidence at a terminal contact.

In a branch tree call the median of the three terminals the
center, allowing a zero-length leg. A shortcut on just one leg
is impossible by the same shortening argument. A shortcut joining
two legs away from the center can replace either leg segment
from its endpoint to the center, keeping the three terminals
connected. If a shortcut's internal contact node belongs to the
third leg this argument still gives a connected spanning subgraph
after discarding any isolated interior of the removed segment.
Both distances to the center must therefore be at most the
shortcut length. Length one is impossible since the distances
would both be one and its endpoints of the same bipartite type.
For length two the two faces cannot both be at distance one,
since they would already share the center contact. The only
possibility is two faces at distance two from a face center.
There is at most one such pair on this route, with at most
one meeting. At one face choose the arc avoiding its unscheduled
run. This costs at most one prescription per branch block.

For either possible chord of the quotient circuit, protect its
singleton side, meaning a side with just one incident face using
the single edge. If this face occurs on the route, its unscheduled
run is strictly inside one arc, so take the other. The two chord
types have disjoint endpoints since an exterior connector has
ends in arm interiors. The protection for an omitted one-edge
arm also cannot conflict with an internal protection. Indeed
its singleton terminal has degree one in that branch block,
so if its neighbor is on the chosen route that neighbor is
the center, distinct from the faces at distance two. No other
extra meeting is possible. The protections avoid every unscheduled
identification on at least one side.

## Long compatible detours at visible links

Choose one exit to an exterior block on each fixed path, counting
these $q$ links separately. None is an end edge of the short connector
since its incident theta block was not eligible to be fixed.
For the visible exits on ordinary blocks discard any end edge of the
possible connector of length at most $D$. This loses weight at most four.

For every remaining visible link and every chosen fixed exit,
grow the tree of all continuations in $Q$ without backtracking,
starting through that link, to depth $d$ from the theta. These
trees have no unintended intersections or extra adjacencies.
A return or an additional adjacency to the theta would give
a cycle of length at most $d+1$ or the discarded connector.
Within one tree the first collision or extra edge gives a
cycle of length at most $2d+1$. Likewise two trees cannot
meet or have an edge between their exterior vertices. Taking
first intersections or shortest connecting prefixes gives a
cycle or an exterior connector of length at most $2d+1\le D$.
This includes trees starting in the same block.

Suppose the lift traverses a mark leading to one of these trees.
Each entry to an exterior block replaces the mark edge by the
complementary nine edges of an incident face of the block.
The interiors are fresh since different blocks meet only at
their link and all unintended adjacencies have been excluded.

**Branching gain.** With $j\ge1$ levels left, counting the
block being entered, the lift can be lengthened by at least
$12j-4$ by successive steps of four or eight, always remaining
simple. For $j=1$ the entry itself gives eight. Suppose $j\ge2$.

* If some entering face has two or more marks leading to
  children, enter on that face. The two marks are on the new
  path and are disjoint. Apply induction at both marks in
  succession. The two subtrees are independent, so the total
  gain is at least $8+2(12(j-1)-4)\ge12j-4$.
* If some entering face has exactly one mark leading to a
  child, enter there. It has at least three distinct contacts.
  Besides its entering and outgoing marks, a further contact
  is internal to this block. Replace the shared path at that
  contact by the complementary part of another face in the
  same block. The faces share precisely the indicated path,
  of length one or three. This gains eight or four and leaves
  the outgoing mark intact. Now apply induction there.
* Otherwise choose any outgoing link to a child, possible by
  minimum degree. Take a shortest incidence path in this block
  from the incoming terminal to the outgoing one. It contains
  at least two faces because none through the entrance also
  uses the chosen exit. Use the first face to enter. Move
  through the subsequent faces by replacing each common path
  by the complementary part of the new face. The whole common
  path is present since it is disjoint from the previous
  contact. Shortestness excludes extra meetings, including at
  the terminals. Thus every replacement is simple and gains
  four or eight. The outgoing mark is present in full at the
  end. Apply induction there.

In the last two cases the gain is at least
$8+4+12(j-1)-4=12j-4$. This proves the claim. Using $j=d$
gives a gain of at least $8R$ on each traversed mark. All
trees can be used in any order and the construction can be
stopped after any individual face replacement.

## Length calculation

Let $z\le4$ count the prescribed arc choices on ordinary faces.
Reserve ten consecutive unprotected face positions. The ordinary run
above supplies ten or more, since both internal protections are
confined to branch blocks and neither kind of quotient chord can
touch that run. Any such ten positions may be used. Include both boundary
joins with these ten. Of the remaining visible links on ordinary
blocks retain

* $a$ links on a single unprotected face outside the ten, and
* $b$ links on three-edge joins between unprotected faces outside
  the ten.

Charge a discarded single-face mark to its face. For a discarded
three-edge join split the weight equally across its two faces.
A face with $i$ wide runs has $5-i$ contacts, with two scheduled.
It can thus receive at most $3-i$ from the first kind and $i$
from the second. The ten and the protections receive at most
$3(10+z)$ in total. At most $2+2z$ further units are charged
across their boundaries. Including the connector loss, for the
weight $W$ on ordinary blocks this gives
$$
             a+2b\ge W-4-3(10+z)-(2+2z)\ge W-56.
$$

Let $M$ be the sum of the mean arc lengths in the ten positions.
The [ten-position lemma](../../boundary030/chains/README.md#the-length-interval)
gives every cost of the required parity from $\min(40,M+4)$
through 47 whatever the outside choices. For bookkeeping give
each fixed path a nominal mean of four since both adjacent joins
are unit. Thus the sum of the nominal means is $2(p+q)+2k$.
Using actual fixed path lengths instead gives $2p-2q+2k+h$.

On the outside string first make joins between free positions
empty, choosing uniformly between complementary assignments on
each free substring. Here free positions are unprotected ordinary
faces outside the ten. A protected face with incident widths $u,v$
costs at most four over the mean with empty joins, since
$$
                (10-u-v)/2-1+(u+v)/2=4.
$$
A join to a free position costs half its width on average and a
join between prescribed choices is charged at both ends. Each
fixed path thus adds at most one in incident join costs. Some
outside choice costs at most $2p-q+2k+h-M+4z$. With the ten
positions the total can be at most the next even integer at
or above
$$
                     L_0=2p+2k-q+4z+4+h.
$$

Next fill every join between free outside positions, again
randomizing between complementary assignments. The nominal outside
mean arc sum plus all internal widths is at least $5(p+q-10)-3$.
Use the fixed paths instead of their nominal means, adding $h-4q$.
Each protection loses at most four by the same calculation, and
each fixed path loses at most one in incident join costs.
Each of the $a$ marks lies in exactly one of the two arcs of
its face and is used with probability one half. All $b$ others
and the $q$ fixed exits are used. Consequently some outside
assignment, counting also the available detour gains, has cost
at least
$$
                 5(p-10)-3-4z+h+8Rq+4R(a+2b).
$$
This choice and all its detours work for every assignment of
the reserved ten.

Change the low outside assignment into the high one by single
flips at free positions. Each change costs at most eight in
absolute value, since the arc difference is at most eight minus
the adjacent widths. Then take the successive detours of the
high assignment, one face at a time. Every step admits the
translates of $[40,47]$ restricted to even totals by the ten
positions, so these give an interval with no even gap. The
attainable lengths include all even numbers from
$$
                L=2\lceil L_0/2\rceil
      \quad\text{through}\quad
                U=5p-6-4z+h+8Rq+4R(a+2b).
$$
The least power of two at least $L$ is at most $2L-2$. Thus
$U<2L-2$, giving (2) by $L\le L_0+1$. If $q=0$ then $h=0$
and $L=L_0$, yielding the sharper constant 12. This gives (1)
using $z\le4$ and the lower bound on $a+2b$.
The proof uses the earlier finite ten-position check and needs
no new search.
