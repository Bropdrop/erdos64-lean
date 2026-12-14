# Sharp local controls for the two multiplicity bounds

Use the [through-edge encoding](README.md) for the following
two subcubic graphs. Each is the union of the specified ten-cycles.
Every edge is covered.

~~~text
00 24 42 66 88 ac ca ee
00 14 22 43 66 88 9c aa cb ee
~~~

The first graph has 46 vertices, the second 50. The complete
simple-cycle counts by length, verified by [check.py](check.py)
using the same least-vertex search as for the census, are as
follows.

| Length | First graph | Second graph |
|---:|---:|---:|
|10|8|16|
|12|8|8|
|14|4|6|
|18|16|41|
|20|10|10|
|26|0|62|
|28|32|30|
|34|0|46|
|36|0|36|
|38|16|9|
|42|0|12|
|44|0|6|
|50|0|1|

No length is divisible by eight. In the first graph all eight
ten-cycles use the distinguished edge and each has an edge on
no other ten-cycle with at least one endpoint cubic. In the second
graph ten of the sixteen ten-cycles use the distinguished edge.
In the first graph the degree-two vertices induce eight paths
on four vertices each. In the second they induce eight paths
on three vertices each and two on four vertices each. The checker
tests these facts on the actual graphs.

## Moving the deficient vertices away

At a stage apply the following operations on the paths induced by
degree-two vertices, all new interiors fresh and disjoint.

* On a path of even order, pair consecutive vertices. For each pair
  add another path of length nine between its ends. The single new
  ten-cycle covers the added edges. A simple cycle using the new
  path either closes on the paired edge or replaces that edge on
  an old simple cycle, increasing length by eight. The new internal
  vertices form a path of order eight.
* On a path $x,y,z$ of order three, add a fresh vertex $w$ and
  internally disjoint paths to it from $x,y,z$ of lengths $5,4,5$,
  respectively. Together with $xy,yz$ this is a theta between
  $y,w$ with lengths $6,4,6$. It has cycle lengths $10,10,12$,
  and all new edges lie on a ten-cycle. A simple cycle using this
  theta and its exterior must cross from $x$ to $z$ or the reverse.
  These are its only attachments, each having just one external
  edge. The simple internal $x,z$ paths have lengths 2 and 10.
  Thus a changed cycle is an old simple cycle with an increase
  of eight. The new degree-two vertices induce paths on four,
  three and four vertices.

These arguments can be applied successively because the operations
in a stage use disjoint sets of old vertices. No cycle length becomes
divisible by eight, and the girth remains ten. In particular all
dyadic cycles are absent. All edges are still covered by ten-cycles.
There are no new ten-cycles except the specified local ones, which
touch old edges only between formerly degree-two vertices.

The degree-two vertices of each stage become cubic, the new ones
are farther from the distinguished edge by at least one, and
distances between old vertices do not decrease. After $r+1$ stages
all vertices within distance $r$ of either end of the distinguished
edge are cubic. The private edges in the first graph remain private,
so every cover still uses all eight original faces. Each added
nine-edge path also retains private edges. The first graph uses
only the even-order operation, so its cover stays unique. In the
second graph the distinguished edge remains on ten faces.

These examples show that even arbitrary fixed-radius tests imposing
cubicity and coverage around a heavy edge cannot lower the respective
bounds. Each finite stage still has degree-two vertices. It does
not refute the finite cubic conjecture or the proposed global
selection bound.
