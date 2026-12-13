# Verification of consecutive cycle lengths and the path restrictions

The branch `research/odd-descent` resumed at
[`c1b164c`](https://github.com/Bropdrop/erdos64-lean/commit/c1b164c2fcc1fc17c535ff9e92163c7f5aa72bfd).
[RECORD.json](RECORD.json) records the input revisions, commands,
exit codes and source and report digests. All 41 commands exited zero.

## Formal results

[`4721969`](https://github.com/Bropdrop/erdos64-lean/commit/4721969f80642b657aa0a805f14ed11bf10f3aaa)
passed the [pinned Lean 4.35.0 build and audit](result.json), all
25 sandboxed comparisons and the
[hosted proof workflow](https://github.com/Bropdrop/erdos64-lean/actions/runs/49155191741).
The inventory has 197 formal inputs, 116 proof modules and 2,921
declarations including 1,568 private ones. The [audit log](axiom-audit.log)
gives the theorem types and dependencies. The three new theorems
in [TerminalSumset](../../Erdos64/TerminalSumset.lean) each use
`propext`, `Classical.choice` and `Quot.sound`.

| Declaration | Result under the hypotheses in the [independent statement](../../SumsetChallenge.lean) |
| --- | --- |
| `Erdos64.terminal_sumset_seed` | A seed meeting all represented residue classes, and bounded sets whose difference divisors divide the modulus, give a consecutive interval of sums of size $n+\lvert B\rvert$ when that size reaches the diameter bound. |
| `Erdos64.terminal_sumset` | With difference gcd one and a singleton seed this yields $n+1$ consecutive sums. |
| `Erdos64.terminal_sumset_cycles` | Ordered regions with confined simple paths of the prescribed lengths, suitable returns and total lengths at least three yield $n+\lvert B\rvert$ consecutive simple cycle lengths. |

The [comparison report](sumset-comparator-result.json) and
[log](sumset-comparator.log) show acceptance by Lean, NanoDa
and con-ron with isolation enabled. The [solution](../../SumsetSolution.lean)
imports the proof. The deliberate placeholders in independent
Challenge files do not enter proof dependencies. The audit permits
no `sorryAx` or additional mathematical axioms.

## Written results and earlier evidence

[`2ec63d0`](https://github.com/Bropdrop/erdos64-lean/commit/2ec63d08802bfdbd6abc019e7daf84d236e49e65)
contains the [written graph arguments](../../research/boundary035/README.md).
In particular the span and separator bounds, availability of local
exchanges, density bound and circumference estimates are outside
the kernel verification. No new finite classification is asserted.
[`32a74aa`](https://github.com/Bropdrop/erdos64-lean/commit/32a74aa5e80fdba39b13ddd899e87998f52ea417)
records the [remaining problem](../../docs/CONTINUATION.md).
The general conjecture is unresolved.

The preservation check, [packet 004 replay](replay004.json),
two five-face checks and replays of packets 024 through 034
ran on unchanged evidence inputs. Earlier classification inputs,
including those for cubic bipartite graphs through 70 vertices,
and explicit assumptions such as `CubicBound48` retain their original
scope. Replays are external computations.

Run `python3 verification/research035/check_records.py` to validate
the archive at this revision. To repeat the proofs and computations
use the commands in `RECORD.json`. The sandbox creates new temporary
paths and the timings may differ.
