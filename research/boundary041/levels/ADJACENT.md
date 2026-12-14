# Edges available at a neighboring level

Here use just the [weighted setup](README.md) and the absence
of simple cycles of power weight, including digons. We do not
need an ordinary smaller-order assumption.

At level $i$, color an edge **up** if its unordered pair is
also present at level $i+1$, and **down** if also present at
level $i-1$. It may have both colors. Call edges with at least
one color flexible, and the others rigid. A missing level has
no edges. These definitions apply to a weighted multigraph
on $n$ vertices with weights $2^1,\ldots,2^L$. For actual
paths it suffices that a choice of any one available weight
on each edge of any simple cycle under consideration can be
realized with pairwise disjoint interiors avoiding the cycle
vertices.

**Adjacent-level theorem.** For each $G_i$ the flexible edges
form a forest. Each tree is induced in $G_i$, including the
isolated vertices as one-vertex trees. Between any two trees
there are at most two edges of $G_i$.

In particular if $c_i$ is the number of trees, then
$$
          |E(G_i)|\le n-c_i+2\binom{c_i}{2}.
$$
If every edge is flexible then the total number of edges is
at most $(n-1)L$. This is exact for $L\ge2$, by taking one
copy of the same tree at each weight. The only cycles are
digons of unequal weights.

## The two directions of adjustment

Consider any $k$-cycle in $G_i$. Its length $k$ cannot be
a power of two. Let $q$ be the largest power of two below
$k$, so $q<k<2q$. If $u$ and $d$ denote the counts of up
and down edges on it (counting a doubly colored edge in
both), then
$$
                   u\le2q-k-1,\qquad d\le2(k-q)-1.           \tag{1}
$$
Indeed switching $2q-k$ up edges increases the weight from
$k2^i$ to $2q\,2^i$. Switching $2(k-q)$ down edges instead
decreases it to $q2^i$. Either is forbidden.

Adding (1) gives $u+d\le k-2$. Thus each cycle needs at
least two rigid edges, proving the induced forest assertions.
If it has exactly two rigid edges, none of its flexible
edges has both colors, both bounds in (1) are tight, and
the count of down edges is odd.

Root each tree arbitrarily. Label each vertex by the parity
of the number of down edges on its tree path to the root.
Then the parity on any tree path is the sum of its endpoint
labels modulo two. Label a rigid edge by the sum of the two
endpoint labels modulo two as well. Any two distinct edges
joining the same two trees form a simple cycle with the
corresponding tree paths, one of which may have length zero.
They are the only two rigid edges in it. The odd down count
therefore requires them to have different labels. There
can be at most two such edges.

## Disjoint families with several length choices

Suppose each of $s$ separate connections between vertices
of the separator can offer a set of power costs. Require
that choices on distinct connections lift simple cycles
including digons as above, with distinct paths for a
digon. Count the offered levels of each connection that
belong to a run of at least two consecutive offered levels
of that same connection. The sum of these counts is at most
$(n-1)L$.

Indeed at each level distinct connections cannot offer the
same unordered pair there, by the digon test. The connections
counted at the level therefore form a simple graph. An
ordinary cycle of this graph would consist entirely of
flexible edges, impossible by (1). In particular if every
connection offers $r\ge2$ consecutive powers, then
$s\le(n-1)L/r$. The argument does not assume that arbitrary
power paths from the private-position construction have
neighboring alternatives.

## Near powers and all pairwise shifts can coexist

There is a sharp-order obstruction even to supplementing the
[hub example](README.md#sharp-order-for-the-projection-tests)
with the **numerical** individual tests and the shifted sums
in the [simultaneous comparison](../powers/PAIRS.md#simultaneous-choices-using-different-common-pairs).
It concerns only the sets of offered lengths and cycle tests
on the separator.

Take $K_{h,n-h}$ for $h\ge2,\ n\ge2h$ with first class
$u_1,\ldots,u_h$. Put $Q_i=2^{i+2}$ and $W=2^{h+4}$.
At every edge $e$ incident to $u_i$ offer all lengths
$$
                 A_e=\{Q_i-1,Q_i,W+1,W+2\}.
$$
Thus each edge offers a power, a power minus one, a power
plus one and a power plus two. For **any** two edges $e,f$,
even the same edge twice, each of
$$
             A_e+A_f-2,\qquad A_e+A_f-3,\qquad A_e+A_f-4
$$
contains $2W$, by using the two high offers.

Nevertheless every independent choice along every simple
cycle avoids powers. In fact if a simple path or cycle uses
any high offer, its total is $bW+r$ where $b\ge1$ and
$$
              0<r\le2\sum_{i=1}^h Q_i<W.
$$
There are at most two incidences per hub and even the high
offers contribute only 1 or 2 to the remainder. No power
at least $W$ has such a remainder. If a cycle uses only low
offers and visits $s\ge2$ hubs with index set $I$, its
weight is $2\sum_{i\in I}Q_i$ minus a number between zero
and $2s$. It is strictly below $4\max_{i\in I}Q_i$ and
strictly above $2\max_{i\in I}Q_i$, since
$2(s-1)Q_1>2s$.

Even the uniform projections from the hub example remain
2-degenerate. A path of power cost $2^j$ uses only low
offers. It cannot use a hub with $Q_i>2^j$, since then
$Q_i-1>2^j$ for these $Q_i$. A hub with $Q_i=2^j$ forces
a single edge, since all costs exceed one. Otherwise the
hub with $Q_i=2^{j-1}$ is required, as the total from all
smaller hubs is less than $2^j$. The same two-vertex-cover
argument applies to internally disjoint paths avoiding the
projected vertex set in their interiors.

All offers are below $2^{h+5}$. For $n=h^2$ and
$L=\lfloor\log_2(W+2)\rfloor=h+4$, the ratio of the number
of connections $h(n-h)$ to $nL$ tends to one. This does not
realize the offers inside minimum-degree components, or
supply the additional common-pair identities such as (4)
of the simultaneous comparison. Any improvement to $o(nL)$
must use more than these numerical tests and the indicated
projections alone.

For a graph realization **with degree-two vertices**, replace
each edge by four private, internally disjoint paths, one of
each offered length. Besides cycles projected to simple
cycles of the separator graph, the only cycles use two
different offers of a single edge. Two low offers sum to
$2Q_i-1$. A sum involving a high offer has positive
remainder less than $W$ as before. This is therefore a
finite simple dyadic-free graph, with the missing degree
condition concentrated in the path interiors.
