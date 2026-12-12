# Power paths from the exception and what can block a change of arms

Use the [one-exception minimum](../../../docs/TERMINAL_SELECTION.md).
In particular the finite simple graph $B$ contains no dyadic cycle.
Every nonempty graph with deficit $D=\sum_v(3-d(v))_+\le1$ and fewer
vertices, or equally many vertices and fewer edges, contains a dyadic
cycle. A dyadic length means $2^k$ with $k\ge2$. All paths and cycles
in this note are simple. These results are written proofs.

In R let $r$ be the exception, put $N_B(r)=\{x,y\}$ and $K=B-r$.
In C we can take **any** vertex as $r$ and again put $K=B-r$. In both cases write $g$ for
the girth of $B$ and call a neighbor of an endpoint used by a path
its turn there. The goal is still to force a dyadic cycle in $K$ or
a path of length $P-2$ between two of its terminals. The results
below need no decomposition along cuts, so in particular apply when
$K$ is a single 2-connected block.

## Two different turns at both ends

**Theorem 1.** For every $z$ at distance at least three from $r$ in
$B$, two dyadic $r,z$ paths exist with different first **and**
different last turns. In R this also holds at distance two if one
allows two as a power length. The exponents may differ.

For distance at least three identify $r,z$ into a single vertex $h$.
There is no common neighbor and no edge between them, so every
original edge has a unique image, every degree except their own is
unchanged, and $d(h)=d(r)+d(z)\ge5$. This smaller graph has minimum
degree at least three.

In particular **after deleting any one edge incident to $h$** there
is still deficit at most one. A forced dyadic cycle in this deletion
must visit $h$, and its two incidences have to come from different
preimages of $h$. Otherwise it would have been a dyadic cycle in $B$.
Opening the cycle gives a simple path of the same length avoiding
the deleted edge. Hence the table of first and last turns has at
least two nonempty rows and two nonempty columns. This gives two
marks differing in both coordinates. Indeed if two marks in one row
differ in column, a mark in another row differs in column from at
least one of them. If every row has only one mark the conclusion
follows by choosing two different columns.

For distance two in R, suppose $z$ is adjacent to $x$. By absence of
four-cycles it is not adjacent to $y$. Use a dyadic $x,y$ path in $K$
starting at $xz$, given by the [prescribed-turn argument](../../boundary008/routes/README.md).
For clarity, when $x,y$ are nonadjacent, delete $x$ in $K$ and add
$zy$. Only the other neighbor of $x$ might now be deficient. Opening
a forced cycle at $zy$ and prepending $xz$ gives the path. For adjacent
terminals, identify them and drop the resulting loop. There is no common
neighbor, the merged vertex has degree two, and a dyadic cycle opens to
a path of the required length. It cannot use the direct edge, so it
starts at $xz$. In either case reverse the path, omit the final $zx$
and prepend $ry$. This gives a dyadic $r,z$ path differing in both
turns from $r,x,z$.

**Edge restriction.** At distance at least three, any edge common to
all the dyadic $r,z$ paths must have **both** endpoints cubic in $B$
and neither can be $r$ or $z$. In fact deleting any edge at a
higher-degree vertex of the identified graph costs at most one unit of
deficit. More generally any set of edges whose deletion leaves deficit
at most one must miss an entire dyadic path, as in the
[deletion test](../../boundary008/TRANSVERSAL.md). No contraction of
a positive-length path is needed here.

## A restriction on the distances that could lack a long path

Let $q$ be the largest power of two strictly below $g$, allowing $q=2$.
Use the pairs in Theorem 1 and put $d=\operatorname{dist}_B(r,z)$.
Then **either there is a dyadic $r,z$ path longer than $g$**, or all
the following conditions hold.

1. $d$ is a power of two and
   $g-q\le d\le q/2$. There is a unique shortest path.
2. There is a cycle of length $q+d$ through $r,z$ consisting of that
   shortest path and a path of length $q$.
3. Every path of power length (including two) between these endpoints
   has length $d$ or $q$. All the turns for length $q$ share one row
   or one column.

Thus if $g>3q/2$ every pair in the theorem has a path longer than $g$.
In R this applies to every nonterminal in $K$. In C at distance at
least three one also has $d\ge4$ in the exceptional alternative.

