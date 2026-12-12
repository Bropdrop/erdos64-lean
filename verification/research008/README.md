# Paths and separators, 12 December 2026

The [manifest](RECORD.json) pins the commands, exit codes, referenced
commits and SHA-256 hashes. The baseline was [990a179](https://github.com/Bropdrop/erdos64-lean/commit/990a179cec0950ed605397e30ba26405d921ecf4).
The checked proof inputs equal [fa044f4](https://github.com/Bropdrop/erdos64-lean/commit/fa044f4cab9185bc5b6a0cdebfd04738ad2f1ffb).
The complete packet and workflow equal [5c5d6aa](https://github.com/Bropdrop/erdos64-lean/commit/5c5d6aa576b23faaab96645b4e361d35a96f84f0).
These identify the checked bytes including runs made in the working
tree. Records and status files were added afterward.
[Hosted verification](https://github.com/Bropdrop/erdos64-lean/actions/runs/49037166783)
passed for the archived build and packet. The later
[terminal formulation](../../docs/TERMINAL_SELECTION.md) at
[b353342](https://github.com/Bropdrop/erdos64-lean/commit/b353342e1ccdede7ce4d817f42368896a642b7de)
is a written argument. Its SHA-256 is included separately. No proof
source, certificate or executable changed with that note.

## Proofs

The [build](result.json) used the pinned Lean 4.35.0 and Mathlib.
The [audit](axiom-audit.log) records the definitions, theorem signatures
and dependencies of 1,713 declarations from 58 proof modules, including
736 names containing `_private.`. Allowed foundations are `propext`,
`Classical.choice` and `Quot.sound`. The four Mathlib-only challenges
contain five intentional placeholders, two in the path challenge.
None is imported by the proof modules. The older bounded implications
still take `CubicBound48` explicitly.

All four sandboxed comparisons used the same 76 hashes with no
definition holes. Lean's default kernel, NanoDa and con-ron accepted
each solution.

| Independent statement | Receipt | Kernel log |
|---|---|---|
| [Abelian](../../Challenge.lean) | [Passed](comparator-result.json) | [Log](comparator.log) |
| [Affine](../../AffineChallenge.lean) | [Passed](affine-comparator-result.json) | [Log](affine-comparator.log) |
| [Simultaneous contraction](../../ContractionChallenge.lean) | [Passed](contraction-comparator-result.json) | [Log](contraction-comparator.log) |
| [Paths and connectivity](../../PathChallenge.lean) | [Passed](paths-comparator-result.json) | [Log](paths-comparator.log) |

The new comparator checks **two** declarations.

* `Erdos64.path_invariants` assumes an ordinary globally minimum-order
  counterexample. It gives the equal-length fan bound, prescribed
  boundary paths, the bipartite piece exclusion and the two-cut sumset
  conditions including the bound on distinct ordered length pairs.
* `Erdos64.Separator.complete_connected` assumes a finite simple graph
  of order at least four with two distinct named vertices, degrees at
  least three off them, and deficit at least three in each nonempty
  proper induced subgraph. After adjoining the edge between the two
  named vertices, deleting any set of at most two vertices leaves a
  connected graph. No dyadic-cycle assumption is hidden in its premise.

The [escape criterion](../../Erdos64/RunBound.lean) and the more
general [separator count](../../Erdos64/Separator.lean) are separately
audited. The mathematical choice of a deficit-minimal subgraph and the
[rest of the reduction](../../research/boundary007/rooted/README.md)
are outside this comparison. No universal escaping matching is proved.

## Independent computation

[Preservation](preservation.log), [004](replay004.json),
[full 005 with existing large checkpoints](boundary005.json),
[regenerated 006](boundary006.json) and [full 007](boundary007.json)
passed. The last run regenerated the 1,008 pair paths, replayed
the stored cap-40 trees and regenerated both cap-44 trees in a fresh
temporary directory. The checker accepted 6,110,318 states and
231,149,764 explicit simple paths at cap 44. The finite theorem relies
on the [coverage argument](../../research/boundary007/finite/COVERAGE.md)
and the [spectral proof](../../research/boundary007/finite/SPECTRUM.md)
as well as the verifier. No general classification is assumed.

~~~sh
python3 scripts/verify_lean.py --fetch-cache
python3 scripts/verify_comparator.py
python3 scripts/verify_comparator.py --target affine
python3 scripts/verify_comparator.py --target contraction
python3 scripts/verify_comparator.py --target paths
python3 evidence/verify_preservation.py
python3 evidence/replay_boundary004.py
python3 evidence/replay_boundary005.py --full
python3 evidence/replay_boundary006.py --rebuild
python3 evidence/replay_boundary007.py --full
python3 verification/research008/check_records.py
~~~

The last command checks archived hashes and internal consistency.
Earlier record checkers apply at their own revisions. Omitting the
005 checkpoint directories regenerates the larger 005 streams.
