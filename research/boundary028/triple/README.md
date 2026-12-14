# Where threefold edges can switch partners

Suppose $G$ is nonempty, finite, simple, cubic, of girth ten,
with no dyadic simple cycle. Use **all** ten-cycles as faces,
and suppose each edge belongs to at least one and at most three.
A turn is a pair of incident edges at a vertex. Write the number
of faces using each of its three turns in increasing order.
The possible types are exactly

| Type | Turn counts | Incident edge multiplicities |
|---|---|---|
| A | 0,1,1 | 1,1,2 |
| B | 0,1,2 | 1,2,3 |
| C | 1,1,1 | 2,2,2 |
| D | 1,1,2 | 2,3,3 |

Indeed the three pair sums must lie between one and three.
In particular threefold edges alone form paths with ends of type B
and interiors of type D, or cycles of type D.

**Additional hypothesis for the rest of this note.** At each vertex
one turn is missing, so only A and B occur. An edge of multiplicity
one is private. Denote by $S$ the subgraph of all nonprivate edges.
Use $d$ for a double edge and $t$ for a triple edge.

**Conclusions (computer-assisted).** Every component of $S$ is a
single $d$ or a path $dtd$. The faces form a linear hypergraph
of contacts of size two or three. Its incidence graph has a
balanced circuit. In fact the reduction uses only the absence
of 16- and 32-cycles in addition to the girth condition.

## The local rule

Two different faces sharing a vertex share an edge by cubicity.
They meet in just one path. Indeed each common vertex is within
four on the first face of some endpoint of the common edge.
The route on the second face to that endpoint has length at most
five and therefore must agree by girth. If the common path has
length $k$, the other two arcs yield a simple $(20-2k)$-cycle.
This gives $k\le5$ and $k\ne2$. Also $k\ne5$ here. Otherwise that
cycle would itself be a face using the third turn at each end of
the common path, whereas the other two turns already occur there.
Thus
$$k\in\{1,3,4\}.$$

At A, $S$ has just one incident edge, a $d$. At B a $d$ and
a $t$ meet. The two faces on the $d$ both use $t$ and the third
on $t$ uses the private edge. Hence the components of $S$ are
alternating paths beginning and ending in $d$, or alternating cycles.
For each $t$, call it straight if the pair coming from the $d$
at one end agrees with the pair at the other end. Otherwise
call it a switch. The two pairs then have exactly one common face.

A $t$ next to a terminal $d$ is straight. A switch would give
two faces whose entire common path is just $dt$, of length two.
A $t$ flanked by nonterminal $d$ edges must switch. Otherwise
a pair would share $tdtdt$, which is too long. In particular
all $t$ edges on cycle components switch.

## Why long paths would force a ladder

Every face meeting a path component of $S$ alternates single
private edges and nonempty runs in $S$. It cannot lie wholly
in $S$ since it meets the path component. No two private edges
occur consecutively on a face by the turn table.
Charge a run its length plus one,
including the next private edge. Its charge is odd exactly for
a mixed run, one starting with $d$ and ending with $t$ or vice
versa. The $d$ at such an end is terminal, so its first $t$
is straight, and the run has length at least four. The face
has total charge ten. Consequently any mixed run occurs on a
face with exactly two mixed runs of length four each.

Suppose a path has at least two $t$ edges. With exactly two,
both are straight, giving a common path of length five.
Otherwise the second $t$ is a switch. One of the two faces
through the initial $d$ goes through this switch to the next
$d$. That run is already at least five edges long. It cannot
end at a $t$, so it continues to the far terminal $d$.
On a path with $r$ triple edges this run has length $2r+1$.
If $r=3$ the two partners of this traversing face meet it
in paths of lengths four and four, overlapping in the middle
$t$. The partners meet each other just in that edge. Their
other arcs have length six each and together with that edge and
the remaining three edges of the traversing face give a simple
$6+1+6+3=16$ cycle. If $r>4$ the run is too long.
Thus $r=4$, and the face closes by a single private edge.

Write this path as $0,1,\ldots,9$. Its two mixed runs $0$ to
$4$ and $5$ to $9$ are disjoint paths of length four. In the
following argument call these columns. They are joined by the
two edges $0$ to $9$ and $4$ to $5$. Each column has a second
partner column because its mixed face consists of exactly two
mixed runs and two private edges joining their endpoints.
These partners must again belong to paths with four triple
edges, since a mixed run needs a switch.

Thus the columns form a finite nonempty loopless 2-regular
multigraph. Each link pairs the two endpoints of its columns
by two actual edges. These edges are distinct across links,
since an edge of the nine-edge path is nonprivate, the closing
edge is private to the traversing face and the other private
edges belong to the mixed faces. On a circuit of at most four
columns the joining edges alone are a nonempty 2-regular graph
on at most eight vertices, impossible by girth. Otherwise take
five consecutive columns. The four successive links yield two
disjoint paths of length four joining the ends of the first
column to those of the last. These columns close the two paths
to a simple 16-cycle, irrespective of the pairings. This rules
out the last case.

## Four successive doubles on a cycle component

