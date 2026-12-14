# A four-piece reduction without a degree ceiling

Let $P$ contain $4,8,16,32$ and any other desired powers of
two of exponent at least two. Write
$$
             D(G)=\sum_{a\in V(G)}(3-\deg_G(a))_+ .
$$
Use the [four pieces](../../boundary045/branching/FOUR.md)
of orders $1,3,7,15$ with exactly the incidence assignments
specified there. The order-one piece is a singleton, with
three available incidences. A larger piece has three distinct
ports of degree two and all remaining vertices of degree three.
Its **distinguished** incidence, when the order is 7 or 15,
is the port on the singleton of its outermost cyclic join.

**Theorem.** Suppose a nonempty finite simple graph has
$D\le2$ and no simple cycle with length in $P$. Then it
contains a subgraph $F$ of the following form.

* Take a finite simple 3-connected graph $Q\ne K_4$ in which
  every three-edge cut isolates one vertex. Designate a
  degree-three root $v$ with three degree-three neighbors.
  Vertices of degree greater than three are independent.
* In $Q-v$ replace each cubic site (degree in $Q$) by one
  of the four pieces. Assign its three incidences bijectively
  to the old edges. Leave every higher-degree vertex as
  a single ordinary vertex. Retain one edge for each edge
  of $Q-v$ and leave the incidences facing $v$ unused.
* Each core cycle avoiding $v$ misses $P$ over the **entire**
  interval of its lift lengths given below. This holds for
  every such cycle in the same placement.
* Every nonempty $S\subseteq V(Q)-\{v\}$ satisfies
  $D(Q[S])\ge3$. For a proper subset of $V(Q)-\{v\}$
  equality implies that the entire expansion of $S$ in
  $F$ is itself one of the four pieces. Thus even its
  expanded order is at most 15.

If the original graph is planar and its deficient vertices
lie on one face, $Q$ may be taken planar. In particular this
applies without a face condition for planar graphs of
minimum degree at least three.

The last restriction concerns **vertex subsets**, including
ones bounded by both vertices and edges. We derive some
consequences below. The proof extends the cubic reduction and
uses the [deficit restoration argument](../../boundary045/planar/TRIANGLE_FREE.md)
without requiring triangle-freeness.

## Creating three ports

Choose a nonempty subgraph $H$ of minimum order and then
minimum size subject to $D(H)\le2$. For the planar assertion
work in the given embedding and require all deficiencies to
be on one face. The order is at least four by simplicity.
There are no isolated vertices. Deleting a leaf saves two
units and costs at most one, preserving the face condition.
Deleting the unique degree-two vertex if $D(H)=1$ costs at
most two and saves one, exposing both neighbors to the face.
If $D(H)=0$, deleting any edge costs at most two and puts
all deficiencies on the exposed face. Thus $H$ has exactly
two degree-two vertices $x,y$. They are nonadjacent, since
otherwise deleting them together would save two and cost at
most two. Also an edge joining vertices of degree greater
than three could be removed without changing any deficit.

Every nonempty proper vertex subset of $H$ induces a graph
of deficit at least three. Only the planar assertion needs
an explanation. Draw $xy$ in the common face to form $J$.
Suppose a proper induced subgraph has deficit at most two.
If both terminals belong to it they exhaust the deficit,
and are cofacial. Otherwise restore all components of the
complement in $H$ containing neither terminal. This does
not increase deficit, as each restored vertex regains its
full degree and was not a terminal. The remaining complement
in $J$ is nonempty and connected via the missing terminal
or terminals. All deficient vertices have an edge in $J$
to that complement. Hence they are on a common face, using
the complement and the open portions of those edges. This
again contradicts minimality.

