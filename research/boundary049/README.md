# 049 · Four-edge cuts, terminal routing and actual minor lengths

**The general conjecture is open here.** The new results give
a structural restriction on arbitrarily large primitive cubic
cores. The restriction also holds when the surviving graph
comes from any of the [seven substitutions](../boundary046/obstruction/README.md#seven-exact-regions).
A dyadic cycle means a simple cycle of length $2^k$ for $k\ge2$.

## What a large surviving core now needs

Let $Q$ be finite, simple, 3-connected and cubic with every
three-edge cut trivial. In $U\subseteq V(Q)$ write $m=|U|$
and $b$ for the number of edges leaving it. Suppose the
expansion on $U$ contains no dyadic cycle. A shore below has
four edges out and at least four vertices on either side.

* **If $Q$ is cyclically 5-edge-connected, $m\le C(1+b)$.**
  More generally [the packing theorem](packing/README.md)
  gives $m\le C(1+b+r)$ where $r$ counts a maximum packing of
  disjoint shores of bounded order in $U$. In a surviving
  sequence with $b=o(m)$ and $m\to\infty$, for every fixed
  $a,\epsilon>0$ disjoint shores of orders $[a,M_{a,\epsilon}]$
  cover at least $(1-\epsilon)m$ sites eventually. These
  constants are non-effective.
* [Contracting maximal shores](packing/EXPOSURE.md) avoiding
  **any** sparse protected set including the boundary leaves
  a sublinear quotient when at least four sites are protected.
  This gives a [branching test](packing/BRANCHING.md). For
  each fixed minimum child order, [a bounded actual shore
  failing that test](packing/FAILURE.md) must recur at least
  linearly often in disjoint copies. Each needs **at least
  four children**, even though there may be arbitrarily many
  ordinary vertices between children. The reduction leaves a
  precise sufficient target on 4-regular hypergraphs of pairs
  and triples.
* A [typical local limit](packing/LIMIT.md) is exhausted by
  shores. It has **exactly four** as the maximum number of
  disjoint rays, with a [partial order of width at most two](packing/LAYERS.md)
  describing the steps between cuts. It must have [ordered
  tripods with large jumps](packing/JUMPS.md) in the actual
  lengths. This last restriction includes all seven substitutions.

## How the routing works

The key [five-edge theorem](hyper/FIVE.md) applies to any
finite loopless multigraph with at least two marked vertices,
all cuts separating marks of size at least five, and all
unmarked degrees at most three. One closed trail visits every
mark. At a degree-five mark one can specify exactly two or
four incidences and **every** pairing of them in advance.
The proof uses the [Kaiser–Vrána skeletal partition result](hyper/PARITY.md)
and a separate matroid argument in the equality case. This
allows [arbitrary branching and arbitrary gaps](hyper/README.md)
for nested five-edge shores under the stated cut hypothesis.
See also the [cut repair](hyper/DEFECT.md) and [counting lemma](hyper/COUNT.md).

In the packing proof the child boundaries can initially be
arbitrarily large fixed integers. Identify a small set of
sites and try to delete excess outlets at many pieces at once.
Any failed trial must touch a short cut having marks on both
sides. Repeatedly removing trees through the marks puts the
union of **all** such cut edges in a sublinear set, by the
[previous path theorem](../boundary048/local/CORES.md).
This permits enough simultaneous deletions to apply the
five-edge theorem. A single tour lifts to actual disjoint
paths meeting linearly many sites, in contradiction with
that same path theorem. The argument stops at boundary four.

Additional routing results give independent ways of testing
a specific graph.

* [Three children at a four-edge root](ports/FOUR.md) always
  pass. The proof reduces to two multigraphs with five rooted
  types. The [standalone checker](ports/verify_four.py)
  verifies all 40 displayed trails. Run
  `python3 -I research/boundary049/ports/verify_four.py`.
  The cut reductions and coverage proof are mathematical.
* [Reservation by matroid union](routing/README.md) handles
  a partition into children of boundary at most six, with
  an [exact exceptional shape for parents of boundary six or seven](routing/SIX.md).
  A [24-vertex primitive graph](routing/CONTROL.md) realizes
  failure for particular prescriptions. It contains squares.
* The [six-incidence test](ports/README.md) is exact for
  subcubic pieces, using a [three-edge lemma](ports/THREE.md)
  and [compression](ports/CENTRAL.md). See [primitive pieces](ports/ASSEMBLY.md),
  [arbitrary depth with small boundary and singletons](ports/DEPTH.md)
  and [unbounded boundary relative to cyclic connectivity](ports/LARGE.md).

## What happens to lengths in a large minor

[Lean](../../Erdos64/MinorLengths.lean) constructs actual
simple cycles with exact length and support from two or
three rows and columns of a complete bipartite minor. It
also constructs the path data from connected branch sets,
with the **two contact edges** counted at every column.
See the [independent signatures](../../MinorLengthsChallenge.lean)
and [comparison and audit](../../verification/research049/README.md).

* In the [three common-leaf trees](minor/TREES.md) actual
  distances give a sufficient two-level test. Three full
  binary trees of equal positive height suffice for **any**
  leaf identifications. [Two deletions](minor/HUBS.md),
  [arbitrary roots](minor/ROOTS.md) and [simultaneous splits](minor/GLOBAL.md)
  constrain all the attainable cost sums if no dyadic cycle exists.
* A [finite ordered diagram](length/README.md) can be extracted
  from a large enough minor in a subcubic graph. With bounded
  lengths and the stated gcd condition, all but boundedly
  many lengths must share one prime divisor. See [costs](length/COSTS.md)
  and [rigidity](length/RIGIDITY.md). The [extra edges](length/EARS.md)
  required by cubicity give a [volume lower bound](length/VOLUME.md)
  of order $n^2\log\log\log n$ for $n$ ordered columns with
  arms at most five and [bounded variable gaps](length/VARIABLE.md)
  in a dyadic-free 3-connected cubic graph.
* For three disjoint rays in a 3-connected cubic graph with
  ordered tripods and bounded arm and gap lengths, [every
  sufficiently large even length occurs](length/ALL.md).
  The [sparse version](length/SPARSE.md) permits unbounded
  lengths between sparse opportunities to change the cost.
  The [congruence version](length/INFINITE.md) gives a
  separate proof under more restrictive arm hypotheses.

## Attribution and scope

The new comparison covers just the five minor theorems. The
structural results are written proofs. They use prior packets
and the outside theorems cited in the individual arguments.
There is no new exhaustive graph census or claim of priority.

Two recent comparisons are useful. [Manuel Tröger](https://zenodo.org/records/24579634/files/main.pdf)
gives sharp width thresholds including the order-105 example
at treewidth four avoiding 4, 8 and 16. [Packet 047](../boundary047/tree/README.md)
permits 32 there. [Michael Devine](https://zenodo.org/records/25075222/files/cycle-space.pdf)
proves a dyadic even edge set at minimum degree three. The
[localized count](packing/EVEN.md) explains why even exponentially
many such sets still leave the single-cycle question.

See [continuation](../../docs/CONTINUATION.md#after-the-minor-and-routing-tests)
for the remaining implication. In particular the unrestricted
reduction still has noncubic cores, and the new asymptotic
bounds leave orders below their thresholds unresolved.
