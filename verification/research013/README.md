# Verification of weighted descent and packet 012

The [command and hash record](RECORD.json) starts at
[2c3c4d2](https://github.com/Bropdrop/erdos64-lean/commit/2c3c4d2521461087fef6efc1c902861df33a84b1).
The [proof commit](https://github.com/Bropdrop/erdos64-lean/commit/619dff1a09a25a78b031a52b512f977200dd487c)
contains the 135 shared inputs checked locally by the pinned
build and all ten sandboxed comparisons. Its
[hosted run](https://github.com/Bropdrop/erdos64-lean/actions/runs/49055686796)
also passed. The [packet commit](https://github.com/Bropdrop/erdos64-lean/commit/e186563c564d0a15c2d3e17118eacaa242c6f22d)
adds the written proofs, finite checks and evidence workflow step
with the same proof inputs. The archival commit adds these records
and status documents. Run the following from the repository root.

    python3 verification/research013/check_records.py

This checks the hashes, exits and inventories and repeats the
quotient and packet 010 through 012 checks. The command record gives
the full rebuild, comparator and earlier replay commands. Output
directories and regenerable caches can be moved.

## Exact scope

The [build](result.json) and [audit](axiom-audit.log) passed on
Lean 4.35.0 and the locked Mathlib revision. The audit covers
2,476 declarations across 99 proof modules, including 1,172 private
declarations. The only foundations used are `propext`,
`Classical.choice` and `Quot.sound`. All 34 challenge placeholders
are outside proof dependencies.

[Lines 785–850](axiom-audit.log#L785-L850) record the detour data,
signatures and axiom lists. Each of the nine new compared theorems
uses exactly these three foundations. No smaller-graph bound, field
assumption or degree hypothesis is present. The graph results
require actual compatible paths. See the
[independent statements](../../DescentChallenge.lean) and
[proof guide](../../research/boundary012/README.md).

* The three arithmetic results concern subsets of a finite set.
  Power-of-two weights dividing the entries suffice for a nonempty
  zero sum at the modulus threshold. Exact valuations are required
  for the signed full-residue and bounded half-residue results.
* The other six results concern a cyclic sequence of prescribed
  junctions and a vertex tag. For each segment there must be two
  positive length simple paths, with the tag agreeing with the
  segment index at every position before the final vertex. The
  sum of the shorter lengths must be at least three. This gives
  exact simple cycle realization for every selection.
* From length $mM$ with $M$ a power of two, shortening weights
  totaling at least $M$ give length $qM$ with $0<q<m$. At
  $m=3$ the conclusion is dyadic. For odd $m$ and signed changes
  of exact weights at most $M$ totaling at least $2M-1$, a choice
  of weight below $2M$ gives divisibility by $2M$. At $m=3$
  with every increase at most three times its weight this yields
  a dyadic cycle or length $6M$. The final result forces a dyadic
  cycle with exact weight sum $M-1$ on a subset of indices and
  sum of the longer lengths below $3M$.

## Independent comparisons

All ten comparisons used the sandbox and concrete definitions
without holes. Lean's default kernel, NanoDa and con-ron accepted
the solutions. An earlier development run before the proof commit
detected an extra universe parameter in the independent challenge.
Scoping its arithmetic section fixed the mismatch. All comparisons
and the audit were rerun on the final shared inputs.

| Statement | Receipt | Kernel log |
|---|---|---|
| [Descent](../../DescentChallenge.lean) | [Passed](descent-comparator-result.json) | [Log](descent-comparator.log) |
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

[Preservation](preservation.log) and packet replays
[004](replay004.json), [005](boundary005.json), [006](boundary006.json),
[007](boundary007.json), [008](boundary008.json), the
[quotient enumeration](quotients.log), [010](boundary010.json),
[011](boundary011.json) and [012](boundary012.json) passed. The
earlier evidence checks used the same respective sources as the
packet commit. The record contains the source and report hashes.

Packet 012 regenerated and checked 35 short-chord certificates.
The Python verifier checked 680,362 branching nodes and all 370
leaves requiring ten exact lengths. It also ran the linked
twelve-cycle and binary line checks. The first packet run during
editing correctly flagged a changed proof file. The archived replay
is a new run with unchanged sources. The scripts verify the finite
inputs to [written graph arguments](../../research/boundary012/README.md).
The universal graph arguments in this packet have no Lean comparison.
Earlier conditional results retain their assumptions. The full
conjecture remains unresolved here.
