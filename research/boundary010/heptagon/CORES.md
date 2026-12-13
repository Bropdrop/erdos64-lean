# A forced subdivision and the obstruction to lifting from it

Here is a consequence of [extraction](EXTRACTION.md) with **no
partition, expansion, sparsity, regularity or girth hypothesis**.
We keep the numerical parameters $h,K,D,s,\varepsilon,c$ there.

**Theorem.** Let $G$ be a simple graph on $n\ge 2h$ vertices, of total
degree deficit at most three, with no dyadic simple cycle. It contains
a collection of pairwise vertex-disjoint connected induced subgraphs
with the following properties.

1. Each has order at most $4D=O((\log n)^3(\log\log n)^3)$. It has
   minimum degree at least two and more than $(1+\varepsilon)$ times
   as many edges as vertices.
2. Each is a subdivision of a multigraph of minimum degree at least
   three, with loops and parallel edges allowed. Every edge is replaced
   by a path of **at most $10^5 K=O(\log\log n)$ edges**. A loop is
   replaced by a cycle with just its base vertex retained as a branch.
3. For their union $Y$, either $|Y|>n/2$ or at least
   $n/(2^{22}c)-3$ edges join $Y$ to its complement. For maximum
   degree three,
   $|Y|\ge (n/(2^{22}c)-3)/(1-2\varepsilon)$.
   In this case the collection has more than $2\varepsilon|Y|$
   branch vertices in total.

In particular this applies to the graph after deleting the root in
**either** case of the [terminal problem](../../../docs/TERMINAL_SELECTION.md).
It applies to the original minimum as well. This is a written argument.

## Proving the bounds

Take a maximal pairwise disjoint family of **inclusion-minimal**
violations of
$$
 |X|\le4D\quad\Longrightarrow\quad
 e_G(X)\le(1+\varepsilon)|X|+s.
$$
Any violation disjoint from the family would contain another minimal
one, so the packing bound of extraction applies. Use the connected
components of the chosen induced subgraphs as our collection. For
one minimal violation $X$ and any nonempty $U\subseteq X$, let $I(U)$
count edges of $G[X]$ having at least one end in $U$, counting each
edge only once. Subtract the valid inequality on $X\setminus U$
from the strict violation on $X$. This gives
$$
                       I(U)>(1+\varepsilon)|U|.                  \tag{1}
$$
Apply (1) to a singleton for minimum degree, and to each component
for the edge bound. In particular no component is a cycle.

Call every vertex of degree at least three within $G[X]$ a branch.
Starting along any edge at a branch, follow degree-two vertices
until reaching a branch, possibly the starting one. A repeated
degree-two vertex before that would require a component that is a
cycle or three incident edges at that vertex. These chains partition
all edges. Distinct chains have disjoint interiors. For the $j>0$
internal vertices of one chain, (1) reads
$j+1>(1+\varepsilon)j$. As $1/\varepsilon=10^5K$ is integral,
its edge length satisfies $j+1\le10^5K$. Single edges already satisfy
this bound. Suppression preserves the degree of every branch when
a loop contributes two. In maximum degree three, the number of
branches in a component is twice its edge excess, giving the last
assertion of the theorem.

## What the terminal problem adds

For the minimum $B$ with its root $r$ deleted, each of these components
$C$ has at least two internal degree-two vertices. Otherwise $C$
would have total deficit at most one and smaller order than $B$,
contradicting minimality. If $C$ is bipartite it has at least four
by the [bipartite bound](../../boundary006/rooted/README.md).
Every internal degree-two vertex in $C$ has at least one neighbor in
$B-C$, since it is different from $r$. In the cubic case it has
exactly one such edge.

More precisely, let $p,q$ be two of these vertices and take a simple
$p,q$ path in $C$ of edge length $a$. For every simple $p,q$ path
of length $b$ with interior outside $C$ and using no edge of $C$,
the number $a+b$ cannot be a power of two. The paths have exactly
their ends in common, so concatenation gives a simple cycle.
Thus any method of forcing the forbidden sum must respect the
attachment positions along the chains. If using several paths, the
interiors on each side must be disjoint and their pairings must form
one cycle.

## A control for the tempting unweighted reduction

On a simple multigraph cycle, including a loop or two distinct
parallel edges, the sum of the recorded lengths is the length of
a simple cycle in $G[X]$. Conversely a simple cycle there uses
each chain it touches in full, since its internal vertices have
degree two there. Thus the weighted cycle test is exact inside the
piece. The unweighted conclusion can fail very badly.

In fact even an inclusion-minimal violation at the stated thresholds
can have **every** cycle length divisible by three. Assume $n$ is
sufficiently large, and choose the smallest even $t$ with
$$
                    (1/2-4\varepsilon)t>s .
$$
Take any connected simple cubic graph on $t$ vertices (for example
a prism on two cycles of length $t/2$). Replace every edge by a
three-edge path. This gives $4t$ vertices and $9t/2$ edges, with
$4t\le4D$. Its excess over $(1+\varepsilon)4t+s$ is positive and
at most $1-8\varepsilon$ by the choice of $t$.

Deleting any nonempty vertex set $U$ destroys this violation. To see
it write $k$ for the number of deleted branches and $z$ for the
number of edges crossing the deletion. The loss in the quantity
$e-(1+\varepsilon)|V|$ is
$$
                  (k+z)/2-\varepsilon|U| .
$$
Among the original edges at most $(3k+z)/2$ have an endpoint deleted,
since each edge between a deleted and a surviving branch uses at least
one crossing. For clarity, let $w$ be the number of original edges
with exactly one end branch deleted. There are $(3k+w)/2$ original
edges incident with deleted branches. At most $(z-w)/2$ additional
chains have any internal vertices deleted, since each such chain
crosses twice. Consequently $|U|\le4k+z$. Also $k+z\ge2$ since the
graph is connected and has more than one branch. Hence the loss is
at least $(1/2-4\varepsilon)(k+z)\ge1-8\varepsilon$, as required.

This graph has many degree-two vertices. It is a counterexample
only to deriving the desired cycle from the internal density and
minimal-violation conditions. In an actual minimum the third edges
are present in $B$. Using them, or proving that their simultaneous
constraints are inconsistent, is the next step.