Consequently $F_0=H-x$ has deficit exactly three. Its ports
are $y$ and the two neighbors of $x$, all of degree two.
In the planar case they are cofacial by the drawing of $J$.
Every nonempty subgraph of $F_0$ has deficit at least three.
Moreover $F_0$ is not a four-piece graph (meaning one
individual piece of the list). Indeed its order excludes
the singleton, and in each other possibility a passage
between the two neighbors of $x$ using all vertices exists
by the [passage table](../../boundary045/branching/FOUR.md#the-complete-calculation-at-a-tetrahedron).
Closing through $x$ gives length 4, 8 or 16 in $H$.

## Minimality outside the four pieces

Choose a subgraph $F$ of $F_0$ of least order with deficit
three that is not an individual piece. In the planar case
still require cofacial deficiencies. Every nonempty
subgraph of $F$ has deficit at least three. There is no
isolated vertex or leaf, since deleting one would reduce
the deficit below three, and the singleton was excluded.
Hence $F$ has three distinct degree-two ports, all other
degrees at least three. Its vertices of degree greater than
three are independent, as they were in $H$.

We claim that for every nonempty proper subset $A$ of
$V(F)$,
$$
              D(F[A])=3\quad\Longrightarrow\quad
              F[A]\text{ is an individual piece}.             \tag{1}
$$
This is immediate without planarity. For the planar case
first note a fact about any of the four pieces. In
the ternary tree of its cyclic joins, a node means
the entire piece at that node, including all its
descendants. Every
nonempty induced subgraph has deficit at least three, and
equality makes it precisely a node. Prove this by
induction on the cyclic joins. For a singleton it is
immediate. If a subset meets just one child use induction.
If it meets two, the one possible linking edge saves at
most two from a total of at least six. If it meets three,
the three links save at most six from at least nine. Equality
needs all three links and equality in each child. Each
restricted child is therefore a node containing the ends
of both links at that child. At a nonsingleton child
these are two distinct ports. No proper node within it
contains two such ports, since its three ports come
one from each of its immediate constituents. Thus all
children must be present in full, proving the fact.

If $A$ contains all three ports, they exhaust its deficit,
and the face condition holds. Otherwise restore components
of $F-A$ containing no port, as before. The new set
$A'$ is still proper and still has deficit three. Its
complement with a center joined to all three ports is
connected. This center and its three edges can be drawn in
the common face, by taking a tree there to the three ports
and using its branch point. Thus $F[A']$ has cofacial
deficiencies and must be an individual piece by minimality.
Apply the preceding fact to $A$ in that piece, proving (1).

## Completion and contraction

Let $R$ be $F$ with a new root $v$ adjacent to all three
ports. Then $R$ is 3-connected. Indeed $F$ is connected
because each component would need deficit at least three.
At a cut vertex $z$ of $F$, take any component of $F-z$.
Keep the component alone when it sends one edge to $z$,
and otherwise include $z$. The resulting deficit is at
most one plus the number of ports in the component. Thus
each component would need at least two ports, impossible.
This covers deletions involving $v$. If deleting at most
two other vertices disconnects $R$, take a component away
from $v$. It has no port. Restore each deleted vertex with
at least two neighbors in the component. Each omitted
vertex costs at most one missing incidence, and each
restored one costs at most one unit at itself. This gives
a nonempty subgraph of $F$ of deficit at most two.

In any simple 3-connected graph every nontrivial cut of
three edges has distinct ends on each shore. Indeed a shore
of order two would have at least four outgoing edges. If
the ends in a larger shore repeat, deleting at most two
vertices would separate the remainder of the shore. Both
shores are connected by the lower edge connectivity bound.
Contract the shore away from $v$, discarding loops.
The result is simple and 3-connected. If the contracted
vertex survives, project paths after the other deletions.
If it is deleted along with at most one vertex $w$, any
disconnection of the remaining shore would give some
component with at most one edge to the contracted shore
before contraction. Deleting $w$ if present and the remote
end of that edge if present separates it in the original
graph, impossible. The contracted graph still has at least
four vertices.

Repeat until only trivial cuts of three edges remain,
obtaining $Q$. At each step the shore being contracted
expands back to a nonempty proper subset of $V(F)$ with
three outgoing edges in $R$. Its induced graph therefore
has deficit at most three and hence exactly three. By (1)
it is one of the four pieces. Each of its three ports must
receive an outgoing edge by minimum degree in $R$. Thus the
contraction really does leave the specified piece behind
at a cubic site. Vertices never contracted retain their
degrees. Planarity is preserved, $v$ stays cubic, and
its neighbors stay cubic as each contracted neighbor has
degree three. The higher-degree vertices are still
independent. If $Q=K_4$, $F$ is the cyclic join of the
three pieces at its nonroot vertices. By the same join
calculation it too would be an individual piece, impossible.

Finally, the deficit of any subset of $Q-v$ agrees exactly
with that of its physical expansion in $F$. At a single
ordinary vertex the incident edges present are unchanged.
At a larger piece the internal edges leave precisely three
ports of deficit one, filled separately by the retained
edges. This proves the subset assertions by (1).

## Mixed boundaries in the primitive graph

Take a nonempty vertex set $X$ of $Q-v$. Suppose a set
$T$ of vertices disjoint from $X$ and from $v$, and $e$
additional edges, account for all edges leaving $X$.
More precisely, exactly $e$ edges from $X$ end outside
$X\cup T$. Assume
$$
                        |T|+e\le3 .
$$
Include with $X$ the set $T'$ of vertices of $T$ having
at least two neighbors in $X$, to form $S=X\cup T'$.
Assume $S$ is a proper subset of $V(Q)-\{v\}$.

Then $|T|+e=3$, and each member of $T-T'$ sees exactly
one vertex of $X$. Each member of $T'$ sees exactly two,
and $T'$ is independent. Indeed
$$
                 3\le D(Q[S])\le e+|T-T'|+|T'|\le3 .
$$
Here each lost incidence from $X$ costs at most one
deficit and a restored vertex costs at most one. Equality
requires every charge to be tight. The expansion of $S$
is an individual piece. In particular every vertex in
$X$ is cubic in $Q$: if a higher-degree vertex loses
an incidence it does not pay the full charge, and if it
loses none the expanded piece has degree at least four.

If $|X|\ge2$, **some member of $T'$ must have degree
greater than three**. Otherwise $S$ has just three
outgoing edges, as all its vertices are cubic and its
deficit is three. Its complement contains $v$ and at
least one other vertex, contradicting primitivity.
In particular with only
cubic separating vertices such a mixed boundary cannot
enclose a nonsingleton. If the root is one of three
separating vertices, its edges to $X$ must be counted
among the $e$ edges for this test.

In fact **$|X|\le5$**. To see this, let $k$ count the
high vertices of $Q$ in $S$. They are among $T'$,
hence have degree two in $Q[S]$. Thus they are outer
ports of the expanded piece on $S$. Each site in $S$
is a node of this piece by the preceding ternary tree
argument. Any node made up of at least two sites must
contain a high vertex. Otherwise it would have only
cubic sites, so its three spare incidences give an
actual nontrivial three-edge cut of $Q$.

For an expanded piece of order three this already gives
$|S|\le3$. For order seven the only children possibly
occupying multiple sites are two triangles. Each such
child needs its own high vertex. For order fifteen the
only two candidate children are pieces of order seven.
The only outer port in each is its singleton, because
the two triangle ports link into the join. Consequently
neither triangle within it can occupy multiple sites,
since neither contains a high vertex. Thus in all cases
each multisite child uses just three sites, and
$$
            |S|\le 3+2\min(k,2),\qquad
            |X|\le 3+2\min(k,2)-k\le5.
$$
For a single separating vertex and two crossing edges
this gives $|X|\le4$.

## Lifts and signed cost

The following table gives the exact available intervals
of vertex counts on a simple passage using any given pair
of incidences in a piece. The singleton convention applies
also at every higher-degree vertex for every turn.

| Site | Distinguished incidence missed | Distinguished incidence used |
| --- | --- | --- |
| Ordinary vertex | $[1,1]$ | $[1,1]$ |
| Triangle | $[2,3]$ | $[2,3]$ |
| 7 | $[4,7]$ | $[3,7]$ |
| 15 | $[6,15]$ | $[4,15]$ |

See the [direct and indirect routes](../../boundary045/branching/FOUR.md#the-complete-calculation-at-a-tetrahedron).
Along any simple cycle of $Q-v$, passages occur in
disjoint sites. Matching the chosen ends by the core edges
gives a simple cycle in $F$. Every integer from the sum
$a$ of the lower endpoints through the sum $b$ of the
upper endpoints is attainable, and hence $[a,b]$ misses
$P$. This proves the reduction.

For the rest take $P$ to consist of all powers of two at
least four. Give each edge of $Q-v$ initial cost one.
Subtract two for each end at a 7 using its distinguished
incidence, two for each end at a 15 and a further four
for each 15 using its distinguished incidence. Let $c(e)$
denote the result. The total cost on a cycle is exactly
$$
                     2a-b\ge3 .
$$
Indeed each vertex contributes one before subtractions.
The table then gives the identity term by term. The first
power of two at least $a\ge3$ is at most $2a-2$.
Since it is missed, $b\le2a-3$.

For every connected bridgeless subgraph $Z$ of $Q-v$
with cycle rank $j=|E(Z)|-|V(Z)|+1$,
$$
               \sum_{e\in E(Z)}c(e)\ \ge\ 6(1-2^{-j}).
$$
Indeed a uniform even edge set is nonempty with probability
$1-2^{-j}$ and includes each edge with probability $1/2$,
by the cycle space argument in the
[cubic reduction](../../boundary045/branching/FOUR.md#a-necessary-inequality-on-every-bridgeless-subgraph).
Even at high degrees a nonempty even edge set decomposes
into edge-disjoint simple cycles. They need not be
vertex-disjoint because this argument only sums costs.

In particular let $n=|V(Q-v)|$ and let $h$ be the sum
of the excesses over degree three in $Q$. Write $r,w$
for the counts of 7 and 15 sites, $r_0,w_0$ for those
whose distinguished incidence faces $v$, and $w_1$ for
15 sites adjacent to $v$. Since $Q-v$ is 2-connected,
if $n+h\ge7$ then its rank $(n+h-1)/2$ is at least
three and integrality gives
$$
     2(r-r_0)+10w-2w_1-4w_0+6\ \le\ (3n-3+h)/2 .
$$

## Scope of the reduction

The [rooted counterexample](../obstruction/README.md#what-failed)
shows that the degree and subset restrictions alone cannot
force a cycle avoiding the root. The [seven-region version](../obstruction/README.md)
absorbs that example and retains a large primitive core.
The four-piece construction here is still useful for
[planar mixed cuts](NINE.md) and the [signed cost bound](../core/IRREGULAR.md).
The position of a general interval between consecutive
powers remains an obstruction.
