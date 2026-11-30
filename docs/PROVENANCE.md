# Research and formalization provenance

The original research packets are preserved independently of active source
development. Their hashes identify what was recorded at that stage. They do
not assert that subsequent source changes were covered by an earlier audit.

## Packets 001 and 002: earlier research history

The earlier research packages are preserved as their original ZIPs in
`evidence/`, including all original source, data, reports, and notices:

| Archive | Bytes | SHA-256 |
| --- | ---: | --- |
| `Erdos64_Rule30_Attack_001.zip` | 763,428 | `3156f36dbef8da29dc948de0b2536e1665ea2012ec7d790f3b597ef716e24752` |
| `Erdos64_EightSheet_Closure_002.zip` | 1,689,457 | `0dc55f06c0e5d27b3e1a410748b2c62254cc02b4ddf9edce7122620fc826e9c0` |

They contain 69 and 384 files respectively. The preservation verifier checks
every archived member against the recorded size and SHA-256. Archiving these
records is not a fresh replay of their experiments; historical claims must be
read with the scopes and limitations recorded in those packages.

## Packet 003: existing Lean foundations

The original `Erdos64_Lean_Formalization_003.zip` is preserved byte for byte in
`evidence/legacy003/`. Its SHA-256 is:

```text
e8db3df2a46d22e58455b3e9ec9620c087353909d24cb68d2d52663dd8cab6f2
```

The ZIP contains all 51 original files, including the 15 Lean source files,
dependency pins, scripts, literal graph data, and archived verification logs.
The status, audit, source provenance, data, and logs are also available outside
the ZIP for inspection. Original Lean source is archived inside the ZIP so
that historical files are not confused with the active module-based project.

The recorded audit used Lean 4.35.0 and Mathlib revision
`56a005855ea17e0b0958f73ec801ae140b0a1679`. It reports 14 mathematical proof
modules and 614 declarations, with only `propext`, `Classical.choice`, and
`Quot.sound` among the permitted foundational axioms. Its recorded mode was
`existing_runner`; dependency acquisition was not freshly performed by that
historical audit.

The bounded-sheet theorem for 1–12 sheets explicitly takes
`bound : Erdos64.CubicBound48`. That finite cubic-graph bound is a hypothesis,
not a Lean proof contained in packet 003. The all-degree reduction to a
strictly smaller counterexample does not require it. See
`evidence/legacy003/PROOF_STATUS.json` for the exact distinction.

The original source hashes are recorded both in the preserved `audit.json`
and in `evidence/ARTIFACTS.json`. A new build of active files is separate
evidence and must be recorded separately.

## Active port of packet 003

The active foundation files were adapted to Lean's module system. They now
have `module` headers, public imports, and exposed public sections so that
downstream modules can use the existing definitions and their bodies. In
`K4Lift.lean`, the helper definitions `low`, `high`, and `edgeIndex` were
changed from private to public; their mathematical bodies were retained.
The documentation for `CubicBound48` was corrected to identify the published
cubic-graph clause, rather than describe it as a minimum-degree-three bound.
The proposition and its explicit role as a theorem hypothesis are unchanged.

The audit imports the owned modules with `import all`, which makes private
implementation declarations available to the audit as well. The fresh legacy
port build in `verification/legacy_port_build.log` completed successfully and
records 617 declarations, compared with 614 in the archived packet 003 audit.
These are counts of declarations, including generated helpers, in different
source/module snapshots; they are not counts of independently stated theorems.
The old 614-declaration record has not been edited or relabeled as covering the
port. `verification/legacy003_port.diff` records the changes from the archived
source, including the subsequent audit extensions for new modules.

## Packet 004: written proofs and computational evidence

All 57 files of `Erdos64_Boundary_Attack_004` are copied unchanged to
`research/boundary004/`. This includes the PDF, complete proof notes, graph
data, compressed cap-35 certificates, source changes, licenses, verification
programs, and historical replay record.

The original ZIP is preserved as `evidence/Erdos64_Boundary_Attack_004.zip`.
Its SHA-256 is:

```text
d1ccab7eaf6618400e8998c130e15d085b591b00cca40aa140bf0d569ac081cd
```

Packet 004 contains no Lean proof files. Its recorded ten-check replay has
`lean_checked: false`. The all-abelian-cover, affine-cover, gadget, and
70-vertex statements in that historical packet are written mathematical or
computer-assisted arguments. A later Lean formalization must identify exactly
which of these statements it proves and any remaining hypotheses.

