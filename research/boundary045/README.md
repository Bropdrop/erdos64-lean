# Short planar cycles and the lengths available at a branch

Starting commit `59ad39a35bb0e034067f3e18e6d897a4c0f4eb0a`.
The full conjecture is open here. This packet pursues the
[sparse path case](../boundary044/tests/SPARSE.md) and
also gives results with **no order cutoff**.

## Planar graphs

* [Triangle-free planar graphs](planar/TRIANGLE_FREE.md)
  of minimum degree at least three, finite, nonempty and
  simple, have a simple cycle of length **4, 8 or 16**.
  This hand proof permits vertices of arbitrary degree.
  In fact for order at least two, total positive degree
  deficit at most three suffices when the deficient vertices
  lie on one face. The key separation test cuts two edges
  and one vertex, so certain small dual patches still have
  connected complements in an irregular graph.
* In a [3-connected cubic plane graph](planar/README.md)
  other than $K_4$ in which every three-edge cut isolates
  a vertex, the same lengths suffice **avoiding any two
  specified cofacial vertices**. Opposite vertices of a
  cube show why arbitrary pairs were excluded.
* [Replace any subset of the vertices by triangles](inflate/README.md),
  assigning the old incidences bijectively. There is a
  simple cycle of length **4, 8, 16 or 32** avoiding one
  specified original vertex's entire replacement. This
  result uses a finite local certificate. Lowering 32 to
  16 in the same search for transfers failed. No obstruction
  to the stronger theorem follows from that failure.
* The [four-piece reduction](branching/FOUR.md) gives the
  same four lengths in **any cubic planar graph excluding
  the specified seven-vertex subgraph**, without a connectivity
  assumption. Two triangles connected by an edge and a
  second link of length two at different ends form that
  subgraph. In particular it suffices to forbid edges
  joining vertex-disjoint triangles.

### Prior work

Heckman and Krakovski, [Erdős-Gyárfás Conjecture for Cubic
Planar Graphs](https://doi.org/10.37236/3252), Electronic
Journal of Combinatorics 20(2), P7 (2013),
[Theorem 1.1](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v20i2p7/pdf),
already prove the existence of a cycle of length
$2^m,\ 2\le m\le7$ for all 3-connected cubic planar graphs.
They ask about reducing the upper exponent to four and cite
Daniel and Shauger for planar claw-free graphs. See also
[Ducoffe and Dumitru](https://arxiv.org/abs/2609.28594) for
background and finite checks. Here the shorter list, the
allowance of irregular triangle-free graphs, the specified
avoidance conditions and the different connectivity hypotheses
are important. We make no priority claim. We do not resolve
the shorter-list question for all 3-connected cubic planar
graphs.

## All cubic graphs and the role of branching

The [reduction](branching/FOUR.md) also applies without
planarity. Any cubic counterexample would contain a graph
built from a 3-connected cubic core, with only trivial
three-edge cuts, by removing one vertex and substituting
pieces of just four kinds. The attainable interval on each
core cycle is explicit. Avoidance implies a signed edge
cost of at least three on every cycle and a lower bound
on the total cost in every bridgeless subgraph. This leaves
an unrestricted core problem, even with all singleton pieces.

* [Uneven branching](branching/UNEVEN.md) handles arbitrarily
  unbalanced binary substitutions with bounded cubic cores
  and bounded leaves under the listed connectivity conditions.
  Dyadic-free orders are bounded. For arbitrary branching,
  at each fixed size cutoff a positive proportion of nodes
  must obstruct passage through all large children. There
  must also be actual cycles of even lengths $a,a+2,\ldots,a+2k$
  with $a=O_b(k)$ and $k=\Omega_b(n^{\log_{b-1}2})$ for the
  common size bound $b$. The implied constant need not allow
  passage to the next power.
* [Petersen substitutions](branching/PETERSEN.md) instead
  force a dyadic cycle for sufficiently large minimum leaf
  depth $h$ when the maximum is at most $26h/25$, including
  arbitrary bounded admissible leaves and incidence assignments.
  This addresses the family used to preclude a general
  path-packing argument based on degree, connectivity and
  fixed girth alone.

## Averages and actual lifts

[Three-port pieces](average/README.md) with 3-connected
center completions, excluding a triangle and cycles of
length 4 or 8, have maximum passage length at least twice
minimum on average over their three turns, counting vertices.
[Strictness](average/STRICT.md) uses 29 finite cases and
gives total excess at least one, sharp in order seven.
Individual turns can fail doubling.

The [weighted cycle argument](average/WEIGHTED.md) turns
a **positive degree-weighted mean** into a single simple
cycle of positive mean with prescribed zero edge-bit sum,
outside any sufficiently small set meeting all short cycles.
Its proof uses two returns constructed one block before
the end of a maximal path. Together with [gap filling](average/LIFT.md)
it forces a dyadic cycle when bounded nontriangle pieces
with 3-connected center completions replace the vertices
of a cubic graph of sufficiently large girth. Bridges are
allowed. For partial decompositions covering more than
three quarters of the degree mass by such sites, failure
forces a large set of disjoint short quotient cycles under
a quotient degree bound. The bound on the mass of a set
meeting all short cycles holds without a degree bound.

## Verification

[Lean](../../Erdos64/PassageScale.lean) proves the numerical
passage selection and its conditional graph consequence.
The [independent target](../../PassageScaleChallenge.lean)
includes the actual simple-cycle realization hypothesis.
The structural arguments above are written mathematics.

Run `python3 evidence/replay_boundary045.py` from the root.
This regenerates the short arm check, the optional independent
planar wheel test and the integer certificate check for
triangle expansions. The checks enumerate local possibilities,
not graphs up to an order bound. Coverage arguments accompany
the respective proofs. See [verification](../../verification/research045/README.md)
and [remaining targets](../../docs/CONTINUATION.md#after-the-planar-and-branching-results).
