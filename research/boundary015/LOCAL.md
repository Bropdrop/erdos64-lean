# Every region needs short cycles or a large boundary

Use a [one-deficit minimum](../../docs/TERMINAL_SELECTION.md)
$B$ of order $n$. It is a nonempty finite simple graph of least
order with no simple dyadic cycle and total deficit
$\sum_v(3-\deg v)_+\le1$. Any counterexample to Erdős 64 would
ensure that such a minimum exists. It is connected by taking a
component. No upper degree bound will be used.

Put $C=9000$. There is an **absolute integer** $M>40$ with these
properties. Write $\partial U=N_B(U)\setminus U$ for the external
vertex boundary.

1. In **every** $U\subseteq V(B)$ choose the most vertex-disjoint
   cycles possible in $B[U]$, minimizing their total length among
   ties. Write $Z_U$ for the vertices of its cycles shorter than
   $M$. Then
   $$
                   |U|\le C(|\partial U|+|Z_U|).               \tag{1}
   $$
   In particular, at least $n/C$ vertices in every such optimal
   packing of $B$ are on short blocks. The large-block alternative
   with fewer than $n/(CM)$ blocks is impossible.
2. Choose **any inclusion-maximal** packing of cycles shorter than
   $M$, and let $W$ be its vertices. For every set $U$ disjoint
   from $W$,
   $$
                          |U|\le C|\partial U|.                \tag{2}
   $$
   Thus $|W|\ge n/(C+1)$, even if the packing is chosen greedily.
   The [attached trees](#trees-with-a-size-bound-in-distribution)
   may be chosen with an exponential tail for their **sizes**.

This is a written consequence of the [positive-density theorem](DENSITY.md),
the [exchange bounds](../boundary014/orders/README.md) and
the [computer-assisted forest proof](forest/README.md).
For context, see the [attribution in packet 011](../boundary011/README.md#relation-to-the-large-girth-report)
for the Nostos large-girth and packing results. We use neither
reported theorem here. The focus is the local boundary, arbitrary
maximal choices and the distribution of attached trees in the minimum.

## The local argument

Take $M$ larger than 40 and the four thresholds in the density
theorem for $L=1,2,4,8$ and density $1/(8\cdot10^7)$.
Fix nonempty $U$ and its optimal packing. Let $A$ be the vertices
on its blocks of lengths at least $M$. Consider the graph induced
by $U\setminus Z_U$. In it, take any maximal vertex-disjoint
family of links of lengths $1,2,4,8$ between distinct vertices of
$A$, avoiding $A$ internally and using no block edges.

By the exchange bounds there is no link internal to one of these
blocks, and at most eight between any pair. These bounds apply
to the original optimal packing of $B[U]$ since the links avoid
all its short blocks. If $A\ne\varnothing$, the number of links
of each length is less than $|A|/10^7$. Otherwise keeping one
per pair for that length gives a dyadic cycle by the density
theorem. If $A$ is empty there are no links.

Let $S$ consist of $\partial U$, $Z_U$ and all vertices of these
links. Thus
$$
             s=|S|\le |\partial U|+|Z_U|+19|U|/10^7.
$$
The [forest count](forest/README.md) applies with this larger
set of marked vertices and gives $|U|\le8162s$. Here is why
the localization is valid.

* Work on $U\cup\partial U$. Every vertex outside $S$ retains
  its full degree. Deleting $A\cup S$ leaves a forest by the
  maximality of the original cycle packing inside $U$.
* Outside $S$, a noncycle edge between two vertices of $A$ or
  an additional permissible link of length two, four or eight
  would contradict maximality of the link family in
  $U\setminus Z_U$. Coincident ends for lengths four or eight
  already give a forbidden cycle. Hence all restrictions on the
  M marks in the forest proof apply. The Y marks can use **any**
  member of $S$, including external vertices.
* All junction tests on $S$ and enlarged sets still hold in the
  ambient minimum $B$. In particular no minimality of the induced
  subgraph is needed. No lower degree bound within $U\cup\partial U$
  was used at vertices of $S$. The ordered-list argument counts
  only positions on the long cycles, and treats those in $S$ as
  deleted. The count is valid also for $A=\varnothing$.
* We have $s\ge1$. Otherwise $U=V(B)$ by connectivity, with no
  short blocks and no links. The outside forest would have no
  vertex with two neighbors on blocks. A singleton component then
  has degree at most one and a larger tree has two leaves of
  degree at most two. With no forest, all vertices have degree
  two. All three possibilities violate the deficit assumption.

This verifies all uses of the hypotheses of the count. Substitution
and $8162/(1-8162\cdot19/10^7)<9000$ prove (1). If $U$ is
disjoint from $W$, it has no cycle shorter than $M$, proving (2).
Use $U=V(B)\setminus W$ for the size of $W$.

For $U_j$ the vertices at distance at least $j$ from $W$, the
boundary for $j\ge1$ lies in $U_{j-1}\setminus U_j$. Thus
$|U_j|\le n(C/(C+1))^j$. In particular the mean distance to
$W$ is at most $C$. The next argument obtains a different
control, since small depth alone permits a very large tree.

## Trees with a size bound in distribution

**Claim.** Let $R=C+1$ and $\tau=1/(8R^2)$. One can choose a
spanning forest rooted at the individual vertices of $W$, with
one root per tree, such that if $T_v$ is the set consisting of
$v$ and its descendants, then
$$
                    \sum_{v\in V(B)} e^{\tau |T_v|}\le 2n .   \tag{3}
$$
In particular at most $2n e^{-\tau t}$ roots have a tree of size
at least $t$, and at most $(4n/\tau)e^{-\tau t/2}$ vertices are
in such trees. For the latter use $x\le (2/\tau)e^{\tau x/2}$
for $x\ge0$. Restoring the chosen cycles gives disjoint
unicyclic components. Omitted edges of $B$ are still available.
These trees need not be shortest-path trees.

First send one unit from each vertex outside $W$ to $W$, allowing
at most $R$ units through any one vertex, including sources and
destinations. Split every vertex into an input and an output
connected by capacity $R$. Add a source edge of capacity one to
each nonroot input, unbounded arcs from each nonroot output to
its neighbors' inputs, and unbounded arcs from root outputs to
the sink. One may use capacity $n+1$ for unbounded arcs. In a
cut of capacity less than $n$ let $X$ consist of the vertices
with output on the source side. No root is in $X$. Every member
of $\partial X$ has its input on the source side and its output
on the other, costing $R$. Let $Y$ consist of nonroots outside
$X$ with input on the source side. The split arcs cut cost at least
$$
 R|\partial X|+|Y\setminus\partial X|\ge
 |X|+|\partial X|+|Y\setminus\partial X|\ge |X|+|Y|
$$
by (2). All remaining nonroot source edges
cross the cut, apart from at most $|X|+|Y|$ edges. This proves
the required cut bound with capacity $R=C+1$.

By integral max-flow and cancellation of directed cycles, take
an acyclic flow with that capacity. At each nonroot $x$ let $f_x$
be its total outgoing flow, and at each root let $f_x$ be one
plus its received flow. In both cases
$$
           f_x=1+\sum_y F_{yx},\qquad 1\le f_x\le R+1,
$$
where $F_{yx}$ denotes flow on $yx$. Choose independently at
each nonroot $y$ a parent $x$ with probability $p_{yx}=F_{yx}/f_y$.
Acyclicity makes this a rooted forest.

Here is a bound that handles dependencies between descendant sets.
Write $H_x=\mathbb E e^{\tau |T_x|}$. Then
$$
           H_x\le e^\tau\prod_{y:F_{yx}>0}
                         (1+p_{yx}(H_y-1)).                    \tag{4}
$$
To see this, expand $(1+u)^{|T_x|}$ with $u=e^\tau-1>0$ as
a sum over marked subsets of descendants. For each subset, keep
just the paths from its members to $x$. Their union is a rooted
tree, weighted by the product of its parent probabilities and
$u$ per marked vertex. The empty set of paths permits $x$ itself
to be marked or unmarked. Every nonempty branch into $x$ through
$y$ has some mark and contributes a term of $p_{yx}(H_y-1)$.
Distinct branches are vertex-disjoint. Dropping this disjointness
constraint in the sum of nonnegative terms gives (4).

Put $\lambda=1/(4R^2)$. In topological order we have
$H_x\le\exp(\lambda f_x)$. Indeed only nonroots contribute
incoming flow, and $f_y\le R$ for them. By induction and
$e^a-1\le a+a^2$ for $0\le a\le1$,
$$
 \log H_x\le \tau+(\lambda+\lambda^2 R)(f_x-1)
             \le\lambda f_x,
$$
since $\tau=\lambda/2$ and $\lambda^2 R^2=\lambda/4$.
In particular $H_x\le e^{\lambda(R+1)}<2$. Summing expectations
and taking one outcome proves (3).

## What the reduction still asks for

A minimum failure would have to defeat the exact simple-cycle
[tree-distance test](../boundary010/heptagon/ANCHORS.md#many-short-links-and-their-exact-lifting-rule)
for **every** such choice of short cycles and parents. In
particular the trees cannot be assumed to have uniformly bounded
size, or to provide one external link at every cycle vertex.
The expansion and size controls do not enforce these two properties.
