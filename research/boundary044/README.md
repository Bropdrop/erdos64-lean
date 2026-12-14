# When long paths force a power of two

This continues [packet 043](../boundary043/README.md) from
[`a6af468`](https://github.com/Bropdrop/erdos64-lean/commit/a6af468e6940e836d37dfe930c01beba4fceb681).
A dyadic cycle is a **simple** cycle of length $2^k$ with
$k\ge2$. The general conjecture remains open.

## What is forced

Fix $\epsilon>0$. In each of the following classes there are
finite integers $L,N$ such that any graph on $n\ge N$ vertices
with **vertex-disjoint simple paths of length at least $L$
covering at least $\epsilon n$ vertices** has a dyadic cycle.

* [3-connected graphs of any fixed maximum degree](speed/PATHS.md).
* [3-connected planar graphs, without any degree bound](planar/CORE.md).
* [3-connected graphs excluding a fixed $K_{3,t}$ minor](planar/MINORS.md),
  also without any degree bound.

Thus a spanning path suffices at large order in these classes.
The first proof permits a 2-connected graph of minimum degree
three made 3-connected by a sufficiently small linear number
of added edges. The last two proofs allow sufficiently few
deleted edges by the same sequential formulation. The planar
argument allows even a nonplanar completion. All cycles are
in the starting graph. The thresholds are non-effective.

In both the planar and the excluded-minor settings we obtain
**linearly many edge-disjoint dyadic cycles of uniformly bounded
length** under the path hypothesis. [The cutoff proof](planar/SHORT.md)
only needs the two parallel connectors at one fixed scale.
This stronger conclusion also holds under the planar three-cut
hypothesis below. At bounded degree it gives vertex-disjoint
witnesses as well.

[The unbounded-degree theorem](speed/HUBS.md) also applies
to the selected graphs $K=J-e$ of packets 039 and 041, using
their full structural conclusions. In any growing dyadic-free
sequence satisfying those conditions, **every** packing by
$o(n)$ disjoint paths covers $o(n)$ vertices. This includes
a single longest path. We make no assumption that one failure
of the conjecture yields arbitrarily large minimal graphs.

There is also an application without a path hypothesis. For
each fixed $s\ge2$, every sufficiently large 3-connected planar
graph in which each three-vertex cut has a component of order
less than $s$ after deletion has a dyadic cycle. This includes
essentially 4-connected planar graphs. Otherwise [Tutte
paths](planar/CLASSES.md) force linearly many disjoint large
sides at each fixed scale in a growing dyadic-free sequence.
The [actual minimal three-port region](planar/CORE.md#the-three-port-region-has-bounded-order-if-planar)
of packet 041 has absolutely bounded order whenever it is
planar, even with unrestricted degrees. In fact [any planar
graph of minimum degree three](planar/CORE.md#an-application-inside-any-planar-graph)
has a uniformly short dyadic cycle or a bounded subgraph
with exactly three units of deficit and no proper region
of order at least four with deficit this small.

## Where the cheap interval comes from

In the [previous construction](../boundary043/CAPS.md)
two rails support ordered closing paths. Every pair of
closing positions gives actual cycles with independent
increases of two between them. A sufficiently long run
of bounded mean travel and a positive fraction of bounded
closing paths contradicts its interval bound.

1. [Pass to a stationary path](speed/PATHS.md) by rooting
   at a typical covered vertex in a putative sequence of
   failures. The paths become disjoint double rays. In
   the unrestricted-degree version first [delete high-degree
   vertices](speed/HUBS.md). Their former neighbors cannot
   have **any** path of length $2^k-2$ between them in
   the limit, by a finite count for each $k$.
2. [Remove the effect of the deletions](speed/MARKS.md).
   Such neighbors cannot even be present in the component
   of a stationary double ray. The signed four-path identity
   yields repeated increments of two, four or six. For four
   take a one-edge path off a modified ray to a mark. For six
   use a mark on the ray and odd exponents. In all cases two
   occurrences would give a forbidden path of length $2^k-2$.
3. [Prove positive speed](speed/README.md). If ambient
   distances grow sublinearly, close a long arc by a short
   return. Compress only the final part, leaving enough
   untouched pieces to adjust the simple cycle to a power.
   Positive speed and one end rule out a single marked ray.
4. [Repeated contacts with the same second ray](speed/PAIR.md)
   force the requested placement. Positive speed aligns the
   two orders after thinning. A bypass around a finite piece
   allows both travelers to pass without meeting. Recurrence
   gives linearly many disjoint operations on a run of linear
   cost and **all** the chosen closing paths are short.
5. [Contacts spread over many rays](speed/BLOCKS.md) give
   a different contradiction. Adjustable long paths link
   short branch paths. After thinning for disjointness and
   parity there are enough edges for the high average degree
   theorem of Liu and Montgomery. A cycle of $h$ such edges
   lifts to a simple cycle of length **exactly** $hP$, for one
   common power of two $P$. A parallel pair gives $2P$ directly.

## Two obstacles to stronger claims

* [Quadratic travel](tests/README.md). For arbitrarily large
  fixed girth, cubic 3-connected graphs can have the local
  four-path property on almost all vertices and admit long
  ordered systems while **every** run of $m$ sections costs
  $\Omega(m^2)$ in total travel. A matching upper construction
  verifies that runs exist. These graphs have explicit dyadic
  cycles and even linear-length simple cycles.
* [Sparse paths](tests/SPARSE.md). Other cubic 3-connected
  graphs of arbitrarily large fixed girth can force every
  $o(n)$ disjoint paths to miss all but $o(n)$ vertices.
  At a three-edge boundary, a path without an endpoint
  inside loses at least one of nine children. Again the
  examples have dyadic cycles.

Thus the requested interval cannot be forced from degree
and connectivity alone. The proof uses dyadic exclusion
essentially. The second example leaves the challenge of
using that exclusion across many scales when paths occupy
a vanishing fraction.

## Other restrictions on a counterexample

* [Variable closing lengths](lengths/README.md) allow sparse
  lists of costs. For bounded mean travel and a positive
  fraction of caps with maximum at least twice the minimum
  minus $B$ and gaps at most $2G$, dyadic exclusion requires
  $B+G=\Omega(m)$ on $m$ sections. A [control](lengths/CONTROL.md)
  tests the linear shortfall.
* [Isometric cycles](ends/README.md) give linear independence
  modulo all cycles of length at most any fixed $r$, witnessed
  by local parity tests. A separate [finite bound](ends/RANK.md)
  estimates the rank in terms of the detour threshold.
* [Chains of arbitrary width](expansion/README.md) imply a
  [diameter bound](expansion/DIAMETER.md) of
  $O(n/\log\log\log n)$ for a dyadic-free 3-connected graph
  or such a graph minus one edge, with no degree ceiling.

## Proof status

These are written arguments. They rely on the linked earlier
reductions, classical probability, and the stated external
graph theorems. No finite classification or new exhaustive
search is being asserted. The planar and excluded-minor
applications use their respective separator theorems.

The [new Lean proofs](../../Erdos64/BlockCosts.lean) and
[independent specification](../../BlockChallenge.lean)
cover the exact arithmetic in step 5 and its consequence
**given** simple-cycle realization, including a pair of
parallel links. The construction of those cycles, the
stationary arguments and the path-packing theorem are
outside that formal scope. See the [verification record](../../verification/research044/README.md)
and [remaining question](../../docs/CONTINUATION.md#after-the-path-packing-theorem).