The packet's internal independent review records separate AI-assisted analyses
from the research session. It is not a claim of external human mathematical or
Lean peer review.

The 70-vertex argument depends on a written enumeration-coverage argument and
the O'Keefe–Wong/Wong cage theorems. The gadget averaging argument depends on
Edmonds' matching-polytope theorem. Replaying finite certificates does not by
itself formalize those mathematical dependencies. The full Erdős–Gyárfás
conjecture is not solved by either archived packet.

## New abelian-cover formalization

The four active modules under `Erdos64/` formalize the abelian-cover argument
from packet 004 as a separate development. They prove that every positive
finite-sheet permutation cover of `K4` whose generated rooted monodromy group
is abelian has an actual Mathlib simple cycle of length 4, 8, or 16. The proof
permits disconnected covers and original edge permutations that do not commute.
It has no external finite cubic bound or classification hypothesis. Its
translation lemma works over arbitrary additive commutative groups.

Six consequences in `Erdos64/AbelianSubdivision.lean` transfer the result to
uniform subdivisions: a general length `L` gives lengths `4L`, `8L`, or `16L`;
a power-of-two `L` gives a power-of-two cycle; length four gives lengths 16,
32, or 64; and each of the three recorded bases has that last conclusion.
Their abelian hypothesis concerns the contracted labels of the selected
subdivision, not all transports in the ambient cover. There is no upper bound
on the positive sheet count.

The final combined build and axiom audit passed under the pinned Lean version,
checking 740 declarations in the 18 owned mathematical proof modules. The
permitted and observed axiom dependencies are only `propext`,
`Classical.choice`, and `Quot.sound`. This release verification record is
separate from the legacy build and historical audits. See the exact records
below and `docs/ABELIAN_REVIEW.md` for the source hashes and statement checks.
This does not formalize the remaining affine, gadget, or 70-vertex arguments
in packet 004. Its original `lean_checked: false` record remains accurate for
that historical packet and is preserved unchanged.

The project research is directed by David Boyd (Bropdrop) and developed with
AI assistance. The separate semantic review is an AI-assisted internal review;
no external human Lean peer review, historical priority, Palomar registration,
or upstream acceptance is asserted by these provenance records. Project
software is covered by the root MIT license, subject to the retained notices
and licenses for third-party material.

## Release 005 verification records

`verification/release005/result.json` records a successful pinned-version
check, `lake build`, and separate execution of `Audit.lean`, all with exit
code zero. The final build includes the Challenge/Solution scaffold and
completed 3,195 jobs. The mathematical dependency audit checks all declarations,
including private and generated helpers, from its 18 explicitly listed proof
modules. It records 740 declarations. All 27 source/configuration hashes and
all three command-log hashes were checked against the final files when these
records were documented.

`Challenge.lean` contains one intentional theorem placeholder, independently
stating the problem with only Mathlib imports. It is not imported by the proof
development or `Solution.lean` and is excluded from the mathematical proof
audit. The submission Comparator is intended to compare that independent
statement and its concrete definitions with the proved declaration.

The local Comparator attempt is a separate **blocked check**, not a successful
comparison. `verification/local-comparator/comparator-result.json` records
`passed: false` and exit code 1. Its log shows that `bubblewrap` could not create
a `NETLINK_ROUTE` socket during the sandboxed Challenge build, before theorem
comparison. The report records the pinned independent-kernel executable hashes,
but this attempt did not reach or establish acceptance by those kernels. The
27 input hashes match the frozen source/configuration, and the report records
no input changes during the attempt. See `docs/PALOMAR_READINESS.md` for the
configuration and subsequent successful hosted check.

The following SHA-256 digests identify the final persisted evidence:

| Record | SHA-256 |
| --- | --- |
| `verification/release005/result.json` | `8e04fef8741e5ae04a1b37e0e540928bd6f71eb799e79f909b4037a54d368a19` |
| `verification/release005/lean-version.log` | `eb22144228dd41cd51a0c84af4f976cd0cef473102dcf99b60be756b11f2b95a` |
| `verification/release005/lake-build.log` | `faad3de1d9907e43eebb97d51d224694c7a3858ff4a019c48b30670b18799d29` |
| `verification/release005/axiom-audit.log` | `dbe768ce45b68e9706cb41d570644ddecc839481b5309f6f65b1f85de5c2c585` |
| `verification/local-comparator/comparator-result.json` | `70c271c42017b999047831d7a85636e60a64101a6a1d251f4538e0920500ae26` |
| `verification/local-comparator/comparator.log` | `dac558dee2d209fbd7a6cef2892ebc94f82ead94b67290fa052138b2dbbf1e03` |

