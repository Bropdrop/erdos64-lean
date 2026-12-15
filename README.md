# Erdős 64: graph covers, cycle certificates, and Lean proofs

[![Baseline Lean verification on main](https://github.com/Bropdrop/erdos64-lean/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/Bropdrop/erdos64-lean/actions/workflows/verify.yml)

Research directed by **David Boyd (Bropdrop)**, developed with AI assistance.
This repository preserves the Erdős–Gyárfás research and its exact verification
status. **The full conjecture remains open.**

The conjecture asks whether every nonempty finite simple graph of minimum degree at
least three contains a simple cycle whose length is a power of two.

## Current research — 15 December 2026

**Start here:** [current results and open obligations](docs/RESEARCH_STATUS.md),
[research branch map](docs/RESEARCH_BRANCHES.md), or the
[machine-readable index](RESEARCH_INDEX.json).

The current continuation is
[terminal exclusion, pentagon matchings, and weak dyadic lifting](https://github.com/Bropdrop/erdos64-lean/blob/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c/research/terminal_pentagon_lifting/README.md),
preserved at commit [`f05e8bc`](https://github.com/Bropdrop/erdos64-lean/commit/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c).
It includes written proofs, exact Python checks, and separate internal reviews.
It has **not** been newly formalized in Lean or externally peer reviewed.

| Current result | Scope and source |
| --- | --- |
| Homogeneous terminal bounds `32 / 33 / 78` | Conditional B12-10 neighbor, tail, and shore bounds; every terminal-pair path must meet the specified spectrum hypothesis. [Full statement](https://github.com/Bropdrop/erdos64-lean/blob/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c/research/terminal_pentagon_lifting/neighbors/STEINER_349_EXCLUSION.md). |
| At least `ceil(5n/14)` edges on no pentagon and a matching of at least `ceil(5n/26)` such edges | Finite simple cubic graphs with no C3, C4, or C8; both coefficients have explicit sharpness controls containing C16. [Proof and controls](https://github.com/Bropdrop/erdos64-lean/blob/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c/research/terminal_pentagon_lifting/pentagons/PENTAGON_CLUSTERS.md). |
| Complete weak K3,3 lifting classification; uniform dyadic weights forced on K4,4 | Positive integer weights; only quotient cycles of power-of-two length must have power-of-two weight. [Proof and exact certificate](https://github.com/Bropdrop/erdos64-lean/blob/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c/research/terminal_pentagon_lifting/lifting/WEAK_DYADIC_LIFTING.md). |

[Packets 092–095](docs/RESEARCH_STATUS.md#separate-numbered-continuations)
are preserved on a separate branch line and remain part of the current source
map. Packet 095 uses a stronger all-cycle hypothesis than the new weak-lifting
results; the two statements must not be conflated.

**The general conjecture is not proved.** The remaining obligations include
compatible contraction witnesses, unbounded primitive cubic cores, and the
unrestricted mixed-degree case. The detailed status preserves each result's
hypotheses and distinguishes written proofs, finite certificates, and Lean
verification.

### How this repository is organized

The default branch provides the current navigation and the formal source
baseline from **30 November 2026**. Later proof developments remain on their
research branches with immutable commit links. The branch map is a dated
inventory, not a claim that every branch has been reviewed or integrated.

The Lean audit and submission materials below apply to that baseline.
[RESULTS.json](RESULTS.json) retains its original date and now points to the
current index. Each later packet has its own evidence record. Historical
packet READMEs retain the results known when they were written; use the current
status for superseding bounds.

## Verified Lean baseline — 30 November 2026: abelian covers of K₄

**Every positive-sheet permutation cover of `K₄` with abelian monodromy
contains a simple cycle of length 4, 8, or 16.** The cover may be disconnected,
and its original edge labels need not commute. Monodromy is the subgroup
generated after normalization along the star rooted at color zero.

The main declaration is
[`Erdos64.K4Cover.exists_short_cycle_of_abelian`](Erdos64/AbelianCover.lean).
Its conclusion is Mathlib's actual `SimpleGraph.Walk.IsCycle`. Its only
substantive hypotheses are a positive sheet count, inverse-compatible edge
permutations, and commutativity of the generated monodromy subgroup.
**It has no `CubicBound48`, search, or classification hypothesis.**

The proof has three parts:

1. [Explicit translations](Erdos64/Translation.lean): short cycle words and all
   collision cases over an arbitrary additive commutative group. This lemma
   does not require the group to be finite.
2. [Star gauge and orbit quotient](Erdos64/AbelianGauge.lean): normalize the
   labels and construct an injective orbit map from the quotient by a sheet
   stabilizer.
3. [Cover transfer](Erdos64/AbelianCover.lean): embed the translation cycle into
   the original cover and preserve simplicity and exact length.

[Uniform subdivisions](Erdos64/AbelianSubdivision.lean) transfer the result to
cycles of lengths `4L`, `8L`, or `16L`. For the three recorded length-four `K₄`
subdivisions, every positive-sheet ambient cover with abelian **induced**
monodromy contains a simple cycle of length **16, 32, or 64**.

The preserved baseline Lean build and dependency audit checked **740 declarations** across
the 18 owned mathematical proof modules. Their only axiom dependencies are
`propext`, `Classical.choice`, and `Quot.sound`. Exact source hashes and logs
are recorded in [the release verification](verification/release005/result.json).
Hosted checks are recorded in the repository's Actions history. Historical
priority and external peer review are not asserted.

**Hosted verification passed** for commit
[`6f1caf9a55637e175c66ab4a9fcdcd1e025ca14e`](https://github.com/Bropdrop/erdos64-lean/commit/6f1caf9a55637e175c66ab4a9fcdcd1e025ca14e).
The [successful run](https://github.com/Bropdrop/erdos64-lean/actions/runs/46481178857)
rebuilt the project, audited all 740 declarations, replayed the finite
certificates, and completed the sandboxed independent-statement comparison.
**Lean's default kernel, NanoDa, and con-ron accepted the solution.** The exact
hosted [records and original artifact](verification/hosted-6f1caf9/RECORD.json)
are preserved separately from earlier local checks.

## Other results recorded in the November 30 baseline

| Result | Status in this repository |
| --- | --- |
| Abelian `K₄` covers and the stated subdivision consequences | Complete Lean proofs; no external finite-bound assumption. |
| Structural cover lifting and smaller-counterexample reduction | Complete earlier Lean proofs, adapted to the current module format. |
| Exclusion through twelve sheets over the four census bases | Lean implication with the explicit published-bound hypothesis `CubicBound48`. |
| One-dimensional affine covers over finite fields | Written proof and exact symbolic/finite checks in packet 004; this November 30 baseline predates the later affine research branch. See the current branch map. |
| Cubic bipartite graphs through 70 vertices | Computer-assisted proof using search certificates and external cage theorems; not yet formalized here. |
| Partial `H₇`/`H₁₅` replacement criteria | Written proofs and finite checks; the global argument uses Edmonds' theorem. |

The historical `004` packet is preserved unchanged and is not retrospectively
relabeled as Lean-checked. The new source is a separate formalization of its
abelian-cover result.

## Reproduce the baseline Lean verification

Install the exact release in `lean-toolchain`, then run:

```sh
python3 scripts/verify_lean.py --fetch-cache
python3 scripts/verify_comparator.py
```

For Linux x86-64, `scripts/bootstrap_lean.py` can install the pinned release.
It verifies the archive against the SHA-256 digest published with the official
Lean release. Add the printed `bin_directory` to your executable search path.
The verification script downloads the required pinned Mathlib cache, builds
the active project, and audits its declarations for nonstandard axioms.
Its report and logs are written to `verification/current/`.

The second command runs Lean's sandboxed comparator with the release's bundled
NanoDa and con-ron kernels. On Linux it requires `bubblewrap` and a host that
supports its namespace isolation. A sandbox setup failure is reported as a
failed check, never converted to a proof-checking success.

An axiom audit does not remove explicit theorem hypotheses. Review the printed
theorem signatures as well as the dependency list.

The audit imports all owned proof modules with their private declarations and
rejects every axiom outside the three standard foundations. A clean build and
the audit are separate from the mathematical review of what a theorem states.

`Challenge.lean` is an independent statement for the submission comparator.
Its single intentional `sorry` marks the problem to be solved; the actual
proof modules and `Solution.lean` do not import it. The 740-declaration proof
audit excludes that statement-only module. The comparator checks that the
solution proves its exact statement with the allowed axioms.

## Replay the preserved computational evidence

```sh
python3 evidence/verify_preservation.py
python3 evidence/replay_boundary004.py
```

The replay runs in a disposable copy, leaving the frozen archive hashes
unchanged. It checks both complete search certificates and the other eight
finite/symbolic checks. Python 3 and a C++17 compiler are required.

## Research and provenance

- [Research navigation](research/README.md): dated current sources and historical entry points.
- [Research status](docs/RESEARCH_STATUS.md): theorem scopes, evidence, superseded bounds, and open obligations.
- [Branch map](docs/RESEARCH_BRANCHES.md): all research branch heads and open draft pull requests at the recorded snapshot.
- `research/boundary004/`: complete written proofs, graph data, C++/Python
  checkers, and compressed search certificates.
- `evidence/`: immutable earlier evidence and its provenance records.
- `THIRD_PARTY_NOTICES.md`: upstream code and mathematical source attribution.
- [AI-Discovery](https://github.com/Bropdrop/AI-Discovery): the broader research
  history, including the Rule 30 work that motivated exact path composition.

## Submission status

The independent `Challenge.lean`, proved `Solution.lean`, comparator
configuration, and `formalization.yaml` concern the specific abelian-cover
theorem. [Submission readiness](docs/PALOMAR_READINESS.md) records the exact
checks and remaining steps. A Palomar registration and an upstream Formal
Conjectures submission will be recorded only when they actually occur. The
main Erdős–Gyárfás conjecture remains open.

AI assistance and human review are described in the provenance records.
Internal reviews by separate AI agents do not constitute external human peer
review. Original project software is MIT-licensed; third-party material keeps
its original notices and licenses.

