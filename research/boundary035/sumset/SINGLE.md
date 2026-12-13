# One nontrivial layer has gcd one in the two-deficit minimum

This is a written argument. In the global two-deficit minimum $H$
with completion $J=H+xy$, take any one interior
[layer](../../boundary034/rotations/README.md) $L$ of order at least
three. Fix an entering and a leaving cut edge with **distinct**
attachments $p,t$ in $L$. Then the set of simple $p$–$t$ path
lengths in $L$ has gcd of differences **one**.

## A bipolar order with two degree-two exceptions

First consider a finite simple graph with a bipolar order from $p$
to $t$. Assume at most two internal vertices have degree two, all
other internal vertices have degree at least three, and there is no
four-cycle. Suppose there are at least three vertices and both
parities occur among the terminal paths. We show that no odd
$m\ge3$ divides every difference of terminal path lengths.

Suppose to the contrary all lengths agree modulo $m$. Use the
[cover argument](PAIRS.md#a-weighted-path-lemma). In **any** bipolar
order a directed edge with no alternate directed path is called a
cover. An internal vertex of outdegree at least two is a split and
one of indegree at least two is a merge. No cover joins an internal
split to an internal merge. Every vertex lies on a directed terminal
path of covers, by refining edges. Each such path must pass through
a neutral vertex, meaning an internal vertex of degree two. Before
the first neutral all internal vertices have indegree one and are
splits. After the last neutral all have outdegree one and are merges.

We will also use the same four-path argument for a directed segment
$u,q,v$ with neutral $q$, internal split $u$ and internal merge $v$.
If no alternate directed $u$–$v$ path exists, take directed paths
$u$ to $t$ and $p$ to $v$ avoiding the segment. They avoid $q$
and are disjoint, so the four simple terminal paths formed exactly
as in the cover argument give twice the length of the segment as
a signed sum of path differences. This would give $m\mid4$.

### Comparable neutrals

If there is only one neutral it lies on all paths of covers. If
the two neutrals are comparable by directed reachability, say
$q$ reaches $s$, some path of covers visits both, by refinement.
Every path of covers visiting $q$ must also visit $s$. Otherwise
compare its suffix from $q$ with one visiting $s$. At the first
divergence before $s$ there is a split, so each continuation by
covers must encounter a later neutral. Indeed the absence of a
split-to-merge cover propagates splits, whereas the last internal
vertex has outdegree one. The only later neutral available is $s$.
Reversing directions proves the counterpart for paths through $s$.

Thus all paths of covers visit the same neutral vertices in order.
There is just one such terminal path. Two different paths would
diverge and rejoin between successive required vertices (including
the terminals). At internal divergence and reunion this would force
a split-to-merge cover, by propagation with no intervening neutral.
Before the first neutral uniqueness already follows from indegree
one, and after the last from outdegree one. Since every vertex lies
on a path of covers, this unique path is Hamiltonian.

If no internal vertex has degree above two, the only possible
edges besides this path are a direct terminal edge. With no such
edge there are not both parities. With it the path has two edges
(giving a difference of one) or three (giving a four-cycle).
Otherwise take a nonempty consecutive block of neutrals whose
predecessor is a split or $p$ and whose successor is a merge or
$t$. Such a block exists. With nonconsecutive neutrals, if the
first vertex between them is a merge use the first neutral.
Otherwise that vertex is a split and splits propagate to the second
neutral. With one block use that block.

Call the predecessor and successor $u,v$. A shortcut edge $uv$
would save one or two, impossible. If $u=p$, the merge $v$ would
require precisely that shortcut as an additional incoming edge.
The case $v=t$ is dual. Thus both endpoints are internal. A block
of one neutral is now impossible by the four-path argument for
length two, since a directed alternative could only be the shortcut.

For a block of two neutrals replace the consecutive order $u,q,s,v$
by $v,s,q,u$. This is still bipolar since $u$ has another successor,
$v$ another predecessor and $uv$ is absent. The neutrals remain
comparable, so the new order is Hamiltonian too. If $a$ immediately
preceded $u$ and $b$ immediately followed $v$ in the old order, the
edges $av,ub$ now exist. Together with $au,vb$ they give a
four-cycle.

### Incomparable neutrals

Every path of covers uses just one neutral. For each neutral there
is a unique such path through it by indegree one up to that neutral
and outdegree one thereafter. The two paths have a common prefix
and suffix and two internally disjoint branches between them.
Indeed at any vertex common to both paths the two neutrals cannot
occur on opposite sides, since that would make them comparable.
Thus either the prefixes or the suffixes agree there.

Each branch contains its neutral. They cannot both have length two,
by four-cycle exclusion. On a longer branch let $u,q,v$ be the
segment at its neutral. At least one of $u,v$ is exclusive to this
branch. There is no direct edge $uv$, since it would save one.
No longer directed alternative from $u$ to $v$ exists, since
refining it would yield a different path of covers through that
exclusive vertex. The refined segment still has an
interior vertex other than $q$ and so cannot pass through $q$,
whose only neighbors are $u,v$. If $u=p$, a second predecessor of the merge
$v$ would give such an alternative, and $v=t$ is dual. Hence the
four-path argument for length two applies. This proves the claim.

## Applying the claim to a layer

Start with any simple $p$–$t$ path and insert ears as long as some
component outside the ordered vertices has two distinct neighbors
among them. As in the bipolar order construction this gives an
induced subgraph $B$ with a bipolar order. Each remaining component
attaches to just one vertex of $B$ by connectedness of $L$. It
must have both unused exterior cut edges of $L$. Otherwise deleting
its one attachment and at most one exterior neighbor separates it
from the rest in $J$, contradicting 3-connectivity. Thus at most
one component remains.

If $B=L$, its total degree deficit is at most four by the exterior
cut count. Only the two unused cuts can give internal vertices of
degree two. If a component remains, the only exterior losses at
$B$ besides the single attachment are one incidence each at $p,t$.
An internal attachment has degree at least two in $B$ by the order.
A terminal attachment has degree at least one. Thus $B$ has deficit
at most three and at most one internal vertex of degree two. In
particular it cannot consist of just an edge, of deficit four.

The graph $B$ is nonbipartite. A bipartite graph of this deficit
and order at least three cannot be a forest, by the edge count,
and is excluded by the [two-deficit selection theorem](../../boundary012/parity/TWO_DEFICITS.md)
and [minimality](../../boundary012/parity/MINIMUM.md). The exceptional
cores there have deficit six and peeling never increases deficit.
Both terminal parities therefore occur. Otherwise for each vertex
the directed prefixes to it have a unique parity by adjoining a
fixed directed suffix. These parities would give a bipartition.

The preceding claim excludes every odd common divisor above one,
and both parities exclude even divisors. This proves gcd one already
in $B$, hence in $L$.

## A longer run

If $N$ layers have order at least three and all layers have order
at most $a$, then $N\ge a-2$ suffices for **$N+1$ consecutive
simple terminal path lengths**. Prescribe cut edges successively,
choosing an exit different from the entry attachment in each such
layer. This is possible since the two exit attachments are distinct.
Fix a single path in every order-two layer. The nontrivial spectra
have diameter at most $a-1$, so the [singleton-seed theorem](README.md)
applies. All choices concatenate simply on disjoint layers.

Two consecutive order-two layers would form a four-cycle, so
$N\ge\lfloor\ell/2\rfloor$. A run alone need not cross a power of
two. The [pair argument](PAIRS.md) still supplies a separate
central interval by controlling gaps in the remaining layers.
