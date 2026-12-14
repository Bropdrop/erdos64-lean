# A local obstruction to covering turns exactly once

Let $P\ge8$ be a power of two, $g=P+2$, and let a finite simple
graph of girth $g$ have **no simple cycle of length $4P$**. Choose
*any* subfamily of its shortest cycles and call its members faces.
A vertex is good if it has degree three and **each** of its three
turns occurs on exactly one chosen face. A face is good if all its
vertices are good.

**Theorem.** Each good face shares an edge with a face that is
not good. In particular every vertex has a vertex that is not good
at distance at most $g-1$. If the graph is cubic of order $n$,
at least
$$
                            \frac{n}{g(g-1)}
$$
vertices are not good, for *every* choice of faces simultaneously
in the sense that the bound is uniform over the choices. The set of
exceptional vertices may change with the choice.

This is a written result. It does not require an embedding, a
prescribed decomposition or any condition on the other cycle lengths
beyond girth. For example, a cubic graph of girth ten admitting a
family of ten-cycles covering every turn exactly once has a simple
32-cycle.

## Contact rules

At a good vertex there are exactly three faces. Any pair shares
an incident edge. Each incident edge is on exactly two faces.

If two distinct faces meet and at least one is good, they intersect
in exactly one edge and its endpoints. They share an edge by the
preceding observation. Write $g=2h$. For any other common vertex,
one of the two endpoints of the edge is at distance strictly less
than $h$ from that vertex along the first cycle. The short arc is
a shortest path in the graph by girth. The shorter arc from that
endpoint in the second cycle is also a shortest path (otherwise a
cycle of length less than $g$ results). Such a path of length less
than $h$ is unique by girth. Thus the cycles would share a turn,
contrary to goodness on the first. No other vertex is shared.

At a vertex belonging to three good faces, delete the three edges
common in pairs. What remains of their union is a simple cycle.
In each face the complementary arc joins two of the three neighbors
of that vertex. The three interiors are disjoint and avoid the
other junctions by the intersection rule. The cycle has length
$3(g-2)=3P$. No fourth face can meet **exactly one** of these
three faces. Such a face would meet it in one edge away from all
junctions. Replacing that edge of the outer cycle by the other arc
of the fourth face would produce a simple cycle of length $4P$.

## Propagation and closure

Suppose a good face $A$ has only good neighbors, where neighbors
are different faces sharing an edge. List its neighbors $B_i$ in
cyclic order of their edges on $A$. There are exactly $g$ different
ones by the contact rules. Consecutive $B_i,B_{i+1}$, together
with $A$, are the three faces at the corresponding vertex of $A$.

Consider any face $D$ outside this list and different from $A$
that meets some $B_i$. It is disjoint from $A$. The rule about a
fourth face at a vertex forces $D$ to meet $B_{i+1}$ as well.
Propagation gives a meeting with **every** $B_j$. Each meeting
is in one edge. These are distinct edges, since at each $B_j$
vertex there are only two faces on any one edge. They exhaust
the $g$ edges of $D$. In particular all its vertices are good,
and those $g$ faces are all its neighbors.

Let $S$ consist of $A$, its $g$ neighbors and all such $D$.
There are at most $g-1$ choices of $D$, by counting the neighbors
of just one $B_i$ other than $A$. Thus $|S|\le 2g$. This family
is closed under taking neighbors. Its union is connected, and at
each of its vertices it includes all three incident faces and
hence all three incident edges. We have obtained a whole cubic
component on $N$ vertices with
$$
                       3N=g|S|\le 2g^2 .
$$

In a cubic graph of girth at least $2h$, growing binary trees to
depth $h-1$ from both ends of an edge, avoiding that edge, gives
$N\ge2(2^h-1)$. Any identification within one tree or between
the two would give a cycle of length at most $2h-1$. For $g\ge12$
this exceeds $2g^2/3$, first at $g=12$ and then by induction
since the lower bound more than doubles on increasing $g$ by two
and the upper bound less than doubles. At $g=10$, $3\mid |S|$
gives $|S|\le18$, so $N\le60<62$. This proves the theorem's
first assertion.

## Counting the exceptions

From a good vertex on a face that is not good, a vertex that is
not good is within $h$ steps. Otherwise choose a good incident
face $A$. Its neighbor that is not good can be reached in at most
$h-1$ steps around $A$ by going to the nearer endpoint of the
shared edge. The additional distance is at most $h$.

For the order bound in a cubic graph, let $b$ count vertices that
are not good. Write $m$ for the number of faces containing both
kinds of vertex and $a$ for the number of good faces. A mixed
face has at least two edges between the two kinds. Each such edge
is on exactly two faces by goodness at one end, so $m\le3b$.
Every good face has a mixed neighbor. Each mixed face has at
most $g-2$ edges with both ends good, each on at most one other
face. Hence $a\le(g-2)m$. Counting incidences of good vertices
with faces gives
$$
              3(n-b)\le ga+(g-1)m\le3b(g^2-g-1),
$$
as claimed.

For the family of *all* shortest cycles an exceptional cubic
vertex can have either an uncovered turn or a multiply covered
one. In the absence of a $2P$-cycle, the
[forced continuation rule](README.md) says that a multiply
covered turn has a common third edge on one specified side.
This does not show that the multiply covered case can be removed
by selecting a subfamily, nor that the uncovered case is impossible.
