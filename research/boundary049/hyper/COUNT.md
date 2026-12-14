# Few routes imply few nested cuts

The following argument works with arbitrary fixed boundary
bound $w$. Let $G$ be a 3-connected graph of bounded maximum
degree. Let $S$ be a connected induced region of order $n$
with at most $w$ edges leaving it. Suppose there is a rooted
tree of connected induced regions beginning at $S$, each of
boundary at most $w$, children pairwise disjoint and strictly
contained in the parent.

**Theorem.** Fix $\epsilon>0$. Suppose the tree has at least
$\epsilon n$ nodes and its leaves can all be visited by some
collection of at most two vertex-disjoint simple paths in $S$.
Then for sufficiently large $n$ the graph on $S$ has a simple
cycle of length $2^k$ with $k\ge2$. The threshold depends only
on $\epsilon,w$ and the degree bound. The number two may be
replaced by any fixed constant, changing the threshold.

In particular this applies to [the routing theorems](README.md)
with $w=5$ and unrestricted branching under their stated
conditions. No cycle is transferred from a contracted graph.

Suppose otherwise along a sequence with $n\to\infty$. By the
[local path theorem](../../boundary048/local/REDUCTION.md#uniformity-and-applications)
every $o(n)$ disjoint paths in $S$ cover only $o(n)$ vertices.
Thus there are $o(n)$ leaves by disjointness. There are also
$o(n)$ nodes with at least two children since each contributes
at least one to the leaf count minus one. The sum of the child
counts at these branching nodes is $o(n)$ by the same identity.
Consequently the nodes with exactly one child form $o(n)$ runs.

For one maximal run of nodes with one child, write the regions
and the next node as
$$
                 S_0\supsetneq S_1\supsetneq\cdots\supsetneq S_k .
$$
Its layers $S_i\setminus S_{i+1}$ are nonempty. Over all runs
the layers are disjoint. In the graph induced on the layers
of this run there are at most $w$ connected components, since
every one touches $S_k$ by connectivity of $S_0$. Across any
division into earlier and later layers a separator of size at
most $w$ meets every crossing path. Take the inner ends of
the outgoing edges of the corresponding intermediate region,
restricted to the layers of the run.

Use [path peeling](../../boundary047/primitive/PATCHES.md#peeling-paths-across-a-sequence-of-separators),
ignoring edges between runs. In each current component choose
one simple path from its first to its last occupied layer,
allowing singletons. Delete all these paths. The number of
components was $o(n)$, so the number of removed vertices is
$o(n)$ by the path theorem. There remain only $o(n)$ components
by bounded degree. Repeat for $w$ rounds.

No remaining component can cross a division, because each of
its successive ancestors had a chosen path crossing the same
division, exhausting all separator vertices. Thus at most
$o(n)$ layers are still occupied. At most $o(n)$ layers were
entirely deleted since each originally contained at least one
vertex. This gives $o(n)$ nodes with a single child as well,
a contradiction.

The proof requires no order bound on a layer and no equality
between successive cut sizes. The unsolved routing issue is how
to cover enough leaves when the terminal cuts and the uncovered
vertices fail the tests.
