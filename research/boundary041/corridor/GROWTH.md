# No long geodesic can have a thin neighborhood at every fixed radius

**Theorem.** For every constant $C>0$ there are integers
$b,N$ and $\delta>0$ with the following property. Let $P$
be a geodesic of length $d\ge N$ in a finite simple graph
$G$. Suppose adding at most $\delta d$ edges would make
$G$ 3-connected. If its closed radius-$b$ neighborhood
$N_b(P)$ in the **original** graph has at most $Cd$ vertices,
then $G$ contains a simple cycle of length $2^j$, $j\ge2$.
There is no degree bound or symmetry assumption.

Suppose the theorem fails. Take $b=N=h$ and $\delta=1/h$
for $h$ tending to infinity. The resulting dyadic-free
sequence gives a [stationary random graph](LIMIT.md) with
finite mean level size, two ends and connectivity after
any two deletions. Stationary means that shifting the
index of all levels preserves the probability law.
[Three disjoint rails](FLOW.md) can be chosen with this
same invariance. Then [the placement argument](STATIONARY.md)
produces a finite dyadic cycle with positive probability.
Such a cycle is impossible since the limit was almost surely
dyadic-free. This proves the theorem.

At no point do the hypothetical added edges supply lengths.
They exclude small regions attached by at most two vertices
away from the exceptional endpoints. All actual cycles
in the argument are in finite parts of the unaugmented
limit. Their exclusion follows just by convergence on
fixed finite windows.

## Diameter and ball growth

For a connected dyadic-free graph on $n$ vertices that
becomes 3-connected by adding at most one edge, the diameter
is **$o(n)$**, uniformly as $n$ grows. Otherwise for some
constant $C$ a diametral geodesic has length $d\ge n/C$,
contradicting the theorem. In particular this holds for
all dyadic-free 3-connected graphs and the selected $K=J-e$
in [packet 039](../../boundary039/pairs/REDUCTION.md) or
[the larger comparison family](../powers/SELECTION.md).

More locally, in all these settings for any fixed $A>0$
and all sufficiently large $r$, **every** ball $B(v,r)$
with some vertex at distance $r$ from $v$ has more than
$Ar$ vertices. Take the first $\lfloor r/2\rfloor$ edges
of a shortest path to that vertex and use $C=3A$. For
large $r$ the entire neighborhood required by the theorem
fits in the ball. Thus there is no exceptional direction
in which balls can continue to grow only linearly.

## Every large ball has large pathwidth at bounded degree

Fix a maximum degree $\Delta$ and an integer $k\ge0$.
In the same dyadic-free graphs, every ball of sufficiently
large radius $r$ reaching distance $r$ has pathwidth
greater than $k$. Pathwidth is the minimum, over path
decompositions, of the largest bag size minus one. The
bags cover the vertices, every edge has both ends in a
bag and each vertex occurs in a consecutive interval of
bags.

For $k=0$ an edge suffices. Assume the assertion for
$k-1$ with threshold $s$. If $B(v,r)$ has a path
decomposition of width at most $k$, drop empty end bags
and take an intrinsic shortest path $Q$ in the ball
between vertices of its first and last bags. This may
be one vertex. The union of the bag intervals along $Q$
covers the whole decomposition since consecutive vertices
share a bag. Deleting $Q$ thus lowers the width by at
least one, and $Q$ has length at most $2r$ via $v$.

For $r\ge2s$, every vertex $u$ of $B(v,\lfloor r/2\rfloor)$
lies within $s$ of $Q$. Indeed $B(u,s)$ lies inside
$B(v,r)$ and reaches distance $s$ by the triangle inequality
using a vertex at distance $r$ from $v$. If it missed $Q$,
its pathwidth would be at most $k-1$, by restricting the
remaining bags. This contradicts induction. Thus the
inner ball has size at most
$$
                (2r+1)\sum_{i=0}^s\Delta^i,
$$
contradicting the ball growth just proved for sufficiently
large $r$.

A [separate argument](PATHWIDTH.md) deals with deleting a
small fraction of vertices and allows a weaker degree
assumption. These conclusions force large pathwidth. They
do not give a lower bound comparable with the treewidth
upper bound of packet 040.
