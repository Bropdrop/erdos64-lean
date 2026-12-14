# Contact theorems and simultaneous turns, 13 December 2026

The branch is `research/odd-descent`. This continues
[c23b48f](https://github.com/Bropdrop/erdos64-lean/commit/c23b48f14396b7f7fec4728d318fd4f2d1429fbd).
The [proof revision](https://github.com/Bropdrop/erdos64-lean/commit/70f7c3ccf07323b3225275930cd1aee12f8953f3)
passed the [hosted verification](https://github.com/Bropdrop/erdos64-lean/actions/runs/49097412756).
All 141 inputs recorded by the local formal checks are identical at the
[research revision](https://github.com/Bropdrop/erdos64-lean/commit/00dbdaa133c629cc844720817b7e936514b03a27)
and in this archive commit. The earlier
[packet revision](https://github.com/Bropdrop/erdos64-lean/commit/79336876cef73914160eeeaed762d979acf86c09)
left a family of exceptional pentagon orders. The research revision
closes that case and has its own fresh local evidence replay here.

## Formal scope

The [audit](axiom-audit.log) prints the exact signatures of
`Erdos64.contact_star_path`, `Erdos64.contact_split_paths`,
`Erdos64.triangle_contact_pair` and `Erdos64.triangle_contact_at`
with their individual axiom dependencies. Each uses exactly
`propext`, `Classical.choice` and `Quot.sound`.
[ContactChallenge](../../ContactChallenge.lean) gives the independent
statements, including the strict smaller-order hypothesis, exact
truncated degree sums, avoidance hypotheses, Mathlib path predicates
and disjoint supports. [The packet](../../research/boundary019/README.md)
explains the four conclusions and the application to deleted triangles.
None uses `CubicBound48`. No comparison establishes the smaller-order
hypothesis universally.

The Lean 4.35.0 build and audit cover 2,531 declarations in 102
owned proof modules, including 1,212 private declarations.
All eleven local comparisons passed with sandboxing enabled.
The [new comparison log](contact-comparator.log) shows the intentional
placeholders on the independent challenge side, then acceptance
of the solution by con-ron, NanoDa and Lean. The challenges are
excluded from proof imports. No accepted declaration depends on
a placeholder or additional axiom.

## Reproduction

[RECORD.json](RECORD.json) lists commands, source revisions, archived
file digests and exits. [result.json](result.json) pins the active
proof inputs and records the nested build commands and logs. Each
comparator result includes the kernel hashes, sandbox command and
input hashes. [boundary019.json](boundary019.json) includes the
search outputs and source digests from the research revision.
The preservation and packet 004 results concern earlier evidence.

Run `python3 verification/research019/check_records.py` from the root
for an integrity check. For fresh results run the [repository commands](../../README.md)
and `python3 evidence/replay_boundary019.py`. The replay checks the
finite calculations. The three-cycle theorem, its permutation version,
the polynomial bound and the unbounded scale argument are written
proofs. They have no claim of independent human review, formal
certification or mathematical priority. The full conjecture remains
open here. No prize claim or external submission was made.
