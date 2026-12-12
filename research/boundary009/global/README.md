# Compensating for uncovered vertices by contracting pairs

This is a written obstruction to both types of
[minimum terminal failure](../../../docs/TERMINAL_SELECTION.md). It
uses minimum order for graphs of total deficit at most one. The proof
works directly on the completion $B=K+r$, retaining the extra vertex
and its edges. A dyadic simple cycle found in $B$ either lies in $K$
or opens at $r$ to the required terminal path of length $2^k-2$.

A **clean triangle** here means a triangle all of whose vertices have
degree at most three in $B$. In case C, $B$ is cubic, so all triangles
are clean. In case R the unique degree-two vertex $r$ may belong to
a clean triangle, and high degrees off the selected triangles are
unrestricted. Two clean triangles are disjoint. A shared edge gives a
4-cycle, and just one shared vertex requires degree at least four.

**Consequences.**

* In either type, remove the vertices of any disjoint family of clean
  triangles and look at the subgraph on the remaining vertices $U$.
  It cannot consist of isolated vertices, single edges and four-vertex
  paths, in any numbers. More generally the criterion below allows one
  unmarked surviving edge and accounts for degree slack at every vertex.
* In case C at least **seven** vertices of $B$ must lie outside triangles.
  In fact the induced graph on those vertices needs at least five edges.
* In a 4-cycle-free cubic graph of **any** order, the same configurations give a
  reduction to a smaller graph in the full deficit-one class. The
  argument does not assume that every graph is cubic or rich in triangles.

## A cycle inequality for every permissible selection

Suppose $B$ is the minimum in the terminal formulation. It has no
simple dyadic cycle, and every smaller nonempty simple graph of deficit
$D=\sum_v(3-d(v))_+\le1$ has such a cycle. Choose disjoint clean
triangles and let $U$ be all vertices not in those triangles. Form $Q$
by shrinking each chosen triangle to a vertex, of type $T$. The vertices
of $U$ retain their type. Pick a matching $M$ in $B[U]$ on edges
outside triangles in $B$. Contract these pairs as well to obtain $F$.
Require that at least one triangle or pair was contracted.

The simultaneous quotient is simple after removing internal edges.
Two different external edges between two classes with distinct
endpoints on each side would make a 4-cycle, since every class is
a clique. If the edges share an endpoint, their two other ends cannot
belong to a matched pair by the triangle exclusion. Nor can they belong
to a chosen triangle, since using its third vertex would make a
4-cycle. In particular $Q$ is simple too. Degrees of singleton classes
are unchanged. A triangle has degree three in the quotient, or two if
it contains $r$ in type R. A pair has degree $d_B(u)+d_B(v)-2\ge3$.
Thus $D(F)\le1$.

We may now **delete** any further set of quotient edges $Z$ provided
$D(F-Z)\le1$. Denote by $Z^*$ their unique preimages in $Q$.
For each cycle $C$ of $Q-Z^*$ write

* $a,u$ for its numbers of $T,U$ vertices,
* $s=|E(C)\cap M|$ for the number of traversed matched edges,
* $w$ for its number of edges between $U$ vertices outside $M$,
* $z$ for its number of edges between $T$ vertices.

**Necessary inequality.** For every such choice there is a simple
cycle $C$ as above satisfying **all** of
$$
  P=a+u-s=2^k,\quad k\ge2,\qquad
  w-z\ge 2\lfloor s/2\rfloor+2.                         \tag{1}
$$
Moreover no edge of $M$ is a chord of $C$.

Indeed $F-Z$ has a simple $P$-cycle by order minimality. Open each
matched pair by using its internal edge when the two incidences use
different ends, and otherwise its common attachment. This lifts to a
simple cycle $C$ in $Q-Z^*$ of length $P+s$. The classes are disjoint
and the quotient visits each at most once before returning. Each
traversed pair contributes two different $U$ vertices, so $u\ge2s$.

In a visited triangle the two successive external edges meet different
corners, since every corner has at most one external edge. There are
simple internal routes of lengths one and two. Choosing these routes
independently realizes **every integer** in
$$
 [P+s+a,\ P+s+2a]
$$
as a simple cycle length in $B$. This is the interval principle of
[packet 004](../../boundary004/gadgets/interval_theorem.txt) applied
after opening the pairs. Its lower endpoint is at most $2P$ because
$u\ge2s$. Thus either $a=s=0$ gives the original dyadic cycle, or
the upper endpoint must be strictly less than $2P$. Consequently
$u-a>2s$. Counting incidences of both types on $C$ gives
$u-a=s+w-z$. Hence $w-z>s$, and $w-z$ is even since $P=a+u-s$
is even. This proves (1).

Conversely, if every simple cycle in the smaller graph violates the
inequality on opening the pairs, any dyadic cycle there would give a
dyadic cycle in the original graph. In particular this is automatic
if at most one unmarked $U$–$U$ edge survives. This sufficient test uses
no regularity of vertices not in the chosen triangles.

## A family of arbitrarily many path components

