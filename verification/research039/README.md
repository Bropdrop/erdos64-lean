# Verification of the power-length contact path

The branch `research/odd-descent` resumed from
[`d75f1df`](https://github.com/Bropdrop/erdos64-lean/commit/d75f1df11713adf9749280a8b59625d5a498e9dd).
[RECORD.json](RECORD.json) records 32 successful commands
on the corrected formal revision with exact SHA-256 digests,
exit codes and input revisions. This includes the build and
audit driver, 29 independent comparisons, archive preservation
and packet 004 replay.

## Formal claim

[`Erdos64.collapse_contacts`](../../Erdos64/CollapseContacts.lean)
takes a finite simple graph $G$ with decidable equality and
adjacency, no simple cycle of length $2^k$ for $k\ge2$, and
`OneDeficitBound` at $|G|$. The latter means that every smaller
nonempty finite simple graph of total degree shortfall at
most one has such a cycle. It is an explicit hypothesis.

For disjoint finite vertex sets $C,T$, write
$r_v=|N_G(v)\cap T|$. Suppose
$$
  |C|+2\le|G|,\qquad
  \sum_{v\in C} r_v\ge3,\qquad
  \sum_{v\in C}(3-\deg_{G[C]}(v)-r_v)_+\le1.
$$
The conclusion is a Mathlib walk between distinct members of
$T$ satisfying `IsPath`, of length $2^j$ for $j\ge1$, with
support contained in $C$ and those two ends. The length-two
case is intentional. No minimum degree on $G$ is assumed.

See the exact [independent statement](../../CollapseChallenge.lean),
[import-only solution](../../CollapseSolution.lean), [report](collapse-comparator-result.json)
and [log](collapse-comparator.log). The comparison checks the
theorem and the definitions `HasDyadicCycle`, `degreeDeficit`
and `OneDeficitBound`. Lean, NanoDa and con-ron all accepted
the solution with the standard sandbox. The only foundations
used by the theorem are `propext`, `Classical.choice` and
`Quot.sound`. The independent statement's deliberate placeholder
is unreachable from the proof. See the full signatures and
dependencies in [axiom-audit.log](axiom-audit.log).

## Revision and checks

An initial comparison on `55be15d` rejected a statement mismatch.
The independent filter predicate used partially applied adjacency.
[`68f0b9f`](https://github.com/Bropdrop/erdos64-lean/commit/68f0b9fecf7477de608bddcda627b51187f47301)
makes the predicate an explicit lambda. The proof and its
hypotheses did not change. The entire suite was then rerun.
The [Lean 4.35.0 audit](result.json) covers 215 formal inputs,
122 proof modules and 3,047 declarations including 1,682 private
ones. Both hosted mathematical evidence runs passed on the
corrected [push](https://github.com/Bropdrop/erdos64-lean/actions/runs/49168562826)
and [PR](https://github.com/Bropdrop/erdos64-lean/actions/runs/49168569966).
The separate [ordered evidence workflow](https://github.com/Bropdrop/erdos64-lean/actions/runs/49168569470)
replays earlier finite calculations.

[`70c6fbd`](https://github.com/Bropdrop/erdos64-lean/commit/70c6fbd670bf5802d25d444d3af5faab65ad187f)
contains the [written proofs](../../research/boundary039/README.md).
The selection of a smaller region, simultaneous assignment,
ordering and length interval results are outside the kernel
checks. [`9633bbb`](https://github.com/Bropdrop/erdos64-lean/commit/9633bbb071228815fd3a37d55f44ffe5a6ce2477)
records the [remaining proposition](../../docs/CONTINUATION.md#after-choosing-both-contacts).
The 215 formal inputs have identical hashes at all three revisions.

The [preservation check](preservation.log) and [replay](replay004.json)
were freshly run. The earlier cage inputs and conditional
statements such as those using `CubicBound48` retain their
original scope. For local records of packets 024–034 we
check hashes against the [earlier archive](../research035/RECORD.json)
and their sources. Those archived reports are not counted as
fresh runs. No new finite classification or solution of
Erdős 64 is claimed.

Run `python3 verification/research039/check_records.py` for a
consistency check against this checkout. For fresh proofs and
replays use the commands in `RECORD.json`. Temporary paths
and timings vary.
