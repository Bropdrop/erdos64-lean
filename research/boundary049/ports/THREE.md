# A cycle through three specified edges

We use the cubic case of the classical three-edge result behind
the Lovász–Woodall conjecture. See K. Kawarabayashi,
[One or Two Disjoint Circuits Cover Independent Edges](https://doi.org/10.1006/jctb.2001.2059)
for background. Here is a self-contained proof for the needed
case. Independence of the specified edges is unnecessary.

**Lemma.** Let $G$ be a finite loopless cubic multigraph with
every nonempty proper cut of size at least three, and let $M$
consist of three distinct edges. There is a simple cycle through
all of $M$ if and only if $G-M$ is connected. In a multigraph
allow two different parallel edges as a cycle of length two.

If $G-M$ is disconnected, some cut has all its edges in $M$,
so is exactly $M$. A cycle cannot cross a cut an odd number
of times. This also handles the graph of two vertices with three
parallel edges. Otherwise, for at least four vertices, parallel
edges are impossible because their two ends would have boundary
at most two. Also $G$ is 3-connected. After deleting one or
two vertices, each component needs three edges back. In the
only possible disconnected case the two deleted vertices send
three edges to each of two components. One of them sends two
or more to one component. Including it with that component gives
a nontrivial cut of size at most two.

Assume $G-M$ connected. We use two elementary consequences
of Menger's theorem. In a 2-connected graph any two edges
are on a common simple cycle, by subdividing the edges and
using two disjoint paths between the new vertices. Between
any two distinct vertices there is a simple path through
any specified edge, by adjoining an extra two-edge path
between the vertices and applying the first fact.

Take a cycle through two specified edges. If it misses the
third, take an ear containing the third with distinct ends
on the cycle. A chord itself qualifies. Otherwise subdivide
the third edge and use two paths from the new vertex to
distinct cycle vertices, internally disjoint and stopped at
first contact. Their union necessarily uses both halves of
the edge. If one arc between the ear ends contains both other
marks, we are done. Otherwise there are three internally
disjoint paths $P_1,P_2,P_3$ from $a$ to $b$, the ends of
the ear, each with one mark. Refer to their union as the theta.

Removing the marks splits the theta into an $a$ side and a
$b$ side. Since $G-M$ is connected, a shortest connection
between these sides there is internally disjoint from the
theta. Both ends are interior vertices of the three paths
since cubicity exhausts all edges at $a,b$. If the connection
starts on $P_i$ and ends on a different $P_j$, use it with
the part of $P_i$ from the start to $b$, the part of $P_j$
from the end to $a$, and the full remaining path. This is
a simple cycle containing all three marks.

Suppose instead both ends are on $P_1$ after relabeling. In
the graph obtained from $G$ by deleting every edge and
every interior vertex of $P_2,P_3$, the new connection and
the intervening segment
give a cycle through the first mark. Take the maximal
2-connected block $B$ containing this cycle. Let $u,v$ be
the first and last vertices of $B$ on $P_1$. The entire
segment between them belongs to $B$, since adding a path
between distinct vertices of a 2-connected graph preserves
2-connectivity. The first mark is on that segment.

There is a path from $B-\{u,v\}$ to an interior point $w$
of $P_2$ or $P_3$ avoiding $u,v$, by 3-connectivity and
since at most one of $P_2,P_3$ is a single edge. Take the
shortest such path, with start $p$. It avoids the rest
of $P_1$ internally. Indeed hitting the prefix before $u$
or suffix after $v$ would extend $B$ by a path from $p$
to $u$ or $v$ in the graph with the other two branches
removed. The path also avoids $a,b$. Neither $a$ nor $b$
is in $B$, since both have degree one in that graph.

Say $w$ is on $P_2$ on the $a$ side. Follow $P_1$ from
$a$ to $u$, take a simple $u$–$p$ path through the first
mark within $B$, then use the new connection to $w$, follow
$P_2$ to $b$, and return by $P_3$. These segments have
disjoint interiors and no unintended endpoint meetings.
If $w$ is on the $b$ side interchange $a,b$ and $u,v$.
This proves the lemma.
