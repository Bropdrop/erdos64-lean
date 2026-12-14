# Four-edge cuts, simultaneous turns and simple path lengths

Starting revision `fec217f1fdba6d698dd9ed4b5d6b8a44862b2717`.
Erdős 64 remains open. The graph in the main applications is the
primitive cubic carrier $Q$ of [packet 049](../boundary049/README.md).
It is finite, simple and 3-connected, with only trivial three-edge
cuts. A region $U$ has $m$ sites and $b$ outgoing edges. We allow
the [seven assignments](../boundary046/obstruction/README.md#seven-exact-regions),
including the original graph. Dyadic means a simple cycle of length
$2^k$ with $k\ge2$.

## A new sufficient condition on whole families

Fix a spanning 2-factor meeting every four-edge cut of $Q$.
Existence is a **known theorem** of [Kaiser and Škrekovski](joins/ALL.md).
Contract its cycles, drop loops and retain parallel links. All
nontrivial cuts of this quotient have size at least five.

[The seven-link theorem](joins/SEVEN.md) proves the dyadic conclusion
in the actual expansion whenever $m>C(1+b)$, for an absolute
non-effective $C$, under the following conditions on one such factor.

* Each cycle has at most seven links to other cycles.
* In the subgraph induced by cycles with six or seven links,
  each component has at most one cycle, counting parallel pairs.

The proof gives a stronger bound with explicit additive penalties
for violations. It uses [a lower bound on total excess degree](joins/EXCESS.md)
for **every pair** of edge-disjoint spanning trees in any surviving
sequence. A [second routing theorem](joins/TURNS.md) permits arbitrary
degrees when a component inequality holds. It uses the actual cyclic
orders to realize simultaneous turns and counts disjoint paths when
a single circuit is unavailable. For an arbitrary sequence surviving
with $b=o(m)$ the component inequality must fail by a linear amount
for **every** connected spanning even selection in the quotient.

[One matching across a hierarchy](joins/README.md) and [the extension
to crossing cuts](joins/ALL.md) include separate proofs of the matching
inputs in this setting. [Prescribing any root turns](joins/ROOT.md)
still allows a spanning even selection in the reduced four-edge
problem of arbitrary order and every nonleaf node. It can be
disconnected. The bipartite leaf obstruction admits a one-site repair.

## Connected routing and larger boundaries

* [Certificates through six marks](ports/FINITE.md) settle the
  degree-four rooted test including any number of unmarked vertices
  of degree at most three. This strengthens [049's failure theorem](../boundary049/packing/FAILURE.md).
  A recurring bounded failing shore now needs **at least six children**
  in addition to its exterior mark. The independent checker covers
  16,596 prescriptions in the new five- and six-mark cases.
* [Allowing the root to have degree five](ports/REDUCTION.md)
  raises the cut bound for a minimal failure of that enlarged
  assertion to six on nonsingleton bipartitions. The unrestricted
  degree-six root version is false.
* [Two direct cut conditions](hyper/README.md), [up to four
  triples](hyper/RED.md) and [two classes of six-triple prescriptions](hyper/SIX.md)
  give connected routing with arbitrary mark counts in the stated
  reduced degree-four cases. With six triples and two omitted direct
  links there is an exact test for this method.
* [A different unrooted reduction](partial/README.md) gives a
  4-regular multigraph with prescribed pairings at some vertices.
  It needs only partial coverage with few changes. [The exact cost
  of joining circuits and matching exchanges](partial/MERGING.md)
  constrains every minimal choice.

## Keeping actual lengths

[The passage theorem](length/README.md) proves that for each $k$,
each of the six port pairs in every sufficiently large dyadic-free
four-edge shore has a progression of $k+1$ actual passage costs
with step two. The starting costs may differ. [Every connected
exhaustion](length/LAYERS.md) of the four-ray limit must have
superlinear jumps in layer order, and [intrinsic diameters](length/DIAMETER.md)
at least $c i^{1/3}$ infinitely often. The proofs use disjoint simple
paths and the lengths in the expanded graph.

## Evidence and limits

These are written arguments with the external theorems cited in
the individual notes. The [new Lean comparison](../../verification/research050/README.md)
checks the separate finite-graph step from even subcubic selections
to exact Mathlib simple cycles, disjoint paths and component counts.
The [independent trail checker](ports/verify.py) is Python. None of
the asymptotic arguments or the unrestricted rooted assertion is
claimed as a Lean result.

A [continuation record](../../docs/CONTINUATION.md#after-the-four-edge-factor)
gives the remaining structural alternatives and the separate
obstructions to a proof for general minimum degree three.
