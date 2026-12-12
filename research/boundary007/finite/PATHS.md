# Forced paths at small bipartite sides

Write $N$ for any even bound certified in this directory. We use the
following finite implication.

> Every bipartite simple graph of maximum degree at most three, order
> from 2 to $N$ and deficit $D=3n-2m\le3$ contains a simple cycle of
> length 4, 8 or 16.

All statements below are consequences of this implication. They do not
require minimality of the graph or a published finite census. The
modifications used to prove them retain bipartiteness. All path lengths
are edge counts. The power $P\in\{4,8,16\}$ can change from one
witness to another.

## The four-terminal tests

Let $H$ be a simple bipartite graph of order at most $N$ whose degrees
are three except for four vertices of degree two, called terminals.
Assume no C4, C8 or C16. Then the terminals are split two against two,
by equality of the degree sums modulo three.

**Opposite parts.** For any two nonadjacent terminals $a,b$ in opposite
parts and either choice of a different terminal $c$, there is a simple
$a,b$ path of length $P-1$ avoiding $c$. Indeed delete $c$ and then add
$ab$. This is bipartite and subcubic even when $c$ was adjacent to one
of the ends. Its deficit is $4-3+4-2=3$. Its forced simple cycle must use
$ab$. Deleting that edge gives the path, in the original graph and
avoiding $c$. Without the avoidance condition, adding $ab$ alone proves
the $P-1$ conclusion even with **five** terminals.

**Same part, shorter paths.** If $a,b$ are terminals in the same part
and $|V(H)|\le N-1$, there is a simple $a,b$ path of length $P-2$.
Connect them by two new edges through a fresh vertex of the opposite
part. The deficit becomes $4+3-4=3$. A short cycle must use both edges
because the new vertex has degree two. Thus in the absence of a common
neighbor, one of lengths 6 and 14 is compulsory.

**Same part, powers of two.** For same-part terminals $a,b$ there is a
simple $a,b$ path of length $P$. The following stronger conditions hold.

* With no common neighbor, either choice of a first edge can be
  prescribed. The same holds for a last edge.
* With a common neighbor, every such power-length path avoids it.

For the first assertion, remove an arbitrary one of the four incident
edges and identify $a,b$. No parallel edges occur, and the new vertex
has degree three. The deficit is $4-3+2=3$. A short cycle must pass
through that vertex using attachments from both original endpoints,
since otherwise it would already be a short cycle of $H$. Open the
cycle there to obtain a simple path avoiding the removed edge.
Omit the unwanted first or last edge to prescribe the other one.

For the second assertion there is just one common neighbor $z$, since
two would give a C4. Identify the terminals and simplify, losing one
edge. This has the same order and size as in the preceding argument.
Pick either preimage of a traversed merged edge when needed. The same
opening proof applies. Now a simple power-length path through $z$
would use at least one of $az,bz$ since $z$ has degree at most three.
It cannot use both since its length is greater than two. Replacing
the used terminal edge by the other one would close the remaining
path to a simple cycle of precisely that power length. This proves
avoidance.

These arguments also show that each terminal pair is connected. In
particular for either same-part pair the distance is at most 14 when
$|V(H)|\le N-1$, and for every opposite-part pair it is at most 15.

## A conflict involving distinct terminal turns

In the no-common-neighbor case form a two-by-two table indexed by the
first and last incident edges at $a,b$. Mark an entry if some simple
power-length path realizes it. No row or column is empty by the preceding
test. Hence there are two marked entries in distinct rows and columns.
If a marked entry has its diagonal opposite empty, both off-diagonal
entries relative to it must be marked.

Choose one path for each of these two entries. **At least one has
length 8 or 16.** Indeed if both had length four, equal midpoints would
give a C4 through the two distinct first neighbors. Distinct midpoints
would make the paths internally disjoint. The first and last neighbors
are all distinct by the chosen entries and the absence of a common
neighbor, and the midpoints are in the opposite part from those
neighbors. The two paths would therefore give a C8.

More generally, if the paths have the same length $P$ and are internally
disjoint they form a simple cycle of length $2P$. In particular in a graph without C4, C8, C16 **or C32** they must
either have different lengths or share an internal edge. To see the edge
conclusion, at a shared internal vertex the two paths each use two of at
most three incident edges. A shared edge cannot meet $a$ or $b$ by the
choice of entries.

Thus for same-part terminals at distance greater than eight in that graph
the two paths necessarily have length 16, depart and arrive separately,
and collide on an internal edge. The conclusion is a restriction on the
locations of the collisions. It does not presume disjointness. Excluding
C32 is essential to this inference from two length-16 paths.

## Small cuts and edge deletions

In a cubic graph, an induced bipartite side with two through $N$
vertices and at most three outgoing edges satisfies the finite implication,
since its deficit is exactly the cut size. In a cubic bipartite graph of
order at most $N$ one can delete any vertex to leave deficit three.
Consequently no one vertex meets every short cycle. In a putative
counterexample to the full conjecture with such a bipartite side, a
four-edge cut meeting four distinct vertices on the side instead gives
the four-terminal tests above.

For irregular bipartite graphs of order from 2 to $N$ the same
short-cycle result follows if any spanning subgraph of maximum degree
at most three has at least $(3n-3)/2$ edges. For example, this applies
whenever $\sum_v |d(v)-3|\le3$. While a vertex still exceeds degree
three, delete an incident edge. Each step reduces the excess sum by at
least one and increases total deficit by at most one.

Finally consider [the weighted cubic formulation](../../boundary006/rooted/README.md).
Given a simple cubic graph partitioned so that exactly three edges lie
within one part and every other edge crosses, subdivide those three
edges once. The resulting simple graph is bipartite, with three
terminals. For original order at most $N-3$, it has a short cycle.
Projection back to the original graph is a simple cycle, since each
subdivision vertex is used through both its edges, and a projected loop
or two-cycle would require a loop or parallel edges in the original
simple graph. Its total weight, with those three edges weighted two and
all others one, is 4, 8 or 16. This conclusion retains the weights.

## Two deletions making a cubic graph bipartite

Suppose $G$ is simple cubic of order at most $N$, avoids C4, C8 and
C16, and deleting two distinct edges makes it bipartite. The deleted
edges cannot share an endpoint $v$. Otherwise $G-v$ is bipartite and
subcubic with deficit three, forcing a short cycle already in $G$.
Consequently the remainder $H$ has four terminals, two per part.
The two edges cannot both cross, as then $G$ itself would be bipartite.
So each joins two vertices in one part, with one deleted edge per part.

Through order $N-2$, **each** deleted edge belongs to both

* a cycle of length 3, 7 or 15, and
* a cycle of length 5, 9 or 17,

in each case avoiding the other deleted edge. Indeed, close the same-part
paths of lengths $P-2$ and $P$ in $H$ along that edge, allowing distinct
powers. In particular, within this two-deletion class through order 86,
odd girth at least 17 suffices for the 4, 8 or 16 conclusion. No
assumption on the lengths of other even cycles is needed.
