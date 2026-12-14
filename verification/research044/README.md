# Verification of connector lengths and source record

Branch `research/odd-descent`. This packet continues from
[`a6af468`](https://github.com/Bropdrop/erdos64-lean/commit/a6af468e6940e836d37dfe930c01beba4fceb681).
The [formal revision](https://github.com/Bropdrop/erdos64-lean/commit/e0cf49b8623a0a2b3123145339568aafbaf4654a)
contains all new Lean and comparator inputs. The [written
proofs](https://github.com/Bropdrop/erdos64-lean/commit/fe40d3995b2b8a7176858ce936d298a14406f477)
and [status revision](https://github.com/Bropdrop/erdos64-lean/commit/1cae1c1b652264314757b15223e9baf8a239e142)
use the identical 231 formal source hashes. [RECORD.json](RECORD.json)
binds the 38 commands to their input revisions and exit codes,
and records SHA-256 hashes for logs, reports and supporting
sources. This archive changes no formal inputs.

## Exact Lean scope

See [the proof](../../Erdos64/BlockCosts.lean), [independent
statement](../../BlockChallenge.lean), [solution imports](../../BlockSolution.lean)
and [comparator configuration](../../block-comparator.json).
Write $P=2^p$. In `Erdos64.block_costs` the numbers $h,k,p$
are natural, $p\ge1$, and $f,d$ are functions from naturals to
naturals. For every $0\le i<h$ suppose
$$
       |f(i)+k-P|\le\lfloor k/4\rfloor,\qquad
       d(i)\le\lfloor k/4\rfloor .
$$
If $\sum_{i<h}(f(i)+d(i))$ is even then some natural-valued
$t$ with $t(i)\le k$ for $i<h$ satisfies
$$
             \sum_{i<h}(f(i)+2t(i)+d(i))=hP .
$$

`Erdos64.block_dyadic` further assumes $h=2^l$ with $l\ge1$.
For a simple graph on a vertex type in `Type`, assume **each**
permitted assignment is realized by a closed walk with Mathlib
`IsCycle` and the indicated length. Then `Erdos64.HasDyadicCycle G`
holds, with exponent $l+p\ge2$. The case $l=1$ permits two
parallel connectors in an auxiliary graph. The graph of the
conclusion is simple. The hypotheses do not assert that the
auxiliary graph is itself the original graph.

The [block report](block-comparator-result.json) and
[log](block-comparator.log) cover both theorems and the
concrete definition `HasDyadicCycle`. The two public
theorems and private helper `block_distribute` each use
exactly `propext`, `Classical.choice` and `Quot.sound`.
Deliberate placeholders in the separate Challenge statements
are outside accepted proof dependencies.

## Reruns and limits of the checks

* [Pinned Lean 4.35.0](lean-version.log), Mathlib cache,
  build and [declaration audit](axiom-audit.log) succeeded.
  The [report](result.json) covers 3,122 declarations in 126
  owned proof modules, including 1,747 private declarations.
  All dependencies are within the three permitted foundations.
* All **33** sandboxed comparisons passed locally on those
  inputs, including the independent affine and block targets.
  Each log records acceptance by Lean, NanoDa and con-ron.
  The hosted [push](https://github.com/Bropdrop/erdos64-lean/actions/runs/49184293607)
  and [PR mathematical evidence](https://github.com/Bropdrop/erdos64-lean/actions/runs/49184302984)
  runs for the formal change also passed.
* [Preservation](preservation.log), [packet 004](replay004.json),
  all eight [packet 042 checks](boundary042.json) and
  [the packet 043 wheel](piece043.log) passed separately.
  Their inputs are unchanged from the starting revision.
  Prior packets 024–034 are checked against the older archive
  for integrity only. No new exhaustive search is claimed.
* The [packet 044 structural theorems](../../research/boundary044/README.md)
  are written proofs. The Lean comparison does not verify the
  construction of disjoint connectors, stationarity, the
  external theorems or any general minimum-degree conclusion.

Run `python3 verification/research044/check_records.py` to
check the archive against matching sources. To recheck the
proofs and evidence, use the commands in the record with fresh
output directories. The general conjecture remains open.
