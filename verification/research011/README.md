# Verification of the pentagon theorems, 13 December 2026

[Recorded hashes and commands](RECORD.json) start from
[537b60e](https://github.com/Bropdrop/erdos64-lean/commit/537b60eee1d4c09b3af030b81ee5104fbb321193).
The [proof commit](https://github.com/Bropdrop/erdos64-lean/commit/7b439ac3a38d423e36c858a1c6abb3012a378a7b)
contains the exact 113 inputs shared by the local Lean run and all seven
comparisons. The [packet commit](https://github.com/Bropdrop/erdos64-lean/commit/bf68fdeb8178e8989a89d59d4fdbd17afc1b0160)
also includes the written results. The receipts and status files were
added afterward. Run `python3 verification/research011/check_records.py`
to compare the active files against these receipts and rerun the
small checks.

## Formal scope

The [build](result.json) and the separate [audit](axiom-audit.log)
passed with Lean 4.35.0 and the locked Mathlib revision. The audit
covers 2,322 declarations across 86 proof modules, including 1,079
private names. No dependencies were found outside `propext`,
`Classical.choice` and `Quot.sound`. Eighteen deliberate placeholders
across the seven independent challenges are outside proof dependencies.

[Audit lines 690–702](axiom-audit.log#L690-L702) give the full three
statements and their axiom reports. Each uses all three permitted
foundations. The [independent statement](../../PentagonChallenge.lean)
defines the following terms from Mathlib alone.

* `PentagonSystem` labels five distinct vertices per block. Their
  projections recover the block, so different blocks cannot intersect.
  Both directions around the five-cycle are specified by adjacency.
  No absence of chords or other edges is assumed.
* `PentagonSystem.linked` needs finitely many blocks. One has a first
  link, and in every other block each corner has a link to a different
  block. The ambient graph can be infinite.
* `pentagon_cover` instead needs a finite nonempty graph, a finite
  system covering every vertex, decidable adjacency and total degree
  deficit at most one. No minimality, degree ceiling, connectivity
  condition or `CubicBound48` appears. The conclusion uses Mathlib
  `Walk.IsCycle` on the original graph with length exactly $2^k$,
  $k\ge2$.
* `pentagon_terminal_path` additionally assumes no dyadic cycle after
  removing $r$. It returns distinct neighbors and a Mathlib
  `Walk.IsPath` in the induced graph of length exactly $2^k-2$.

The comparator used its sandbox with no definition holes. Lean's
default kernel, NanoDa and con-ron accepted each solution.

| Statement | Receipt | Kernel log |
|---|---|---|
| [Pentagons](../../PentagonChallenge.lean) | [Passed](pentagon-comparator-result.json) | [Log](pentagon-comparator.log) |
| [Transfer](../../TransferChallenge.lean) | [Passed](transfer-comparator-result.json) | [Log](transfer-comparator.log) |
| [Residual](../../ResidualChallenge.lean) | [Passed](residual-comparator-result.json) | [Log](residual-comparator.log) |
| [Paths](../../PathChallenge.lean) | [Passed](paths-comparator-result.json) | [Log](paths-comparator.log) |
| [Contraction](../../ContractionChallenge.lean) | [Passed](contraction-comparator-result.json) | [Log](contraction-comparator.log) |
| [Affine](../../AffineChallenge.lean) | [Passed](affine-comparator-result.json) | [Log](affine-comparator.log) |
| [Abelian](../../Challenge.lean) | [Passed](comparator-result.json) | [Log](comparator.log) |

## Other evidence

[Preservation](preservation.log) and replays
[004](replay004.json), [005](boundary005.json), [006](boundary006.json),
[007](boundary007.json), [008](boundary008.json), the
[quotient enumeration](quotients.log) and [010](boundary010.json)
passed. The latest packet checks eight finite steps in written proofs.
The [extraction theorem](../../research/boundary010/heptagon/EXTRACTION.md),
[forced subdivisions](../../research/boundary010/heptagon/CORES.md)
and [spanning decomposition](../../research/boundary010/heptagon/ANCHORS.md)
are mathematical arguments outside the Lean audit. They rely on the
length and parity proof for many linked cycles. The replay pins the
texts and reruns the scripts. It does not certify the written
implications. Earlier conditional implications retain their assumptions.

The general conjecture is unresolved. No external submission was made.
