# Short blocks force a short interaction

This written argument concerns disjoint cycles with links between them.
It handles arbitrary mixtures of a bounded set of lengths, with no
restriction on the order of the graph, the number of blocks, or the
degrees of vertices. The length of a link need not be a power of two.

**Corollary.** Let a nonempty finite family of disjoint simple cycles
have lengths between 5 and $B$. At every vertex of these blocks
choose at least one edge to another block. Then there is a simple
dyadic cycle in the graph, or the selected edges give a short cycle
in the projection onto blocks, of length less than the constant $G$
below with $\eta=1,H_0=1$. A parallel pair counts as length two.
Thus an arbitrarily large girth of the projection cannot explain
failure for a spanning cycle factor with no chords and minimum
degree three. One exceptional initial block can be allowed just
one edge to another block.

Triangles can also be included if they occupy at most a fraction
$1/2-\varepsilon$ of every sufficiently long simple projected path
avoiding the initial block. Use $\eta=2\varepsilon$ and the path
threshold as $H_0$. Here $0<\varepsilon\le1/2$.
The short interaction conclusion concerns a cycle of the projection.
Its lifts need not themselves be dyadic.

## General theorem

Let the blocks be a nonempty finite family of vertex-disjoint
simple cycles, with lengths $\ell_v\le B$ for an integer $B\ge3$.
A selected link is a simple positive-length path between different
blocks with interior outside all blocks. Require disjoint interiors
of all selected links. They may have common endpoints. Give each
block $v$ an integer $L_v$ between 1 and $B$ bounding the length
of every link incident with it. The projection $Q$ has one vertex
per block and one edge per selected link. We may assume it is
simple, since a parallel pair already gives the short interaction.

Designate a starting block $o$ with at least one incident link.
At all other blocks specify an integer $1\le d_v\le\ell_v/2$
and set
$$
                 \sigma_v=\ell_v-3d_v-L_v .
$$
For every possible arrival along a selected link at $v\ne o$
require the following.

* At least two other selected links are available to depart.
* One possible departure is at circular distance $d_v$ from the
  arrival vertex, and if $\sigma_v>0$ one is also available at
  distance $d_v+1$.

Here the circular distance counts edges on the shorter arc.
Assume for some $0<\eta\le1$ and positive integer $H_0$ that
on every simple path in $Q-o$ with $h\ge H_0$ vertices,
$$
                    \sum_{v\text{ on the path}}\sigma_v\ge\eta h.
                                                               \tag{1}
$$
Take
$$
 K=\lceil64B/\eta\rceil,\qquad
 H=\max\{H_0,\lceil32B^4 K/\eta\rceil\},\qquad G=H+2K+8 .
$$
**If $Q$ has girth at least $G$, the original graph contains a
simple cycle of length $2^k$ with $k\ge2$.**

For the corollary take $L_v=d_v=1$. Every block of length
at least five has $\sigma_v\ge1$ and a triangle has $\sigma_v=-1$.
The hypotheses ask only for selected links. Extra edges can be ignored.

## Choosing turns before closing

Consider simple paths of distinct blocks starting at $o$.
The edge going out of $o$ is free. At the other blocks, numbered
from 1 along the path, prescribe a turn on departure as follows.
Positions $1,1+K,1+2K,\ldots$ are free. All other positions
are ordinary. At an ordinary position with $\sigma_v\le0$
use distance $d_v$. At each ordinary position with $\sigma_v>0$
record its type
$$
                      a_v=\ell_v-2d_v .
$$
This integer is at least three since $d_v,L_v\ge1$.
Use distance $d_v+1$ on every $K$th occurrence of this type
among these positive ordinary positions, and distance $d_v$
otherwise. The occurrence count depends only on the prefix,
so extending a path never changes its earlier turns. A last
vertex has no turn until it is used for departure.

Choose a longest path obeying the rule. It has at least one edge.
Call the last free position on it the pivot, including the last
vertex if appropriate. Keep the prefix through this pivot.
There were fewer than $K$ further edges in the longest path.

