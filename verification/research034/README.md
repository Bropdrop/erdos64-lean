# Verification of the return-path and density packet

The research branch `research/odd-descent` resumed at
[`b76efa1`](https://github.com/Bropdrop/erdos64-lean/commit/b76efa191775998ac23dc321e1e2064e9e6cca40).
[RECORD.json](RECORD.json) associates the 40 recorded commands with
their input revisions, exit codes, and hashes of the reports and
additional sources. All recorded commands exited zero.

## Kernel scope

[`0e4154b`](https://github.com/Bropdrop/erdos64-lean/commit/0e4154b4452b97210530e42d6d027b783f1ee8cb)
passed the [build and declaration audit](result.json) with the pinned
Lean 4.35.0, the 24 independent comparisons and the
[hosted proof workflow](https://github.com/Bropdrop/erdos64-lean/actions/runs/49152041840).
The formal inventory consists of 193 inputs, with matching
SHA-256 digests across the build and comparisons. The audit covers
2,857 declarations in all 115 owned proof modules, including 1,507
private declarations. The [audit log](axiom-audit.log) includes the
types, axioms and individual declaration records.

| New theorem in `Erdos64` | Precise statement and assumptions | Dependencies |
| --- | --- | --- |
| `terminal_series` | [Simple paths through ordered regions](../../SeriesChallenge.lean) with prescribed local progressions and a bound on each stride | `propext`, `Classical.choice`, `Quot.sound` |
| `terminal_series_cycle` | Same regions, a simple disjoint-interior return and a dyadic target in range and in the specified residue class | `propext`, `Classical.choice`, `Quot.sound` |
| `dyadic_spacing` | [Separated integer marks](../../SpacingChallenge.lean) with no difference in the indicated bands, giving a span bound at Fibonacci counts | `propext`, `Quot.sound` |
| `dyadic_spacing_cycle` | Separated marks meeting the count and span conditions, and simple cycles witnessing the prescribed interval for each pair | `propext`, `Classical.choice`, `Quot.sound` |

The [series comparison](series-comparator-result.json) and
[spacing comparison](spacing-comparator-result.json) use separate
independent statements and import-only solutions. The
[series](series-comparator.log) and [spacing](spacing-comparator.log)
logs show acceptance by Lean, NanoDa and con-ron. The sandbox
was enabled throughout. The independent Challenge files contain
deliberate placeholders. The solutions import no such statements
and the proof audit allows no `sorryAx` or added mathematical axioms.

## Written and computational scope

[`fae7109`](https://github.com/Bropdrop/erdos64-lean/commit/fae7109f996742a19c59beda1b2811500abd2b05)
contains the [graph arguments](../../research/boundary034/README.md)
and two C++17 checks. The [replay](boundary034.json) records
the exact commands, six source hashes and complete count tables.
The [coverage argument](../../research/boundary034/parity/unique.md)
reduces the first enumeration to binary label shapes for special
degrees three through nine. The [second](../../research/boundary034/parity/peel.md)
enumerates reverse deletion histories up to the first empty level.
The applications to small orders retain the earlier external
[through-24 bound](../../research/boundary017/cuts/README.md).
The graph reductions, interval theorems and density bound are
written proofs. Only the formal statements above and earlier
Lean results are covered by the kernel checks.

The archive also contains the preservation check, the
[packet 004 replay](replay004.json), the two five-face checks
and the replays of packets 024 through 033 on unchanged inputs.
The cubic-bipartite conclusion through 70 retains its published
classification inputs. Earlier conditional theorems retain their
explicit hypotheses. [`2e3e73b`](https://github.com/Bropdrop/erdos64-lean/commit/2e3e73b5c278c1baaf311d382b11eb6eae43f810)
records the [remaining obstruction](../../docs/CONTINUATION.md).
No proof or disproof of the general conjecture is claimed.

Run `python3 verification/research034/check_records.py` at this
revision to validate the archive against the working sources.
For fresh proof and enumeration runs use the commands in
`RECORD.json`. Temporary comparator paths are generated on each
run. The portable configurations in the repository do not hardcode
the machine's external kernel paths.
