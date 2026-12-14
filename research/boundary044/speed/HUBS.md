# A path-packing obstruction with arbitrary degrees

This removes the degree-tail hypothesis of [the path-packing
proof](PATHS.md) in the selected family from the general
reduction. It also gives an [unrestricted-degree planar
application](../planar/CORE.md) independent of minimality.

**Theorem.** Take a sequence of dyadic-free simple finite
graphs $G$ of orders $n\to\infty$, uniformly hyperfinite
for vertex deletion, becoming 3-connected on adding $o(n)$
edges. Suppose the following condition holds on every
subsequence, passing to a further subsequence if needed.

There are sets $Y$ of $o(n)$ vertices such that in $R=G-Y$

1. degrees are uniformly integrable, and
2. for every fixed $b$, only $o(n)$ vertices belong to
   connected sets of order at most $b$ having at most one
   external neighbor in $R$.

Then any $o(n)$ vertex-disjoint simple paths in $G$ cover
$o(n)$ vertices. Equivalently, disjoint paths of growing
minimum length cover a vanishing fraction.

The first condition on $R$ is always available on a further
subsequence, since the average degree bound of Liu and
Montgomery and [degree truncation](../../boundary042/ordered/LIMIT.md#degree-truncation-and-local-limits)
allow removing the vertices above a sufficiently slowly
growing degree threshold. Uniform integrability is only
required **after** removing $Y$. A positive fraction of
all original edges may touch $Y$.

For either [packet 039's selection](../../boundary039/pairs/REDUCTION.md)
or [packet 041's enlarged selection](../../boundary041/powers/SELECTION.md)
use $G=K=J-e$. The [splitting proof](../../boundary041/recursive/README.md)
and [limit lemma](../../boundary042/ordered/LIMIT.md#no-small-finite-sides)
verify the conditions including the second one. We use
their structural hypotheses, including the deleted-set
power-path and component bounds. The assertion is uniform
in graphs satisfying these hypotheses. It does not assert
that one failure produces an unbounded sequence of selected
graphs. Equivalently for each $\epsilon>0$ some finite
$L,N$ exclude such a packing covering $\epsilon n$ vertices
with paths of at least $L$ edges for $n\ge N$ in that class,
by diagonal contradiction.

## Marks left by deleted vertices

Suppose instead a positive fraction is covered by $o(n)$
paths. Removing $Y$ cuts them into $o(n)$ paths covering
at least that fraction up to $o(n)$ vertices. As in
[the bounded-degree case](PATHS.md), discard short paths
at a vanishing total loss to make the minimum length grow.
Mark their edges with orientations. Separately give vertices
of $T=N_G(Y)\setminus Y$ a vertex mark in $R$.

Sample a uniform vertex in $R$. Take a subsequential
local limit $H$ with both decorations. The [limit
proof](../../boundary042/ordered/LIMIT.md) applies directly
using the two stated conditions. Indeed restricting a
hyperfinite splitting to $R$ preserves its component
bound. Uniform integrability in $R$ makes the balls tight
and the bounded-radius neighborhoods of $o(n)$ vertices
negligible there. Thus the second condition excludes all
finite nonempty sets with fewer than two outside neighbors
in the limit. The argument [excluding three infinite
branches](../../boundary042/ordered/LIMIT.md#three-infinite-branches-have-zero-probability)
uses only these size and splitting bounds. The limit
is infinite, locally finite, dyadic-free and has at most
two ends. It obeys the mass transport identity with
decorations by the [truncated proof](../../boundary043/README.md#allowing-some-unbounded-degrees).
The oriented path edges give disjoint double rays with
positive root probability, stationary when viewed from a
uniformly sampled path vertex, as in [the path proof](PATHS.md#the-limiting-path-system).

Every vertex of degree two in $H$ belongs to $T$. A degree-two
vertex in $R$ outside $T$ must be incident to an added edge
since the completion has minimum degree at least three.
The number of such endpoints is $o(n)$.

For every **fixed** $k\ge2$ almost surely there is no simple
path of length $2^k-2$ between distinct vertices of $T$
anywhere in $H$. To see this, take an inclusion-maximal
vertex-disjoint family of such paths in $R$. Extend each
end by an edge to $Y$. Equal new ends would already give a
dyadic cycle in $G$. Equal unordered pairs on two paths
would give one of length $2^{k+1}$. The simple graph of end
pairs on $Y$ has no dyadic cycle either. Any such cycle
would lift, using disjoint interiors, to a simple cycle of
$2^k$ times its length. By the [average degree bound](../../boundary041/recursive/UNIVERSAL.md#relation-to-earlier-results)
the family has size $O(|Y|)$. All competing paths lie within
a fixed distance of its $o(n)$ vertices in $R$. Their
vertices and every fixed enlargement occupy a vanishing
fraction. This proves the assertion for each $k$, hence
simultaneously by countability. All path lengths here and
in the [stationary lemma](MARKS.md) refer to actual paths in
the graph **after** deletion.

## Where the degree ceiling disappears

Apply [the stationary lemma](MARKS.md) conditional on the
root being on a decorated path. Almost surely the whole
connected limit then has $T=\varnothing$. In particular
the invariant event $T=\varnothing$ has positive probability.
Return to the uniform-vertex law and condition on that
invariant event. The mass transport identity still holds,
and decorated paths still have positive root probability.

On this event no finite nonempty set has at most **two**
external neighbors. For each fixed order bound a connected
set of this kind avoiding $T$ in $R$ would also have at most
two external neighbors in $G$. It must contain an endpoint
of an added edge by 3-connectivity of the completion and
growing order. Again the endpoints and all their fixed-radius
neighborhoods in $R$ are negligible. This argument concerns
the joint limit before conditioning and so applies on the
invariant event without requiring a finite-graph test of
that event.

The [two-end and small-cut argument](../../boundary042/ordered/CYCLES.md#eliminating-small-cuts-in-the-limit)
now gives a one-ended 3-connected graph almost surely in
this conditional law, using the same [locally finite
extension](../../boundary043/README.md#allowing-some-unbounded-degrees).
It requires mass transport, the at-most-two-ends assertion,
the finite-side lower bound just proved, and dyadic exclusion.

Apply the rest of the [path proof](PATHS.md#a-single-marked-ray-is-impossible)
in that law. One ray alone is impossible. A positive density
of contacts with a fixed second ray gives [cheap intervals
with all closings short](PAIR.md). In the other case use
[dispersed contacts](BLOCKS.md). For clarity on transfer,
any required finite ball event of conditional probability
at least $\theta$ has **unconditional** probability at least
$\theta\Pr(T=\varnothing)$. The multiplier is fixed before
the block scales and the number of targets are chosen. The
same applies to independent local priorities. Thus the
finite block construction in $R$ retains a positive fraction
of candidate centers, with the constants decreased once.
Its actual simple dyadic cycle lies in $R\subseteq G$.
This proves the theorem.