Suppose $B[U]$ consists of isolated vertices, edges and four-vertex
paths. No edge in this graph belongs to a triangle in $B$, since a
vertex of a chosen triangle cannot have two neighbors in $U$. Match
each isolated edge and both end edges of each four-vertex path.
Delete the middle edge of each path after contraction. These deletions
are disjoint on the paired classes. Each affected class drops from at
least four to at least three, except possibly the unique class containing
a degree-two $r$, which drops from at least three to at least two.
In that event no other class has deficit. No unmarked $U$–$U$ edge
remains. The construction has made a contraction since otherwise $B$
would have no edges. This contradicts (1).

## The cubic case

Select all triangles of $B$, so $B[U]$ is triangle-free. It is also
4-cycle-free. Suppose first that it has at most four edges. Take a
maximum matching. At most two edges remain unmarked. For three or
fewer edges this is immediate. For four edges, matching number one
would force a star or triangle, impossible in a triangle-free graph
of maximum degree three. If there are two unmarked edges, delete one
of them after contraction. It touches at least one paired class by
maximality. This costs at most one deficit unit, since paired classes
have degree four and all other classes have degree three. In all cases
at most one unmarked edge remains. Again at least one contraction
was made, contradicting (1).

Now suppose $|U|\le6$. By the preceding argument $B[U]$ has at
least five edges. If it has a cycle, the possibilities are a hexagon,
a pentagon with a pendant vertex, and a pentagon with at most one
additional isolated vertex. Indeed a chord of either cycle or a sixth
vertex with two neighbors on the pentagon gives a triangle or 4-cycle.
If it is acyclic it must be a tree on six vertices.

### A perfect matching on six vertices

In the hexagon and the pentagon with a pendant vertex there is a
perfect matching. For the latter use the pendant edge and pair the
remaining four vertices along their path. Take the perfect matching
as $M$. The three unmarked edges form a triangle on the three paired
classes by simplicity of the quotient. Delete any two of these edges.
The three paired classes drop from degree four to degrees two, three
and three, so the deficit is one. Only one unmarked edge survives,
contrary to (1). A tree with a perfect matching works the same way,
deleting just one of its two unmarked edges.

### A pentagon, possibly with an isolated vertex

Each pentagon vertex has exactly one neighbor of type $T$ in $Q$.

No consecutive pair of pentagon vertices can share a $T$ neighbor,
since the resulting triangle of $Q$ expands to a 4-cycle in $B$.
No $T$ can meet more than two pentagon vertices since an independent
set of the pentagon has size at most two. Moreover at most **one**
pair of pentagon vertices can share a $T$ neighbor. Otherwise there
are two disjoint diagonal pairs with distinct such neighbors. Up to
relabeling they are $\{0,2\}$ and $\{1,3\}$, with shared neighbors
$T_0,T_1$ respectively. The cycle
$0,T_0,2,3,T_1,1,0$ of $Q$ expands by two direct triangle routes
to length eight in $B$.

Label the pentagon cyclically $0,1,2,3,4$, putting vertex 4 in the
possible unique pair if it exists. Match $01$ and $23$, and delete
the quotient edge coming from $12$. Both affected classes still
have degree three. A cycle satisfying (1) would have to use both
surviving unmarked edges $34,40$ and have $z=0$ and $s\le1$.
Every pentagon vertex on the cycle must use at least one edge of
the pentagon, since it has just one $T$ neighbor. Thus there are at
most $3+s$ pentagon vertices on it, since each matched edge touches
one of $0,3$. Including a possible isolated vertex gives $u\le4+s$.
As $u-a=s+w-z=s+2$, we get $a\le2$ and $P=2a+2$. The only dyadic
possibility is $a=1$. The isolated vertex cannot be used, since it
would require two distinct $T$ neighbors on the cycle. The two cycle
neighbors of the lone $T$ are therefore distinct pentagon vertices,
neither of which can be 4 since both incidences there are already used
by $34,40$. This contradicts the choice of 4.

### A tree without a perfect matching

A six-vertex tree of maximum degree three has at most two vertices of
degree three, since its leaf count is two more than that number.
With none it is a path and has a perfect matching. With one it has
arm lengths $2,2,1$ or $3,1,1$. The former admits a perfect matching,
pairing the center with its closest leaf. With two it has two adjacent
centers, each with two leaf neighbors.

In the two-center tree match each center with one leaf and delete the
edge between centers after contraction. Both classes retain degree
three. The two unmarked edges that survive must both be used by (1),
with $s\le1$. But neither center has a $T$ neighbor, so both matched
edges must also be used, a contradiction.

For arm lengths $3,1,1$ write the edges as $hx,hy,hb,bc,cd$.
Match $hx,bc$ and delete $hb$. Both paired classes retain degree
three. Again (1) forces both surviving unmarked edges $hy,cd$ and
gives $z=0$, $s\le1$. Vertex $h$ has no $T$ neighbor, so $hx$ must
be used. Hence $s=1$ and $bc$ is omitted. Since $b$ has only one
$T$ neighbor, it cannot be on the cycle. Thus exactly $h,x,y,c,d$
occur from $U$, giving $u=5$. The identity $u-a=s+w-z=3$ gives
$a=2$, and $P=a+u-s=6$ is impossible.

This completes the cubic exclusion. It does not handle arbitrary
arrangements of the uncovered vertices. In particular a triangle-free
cubic graph still requires a different argument.
