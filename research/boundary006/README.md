# Simultaneous contraction and the remaining selection problem

The general conjecture is unresolved here. No example in this packet
is a counterexample to Erdős–Gyárfás.

## What is proved

* [The main Lean theorem](../../Erdos64/Contraction.lean) and its
  [independent statement](../../ContractionChallenge.lean) concern
  arbitrary finite nonempty simple graphs, with **global** order
  minimality assumed for a hypothetical counterexample. See the
  [proof guide](../../docs/CONTRACTION.md) for the hypotheses,
  the exact matching equation and the five conclusions.
* [Selection by layers](../../Erdos64/LayerSelection.lean) and
  [its application to matching cuts](../../Erdos64/SimultaneousCuts.lean)
  give a sufficient condition for **one** union defeating every cycle.
  A counterexample must have enough distinct even witnesses to meet
  every layer constraint. No proof here forces a shortage universally.
* [Packing matching cuts](PACKING.md) supplies many independent cut
  choices when the closed neighborhood of all high vertices is small.
  [Neighborhood contraction](STARS.md) gives an alternate even-cycle
  test with no regularity requirement. The [global note](global/README.md)
  covers arbitrary submatchings, overlapping cuts, layer counts and
  limitations of parity. These extensions are written proofs.
* The [two-terminal test](global/TERMINALS.md) and the
  [one-exception analysis](rooted/README.md) constrain bipartite
  pieces, path lengths and two-edge cuts. They use different notions of
  minimality. The arithmetic program checks possible spectra, without
  claiming that a corresponding graph exists.
* The [computer-assisted density refinement](density/README.md)
  proves $n-3h\ge10$ for a lexicographically minimal counterexample
  with $h\ge11$ high vertices. It closes the six unresolved
  order/degree-count combinations from packet 005. Using the published
  general order bound through 40 gives the inequality for all $h$.

## Testing the quantifiers

The cut parity argument eliminates odd witnesses. Even ones remain.

| Test | What it demonstrates |
|---|---|
| [Four-edge escape](matching/ESCAPE.md) | An irregular graph where every singleton and every matching cut of size at most three is blocked. The union of two blocked cuts defeats all witnesses. |
| [34-vertex graph](matching/README.md) | A triangle-free cubic graph with no C4 or C8, a matching cut, and a witness for every nonempty matching. A checked proof with 2,891 nodes covers all choices. |
| [Iterated cubic family](matching/README.md) | No fixed finite cutoff suffices, even in cubic graphs admitting matching cuts. |
| [Irregular family](matching/IRREGULAR.md) | The same obstruction can have one unbounded-degree vertex and no proper nonempty subgraph of minimum degree three. |
| [High-girth argument](matching/HIGH_GIRTH.md) | Arbitrarily high girth and minimum degree can coexist with singleton-gap obstructions for all nonempty matchings. These graphs have no matching cut. |

## Replay

From the repository root run

~~~sh
python3 evidence/replay_boundary006.py --rebuild
~~~

This runs the matching and escape checkers, arithmetic regressions,
the prerequisite packet 005 insertion verifier, and the new density
extension. It regenerates the matching proof in a temporary directory
and all three density streams, comparing the exact bytes. Omit
`--rebuild` to check stored certificates only. The report records
input hashes and exit codes. The detailed coverage arguments and
certificate formats are in the linked notes. This is separate from
Lean and the sandboxed comparator.
