# Balanced triangles and squares on clean paths

Use the [contact hypotheses](../../boundary032/mixed/README.md).
The graph is finite, simple and cubic of girth ten. All ten-cycles
count as faces. Each edge belongs to one to three faces and
each vertex has a missing turn. Assume no simple dyadic cycle.
In $H$ two faces are adjacent when they share a three-edge run.
At that contact the two wide owners use the whole run and
one narrow owner uses the middle edge. All other contacts are
edges on exactly two faces. These contacts partition the vertices.
Each face alternates contacts with private edges.

Take **any collection of entire path components of $H$** including
the possibility of singletons. Require no other internal links within
each path and at most one link between each pair in the collection.
A link is a contact meeting both paths, identifying a single edge
and its endpoints. Color each path union alternately with bits by
extending one face at a time along the shared runs. The sign of a
link is the difference modulo two of the two colors at either shared
endpoint. A circuit is balanced when its sign sum is zero.

**Theorem (written argument and finite checks).** Every balanced
triangle or square of paths uses only components of order one or
two. Thus the [O/T classification](../../boundary030/short/README.md)
applies without change. A triangle uses three isolated pairs and
has type R, S, V, W or X. A square uses three singletons and one
isolated pair and has type Q, with exactly one chord joining
the two singletons next to the pair. These short balanced circuits
are vertex-disjoint. No restrictions on links to other components
are needed.

Run `python3 -B research/boundary033/short/verify.py` from the
repository root. The [driver](verify.py) uses Python and compiles
two C++17 programs with g++ in a temporary directory.

## Minimal spans

Subdivide the edges of each path at its wide contacts. A link to
another path attaches to a face if it uses a singleton run there,
or to a subdivision vertex if it uses the center of a wide run.
Between the two attachments on each path of a circuit take the
unique span. Its faces constitute one arm. Coincident attachments
can only be on a face, which then gives a one-face arm. At an end
on a subdivision vertex only one of the two wide owners is in
the arm. Thus $k=3$ or 4 arms give a simple incidence circuit
with $m$ faces, $k$ one-edge joins and $m-k$ full wide joins.
Its balance follows by alternating colors on the arms.

Apply the proof first to triangles, then to squares. For a square
use the balanced cyclic order of its four paths minimizing $m$.
It suffices to bound the sizes of those four entire components.
The [incidence classification](../../boundary029/small/README.md)
settles $m=3,4$ regardless of any other meetings. The incidence
triangle uses only faces of type $F_1$ (one wide run), whose
partners are also $F_1$, giving entire isolated pairs. The
incidence square requires $k=2$.

For $m\ge5$ there are no extra meetings among the triangle arms.
The only possible extra meetings among the square arms come from
diagonal links. Switch the four path colorings so the perimeter
links have sign zero. Any diagonal has sign one, since otherwise
two balanced triangles would share an edge. This is impossible
by the triangle result and the O/T classification.

A diagonal meeting both retained arms gives a shortcut across
the incidence circuit. This has length two between faces or
length one from a face to a scheduled wide join if the other
end is on its center. In particular, when only one wide owner
of an unscheduled contact is retained, the shortcut uses that
face. If both diagonals are present on the arms, their ends
alternate. The two cycles using both shortcuts and opposite
pairs of gaps are balanced, since both shortcuts are odd.
Their lengths sum to at most $2m+8<4m$. Each visits the four
paths in another cyclic order and uses subspans of their arms.
One gives a balanced square with smaller $m$, impossible.

Consequently on just the $m$ faces there is at most one extra
meeting, an odd shortcut. The original circuit is shortest
balanced in this restricted incidence graph, since either
other circuit formed with that shortcut is unbalanced.

## Orders five through eight

