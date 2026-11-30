# Palomar submission scaffold

The repository contains a concrete, locally compiled statement-and-proof
scaffold for **`Erdos64.K4Cover.exists_short_cycle_of_abelian`**. No submission
to Palomar, registration, acceptance, or third-party pull request is claimed.
The full Erdős–Gyárfás conjecture remains outside this result.

## Exact claim and files

For every `d > 0`, a reversible permutation cover of `K₄` on
`Fin 4 × Fin d` whose generated monodromy group is abelian contains a Mathlib
simple cycle of length **4, 8, or 16**. The statement does not require the
cover to be connected or the original sheet action to be regular. Monodromy
is defined from off-diagonal edge maps after normalization along the star
rooted at color zero.

| File | Role |
| --- | --- |
| `Challenge.lean` | Independent Mathlib-only definitions and the exact theorem statement, with one deliberate theorem placeholder. |
| `Solution.lean` | Imports the proved declaration from `Erdos64.AbelianCover`; contains no placeholder. |
| `comparator.json` | Selects the exact theorem and permits only `propext`, `Quot.sound`, and `Classical.choice`. |
| `formalization.yaml` | Source, scope, AI assistance, review, license, and declaration metadata using schema v0.4. |

The Challenge independently defines `Labels`, `graph`, `starGauge`,
`normalized`, `monodromyGroup`, and `AbelianMonodromy`. It does not import
project code. Its 73 physical lines and 3,162 bytes are below the published
1,000-line and 100-KiB Challenge limits.

`definition_names` is deliberately empty. In the bundled Comparator these
entries identify **definition holes**, whose bodies are allowed to be
supplied by the solution. The concrete graph and monodromy definitions are
not holes: the comparison recursively checks their bodies through the
theorem statement. Listing them as holes would weaken that comparison.

## Checks observed locally

| Check | Observed result |
| --- | --- |
| `lake build Challenge Solution` | **PASS.** The only warning is the intentional Challenge theorem placeholder. |
| Compiled substantive proof and declaration audit | **PASS.** See `verification/release005/`; the abelian theorem uses only the three listed standard axioms. |
| Independent AI review of statement and definitions | **PASS.** No independent human peer review is asserted. |
| `formalization.yaml` against the pinned v0.4 schema | **PASS.** Validated with Python `yaml` and `jsonschema`. |
| Sandboxed Comparator with bundled NanoDa and con-ron | **BLOCKED by this execution environment before theorem comparison.** No Comparator or external-kernel acceptance is claimed by this local run. |
| External Palomar submission | **NOT SUBMITTED.** |

The exact local Comparator invocation was:

```text
/workspace/scratch/bd20799d3f82/toolchains/lean-4.35.0-linux/bin/lake comparator --config /tmp/erdos64-palomar-comparator.json
```

The temporary config added the pinned toolchain's `nanoda_bin` and `con-ron`
executables as external kernels. After dependency resolution, the build
phase reported:

```text
Resolving dependencies
Building Challenge
bwrap: loopback: Failed to create NETLINK_ROUTE socket: Operation not permitted
error: Child exited with 1
```

An earlier attempt encountered absent `/root` and `/run/user` mountpoints.
Creating those empty directories let the standard sandbox reach the error
above. No sandbox option, namespace protection, or home-directory setting
was weakened or overridden. The latter failure prevents this host from
completing the standard isolated build; it is not a theorem-comparison
verdict.

## Reproduce the remaining check

Use a Linux host with `bubblewrap`, working user and network namespaces,
and the toolchain pinned by `lean-toolchain`. The repository wrapper runs
the standard sandboxed Comparator and injects the toolchain's bundled
independent kernels into a temporary config:

```bash
lake build Challenge Solution
python3 scripts/verify_comparator.py
```

The Ubuntu CI workflow runs this check. A CI result must be inspected for
the exact published commit before changing the blocked local status into
a verified comparison claim. A GitHub workflow being configured does not
itself establish that the comparison passed.

The committed `comparator.json` must not contain `external_kernels`:
Palomar registers its own bundled checkers and rejects that submitter
field. The local wrapper uses a temporary copy with `nanoda_bin` and
`con-ron` resolved under `lean --print-prefix`, following the official
template. It does not disable sandboxing.

## Pinned tooling and source provenance

- Lean and its bundled Comparator: **`leanprover/lean4:v4.35.0`**.
- Mathlib: **`56a005855ea17e0b0958f73ec801ae140b0a1679`**, also pinned in
  `lake-manifest.json`.
- [Official Palomar template](https://github.com/PalomarRegistry/PalomarTemplate/tree/2891de4c48955af824969a263d31b25e7a9a1406):
  revision **`2891de4c48955af824969a263d31b25e7a9a1406`**, including its
  temporary-config verification pattern.
- [Metadata schema v0.4](https://raw.githubusercontent.com/mathlib-initiative/formalization.yaml/99c678e569c7c4c0772db297c5ddd5e4c9b6322e/schema/v0.4.schema.json):
  repository revision **`99c678e569c7c4c0772db297c5ddd5e4c9b6322e`**;
  schema SHA-256
  `25ff6b25ca4511635aff4443cf20480c15e59dddf19591c730950b442ea54fce`.
- [Palomar submission guide](https://palomar-registry.org/how-to-submit)
  and [contribution policy](https://github.com/PalomarRegistry/PalomarPolicy/blob/main/CONTRIBUTING.md).

The informal source is the preserved
`research/boundary004/covers/ABELIAN_ALL_DEGREES_PROOF.txt` (SHA-256
`c420f23f3478d26023fafaa2d5d24d41bba1615257be5ac7eb3ad81c2443be5a`).
Its original note that the theorem had not yet been formalized records the
state of that earlier packet. The current code proves its main K₄ theorem;
the source's subdivision-transfer extension is outside this Comparator
entry. Historical novelty has not been established.

## Concrete submission record to review

The intended repository is
[`Bropdrop/erdos64-lean`](https://github.com/Bropdrop/erdos64-lean), using
`Challenge`, `Solution`, and `comparator.json` at one immutable published
commit. Before an external submission, record that commit and its successful
CI run, review the mathematical statement and attribution metadata, and
confirm the external submission action with the repository owner. The
current scaffold is prepared for that review; it has not been submitted.

The metadata credits David Boyd's research direction and ownership and
explicitly records AI-generated implementation and AI review. It does not
claim human proof review, source-author endorsement, historical priority,
or registration. The project license is MIT; retained third-party notices
remain applicable as described in `THIRD_PARTY_NOTICES.md`.
