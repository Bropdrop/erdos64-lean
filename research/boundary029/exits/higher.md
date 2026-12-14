# Centers with no cap on the face multiplicities

Let $G$ be a nonempty finite simple cubic graph of girth ten
without simple cycles of lengths 16 and 32. Use **all** ten-cycles
as faces. Assume every edge is covered, and at every vertex some
turn (pair of incident edges) is on no face.

**Theorem.** The edges belonging to two or more faces form
vertex-disjoint trees covering all vertices. In each tree a
distinguished edge, the center, is used by all faces meeting the
tree. These faces fall into two nonempty groups, with one choice
from each of the following three types, independently as a
necessary condition.

* One face uses just the center.
* Two faces use a common three-edge path with the center in
  the middle.
* Four faces use a common three-edge path with the center in
  the middle. Extend this path one step at each end, using
  two possible edges at each end. The four faces use all four
  combinations, each in a five-edge run.

Each face from one group meets each face of the other exactly in
the center and its endpoints.
On any face, maximal runs of multiply covered edges therefore
have lengths one, three, five, with one private edge after
each run. In particular, a face meeting a group of four as one
of its members has either one additional three-edge run, or
two additional one-edge runs. This does not eliminate the groups
of four or give a multiplicity cap of three.

## Pointing to the center

Exactly two of the three turns occur at a vertex by edge coverage.
Point the vertex toward the common incident edge of these two
turns. All faces there use this edge. Its multiplicity is the
sum of the multiplicities of the other two, so it is strictly
larger than either. A center is an edge chosen by both endpoints.
Following the arrows always reaches a center, since the
multiplicities strictly increase until a mutual choice occurs.
The edges selected by at least one arrow form disjoint trees,
one per center. Indeed each tree of vertices flowing to the
same center is connected, and on $r$ vertices it has $r-1$
different chosen edges, as only the center is chosen twice.

Call an edge chosen by neither endpoint a link. A private edge
(multiplicity one) must be a link. A face using any edge
selected by a vertex must also follow the arrows all the way
to that vertex's center. In particular **all faces through a
vertex contain its center**. Walking along a face away from a
center on either side, one follows a path against arrows until
encountering a link. More precisely an edge leaving a vertex
away from its arrow is either chosen by the next vertex, or is
a link. At the far end of a link the face follows arrows to a
center again. These descriptions hold whether or not the link
is private.

Distinct faces meet, if at all, in one path of length one,
three or four. This follows from cubicity, girth and absence
of 16-cycles as in [the overlap theorem](README.md), with
length five excluded since the two remaining five-edge arcs
would form another ten-cycle. At the common endpoint all
three turns would then occur.

## Possible centers

For a center $xy$, use rows for the two choices after stepping
from $y$ to $x$ and columns for the two choices after stepping
from $x$ to $y$. Every row and column occurs by coverage.
The entries count complete faces crossing $xy$ with the
corresponding choices. Faces in a row and different columns
share a path extending from $y$ through $x$, of length three
or four. Faces in a column and different rows satisfy the
reflected rule. Diagonally opposite cells give intersections
consisting exactly of $xy$.

If just two cells occur they are diagonally opposite. Call
the center diagonal. Otherwise it is a switch. We claim a switch
has exactly three nonempty cells, each with one face, with
intersections of lengths three and four on the two arms of
the occupied corner.

Use the [through-edge census](../../boundary028/multi/README.md)
at size four. In the [stored list](../../boundary028/multi/cores.txt)
[centers.py](centers.py) takes all rows with four pairs of leaf labels.
Cells refer to the
first bit on each side. An intersection has length one plus the
sum of the two common prefix lengths. The ten rows with at least
three nonempty cells are as follows, the first seven having an
intersection of length five.

~~~text
00 08 14 88
00 08 24 89
00 08 81 a9
00 14 28 89
00 14 28 8a
00 18 22 83
00 18 22 8a
00 18 24 8a
00 18 82 aa
00 28 82 aa
~~~

Each of the final three rows has a face with two length-three
intersections sharing just the center edge, forbidden by
[the overlap theorem](README.md). A switch with
four or more faces would have a four-face subset with at least
three nonempty cells. Thus a switch has just three faces.
The two overlaps on the common face cannot both have length
three by the same theorem. They cannot both have length four
either. The other faces meet one another only on the center
edge. Their two six-edge complementary paths, this one edge
and the three-edge remainder of the common face form a simple
16-cycle. This proves the switch claim.

