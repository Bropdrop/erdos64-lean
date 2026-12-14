# Consecutive cycle lengths through an actual edge

Here the graph under study already contains the closing edge. No
minimality is needed for the first theorem.

Let $G$ be finite, simple and 3-vertex-connected. Fix **any** edge
$xy$, and put $H=G-xy$. Take the interior layers
$C_1,\ldots,C_\ell$ from the [reversible-edge theorem](README.md).
Allow arbitrary degrees, including at $x,y$. Suppose that $H$
has an odd cycle. Let $s,S$ be the shortest and longest lengths
of simple cycles of $G$ containing $xy$.

**Theorem.** If all interior layers have order at most $a\ge2$,
set $b=3a$ and $F=(3b+6)(a-1)$. When $\ell\ge 3b+2$,
**every integer in $[s+F,S-F]$ is the length of a simple cycle
through $xy$ in $G$**. The cycles through that edge also realize
at least $b$ consecutive lengths, even if this central interval
is empty.

In particular, in a 3-connected ordinary minimum counterexample
the odd-cycle hypothesis holds automatically. Every edge satisfying
the layer bounds must obey
$$
                    S-F < 2^{\lceil\log_2(s+F)\rceil}.
$$
This gives a test using actual shortest and longest cycles, including
the case of irregular graphs. It needs no girth assumption or
decomposition into prescribed short cycles.

## Independent choices and the two parities

Every terminal path uses one edge per cut and a simple path in
each layer between the corresponding two attachments. This is
still true if a terminal has more than two incident edges. All
choices of the cut edges are possible, because each layer is
connected. The choices inside different layers are independent.

By the [integer path lattice](README.md), there are two terminal
paths of different parity. Indeed a signed circulation around
an odd cycle is in the lattice of terminal path differences,
and its coordinate sum is odd. Pass from one path to the other
by changing one cut choice at a time, reconnecting within just
its incident layers, then adjusting individual internal paths.
Some move changes parity. Thus there is a segment of one or two
consecutive layers with two opposite-parity choices differing
in length by at most $2(a-1)$. Keep its boundary cuts fixed
as in this move, except that a change at a terminal cut can
be included within the segment itself. We call this the selected
segment.

On its two sides choose $b-1$ disjoint triples of consecutive
layers, disjoint also from that segment. This is possible since,
after the segment and at most two unused layers on each side,
at least $3b+2-2-4\ge3(b-1)-1$ layers are in full triples.
Their count is divisible by three, hence is at least $3(b-1)$.
Take the triples in a single run on each side where any are used.
Fix the boundary cut choices of all these triples, consistently
with the selected segment. Any unspecified choices can be made
arbitrarily.

For each triple the length set has diameter at most $3(a-1)$.
Its gcd of differences is **one or two**. The weight argument in
[the three-layer proof](INTERVAL.md#three-consecutive-layers-suffice-for-gcd-one)
works without minimality. The identity at a reversible middle
edge makes every common divisor divide two. In particular the
set cannot be a singleton. We have no need to force both
parities within each triple.

## Filling a common interval

Translate the two choices of the selected segment into
$[0,b-1]$, possible by the bound on their difference. They
meet both parity classes. For a triple length set $A$, the graph
on $0,\ldots,b-1$ with steps in $A-A$ is connected if the gcd
is one, and has the two parity classes as components otherwise.
Indeed use the [cyclic shift proof](INTERVAL.md#a-short-sumset-argument)
with $u$ the diameter of $A$. The residues reachable by differences
modulo $u$ are precisely the multiples of that gcd.

As long as the translated partial sumset misses a point of
$[0,b-1]$, an allowed step leads from a present point to a
missing point, since every component is represented. Add $A$
translated by the negative of the appropriate member. As in
the earlier proof we keep all points and gain one. Undoing
the translations after the $b-1$ triples gives a run of $b$
consecutive lengths in these reserved layers. Cut edges can
be counted as a fixed constant throughout.

Keep the boundary cuts of the reserved segments fixed. All
possible sums in the remaining layers have successive gaps
at most $2(a-1)$ by the same one-cut moves as above, performed
in the remaining intervals. Each sum can be used with **every**
member of the reserved run, since only one path at a time
uses each layer. Hence their sum together with the cut edges
and $yx$ contains an interval. All such cycles are simple.

Compare with a shortest or longest cycle through $xy$. Adjusting
the reserved layers and forcing their boundary choices changes
at most $3(b-1)+2$ internal lengths there.
The reserved layers form at most three contiguous groups, so at
most six further layer lengths change immediately outside them. Each changed layer costs at most $a-1$. The
total change is at most $(3b+6)(a-1)$, proving the theorem.

## Why the hypothesis holds in an ordinary minimum

If $H$ were bipartite, its deficit at most two would give a
four-cycle or a [doubled graph](../../boundary011/POLYNOMIAL.md)
$Q$ of deficit at most one. Each edge of $Q$ has a distinct
middle vertex outside its vertex set in $G$. Thus $Q$ has no
dyadic cycle, since one would lift to a simple cycle of twice
its length. Write $q=|V(Q)|$. The degree sum gives
$|E(Q)|\ge(3q-1)/2$, so $2q-1<q+|E(Q)|\le |V(G)|$.
If $Q$ has minimum degree at least three this contradicts
ordinary minimality already. Otherwise identify the unique
degree-two vertices in two disjoint copies of $Q$. This gives
a smaller simple graph of minimum degree at least three, and
each simple cycle is in just one copy. Again this is impossible.

For an all-orders contradiction it would still be necessary
to force a suitable arrangement in the graph. Many layers may
be absent altogether. For instance, an edge in no nontrivial
three-edge cut gives a single interior layer when both its
endpoints are cubic. The theorem does not supply the extremal
inequality needed to cross a power in every graph.
