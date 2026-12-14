# Four paths for every pair of landings

**Lemma.** Every infinite locally finite 3-connected simple
graph $H$ contains a finite connected subgraph $F$ with the
following property. For every pair of distinct vertices
$x,y$ of $F$ there are four simple $x$–$y$ paths in $F$,
of lengths $a,b,c,d$, satisfying
$$
                         a+b-c-d=2.                         \tag{1}
$$
One can require $F$ to contain any given finite subgraph of
$H$. In particular if $H$ contains an odd cycle one can also
require both parities of path length at every pair of landings.

## Keeping three stars intact

Choose three distinct centers, and three distinct neighbors
of each. Different stars may overlap. Take the designated
set $D$ to consist of all their vertices and all vertices of
the finite subgraph to be preserved. Keep every edge of that
subgraph and the nine specified incidences at the centers.

There is a finite subgraph $L$ containing these data in which
after any two or fewer deletions all surviving vertices of $D$
belong to one component. For each pair in $D$, include a joining
path. For each internal vertex of that path, include a path
avoiding it. For each internal vertex of the second path,
include a path avoiding both specified vertices. This uses
3-connectivity only in $H$. After two deletions missing the
endpoints either the first path survives, a second path
survives, or a corresponding third path survives.

Reduce $L$ to a simple 3-connected graph $J$ while keeping
a subdivision model in $L$. At each step retain $D$ and
the property just proved about its surviving vertices.
The kept edges specified above are always represented by
actual single edges. If the current graph is disconnected,
keep the component of $D$. Otherwise, if it has a separating
set $S$ of size at most two, take one of minimum size.
After deleting $S$, keep the component of $D-S$ and restore
$S$ with its incidences on this side. When $|S|=2$, join its
vertices by an edge if missing. In that case the old graph
was 2-connected by minimality of $|S|$, so every discarded
component has both vertices of $S$ as neighbors. The new
edge is represented by a path through one such component,
expanded using the old subdivision model. Its interior
misses the rest of the retained model. When the edge already
exists keep its old representation.

A path joining surviving designated vertices after deletions
can have every excursion through a discarded side replaced
by the edge across $S$ or erased at a single attachment.
Thus the required connectivity on $D$ persists. Each step
lowers the order, which stays at least four. At termination
we have $J$ and its finite subdivision $F$ in $H$. Give each
edge of $J$ the length of its model path. Each center has
at least three incident edges of weight one.

## Allowing landings inside edges

We use the [reversible edge result](../boundary034/rotations/README.md#the-four-paths-at-a-prescribed-edge).
For a finite simple 3-connected graph $Q$ with edge $st$,
in $Q-st$ at most two edges at any nonterminal are rigid
for simple $s$–$t$ paths. At any other incident edge $f$,
four paths have signed sum of their unoriented edge vectors
equal to twice the vector of $f$. With positive integral
weights this gives twice its weight. The following choices
of $Q,s,t$ leave a nonterminal center with at least three
incident edges of weight one, so a reversible unit edge
is always available.

* If $x,y$ lie on the same closed model path of a core
  edge $uv$, take $Q=J$, $s=u$, $t=v$, reversing names
  if necessary so the order is $u,x,y,v$, allowing endpoint
  equalities. Expand four $u$–$v$ paths in $J-uv$ and add
  the fixed tails from $x$ to $u$ and $v$ to $y$. These
  tails are disjoint and meet none of the four interiors.
  Their lengths cancel in (1).
* Otherwise split the core edge at each landing lying in
  its interior, with the weights of the two pieces given
  by their actual lengths. Any two split edges are distinct.
  Use the resulting $x,y$ as $s,t$ and add $st$ to obtain
  $Q$. This edge was absent by the case distinction. No
  unit edge has been split. The four paths in $Q-st$ now
  expand directly to paths in $F$.

In either case at most two of the three centers are
terminals. At a remaining center all three specified unit
edges are still available. Expansion preserves simplicity
by internal disjointness of the model paths.

For completeness the second construction is 3-connected.
Call the inserted vertices split vertices. After at most
two old vertices are deleted, with no split vertex deleted,
the surviving old vertices are connected using the original
3-connectivity and subdivisions. With two split vertices,
their adjacent pair has at least three distinct old
neighbors in total, so it reaches the surviving old graph.
With one split vertex its two original neighbors and the
other terminal are three distinct old vertices, again
sufficient. If exactly one split vertex is deleted, the
old graph loses at most one vertex and one edge. Deleting
at most one vertex from $J$ leaves a 2-connected graph,
which has no bridge. A remaining split vertex has at least
one surviving neighbor. Deleting two split vertices simply
removes two edges from $J$, harmless by 3-edge-connectivity.

Finally $F$ is 2-connected since it subdivides a 3-connected
graph. When it contains an odd cycle, take two disjoint
paths from $\{x,y\}$ to that cycle by vertex Menger, allowing
trivial paths. Trim at first contact. The two arcs between
the distinct contacts give simple paths of opposite parity.
Thus on such a piece the gcd of terminal length differences
is exactly one, by (1). In the bipartite case it is two.