Explore two different departures from the pivot, each different
from the arrival link. Follow the prescribed turns thereafter,
choosing any permitted departure until reaching the prefix again.
Such a return must occur in at most $K$ links for each branch.
Indeed all departures along a new path are possible and cannot
immediately reverse a link. Returning to the pivot or repeating
a vertex off the prefix within $K$ links would give a cycle in
$Q$ shorter than $G$. Reaching $K$ new vertices instead would
contradict longest length. The two branches cannot meet off the
prefix or return to the same target, since their initial edges
are distinct and a first meeting would give a cycle of length at
most $2K$.

Each return together with the prefix interval from its target
to the pivot gives a simple cycle of $Q$. The two returns together
with the interval between their targets give a third simple cycle.
In the third cycle the pivot joins the two branches. No edge
of the common prefix from the nearer target to the pivot is used.

## Selecting a parity and many repeated increments

Give each block a fixed origin and direction, and color its
vertices by the parity of their position along the cycle. A
link has label in $\mathbb F_2$ equal to its length plus the two
endpoint colors, modulo two. Of the three cycles just obtained,
at least one has label sum zero. Indeed the third is the
symmetric difference of the first two.

Fix such a projected cycle. At a block with distinct arrival
and departure contacts we have a short and a long arc. If they
coincide only the zero-length path is allowed. Every choice gives
a simple cycle in the original graph. The blocks visited are
distinct, the links have disjoint interiors off the blocks,
and coincident contacts are counted only once as a junction.
In particular there are at least $G$ links. If all visited
blocks are even, every lift has even length by the label sum.
Odd blocks are dealt with in the subset argument below.

Let $h$ count the vertices strictly inside the prefix interval
used by the chosen cycle, so the pivot and targets are excluded.
At most $2K+2$ other blocks occur, so $h\ge H$ by girth. These
$h$ vertices lie consecutively on a simple path in $Q-o$ and
all their turns agree in distance with the original prescription.
Reversing their traversal does not change a distance.

Let $A$ be the length using all shorter arcs, $U$ the length
using all longer ones, using zero in both counts for coincident
contacts. Thus $S=U-A$ is the sum of the increments made available
by changing individual turns. Charge each link to the block it
leaves around the chosen cycle. With ordinary distance $d_v$
the contribution to $U-2A$ is at least $\sigma_v$.
Using $d_v+1$ instead costs three. An arbitrary turn contributes
at least $-2B$, since a distance at most $\ell_v/2$ gives
$\ell_v-3d-L_v\ge-3B/2$ and a zero turn costs only the link.
Thus a free position costs at most $3B$ relative to $\sigma_v$.

Among the $h$ vertices there are at most $h/K+1$ free positions
and at most $h/K+B$ increases of distance by one. The latter
count follows by applying the occurrence rule to each of at most
$B$ types in a consecutive interval. Consequently
$$
 U-2A\ge\eta h-3B(h/K+1)-3(h/K+B)-2B(2K+2)
       \ge\eta h/2 > 4B^2+2B .                                \tag{2}
$$
Indeed $(3B+3)/K\le\eta/16$ and $4BK+10B\le\eta h/4$.

By (1), at least $\eta h/B$ of the $h$ vertices have positive
$\sigma_v$. Removing the free ones leaves at least $\eta h/(2B)$.
Some type $a$ has at least $\eta h/(2B^2)$ occurrences among
the positive ordinary positions. The increments available there
include at least $4B^2$ copies **each** of $a$ and $a-2$.
For the latter count take the number of occurrences divided
by $K$, rounded down, which is at least $16B^2-1$.
The unmodified turns are at least as numerous since $K\ge3$
and there are at least three occurrences.

## Filling the interval and lifting

Write $c=a-2>0$ and $g=\gcd(a,c)\in\{1,2\}$. Reserve
$4B^2$ copies of $a$ and $a/g-1$ copies of $c$. Their subset
sums contain every multiple of $g$ in $[B^2,4B^2a]$. Indeed
$j c$ for $0\le j<a/g$ gives all multiples of $g$ modulo $a$,
and $j c\le B^2$. Subtract the appropriate one and use copies
of $a$.

