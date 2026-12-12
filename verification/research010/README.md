# Cycle transfer and the terminal path, 12 December 2026

[Recorded commands and SHA-256 hashes](RECORD.json) identify the
source bytes, including verification in the working tree. Starting
from [3bb8f9c](https://github.com/Bropdrop/erdos64-lean/commit/3bb8f9ca73dd979917e512544d21da951228d294),
the [proof commit](https://github.com/Bropdrop/erdos64-lean/commit/5386aeed091a1b4133c40c2b95bec9b599b715bd)
contains the exact Lean inputs. The [packet commit](https://github.com/Bropdrop/erdos64-lean/commit/1e4c0e160f59268f1cb6e22b4f4e5406ce5b3d8a)
also contains the written results. Status files and this record were
added afterward.

The [build](result.json) and [axiom audit](axiom-audit.log) passed
with the pinned Lean 4.35.0 and Mathlib. The audit includes 1,912
declarations in 71 proof modules, including 807 private names.
The only permitted dependencies are `propext`, `Classical.choice` and
`Quot.sound`. Fifteen intentional statement placeholders occur in the
six independent challenges. They are outside the proof imports.
Earlier finite-order implications retain `CubicBound48`.

All comparisons used the same 95 hashed inputs. They ran under
bubblewrap without definition holes. Lean's default kernel, NanoDa
and con-ron each accepted the solutions.

| Independent statement | Receipt | Log |
|---|---|---|
| [Abelian](../../Challenge.lean) | [Passed](comparator-result.json) | [Log](comparator.log) |
| [Affine](../../AffineChallenge.lean) | [Passed](affine-comparator-result.json) | [Log](affine-comparator.log) |
| [Contraction](../../ContractionChallenge.lean) | [Passed](contraction-comparator-result.json) | [Log](contraction-comparator.log) |
| [Paths](../../PathChallenge.lean) | [Passed](paths-comparator-result.json) | [Log](paths-comparator.log) |
| [Residual selection](../../ResidualChallenge.lean) | [Passed](residual-comparator-result.json) | [Log](residual-comparator.log) |
| [Transfer](../../TransferChallenge.lean) | [Passed](transfer-comparator-result.json) | [Log](transfer-comparator.log) |

## New scope

The [transfer configuration](../../transfer-comparator.json) checks
five statements in the `Erdos64` namespace. Exact signatures are in
the challenge and audit.

* `TurnExpansion.exists_isCycle` and `DetourExpansion.exists_isCycle`
  produce a Mathlib simple cycle of length $2n$ from an injective
  cyclic enumeration of length $n$ under the two local port rules.
* `triangle_transfer` requires triangle fibres and separation of
  branching vertices across classes. A dyadic cycle of the mapped
  graph implies one in the original graph without minimality.
* `triangle_reduction` uses a proper surjective partition of a
  nonempty finite graph into classes of size at most three satisfying
  those two conditions, total degree deficit at most one and
  `OneDeficitBound` at the original order. It proves a dyadic cycle.
* `triangle_terminal_path` adds that deletion of the designated root
  is dyadic-free. It proves a simple path in that induced graph
  between distinct neighbors of the root, of length $2^k-2$, $k\ge2$.

The global choice of minimum, applications to overlapping triangles,
counts of uncovered vertices, exceptional distances and the other
[packet 009 arguments](../../research/boundary009/README.md) are
written results. No unconditional solution of Erdős 64 is claimed.

## External checks

[Preservation](preservation.log) and replays [004](replay004.json),
[005](boundary005.json), [006](boundary006.json), [007](boundary007.json)
and [008](boundary008.json) passed. The large runs used the recorded
checkpoint directories. The [direct quotient check](quotients.log)
also passed. These controls have separate coverage arguments in their
packets. Run `python3 verification/research010/check_records.py` from
the repository root to check the archive against the current files.
