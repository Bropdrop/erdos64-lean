# Choosing paths and reducing the odd part

A length is **dyadic** here if it equals $2^k$ with $k\ge2$. Write
$D(G)=\sum_v(3-\deg_G v)_+$. All cycles and paths used as witnesses
are simple. The conjecture remains open in this work.

## What can reduce the odd part?

Uniformly expanding each edge into $2^s$ edges preserves the odd
part of **each** cycle length. One can pass to a smaller graph,
choose a different cycle there, and expand it. A bound on its girth
alone need not yield odd part one. A [20-vertex cubic example](PARITY.md#a-concrete-stop-for-uniform-compression)
admits no smaller uniform dyadic subdivision even with $D\le1$.
Its girth is six, but it has 21 cycles of length eight.

There are three ways to use the freedom of choice.

* [Signed detours](DETOURS.md) change a cycle of least odd part
  $m>1$. For length $mM$ with $M$ a power of two, compatible
  shortenings by $d_i$ satisfy $\sum 2^{v_2(d_i)}\le M-1$.
  Otherwise a different simple cycle has smaller odd part. Choosing
  the longest cycle attaining $m$ also bounds mixed changes. The
  bounds have sharp local examples with degree-two vertices.
* [Selecting columns and rows](POLYNOMIAL.md) gives a four-cycle
  or a uniform subdivision of length two of a smaller graph with
  $D\le1$ in every bipartite graph on at least two vertices with
  $D\le3$. With the [global order minimum](../../docs/TERMINAL_SELECTION.md)
  this excludes even a spanning such subgraph. The proof handles
  arbitrary degrees. A second selection using three colors excludes
  subcubic bipartite subgraphs containing a cycle with $D\le5$,
  and also those with $D=6$ and unequal part sizes. Thus a cubic
  minimum needs at least four edges deleted to become bipartite. If deleting a single vertex makes the minimum bipartite,
  [its degree is at least seven](ONE_VERTEX.md).
* [Changing turns](reroute/HIGH.md) forces odd part one in a
  nonempty finite graph with $D\le1$, girth at least six and a
  spanning hexagon factor. Parallel links and high degrees are
  allowed. [Longer blocks of odd part three](THREE_BLOCKS.md)
  admit a related sufficient test with a simple link graph. For
  length twelve, triangle-freeness of that link graph suffices
  when every corner can depart, with one starting block allowed
  only one link. No spanning assumption is needed in that test.

These are written arguments. The incidence proof's counting identity
and the second selection should be distinguished from the Lean
cubic-column theorem below.

## Two Lean proofs

The [route statements](../../RouteChallenge.lean) take actual paths
inside disjoint fibers joined end to start in cyclic order.
[Concatenation](../../Erdos64/RouteRing.lean) gives distinct vertices
before the return and length equal to the sum of path vertex counts
when that sum is at least three. Suppose two possible counts at
position $i$ are $a_i,a_i+q d_i$, where $q>0$ and
$d_i\le1+\sum_{d_j<d_i}d_j$. Sorting increments shows inductively
that there are no holes in the subset sums of the $d_i$.
With $A=\sum a_i$ and $U=A+q\sum d_i$, every power of two at least
four in $[A,U]$ congruent to $A$ modulo $q$ is therefore attained.
For dyadic step $q=2^s$, $A\ge3$, $q\mid A$, $U\ge2(A-q)$
suffices. Indeed when $A$ is not a power of two, the preceding power
is at most $A-q$. See [arithmetic](../../Erdos64/RouteArithmetic.lean)
and [the cycle and terminal path](../../Erdos64/RouteChoice.lean).

The [parity statements](../../ParityChallenge.lean) start from
nonempty finite columns $X$ and rows $Y$ with $|Y|\le|X|+1$.
Each column occurs in three rows. [Binary selection](../../Erdos64/ParitySelection.lean)
finds a nonempty subset of columns even on all but at most one row.
For the graph conclusion the rows have size at most three, and the
two sets must occur injectively and disjointly with the indicated
adjacencies. Extra edges are allowed. [Trimming](../../Erdos64/ParityTrim.lean)
and the [degree proof](../../Erdos64/ParityDegree.lean) give a square
or a smaller graph of deficit at most one. Assuming
`OneDeficitBound` at the ambient order, a simple dyadic cycle in the
smaller graph [doubles](../../Erdos64/ParityLift.lean) to give the
[result in the original graph](../../Erdos64/ParityReduction.lean).
In both theorems, if deleting $r$ leaves no dyadic cycle, opening
the forced cycle at $r$ gives a path between distinct neighbors in
the deletion of length $2^k-2$.

## Where the paths come from

1. [Density](DENSITY.md) allows a constant fraction of missing
   degree in the earlier extraction proof. Every maximal packing
   through the stated cutoff in a graph of deficit at most one
   without a dyadic cycle gives bounded mean attachment depth.
   [Gates](trees/GATES.md) describe attainable meeting depths.
   [Joint choices](trees/JOINT.md) require compatible descending
   paths. An explicit pair of examples shows why independent
   extrema may overestimate the attainable sum.
2. For unrestricted maximal cycle packings, [the leftover forest](forest/README.md)
   supplies disjoint short links in the cubic case. See also
   [degree counts](forest/DEGREES.md), [transport](forest/TRANSIT.md)
   and [unbounded degrees](forest/WIDE.md). For mixed lengths,
   [flow](scales/FLOW.md), [ranges](scales/RANGES.md),
   [return paths](scales/RETURNS.md) and [weighted choices](scales/WEIGHTED.md)
   give sufficient conditions for the arithmetic to work.
3. [Bands of lengths](bands/README.md) lead to a [fractional
   matching estimate](bands/FRACTIONAL.md) including regular graphs
   of every degree at least three. For arbitrary degrees,
   [concentration](HUBS.md) controls incidences on small vertex sets.
   The [two-distance path estimate](TERMINALS.md) is also stated
   separately. The [short-contact estimate](bands/CHUNKS.md) and
   [minimum under uniform subdivisions](ODD_PART.md) give the
   stated asymptotic odd-part bound with no supplied partition.

## Relation to the large-girth report

Nostos, [*Power-of-two cycles in graphs of large girth*](https://doi.org/10.5281/zenodo.24635956),
Theorems A and B, reports an absolute girth threshold and a linear
packing of bounded-length cycles in minimum degree three under
dyadic avoidance. The first claim already implies a stronger,
**constant** odd-part bound by taking a shortest cycle in a failure.
The PDF consulted has SHA-256
`12b27e5ba474d07bb1ae2e7a2664ac2eed7f166219912375b40c6cb91bec3ab7`.
We have not independently verified that report's Lean development.

Credit for the overlapping method of enlarging a deleted set by
disjoint paths of dyadic length and marking degree-two neighbors
is due to Appendix B of that report. Its proof uses a list of
forbidden distances and the high average degree theorem of Liu and
Montgomery. Here the two-distance calculation uses only lengths
two and $2t$, and the path collection bound follows from the chosen
minimum and uniform lift. This packet does not invoke Theorems A
or B in its proofs or claim priority for a large-girth conclusion.

## Reproduction and limits

Run `python3 evidence/replay_boundary011.py`. It hashes the packet
and reruns seven scripts. [Joint choices](trees/JOINT.md),
[irreducibility](PARITY.md), [incidence counts](POLYNOMIAL.md),
[hexagon turns](reroute/HIGH.md) and [twelve-cycle turns](THREE_BLOCKS.md)
specify coverage. The turn checks enumerate local configurations
under the restrictions proved in the text. The computations do
not classify all graphs or verify the written proofs in Lean.
