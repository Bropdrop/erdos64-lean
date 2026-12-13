# Charging a whole forbidden set at once

There is a way to use any one scale of disjoint cycles even when
the ambient girth is far smaller than their lengths. Keep the
probabilities of the routes after shortening them. For any proposed
list of forbidden blocks, the **total** loss to that list is small.
This avoids paying for the entire set of shorter cycles in the graph.

## Statement

Take a finite nonempty simple graph $G$ of total deficit at most
one, girth $g$, and $E$ edges. Let $m$ be a positive integer,
$H=2m$, $l=\lceil\log_2 H\rceil$, $p=\lfloor\min(g,m)/1000\rfloor$.
Suppose a nonempty family of disjoint cycles of lengths in $[m,H]$
covers $W$ vertices. No maximality or removal order is required.
The following conditions force a simple dyadic cycle:
$$
              g\ge10^{24}l^2,\qquad 1+2E/p\le 0.15 W .         \tag{1}
$$
There is no maximum degree assumption. In particular in a graph
without a dyadic cycle, under the girth condition **every** such
family covers fewer than $30000 E/g$ vertices. Indeed $E\ge g$
and $p\ge g/2100$.

We use the arithmetic of [RANGES](../scales/RANGES.md) and the
longest path and arms of [RETURNS](../scales/RETURNS.md). Here
$B=2$, $J=\lceil300\log_2 H\rceil$, $P=2801$ and $K=2000JP$.
In particular $K\le2\cdot10^9l$ and $m\ge g/2\ge10^8 KB$.
Also $p\le m/1000$ and $p\le g/1000$.

## A bound for short contacts

Refer to the selected cycles as blocks. An exterior path avoids
all prescribed cycle edges but may visit other corners. Put $r=20l$.
On a block $C$ of length $M$, take **any** set of at most $40000K$
other blocks. Fewer than $M/100$ corners of $C$ can reach another
corner of $C$ or a corner of the given set by an exterior path of
length at most $3r$.

Otherwise take the union of $C$, those other blocks and one such
path per qualifying corner. It has at most
$$
            M+40000K\cdot2M+3rM\le 2\cdot10^{14}l M
