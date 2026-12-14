# Choosing disjoint links between different short cycles

This continues [packet 016](../boundary016/README.md) from
[be86e2d](https://github.com/Bropdrop/erdos64-lean/commit/be86e2dcde3b96bdaeb49603dca588765c8a2093).
These are written proofs with finite checks. The unrestricted
Erdős–Gyárfás conjecture remains open here. A dyadic cycle means
a simple cycle of length a power of two at least four.

## Main structural result

Suppose a [one-deficit minimum](../../docs/TERMINAL_SELECTION.md)
exists. This would follow from an ordinary counterexample.
In every region with sufficiently small external vertex boundary
relative to its size, pack the most cycles possible below a
sufficiently large length cutoff, minimizing total length among
ties. The [exchange theorem](EXCHANGES.md) gives linearly many
vertex-disjoint paths of **one common bounded power-of-two
length between different blocks**, independently of maximum
degree. It permits a simultaneous replacement of short cycles
that preserves the maximum number. The constants are absolute.
With a fixed cutoff we can even require all the linked pairs,
including both whole cycles, to be mutually disjoint.

[Previously](../boundary016/stationary/CROSS.md) a small set of
high-degree vertices could meet all the guaranteed cross links.
The new proof absorbs paths returning to one block into a
2-connected cluster, and allows another cycle through the desired
contact. A [size bound](size/README.md) controls clusters even
when the exceptional vertices have unbounded degree. An
[exhaustion of seven subgraphs](cores/README.md) excludes the
case of no exceptions. Requiring the final packing to keep the
original minimum total length remains a stronger open condition.

With **no cutoff** in the optimization, the common length can
be taken in $\{1,2,4,8\}$. The [explicit theorem](FINITE_LINKS.md)
also applies without minimality to every finite nonempty simple
graph of total degree deficit at most one, maximum degree at
most four and no 4-, 8- or 16-cycle. Four junction bounds suffice
in place of that degree ceiling. The proof uses only the forest
case. It makes no assumption about longer dyadic cycles.

[Keeping a prescribed link](RETURNS.md) on a cycle through two
blocks is a separate question. In the minimum, any length-one
link admits a disjoint return between those blocks. At length
two failure requires one explicitly described separation around
the degree-two exception, with a high-degree endpoint on the
opposite side from the ordinary component.

## Additional results

* The [two-terminal search](cuts/README.md) excludes graphs with
  total deficit at most two from degree three through order 24,
  and consequently deficit at most one through order 25. The
  conclusion is a simple 4-, 8- or 16-cycle, with unrestricted
  maximum degree. This also forces 3-edge-connectivity through
  order 49 and 3-vertex-connectivity through order 47 in any
  ordinary counterexample. These are restrictions on a possible
  failure, not an order-49 exclusion.
* The [mixed-block theorem](window/README.md) proves the
  power-of-two conclusion for some configurations of disjoint
  cycles of lengths in $[a,2a]$ with variable length paths.
  At girth at least $a\ge59000$, links of lengths at most
  $\lfloor a/32\rfloor$ may miss that many vertices per
  nonstarting block. One starting block needs only one link.
  The links must join different blocks, with disjoint interiors
  outside the blocks. Other explicit ranges allow a smaller
  threshold with a supplied multiplicity bound.

## A local consequence and the remaining target

Take any maximal family of vertex-disjoint configurations each
consisting of two disjoint cycles shorter than $M_0$ with a
joining path of length $1,2,4,\ldots,P$ internally outside them.
Use the constants from the [exchange theorem](EXCHANGES.md).
If $Z$ is the union of these configurations, every nonempty
set $U$ disjoint from $Z$ satisfies
$$
                   |\partial U|>\delta|U|.
$$
Otherwise the theorem applied inside $U$ with cutoff $M_0$
adds a disjoint configuration. In particular $|Z|$ is a positive
fraction of the whole order. By the [flow and tree argument](../boundary015/LOCAL.md#trees-with-a-size-bound-in-distribution)
with $R=1+\lceil1/\delta\rceil$, one may attach trees rooted
at the individual vertices of these configurations with
$\sum_v\exp(|T_v|/(8R^2))\le2|V(B)|$ for the descendant sets.
With the original configurations this gives a spanning partition
into connected pieces each containing a linked pair. The selected
joining lengths in this maximal construction can differ.

A concrete sufficient next theorem would force a ring of distinct
pieces with one connecting edge per transition and a simple path
inside each piece between the two actual contacts such that the
sum of the internal path lengths plus the number of transitions
is a power of two at least four. For two pieces require distinct
connecting edges. Coincident contacts use a zero-length path.
Disjoint pieces ensure that every such selection lifts to a simple
cycle. The available path lengths in each piece include the exact
tree distances, the joining path where traversed and both choices
on each traversed cycle. One cannot add two depths if the paths
to the root overlap. A matching of cross links alone need not
contain a ring. The density and turn hypotheses of the mixed-block
theorem have not been forced in this partition.

## Verification

Run from the repository root with Python 3 and a C++17 compiler.

    python3 evidence/replay_boundary017.py --output /tmp/boundary017.json

The replay regenerates the order-24 search without cached
subtrees, checks the cluster expansions and verifies the mixed
parameter ranges. The [earlier forest](../boundary014/forest/README.md)
and [stationary tests](../boundary016/stationary/README.md) are
also rerun. The programs check the specified finite objects.
The structural implications are written mathematics outside Lean.
