# Verification of simple returns and cycle lengths

The branch `research/odd-descent` resumed from
[`ae54ace`](https://github.com/Bropdrop/erdos64-lean/commit/ae54ace3cb2851d29f87edb9d45b67b071c6032f).
[RECORD.json](RECORD.json) lists 30 fresh commands with
input revisions, exit codes and SHA-256 hashes. All exited zero.

## Checked by Lean

At [`1460724`](https://github.com/Bropdrop/erdos64-lean/commit/14607246cc736f63f5ab541212649fd9d53be636)
the [Lean 4.35.0 build and audit](result.json) and all 27
independent comparisons passed. The hosted [push](https://github.com/Bropdrop/erdos64-lean/actions/runs/49160684053),
[PR proof](https://github.com/Bropdrop/erdos64-lean/actions/runs/49160689537)
and [ordered evidence](https://github.com/Bropdrop/erdos64-lean/actions/runs/49160689512)
checks passed on that work. The inventory has 205 formal inputs,
118 proof modules and 2,964 declarations including 1,605 private
ones. Their hashes are unchanged in the written and status revisions.

The [challenge](../../BridgeChallenge.lean) gives the exact signatures.
In a simple graph take disjoint walks $P,Q$, with $Q$ a simple
path, and simple arms $R_i$ joining their positions $x_i,y_i$.
Each arm meets each walk only at its indicated end. Distinct
arms can overlap only on $Q$. The $y_i$ are in bounds and can
coincide. Write $r_i$ for the arm lengths and $d_{ij}=|y_i-y_j|$.

| Declaration in `Erdos64` | Statement with the above assumptions |
| --- | --- |
| `bridge_returns` | For distinct arms a simple return of length $r_i+d_{ij}+r_j$ meets $P$ only at the chosen ends and stays on the arms and $Q$. |
| `bridge_cycles` | For $P$ simple with strictly increasing in-bounds $x_i$, each $i<j$ yields a Mathlib simple cycle supported on these walks with length $C_{ij}=x_j-x_i+d_{ij}+r_i+r_j$. |
| `bridge_cycle_identity` | Under the same hypotheses, for $i<j<k$ there are three such cycles with $C_{ij}+C_{jk}=C_{ik}+2(r_j+h)$, where $h$ is the distance from $y_j$ to the closed interval between $y_i$ and $y_k$. |

All three depend on exactly `propext`, `Classical.choice` and
`Quot.sound`. The [audit log](axiom-audit.log) includes the
declarations and their axiom dependencies. The [solution](../../BridgeSolution.lean)
imports [the proof](../../Erdos64/BridgeReturns.lean).
The [comparison](bridge-comparator-result.json) and
[log](bridge-comparator.log) show sandbox isolation and acceptance
by Lean, NanoDa and con-ron. No Challenge placeholder enters any
accepted proof dependency. The audit allows no `sorryAx` or added
mathematical axiom.

## Written proofs and replays

[`0e2e3c4`](https://github.com/Bropdrop/erdos64-lean/commit/0e2e3c41c50789990c80f43356db689811cb23ec)
contains the [written proofs](../../research/boundary037/README.md).
The contact bounds, separator, matching, order and block arguments
are outside the Lean verification.
[`58f9200`](https://github.com/Bropdrop/erdos64-lean/commit/58f9200028683e3d8c09e4416ba3796ec52609a5)
records the [remaining problem](../../docs/CONTINUATION.md).
The full conjecture is unresolved.

The [preservation check](preservation.log) and
[boundary 004 replay](replay004.json) were rerun. The unchanged
024 through 034 replays are checked by digest against the
[earlier archive](../research035/RECORD.json). They are not
counted as new local runs. Earlier external cage inputs and
explicit dependencies such as `CubicBound48` retain their scope.
No new computer enumeration is claimed.

Run `python3 verification/research037/check_records.py` to check
the archive against this revision. Use the commands listed in
`RECORD.json` for fresh checks. Timings and temporary paths vary.
