# Shortest-cycle incidence bounds without a degree ceiling

These are written results for finite simple graphs, without a
partition or an order bound. A turn is a pair of distinct edges
at a vertex. Coverage of a turn or edge means containment in a
shortest cycle. Let $U$ count uncovered turns and $I$ uncovered
edges. Write $n=|V|$ and $e=|E|$.

**Theorem 1.** Suppose the minimum degree is at least three, the
girth is $g=P+1$ for a power of two $P\ge8$, and there is no
simple cycle of length $2P$. Write $g-3=3q+r$, $0\le r<3$,
and set $c=(3-r/2)2^{-q}$. Then
$$
                         (4-c)U\ \ge\ 2e .
$$
For example, $13U\ge 8e$ at girth nine and $31U\ge16e$ at
girth seventeen. This extends the
[cubic missing-turn estimate](../../boundary022/general/README.md)
and uses an integer refinement when $3$ does not divide $g$.

**Theorem 2.** In any graph of girth five with no simple
eight-cycle, the graph of covered turns at **each** vertex is
a forest. Its subgraph on vertices of degree at least two in that
turn graph has components of diameter at most three. In particular
a vertex of degree $d\ge1$ misses at least $(d-1)(d-2)/2$
turns. The edge vectors of the pentagons are linearly independent
over every field.

If the minimum degree is at least two, let $R$ count vertices of
degree two, and let $J$ count edges with both endpoints of degree
at least four. Then
$$
                        22 I+9J+11 R\ \ge\ 4n .
$$
The coefficient 22 is sharp even when $J=R=0$. In particular
if $J=0$, $R\le1$ and all edges are covered at girth five, an
eight-cycle is forced.

The [shared-vertex theorem](SHARED.md) also forces a dyadic cycle
when every edge is on exactly one pentagon and minimum degree is
at least three. It uses no girth hypothesis.

The [incidence forest argument](FOREST.md) improves the last
bound to $36I+18R\ge7n+47Z$ in dyadic-free graphs with $J=0$,
where $Z$ counts cubic vertices on no pentagon. The [link theorem](LINKS.md)
also allows the specified overlapping theta blocks to be joined
by both common vertices and external edges.

## Branching and common paths

For a vertex $v$, let $T_v$ have its incident edges as vertices
and the covered turns as edges. Call an incidence branching if
it has degree at least two in $T_v$, and forced if it has degree
one. Both notions can be taken relative to any subfamily of
the shortest cycles.

