# A stronger width bound for sparse arrangements

Assume the hypotheses of [the unbounded-cost theorem](HEAVY.md)
and in addition $|E(Q)|\le n\log n$. This includes the graph
of all eligible three-port components on a longest even cycle,
even when positions have unbounded degree. Then, for all
sufficiently large $n$,
$$
        \operatorname{tw}(Q)\le n/x,\qquad
                  x=\exp(10^{-6}\sqrt{\log n}).
$$
The proof uses the [quantitative marked-edge lemma](../routes/HEAVY.md)
together with an extra argument for even cycle lengths. In
particular **neither** opposite parities of route choices
**nor** bounded lengths of the changes' starting paths are
assumed. The change in each marked object is still one or two.

## A block retaining expansion

Suppose instead $\operatorname{tw}(Q)>n/x$. Delete all
vertices of degree greater than $x^2$. This costs at most
$2n\log n/x^2=o(n/x)$ vertices. The remainder has an
induced subgraph $J$ of order $m\ge n/x^2$ and vertex
expansion at least $1/x^2$. Otherwise the
[small-neighborhood recursion](WIDTH.md#proof), stopping
below $n/x^2$, gives bags of size at most $2n/x^2$ before
restoring the deleted vertices.

Take a central block of $J$, counting bridges as blocks.
For detail, use the block-cut tree with weight one on
each cut vertex and weight equal to the number of noncut
vertices on each block node. Take a weighted centroid.
It cannot be a cut vertex, since then each component on
deleting that vertex has size at most $m/2$. A union of
such components of size between $m/4$ and $m/2$ would have
only one external neighbor, contradicting expansion. Such
a union exists by using one component in the range or
accumulating smaller ones until reaching $m/4$.

Let $F$ be the centroid block. For each vertex $v$ of $F$,
the branches attached there outside $F$ together have
order at most $m/2$ by the centroid property, and their
only possible external neighbor is $v$. Hence they total
at most $x^2$ vertices. Thus
$$
       N=|V(F)|\ge m/(1+x^2)\ge n/x^5,
$$
and $F$ is 2-connected. It has expansion at least $1/x^3$.
Indeed take a set $A$ of at most $N/2$ vertices in $F$ and
let $S$ be its external neighbors there. Adjoin to $A$ all
its attached branches. If the enlarged set has size at most
$m/2$, expansion gives $|S|\ge |A|/x^2$. Otherwise enlarge
$V(F)\setminus(A\cup S)$ in the same way. This has size
at most $m/2$ and external neighbors only in $S$, so
$|S|\ge (|A|-|S|)/x^2$. Both estimates suffice.

## Two separated intervals of expensive changes

Use the weights from [the two controls](HEAVY.md#two-elementary-controls).
Call an object heavy at weight at least $x^{1300}$.
Suppose at least $N/x^6$ heavy objects remain in $F$.
For each such vertex choose an incident edge of $F$, and
for each such edge choose itself. Call the chosen edges
red. Each red edge can account for at most three objects.
Conversely on any cycle each heavy object accounts for
at most one chosen edge, and traversing an edge chosen
by a heavy vertex necessarily visits that vertex.

Use the quantitative lemma on $F$ with $R=x^8$. Its degree
bound $x^2$, expansion bound $1/x^3$ and at least $N/(3x^6)$
red edges meet the hypotheses. Also $N\ge R^{60}(1+\log N)^8$
for large $n$, since every fixed power of $x$ is $n^{o(1)}$.
Removing one edge from the resulting cycle gives a simple path
with at least $k=\lfloor N/x^{301}\rfloor$ red edges.

We next build three internally disjoint paths with the same
distinct ends such that **each** union of two contains at least
$N/x^{1236}$ red edges. This handles arbitrary parity labels.

Use the section of the path from the $\lceil k/3\rceil$-th
to the $\lfloor 2k/3\rfloor$-th red edge, inclusive. Split
it into groups of $\lfloor N/x^{310}\rfloor$ consecutive
edges, allowing a shorter final group. Some group contains
$w\ge N/x^{613}$ red edges, since there are at most
$3x^{310}$ groups and at least $k/4$ red edges in total.
Within that group consider the sections spanned by its first
and last $\lfloor w/4\rfloor$ red edges respectively. Split
each into groups of $\lfloor N/x^{620}\rfloor$ edges as
before. In each section keep one group with at least
$N/x^{1236}$ red edges. Indeed each has at most $3x^{620}$
groups. Regard these two kept intervals as paths including
their end vertices, called the first and second core.

The vertices of the original path now occur in the order
$$
              A,\quad \text{first core},\quad B,\quad
                        \text{second core},\quad C .
$$
Here $A,B,C$ exclude the core vertices. We have
$|A|,|C|\ge k/4$, $|B|\ge N/x^{614}$, and the two cores
together with $B$ have at most $1+N/x^{310}$ vertices.

Deleting $d$ vertices with $d=O(N/x^{310})$ leaves a
component missing at most $(1+x^3)d$ vertices, including
the deletions. Indeed there must be a component larger
than half the order, by the same union argument as for the
centroid. The remaining components jointly have external
neighbors only among the deletions. Apply this first to
deletion of both cores and $B$. The large component meets
both $A$ and $C$. Join them inside it, trimming the path
so that only its two ends meet $A\cup C$. This produces
a simple cycle with the original intervening segment.

Next delete just the two cores, costing at most
$2+2N/x^{620}$ vertices. The large component now meets
$B$ and $A$. Since $A$ is connected and meets the new
cycle, there is a path avoiding both cores from $B$ to
the portion of the cycle outside $B$ and both cores.
Trim it so that only its ends lie on the cycle. This is
possible since deleting both cores from the cycle leaves
exactly the two portions to be joined. The new path and
the two arcs of the cycle between its ends form the
desired three paths. Each arc includes one whole core.

## The parity test and the remaining light graph

Use the edge labeling of [the heavy cycle argument](HEAVY.md#paying-for-every-large-scale-cycle)
on $F$ itself, with no contractions. Use the longer choice on
heavy edges and a fixed choice on every other edge, with
tree labels in vertex regions. Among the three paths two
have equal label sum. Their union is a simple cycle with
zero label sum and at least $N/x^{1236}$ red edges, hence
at least that many heavy objects. Choose paths of length
at least $x^{1300}/2$ at heavy vertices, reverting one to
the tree traversal if needed for even parity. This gives
a simple even cycle of length at least
$$
                (N/x^{1236}-1)x^{1300}/2,
$$
contradicting the $O(n)$ cap since $N\ge n/x^5$.

Consequently delete fewer than $N/x^6$ vertices to remove
every heavy vertex and one endpoint of every heavy edge.
The remaining realization uses $L=x^{2600}$ by the
circumference control. All unmarked subgraphs are still
restrictions of $U$. For large $n$ we have
$L\le e^{.05\sqrt{\log N}}$ and
$\log n\le e^{.02\sqrt{\log N}}$. Applying the
[width bound with exceptions](WIDTH.md) yields
$$
          \operatorname{tw}(F)\le N/x^6+N e^{-.02\sqrt{\log N}}.
$$
But a balanced bag of size this bound plus one violates
expansion $1/x^3$ by the union argument above. This proves
the asserted treewidth bound for $Q$.

For an extension without any bound on the total number of
edges, see [the matching argument](SPARSE.md).