**Proof.** Suppose no power length greater than $g$ occurs. Girth is
not itself a power. At most one path has power length below $q$ since
two different ones would contain a cycle of length at most $q<g$.
Two length-$q$ paths differing at both ends are impossible. If they
have disjoint interiors they give a dyadic $2q$-cycle. At a common
interior vertex their two prefixes contain a cycle and so do their
two suffixes, forcing $2q\ge2g$. This is the
[two-girth argument](../../../Erdos64/PathFan.lean). The table
argument in Theorem 1 now puts all length-$q$ turns on a single row
or column.

Therefore the two paths from Theorem 1 have lengths $p\le q/2$
and $q$. Their interiors are disjoint by the same prefix and suffix
argument since $p+q<2g$. Consequently $p+q\ge g$. A second path of
length at most $p$ would make a cycle of length at most $2p<g$.
This proves all three claims with $d=p$.

## Vertices lacking long paths are sparse

For a fixed $r$, let $V_*$ consist of the vertices at distance at
least two in R, or at least three in C. Write $A\subseteq V_*$
for the vertices with **no** dyadic path longer than $g$ from $r$,
and $L=V_*\setminus A$.

* Unless $g=q+1$, the set $A$ is independent.
* Even for $g=q+1$, in R the graph on $A$ has maximum degree one.
  In C it is a disjoint union of paths, each on at most $q$ vertices.
* In C one has $|L|\ge |V_*|/3$, improving to $|L|\ge |V_*|/2$
  if $g\ne q+1$. This holds separately at **every** choice of $r$.

Indeed the distances of members of $A$ are even by the distance
restriction. Two adjacent members must have equal distance $d$.
Their two shortest paths form a tree with $r$ since every prefix is
itself a unique shortest path. So their edge closes a cycle of length
at most $2d+1\le q+1$. Necessarily $g=q+1$, $d=q/2$, and the paths
share only $r$. Label each member of $A$ by the first step of its
unique shortest path. Adjacent members have distinct labels. Also
any two neighbors of one member, all three in $A$, must have distinct
labels. Otherwise the two neighbors have a connecting path of length
at most $2(d-1)$ in their shortest-path tree. It avoids the middle
vertex because all three are at distance $d$. Closing through it gives
a cycle of length at most $2d<g$. Hence each closed neighborhood
in $A$ uses different labels. There are only two labels in R and
three in C. Along any simple path in $A$ with at least three
vertices in C the labels therefore repeat with period three.

In C suppose such a path had $q+1=2d+1$ vertices, taking a subpath
if necessary. Its endpoints have different labels since $3$ does
not divide $q$. Start at $r$, take a shortest path to either endpoint,
then follow the path in $A$ to its middle vertex. The resulting paths
are simple since the internal vertices of each shortest path have
distance less than $d$ while the whole subpath has distance $d$.
Both lengths are $2d=q$. The paths differ at both their first and
last steps, contradicting the turn restriction for length $q$ at the
middle vertex. This also excludes cycles in $A$, since any such cycle
would have at least $g=q+1$ vertices. Together with the degree bound
this proves the assertion about components.

In C each member of $A$ is at distance at least four. Its predecessor
on its shortest path is in $L$ since its distance is odd and at least
three. This predecessor has at most two neighbors farther from $r$.
Thus $|A|\le2|L|$. If $A$ is independent, every edge from $A$ goes
to $L$, so cubicity gives $3|A|\le3|L|$. This proves the counts.

## Restrictions on common internal vertices

Suppose $\operatorname{dist}_B(r,z)\ge3$ and let $Q$ be the graph
obtained by the identification in Theorem 1. For any set $U$ of
internal vertices hitting all dyadic $r,z$ paths, the graph $Q-U$
is nonempty (it retains $h$), smaller than $B$ and dyadic-free.
Consequently
$$
 \sum_{v\notin U}
 \max\{0, |N_Q(v)\cap U|-(d_Q(v)-3)\}\ge 2.
$$
The sum is exactly its deficit. If $Q-U$ is bipartite and has at
least two vertices the lower bound is **four** by the
[bipartite deficit argument](../../boundary006/rooted/README.md).
That argument needs only a smaller dyadic-free graph. For completeness,
a forest on $s\ge2$ vertices has deficit at least $s+2$. Otherwise
peel leaves and isolates. A cycle survives and deficit does not
increase. With deficit two or three, join two degree-two vertices
in the same part, if possible. This leaves deficit at most one and
creates only odd cycles. With only two terminals in opposite parts,
identify them and drop a possible loop. They have no common neighbor
and any new cycle would open to an odd path. These smaller graphs
contradict minimality.

