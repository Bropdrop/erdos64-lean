# Parallel links, shared vertices and missing positions

This packet continues [the three-cycle argument](../boundary019/plain/TURNS.md)
from `e4192cf843bdd974754a42a3ccbc44cb7039cfd1`.
A dyadic cycle is a simple cycle of length $2^k$ with $k\ge2$.
All results here concern finite simple host graphs. Extra edges
are harmless. None requires a degree ceiling or a smaller-order
hypothesis. The general conjecture remains open.

## What supplies the exits?

The cleanest new [theorem](HUBS.md) takes disjoint pentagons
and assigns one outside neighbor to every position, allowing
positions on **one** pentagon to be unassigned. There must be at
least one assignment. Each used neighbor must be chosen by at
least two different pentagons. Then the host contains a dyadic
cycle. There is no bound on how many blocks choose the same
outside vertex.

The proof runs the longest-path argument in the incidence graph
itself. Returns can end at an earlier outside vertex. In a
comparison the later target is forced to be a block, which is
exactly what preserves the parity argument after dividing the
incidence lengths by two. If the final step can always return to
its immediate predecessor, it forces a private parallel link.
A second double at the penultimate block is impossible. Two
doubles using distinct hubs explicitly give a 16-cycle. Going
back one more step then supplies the missing comparison.

* [Parallel links](chains/README.md) gives the direct proof for
  two-edge paths with disjoint interiors, and permits mixed
  one- and two-edge paths under a divisibility condition.
* [Boundary consequences](BOUNDARY.md) apply to every selection
  on separated pentagons in any hypothetical minimum. Every
  subfamily admits a deletion exposing a private outside neighbor.
* [Missing positions](missing/README.md) and the
  [triangle repair](missing/TRIANGLES.md) allow many blocks with
  only four assignments. For example, in a simple graph of
  two-edge links with disjoint interiors it suffices that the
  blocks with a missing position are pairwise at distance at
  least three. The incidence version allows hubs of any degree.

## When every block has a missing position

[Switching circuits](four/README.md) works without a spacing
assumption. Take four occupied positions on every pentagon,
one two-edge link per occupied position, disjoint interiors and
a simple graph of links. Pair the first two and last two occupied
positions in order starting after the missing one. If the resulting
circuits each visit distinct blocks, the host has a dyadic cycle.
Different circuits may share arbitrarily many blocks. In a failure,
[three meetings](four/DOUBLE.md) would give an even ring with one
or two far turns. Two meetings force even circuit lengths with sum
10 modulo 16.

[One self-repeating circuit of at most 16 links](four/WORDS.md)
also suffices. The finite check treats the alternating visits.
[Nonalternating visits](four/PENDANT.md) admit a direct proof
by rejoining disjoint sets of leaves. The threshold is sharp if
one only uses the links of the single circuit. The 17-link
example has degree-two vertices and does not fill four positions
everywhere. At any length, a [simple near path](four/PATH.md)
edge-disjoint from a simple near ring meets it at most twice.

The key to the switching proof is an actual lift even through
a pentagon visited twice.
Select a connected set of $r$ circuits of total length $N$ in links,
touching $e$ pentagons twice. Switch the pairs on a spanning tree.
This gives simple cycles of all lengths
$$
                   3N+r-1+3k,\qquad 0\le k\le N-2e.
$$
This formula survives repeated visits, yielding a
[local extension and parity test](four/REPEATS.md). The [small case](four/SMALL.md)
uses three finite checks of short rings and one finite check of
degree patterns. The [large case](four/LARGE.md) uses averaging
with fifteen rational inequalities. Two [infinite control families](control/README.md) show
why counting two assignments on a single block as sufficient, or
allowing two consecutive missing positions everywhere with parallel
links, can fail. Both families contain vertices of degree two.

## More than two choices of turn type

The [mixed block proof](abstract/README.md) permits cycles of lengths
$5a,7a$ for a common dyadic scale $a$, with marked positions spaced
$a$ edges apart. A seventh comparison resolves the last ordering.
The link graph must be simple with the stated full coverage except
possibly on one block and the stated total length on each ring.
[Variable link lengths](abstract/DISCOUNTS.md) extend the arithmetic
under explicit residue and intersection conditions.

## Lean and finite evidence

The [independent specifications](../../TurnChallenge.lean) and
[proofs](../../Erdos64/TurnSums.lean) are at
`44d0520675a06ed859f3469596ee9afe45abc505`.

* `Erdos64.pentagon_turn_counts` takes $m\ge2$ blocks, $b\le m$
  direct links with $3\mid b$, and either $f=1$ far turn or $f=2$
  with $m-b$ even. It finds counts $x\le m-f,y\le f$ and $k\ge2$
  with $3m+f+3x+y=2^k+b$.
* `Erdos64.pentagon_turn_cycle` uses the same count conditions
  on actual tagged pentagons. Each step joins distinct contacts
  using a pentagon arc and a direct edge or a path of length two
  to the next block. The tag separates the blocks and their
  optional outgoing middle vertices. The theorem concludes
  `HasDyadicCycle G` in the original graph. The proof selects
  the turns, proves local injectivity, verifies all joining edges
  including the last and invokes the Mathlib simple-cycle lift.

These Lean results certify a given ring. The structural arguments
producing the rings and the switching proof are written mathematics.
Run `python3 scripts/verify_comparator.py --target turn` for the
formal comparison and `python3 evidence/replay_boundary020.py`
for the separate checks. The latter reconstructs the cases rather
than trusting a search verdict. The remaining issue is to force
an adequate collection in the [unresolved graphs](../../docs/CONTINUATION.md).