These records establish their stated local outcomes. The hosted result has
separate evidence below. Absolute execution paths in the logs identify each
run and are not required installation paths for reproducing the checks.

## Successful hosted checkpoint

Both jobs in [workflow run 46481178857](https://github.com/Bropdrop/erdos64-lean/actions/runs/46481178857)
passed at commit `6f1caf9a55637e175c66ab4a9fcdcd1e025ca14e`: the evidence replay
and the Lean verification job. The hosted build and axiom audit again record
740 declarations across the 18 owned proof modules, with only the three
standard axioms. The sandboxed Comparator also passed for
`Erdos64.K4Cover.exists_short_cycle_of_abelian`, with the independent Challenge
statement and concrete definitions checked against the Solution.

The Comparator log records acceptance by con-ron in `--verified` mode,
NanoDa, and Lean's default kernel, followed by `Your solution is okay!`.
Con-ron checked 6,656 exported dependency declarations; that dependency count
is distinct from the 740 declarations owned by this project's mathematical
modules. The successful report records no input changes during checking.

Artifact **15407601917** is preserved byte for byte as
`verification/hosted-6f1caf9/original-artifact.zip`, together with its seven
extracted report/log files. `verification/hosted-6f1caf9/RECORD.json` records
the commit, workflow, artifact identity, outcomes, and each retained file's
digest. Source and command-log hashes were checked against the recorded
mathematical source. The principal evidence hashes are:

| Hosted record | SHA-256 |
| --- | --- |
| `verification/hosted-6f1caf9/original-artifact.zip` | `f8d060278f45481e9949370d8e76bbd76a52b40e1969c3f7a5e52adbed97b9b6` |
| `verification/hosted-6f1caf9/result.json` | `e84497d672d61494bb17bc32c5bc5af5a82a0cdb570628a41844c9f895bfa845` |
| `verification/hosted-6f1caf9/comparator-result.json` | `0edcc1cebc788f89ce0a4e827759cddebedd33009ecf9bfcda21332c7b86398f` |
| `verification/hosted-6f1caf9/comparator.log` | `7d32263e7c06ec6473cd85841beae23c125ae259e59e56cf6b8fb861e0f53526` |

This successful hosted checkpoint does not replace the historical blocked
local attempt. It establishes the checks for the cited commit, not for
arbitrary future source changes. It is not a Palomar submission or registration,
an upstream Formal Conjectures submission, human peer review, a novelty claim,
or a solution of the full Erdős–Gyárfás conjecture.

## Reproduction without altering archival evidence

From the repository root:

```bash
python3 evidence/verify_preservation.py
python3 evidence/replay_boundary004.py
```

The first command checks the original ZIPs, every preserved file, the original
source/input/metadata hashes and build-log hashes, and the archived status
records. It performs no Lean build and no new graph search.

The second command copies packet 004 to a temporary directory and runs its
portable verifier there. It requires Python 3 and a C++17 compiler. It replays
the existing certificate streams and finite/symbolic checks; it does not
regenerate the search. An optional `--output PATH` saves the new replay report.

The temporary-copy wrapper is deliberate. The historical verifier rewrites
several JSON outputs, including a report with an absolute execution path.
Running that verifier directly in the frozen source directory can invalidate
the historical hash manifest on the next run. The wrapper leaves the committed
packet unchanged. Original absolute paths in archived logs are provenance,
not required installation locations.

The two cap-35 streams expand to approximately 314 MB in total. The historical
verifier processes them in parallel, so sufficient memory is required.

## Upstream work and attribution

The computational search and static-certificate framework adapt Tranquilli's
and Zhuge's work. Their existing MIT notices are retained with the source.
Graph census data, Sage graph definitions, the published finite bound, and the
Rule 30 relation lemmas each have separate provenance records. See
`THIRD_PARTY_NOTICES.md` and the original packets for their references and
roles. This repository does not claim that all included methods or code were
first created here.
