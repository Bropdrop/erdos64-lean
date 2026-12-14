# Primitive cubic cores, path coverage and shifted cycles

Starting point [25dc6f4](https://github.com/Bropdrop/erdos64-lean/commit/25dc6f436edc86315c73566aa027532c3e7dff81)
on `research/odd-descent`. A dyadic cycle is simple and has length
$2^k$ with $k\ge2$. The general conjecture remains open.

## Direct attack on primitive cores

Let $Q$ be finite, simple, cubic and 3-connected, with only trivial
three-edge cuts. Choose $m>0$ sites $U$ with $b$ outgoing edges.
At each site independently use any of the
[seven regions](../boundary046/obstruction/README.md#seven-exact-regions)
with arbitrary port assignments, keeping the edges of $Q[U]$.
**All singletons** means simply using $Q[U]$. The minor, genus,
boundary and treewidth hypotheses concern the carrier $Q[U]$.
All cycle conclusions concern the actual expansion.

1. If $Q[U]$ excludes $K_{3,t}$ as a minor, then
   $m>C_t(1+b)$ forces a bounded dyadic cycle. With twice the
   threshold it forces linearly many disjoint such cycles.
   The [proof](topology/README.md) passes through a one-ended
   limit. The [four-ray lemma](topology/RAYS.md) planarizes
   finite regions after removing four disjoint rays, using
   two applications of Seymour's two-path theorem.
2. If $Q[U]$ excludes $K_t$ as a minor and $k\ge1$, then either
   the expansion has $k$ vertex-disjoint dyadic cycles of length
   at most an absolute constant or
   $$
   \operatorname{tw}(Q[U])\le A_t\sqrt{b+k}\log(2+m/(b+k)).
   $$
   Thus any surviving whole core in a fixed proper minor-closed
   class has **at most logarithmic treewidth**. The
   [proof](topology/WALLS.md) extracts disjoint planar balls
   by [pairing the original wall contacts](topology/CHAIN.md).
   They must grow exponentially in the absence of short witnesses.
   The [scale estimate](topology/SCALES.md) gives many connected
   regions with only $O_t(\log^2 s)$ exits at order scale $s$
   when the initial boundary is sufficiently small.
3. If $m>C(1+b+g)$ for Euler genus $g$ of $Q[U]$, the expansion
   has at least $\eta m$ disjoint bounded dyadic cycles. A
   [new rim in a carefully chosen order](parallel/RIM.md)
   completes each large component to a primitive graph of
   controlled genus before applying the previous surface theorem.
4. With no minor or genus assumption and all dyadic lengths
   excluded, [every large region with small boundary](local/CORES.md)
   contains disjoint bounded children covering nearly all sites.
   They can simultaneously be required to contain $K_{3,t}$ minors
   for any fixed $t$, by increasing the minimum order and inverse
   boundary ratio in that proof beyond $2C_t$. The trace of
   **any** simple cycle, or even any collection of sufficiently
   few disjoint paths, must miss nearly all of these children.
   The same conditions can be imposed recursively at every node
   to any fixed depth. For prescribed $w\ge4$ and $a>w$, each
   child either exceeds width $w$ or contains a connected side
   of a cut of size $4$ through $w$ with both sides of order
   at least $a$.

These constants are uniform in the order and need not be
effective. No dyadic length is inferred from a minor.

## Four outgoing edges

In an actual primitive cubic graph a binary nested family of
four-edge shores admits a simple path between **any two prescribed
ports** of its root visiting every leaf. At least two of the
three pairings can also visit every leaf by two disjoint paths.
Consequently positive linear size of such a family forces a
dyadic cycle at sufficiently large root order. An assembly of
disjoint four-edge shores of bounded mean size has a similar
conclusion with few exits. See [routing and lifting](four/NESTED.md).
A separate [passage lemma](four/README.md) gives a strict
average inequality and gcd of differences one or two for all
six pairs, with a quantitative application to high-girth quotients.

## Unrestricted degrees and minimality

* [Splitting](local/README.md) and the [thin-ball estimate](local/BALLS.md)
  give a path bound in dyadic-free regions admitting a
  3-connected completion with few extra edges under the stated
  degree conditions. At arbitrary degrees there is a
  [smaller-obstruction alternative](local/REDUCTION.md). Failure
  of the path bound forces many disjoint bounded pieces admitting
  a dyadic-free reduction of total degree deficit at most two.
  The [parallel-pair argument](parallel/README.md) describes what
  survives when small genuine counterexamples are excluded.
* Even at unrestricted degrees, in a graph made 3-connected by
  sufficiently few edges, positive coverage by disjoint paths
  of sufficiently large minimum length forces linearly many
  bounded **edge-disjoint** dyadic cycles under either an excluded
  $K_{3,t}$ minor or sufficiently small linear Euler genus in
  the original graph. See [the cutoff proof](parallel/MINORS.md)
  and [the surface argument on ends](parallel/ENDS.md).
* Take a global least-order nonempty dyadic-free graph $H$ with
  $\sum_v(3-d_H(v))_+\le2$, breaking ties by fewest edges. This
  is the stronger two-deficit problem. Every nonempty
  [open packing outside triangles](shift/README.md) forces an
  even witness of length $P+2r$, where $P$ is dyadic and $r$
  counts the selected vertices visited. [Simultaneous selection](shift/SCALES.md)
  bounds the number of different higher shifts required.
  [Folding](shift/FOLD.md) gives a bounded shift inside any
  sufficiently large proper region relative to its deficit.
  For each edge a [cycle avoiding it at an endpoint](shift/EDGES.md)
  has $1\le r\le4$, or $1\le r\le2$ for primitive completion.
  The union for these shifts has at least $(6|H|+2)/5$ edges.

## Formal proof and scope

[Lean](../../Erdos64/ShiftedCycles.lean) proves exact
recombination of two simple cycles or a further intersection,
and its dyadic consequences. For example two cycles of lengths
$P+2,P+4$ sharing a common initial three-edge path and no
vertices away from that path give a simple $2P$-cycle. See
the [four independent statements](../../ShiftedCyclesChallenge.lean)
and [revision record](../../verification/research048/README.md).

The structural results above are written mathematics. They use
the references specified in the proofs and previous packets,
including the external finite checks of [packet 047](../boundary047/README.md).
No new finite enumeration or priority claim is made here.
[Continuation](../../docs/CONTINUATION.md#after-local-splitting)
records the surviving case. In particular there is no proof
that the shifted cycles have compatible powers and intersections
or that the four-edge cut family always exists.
