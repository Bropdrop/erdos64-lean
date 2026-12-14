# Excluding one vertex meeting all odd cycles at arbitrary degree

Call a graph dyadic-free if it has no simple cycle of length
$2^k$ with $k\ge2$. Suppose there exists a nonempty finite
simple dyadic-free graph with
$$
                         D(H)=\sum_v(3-\deg_H v)_+\le2.
$$
Choose $H$ of least possible order with these properties. Any
ordinary counterexample would guarantee such an $H$. This is
the [two-terminal minimum](../../boundary007/rooted/README.md).
It tests the stronger edge-avoidance problem. We do not assume
an ordinary counterexample has this minimality or that an arbitrary
minimum for deficit one is also a minimum for deficit two.

**Theorem.** Each of the following holds with no degree ceiling.

1. $H$ has at least nine vertices.
2. Every bipartite subgraph of $H$ on at least ten vertices has
   total deficit at least **eight**. Even on fewer vertices, if
   it has a cycle and deficit at most seven its 2-core is a
   six-cycle or the three paths of length three between two ends.
3. $H-v$ contains an odd cycle for **every** vertex $v$.
4. Deleting any two edges still leaves an odd cycle.

## The small orders

Even without any tie-breaking by edge count, $H$ has minimum
degree at least two. An isolated vertex costs three and removing
a leaf would give a smaller eligible graph, since its two units
of deficit disappear and its neighbor loses only one edge.

The [selection argument for this minimum](../../boundary007/rooted/README.md)
takes a subgraph of fewest edges at this order. For proving
the order bound we may make that choice. It has two degree-two
vertices, called terminals, with all other degrees at least three.
The terminals are nonadjacent and all their neighbors are cubic.
No two vertices of higher degree are adjacent, since deleting
their edge preserves the deficit. Thus a vertex of degree at least
four has at least four cubic neighbors. The length-two paths from
that vertex give at least eight different endpoints other than
the vertex itself since there are no four-cycles. This proves
the order bound in that case.

Otherwise every nonterminal is cubic and the order is even.
At a cubic vertex not on a triangle, the second neighbors are
distinct and avoid all three first neighbors. There are at least
four second neighbors, since only two of the first neighbors
can be terminals. Thus at order at most eight the existence of
such a vertex forces order eight and adjacency to both terminals.
There is at most one such cubic vertex by exclusion of four-cycles.

Triangles are vertex-disjoint, since sharing an edge would give
a four-cycle and sharing just a vertex would require degree four.
A triangle containing a terminal has two cubic vertices. It has
just two edges leaving it, both incident to these cubic vertices.
The graph cannot consist of a single triangle. If there is a cubic
vertex not on a triangle, then order is eight and all six cubic
vertices except possibly one must be covered by triangles. This
requires two triangles. If any terminal lies on one, the cubic
vertex outside cannot be adjacent to it, a contradiction. If
neither lies on one, the triangles already cover all six cubic
vertices, also a contradiction.

It remains that all cubic vertices lie on triangles. There can
be at most two triangles. With just one, each of the two terminals
must have two distinct cubic neighbors on the triangle, but no
vertex outside it can have two neighbors there by exclusion of
four-cycles. With two triangles there are six, seven or eight
vertices depending on how many terminals are in the triangles.
If both terminals lie in the triangles then the two edges between
the triangles are disjoint, and using the direct edge at each
triangle gives a four-cycle. The order seven is impossible by
parity. At order eight both terminals are outside the triangles.
Each joins one corner of each triangle, and the two unused corners
are joined directly. Use the two length-two paths between the
triangles through the terminals, together with the length-two arc
in each triangle. Their union gives a simple eight-cycle. This
proves the order bound.

## Why a subgraph obtained by doubling is enough

A nonempty graph $Q$ of deficit at most two has an edge. If a
doubled $Q$ occurs in $H$ then $|Q|<|H|$ since there is at least
one middle vertex. By minimum order $Q$ has a simple dyadic cycle.
Its lift has twice the length. All branch vertices on the cycle
are distinct before the return and every middle vertex is used
just once, outside the branch set, so the lift is a simple dyadic
cycle in $H$, a contradiction.

Consequently the [two-deficit selection theorem](TWO_DEFICITS.md)
gives assertion 2. Indeed a forest of order $h$ has deficit at
least $h+2$, and the exceptional graphs after allowing up to
one peeling step have order at most nine. Deleting two edges
costs at most four units of deficit, for a total of at most six.
A bipartite result on nine or more vertices is impossible even
in the exceptional cases, since at deficit six no peeling step is
allowed. This proves assertion 4.

## A single vertex, however many incidences it has

Suppose $H-v$ has a bipartition $A,C$ with $|C|\ge |A|$.
If equality holds choose $C$ with at most one unit of the
**original deficit in $H$**. Regard $A\cup\{v\}$ as columns
and $C$ as rows. All row incidences of $H$ remain in this
bipartite subgraph. At each row keep any three if its degree
is higher. Write $u=|A|+1$, $w=|C|$, $m$ for the number of
remaining incidences and $T_C$ for the original deficit on $C$.
Then
$$
              2u+w-m=2(|A|+1-|C|)+T_C .
$$
If $|C|>|A|$ this is at most two, and there are at least two
columns since every row originally has at least two neighbors.
The first [orientation test](TWO_DEFICITS.md#the-orientation-test)
applies, which is impossible. If $|C|=|A|$ the expression is at
most three, and $u\ge5$ by the order bound. By the
[pair-design argument](TWO_DEFICITS.md#the-exception-to-finding-two-separated-columns)
two columns must have no common row or a four- or eight-cycle
results. The second orientation test now applies, again a
contradiction. In particular there is no need to split $v$ into
two copies. Doing so could turn a single cycle in the split graph
into two odd cycles meeting at $v$.