Thus a compulsory internal vertex $v$ must have at least two cubic
neighbors outside $\{r,z\}$. If $v$ is cubic itself, some odd cycle
in $B-v$ or some odd $r,z$ path in $B-v$ is compulsory, by opening
an odd cycle of $Q-v$. More generally, any such common vertex forces
a dyadic $r,z$ path longer than $g$, since otherwise the two paths
in the distance argument are internally disjoint. If $v$ has a
cubic neighbor $w$ outside $\{r,z\}$ with $vw$ common to every
dyadic $r,z$ path, the same odd-cycle alternative holds after deleting
$w$ as well, with the two deletions tested separately.

## Moving arms at a high vertex in R

The next test uses edge minimality at **equal order**. Let
$d_B(z)=m\ge5$ and $\operatorname{dist}_B(r,z)\ge3$. A mark
$(a,w)$ denotes a dyadic path from $r$ beginning $ra$ and ending $wz$.
There are two rows and $m$ columns. Two kinds of additional objects
will be useful.

* A simple $r,z$ path and a simple cycle through $z$ meeting only at
  $z$, with dyadic **sum** of lengths.
* Two simple cycles intersecting exactly at $z$, both avoiding $r$,
  with dyadic **sum** of lengths.

The totals in these objects are not being counted as simple cycles
in $B$. The incidence restrictions below explain their relevance.

**Theorem 2.** Choose any nonempty subset $S\subset N_B(z)$ of
size at most $m-3$. Move its arms $zw$ to $rw$ for $w\in S$.
Choose one edge $e$ to drop as follows.

* If $|S|\ge2$, one may drop either original edge at $r$.
* If $|S|\le m-4$, one may drop any retained edge at $z$.

At least one of the following must exist in $B$, avoiding $e$.

1. A mark using a column of $S$, witnessed by a path avoiding $e$.
2. A path and cycle of the first kind above. The path ends at $z$
   through a retained arm. The cycle uses one moved and one retained
   arm at $z$.
3. Two cycles of the second kind. Each uses one moved and one
   retained arm at $z$.

**Proof.** Moving the arms creates no duplicate edge, and makes
the degrees of $r,z$ equal to $2+|S|$ and $m-|S|$ respectively.
Both are at least three. In each allowed deletion the endpoint at
$r$ or $z$ has degree at least four before deletion, so the deficit
afterward is at most one. This graph has the order of $B$ and one
edge fewer. A forced dyadic cycle must use one or two moved arms.

If it uses just one moved arm $rw$, deleting that edge gives a simple
$r,w$ path of original edges. If this path avoids $z$ append $wz$,
giving outcome 1. If it visits $z$, stop the path there and close
the remaining segment from $z$ to $w$ by $wz$. This gives outcome 2.
The closing edge was absent from the modified graph, so the cycle
has at least three edges.

If it uses two moved arms $rw,rv$, deleting $r$ from the cycle gives
a simple $w,v$ path of original edges avoiding $r$. If it avoided
$z$ too, closing by $wz,zv$ would give a dyadic simple cycle in $B$.
Thus $z$ occurs internally. Close the two segments separately at $z$
with the moved arms restored. Neither closing edge was available on
the path. The resulting cycles meet exactly at $z$, giving outcome 3.
Every construction preserves the total length and avoids $e$.

### Local consequences

* If a column $w$ has no mark, **every** retained arm $zu$ with
  $u\ne w$ can be avoided by an object of the first kind using $zw$
  on its cycle. Take $S=\{w\}$ and $e=zu$. The third outcome needs
  two moved arms.
* If a row $a$ misses two columns $w,v$, take $S=\{w,v\}$ and
  delete the other original edge at $r$. One of the two kinds of
  objects must exist. In the first kind the path starts with $ra$.
  In the second kind the two cycles use $zw$ and $zv$ separately.
* In the absence of both kinds, **all columns** are marked and
  **each row misses at most one column**. In particular each row
  contains at least four marks. Then there must be a dyadic $r,z$
  path of length greater than $g$. Otherwise the length-$q$ marks
  would share a row or a column, with just one short path available
  outside that set. This cannot fill four columns in each row.

These are restrictions on the same graph, with no choice of common
exponent across tests. In particular Theorem 1 excludes a common
high-degree edge even in the presence of both kinds of objects.
Neither theorem rules out a shared internal cubic edge, or guarantees
that two paths of the same power can be made internally disjoint.
Those are genuine gaps in this approach to a dyadic simple cycle.