$$
vertices, minimum degree two and at least $M/100$ vertices of
degree at least three. Each selected departure supplies its own
extra incidence. Thus there are at least $M/200$ more edges than
vertices, so its edge density exceeds $1+1/(10^{17}l)$ edges
per vertex. Its order is less than $4H^2$ by (1). The
[chain and ball argument](../forest/WIDE.md#few-corners-admit-a-short-shortcut)
then produces a cycle of length at most
$10^{17}l(2\lceil\log_2(4H^2)\rceil+1)<g$. This proves the bound.
Call a corner bad if it has the indicated short contact to its
own block, taking the other set empty.

## Retaining weights after the first hit

Use one terminal per corner with a free incidence, exactly as in
[TRANSIT](../forest/TRANSIT.md#a-reversible-walk-that-can-cross-the-proposed-blocks)
with no deleted vertices. We give the details controlling the mass.
Erase the cycle edges, add the pendant terminals, and launch one
unit from each terminal according to the uniform nonbacktracking
walk, absorbing at the next terminal. There is at most one missing
terminal. The mass crossing a directed edge summed over all times
is at most one by the directed-edge induction. The total mass
of terminal-to-terminal paths of at most $p$ original edges
is at least $W-1-2E/p$. These paths are simple since $p<g$.
They can cross intermediate block vertices. Weights are symmetric.

For each ordered pair of distinct corners on a single block there
is at most one simple exterior path of length at most $3p$ between
them, since $6p<g$. Reject terminal paths containing $r$ consecutive
edges of such a path in the listed direction. The list tests both
directions, so the rejection is symmetric. There are at most
$3pWH$ specified segments. Each costs at most $4\cdot2^{-r}$
in total mass. Its first directed edge carries at most one unit
in total. At all remaining steps except possibly at the one
original degree-two vertex the prescribed next original edge has
probability at most half, including the possibility of a terminal
stop. See [the segment bound](BOUNDED.md#discarding-routes-that-follow-long-prescribed-segments).
Thus rejection costs at most $12pWH2^{-r}<0.01W$.
Reject paths with a bad endpoint, costing less than $0.02W$ by
reversal and unit capacity. Every path left joins different blocks
and cannot return to its own block even in the interior, by the
short contact or segment rejection.

Undirected weight now exceeds $0.40W$. Delete blocks carrying
strictly less than $0.40M$ incident weight and all paths with
a deleted endpoint. Since each path is charged at most once,
a nonempty collection survives. Keep **all** orientations of
surviving paths, stopping each at the first subsequent retained
block. This gives directed routes with at least $0.40M$ total
outgoing weight per block and at most one per corner. Add weights
of coincident truncated routes. The routes have disjointness
properties proved in [BOUNDED](BOUNDED.md#why-the-surviving-departures-work).
In detail, two routes from distinct corners on one block cannot
meet internally. Their initial pieces to a first meeting would
give a listed path. Both pieces have fewer than $r$ edges by
segment rejection, contradicting goodness. If two such routes
both meet the interior of a specified route internally, their
prefixes up to first hits and the part between the hits give a
simple listed path with three pieces, each shorter than $r$.
This is again impossible.

## An adaptive exclusion test

At any current block, forbid up to $40000K$ other retained blocks.
Routes to the forbidden blocks of length below $r$ use fewer
than $M/100$ departure corners by the short-contact bound.
For each pair consisting of a departure and a forbidden destination
corner, at most one simple exterior path of length at most $p$
joins them. When its length is at least $r$, the total weight
using this truncated path is at most $4\cdot2^{-r}$ by the
probability of its first $r$ edges before any conditioning.
The total directed loss to the forbidden blocks is at most
$$
     M/100+40000K\cdot MH\cdot4\cdot2^{-r}<0.02M .
$$
Also forbid the interiors of at most $40000K$ specified routes
and up to $40000K$ individual corners. By the preceding paragraph
this loses at most $80000K<0.01M$ in weight. More than $0.35M$
different departure corners therefore remain. This works afresh
for each list of forbidden items. It requires no bound on the
number of destinations of an individual corner.

Take the longest path with the turn rule of RANGES, allowing all
the truncated routes. Apply that rule **after** excluding the
forbidden items whenever an extension or arm is sought. The rule
depends only on the prescribed turns in the prefix and the new
turn itself, and on any set of at least $0.35M$ corners it still
offers at least $M/200$ choices. Thus it gives legal turns on the
original path as well. The first return in RETURNS costs at most
$K+6$ indices and the subsequent arm construction fewer than
$40000K$ forbidden items. Each index excludes one block and at
most one route interior. This is the only place the per-target
spacing estimate in RETURNS was used.

Consequently the odd suffix or the even block with disjoint arms
in [that proof](../scales/RETURNS.md#combining-the-returns) exists.
Reversing part of a route during final assembly is legitimate in
the undirected graph. The disjoint arcs of the paired returns
give one simple cycle with enough independent turns to reach a
power of two, exactly as there. This proves the claim.

## Direct consequence for all choices below the cutoff

Let $L\ge g$ and $a=\lceil\log_2(2L)\rceil$. If the graph is
dyadic-free and $g\ge10^{24}a^2$, **every** family of disjoint
cycles of lengths at most $L$ covers fewer than $30000a E/g$
vertices. Group by lower endpoints $m=1,2,4,\ldots$ through $L$,
assigning each length to its unique half-open interval $[m,2m)$.
There are at most $a$ groups and their $l$ are at most $a$.
Apply (1) separately to each nonempty group. In particular there
is no charge for a collection chosen at earlier scales.

For either minimum in [HUBS](../HUBS.md) or
[the uniform reduction](../ODD_PART.md), with order $N$,
we have $E\le2N$. At all sufficiently large girths the
[high-vertex argument](../HUBS.md#what-this-forces-in-the-packing)
gives an absolute $c>0$ such that every maximal packing up to
$L=L_0(N)$ covers at least $cN$ vertices. If $g\ge10^{24}a^2$
then $g<60000a/c$. Otherwise $g<10^{24}a^2$ already. As
$a=O(\ln\ln\ln N)$, this proves
$$
                         g=O((\ln\ln\ln N)^2).                   \tag{2}
$$
This uses the positive fraction proved directly from (6) of HUBS
and the density theorem. It does not need the iteration over bands
in the last paragraphs of HUBS.
