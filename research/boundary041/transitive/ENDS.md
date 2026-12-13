# Ends, external boundaries and small separators

Let $G$ be an infinite connected locally finite simple graph.
A ray is a one-way infinite simple path. Two rays represent
the same end if, after deletion of any finite vertex set,
their tails belong to the same component. For a set $A$ write
$\partial A$ for the vertices **outside** it with a neighbor
in it. Vertex amenability means
$$
              \inf_{0<|A|<\infty}\frac{|\partial A|}{|A|}=0.
$$

We prove the following elementary facts.

* If $G$ is amenable and has finitely many vertex orbits,
  it has at most two ends. In particular no finite vertex
  deletion leaves three infinite components.
* If $G$ is vertex-transitive of degree at least three, then
  every nonempty finite set has at least three external
  neighbors. This assertion does not need amenability.
* With both hypotheses and vertex-transitivity, there is no
  cut vertex. A separating pair leaves exactly two components,
  both infinite, and can occur only in the two-ended case.

## Counting separating balls

Suppose there are at most $t$ vertex orbits. The graph of orbits,
joining two orbits when some edge runs between them, is connected.
Every vertex in an orbit has a neighbor in each adjacent orbit,
by applying an automorphism to an edge. Thus every vertex is
within distance $t-1$ of any specified orbit. In particular
there is a finite degree bound. Write $b_j$ for the maximum
order of a closed ball of radius $j$.

If there are three distinct ends, take one ray representing
each. For each pair a finite set separates their tails.
The union leaves at least three infinite components. Conversely
any three infinite components after a finite deletion contain
rays representing different ends. An infinite connected locally
finite graph contains a ray by taking a breadth-first tree and
repeatedly choosing a child with infinitely many descendants.

Suppose a finite deletion leaves three infinite components.
The same holds on deleting any larger finite set. Indeed removing
finitely many vertices from one infinite connected component
leaves an infinite component, since only finitely many pieces
can be created by local finiteness. Enclose the original
deletion in a ball of radius $r$ about a vertex $v$. A ball
of this radius about any vertex of the orbit of $v$ has the
same separation property. It follows that for
$R=r+t-1$ **every** closed ball of radius $R$ separates at
least three infinite components.

Take any nonempty finite $A$. Select an inclusion-maximal
family of pairwise vertex-disjoint closed radius-$R$ balls
contained in $A$. Contract these connected balls simultaneously
in the whole graph, using a separate vertex per ball. Keep all
vertices of $\partial A$ as they are. Each contracted vertex
separates $\partial A$ into at least three nonempty groups.
Indeed upon deleting the corresponding ball, each of its
infinite complementary components has a vertex of $\partial A$.
To see this, start at the ball, take an edge to the component
and continue inside it to a vertex outside $A$, recording
the first vertex outside $A$. All other balls are connected
and disjoint from the deleted one, so their contractions cannot
join different components.

In the contracted graph take a finite tree connecting
$\partial A$, pruned so that all its leaves belong to
$\partial A$. Such a tree exists by connecting finitely
many vertices with finite paths, taking a spanning tree and
pruning. Every contracted vertex occurs in this tree and has
degree at least three, by the separation just proved. The
tree degree sum bounds their number by $|\partial A|$,
also when $\partial A$ is a singleton and there are none.

For a vertex of $A$ whose radius-$R$ ball is contained in
$A$, maximality gives a selected center within distance $2R$.
Every other vertex of $A$ is within distance $R$ of
$\partial A$. Consequently
$$
               |A|\le (b_{2R}+b_R)|\partial A|.
$$
This contradicts amenability.

## Finite sets in a vertex-transitive graph

Assume now vertex-transitivity and degree at least three.
Let $\kappa$ be the minimum of $|\partial A|$ over finite
nonempty sets. Choose a minimizer $A$ of smallest order.
For finite vertex sets $U,V$ we have
$$
    |\partial(U\cap V)|+|\partial(U\cup V)|
                        \le |\partial U|+|\partial V|.
$$
Indeed the closed neighborhood of a union is the union of
the closed neighborhoods, and for an intersection we have
containment in their intersection. Subtract the orders
of the sets themselves.

If two automorphic images of $A$ overlap, both their intersection
and their union have boundary at least $\kappa$. Equality must
hold in both terms. Minimality of $|A|$ forces the images to
coincide. Thus the images partition all vertices into finite
blocks, and the automorphisms preserving any one block act
transitively on its vertices. For the last assertion, any
automorphism taking one of them to another takes the block
to an overlapping image.

Suppose $\kappa\le2$. The simple graph of blocks joined by
edges of $G$ is infinite, connected and vertex-transitive,
so each block has at least two neighboring blocks. It has
exactly two since the boundary has order at most two.
Exactly one vertex of each neighboring block touches the
given block. By applying the same fact in the reverse
direction, **one edge** runs between any adjacent blocks.
Hence precisely two edges leave each block. Every vertex
of the block has the same positive number of edges leaving
it, so its order is at most two. A singleton would have
degree two. In a block of size two each vertex has one
edge leaving it and at most one edge inside. This contradicts
the degree assumption and proves $\kappa\ge3$.

## Combining the facts

If $G$ is also amenable, deletion of at most two vertices
cannot leave a finite component by the boundary inequality,
nor three infinite components by the end count. Thus any such
separation leaves exactly two infinite components.

If a cut vertex exists then every vertex is a cut vertex.
In the absence of any cycle the graph is a tree, and removing
one vertex gives at least three infinite components, impossible.
Otherwise take a simple cycle $C$. For each $v$ on it, the
vertices of $C-v$ belong to one component of $G-v$. Another
component is infinite, avoids $C$, and has no external neighbor
other than $v$. These components for different $v$ are distinct
components of $G-V(C)$, since each has a different nonempty
boundary. This gives at least three infinite components,
again impossible. Thus a separating pair is the only possible
cut of size at most two and forces exactly two ends.
