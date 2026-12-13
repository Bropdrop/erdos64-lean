# Verification of the route and parity results

[Recorded hashes, commands and exit codes](RECORD.json) start from
[b6a28e5](https://github.com/Bropdrop/erdos64-lean/commit/b6a28e5b66a6fdcaaeb2aa209b6714f720369575).
The [proof commit](https://github.com/Bropdrop/erdos64-lean/commit/2d66baa53e45831c45797bec159f6e20c39b2a59)
has the 127 inputs shared by the local Lean run and all nine
comparisons. The [hosted run](https://github.com/Bropdrop/erdos64-lean/actions/runs/49053506791)
for this commit also passed. The [packet commit](https://github.com/Bropdrop/erdos64-lean/commit/9fc73fb9ff1b63324aecbb4c872a89ebb4bb80d9)
adds the written results and replay without changing those inputs.
The archival commit adds status files and these receipts.
Run `python3 verification/research012/check_records.py` to compare
the active sources with the records and rerun the small checks.

## Scope of the proofs

The [build](result.json) and [audit](axiom-audit.log) passed on
Lean 4.35.0 and the locked Mathlib revision. The audit checks
2,398 declarations across 94 proof modules, including 1,123 private
declarations. The only foundations used are `propext`,
`Classical.choice` and `Quot.sound`. The 25 challenge placeholders
are outside proof dependencies.

[Lines 703–748](axiom-audit.log#L703-L748) give the route structure,
the exact statements of the four route theorems and their axiom
reports. They require disjoint fibers, actual local simple paths
and linking edges. The realization theorem gives the specified
length for sums at least three. The other results use the
[gap and congruence conditions](../../RouteChallenge.lean).
The graph need not be finite and there is no degree bound.

[Lines 749–784](axiom-audit.log#L749-L784) give the parity statements,
including the intermediate trimming, degree and lifting results.
The [independent specification](../../ParityChallenge.lean) requires
nonempty finite row and column sets, three incidences per column
and at most one more row than columns. The selection allows at most
one odd row. The graph statements additionally require at most
three incidences per row, distinct vertices on disjoint sides in
a finite graph and the explicit hypothesis `OneDeficitBound` at
the order of that graph. This hypothesis ranges over **all** smaller
nonempty graphs with deficit at most one. Neither proof assumes
`CubicBound48`. Both terminal path conclusions require dyadic
avoidance after deletion. Each of the seven new compared results
uses exactly the three allowed foundations.

## Independent comparisons

Each sandboxed comparison used concrete definitions with no holes.
Lean's default kernel, NanoDa and con-ron accepted all nine solutions.

| Statement | Receipt | Kernel log |
|---|---|---|
| [Routes](../../RouteChallenge.lean) | [Passed](route-comparator-result.json) | [Log](route-comparator.log) |
| [Parity](../../ParityChallenge.lean) | [Passed](parity-comparator-result.json) | [Log](parity-comparator.log) |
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
[quotient enumeration](quotients.log), [010](boundary010.json) and
[011](boundary011.json) passed. Earlier scripts ran on the same
respective inputs as in the packet commit. The hashes of the reports
and source files are recorded separately from those of the proof.

Packet 011 replays seven controls including the 20-vertex graph,
joint choices of parents, the incidence count and turn enumerations.
The [written proofs](../../research/boundary011/README.md) include
the arbitrary-degree polynomial count, three-color argument, hexagon
and twelve-cycle results and odd-part bounds. The scripts do not
check those universal arguments in Lean. Earlier conditional results
retain their assumptions. No claim to resolve the general conjecture
or to have verified another author's formal development is made.
