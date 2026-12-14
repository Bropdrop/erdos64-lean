# The four-piece wheel test with irregular faces

Here is a planar consequence of the
[irregular reduction](README.md) using the
[four-piece wheel certificate](../wheel/README.md)
without changing its transfers. Call a vertex high if its
degree is greater than three.

**Theorem.** Let $G$ be finite, nonempty, simple and planar
with minimum degree at least three. Suppose no high vertex
lies on a simple cycle of length
$$
                            3,\ 5,\ 6,\ 10,\ 18.
$$
Then $G$ has a simple cycle of length $4,8,16,32$ or $64$.
The same conclusion holds if instead

* no high vertex lies on a 5- or 6-cycle, and
* each high vertex has distance at least four from every
  triangle.

One may allow total deficit at most two with all deficient
vertices incident to one face in a plane embedding. Ordinary
cubic vertices may belong to arbitrarily many of the listed
cycle lengths. No upper degree bound or initial connectivity
condition is used.

## Where the nontriangular dual faces can occur

Suppose the conclusion fails. Take $Q,v,F$ from the
irregular reduction with these five target powers. A high
vertex of $Q$ remains a single vertex in $F$, high also in
$G$. Any triangle of $Q$ must contain a high vertex,
since otherwise it would give a nontrivial three-edge cut.
Here $Q\ne K_4$ and if the order is four then $Q=K_4$
by simplicity and 3-connectivity. A triangle through $v$
would consist entirely of cubic vertices.

For a simple cycle of $Q-v$ of length $d\le6$ through a
high vertex, use the guaranteed passage intervals
$[1,1],[2,3],[4,7],[6,15]$, keeping only the smaller
interval common to all incidences of each type. The
following is the full list missing the target powers.
The word records the lower endpoints in sorted order.
To check it take $x,y,z,w$ copies of the respective
intervals, $x\ge1$ and $x+y+z+w=d$, and test
$[x+2y+4z+6w,x+3y+7z+15w]$.

| $d$ | Word and guaranteed interval |
| --- | --- |
| 3 | $111:[3,3]$, $122:[5,7]$, $144:[9,15]$ |
| 4 | $1112:[5,6]$, $1224:[9,14]$ |
| 5 | $11111:[5,5]$, $11112:[6,7]$, $11124:[9,13]$, $11224:[10,15]$, $12222:[9,13]$, $14444:[17,29]$ |
| 6 | $111111:[6,6]$, $111114:[9,12]$, $111124:[10,14]$, $111222:[9,12]$, $112222:[10,14]$, $114444:[18,30]$, $122444:[17,28]$ |

Each interval contains one of $3,5,6,10,18$. Every lift
passes through the high vertex. Under the alternative
hypothesis a word of all ones is already impossible.
Otherwise move along the core cycle from the high vertex
to a nearest nonsingleton site, at distance at most three.
All intermediate sites are single vertices. If the
entered port is on a triangle this gives distance at
most three to a triangle. The sole other possibility is
the singleton port of a 7, one step from a triangle.
If the nearest distance is three then $d=6$ and there
is just one nonsingleton site. Enter it from the other
direction, also at distance three, using a different port
which must be on a triangle. This proves impossibility in
the alternative case as well.

Thus $Q$ has no triangles. In the dual $D$ use the three
vertices $B$ on the face at $v$ as the boundary. All
degrees in $D$ are at least four, and every triangle is
facial by primitivity of $Q$. Call an interior vertex
small if its degree is at most six. **Every small vertex
is incident only with triangular faces**, by the preceding
cycle test on its primal face. Call such a vertex pure.

## Validity of the wheel cuts