The [local calculation](../../boundary032/mixed/README.md#a-short-circuit-lemma-independent-of-exterior-choices)
allows unrestricted exterior faces. Its output agrees with
[these rows](../../boundary029/lifts/counts.txt). Function `records`
retains the following possibilities for $k=3,4$. Bit $i$ of $w$
marks an **outgoing** full wide join. The word gives the shorter
of the two arc lengths remaining on each face after deleting its
two perimeter joins. We retain the listed $F_1$ masks and relax
the twists. There are no rows of order seven or eight.

| Word | $k$ | $w$ | Shortcut length | Tilings tested | Extensions |
|---|---:|---:|---:|---:|---:|
| 11141 | 3 | 18 | 0 | 112 | 128 |
| 11311 | 4 | 16 | 2 | 4 | 2 |
| 13441 | 4 | 16 | 0 | 16 | 52 |
| 14341 | 4 | 16 | 0 | 20 | 68 |
| 111441 | 4 | 34 | 0 | 252 | 360 |
| 141141 | 4 | 36 | 0 | 48 | 192 |

For clarity, the goal of the next test is to exclude even a
**tail** making any component larger than two. The table already
bounds every minimal arm by two faces.

Function `cores` rebuilds these unions by the
[earlier geometric expansion](../../boundary029/small/check.py),
supplying the specified join list to `getcores`. For a shortcut
try all pairs of faces on opposite arms. A full wide join is L.
For a single edge try an ordinary double U or a mixed contact X
or Y with the first or second face wide respectively. On each
face list the scheduled intervals in index order, then the extra
interval if any. Reversing the face permits this order for up to
three intervals. Try both orientations at each identification.
A gap has length $1+e_i+e_j+2t$ for $t\ge0$, where $e$ is one
at the wide side of a mixed contact and zero otherwise. Each
such side needs one lateral edge. Interior runs cost an even
amount with their following private edges. Enforce perimeter arc
lengths and even parity. In the chosen ordering the first gap
on each face goes between perimeter joins. Their sum plus $m$
plus the sum of reversal bits gives the parity, since each join
has odd width and reversing the traversal of one gap toggles
both incident endpoint comparisons.

Check simple cycles in the weighted core through length 32.
Lengths below ten, 16 and 32 are impossible. No additional
ten-cycle can occur since it would have no private edge.
Tile every gap between lateral edges by one private edge
followed by runs of one or three edges, each followed by a
private edge. Record the compulsory missing wide owners of
all full runs, including mixed contacts at their wide side.

Attach all these owners by new seven-edge paths, called rails,
across the runs. They are distinct immediate successors at the
ends of the arms, since the components are paths. If some arm
now has at least three faces, test this union. Otherwise any
longer component must extend one new rail, since all wide
partners of the original faces are included. Try each such
rail and both possible further wide runs on it. Numbering the
rail vertices 0 through 7, these runs span 1 to 4 or 3 to 6,
as the remaining singleton and private edges alternate with
the two wide runs. Add the further rail.

Only unused diagonals can cause more identifications, and
each must use a new rail on at least one side. Include all
free single-edge sites of the tiling, including unoccupied
centers, and all five strictly interior edges of each last
rail. On an extended rail retain the new center and remaining
singleton. Allowing some impossible contacts only enlarges
this test.

[The extension checker](extend.cpp) searches for a simple cycle
from its least vertex. A cycle below ten or of length 16
cannot be repaired. Its image after further identifications
is cyclically nonbacktracking, since two distinct incident
edges could collapse only via a second link between components
already meeting there. A repetition would force length at least
twice the girth. If we find a 32-cycle instead, a diagonal must
identify two marks both visited by the cycle. Each free mark
has degree-two ends and hence is traversed entirely if visited.
Try every such diagonal in both orientations, recurring on
the new graph. The order of disjoint identifications is
immaterial. At most two steps are possible. All 802 extension
tests fail in 38,530 recursive calls.

## Orders at least nine

For the remaining length tests let $a$ precede and $b$ follow
a face. Allow every positive split $d+e=10-a-b$ into its two
arcs, except that two full wide joins force lengths one and
three. Choose one arc per face and pay either zero or the
full width at each join according to whether the ends agree.
All totals are even. Without a diagonal these are simple lifts.
With one diagonal it suffices to avoid either copy of the
identified edge and its endpoints.

For $9\le m\le13$ and three arms the driver uses
[`circuit`](../../boundary030/chains/check.py) with both initial
choices and both closures. Sorting the three positive arm sizes
is exhaustive by rotation and reversal. All 7, 8, 10, 12 and
14 respective triples give a hit of length at most ten, 16, 32
or 64. Each lift contains private edges of multiple faces,
excluding ten. For $m\ge14$ and no diagonal the
[clean interval](../../boundary030/chains/README.md#the-length-interval)
$[2m+2k+4,5m-6]$ contains 64 through order 26 and 128 for
orders 27 through 29. It spans a factor of two thereafter.

### Protecting one end of a diagonal

A diagonal uses a singleton on at least one face. At that
face avoid the arc containing the singleton, which lies strictly
inside it. Use a shorter arc if possible. The longer arc can be
forced only if the shorter has length at least three.

For $14\le m\le59$ function `protected` repeats the
[two-arm calculation](../../boundary032/parallel/README.md)
with four unit joins. Begin with masks $(2^u,0)$ for the
chosen arc of length $u$. Bit $i$ represents length $i$.
Across a join of width $a$ the next masks are
$$
 ((X\cup(Y+a))+d,\quad (Y\cup(X+a))+e).
$$
Here addition shifts sets of lengths. Also interchange $X,Y$
before this update to allow the other twist. Keep initial and
next widths and the number of unit joins. With these fixed a
pair of subsets suffices in place of any supersets by monotonicity.
Close with both twists and four unit joins. Each resulting mask
has constant parity. Every even mask hits a dyadic length.

For $m\ge60$ reserve ten faces immediately following the
protected face. The whole mean arc sum is $2m+8$. Write $M$
for the mean arc sum on the reserved block. On the remaining
string first ignore protection. Make internal joins empty and
use the cheaper complementary assignment, giving at most
$2m+8-M$. Alternatively fill them and take the dearer one,
giving at least $5(m-10)-3$. Protecting the end face changes
either bound by at most nine. Interpolate by changing one
other arc at a time, with cost change at most eight. For each
assignment the ten reserved faces give all lengths of the
required parity from $\min(40,M+4)$ to 47 including boundary
joins by the cited ten-position calculation. Thus the translated
intervals cover every even length from $2m+22$ through $5m-16$.
This spans a factor of two.

### Four arms at orders nine through thirteen

[The diagonal checker](diagonal.cpp) starts with the protected
singleton on the second arc of face zero. Without a diagonal
choose any arc of length at least three for that role. Enumerate
both orders of the feasible arc lengths on all subsequent faces,
ordering the two options so that equal choices at an internal
join pay zero. The closing twist is forced by even parity of
the all-first choice.

Function `search` starts with the first arc only and updates
the two length masks as above. Memoize only prefixes for which
**every** suffix hits 16, 32 or 64 or fails to close. The masks,
remaining faces, remaining unit joins, current and starting
widths and running parity determine these future tests.
No total exceeds $8m$ and the masks have 128 bits.

On a miss, `inspect` uses the second arc at zero, obtaining
prefix and suffix masks. Face $i$ lies opposite zero when two
unit joins occur from zero to $i$. At every such position
test hits conditioned on the first and second options there
by adding prefix and suffix costs. At least one option always
hits, settling the clean case. An interior edge of an arc of
length at least three can block all hits only if the other
option never hits. The middle edge of the full wide join
preceding $i$ can block all hits only if no hit leaves the
join unpaid. For positions passing any of these tests, try all
candidate interior edges and any preceding full wide center,
with either orientation of gluing. Trace simple cycles through
length 32 from their least vertex, rejecting lengths below
ten, 16, 32 and extra ten-cycles.

| $m$ | First misses | Positions | Gluings | Need exterior test | Survivors |
|---|---:|---:|---:|---:|---:|
| 9 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | 0 | 0 | 0 |
| 11 | 32 | 0 | 0 | 0 | 0 |
| 12 | 647475 | 7433 | 23886 | 224 | 0 |
| 13 | 810676 | 12 | 120 | 0 | 0 |

Each scheduled full wide join with degree-two center endpoints
still needs a narrow face. If that face meets the core only here,
it adds a fresh nine-edge path, impossible if the core has a
simple path of length 23 or 55 between these endpoints. Otherwise
the complementary nine-edge path spends at least one edge in
another contact. One of its two gaps from the center to the
next core meeting has length $d$ between one and four. It ends
at another degree-two core vertex. Test both ends of the center
against every such vertex and every $d$. Any internal simple
route giving total at most ten, 16 or 32 forbids the gap. Indeed
the new gap begins with a private edge of the narrow face and
its other private edge next to the center is still outside
the core and this gap, excluding ten. In each residual core
a required center fails both completion tests.

This proves the bound on the entire components. Applying the
O/T theorem to them proves the stated classification.
