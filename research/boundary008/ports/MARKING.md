# Marking every initial cycle at once

Use the [one-exception minimum](../../../docs/TERMINAL_SELECTION.md).
A preselection $A$ and pool $U$ consist of actual edges, with
$\varnothing\ne A\subseteq U$ and $U$ an admissible matching. Say that
the pool marks every initial witness if each witness at $A$ uses an
edge of $U\setminus A$ or has such an edge as a chord. Then no initial
witness survives at $U$. The joint condition requires a surviving initial witness at $X$.
This forces $X\ne U$,
so the assertion about new witnesses has nonempty domain.

Here are two cases in which that extra condition follows from geometry.
Both give a **matching cut** as the full pool, so a full-pool witness
has even gap and even length. All assertions in this note are written proofs.

## R with a clear terminal

A clear terminal lies on no triangle of $K$.
For any matching cut $U$ of $K$ containing an edge $e$ incident to a
terminal, take $A=\{e\}$. Every extension requires a cycle. Each initial
witness uses $e$ and must cross the cut again. This marks every initial
witness simultaneously, regardless of degrees.

One sufficient condition for such a cut is a shortest terminal path in
$K$ with cubic interior and no edge on a triangle. Take its vertex set as
one shore. Each vertex on the path has exactly one edge out, since a
shortest path is induced. No exterior vertex sees two path vertices.
Consecutive contacts give a triangle, separation two a 4-cycle, and
greater separation a strict shortcut. This argument allows unrestricted
degrees off the path. A matching cut automatically avoids triangles.

There is also a version permitting triangles on the route. Suppose all
nonterminals are cubic and at least one terminal is clear.
Compress all triangles for the sole purpose of choosing the shore.
They are vertex-disjoint by the degree bound and absence of 4-cycles.
No triangle contains both terminals. A triangle containing a terminal
has two edges out, and one without has three. The compressed graph is
simple. Two links to a single outside vertex would give a 4-cycle using
the third triangle vertex, and two links between triangles would give
a 4-cycle using their two internal edges. Two links from the same corner
are impossible by the degree bound. The two terminal images remain
distinct and of degree two.

Assume a shortest path between the terminal images has no ordinary
uncompressed vertex outside it adjacent to two of its vertices. In
particular it suffices that the compressed graph have girth at least
five. Expand every triangle on this path in full to get the shore.
Every ordinary path vertex has at most one exterior edge. Every
triangle vertex anywhere has at most one link leaving its triangle,
and outside ordinary vertices have at most one link into the shore
by hypothesis. The boundary is therefore a matching. The clear
terminal has exactly one boundary edge as required.

The extra hypothesis cannot simply be inferred by lifting short
cycles. For example expand one vertex of a quadrilateral to a triangle
with the two incident edges attached at distinct corners. The graph
has cycles of lengths 3, 5 and 6, and compression creates a 4-cycle.
This small test concerns the lifting implication only.

## C with an induced hexagon and distinct outside neighbors

Take any such hexagon in the cubic minimum $B$. This works in
particular at girth six. A chord there would give a shorter cycle,
as would a common exterior neighbor. Choose **any** hexagon vertex
$r$ to delete. Put $U$ equal to the five remaining exterior edges
of the hexagon. They form the boundary of a five-vertex path in
$K=B-r$. Preselect the two exterior edges at its ends $x,y$, the
neighbors of $r$ on the hexagon. These are distinct terminal edges,
so all extensions require cycle witnesses.

Every initial witness using just one preselected edge crosses at
another edge of $U$, marking it. Suppose one used both and no other
edge of $U$. It would run along the entire length-four path between
$x,y$, then outside this path from $y$ to $x$. Its length is $P+2$.
Replacing the length-four path by $x,r,y$ gives a **simple** cycle
of length $P$ in $B$, since $r$ was absent from $K$. This is
impossible. Thus every initial witness is marked. Equivalently this
uses the missing $P-2$ terminal path, exactly the condition lost in
the [15-vertex control](../controls/README.md).

There is a further simultaneous condition. In $B$ use the full
six-edge matching cut. Its even-gap witnesses have **no common
hexagon vertex**. Indeed for each choice of $r$, a witness in $K$
at its full five-edge cut survives adding the last edge incident
with $r$, since this edge can neither be used nor be a chord.
For more restrictions on these even witnesses see the
[deletion test](../TRANSVERSAL.md).
