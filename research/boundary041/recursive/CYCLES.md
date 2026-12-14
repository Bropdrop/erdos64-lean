# Many disjoint short even cycles

In each of [the three settings](README.md) there are constants
$c>0$ and $s_0$ such that, for sufficiently large ambient order
$n$, there are at least $cn$ pairwise vertex-disjoint simple
**even** cycles of length at most $s_0$. The constants are
absolute in cases 1 and 3, and may depend on $\Delta$ in
case 2. The same short cycles occur in the original graph
$B$ in case 1 after dropping at most one cycle (the possible
one using the synthetic vertex of $K$), with the count still
in terms of $|K|$.

The proof uses no large-girth theorem. It gives no specific
small cutoff such as ten. For prior context see the
[large-girth report](../../boundary011/README.md#relation-to-the-large-girth-report)
recorded in the repository.

## Deleting all even cycles costs a positive fraction

We show that if $F=R-X$ has no even cycle, then
$$
                      n=O(|X|+1).                            \tag{1}
$$
We may put the at most two possible vertices of degree
below three in $R$ into $X$ from the start, and arrange
$|X|\ge4$, at constant extra cost. Assume $F$ nonempty.

In cases 1 and 3 use this counting rule. For a proper vertex
set $S$ in $R$, at most $2|S|$ paths of a **fixed** length
$2,4$ or $8$ between distinct vertices in $S$ can have
pairwise disjoint interiors outside $S$. Indeed repeated
unordered ends would give a dyadic cycle. The
[common length argument](../../boundary039/pairs/PACKING.md#counting-private-positions)
applies since the graph of end pairs has smaller order
than $R$, hence also smaller order than $B$ in case 1.
A nonempty subgraph of minimum degree three would force
a dyadic cycle lifting by the common factor, impossible.
The bound follows by 2-degeneracy.

There are $O(|X|)$ vertices of $F$ of degree below two.
Each sees at least two members of $X$, so use the rule
at length two. Call the degree-two vertices of $F$ low.
Each has a neighbor in $X$. Take separately for $j=2,6$
an inclusion-maximal vertex-disjoint family of simple paths
of length $j$ in $F$ between low vertices. Each path
extends at both ends to $X$. The added ends must be
distinct, since otherwise the extended path would give
a dyadic cycle of length $j+2$. Thus each family has at
most $2|X|$ members. Let $Z$ consist of all vertices of
the two families, so $|Z|=O(|X|)$.

Call a low vertex bad if in $Z$ or adjacent to $Z$.
There are still only $O(|X|)$ bad low vertices, at arbitrary
degrees. For a low vertex outside $Z$ adjacent to it use
a path of length two through that vertex from $X$ to $Z$,
with $S=X\cup Z$ in the counting rule. If this set is
the whole graph there is nothing to count. Other low
vertices will be called good. We have two consequences.

* No two good low vertices have a common neighbor in $F$.
  Such a neighbor would be outside $Z$, giving a path
  disjoint from the first maximal family.
* Every simple path in $F$ of length six between low
  vertices meets $Z$.

In case 2 simply take every low vertex to be bad. Together
with vertices of degree below two they number at most
$\Delta |X|$ since each has a neighbor in $X$. Both arguments
below involving good low vertices will then be vacuous.

## The incidence forest of odd cycles

All cycles of $F$ are odd, and no two share more than one
vertex. Otherwise one gets three internally disjoint paths
with the same two distinct ends by taking a segment of
one cycle outside the other and the two arcs of the latter.
Two of the paths have the same parity. Every edge is
therefore either a bridge or in just one cycle.

Make a forest with one node per vertex of $F$ and an extra
node per cycle. Keep the bridges and replace each cycle
by a star from its node to all its vertices. Indeed in
each connected component, removing one edge of each cycle
leaves a tree since the cycles are edge-disjoint and no
cycles remain. The star replacement instead adds one
vertex per cycle and preserves the number of edges and
connectivity, giving a tree as well.

From this forest remove the vertex nodes corresponding to
low vertices on cycles, each a leaf. Call the resulting
forest $T$. A cycle node now has degree equal to its number
of linked positions, meaning vertices where some further
edge leaves the cycle. For a cycle of length $l$ with $q$
linked positions and $b$ bad low positions,
$$
                             l\le 2(q+b).
$$
Indeed its good low positions avoid pairs at cyclic distance
two, meaning positions separated by two edges around the
cycle. The step-two graph of positions is an odd cycle,
so at most $\lfloor l/2\rfloor$ of them are good low.
In particular a cycle with no bad positions has at least
two links, and at least three if $l\ge5$.

Mark in $T$ each cycle node with a bad low position, each
remaining bad low vertex node, and each node of degree
other than two. The total number of marked nodes is
$O(|X|)$. To see this, the first two types together cost
at most the number of bad low vertices. Cycle nodes of
degree zero or one are already included. A remaining
vertex node of degree zero or one represents a vertex of
degree below two in $F$, since the low vertices on cycles
were removed. Thus the leaves and isolates number $O(|X|)$.
The sum of degrees over all nodes of degree at least three
is $O(|X|)$ by the forest degree sum. In particular the
sum of degrees of all marked nodes is $O(|X|)$ too.

## A chain of triangles cannot continue

The unmarked nodes form $O(|X|)$ paths, allowing singleton
paths. Every component of a nonempty finite forest has a
node of degree at most one, so each such path has at least
one edge to a marked node. On any of these paths a cycle
node must be a triangle with two links and one good low
position. A vertex node between two bridges is itself good
low. Three consecutive such vertex nodes are impossible,
since the outer two would share a neighbor.

Consecutive triangle nodes on such a path must be connected
by a single bridge between their linked positions. If they
shared a vertex instead, the two good low positions would
have a common neighbor. With two or more bridges between
them, the first intervening vertex between bridges is good
low and shares a neighbor with the low position on the first
triangle. Both cases are impossible.

Three successive triangles are impossible as well. Go from
the first low position to its forward link, take the bridge,
cross the middle triangle by its two-edge arc through its
low position, take the next bridge and end with one edge
to the last low position. This is a simple path of length
six by the forest order. Every vertex on this path is a
good low position or adjacent to one, so it avoids $Z$,
a contradiction. In case 2 there was no unmarked triangle
to begin with.

Hence each unmarked path has bounded length. Indeed it
contains at most two triangle nodes, and in each run of
vertex nodes only the end nodes can touch a triangle
in $T$, with at most two good low vertices between them.
It follows that $|V(T)|=O(|X|)$. The sum of all cycle
lengths is also $O(|X|)$ by $l\le2(q+b)$, since the link
counts are degrees in the forest, and each bad low vertex
on a cycle is counted once. Restoring the omitted leaves
proves (1).

## A fixed size for a linear packing

Choose $\delta>0$ such that every set meeting every even
cycle has size at least $\delta n$ for large $n$, using (1).
Apply the [uniform splitting theorem](README.md) at a fixed
$s_0$ sufficiently large to delete at most $\delta n/2$
vertices. Within the remaining components take an
inclusion-maximal family of vertex-disjoint even cycles.
Their vertices together with the deletions hit every even
cycle of $R$. Thus at least $\delta n/2$ vertices lie on the
chosen cycles, giving at least $\delta n/(2s_0)$ cycles.
They have their actual lengths in $R$.

Even cycles in the packing need not be dyadic. The proof
does not supply disjoint choices of exits in a compatible
global order, or force a power from the attainable lengths.