## The groups at a diagonal center

A group consists of the faces in one of the two cells. It has
size $p=1,2,3$ or 4. Indeed all faces in the group contain a
common three-edge path $P$ with the center in the middle.
The two choices at each endpoint of $P$ give four possibilities,
which cannot repeat since that would give five common edges.
Use the term run for a maximal interval of multiply covered
edges on a face.

* For $p=1$, each immediate continuation has multiplicity
  one because the endpoints point at the center. The run is
  just the center.
* If $p\ge2$ and at an end of $P$ both continuations occur,
  the terminal points back along $P$. Indeed both turns there
  using the last edge of $P$ occur. Thus the counts of both
  continuations are given exactly by the split in the group,
  since all faces through that terminal pass through the
  center and are in this group. A branch used twice is
  followed by a split into two private edges, since the two
  faces already share four edges and cannot share five.
  The vertex of that split also points back and no other
  faces reach it.
* For $p=4$, each terminal splits the faces two and two, so
  every run through the group has length five.
* For $p=3$, each terminal splits two and one. One face takes
  the double branch at both ends, the other two at one end
  each. The runs have lengths five, four, four. Write the
  long run as $z_0,\ldots,z_5$. The other two runs are the
  intervals $[0,4]$ and $[1,5]$ on this path.
* For $p=2$ with both continuations different at each end,
  the common run is precisely $P$, of length three.

The case left over for $p=2$ has just one common continuation,
so the two faces share four edges. Label the common path
$0,1,2,3,4$ with center $23$ and common continuation $10$.
At vertex 1 both faces through $12$ use $10$. Since $12$
has multiplicity two, the third edge can only be covered by
turning to $10$. Thus 1 points to $10$. Vertex 0 points back
because the two faces split there. The center $10$ is a switch
since the two faces agree at 1 and disagree at 0. In particular
the run continues through this switch.

## Switches are paired

At a switch write the three faces $F,T,U$ so $F,T$ share four
edges, $F,U$ share three, and $T,U$ share just the switch.
On either arm, the first edge after the switch has
multiplicity two, since the endpoint points to the switch.
The next vertex points ahead since the pair using this double
edge continues together and the third edge must be covered.
This double edge is therefore a link.