Use the standard polyhedral embedding properties of $Q$
and $D$ as in the [triangle-free planar argument](../../boundary045/planar/TRIANGLE_FREE.md).
The neighbors of a small center form an induced cycle
in their circular order by purity and faciality of
triangles. No two nonconsecutive neighbors
can lie on a common nontriangular face. Indeed let $z$
be the high vertex of $Q$ corresponding to that face.
It is off the primal face of the center. As in the
[mixed cut construction](../../boundary045/planar/TRIANGLE_FREE.md#dual-patches-that-give-simple-cycles),
follow the two dual spokes from the neighbors through the
center, closing through the common face at $z$. This is
a simple closed curve meeting the primal graph at $z$
and crossing the interiors of two edges. Both edges
are off $v$ even for boundary neighbors, since they
are on the primal face of the interior center. They
are nonconsecutive there. Each side therefore contains at least
two vertices of that face.

Use the vertices strictly on the side away from $v$ as
$X$ in the [mixed boundary test](README.md#mixed-boundaries-in-the-primitive-graph),
with $T=\{z\}$ and $e=2$. The opposite side still has
at least two vertices even if $z$ is restored. Thus $z$
is restored and lies in an expanded individual piece
of order at most 15 together with at least two other
vertices. Every vertex of such a piece lies on a cycle
of length 3, 5 or 10. Indeed a 7 adds a singleton to
two triangles and it lies on a 5-cycle. The outer
singleton in a 15 lies on all lengths from 9 to 15
by going around its two 7 children. Also every vertex
in these pieces is within two steps of a triangle.
This contradicts either hypothesis.

In every tested interior patch of a small wheel (spoke
pair, center with two nonconsecutive neighbors, proper rim
path with or without the center, or whole wheel), a
nontriangular face now meets the patch in at most one
vertex or the ends of a single rim edge. In the latter
case it must contain that edge by polyhedral face
intersection. As in the cited mixed cut argument, these
patches have connected complement. The induced tree or
filled fan or wheel does not separate the sphere. On
every face outside it the remaining boundary vertices
are connected along the boundary, so curves in the
complement can be routed along surviving vertices and
edges. Each patch cut gives a single simple primal cycle
avoiding $v$.

## Using exactly the same certificate

Label triangular faces by the site types as in the
wheel certificate. Give every nontriangular face the
singleton type. At each interior dual vertex the sum of
its incident intervals is still the guaranteed interval
around the primal face, since a high vertex contributes
one. In the patch sums, subtract the two incident face
intervals once per internal edge. For a nontriangular
face meeting the patch in the two ends of an edge this
counts $2-1=1$, as required. For a single vertex it
also counts one. Other nontriangular faces contribute
zero. The triangular face computation is unchanged.
All patch tests therefore still hold.

On a small wheel every spoke has two triangular faces.
The exterior face at a rim edge may be nontriangular,
but its recorded type is exactly the singleton type.
At any rim vertex the four known incident faces are
distinct, since an exterior face cannot meet two
different rim edges there. For triangular exterior
faces this also follows from absence of a rim chord.
Hence the same label counts and all local certificate
tests apply.

The special-angle budget at a donor still holds.
Consecutive special neighbors are small, hence pure.
All angles at the donor incident with one of them
are triangles. A run of three or four of these
neighbors induces a path, since a chord would give
a nonfacial triangle through the donor. Its complement
is connected by the same face argument, with no
nontriangular face meeting the path at all. Thus
the certificate's exclusion of five consecutive special
neighbors holds verbatim, including at impure donors.
Only triangular faces pay a small vertex, so a
nontriangular angle can be assessed its prescribed
nonnegative amount and left entirely unspent.

Finally Euler's budget only improves. With $d_x$ the
degree in $D$ and $|f|$ a face length, one has
$$
      \sum_{x\notin B}(6-d_x)
        =\sum_{x\in B}(d_x-2)+2\sum_f(|f|-3).
$$
The boundary supply is still at most
$\frac47\sum_{x\in B}(d_x-1)$, strictly below even
the first term on the right. The certificate gives
nonnegative final charge everywhere in the interior
despite negative total charge. This contradiction proves
the theorem.
