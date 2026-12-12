# Residual matching and even witnesses, 12 December 2026

The [manifest](RECORD.json) records commands, exit codes, input commits
and SHA-256 hashes. The branch started from
[1a73b02](https://github.com/Bropdrop/erdos64-lean/commit/1a73b028732da0409b1cf7c3541fbcebd7db024a).
The final proof inputs are those of
[954bca0](https://github.com/Bropdrop/erdos64-lean/commit/954bca046dcc8b620502b6f5ce7fd268e58fd4d5).
The packet, scripts and workflow are those of
[ceba6db](https://github.com/Bropdrop/erdos64-lean/commit/ceba6db6548e1290e415ef01f074180e2742d8a7).
These identify source bytes, including runs on the working tree.
The status files and verification archive were added afterward.
[GitHub Actions](https://github.com/Bropdrop/erdos64-lean/actions/runs/49040530973)
passed on the complete proof and packet commit.

## Proofs and statements

The [build report](result.json) checks Lean 4.35.0 with the pinned
Mathlib. The [audit](axiom-audit.log) covers 1,834 declarations across
66 proof modules, including 783 names containing `_private.`. It prints
definitions, signatures and dependencies. Only `propext`,
`Classical.choice` and `Quot.sound` are allowed. Ten intentional
placeholders occur across the five independent challenges, outside
solution imports. No admitted proof enters the audit. Older bounded
results keep their explicit `CubicBound48` hypothesis.

All five comparisons ran with sandbox isolation and identical sets of
87 hashed inputs. The comparator checks concrete definitions with no
definition holes. Each solution passed Lean's default kernel, NanoDa
and con-ron.

| Independent statement | Receipt | Log |
|---|---|---|
| [Abelian](../../Challenge.lean) | [Passed](comparator-result.json) | [Log](comparator.log) |
| [Affine](../../AffineChallenge.lean) | [Passed](affine-comparator-result.json) | [Log](affine-comparator.log) |
| [Contraction](../../ContractionChallenge.lean) | [Passed](contraction-comparator-result.json) | [Log](contraction-comparator.log) |
| [Paths and connectivity](../../PathChallenge.lean) | [Passed](paths-comparator-result.json) | [Log](paths-comparator.log) |
| [Residual selection](../../ResidualChallenge.lean) | [Passed](residual-comparator-result.json) | [Log](residual-comparator.log) |

The new [target](../../residual-comparator.json) compares five theorems.
The first two concern a nonempty pool of edges of a single admissible
matching. The remaining three use `OneDeficitBound n`, quantifying over
all smaller nonempty graphs of deficit at most one. The [terminal
reduction](../../docs/TERMINAL_SELECTION.md) supplies this comparison
in a hypothetical minimum.

* `AdmissibleMatching.ordinary_capture` uses an ordinary order-minimal
  counterexample. A common selection supports witnesses touching every
  edge of the pool.
* `AdmissibleMatching.escape_of_not_joint` needs no minimality.
  Failure of the joint condition gives an admissible extension of
  the nonempty preselection with no gap witness at any length.
* `cubic_residual` assumes a nonempty dyadic-free cubic graph and the
  comparison at its order. Deleting some vertex gives `ResidualSelection`.
* `two_terminal_residual` assumes dyadic freeness, the comparison,
  two distinct degree-two vertices with no common neighbor and lower
  bound three elsewhere. It yields `ResidualSelection` directly if the
  first terminal is clear, and after deleting that terminal otherwise.
* `AdmissibleMatching.even_after_deletion` assumes dyadic freeness, the
  comparison, a matching cut, a spanning subgraph retaining its edges,
  a surjection identifying exactly matched pairs and quotient deficit
  at most one. The retained graph has an injective cyclic enumeration
  with chord exclusion, even length and even positive gap at least two.

The `ResidualSelection` conclusions include a Mathlib simple cycle with
the stated gap count for every admissible extension, and the joint
condition for that extension as a pool. The joint condition alone is
necessary. Its sufficiency for complete coverage is not asserted.

## External checks

[Preservation](preservation.log), [004](replay004.json), [005](boundary005.json),
[006](boundary006.json), [007](boundary007.json) and [008](boundary008.json)
passed. The full runs reused checkpoint directories for the large
streams in 005 and 007. Packet 008 exhausts the specified controls
and 77,824 tiny abstract systems. The universal claims in the
[written arguments](../../research/boundary008/README.md), including
the block bound, require separate mathematical review. Neither the
finite checks nor the kernel results establish the full conjecture.

The [additional checker](check_quotients.py) reuses only the input graphs
and the four specified edges for the first example. It constructs each
simple quotient and enumerates its cycle space. Choose every subset of
the non-tree edges of a spanning tree. Working from the leaves to the
root, the edge to each parent is forced by even degree. This enumerates
every even edge set once. Retain exactly the nonempty sets connected
and 2-regular on their incident vertices. These are all simple cycles.
[The resulting counts](quotients.log) independently confirm which
selections escape, without computing any gap rows. The archive checker
reruns this small calculation and compares the output byte for byte.

From the repository root, run `python3 verification/research009/check_records.py`
to check the archived reports against these sources. The [README](../../README.md)
lists fresh verification commands.