On the length-three arm, the pair splits beyond the next
edge, making that edge a switch by the same argument as for
$10$ above. These two switches form a mutual pair across
their length-three arm. On the length-four arm, label the
shared path $0,1,2,3,4$, starting with the switch $01$.
Vertex 2 points at $23$ by the double-link observation.
Vertex 3 must point back to $23$. Otherwise the third edge
there would have to turn toward $34$, an outward exit.
There is already an outward exit at 1, supplied by the
third switch face. This would contradict the
[four-edge stem rule](EXTENSIONS.md#four-edge-stems) in
the absence of a five-edge intersection. Consequently $23$
is a center. It is diagonal since the two faces are in the
same cell. That cell contains precisely these two faces,
because its members use $12$. At 4 they split into private
edges as above.

The pair of switches thus gives a three-edge stem with a
width-four outward exit on either side. The two exits are
disjoint by [the simultaneous exit test](EXTENSIONS.md).
Follow the two faces of the stem along the rails used by
these exits. If the rails are different, each stem face has
a run of length six, consisting of the stem and three
additional edges on the chosen rail. The two exit faces have
runs of length four. If the rails are the same, one stem face
has a run of length nine, the other a run of length three.
The exit faces again have runs of length four. In the latter
case number the nine-edge run $z_0,\ldots,z_9$. The exit
runs are the intervals $[0,4]$ and $[5,9]$, the switches are
$34,56$, and the three-edge run of the other face is $[3,6]$.
The edge $z_9z_0$ is private to the long face.

These run lengths are exact. At an end of an outward arm the
split beyond the four common edges gives private edges.
At a switch the third face on a singleton branch also leaves
by a private edge. This accounts for all ends in both
arrangements. It accounts for all runs in the graph since
every face traverses a center, and all chosen edges and every
link occurring on a face are reached by tracing from centers.
In particular no face is entirely composed of nonprivate
edges. No two consecutive edges on a face are private because
one of them is chosen at their common vertex.

Charge each run its length plus one, counting the next
private edge. The charges on each face sum to ten. Possible
charges are $2,4,5,6,7,10$. A run of length six would leave
a residual charge three, impossible. Thus the two outward
arms always use the same rail.

## Eliminating the length-four runs

Call each length-four run a column. Columns arise in pairs
in exactly two ways, called groups for this argument.

* In a group of three faces at a diagonal center the two
  columns are $[0,4],[1,5]$ on the long run $z_0,\ldots,z_5$.
  Join corresponding column ends by $z_0z_1,z_4z_5$.
* In a pair of switches the columns are $[0,4],[5,9]$
  on $z_0,\ldots,z_9$. Join the two pairs of ends by
  $z_0z_9,z_4z_5$.

Call these the group links, each a pair of actual edges.
In each case the four ends are distinct. Ends belonging to
different groups are distinct as well. Indeed an end from a
three-face group is in its diagonal center tree, away from
the center itself, on its own side of the split into groups.
A switch pair contributes two ends which are switch vertices,
and two which are the terminal split vertices on its two
diagonal arms. The latter belong to the corresponding size-two
group in a diagonal tree, away from that center. A size-two
group giving such an arm leads to a unique switch through its
double link. The two groups at a diagonal center have disjoint
vertices away from the center. The two interior vertices of
the switch pair not used as column ends belong to those same
switches and cannot be ends elsewhere. This also proves that
**no column meets a column end of another group**. Different
columns may still meet each other inside a diagonal center.

A face containing a column has a second column, since the
remaining charge five can only be a second five. Its two private
edges give a second pairing of the columns, again by two
actual edges between their ends. These paired columns cannot
be the two of a single group. In the first type they have
overlapping interiors, and in the second the two exit faces
are distinct. The private edges are different from the group
links. In particular the private group link $z_0z_9$ belongs
to the nine-run face, which contains no column.

Contract the two columns of each group for bookkeeping.
The pairing by faces gives a finite loopless graph of degree
two on the groups, allowing parallel edges. If nonempty,
choose a component. It must have at least three groups, since
the group links and private pairs alone form a nonempty
2-regular simple graph on four vertices per group. At most
eight vertices would violate girth.

Take three consecutive distinct groups. The two private pairs
between them and the middle group links give two disjoint
paths of length three from the ends of one end column to
the ends of the other. Use a four-edge path across the first
column and a six-edge path across the last, as follows.

If the component has a switch pair, choose it as the last
group. The six-edge path is the complementary arc of the
nine-run face, using the other column and the two group
links there. Otherwise use the complementary arc on the
five-run face of the last group. This arc uses one group
link and the rest of that face outside the long run.
What remains after its charge six has either one charge four
or two charges two. There are no switch groups in this
component, but switch groups elsewhere in the graph must
also be considered. To avoid this issue **first eliminate all
components containing switch pairs** by the first choice.
Only then use the second choice. Now the rest of the five-run
face consists of private edges and either one three-edge run
in a size-two group or two single center edges. None of the
vertices on those runs is a column end. Thus in either case
the six-edge path misses the two connectors except at its
prescribed ends. The same holds for the four-edge column
by the end-disjointness above.

If the two end paths meet, take a common vertex. For each
connector measure the sum of distances along the two end
paths from its two ends to this common vertex. The sums for
the two connectors add to ten. Hence one connector closes
with two paths of total length at most five. They may
intersect earlier, but then their union still contains a
simple path between the connector ends of length at most
five, internally disjoint from the connector. This gives
a cycle of length at most eight, impossible. Therefore the
end paths are disjoint. Together with the connectors they
give a simple cycle of length $4+6+3+3=16$.

No columns remain. Hence there are no switches or size-three
groups, and all size-two groups have just their three-edge
run. All links are now private. This proves the theorem.


## Verification

From the repository root regenerate and compare the census, verify
the two stem rules and test all size-four switches.

~~~sh
python3 research/boundary028/multi/check.py
python3 research/boundary029/exits/check.py
python3 research/boundary029/exits/extensions.py
python3 research/boundary029/exits/centers.py
~~~

The final check inspects 39 rows of size four, excluding seven
switches by five-edge intersections and the other three by the
one-edge overlap theorem.
