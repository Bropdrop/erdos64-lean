# Forcing ordered choices and selecting two closing positions

This packet starts at `2a5fd9f51fc4eaa2165c054a65561be7c763a59e`
on `research/odd-descent`. A dyadic cycle means a simple
cycle of length $2^j$ for $j\ge2$. The full Erdős–Gyárfás
conjecture remains open here.

## From many short cycles to independent choices

The following are the main stages. Their hypotheses differ.

1. [A packing of bounded subdivisions](packing/README.md).
   There are absolute constants $\eta>0,b$ such that any
   nonempty finite simple dyadic-free graph on $n$ vertices
   with at most $\eta n$ degrees below three contains more
   than $\eta n/b$ vertex-disjoint subdivisions of $K_4$,
   each of order at most $b$. The six paths can have
   different lengths. This uses a [finite series-parallel
   calculation](packing/PROFILES.md), the earlier expansion
   arguments and Liu and Montgomery's [high average degree
   theorem](https://arxiv.org/abs/2010.15802v2). See
   [packet 041](../boundary041/recursive/UNIVERSAL.md#relation-to-earlier-results)
   for the relation to Nostos's work.
2. [Attaching the pieces](hubs/SUBDIVISIONS.md). Disjoint
   paths from prescribed sets can reach distinct landings
   on the same subdivision. In the selected graph two of
   three starts can remain in an arbitrary positive-density
   target set even when the third may have to be [near a
   high-degree vertex](hubs/MIXED.md). This step controls
   which starts are used and does not demand that all
   vertices have bounded degree.
3. [Putting them in order](ordered/README.md). For any
   fixed $k$ the selected graph of packet 039 or the larger
   selection of packet 041, with **arbitrary degrees**, has
   linearly many disjoint bounded configurations containing
   a path through $k$ subdivisions with independently
   adjustable lengths. This holds at sufficiently large
   order even after deleting $o(n)$ vertices. Between
   the same ends one gets a progression of $k+1$ lengths
   with positive step at most $b$. There is a separate
   [quantitative proof](packing/CHAINS.md) for 2-connected
   bounded-degree graphs at minimum degree three.
4. [Actual simple cycles](ordered/CYCLES.md). In bounded-degree
   3-connected dyadic-free graphs the construction forces
   arbitrarily many independent operations on one simple
   cycle as order grows. For fixed $k,\epsilon$ all but
   $\epsilon n$ edges can individually be prescribed as
   the initial closing edge, with bounded configuration
   size depending on $k,\epsilon,\Delta$. A length-two
   path can also be prescribed with the analogous exception
   count. The proof uses [a local limit](ordered/LIMIT.md),
   exclusion of two ends and disjoint rays. The four costs
   in each operation obey $c_1+c_2-c_3-c_4=2$.
   This is a **signed** relation. It need not give an
   increment of two within that single operation.

## When the costs suffice to reach a power

On a geodesic $x_0,\ldots,x_n$ let $D_i$ be the larger of
the worst distance from $x_{i-1}$ to $x_{i+1}$ after
removing $x_i$ and optionally one further vertex keeping
the ends, and the distance from $x_{i-1}$ to $x_{i+2}$
after removing both intermediate vertices when applicable.

[The detour theorem](route/README.md) proves that for every
$C$ there are finite $K,n_0$ such that on every such
geodesic of length $n\ge n_0$ in a dyadic-free graph,
$$
                  \sum_{i=1}^{n-1}\min(D_i,K)>Cn .
$$
Only these tests on the geodesic matter. We impose no
degree bound and require no splitting theorem in this
argument. In particular bounded average distance forces
a dyadic cycle, even allowing $o(n)$ arbitrary exceptions.

* [A stationary collection of bypasses](route/MEAN.md)
  gives [three working paths](route/RAILS.md) and two
  paths with bounded mean cost for [travel between them](route/TRANSFER.md).
* [Gaps in contacts](route/GAP.md) force interleaved routes
  with a signed difference of two. In the complementary
  case every position has a connection. The [two closing
  costs](route/PERIOD.md) can then be chosen to reach the
  required residue even when changes have a large common
  divisor. [A density argument](route/PLACE.md) puts a
  power in the attainable set.
* [Two counterexamples to weakenings](route/CONTROLS.md)
  show why both deletion tests enter. Another
  [cubic family](packing/CONTROL.md) shows that exclusions
  up to a fixed length and a dense packing by themselves
  permit quadratic travel cost in the number of subdivisions
  visited. Its longer cycles are unrestricted.

## Two classes with no order cutoff

* [Treewidth at most three](tree/README.md) and minimum
  degree at least three force a simple cycle of length
  **4, 8 or 16** in every nonempty finite simple graph.
  Even total deficit at most two suffices with **32**
  added to the list. The proof verifies inductive tables
  for width-three decompositions with unrestricted branching.
  A 106-vertex control shows why 32 matters at deficit two.
  Its cubic completion has treewidth four.
* [Disjoint decagons joined by a matching](pivot/README.md)
  force a dyadic cycle when every corner has a link, allowing
  just one link on a designated starting block. Parallel
  pairs must have contact distances three or five at both
  blocks. In particular a simple projection suffices, with
  arbitrary triangles and squares. The proof uses
  [both](factor/README.md) [pivots](pivot/FINISH.md).
  A [separate large-girth theorem](factor/SCALES.md)
  permits unbounded block lengths $14,18,22,\ldots$ and
  matching coverage of at least $999/1000$.

## Verification scope

[Lean](../../Erdos64/CapPlacement.lean) verifies the choice
of two closing positions for bounded costs and unit changes
of two, and the conclusion for an explicit supply of simple
cycles. The new [independent specification](../../CapChallenge.lean)
has its own sandboxed comparison. The structural constructions
above are written proofs, with the finite parts checked by
`python3 evidence/replay_boundary042.py`. The
[archive](../../verification/research042/README.md) separates
the two forms of evidence. No historical priority claim is made.
See [the exact remaining difficulty](../../docs/CONTINUATION.md#after-forcing-ordered-choices).
