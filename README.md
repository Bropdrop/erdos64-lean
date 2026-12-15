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
[compatible corridors and theta-subset obstructions](https://github.com/Bropdrop/erdos64-lean/blob/d35eefd1cf37673088d00debc54e62b8c2d9af19/research/corridor_subset_obstructions/README.md),
preserved at [commit d35eefd1cf37673088d00debc54e62b8c2d9af19](https://github.com/Bropdrop/erdos64-lean/commit/d35eefd1cf37673088d00debc54e62b8c2d9af19) and
[draft PR #46](https://github.com/Bropdrop/erdos64-lean/pull/46).
It proves a two-consecutive-scale restriction on each original cycle's theta
contractions, adds compatible two-pentagon corridors, and excludes small
spanning cluster quotients under global minimality.

The packet contains written proofs, six successfully executed verification
programs, exact actual-graph controls, and independent internal reviews.
It adds **no Lean formalization** and claims no external peer review.
The density arguments retain the dependency on Yeo's properly colored cycle
separator theorem; the mixed-turn results retain their finite induction
certificates.

| Current result | Scope and source |
| --- | --- |
| One original cycle supports at most two consecutive dyadic image scales | A fixed simple cycle in a dyadic-free finite simple subcubic graph with selected disjoint induced theta blocks. Its effective contraction subsets form a two-Sperner family. Exact probability and integrated covering inequalities follow. [Proof](https://github.com/Bropdrop/erdos64-lean/blob/d35eefd1cf37673088d00debc54e62b8c2d9af19/research/corridor_subset_obstructions/descent/THETA_SUBSET_COVER.md). |
| At least `ceil(3n/8)` edges lie on no pentagon | Finite simple triangle-free cubic graphs avoiding every dyadic cycle. Audited PR #44 supersedes 13/36 under these all-scale hypotheses. The new remainder form is `24\|F\| >= 9n+12r+20h+2(t mod 5)`; a subcubic deficit form is also proved. [Audit](https://github.com/Bropdrop/erdos64-lean/blob/d35eefd1cf37673088d00debc54e62b8c2d9af19/research/corridor_subset_obstructions/audit/PR44_REVIEW.md), [refinement](https://github.com/Bropdrop/erdos64-lean/blob/d35eefd1cf37673088d00debc54e62b8c2d9af19/research/corridor_subset_obstructions/audit/THETA_CORRIDOR_DEFICIT_EXTENSION.md). |
| Compatible corridors through two obstructed three-contact pentagons | A matching among such pentagons supplies disjoint two-turn corridors and a stronger contact-sensitive inequality. The coefficient `11/29` applies only to the spanning case where every single-pentagon cluster has this form. [Proof](https://github.com/Bropdrop/erdos64-lean/blob/d35eefd1cf37673088d00debc54e62b8c2d9af19/research/corridor_subset_obstructions/balance/BAD_THREE_CORRIDOR_PACKING.md). |
| At least 10 blocks, including at least 3 thetas, in the restricted minimum counterexample | Global minimum order among all minimum-degree-three graphs, with the additional cubic and spanning pentagon/theta hypotheses. This implies `n >= 56`; it is not a universal reduction or a historical priority claim. [Proof](https://github.com/Bropdrop/erdos64-lean/blob/d35eefd1cf37673088d00debc54e62b8c2d9af19/research/corridor_subset_obstructions/root/SMALL_CLUSTER_QUOTIENTS.md). |
| Exact partial-theta contraction windows | For quotient length `m >= 8` and `s` contracted theta visits, universally safe profiles are exactly `s=0`, `m<=5s and 3s<=m`, or `3m<=5s`. The `m=4` case is separate. [PR #45](https://github.com/Bropdrop/erdos64-lean/blob/708d818c6a693c7ad7ed2598b72134890b193f1d/research/partial_theta_contraction/README.md). |
| Exact mixed-turn spectra and residual exceptions | All-order charged spectra, a sufficient balance criterion, and mixed pentagon/theta lift exceptions. A 30-vertex cubic control shows that saturation plus C3/C4/C8 exclusions cannot force the sufficient balance criterion. [PR #43](https://github.com/Bropdrop/erdos64-lean/blob/3bc143d8a6949a85d3e84adeab33cd21517aea89/research/mixed_turn_spectrum/README.md), [control](https://github.com/Bropdrop/erdos64-lean/blob/d35eefd1cf37673088d00debc54e62b8c2d9af19/research/corridor_subset_obstructions/balance/SATURATED_BALANCE_CONTROL.md). |
| All-theta cubic graphs have a dyadic cycle | The exceptional-circuit audit sharpens the link bound to `q <= 2(t-h)+floor(t/5)`; compatible corridors can also be counted. [PR #44](https://github.com/Bropdrop/erdos64-lean/blob/141c228e8e88a4e2d41860633adc46faa9d54417/research/disjoint_c_exceptions/README.md). |
| Fixed-cap sharpness and matching compatibility | For every fixed finite cap, separate arbitrarily large cubic families attain edge coefficient 5/14 or matching coefficient 5/26 while avoiding dyadic lengths up to the cap. The matching coefficient remains 5/26. [Earlier preserved packet](https://github.com/Bropdrop/erdos64-lean/blob/ab43ecf3a9151c041ba03f66c9d13f6bee846841/research/matching_theta_continuation/README.md). |
| Homogeneous terminal bounds 32 / 33 / 78 | Conditional B12-10 neighbor, tail, and shore bounds with full terminal-pair spectrum hypotheses. [Earlier packet](https://github.com/Bropdrop/erdos64-lean/blob/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c/research/terminal_pentagon_lifting/README.md). |

The primary branch includes the source line of PRs #42–45. The earlier
matching/theta packet at `ab43ecf` remains a separately pinned source.
[Packets 092–095](docs/RESEARCH_STATUS.md#separate-numbered-continuations)
also remain separately indexed.

**The general conjecture is not proved.** Global minimality forces witnesses
for every nonempty contraction subset, but the new bounds on individual
cycles have not been combined into a graph-wide contradiction. A universal
spanning pentagon/theta reduction, vertices outside the clusters, unbounded
primitive cores, and unrestricted mixed degrees remain open obligations.

### How this repository is organized

The default branch provides current navigation and the formal source
baseline from **30 November 2026**. Later proof developments remain on their
research branches with immutable commit links. The branch map is a dated
inventory, not a claim that every branch has been reviewed or integrated.

The Lean audit and submission materials below apply to that baseline.
[RESULTS.json](RESULTS.json) retains its original date and points to the
current index. Each later packet has its own evidence record. Historical
packet READMEs retain the results known when they were written.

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