Suppose a face $A$ uses a nine-edge run $tdtdtdtdt$ on a
cycle component. The one remaining edge closes that run.
This includes a possible ten-edge cycle component. Call its
successive vertices $0,\ldots,9$. The four partners on the
displayed $d$ edges meet $A$ in the intervals
$$[0,3],\quad [2,5],\quad [4,7],\quad [6,9].$$
Each interval is exact since its two $t$ edges switch.
The partners are distinct by the intersection rule. Adjacent
partners meet only in the common $t$, since at both its ends
one continues along $S$ and the other leaves.

Partners on nonadjacent intervals are disjoint. Indeed the
two intervals are disjoint and have total length six. If
the partners met, they would share a path outside $A$.
Take the two gaps on $A$ between the intervals, of total
length four. For each gap close it through the two exterior
arcs of the partners, stopping at their shared path and
using that path only if their approaches reach opposite
ends. These are simple cycles since all intersections are
accounted for. The total length is at most $4+7+7=18$,
contradicting girth.

The four complementary seven-edge arcs now have fresh,
pairwise disjoint interiors. Use them in order, joining them
by the three common $t$ edges and closing by the remaining
edge from $9$ to $0$. This is a simple cycle of length
$4\cdot7+3+1=32$.

## The residual tiling on cycle components

On any cycle component number the triple edges in order by
indices $i$ modulo their count $a$. At each $t_i$, exactly
one face starts a run in the forward direction, one ends
such a run, and the third crosses. The run beginning there
is $t(dt)^{k_i}$, with $1\le k_i\le3$, by the switch rule
and the preceding exclusion. Its terminal triple is $t_{i+k_i}$.
Each $d$ is covered twice, so $\sum_i k_i=2a$.
If $k_i=3$ then $k_{i+1}=1$. Otherwise the $d$ after
$t_{i+2}$ would be covered by the runs beginning at
$i,i+1,i+2$. The counts of 1 and 3 agree by the sum formula.
Thus the cyclic word is tiled by the blocks $2$ and $31$.

In particular no connected component of $G$ can have only
vertices of type B. In that case $S$ consists solely of cycles.
All run charges then lie in $\{4,6,8\}$. They must sum to ten
on each face, so only $4+6$ occurs. This requires a 1 and
forbids a 3 in the tiling, impossible. More generally, a 3
in the tiling requires a second run of length one on the
same face, necessarily on a path component of $S$.

## Excluding every cycle component with six consecutive runs

A cycle component has even length at least twelve since we
excluded length ten above. At lengths twelve and fourteen
only 2 can occur in the tiling. Indeed a 3 gives a seven-edge
run whose complementary three-edge arc consists of two private
edges and one edge of a path component. This arc has interior
off the cycle component. Join it to the other side of the
component to obtain an 8-cycle or a second ten-cycle on
either private edge. Length sixteen is already forbidden.

Use six consecutive starts, the first at a tile boundary.
For components of length at least eighteen retain just a path
on eighteen vertices $0,\ldots,17$ beginning at the first
$t$. The six runs, for $0\le i\le5$, are the intervals
$$
 [2i,\ 2i+2k_i+1].
$$
All fit on the path. Their twelve endpoints are distinct
because one run starts and one ends at each triple edge,
using opposite vertices as endpoints. On components of
length twelve or fourteen retain the whole cycle, use
$k_i=2$ throughout, and read the intervals modulo its length.

The six faces are distinct. Two runs on the same face must
be disjoint, and their charges sum to at most ten. This is
already impossible for two 2s or if either is a 3, which
also settles the short components. For the other pairs
consider the displayed intervals on the path. Write the
distance between starting vertices as $h\le10$. For a
1 and a 2 the two connections between the runs are private
edges. A private edge cannot join consecutive vertices
of the displayed path by simplicity. Connecting the nearer
ends otherwise creates a cycle of length at most $h-3+1\le8$. The other pairing connects the starts
and the ends. If $h\le8$ use the two starts. If $h=10$,
the first run has a 2 since we started at a tile boundary.
Then the two ends are eight apart. Either way a private edge
closes a cycle of length at most nine. For two 1s, $h\le8$
and the two connections are a private edge and a three-edge
path through a single edge of a path component. The near-end
pairing gives length at most $h-3+3\le8$. Otherwise the
private edge joins two positions at distance $h$, again
impossible.

[The checker](check.py) tries every way to put a complementary
arc of length $9-2k_i$ on each of the six runs. The first and
last edges of each arc are private. They are the only edges
we mark as private, using one bit per face. The order of
processing is decreasing $k_i$, with earlier starts first
on ties.

* Internal steps may go to any existing vertex, including
  vertices of the original path or cycle, or to a new vertex
  numbered by order of appearance. The last step must go to
  the prescribed endpoint. Exclude the run and earlier vertices
  of this arc from its interior. Existing edges may be reused
  unless marked or required to be private to the new face.
* Keep degree at most three. At any of the twelve endpoints
  already incident to two initial edges, reserve the last
  edge for its prescribed private role. The two ends of the
  eighteen-vertex path do not receive this restriction.
