# Density restrictions on the interactions of high vertices

Work in a minimum with the [degree conditions and triangle groups](GROUPS.md).
These conclusions apply **without** a triangle cover. Take any
nonempty collection of $v$ groups centered at high vertices.
Form the simple graph of links among the groups, with one vertex
per high center. Each edge is of one of two types.

* In $A$ one endpoint of the corresponding original edge is a
  center and the other is a leaf.
* In $B$ both endpoints are leaves.

No edge joins two centers, and the [link property](GROUPS.md#distinct-groups-have-at-most-one-link)
makes this a simple graph on the $v$ centers.

**Theorem.** For every such collection,
$$
             |A|\le 2v-1,\qquad 3|B|\le 5(2v-1).
$$
In fact the graph on $A$ and an explicitly selectable subgraph
on at least $3|B|/5$ edges of $B$ are both 2-degenerate and
contain no nonempty subgraph of deficit at most one. When no
triangle contributes both leaves to links of $B$, this holds
on **all** of $B$. In particular if the selected high vertices
have at least three such links each and they use different
triangles at each vertex, the configuration is impossible.

## The cycle length calculation

Take a cycle of length $m$ in the graph of links. Let $a$ be
its number of $A$ links and let $s$ be the number of groups
where its two contacts are leaves of the **same** triangle.
Every length in
$$
                      [3m-a-s,\ 5m-2a-2s]
$$
is attained by a simple cycle in the original graph. In fact
the two contacts can be joined by a path of length zero if both
are the center, one or two if they are distinct and on a single
triangle, or any of two through four if they are on different
triangles and both leaves. When the center is used only once
as a contact its other contact is a leaf on a triangle with it.
Summing the minimum internal costs gives $2m-a-s$ since each
center incidence saves one and each of the $s$ turns saves one.
The maximum internal cost doubles this minimum. Choices are
independent on these distinct groups. Adding the $m$ external
edges proves the formula, including when a center contributes a
single vertex.

On a cycle using just $A$, $a=m$ and $s\le m/2$ because there
are only $m$ leaf incidences. Thus $2m$ is attainable. Using
just $B$, any cycle with $s\le m/2$ attains $4m$.

## Choosing many compatible links

Form a graph on the edges in $B$. Join two if their links use
the two leaves of one triangle. Each leaf has just one exterior
edge and each link uses a single leaf at each end. Thus this
auxiliary graph has maximum degree two. A cycle of length $l$
in it would give simple cycles of lengths
$2l$ and $2l+2$ in the original graph. In fact every successive
pair of links uses a different pair of leaves of one triangle.
Join them all directly for length $2l$. For the other length,
replace two consecutive direct joins by their detours through
the respective centers. These centers are distinct because the
link between the joins goes between groups. No other center
is used, so even repeated groups elsewhere in this traversal
do not cause repeated vertices. This excludes $l=3,4,7$ by
lengths 8, 8 and 16 respectively.

Select vertices of the auxiliary graph with no three consecutive
vertices selected on any path or cycle component. On a path take
two out of every three starting at an end, including the last
one or two if incomplete. On a cycle of length $l$ take
$\lfloor 2l/3\rfloor$. To see this, space $\lceil l/3\rceil$
unselected vertices at cyclic distances from one through three
summing to $l$. The selected fraction is at least $3/5$ on
every component. Indeed the cycle estimate is immediate for
$l\ge10$ from $\lfloor2l/3\rfloor\ge(2l-2)/3$, and the
remaining lengths $5,6,8,9$ work directly.

On any cycle of the selected links, two successive same-triangle
turns would give three consecutive selected vertices in the
auxiliary graph. Thus $s\le m/2$ on every such cycle. The
length calculation shows that a dyadic cycle on any selected
links would give a dyadic cycle in the original graph.

Equivalently, each selected link can be extended to a path of
length four between its two centers, with all interiors disjoint.
Choose an end of the link where its leaf's partner is unused
by any other selected link. Such an end exists because each
selected vertex in the auxiliary graph has selected degree at
most one. Use the two-edge route to the center there and a
single edge to the center at the other end. No partner can be
used by two distinct detours. The links of $A$ separately give
paths of length two between centers, already with disjoint
interiors.

The original graph has more than $v$ vertices. By order
minimality, neither link graph under consideration can contain
a nonempty subgraph of deficit at most one. Thus every nonempty
subgraph has a vertex of degree at most two. Peeling gives at
most $2v-1$ edges for each graph, as claimed.

## Three triangles per center suffice, even with both leaves used

For a high center $h$ let $q_h$ count its triangles with **both**
leaves linked by edges of $B$ within the chosen collection.
Then for every nonempty such collection
$$
                       \sum_h(3-q_h)_+\ge2 .
$$

To see this make a different selection. Take a maximal independent
set of the auxiliary graph and **delete** the corresponding links.
Every remaining link was adjacent to a deleted one, so the
remaining auxiliary graph has maximum degree at most one. These
remaining links admit disjoint interiors of length-four routes
as above. Of the two links from any triangle counted by $q_h$,
at most one was deleted by independence. Consequently the
remaining graph on the high centers has degree at least $q_h$
at each $h$. Its deficit must be at least two by minimality,
proving the inequality.

For example, suppose every vertex belongs to a triangle with a
high corner, and every neighbor of each high vertex lies on one
of its triangles. All the external links are then in $B$ and
$q_h=\deg_G(h)/2$ for the full collection. There must be at
least two high vertices of degree four. This exclusion has no
degree ceiling and does not require a sparse graph of links.
