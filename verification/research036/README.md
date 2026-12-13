# Verification of interval chains and separating pairs

The branch `research/odd-descent` resumed from
[`42b479a`](https://github.com/Bropdrop/erdos64-lean/commit/42b479a84a3429b30a0be13df651432aab4118fa).
[RECORD.json](RECORD.json) records 29 fresh commands, each with
exit code zero, their input revisions and the source and log hashes.

## Checked by Lean

[`7258806`](https://github.com/Bropdrop/erdos64-lean/commit/7258806352272e335ad4f5f5937d268205dcf091)
passed the [Lean 4.35.0 build and declaration audit](result.json)
and all 26 independent comparisons. All three hosted checks passed
on that revision, including the [proof workflow](https://github.com/Bropdrop/erdos64-lean/actions/runs/49158013549)
and [ordered evidence](https://github.com/Bropdrop/erdos64-lean/actions/runs/49158020232).
The inventory contains 201 formal inputs, 117 proof modules and
2,953 audited declarations including 1,597 private ones.

The three [new theorems](../../Erdos64/IntervalChain.lean) concern
a simple graph and even starts $s_i$ with all lengths $s_i+2j$
for $0\le j\le w_i$ witnessed by Mathlib simple cycles. Put
$u_i=s_i+2w_i$. The [independent statement](../../ChainChallenge.lean)
and [audit log](axiom-audit.log) give their full signatures.

| Declaration in `Erdos64` | Additional hypotheses and conclusion |
| --- | --- |
| `interval_chain_cycle` | If $s_{i+1}\le u_i+2$, every specified $2^k$ with $k\ge2$ between $s_0$ and $u_n$ is a simple cycle length. |
| `interval_chain_dyadic` | With the same step bound and $2s_0\le u_n+4$, a simple dyadic cycle exists. |
| `interval_chain_gaps` | If $s_{i+1}\le 2^{c_i}(u_i+2)$ and the endpoint interval brackets $2^k$ through $2^{k+t}$ for $k\ge2$, absence of all these cycle lengths forces $t+1\le\sum_{i<n}c_i$. |

Each depends on exactly `propext`, `Classical.choice` and
`Quot.sound`. The [solution](../../ChainSolution.lean) imports
the proof. The [comparison](chain-comparator-result.json) and
[log](chain-comparator.log) show the enabled sandbox and
acceptance by Lean, NanoDa and con-ron. The deliberate Challenge
placeholders do not enter accepted proof dependencies. No added
mathematical axiom or `sorryAx` is allowed by the audit.

## Written and computational scope

[`457aac8`](https://github.com/Bropdrop/erdos64-lean/commit/457aac8c739547dc12c88215d20bd8e000858eb1)
records the [written proofs](../../research/boundary036/README.md).
The four-terminal gcd argument, chain bound, separating-pair count,
local bridge theorem and path-partition arguments are outside the
kernel verification. [`8165e91`](https://github.com/Bropdrop/erdos64-lean/commit/8165e91efbdca6182072e8d669cad87ab6811ca7)
records the [remaining problem](../../docs/CONTINUATION.md).
The full conjecture is unresolved.

The [preservation check](preservation.log) and
[boundary 004 replay](replay004.json) were rerun. The unchanged
replays for 024 through 034 are referenced from the
[previous archive](../research035/RECORD.json) and checked by
digest against their sources. They are not counted as new local
runs. The earlier external cage inputs for the cubic-bipartite
result through 70 and explicit Lean hypotheses such as
`CubicBound48` retain their stated scope. This packet adds no
computer enumeration.

Run `python3 verification/research036/check_records.py` to check
the archive against this revision. For fresh proofs and replays,
use the commands in `RECORD.json`. Timings and temporary paths vary.