* Before inserting an edge between existing vertices enumerate
  simple paths of length at most 31 between its ends. Reject
  cycles shorter than ten and lengths 16 and 32. If the new
  edge makes any ten-cycle using a marked edge, that cycle
  must be the face owning the mark. Previously completed
  faces cannot use the new edge. The current face can be
  completed only on the last step. There it always gives
  one ten-cycle using its mark, so permit exactly that one
  and no other marked ten-cycle. This test uses the hypothesis
  that multiplicities count **all** ten-cycles.

Every realization survives on some branch by tracing its
arcs in this order. The code generates all 21 six-letter
prefixes of concatenations of the tiles $2,31$, including
a possible final incomplete tile. With the two short components
this gives 23 roots. The total numbers of calls after zero
through six arcs are
$$
 23,\quad 63,\quad 94,\quad 117,\quad 125,\quad 145,\quad 0.
$$
Thus no cycle component is possible. Reproduce these counts
with `python3 research/boundary028/triple/check.py`.

## Linear contacts when no switch remains

Every component of $S$ is now $d$ or $dtd$. Regard the faces as vertices of a hypergraph
and each component as one hyperedge, called a contact.
An isolated $d$ has two faces. A $dtd$ has two faces using
all three edges and one using only its central edge. In either
case every pair in the contact meets in exactly its indicated
common subpath, by the intersection rule and the distinct
private exits at the ends. No pair of faces belongs to two
contacts. Every face alternates runs of lengths one or three
with private edges. Each run belongs to a distinct contact,
so the possible numbers of contacts are three, four, five.

The bipartite incidence graph has face vertices and contact
vertices. Give each face an alternating binary coloring and
choose one endpoint of the central edge of each contact.
Label an incidence by the color there on its face. A circuit
is balanced if its labels sum to zero modulo two. Changing
the chosen endpoint or flipping one face coloring preserves
this definition. On a circuit the two labels at a contact
compare the two face colors at any common vertex, since
both alternate along the common subpath. Thus a simple lift
tracing the faces in order through these contacts has even
length exactly for balanced circuits.

In each component suppress the degree-two contact vertices,
adding their labels modulo two on the new edge. Linearity
ensures simplicity. The resulting graph has minimum degree
at least three and contains a theta. Indeed on a longest
simple path its last vertex has three neighbors earlier on
the path. Use the middle neighbor as the other branch vertex
and the three routes through the neighbors, including the
direct edge. Two routes have equal sums and form a balanced
circuit. Restoring the suppressed vertices preserves balance.
This works separately in each component, without assuming
connectivity of $G$.

## Counting the two kinds of contacts

Write $b,c$ for the numbers of contacts $dtd,d$ respectively
and $F_i$ for the number of faces with $i$ three-edge runs.
There are $4b+2c$ vertices and therefore $3b+2c$ private edges.
Counting edge occurrences gives
$$
 10(F_0+F_1+F_2)=(3b+2c)+7b+2c,
 \qquad F_1+2F_2=2b.
$$
In particular $5\mid c$ and $2F_0+F_1=4c/5$.

If $c=0$, each face has runs of lengths $3,3,1$. Each contact
has exactly one face using only its middle edge, and each face
plays that role at just one contact. This singles out a perfect
matching of the cubic incidence graph. Draw arrows from each
such face to the two faces using its whole contact. This gives
a directed graph with two arrows entering and two leaving each
face. Linearity excludes loops, parallel arrows and opposite
arrows. In following a directed circuit the incoming middle
edge on each face and its outgoing one cut off arcs of lengths
two and six, by the run pattern. A circuit argument using this
observation would still have to handle extra meetings and parity.

## Extra contacts of a shortest balanced circuit

Take a shortest balanced circuit with $m$ face vertices,
so its incidence length is $2m$ and $m\ge3$ by linearity.
Switch the labels at vertices so its edges all have label
zero. An extra incidence between two circuit vertices is
a shortcut of length one. An outside contact joining two
circuit faces gives a shortcut of length two. Neither has
the same ends as a circuit segment of equal or smaller length,
by simplicity and linearity. Closing along a shorter circuit
arc shows each shortcut has odd sum. An outside contact cannot
join three circuit faces since its three labels would have
to differ pairwise.

Two distinct shortcuts now have disjoint interiors. If
they share one endpoint, combine them with the circuit
arc between the other endpoints avoiding the shared one.
This gives a shorter balanced circuit, since both omitted
pieces are longer than their shortcuts. If their four ends
do not alternate, replace the two disjoint circuit segments
containing no other ends by their shortcuts for the same
contradiction. If they alternate, the two pairs of opposite
arcs each give a balanced circuit with the shortcuts. Their
lengths sum to at most $2m+8$, strictly below $4m$ for
$m\ge5$. At $m=4$ equality requires two length-two shortcuts,
necessarily joining opposite pairs of faces. For $m=3$ no
shortcut exists by linearity. Hence for $m\ge5$ there is
at most one extra contact, including both kinds of shortcut.

These incidence conclusions alone do not force a dyadic lift.
The reduction still requires the absence of vertices of
types C and D.