Group the remaining increments singly when divisible by $g$,
and pair any others, leaving at most one unpaired odd increment
in the case $g=2$. Each group has weight divisible by $g$ and
at most $2B$. Adding its value or zero extends the interval of
multiples up to the previous upper end plus that value, without
gaps. The initial interval is already longer than $2B$.
The unused part of the reserved total above the initial upper
end is at most $B^2$.

When $g=1$ this suffices for every parity. When $g=2$ and an
odd increment is available, **set one odd increment aside first**
and pair the others, leaving at most one further odd increment
unused. Take the set-aside increment or zero to make $A$ even.
When $g=2$ and no odd increment is available, every visited odd
block must use coincident contacts. Their zero turns have parity
equal to the sum of their two contact colors. The same parity
identity holds at every even block. Thus $A$ is even by the
label sum also in this case.

In all cases every even integer in
$$
           [A+B^2+B,\ U-B^2-2B]
$$
is attained. Indeed the optional parity adjustment costs at most
$B$ at the bottom, and at most two unused increments of size at
most $B$ each were set aside at the top. By (2) the upper end
exceeds twice the lower end, which itself exceeds two. The first
power of two at least the lower end therefore works. Each subset
of increments used for that power specifies an actual simple
cycle, as proved above.

## Scope of the obstruction

In a dyadic-free graph satisfying the contact and path hypotheses,
the selected links must contain a projected cycle shorter than
$G$. It uses fewer than $G$ blocks and can be lifted inside a
region of at most $2BG$ vertices, since there are at most $B$
vertices per block and fewer than $B$ internal vertices per link.
This argument does not force the lifted cycle in that small region
to be dyadic. It also does not supply the contacts from a mere
packing of short cycles with an arbitrary complement.

## Exact boundary case with shared contacts

There is a case of zero mean surplus where girth is unnecessary.
Suppose all blocks are triangles or pentagons and all selected
links are direct edges from a triangle to a pentagon. Suppose
the projection is simple and every vertex of every block has a
selected link, except that on one starting block just one link
suffices. Then a simple dyadic cycle exists. Contacts of different
links on the same block may coincide. This allows arbitrary degrees,
with a more restrictive projection than the
[mixed matching theorem](mixed/README.md).

Take a longest path of distinct blocks from the starting block
requiring distance one at every internal turn. From the last
block the two contacts adjacent to the arrival both have links.
Choose one at each. Both return to earlier blocks, with distinct
targets, neither the predecessor, by simplicity of the projection.
Each gives a ring of even length $k\ge4$ in blocks. On this
ring all turns except at the target have distance one.

If all turns have distance one, the lengths fill $[2k,4k]$.
Indeed including one outgoing link, the triangle choices are
2 and 3, and the pentagon choices 2 and 5. The $k/2$ unit
increments bridge every gap between successive multiples of three.
A target turn of distance zero contributes only 1. In that case
for $k\ge6$ there are still at least two unit increments,
so the lengths fill an interval from $2k-1$ to at least $4k-4$.
This interval contains a power of two. For dyadic $k$ use $2k$,
and otherwise the next power $p$ above $k$ satisfies
$k+2\le p\le2k-2$, so use $2p$. For $k=4$ the minimum is
seven and at least one unit increment is available.

Thus in a failure both targets must be pentagons with distance
two. This turn contributes 3 or 4, yielding the whole interval
$[2k+1,4k-1]$. Consequently both return lengths in blocks are
powers of two, say $4\le a<b$. Combine the two returns with
the prefix interval between their targets. This ring has
$k=b-a+2$ blocks, where $b/2+2\le k\le b-2$.
The endpoint is a triangle using two distinct contacts. Both
targets are pentagons and all other turns have distance one.
The earlier target still uses distance two, and the later one
may have distance zero, one or two. All triangle increments are
available. Thus the lengths fill an interval with minimum at
most $2k+2$ and maximum at least $4k-5$. This contains $2b$.
Every lift is simple by the same junction argument as above,
including when two links meet at a single contact.
