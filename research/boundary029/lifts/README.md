# Balanced circuits of orders five to eight

Use the [A/B structure](../../boundary028/triple/README.md) with
all ten-cycles counted as faces and no simple dyadic cycle. A contact
is a double edge or a three-edge path with multiplicities $2,3,2$.
The latter has two wide faces using the whole path and one narrow
face using the middle edge. Write $F_i$ for a face with $i$ wide
runs. It alternates nonempty runs in distinct contacts and single
private edges. Consequently $i\in\{0,1,2\}$.

**Proposition.** If a shortest balanced circuit in the bipartite
incidence graph uses $m$ faces, $5\le m\le8$, then $m=5$ or $6$
and two faces on the circuit are both of type $F_1$ and wide
at the same contact. Balance is defined by the alternating colors
on each face, compared between faces at a contact.

The [checker](check.cpp) gives the conclusion apart from eight
explicit rows. The [last pair test](../six/README.md) eliminates
those rows. All searches use actual graph paths. Run from the
repository root with

~~~sh
g++ -std=c++17 -O3 -Wall -Wextra -pedantic research/boundary029/lifts/check.cpp -o /tmp/lifts29
/tmp/lifts29
~~~

Appending just one order 5 through 8 to the binary command checks
that order separately. These are independent exhaustive ranges.

## Scheduled contacts

Use cyclic indices $0,\ldots,m-1$. Let $Q_i$ denote the actual
common path of faces $i,i+1$ at their scheduled contact. Its
width $w_i$ is one or three. On face $i$, removing the two common
paths leaves arcs of positive lengths $d_i\le e_i$ summing to
$10-w_{i-1}-w_i$. The shorter arc is option zero, breaking a tie
arbitrarily. Generate all widths and shorter lengths. Keep just
the lexicographically least alternating word of shorter lengths
and outgoing widths up to rotation and reversal. Reversal at
position $i$ uses $w_{i-1}$ as its outgoing width. All further
data are generated afresh.

Order the ends of $Q_i$ by the arc options at $i$. At position
$i+1$ their order is the same or reversed according to a bit $b_i$.
Thus with choices $x$ the length of the one-arc lift is
$$
 L(x)=\sum_i (x_i?e_i:d_i)
 +\sum_i w_i(b_i\mathbin{\rm xor}x_i\mathbin{\rm xor}x_{i+1}).
$$
Each step takes one arc and either identifies the common endpoint
or traverses the whole joining path. By tracing alternating colors
the parity is the circuit sum. It is unchanged under any flip,
so test all bit assignments giving even $L(0)$.

## Accounting for every extra identification

Before adding other intersections build the paths $Q_i$ on fresh
vertices, then each arc with fresh interior between its specified
endpoints. In this graph each lift is simple since the scheduled
contacts are vertex-disjoint. A hit means $L\le10$ or
$L\in\{16,32,64\}$. A genuine simple lift of such a length is
impossible. In particular every chosen arc contains a private
edge between its scheduled runs, so a ten-cycle using those
arcs on several faces could not be one of the faces.

