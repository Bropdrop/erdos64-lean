# Verification of the placement criterion

The branch `research/odd-descent` continued from
[`e186a13`](https://github.com/Bropdrop/erdos64-lean/commit/e186a13dd93c72463a554f07465b3265c9566fe9).
[RECORD.json](RECORD.json) lists 33 successful commands with
input revisions and exit codes, together with SHA-256 hashes
for the reports, logs, written research and supporting files.
[The build report](result.json) records the formal input hashes.

## Statements checked

[`Erdos64/Placement.lean`](../../Erdos64/Placement.lean)
proves three theorems. The exact independent statements are
in [`PlacementChallenge.lean`](../../PlacementChallenge.lean).
All costs are natural numbers. For indices $0\le i<m$ let
$a_i$ be the base lengths and $w_i$ the increases. Write
$W=\sum_i w_i$.

* `Erdos64.placement_sums` assumes $w_i\le1+\sum_{j<i}w_j$.
  Every natural number at most $W$ is the sum over a subset
  of the indices.
* `Erdos64.placement_subset` uses a simple graph, ports
  $x_0,\ldots,x_m$ and regions $S_i$, with
  $S_i\cap S_j\subseteq\{x_j\}$ for $i<j<m$. Each region
  has simple $x_i$–$x_{i+1}$ paths of lengths $a_i,a_i+w_i$.
  A given simple return $q$ from $x_m$ to $x_0$ has its
  interior outside all regions. Write $B=\sum_i a_i+|E(q)|$.
  For any subset $J$ with $B+\sum_{i\in J}w_i\ge3$ there
  is a simple path $p$ from $x_0$ to $x_m$ for which
  `p.append q` is a Mathlib `IsCycle` of exactly this length.
* `Erdos64.placement` uses the same graph and path data,
  the inequality in `placement_sums` and $3\le B\le W+2$.
  It concludes that such a simple $p$ exists with `p.append q`
  a simple cycle of length $2^k$ for some $k\ge2$.

No order or degree bound is used to prove these three claims.
The hypotheses requiring actual path choices are explicit.
[The import-only solution](../../PlacementSolution.lean) and
[comparator configuration](../../placement-comparator.json)
are separate from the independent statements. Their deliberate
placeholders are unreachable from the accepted proofs.
The [comparison report](placement-comparator-result.json) and
[log](placement-comparator.log) show acceptance by Lean, NanoDa
and con-ron with sandboxing enabled. All three new theorems
use exactly `propext`, `Classical.choice` and `Quot.sound`.
See [the signature and declaration audit](axiom-audit.log).

## Revisions and checks

* The [preservation check](preservation.log) and [packet 004
  replay](replay004.json) ran on the starting revision.
  Their sources are unchanged. External cage inputs and earlier
  conditional results such as those using `CubicBound48` keep
  their original scope.
* [`b4668ac`](https://github.com/Bropdrop/erdos64-lean/commit/b4668acd3ed62322e0f6e50a9a2735bc169b827b)
  is the formal revision. The pinned Lean 4.35.0 build,
  audit and all 30 independent comparisons passed. The audit
  covers 219 formal inputs, 123 proof modules and 3,061
  declarations including 1,693 private ones. The hosted
  [push](https://github.com/Bropdrop/erdos64-lean/actions/runs/49170987064)
  and [PR](https://github.com/Bropdrop/erdos64-lean/actions/runs/49170991375)
  proof checks passed, as did the separate [ordered evidence
  workflow](https://github.com/Bropdrop/erdos64-lean/actions/runs/49170991378).
* [`62a153c`](https://github.com/Bropdrop/erdos64-lean/commit/62a153c9e14a4bdd512b7a6e7d17fb4c2de8d4f1)
  records the [written research](../../research/boundary040/README.md).
  [`054718e`](https://github.com/Bropdrop/erdos64-lean/commit/054718ed10a4c7704eb74e8fe92b318dc7bbead5)
  records the [open cases](../../docs/CONTINUATION.md#after-forcing-placement-at-large-treewidth).
  Both have exactly the formal input hashes of the checked
  revision. The expansion, treewidth and small-graph alternatives
  are written arguments outside this formal comparison.
  There is no claimed resolution of the general conjecture.

Run `python3 verification/research040/check_records.py` for
a consistency check against the checkout. It additionally
checks the earlier packet 024–034 reports against
[the prior archive](../research035/RECORD.json) and source
hashes. These archived reports do not count as fresh local
runs. For fresh proofs and searches use the commands in
`RECORD.json`. Timings and temporary paths vary.
