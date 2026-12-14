# Wheel cuts when the shortest surviving triangle lifts to nine

Use the [irregular reduction](README.md) with
$P=\{4,8,16,32,64\}$ and its plane graph $Q$. Keep its
root $v$ and physical expansion $F$. The dual $D$ is simple
and 3-connected. Call the three vertices on the face at
$v$ boundary vertices and all others interior. A triangular
face of $D$ has the type of its cubic primal site's piece.
A face of length at least four corresponds to a high vertex
of $Q$ (degree at least four). Give it the singleton type.
Here type means **order** $1,3,7,15$, corresponding
respectively to indices $0,1,2,3$ in the checker.

Here are the geometric facts for the
[certificate with gaps](../gaps/README.md). Assume every
triangle in $Q$ has a high vertex $Z$ and two sites $U,W$
of type 7. This assumption holds, for example, if no high
vertex in the original graph lies on a cycle of length
3 or 5. Indeed a triangle must contain a high vertex by
primitivity, and only one by independence. It misses $v$
since all neighbors of $v$ are cubic. The only surviving
type triples are $(1,1,1),(1,3,3),(1,7,7)$ by the
[cyclic join calculation](../../boundary045/branching/FOUR.md#the-complete-calculation-at-a-tetrahedron).
The first two give a triangle or a 5-cycle through the high
vertex. This argument only uses the high vertex in the
**original** graph for the two cycle exclusions.

Every triangle of $D$ bounds a triangular face, since the
corresponding primal cut of size three isolates one vertex.
We use the polyhedral embedding properties on both sides.
In particular each face boundary is an induced cycle and
two different faces meet in at most one vertex or one edge
with its ends.

## Neighbors of an interior degree-three vertex

Let $y$ be a degree-three vertex in $D$. Its primal face
is a triangle $ZUW$ as above, so $y$ is interior. At each
of $U,W$ the two incidences in this triangle must be the
two triangle ports of the 7. Using its singleton port would
lower the attainable minimum to at most eight, producing
an 8-cycle. Write $f,g,h$ for the neighbors of $y$ across
$UW,ZU,ZW$, respectively. We have the bounds
$$
          d_f\ge8,\qquad d_g,d_h\ge12
                 \quad\text{whenever the respective vertex is interior}.
$$
The proof imposes no bound here on the three boundary labels.

For $f$, its face in $Q$ contains $UW$ and omits $Z$ by
face intersection. In the expansion we can go directly
between the two remaining singleton ports of $U,W$, or
indirectly through $Z$. The two ranges of vertex counts
are $[6,14]$ and $[7,15]$, together giving $[6,15]$.
Indeed each 7 supplies $[3,7]$ on the passage from its
singleton to either triangle port. For $g$ the primal
face contains $ZU$ and omits $W$. Direct traversal of
$Z,U$ gives $[4,8]$. Traversal via $W$ gives $[8,15]$,
since at $W$ both triangle ports are used. Together these
give $[4,15]$, and the same holds at $h$. All detours
are simple and independent of the choices on the rest
of their respective facial cycles.

In each case let $t$ be the number of other sites, so the
dual degree is $t+2$. Let $[a,b]$ be their summed interval.
The [passage table](README.md#lifts-and-signed-cost)
gives $a\le6t$ and $2a-b\le t$. For an interior neighbor
the cycle range $[a+c,b+15]$ avoids $P$, with $c=6$ for
$f$ and $c=4$ for $g,h$. Its upper endpoint is at least
16. If the lower endpoint exceeds 64 then $6t\ge65-c$.
Otherwise there is $p\in\{16,32\}$ with
$$
          a+c\ge p+1,\qquad b+15\le2p-1.
$$
Hence $t\ge2a-b\ge18-2c$. Both alternatives give the
asserted degree bounds. In particular no interior vertex
of degree four through six is adjacent to $y$.

## The one possible mixed separation

Fix an interior center $s$ of degree at least four in $D$.
Two neighbors $u,u'$ that are nonconsecutive around $s$
cannot be adjacent since a triangle is facial. Suppose
they are on a common nontriangular face corresponding to
the high vertex $Z$. That face does not contain $s$, since
its boundary is induced. Draw a curve along the two spokes
$us,su'$ and close it through this face at $Z$. As in the
[mixed cut construction](../../boundary045/planar/TRIANGLE_FREE.md#dual-patches-that-give-simple-cycles)
this is a simple closed curve meeting the primal graph
only at $Z$ and in the interiors of two nonconsecutive
edges on the primal face of $s$. Neither edge touches
$v$, even with boundary neighbors, since $s$ is interior.
Both sides have at least two vertices on that primal face.

Take the vertices strictly on the side away from $v$ as
$X$ in the [mixed boundary result](README.md#mixed-boundaries-in-the-primitive-graph).
Here $T=\{Z\}$ and $e=2$. Restoring $Z$ still leaves
at least two vertices outside, so the result applies.
It says that $S=X\cup\{Z\}$ expands to an individual
piece with $Z$ as an outer port. All vertices of $X$
are cubic. Every node of the piece's ternary join tree
occupying at least two sites must therefore contain $Z$.
Each site is an entire node of the tree.

Consider the immediate join above the singleton $Z$.
The other two children are each single sites. Hence the
three children make a triangle of $Q$ through $Z$. By
hypothesis the two sites have type 7, so this join is
already the full 15. It follows that $X=\{U,W\}$ and
the vertices of $S$ make precisely the triangle $ZUW$.
This triangle is facial. If both sides contained vertices,
3-connectivity would require every triangle vertex to
have a neighbor on each side, impossible at the cubic $U$.
The face of $s$ uses both crossing edges and the portion
inside the curve runs along $UW$, since $U,W$ are the
only vertices there. Thus $s=f$ in the preceding notation.
The two other faces at the two crossing edges are $g,h$:
at $U$ the third edge besides $UZ,UW$ is incident to
$f,g$, and likewise at $W$ to $f,h$. Consequently
$$
       d_s\ge8,\qquad
       d_u,d_{u'}\ge12\ \text{for those of }u,u'
                          \text{ that are interior}.
$$
In particular this obstruction cannot arise at an
interior center of degree four through six, or between
two interior neighbors of degree five at any interior
center.

## Which patches give simple cycles

First take an interior center $s$ of degree four through
six. List its neighbors in circular order. Two consecutive
neighbors are joined by a rim edge exactly when the angle
between them at $s$ is triangular, by faciality of every
triangle. Call the other angles gaps. There are no adjacent
gaps, since two incident nontriangular faces sharing an
edge would correspond to adjacent high vertices of $Q$.
Each gap face contains on this wheel only its two rim
vertices and $s$, by the induced boundary property.

Every nontriangular face away from $s$ meets the rim in
at most a single vertex or the endpoints of one rim edge.
Indeed nonconsecutive neighbors are excluded by the mixed
separation argument. Two consecutive neighbors at a gap
cannot also share another face by face intersection, and
if their rim edge exists a face containing both must
contain the edge.

For each of the following sets take only tests where
every included vertex is interior.

* A singleton, a spoke pair or the center with two
  nonconsecutive neighbors.
* A proper consecutive run of neighbors with no gap
  between successive terms of the run.
* The center with a consecutive run of neighbors,
  allowing gaps in the run and allowing the entire rim.

Each set induces a connected graph. Fill the triangular
faces between $s$ and successive chosen rim vertices
whenever the three vertices are included. The resulting
patch is a tree, a disk, or a union of fans and spokes
meeting only at the center. It does not separate the
sphere. Every face outside the patch has its surviving
vertices connected along its boundary, when any survive.
Indeed in a nontriangular face the included corners
are empty, a singleton, one edge or a length-two path
through $s$ at a gap. A gap's two rim vertices cannot
both occur in a proper gap-free rim run omitting $s$:
to go around the opposite way would require the full
rim. For triangular faces the property is immediate.

Thus the complementary vertices induce a connected
graph. A curve between surviving vertices avoiding
the patch can be taken to cross edges away from their
endpoints. Each crossed edge has a surviving end since
the patch is induced. Route between these ends along
surviving face boundaries. Hence the cut gives a single
simple primal cycle avoiding $v$. For completeness,
the crossed primal edges form a nonempty even graph by
face parity. Any simple cycle in it disconnects the
dual by the Jordan curve theorem. Since the two shores
were connected the cut is minimal, so these edges are
exactly that cycle.

For the lift interval, sum the incident type intervals
at the selected vertices and subtract the two face
intervals at each internal edge. A triangular face
contributes its interval if it meets both shores and
zero otherwise. In a nontriangular face the number of
chosen vertices minus the number of chosen boundary
edges is one when met and zero otherwise, so the same
formula works with the singleton type. This justifies
the spoke and rim subtractions, with no rim subtraction
across a gap. The two angles at a spoke and the exterior
faces at the existing adjacent rim edges are distinct
at that rim vertex. This follows from the face
intersections just proved and the absence of rim chords.
Thus their labels obey the multiplicity test as well.

## Special angles at a donor

Let $s$ now be an interior donor of degree $d\ge7$ and
let $b$ count the gaps around it. A special neighbor is
an interior vertex of degree five incident with four
singleton types and one type 3. Count an angle only if
it is triangular and both its neighboring vertices are
special. The count $a$ satisfies
$$
                             5a\le3(d+b).
$$
To prove this, consider three or four consecutive special
neighbors with no intervening gap. They induce a path by
faciality of triangles. Its complement is connected by
the previous argument: the mixed obstruction between
nonconsecutive special neighbors was excluded irrespective
of $d$, and a gap at $s$ cannot have both endpoints in
this proper gap-free run. Thus the path gives a simple
primal cycle with the indicated interval calculation.

For three such neighbors at least one of the two edges
of the path must have an incident type 3. Otherwise the
cycle has eleven sites including three triangle replacements
and its lift interval contains 16. Two adjacent path
edges cannot both have type 3 incident to them, since
the sole such triangle at their common vertex would
contain the two nonadjacent ends. In four such neighbors
the first and last edges cannot both have type 3 incident
either. The resulting fourteen sites would have two
triangle replacements and again allow 16. Thus the only
edge incident to type 3 in a run of four is the middle
edge. Two overlapping runs of four now exclude a run
of five.

Insert one nonspecial symbol into the cyclic list at
each gap. There are $d+b$ symbols and $a$ consecutive
special pairs. Every special run has length $j\le4$,
and uses $j+1$ positions counting its following nonspecial
symbol. Since $5(j-1)\le3(j+1)$, summation proves the
bound. The extra $3b$ in this estimate is relevant
when paying for an impure donor's angles.
