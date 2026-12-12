# Research verification, 12 December 2026

[RECORD.json](RECORD.json) associates commands, statuses and SHA-256
digests with three source revisions. The verification logs are kept in
a later commit to avoid including their own hashes in a checked input.

| Source commit | Scope |
|---|---|
| [1a0cebe](https://github.com/Bropdrop/erdos64-lean/commit/1a0cebe30b611b2855070184fef9d24f4d49957c) | [Baseline](baseline/result.json), 740 declarations. The original abelian comparator was also replayed on a clean source archive. |
| [87347aa](https://github.com/Bropdrop/erdos64-lean/commit/87347aa20c341f3cd6906ac95ba6a336a5704109) | [Lean build](result.json) and [axiom audit](axiom-audit.log), 1,119 declarations from 35 mathematical modules including 369 names containing `_private.`. Both comparators used the identical set of 47 input hashes. |
| [86a21c0](https://github.com/Bropdrop/erdos64-lean/commit/86a21c0077ed6cf18168fb5fe801512bac1587f2) | [Packet 005](boundary005.json), all ten commands passed including the large checkpoints. The Lean and comparator inputs are unchanged. |

The audit log starts with the printed signatures and selected definitions.
Every declaration owned by a proof module is inspected using
`Lean.collectAxioms`. The only permitted dependencies are `propext`,
`Classical.choice`, `Quot.sound`. The old `CubicBound48` implications
are still conditional. The affine theorem and its consequences do not use
that assumption. Independent challenge modules contain one intentional
placeholder each and are outside the proof import graph.

## Independent statements

| Target | Status |
|---|---|
| [Original abelian comparison](comparator-result.json) | [Lean, NanoDa and con-ron passed](comparator.log), with 6,656 declarations in the con-ron export. |
| [Finite-field affine comparison](affine-comparator-result.json) | [Lean, NanoDa and con-ron passed](affine-comparator.log), with 7,171 declarations in the con-ron export. |

Both configurations leave `definition_names` empty. The recursive
comparison checks the actual definitions in the target, including the
graph and monodromy. The affine challenge imports only Mathlib. Its
equivalence enforces the sheet count and one fixed coordinate choice
for the entire group. The conclusion asks for `p.IsCycle` in
`graph σ`, with the three enumerated lengths. No comparison is
claimed for the additional group, counting or search results.

The [initial baseline sandbox attempt](baseline/initial-sandbox/comparator.log)
failed because this Linux image lacked the mount point `/run/user`.
The [baseline retry](baseline/comparator.log) supplied the missing directory
inside a temporary outer mount namespace. The current wrapper does this
automatically on affected Linux hosts, leaving Lake's own sandbox and
kernel checks enabled. The reports retain the actual executable paths
and ephemeral runtime config names. The two repository JSON files are
portable, with external kernel paths supplied at run time.

## Reproduction

Use the pinned Lean toolchain with Lake on PATH. Run from the repository
root with Python 3, a C++17 compiler and a Linux host supporting bubblewrap.

```sh
python3 scripts/verify_lean.py --fetch-cache
python3 scripts/verify_comparator.py
python3 scripts/verify_comparator.py --target affine
python3 evidence/verify_preservation.py
python3 evidence/replay_boundary004.py
python3 evidence/replay_boundary005.py --full
python3 verification/research006/check_records.py
```

The last command checks archived bytes, the current input hashes and
agreement of the archived logs. It does not rebuild Lean or replay a
certificate. [The preservation run](preservation.log) and
[the separate replay](replay004.json) cover unchanged historical evidence.

Packet 005 can use external working directories with
`--k4-cache DIR1 --bipartite-checkpoint DIR2`. Our full combined replay
used previously generated files in those directories, and checked their
contents and digests. Omitting both directories generates any absent
large streams from source. The [K₄ receipt](../../research/boundary005/thirteen/verification.json)
also records fresh regeneration through 13 sheets. The
[cap-64 receipt](../../research/boundary005/bipartite/cap64.json)
includes the full generator and checker runs. The command without
`--full` runs the stored-tree tests through 13 sheets and through side
56, plus the separate side-36 check, the layout refinement and local
regressions. These computations rely on the coverage arguments and the
checker runtimes. They are outside the Lean audit.