By the [forced-continuation argument](../../boundary022/general/README.md#proof),
if $g=P+1$ and length $2P$ is absent, an edge branching at
one end is forced at the other. Indeed the alternate paths
through the shortest cycles between the ends have length $P$.
Two differing at both ends would either form a $2P$-cycle, or
their unequal prefixes and unequal suffixes at a shared interior
vertex would give two length sums each at least $g$, totaling
$2P<2g$. Pairwise agreement in some coordinate forces a common
coordinate for the whole family. Also two distinct shortest
cycles share no path longer than $\lfloor g/2\rfloor$, since
their remaining paths together contain a cycle.

## Proof of Theorem 1

At each vertex write $d$ for its degree, $b,f$ for the numbers
of branching and forced incidences, and $u$ for its missing-turn
count. Define
$$
 t=\begin{cases}
 d-u & b=d\text{ and } d-u\ge3,\\
 0 & \text{otherwise},
 \end{cases}
\qquad
 a=\begin{cases}
 0 & d=3\text{ and }u=1,\\
 f/2 & \text{otherwise}.
 \end{cases}
$$
At every vertex with $t>0$ choose a clique of $t$ vertices
in $T_v$. Deleting one endpoint of every missing edge leaves at
least that many pairwise adjacent incidences.

Direct each branching edge from its branching end. Starting with
each chosen clique incidence, follow that edge. On arriving at a
cubic vertex with two covered turns continue along its one outgoing
edge. Indeed one arrives through a forced incidence and the turn
graph there is a path on three vertices. Stop at any other vertex.
The walks are finite. Two different shortest cycles through the
initial edge differing at the starting turn continue together,
and even at a stop the arrival forces one further common edge.
Thus the length $l$ to the stop satisfies
$l+1\le\lfloor g/2\rfloor$.

Send mass $2^{-l}$ to the stop. The total received there is at
most $a$. Each of its at most $f$ incoming edges receives at most
$1/2$. Indeed tracing paths back through a continuing cubic vertex
offers only two incoming edges, with the weight halved at each
additional step. The starting vertices have all incidences branching
and cannot be interior vertices of these paths. This argument also
works on the finite unfolded tree of reverse paths if a vertex occurs
in different branches.

For any three of the chosen exits at one starting vertex choose
a shortest cycle for each pair. Each of the three pairs of cycles
shares at least $l_i+1$ edges along its corresponding exit.
No other vertex belongs to all three cycles. Otherwise its shortest
arcs back to the starting vertex, of length at most $\lfloor g/2\rfloor$,
would be identical by odd girth, despite the absence of a common
initial edge. The symmetric difference of the three cycles has even
degrees and odd size, hence contains a cycle. Consequently
$$
             g\le3g-2\sum_{i=1}^3(l_i+1),
             \qquad l_1+l_2+l_3\le g-3.
$$
For these integer lengths the sum of $2^{-l_i}$ is at least $c$.
It is minimized at the largest allowed total with the three lengths
differing by at most one, by moving a unit from a longer to a
shorter length. Averaging over triples gives mass at least $ct/3$
sent at the vertex. Hence
$$
                 3\sum_v a_v\ge c\sum_v t_v,
                 \qquad \sum_v(f_v-b_v)\ge0 .
$$
The second inequality counts the ends of the directed edges.

It remains to prove the local inequality
$$
          (4-c)u\ \ge\ d+(1-c)(f-b)+3a-ct.                \tag{1}
$$
For $d=3$ use the four possibilities in the following table,
noting $0<c\le3/4$.

| $u$ | $b$ | $f$ | $a$ | $t$ |
|---|---|---|---|---|
| 0 | 3 | 0 | 0 | 3 |
| 1 | 1 | 2 | 0 | 0 |
| 2 | 0 | 2 | 1 | 0 |
| 3 | 0 | 0 | 0 | 0 |

For $d\ge4$ and $b=d$ one needs only $(4-c)u\ge c(d-t)$.
If $t>0$ then $d-t=u$. Otherwise $d\le u+2\le3u$.

In the remaining cases $u\ge f$ and $3u\ge d+3f/2$.
Indeed for $b=0$ at most $d/2$ turns are covered, giving
$u\ge d(d-2)/2$. For $0<b<d$ put $j=d-b$. At most
$\binom b2+f$ turns are covered, so
$$
             u\ge j(2d-j-3)/2,\qquad 1\le j\le d-1 .
$$
This is at least $j\ge f$. For the other inequality the
concave expression $3j(2d-j-3)/2-d-3j/2$ is nonnegative
at both endpoints for $d\ge4$. These bounds prove (1).
Summing (1) and applying the two mass inequalities gives the result.

## Pentagon turns

Now suppose $g=5$ and length eight is absent. Any edge shared
by two or more pentagons belongs to a unique two-edge path
shared by exactly the same pentagons. Indeed one endpoint forces
the other edge of the path. At its far end that second edge must
branch, since a common third edge is impossible. It follows that
the middle vertex forces both edges to each other. In particular
the two incidences there are an isolated pair in its turn graph,
and the outer two incidences at the ends of the path both branch.
Call the path a shared pair. Distinct such paths have disjoint
edge sets.

The next step extends the [single-hub spoke argument](../../boundary010/shell/HUB.md)
to the branching incidences at an arbitrary vertex, without
requiring the other vertices to be cubic. At any vertex $v$,
each branching edge $vx$ thus determines a
fixed continuation $xx'$ in all pentagons containing $vx$.
The vertices $x'$ have distance two from $v$ and are all distinct
by girth. Two branching incidences adjacent in $T_v$ give adjacent
vertices $x'$ by their pentagon. There cannot be a simple path of
four edges among those branching incidences. Its image would close
through $v$ via the two end paths of length two, giving a simple
eight-cycle. Cycles of length three or four are impossible by
girth. This proves the forest and diameter assertions, since
the remaining incidences have degree zero or one in $T_v$.

This proof works in any nonempty subfamily of pentagons. Such a
subfamily always has an edge used by just one member. Indeed if
there is any shared pair, take an outer end of that pair and a
leaf in the component of its branching incidence in the turn
forest. Its neighbor branches, so the leaf edge cannot itself
be shared. A shared edge at a forced incidence would have to
belong to an isolated pair there. If there is no shared pair
all edges in the union are private. Thus any purported nontrivial
linear dependence among the pentagon vectors has an edge
coordinate with just one nonzero summand, by using the subfamily
of its nonzero coefficients.

## Charging the fully covered cubic vertices

Assume now minimum degree two. Call vertices of degree at least
four high and the others low. Let $M,A,Z$ count cubic vertices
with respectively all, two, or none of their incident edges
covered. One covered edge alone is impossible. At an $M$ vertex
the turn forest is a three-vertex path. Its middle incidence
branches, and its two others are private edges, each used by
just one pentagon. Indeed they are forced but not in isolated
pairs. Thus each $M$ vertex is the end of exactly one shared
pair. That pair is on exactly two pentagons, one using each
private edge there.

We prove
$$
                        M\le A+R+J .                        \tag{2}
$$
Assign one distinct object on the right to each $M$ vertex.
Each assignment to a low vertex will also identify a distinct
covered edge with two low endpoints.

* If the other end of the shared pair is high, use the middle
  vertex when low, recording its edge to the $M$ end. The middle
  vertex has an isolated pair, so if cubic it is counted by $A$.
  If high, use its edge to the other high end as the object in
  $J$.
* Otherwise the other end also branches and is cubic, hence
  counted by $M$. Allocate the two pentagons on this pair to
  its ends, one each. On either pentagon the complementary
  three-edge path has private edges at both ends. Its middle
  edge must also be private, since any shared edge belongs to
  a shared pair on that same pentagon. If an internal vertex
  of the path is low use it as the object and record its edge
  to the adjacent $M$ end. If cubic, the two private edges
  paired there exclude any other covered turn, so it is in
  $A$. If both internal vertices are high use the private
  middle edge as the object in $J$.

For the first rule a low middle vertex admits only one shared pair,
and a shared high-high edge also belongs to a unique such pair.
For the second rule a low object has its only covered turn on that
one pentagon, and a private high-high edge likewise specifies the
pentagon. This pentagon contains only one shared pair, so there is
no duplication. The two rules use shared and private incidences
respectively, ensuring the stated distinctness across the rules
as well.

Let $L$ be the number of edges with two low ends. The recorded
edges give at least $M-J$ covered such edges. Among the $I$
uncovered edges there are at least $A+3Z$ low incidences, hence
at least $A+3Z-I$ edges with two low ends. Thus
$$
             L\ge M-J+A+3Z-I,\qquad A+3Z\le2I .
$$
The degree sum at high vertices is $3(M+A+Z)+2R-2L+2J$,
at least four times their number. Consequently
$$
\begin{aligned}
 4n &\le 7(M+A+Z)+6R-2L+2J\\
    &\le 5M+5A+Z+6R+4J+2I\\
    &\le 10A+Z+11R+9J+2I\\
    &\le 22I+11R+9J .
\end{aligned}
$$
This proves Theorem 2.

## Sharpness and the remaining constraint on a minimum

Choose a finite simple five-regular graph of girth greater than
$T\ge8$ with a proper coloring of its edges by five colors.
One elementary construction uses all words of length at most
$T$ on five letters with no equal consecutive letters, including
the empty word. For each letter use the involution appending that
letter or cancelling it if last, fixing a word when appending
would exceed the cutoff. Take the finite permutation group generated
by these five involutions and join each element to its product by
each generator, using that letter as the color. Every nonempty
reduced word of length at most $T$ moves the empty word, excluding
loops, parallel edges and all cycles through length $T$.

At each of the $N$ vertices put a copy of the graph consisting
of three internally disjoint paths
$$
          x,h_0,y;\qquad x,a,h_1,y;\qquad x,h_2,b,y .
$$
Along the first three colors identify corresponding vertices
$h_0,h_1,h_2$ respectively. Along the other two add the edge
between corresponding vertices $a$ or $b$, respectively.
Only vertices of the first three kinds are identified, each
in a pair. The result is simple, has degrees three and four
and has no high-high edge.

A simple cycle not contained in one copy must switch copies
along a closed trail in the colored graph. A switch uses the
shared vertex or the added edge, and cannot repeat. Consecutive
switches require passage between distinct sites of a copy,
so the original cycle is at least as long as the trail. Thus
through length $T$ the only cycles are the two pentagons and
the hexagon within each copy. Exactly the added edges are
uncovered. We have $n=11N/2$ and $I=N$, giving equality in
the bound. This construction makes no claim about the absence
of dyadic cycles beyond $T$.

In a [one-deficit minimum](../../../docs/TERMINAL_SELECTION.md),
$J=0$ by edge minimality and $R\le1$. At girth five at least
$\lceil(4n-11)/22\rceil$ edges therefore need an odd cycle
of length $Q+1$ for a power $Q\ge8$. Indeed contraction of
any uncovered edge preserves simplicity by girth and does not
increase the deficit. A forced dyadic cycle in the smaller
graph must switch representatives at the contracted vertex.
Expanding it gives the asserted simple cycle through the edge,
and a pentagon is unavailable there. These are simultaneous
requirements on the same graph. No compatibility of those
long cycles is asserted.
