# Three-vertex cuts at every fixed scale

We use only the following conclusion of the path-packing obstruction.
In a sequence of increasing order $n$, disjoint simple paths with
minimum length tending to infinity cover $o(n)$ vertices. Call this
property (P). The reduction here applies to **any** sequence of
3-connected finite simple planar graphs satisfying (P). The [planar count](CORE.md) proves (P) in the dyadic-free
case without a degree bound. Adding or deleting $o(n)$ edges does
not affect (P). Indeed cutting a violating packing at those edges
gives $o(n)$ paths covering a positive fraction on a subsequence.
From $p=o(n)$ paths discard those of order below $\sqrt{n/p}$,
losing at most $\sqrt{np}=o(n)$ vertices.

**Theorem.** For every fixed integer $s\ge2$ there are $M<\infty$
and $\epsilon>0$ such that every sufficiently late graph has at least
$\epsilon n$ pairwise vertex-disjoint connected sets $U$ satisfying
$$
               s\le |U|\le M,\qquad |N(U)\setminus U|=3 .
$$
Each $U$ is a component after deleting its three neighbors, with
another component of order at least $s$. The assertion concerns
disjoint interiors. For bounded degree the sets can also be made
disjoint including their three neighbors, by reducing $\epsilon$.
Indeed each vertex occurs on at most its degree many boundaries,
and the conflict graph has bounded maximum degree.

