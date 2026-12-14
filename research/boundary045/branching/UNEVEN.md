# Binary branching of arbitrary shape and unequal terminal costs

Here is a family in which one can bypass the obstruction
to cheap **ordered** travel in the
[binary-tree control](../../boundary044/tests/README.md).
We use a single cycle, changing how many leaves it visits.
The shape of the tree, the matching permutations and the
graphs used at the leaves can all vary.

Fix an order bound $b$. Use any finite rooted full binary
tree. At each internal node put three distinct independent
vertices labelled $1,2,3$. Each tree edge between internal
nodes is a perfect matching, with an arbitrary permutation
of the three labels. Each leaf is one of the following.

* A finite simple 2-connected graph of order at most $b$
  having three distinct ports of degree two and every other
  vertex of degree three. Match the ports to the three
  vertices of its parent in any order.
* A single vertex adjacent to all three vertices of its
  parent, called a trivial leaf.

Use disjoint vertices at different nodes. The three root
vertices may serve as ports for attachment to anything else.
This is the binary substitution using $K_{3,3}$ with one
vertex removed and the other two vertices on its side
replaced by the children.

**Theorem.** For fixed $b$ there is a bound on the number
of leaves if this graph contains no simple dyadic cycle
(length a power of two at least four). Neither balanced
branching nor a bound on the ratio of the two child orders
is required. In particular there is a bound on the order
of the whole substitution. This concerns the stated internal
node. The [second theorem](#other-cubic-cores) treats a
different class of internal nodes.

## Removing trivial choices

Assume the graph is dyadic-free. Two trivial leaves cannot
have the same parent, by a square. They cannot have parents
at tree distance two either. Follow two distinct labels
through the two matching steps between those parents,
joining their ends via the trivial leaves. This is a simple
cycle of length eight, regardless of the permutations.

Delete the trivial leaves from the tree, leaving each
internal node with one or two children. Every chain of
unary nodes has length at most two by the distance-two
test on its first and third nodes. Thus with $m$ remaining
leaves there are $m-1$ binary nodes and at most $2(2m-1)$
unary nodes, by suppressing unary chains, including an
initial one. It suffices to consider $m$ arbitrarily large.
Discard the initial unary chain and root the construction
at the first binary node. All $m$ leaves remain beneath it.

## A center for each leaf spectrum

Count **vertices** on each passage, including both ports.
The vertex counts of adjacent traversed pieces simply add,
because matching edges identify no vertices. In a leaf let
$A\subseteq\{1,\ldots,b\}$ be the set of possible counts
for simple paths between a specified pair of ports. By
the [marked terminal lemma](../../boundary040/minimum/MARKED.md)
the gcd of the differences of $A$ divides two. Indeed
there is only one degree-two vertex other than the two
specified poles, the completion is 2-connected, 4 and 8
are excluded, and a 2-connected leaf is not a single
path. Switching from edges to vertices preserves differences.

For each such set $A$ there are two lists of the same
positive size $q_A$ with entries from $A$ and sums $c_A$
and $c_A+2$. Express two as an integer combination of
differences, exchanging their order for negative coefficients.
Use the center
$$
                    u(A)=(c_A+1)/q_A\in[1,b].
$$
Fix these data once for the finitely many spectra, and
write $q=\max q_A$. A group of $q_A$ leaves of type $A$
can realize its center total minus or plus one.

In a bipartite leaf all three ports are in the same part.
Equating the two degree sums shows that the difference of
the numbers of ports in the two parts is divisible by three,
and their sum is three. Hence every passage has odd order.
In a nonbipartite leaf either parity is available. Use two
vertex-disjoint paths from the two ports to an odd cycle,
allowing trivial paths, by Menger and 2-connectivity. Trim
at first contact and take the two arcs of different parity.

## Traversing a selected subtree

Select a nonempty subset of leaves below each root child.
Keep the union of their paths to the root in the tree.
We construct a simple cycle through exactly these leaves.
At the root use labels 1 and 2. Join them via one child and
return via the other. At any selected nonroot node a traversal
must connect a prescribed unordered pair of distinct ports.
Matching permutations transport the pair in either direction.

* With just one selected child, go directly through that
  child on the same pair, transported by its matching.
  This uses two vertices at the current node.
* With two selected children and input pair $\{i,j\}$,
  use the third label $h$ as intermediate. Visit one child
  on $\{i,h\}$ and the other on $\{h,j\}$. Either assignment
  of children is possible. This uses three vertices here.

The two child graphs are disjoint, and the intermediate
vertex is used just once. Induction gives simple passages
and a simple cycle for every assignment and every selection
of the leaf paths.

Give a traversal its score by using $u(A)$ at each leaf
and the actual numbers of used vertices at internal nodes.
Independently at each nonroot two-child choice use a fair
coin for assigning the children. The root always contributes
two and specifies fixed pairs at both of its children.

For a selected subtree below the root let $f$ be its
expected score as a function of its input pair. We claim
that its oscillation, the maximum minus the minimum, is
at most $b$ **independently of the number of leaves**.
This holds at leaves, and a unary step just permutes the
three arguments and adds two. At a binary step each child
sees a uniform choice of the two pairs *other* than the
input pair before transport. Changing the input pair leaves
one of those two options unchanged. Thus each child's
expected contribution changes by at most half its oscillation.
Adding the contributions proves the claim.

For any fixed input, the variance of the score is at most
$b^2$ times the number of nonroot binary choices below and
including that node. Indeed, condition on the current coin.
The two child scores are then independent, and the difference
of the two conditional means is at most $2b$ by the
oscillation bound. The variance of the conditional mean is
at most $b^2$. Apply the variance decomposition inductively.
With $k$ selected leaves the entire cycle score therefore
has variance at most $kb^2$.

## Varying the number of leaves

Any descendant subtree of the tree remaining after removal
of the trivial leaves contains a leaf at distance at most
$3\lceil\log_2 m\rceil+2$ from its root. After suppressing
the unary chains this follows by counting descendants to
the first leaf level, and each suppressed edge costs at
most three original edges.

Initially take a closest leaf beneath each root child.
Subsequently choose any not yet used child of a selected
node and add a closest leaf in that child's subtree.
Continue until all $m$ leaves are selected. Write $W_k$
for the expected score with $k$ leaves. We have
$$
                W_2=O_b(1+\log m),\qquad
           |W_{k+1}-W_k|=O_b(1+\log m).
$$
In fact only one former unary node becomes binary. Its
old child receives a possibly different input, changing
the expected contribution by at most $b$ for each fixed
incoming pair. The new branch contributes at most $b$
plus two per internal node along its short path. The
changed node itself adds one. All choices above this
node have exactly the old distribution. This is why
unequal costs and arbitrary permutations do not yield
large jumps even if the old child is much larger.

Let $P$ be the largest power of two at most $m$. For
large $m$ one has $W_2<P\le W_m$, so at the first
crossing of $P$,
$$
             k=\Omega_b(m/(1+\log m)),\qquad
             |W_k-P|=O_b(1+\log m).
$$
No monotonicity is needed. By the variance bound one can
fix the coin choices so the resulting score $w$ satisfies
$$
                   |w-P|\le b\sqrt k+O_b(1+\log m)=o(k).
$$

## Realizing the exact integer

If there is any selected nonbipartite leaf, reserve one to
choose the parity. Group the others by their actual spectra
at the assigned port pairs, into groups of $q_A$ equal-type
leaves. Fewer than $q$ remain per type. Thus there are
$l\ge(k-1)/q-2^b$ full groups. Choose arbitrary passages
in the leftovers, and set the reserved parity, if needed,
so that the cycle has even order. When all selected leaves
are bipartite the parity is already even. In that case
the leaves contribute $k$ modulo two and the internal
nodes contribute $k-2$ modulo two, from the nonroot
binary choices.

All unused freedom in the groups is independent. Their
two sums have equal parity and differ by two around their
center. Changing from scores to actual orders in all
leftovers and the possible reserved leaf changes the
center by only $O_b(1)$. The realized orders are therefore
an interval of step two centered at $w+O_b(1)$ with
half-width $l=\Omega_b(k)$. Since $P$ is even and within
$o(k)$ of $w$, the interval contains $P$ for large $m$.
This is the required simple dyadic cycle, a contradiction.

## Other cubic cores

**Second theorem.** Fix a bound $b$ on all core and leaf
orders. Use arbitrary finite rooted trees with one or two
children per internal node. At such a node take a simple
cubic 3-connected graph $Q$ of order at most $b$ in which
every cut of three edges isolates a vertex. Choose a top
vertex $v$ and one vertex for each child, all pairwise at
distance at least three. Delete $v$, keeping its neighbors
as the three ports. Replace each chosen child vertex by its
descendant graph, matching its former neighbors to the three
child ports in any order. All unchosen vertices remain as
single vertices. Use leaves of the nontrivial kind above,
requiring also that adding one vertex adjacent to their
three ports makes them 3-connected. Different nodes may
use different graphs and different attachment permutations.

There is a bound depending only on $b$ on the order of such
a substitution if it is dyadic-free. The distance hypothesis
provides room to change the passages at children. The proof
permits arbitrarily unbalanced growth, including chains of
one-child substitutions.

Every subtree is 2-connected, with exactly its three ports
of degree two, and has a 3-connected completion by adding
a vertex there. Indeed use the [cubic gluing argument](../../boundary044/tests/README.md#three-copies-of-the-binary-tree)
on the completed graphs. The port vertices at the top of
each core survive by the distance condition.

### Freedom to route through the chosen children

In $Q$ the deletion of three vertices can only separate
off singletons. To see this, every component after a
separating triple touches all three vertices. With three
components the nine available incidences are exhausted
and each component has just three outgoing edges. With
two components, put each deleted vertex with the side to
which it has more neighbors. If there is an edge within
the triple, its two ends each have a tie and we put them
on the same side. There is at most one such edge, since
every deleted vertex sees both components. The resulting
cut has three edges. In particular there cannot be two
nonsingleton components. Every singleton has all three
deleted vertices as neighbors.

Suppose an unordered input pair $x,y$ of ports at the
node is prescribed. We may select either one child or
both children to visit. For each such selection, there
exist two $x$–$y$ paths in $Q-v$ that visit exactly the
selected child vertices among the designated ones, and
that induce **different** incident pairs at *each* selected
child. Ordinary unchosen vertices can be used freely.

For one selected child $u$ delete also the other child
vertex $w$ if present. The graph is still 2-connected,
since a further separating vertex would require a singleton
adjacent to both $v,w$, impossible. Every edge at $u$
survives. In a 2-connected graph every edge is on a simple
$x$–$y$ path, by adding $xy$ if necessary, taking a cycle
through the two edges and opening at $xy$. For the edge
$xy$ itself the assertion is immediate. Thus more than
one incident pair at $u$ is possible.

For two selected children $u,w$, start with a simple
$x$–$y$ path in $Q-v$ through any specified edge at $u$.
If $w$ is missing, there is a fan of three disjoint arms
from $w$ to distinct points on that path in $Q-v$, sharing
only $w$ and stopping at their first path contacts. Indeed
after deleting up to two vertices other than $w$ it is
still connected to a surviving path vertex. For two
deletions this follows from the separating triple result.
The vertex $w$ cannot be a singleton, and the path contains
at least three vertices not adjacent to $v$, namely $u$
and its two neighbors on the path. At least one survives
and cannot be a singleton. The fan follows by Menger.
Two of its contacts are on the same side of the specified
edge. Substitute the corresponding detour through $w$,
retaining the edge. Hence all three incident edges at $u$
are possible while also visiting $w$, and conversely.
The bipartite graph of feasible pairs of transitions at
$u,w$ has at least two nonisolated vertices on each side.
It has two disjoint edges, since otherwise all edges
would share one endpoint. These give the required choices.

### Bounded chains between branchings

Mark a nonempty subset of the leaves. Assume every subtree
with no mark has order at most a fixed $B$. Keep the tree
of paths to marks. It has bounded runs of unary nodes,
with a bound depending only on $b,B$.

In fact follow any such run down the unique continuing
child. Each step has an upper triple of ports and a lower
triple consisting of the continuing child's ports. Use as
a piece the graph at that step including the upper triple,
all side subtrees, and the three matching edges to the
lower triple with their ends. Its order is bounded by
$b+B+3$. There are three disjoint paths between its
triples, each of length at least two. Use three internally
disjoint paths in $Q$ from $v$ to the continuing child
vertex, deleting those two vertices and adding the matching
edges at the lower end. Expand any visit to a side child
by a simple passage within it. The original distance at
least three gives the length bound.

Group consecutive steps in pairs, discarding a possible
final step. The resulting pieces have three disjoint
crossings of length at least four, and successive pieces
share exactly their common triple in vertices. Each interior
subset has all its outside neighbors in its piece, and if
nonempty has at least three by 3-connectivity of the
completed substitution. Indeed the exterior contains the
added top vertex outside the piece, so deleting at most two
neighbors in the piece could not separate the subset from
that vertex. The [chain theorem](../../boundary044/expansion/README.md)
now bounds the number of pieces since their average order
is bounded. This proves the claim.

### Passage scores on the marked tree

Assume first that all leaves are marked and the entire
substitution is bipartite. We also give the argument when
the marked leaves are all nonbipartite and every subtree
with no mark has order at most $B$. In either case write
$m$ for the number of marks. If $m$ is bounded, the unary
run bound bounds the number of nodes in the marked tree,
and the remaining subtrees have bounded order. So assume
$m$ is arbitrarily large.

Start at the first binary node of the marked tree. Use
a fixed simple cycle through its two chosen child vertices
in $Q-v$, possible by 2-connectivity. This determines
the two input pairs. Select marks starting with a closest
one under each of these children and adding the nearest
one in any unused branch of the marked tree incident to
a selected node. Every addition costs $O_{b,B}(1+\log m)$
new nodes, by the unary run bound and the binary tree count.

At each selected nonroot internal node fix two routes
as above for each input pair and selected set of children.
Choose one by an independent fair coin. Each child then
sees a uniform pair of possibilities among the three
port pairs. Passages through different children are
independent conditional on that choice. Count the ordinary
vertices used at the node, at most $b$, and the scores
of the selected children. No unselected child is visited.
At the marked leaves use the same centers $u(A)$ as before.

The oscillation of the conditional expected score over
input pairs at a node with $k'$ selected leaves below it
is at most
$$
                          b(2+\log_2 k').
$$
At a leaf it is at most $b$. Changing the input can cost
at most $b$ here, plus half the sum of child oscillations,
since any two two-element subsets of the three possible
port pairs intersect. This proves the bound for unary
nodes. For two children use
$(\log_2 k_1+\log_2 k_2)/2\le \log_2(k'/2)$ for their
respective leaf counts.

Consequently an addition changes the expected cycle
score by $O_{b,B}(1+\log m)$. At the former unary node
the old child's expected score changes by at most its
oscillation, and only the short new branch and at most
$b$ local vertices remain to charge. At each coin the
conditional means for its two outcomes differ by at most
$b$ plus the sum of child oscillations. The same variance
decomposition as before thus costs $O_b((1+\log m)^2)$
per selected node, at most
$O_{b,B}(k(1+\log m)^3)$ in total for $k$ selected leaves.
Here the number of selected nodes is bounded by the sum of
the sizes of all additions.

Cross the largest power of two at most $m$ as before,
starting at expected cost $O_{b,B}(1+\log m)$ and ending
at cost at least $m$. At the crossing $k=\Omega_{b,B}(m/(1+\log m))$.
The score can therefore be fixed within $o(k)$ of the power,
by the variance bound. All selected leaf passages are
independent. The same grouping into $q_A$ equal spectra
gives the step-two interval of linear width about this
score, with the same bounded error. Parity is automatic
in the bipartite case, and otherwise any one marked leaf
can set the parity. This proves both cases.

### Reduction to the two parity cases

The bipartite case just proved bounds every bipartite
subtree by a constant depending on $b$. In a nonbipartite
substitution replace each inclusion-minimal nonbipartite
subtree by a single marked leaf retaining its entire
graph and its three ports. Its children, if present,
are bipartite, so its order is bounded in terms of $b$.
It has the required 3-connected completion. All remaining
subtrees with no mark are bipartite, hence of bounded
order too. The second case applies with the enlarged
fixed leaf bound. The graph itself has not changed, proving
the second theorem.

## Removing the distance condition altogether

There is a stronger result using the
[path-packing theorem](../../boundary044/speed/PATHS.md).
The two direct arguments above give explicit ways of varying
the number of leaves in their respective settings. Here we
instead force a positive fraction of the graph onto **one**
simple path.

**Third theorem.** In the second theorem the distance
condition may be dropped entirely. The top vertex and the
one or two vertices designated for children need only be
distinct. We may also use a single unexpanded vertex as a
leaf, with its three incidences serving as ports. With the
same bound on core and nontrivial leaf orders, dyadic-free
substitutions still have bounded order.

To specify the convention when neighboring sites are both
expanded, keep one edge for each original edge of the core,
using the assigned port whenever its endpoint was replaced.
An edge incident with the deleted top supplies a port of
the substituted graph at its other end, using the same
rule. In particular the three ports remain distinct at every
nontrivial node. The completed graph is cubic 3-connected
by the same gluing argument as before.

### Passing both sites without spacing

Let $x,y$ be two neighbors of the top $v$. In $Q-v$ there
is a simple $x$–$y$ path visiting both specified sites
$u,w$. The assertion for one site is immediate by
2-connectivity, which also handles either site coinciding
with $x$ or $y$. For $Q=K_4$ the triangle suffices and for
$Q=K_{3,3}$ one can use all five vertices of $Q-v$, in
alternating order with the required ends.

Otherwise $Q$ has no triangle, since a triangle would have
three outgoing edges and its complement would contain more
than one vertex. In the separating triple argument above,
every disconnection now leaves exactly one singleton and
one nonsingleton component. Indeed three components would
all be singletons, giving $K_{3,3}$, and with two components
at least one is a singleton while both cannot be singletons
since the order of a cubic graph is even.

When neither site is $x,y$, choose the names so $w$ is
not adjacent to $v$, possible because there is just one
other neighbor. Take a path from $x$ to $y$ through $u$.
If it misses $w$, we claim that in $Q-v$ there is a fan
from $w$ to three distinct positions on this path. The
path has at least three vertices. After two deletions
avoiding $w$, any separated singleton is a neighbor of $v$,
so it cannot be $w$. If at least two path vertices survive,
one is accessible. The only possible obstruction is when
the path consists of $x,u,y$ and just one survives as a
singleton. A surviving end would have to be adjacent to
the other end, impossible by absence of triangles through
$v$. If only $u$ survives and is isolated, it is adjacent
to $v$ and $x$, again a triangle. This proves the claim
by Menger. Two fan contacts are on one side of $u$ on the
path, allowing $u$ itself as an endpoint. Insert their
detour through $w$ while keeping $u$.

### A spanning choice on the tree of cores

Prescribe any pair of top ports. Use the preceding passage
recursively at every internal node. Each selected child
receives the two incidences used by the passage, including
the incidence toward the deleted top when that child is
an endpoint. In each nontrivial leaf take any simple
path between the assigned ports, and in a singleton leaf
use the vertex itself. This gives one simple path by
substitution, since no child is visited twice. It uses at
least one vertex per leaf and one ordinary vertex per
unary node, as at most one of the two end sites was
expanded at a unary node. There are fewer binary nodes
than leaves. Hence for $s$ total nodes the path has order
at least $s/2$, while the graph has order $n\le bs$.

### The hypotheses of path packing

Here and below these substitutions are uniformly hyperfinite
under a bound on core orders, even allowing more than two
children at a node. For a direct verification work with
the physical vertices of the final graph. Assign each
vertex to the node at which it was left unexpanded. Each
node receives at most $b$ vertices. The vertices assigned
to any descendant subtree have at most three outgoing
edges, even if an edge skips many nodes through substitutions
at neighbors of successive top vertices.

For any integer $K$ split the rooted tree into connected
parts. Working upward, whenever the total remaining weight
in a descendant subtree is at least $K$, take it as one
part and cut it from its parent. Its weight is at most
$b+bK$ since the number of children is at most $b$ and
each remaining child has weight below $K$. The possible
last part at the top has weight below $K$. Each cut
tree edge separates at most three physical edges across
its original descendant boundary. Deleting both ends of
those edges for all cuts costs at most $6n/K$ vertices and
leaves components of order at most $b+bK$.

For order at least four, adding missing edges to make the top ports a triangle
gives 3-connectivity. After at most two deletions shortcut
any excursions through the added top vertex of the cubic
completion using the surviving ports. The original graph
has bounded degree. Thus an unbounded sequence of
dyadic-free substitutions would satisfy the sequential
hypotheses of the path-packing theorem while admitting
paths of order at least $n/(2b)$. This is impossible.

### A consequence for general branching

In the same bounded-order substitutions allow any number
of sites per core. Fix any integer $K\ge1$, call a child
large when its descendant graph has order greater than
$K$, and call a node obstructed if **some** pair of top
neighbors cannot be joined in the core minus its top by
a simple path visiting all its large child sites. Thus
each obstructed node has at least three large children.

In any unbounded sequence of dyadic-free substitutions
there must be $\Omega_{b,K}(n)$ obstructed nodes. For
otherwise pass to a subsequence with $o(n)$ of them.
Keep the rooted tree of nodes of descendant order greater
than $K$. Every omitted child subtree has order at most
$K$, so each retained node accounts for at most $b+bK$
physical vertices counting its omitted children. There
are at least $n/(b+bK)$ retained nodes.

Start at the original root, prescribing any port
pair. At every unobstructed node that a path enters, take
a passage visiting every large child, expanding any visited
small child by a simple path. At an obstructed node just
interrupt the path, making both incoming incidences loose
ends, and start separately in each large child with arbitrary
ports. More formally, first substitute paths in the abstract
tree while leaving each first obstructed site as a **single
placeholder vertex**. A placeholder reached from an upper
component is visited at most once. Delete these placeholders
and their incident path edges. Keep the resulting nonempty
path segments, including single vertices. Independently use
the same construction below each obstructed node in its
large children. Each new root uses just two of the three
ports of its own descendant graph, without using an edge
to its parent. The segments are actual disjoint paths since
each retained edge joins unchanged physical incidences.
Their total number is at most one plus $(b+1)$ times the
number of obstructed nodes.

At least a fixed positive fraction of the retained tree
nodes have at most one large child, since there are fewer
nodes with two or more children than leaves. At each such
internal node a real vertex is used by the chosen passage,
either an ordinary vertex or one from an expanded small
child, as at most one end site is large. At each retained
leaf of the original tree a real passage is used as well.
These counted vertices are distinct and survive deletion
of placeholders. Thus $o(n)$ disjoint simple paths cover
$\Omega_{b,K}(n)$ vertices, again contradicting path packing
after discarding the short paths. This proves the claimed
obstruction. It leaves open trees with a positive density
of these failures at every fixed cutoff.

## Arbitrary branching gives a polynomial number of cheap changes

Allow **any** number of children, at any distinct sites
other than the top, still with cubic 3-connected cores
of bounded order whose three-edge cuts all isolate a
vertex. Keep the leaf hypotheses of the third theorem.
There is a conclusion even if no path can visit all the
children of a node. Use $b\ge4$ as a common order bound,
put $D=b-1$ and $\alpha=\log_D 2$.

**Fourth theorem.** In any such dyadic-free substitution
of sufficiently large order $n$ there is a family of simple
cycles of lengths
$$
                   a,a+2,\ldots,a+2k,\qquad
      a\text{ even},\qquad k=\Omega_b(n^{\alpha^2}),
                      \qquad a=O_b(k).
$$
The $k$ increases are independent, each using only a bounded
number of disjoint leaves of bounded order. All vertices
used by the family together number $O_b(k)$. This gives
linear cost in the number of changes on **one cycle**.
It gives no ordered family of inexpensive closing paths.

### A uniform bound on unary runs

Absorb every singleton leaf as an ordinary vertex of its
parent core. A node left without children is itself an
allowed nontrivial leaf, namely $Q-v$. We may disregard
the case of a single vertex overall.

There is a bound $h_b$ on the length of any run of nodes
with just one child. Indeed take $h\ge2$ consecutive such
nodes. Temporarily substitute a single placeholder vertex
at the last continuing child, and add back the top vertex
at the first node. This gives a cubic 3-connected graph by
gluing. Delete both the top vertex and the placeholder,
leaving a graph $G$ with between $2h$ and $bh$ vertices.
It is a subgraph of the original substitution, hence
dyadic-free. This holds even if an edge from the added
vertex to the placeholder passes straight through all
the intermediate substitutions. The graph obtained from
$G$ by making the surviving neighbors of the two deleted
vertices one clique is 3-connected. Indeed shortcut every
excursion through the removed vertices in any path in
the completed graph after up to two further deletions.
At most six vertices take part in the clique.

The graphs $G$ are uniformly hyperfinite by the same
tree splitting as above. It applies also to the original
truncations with the placeholder, whose orders are just
one greater, and then restricts to the surviving vertices.
Before deleting the placeholder take a path through it
between two top ports using the single-site passage at
every step. Each unary node contributes at least one
ordinary vertex. Removing the placeholder leaves at most
two paths with total order at least $h$. Unbounded $h$
contradicts [path packing](../../boundary044/speed/PATHS.md).
This proves the uniform bound.

In particular every descendant subtree with $m$ leaves
has physical order $O_b(m)$. The nodes with at least two
children number at most $m-1$, and reinstating all unary
chains increases the count by a bounded factor. The same
estimate holds in any traversal in which every visited
node with at least two children sends the traversal to
at least two children and every visited unary node sends
it to its child. If it visits $l$ leaves it uses at most
$O_b(l)$ vertices, counting even all alternative passages
within those leaves.

### Following two large branches

At each node with at least two children choose the two
with most descendant leaves. For every prescribed port
pair, use the passage visiting both sites proved above.
It may visit more children too. Continue recursively in
**all** children that it visits. At a unary node require
a visit to its child. At leaves just specify the pair
of ports, leaving the choice of passage for later.

If there are $m$ leaves below a node, this traversal
visits at least $m^\alpha$ leaves, for every input pair.
For the induction it suffices to check
$$
                    m_1^\alpha+m_2^\alpha\ge m^\alpha
$$
where $m_1\ge m_2$ are the two largest counts. Indeed
$m\le m_1+(D-1)m_2$. For $t=m_1/m_2\ge1$,
$(t+D-1)^\alpha-t^\alpha$ is nonincreasing and equals
one at $t=1$. A unary step incurs no loss.

For a cycle begin at the first node with two or more
children, after dropping any initial unary chain. Take
a cycle in its core minus the top through the two chosen
sites, possible by 2-connectivity. Apply the traversal
rule in each child it visits. Thus with $m$ leaves in
the entire tree there are $l\ge m^\alpha$ visited leaves
on a single simple cycle, with all passages through the
visited leaves still independent. When the substitution
is bipartite the proof can already finish by grouping
these leaves by spectrum as in the first theorem.

### Obtaining even parity at controlled cost

For the general case follow the child of greatest leaf
count at each step, starting at the cycle's initial node.
This route lies in the visited tree. Stop at the first
subtree $U$ with leaf count $u\le m^\alpha/4$. Since
the preceding count is greater and the step loses at
most a factor $D$, for large $m$ we have
$$
          \frac{m^\alpha}{4D}<u\le\frac{m^\alpha}{4}
                                    \le\frac l4 .
$$
The physical order of $U$ is $O_b(u)$ by the unary bound.
The cycle enters it in a single passage.

If $U$ is nonbipartite, use the whole subtree for setting
the parity at its two prescribed ports. Its graph is
2-connected and both parities are possible by the
odd-cycle argument. The other visited leaves number at
least $3l/4$. Group these by spectrum as before, each full
group giving a choice of two totals differing by two, with
at most a bounded number of ungrouped leaves. Fix all
ungrouped choices, then fix a passage in $U$ giving even
parity. There are $\Omega_b(l)$ groups and all available
vertices together number $O_b(l)$, including the entire
reserved $U$.

If $U$ is bipartite, work entirely inside $U$ instead.
The cycle construction there visits $l'\ge u^\alpha$
leaves. Group them in the same way, with parity automatic.
There are $\Omega_b(l')$ groups and the available vertices
number $O_b(l')$. In both cases $m=\Omega_b(n)$, so
the stated exponent $\alpha^2$ follows.

## Controlling parity by port distances

**Fifth theorem.** Under exactly the hypotheses of the
fourth theorem one can improve its exponent $\alpha^2$
to $\alpha=\log_{b-1}2$. The same independence and total
vertex bounds hold.

Use the notation of the fourth theorem, in particular $m$
for the full number of leaves after absorbing singletons.
We give a way of keeping a particular nonbipartite subtree
as the parity adjustment without spending its full order.

### A large distance in a bipartite subtree suffices

Suppose some bipartite descendant subtree has two ports
$x,y$ at distance at least $m^\alpha$ in that subtree.
There is a simple cycle there through those ports, by
2-connectivity. We show how to choose such a cycle to use
only $O_b(1+l)$ vertices, where $l$ is the number of leaf
passages, even counting all the vertices of these leaves.

Start at the lowest common ancestor of the two nodes
where $x,y$ were left as physical vertices. For sufficiently
large $m$ this ancestor cannot itself be a leaf, since
then the distance would be below $b$. In its core minus
the top take a simple cycle through the two sites for
$x,y$. Each site is the ordinary vertex itself or the
child site in whose subtree it lies. They are distinct by
the choice of ancestor. Below this initial cycle each
visited child receives a port pair and at most one physical
vertex that its passage must retain.

At a visited internal node with a required vertex in a
child, insist on visiting that child and, if possible,
one other child. When the required vertex is ordinary,
insist on that site and one child site. Without a required
vertex insist on two children if available and otherwise
the sole child. These requests all work by the two-site
lemma. Expand every visited child. At a leaf retain the
required vertex if present, possible by 2-connectivity.
Thus the constructed simple cycle still contains $x,y$.

Except for the initial cycle and at most two nodes where
a required ordinary vertex occurs, each visited branching
node visits at least two children. Every visited unary
node below the initial cycle visits its child. The unary
bound now gives the asserted $O_b(1+l)$ estimate by
counting nodes in this traversal tree, allowing the
initial cycle to have no children. Since the distance
is at least $m^\alpha$, there must be $\Omega_b(m^\alpha)$
leaf passages. We can keep the at most two required leaf
passages fixed and group all others by spectrum as before.
Parity is automatic. This proves the fifth theorem in
this case.

### A minimal nonbipartite subtree

Thus assume all port distances in all bipartite descendant
subtrees are below $m^\alpha$. If the whole tree is
bipartite, the two-largest-children construction in the
fourth theorem already suffices. Otherwise choose an
inclusion-minimal nonbipartite descendant subtree $Z$.
For **any** port pair of $Z$ there are simple passages
of both parities using together $O_b(m^\alpha)$ vertices.
Indeed both parities exist by 2-connectivity and the odd
cycle argument. Each such path can be viewed as a core
passage with a single passage in each visited child.
To justify this even at endpoint sites, temporarily complete
$Z$ by its top vertex and close the path through that
vertex. Each child has a three-edge boundary, of which
the cycle uses either zero or two edges. Hence each visited
child is traversed exactly once. Replace each child
passage by a shortest one between the same ports. All
children are bipartite, so parity is unchanged, and the
distance bound proves the cost estimate. If $Z$ itself is
a leaf the estimate holds directly.

If $Z$ contains at least $m/2$ leaves, it has a bipartite
child with at least $m/(2D)$ leaves for large $m$. Work
inside that child by the fourth theorem's bipartite
construction to get the required exponent. In the other
case start a cycle at the first branching node, which is
a strict ancestor of $Z$. Require a visit to the child
toward $Z$ and also to a sibling of greatest leaf count.
On the route toward $Z$ impose these same two requests
at each branching node, and continue toward $Z$ at every
unary node. Use the two-site lemma for passages, and
2-connectivity for the initial cycle. Traverse all other
visited subtrees by the two-largest-children rule.

If $m_i$ denotes the number of leaves in the greatest
sibling at branching step $i$, the disjoint sibling
subtrees together satisfy
$$
        \sum_i m_i\ge\frac{m}{2(D-1)}.
$$
Indeed the leaves outside $Z$ are accounted for by all
the siblings at these steps, at most $D-1$ per step.
Thus the visited leaves outside $Z$ number
$$
      l\ \ge\ \sum_i m_i^\alpha
              \ \ge\ \Big(\sum_i m_i\Big)^\alpha
              \ =\ \Omega_b(m^\alpha).
$$
Treating $Z$ as one extra leaf, the traversal again costs
$O_b(1+l)$ outside $Z$. Group the $l$ leaves by spectrum,
fix the leftovers, and set parity using the two passages
in $Z$ whose combined cost is $O_b(m^\alpha)=O_b(l)$.
This gives $\Omega_b(l)$ independent changes of size two
on one even cycle, proving the improved estimate. The
ratio of starting length to number of changes is still
uncontrolled beyond a constant depending on $b$.
