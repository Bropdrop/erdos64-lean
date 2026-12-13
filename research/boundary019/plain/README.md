# Ordinary pentagons with two-edge links

This result is about pentagons in the original graph. It assumes
neither order minimality nor triangles. It continues the
[two returns method](../../boundary015/mixed/README.md).

**Theorem.** Take disjoint pentagons in any finite simple graph.
Join different pentagons by paths of length two with disjoint
interiors outside all the pentagons. Use at most one link per
unordered pair of pentagons and at most one per pentagon position.
Suppose there is at least one link and every position has a link,
except possibly on one pentagon. Then the original graph contains
a simple cycle of length a power of two at least four.

Let $J$ be the simple graph on pentagons given by the links.
No bipartiteness condition on $J$ is needed. In fact links of
length **one or two** are allowed if every simple cycle in $J$
contains a multiple of three links of length one.

## The turn rule

Call two incident links compatible if their contacts are consecutive
on the pentagon. Call this a near turn and the other turns far.
Start at the exceptional pentagon if it has a link, otherwise
at any nonisolated pentagon, ignoring isolated vertices. At
each other pentagon both positions next to an arrival have
links and they are far from each other. Apply the
[three-cycle theorem](TURNS.md), labeling each two-edge link
one and each direct link zero. It gives a simple ring with
one far turn, or two far turns and an even number of two-edge
links.

## Exact arithmetic on a ring

Write $m\ge3$ for its number of pentagons and $b$ for its
number of direct links. Initially count all links as length
two, then subtract $b$. A near turn contributes 3 or 6 edges
including its outgoing link. A far turn contributes 4 or 5.
All choices give simple cycles. They use one arc on each of
the distinct pentagons, and the linking paths have disjoint
interiors off the pentagons.

For **one far turn**, every integer strictly between $3m-b$
and $6m-b$ that is not divisible by three occurs, since
$3\mid b$. The least power of two above $3m-b$ is strictly
less than $2(3m-b)$ since $3m-b$ is a positive multiple of
three. This power gives the desired cycle.

For **two far turns**, every integer of
$[3m+2-b,6m-2-b]$ occurs. The three successive sums for
the two far turns bridge every step of three from the other
turns. Let $L=3m-b$. Here $L$ is even because $m-b$ is
even. The least power strictly above $L$ is at least $L+2$
and at most $2L-2$ since it is even and $3\mid L$. This
is inside the required interval. The lengths used are at
least four in both cases.

## Why a third return mattered

With all links of length two and only near turns every attainable
sum is divisible by three. For just two far turns the interval
misses all powers of two exactly when $3m+1$ is a power of
four. Indeed the first power above $3m$ is even and strictly
below $6m$, so it can escape only at $3m+1$, which is one
modulo three. A single comparison of two returns can therefore
leave the orders $5,21,85,341,\ldots$. For example at five
the interval is 17 through 28. The second exit at the
**penultimate** vertex forces two more comparisons. The three
orders cannot all be odd.

Uniformly subdividing all edges in this theorem by the same
power of two preserves the conclusion by expanding the actual
simple cycle. The proof does not produce the required positions
in an arbitrary minimum. Parallel links and a lack of occupied
neighboring positions can prevent the two designated exits.