Consequently for fixed $s$, sufficiently
large 3-connected planar graphs in which every three-vertex cut
has a side of order below $s$ contain a simple dyadic cycle.
More generally a sequence with only $o(n)$ disjoint sides of order
at least $s$ and with opposite side of order at least $s$ cannot
be dyadic-free. This includes essentially
4-connected planar graphs ($s=2$). For that special case a direct
published input also suffices. Fabrici, Harant, Mohr and Schmidt,
[Longer cycles in essentially 4-connected planar graphs](https://doi.org/10.7151/dmgt.2133),
Theorem 1, give circumference at least $3(n+2)/5$, violating (P)
after opening one edge.

## Recursive use of Tutte paths

We invoke D. P. Sanders,
[On paths in planar graphs](https://doi.org/10.1002/%28SICI%291097-0118%28199704%2924%3A4%3C341%3A%3AAID-JGT6%3E3.0.CO%3B2-O),
*Journal of Graph Theory* **24** (1997), 341–345, in the form stated
as Theorem 2 and proved constructively by Schmid and Schmidt in
[Computing Tutte Paths](https://arxiv.org/abs/1707.05994), Theorem 3.
In a 2-connected plane graph one can prescribe two distinct endpoints
and an outer edge of a Tutte path. Each component after deleting
the path has at most three neighbors on it. We choose the outer face
to contain the prescribed edge. As our paths will have at least four
vertices in a 3-connected graph, each such component has exactly
three neighbors.

In a 3-connected planar graph deleting three vertices leaves at most
two components. Otherwise contracting three such components yields a
$K_{3,3}$ minor since all must touch all three deleted vertices.
For a component $U$ on one side of a three-vertex cut $S$, form
the graph on $U\cup S$ induced from the original graph and complete
$S$ to a triangle. This graph is planar by contracting the opposite
component to a star center, retaining one edge to each vertex of
$S$, then replacing the star by a triangle in its plane neighborhood
and suppressing duplicates. It is 3-connected by shortcutting excursions
outside $U\cup S$ after any two deletions.

Start a rooted tree at the whole graph. Choose a Tutte path prescribing
an edge and two endpoints disjoint from it, so its order is at least
four. The child sets are the components left by deleting the path,
keeping only those of order at least $s$. At a nonroot node $U$
with boundary $S=\{a,b,c\}$, use the completed planar graph just
described. Prescribe endpoints $a,b$ and an edge $cz$ for $z\in U$.
The path contains all three boundary vertices and at least one
interior vertex. Again keep the components of order at least $s$.
Each such component is a side in the original graph, since all its
neighbors are the same there as in the completed graph. In particular
each child's boundary lies on its parent's path. This recursion
strictly reduces order.

At a node write $p$ for the order of the path including any boundary
and $t$ for the number of its vertices in the node's interior, counting
the entire root as interior. Thus $p\le4t$. There are at most $2p$
components before the size cutoff. Contract the components, delete
path-to-path edges and suppress parallel edges. If there are $b$
components, the resulting simple bipartite planar graph has $3b$
edges, so $3b\le2(p+b)-4$. The path interior together with all discarded
components therefore accounts for at most $(1+8s)t$ vertices. These
accounts partition the graph. In particular
$$
                    n/(1+8s)\le\sum t\le n .
$$
Deleting each path's boundary leaves at most four disjoint paths
in the original graph, containing all $t$ interior path vertices.
Across all nodes these families are disjoint.

## Why the tree must have many leaves

The number of nodes cannot be $o(n)$ on any subsequence. Otherwise
the preceding paths contradict (P) by the small-path discard above.
Suppose the leaf count is $o(n)$ on a subsequence. There are at most
as many branching nodes as leaves. Thus linearly many nodes have
one child, and the maximal runs of consecutive such nodes number
$o(n)$, since the sum of child counts over branching nodes is at
most twice the leaf count. Exclude the root from runs.

For a run of $k$ one-child nodes $U_1,\ldots,U_k$, append the child
$U_{k+1}$ of the last node. Write $S_i$ for their respective three
neighbors. These sets may overlap. We have
$$
             U_{i+1}\subset U_i,\qquad S_{i+1}\subset U_i\cup S_i .
$$
At least one vertex of $S_{i+1}$ is in $U_i$, by connectivity of
$U_i$. Such a vertex belongs to none of $S_1,\ldots,S_i$.

By 3-connectivity and Menger there are three disjoint paths from
$S_1$ to $S_{k+1}$, allowing common terminals as singleton paths.
All interior vertices are in $U_1\setminus U_{k+1}$ since the
paths exhaust both boundary sets at their endpoints. Every path
meets every $S_i$. Indeed it starts outside $U_i$ and ends in
$U_i\cup S_i$. Hence the union uses all three vertices of every
$S_i$, covering at least $3+k$ distinct vertices. Delete both terminal
sets to obtain at most three paths in $U_1\setminus U_{k+1}$ covering
at least $k-3$ vertices. These differences for different runs are
disjoint by the nesting of the tree, even for runs separated by a
single branching node. This gives $o(n)$ paths covering a positive
fraction, again impossible.

Thus there are linearly many leaves. They are disjoint and eventually
all nonroot. At least half have bounded order since their orders sum
to at most $n$. Their opposite sides have unbounded order uniformly
on this bounded subfamily. This proves the theorem.

The constants may depend on $s$. The argument does not rule out nested
populations of three-vertex cuts at successively larger scales.

## Nesting under bounded degree

By [the planar count](CORE.md) and the stability of (P), it applies
to planar sequences of 3-connected graphs that are dyadic-free
after deletion of at most three edges. Fix a degree bound
and $s,b,h\ge2$. Then any sufficiently large 3-connected planar
dyadic-free graph with that degree bound must have linearly many
disjoint configurations of the following kind. Each is a full rooted
$b$-ary tree of height $h$ of cut sides, with root of bounded order
and all sides of order at least $s$. Each child **including its three
neighbors** lies in the parent interior. Siblings including their
neighbors are disjoint, as are distinct roots including their neighbors.

Indeed for every fixed $t$ all sufficiently large sides contain $b$
such disjoint child sides of order at least $t$. Otherwise take a
sequence of offending sides of increasing order and complete each
boundary triangle. These are 3-connected planar graphs with degree
bound raised by at most two. Deleting the added edges restores a
dyadic-free subgraph. Apply (P) and the theorem, choosing disjointness
including neighbors. At most three selected configurations touch the
triangle. Each other one is an actual side with exactly the same
neighbors in the original graph. This proves the uniform threshold
for children. Starting with $t=s$, iterate that threshold $h$ times,
increasing it if necessary so it never decreases. Use the theorem on
the original graphs with the final threshold to supply the roots and
then choose children recursively in the original graph. No added edges
accumulate.