By the [shortcut lemma](../../boundary028/triple/README.md#extra-contacts-of-a-shortest-balanced-circuit)
there is at most one extra meeting. Its incidence path has length
one or two. With all circuit labels switched to zero this path
has odd sum. A length-one shortcut joins a circuit face to
a scheduled contact elsewhere. A length-two shortcut joins two
nonconsecutive circuit faces at an outside contact. No other
coincidence is possible since the contacts partition all
vertices and the incidence structure is linear.

At every face end of a shortcut the extra run lies wholly
inside one arc. The other option avoids its vertices. Thus
unless **every** hit chooses the same option there, a hit
remains simple. This is the filter in `test`. With no hits,
include the unmodified graph as well as both shortcut types.

At a width-one scheduled contact a wide incident face uses
an extra edge on each side of the common middle edge. The
bits $A_i,B_i$ flag this on the incoming and outgoing sides
of face $i$. They are zero at a width-three contact. At most
one side across each width-one join is flagged. Both arc lengths
diminished by $A_i+B_i$ must be positive odd, since they then
start and end with private edges and the intervening runs are
odd. The two lengths have equal parity so testing the shorter
suffices. Try every such assignment.

Within the arc at position $i$ counted from the incoming end,
the extra run starts at distance $A_i+1+2t$ with $t\ge0$.
Its length is one or three and it must end strictly before
the final $B_i$ edges. Each preceding run plus private edge
costs two or four. Thus the loop over these starts covers
all positions.

* For a length-two shortcut identify the whole shorter of the
  two runs with the corresponding central part of the longer.
  Try both lengths on each face.
* For a length-one shortcut from $i$ to $Q_j$, the cyclic
  distance $j-i$ lies between 2 and $m-3$ inclusive by linearity.
  If $w_j=3$ the third face uses only the middle edge.
  Otherwise exactly one scheduled face must be wide, and
  the third face uses the middle edge together with both
  lateral edges on that wide face.

The orientation is forced. Give the first vertex of $Q_i$
color zero and propagate colors through the unmodified graph.
The color of the first vertex of $Q_{i+1}$ differs by
$b_i+d_{i+1}$ modulo two. A vertex at distance $X$ on arc
$a$ of position $i$ differs from the first vertex of $Q_i$ by
$a+d_i+X$ modulo two. At a length-one shortcut the target
path begins one step from the first vertex of $Q_j$, in either
width case. Identify opposite colors since the shortcut sum
is one. These rules give `tx`, `delta`, `other` and `rev`.
The checker only processes identical oriented endpoint
identifications once per initial pattern. The endpoints
determine the identifications. For the paths being identified
the source and any second unscheduled run are internal to
one arc each, with interior and endpoints of degree two.
There is no other route of length at most three connecting
the same two internal vertices. It would have to go all the
way around through the rest of the circuit or through the
other arc of this face using both scheduled joins.
The latter would already give a ten-cycle together with
the first route. The scheduled target is either the middle
edge of a three-edge join or a three-edge path across a
one-edge join together with its two specified lateral edges.
In the latter case its ends are internal vertices on the
two different arcs of the wide face. Again an alternative
within the face has length seven and a detour around the
rest of the ring is too long. In particular these scheduled
targets cannot be confused with a second unscheduled run.

## Testing the core

Use the union of the $m$ faces with the specified identifications,
called the core. A depth-first traversal starts each simple cycle
at its least vertex and counts both directions. Reject lengths
below ten, 16 and 32, and more than $m$ ten-cycles. Any ten-cycle
in the core must be one of the given faces, since an additional
one would have no private edge.

An exterior face can meet the core in at most **two contacts**.
For each distinct contact trace a path from the exterior face
to the incidence circuit, stopping at the contact if scheduled,
otherwise continuing to one of its core faces. These paths have
length at most two and are disjoint except at their start. Two
different contacts cannot lead to the same face by linearity.
Each pair gives a connector of length at most four. Its label
sum must be one, since closing along the shorter circuit arc
costs at most $4+m<2m$. Three pairwise different path sums
are impossible.

A site is the visible part of a contact shared by an exterior
face with the core. It is a path of length one or three with
both ends of degree two in the core. In particular each new
path leaving a site must start at a free incidence. We record
the core faces at each vertex by a bit mask. Both ends of a
single-edge site have identical masks. On a three-edge site
at least one core face traverses the whole path. Each internal
vertex has at most two core faces, with the same mask on both
internal vertices, containing the endpoint masks. The initial
site filters in `take` impose only necessary conditions.

At a single site try the complementary path of length nine
or seven with fresh interior. For two sites the owner sets
must be disjoint by linearity. Try both endpoint pairings and
all positive divisions of the remaining length between the
two connecting paths, each with fresh interior. These paths
are precisely the gaps outside the core. For each new path
look at all old simple routes between its ends giving total
length at most 32. Reject any length below ten, 16 or 32.
Allow only the prescribed new ten-cycle, formed on the last
path. Indeed any other ten-cycle in the augmented union would
again have no private edge. Each gap contains a private edge
of the added face, so the added ten-cycle cannot be present
before the last gap. The routine `paths` uses this rule, with
the first gap temporarily installed during the second test.

## Tiling all vertices simultaneously

The complete contacts partition the core vertices as follows.

* A double edge has the same mask on both endpoints, with
  one or two core faces. If only one is present, require a
  possible outside face through the edge. A triple contact
  with **only the narrow face** in the core is represented
  by the same two vertices and the same requirement. Its two
  outside wide faces each meet the core at this edge. Testing
  one as a necessary condition is enough.
* At a triple contact with a wide core face use all four
  vertices. The two ends have the same mask of one or two
  wide faces. The two interior masks each add the same zero
  or one narrow face. If a wide face is missing, require a
  three-edge site there. If the narrow face is missing,
  require a single-edge site at the two middle vertices.

No edge used by two core faces can cross a tile boundary.
Testing this via the intersection of the masks at the two
ends is valid because an edge between vertices of a ten-cycle
lies on that cycle by girth. Enumerate tilings recursively by
the tile covering the least uncovered vertex. Each required
site must pass the exterior test alone or together with
another required site. This allows conflicts between putative
outside faces and therefore only enlarges the set that passes.

Take the bitwise exclusive-or of the wide masks over all tiles.
Since a face can have at most two wide runs, the result marks
exactly the $F_1$ faces. Record also whether one of the
two-element wide masks is contained in that result.

## Results

| Order | Words | Even patterns | Cores passing cycle test | Cores passing a tiling |
|---|---:|---:|---:|---:|
| 5 | 1,008 | 16,128 | 1,445 | 18 |
| 6 | 4,889 | 156,448 | 46,730 | 24 |
| 7 | 24,826 | 1,588,864 | 176 | 0 |
| 8 | 131,899 | 16,883,072 | 88 | 0 |

The `tilings` lines record, in order, the shorter lengths as a
digit word, width-three bit mask, join bits, shortcut type (zero
if absent), $F_1$ mask, wide-pair indicator and count. Bit zero
is position zero. The only rows without a wide pair of type
$F_1,F_1$ have order six, word `111441`, width mask 34 and no
shortcut. Their $F_1$ masks are 27 or 60. This is exactly the
input to the [last pair test](../six/README.md).

## A further bound from the same enumeration

The mask `used` is the union of the wide masks of all tiles.
Its complement within the $m$ positions marks precisely the
$F_0$ faces. The program checks at every surviving tiling that
twice their number plus the number of $F_1$ faces is at least
five, except possibly for the six-face rows without a pair
and the order-five family with word 11141, width mask 18 and
no shortcut. In that family the recorded $F_1$ masks all
contain at least three positions. See the [narrow-face test](../five/README.md)
for the two additional contributions.
