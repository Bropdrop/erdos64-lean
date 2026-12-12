# Global contraction checks, 12 December 2026

The [record](RECORD.json) pins the inputs, commands, return codes and
log hashes. The baseline was the affine work at
[`e788130`](https://github.com/Bropdrop/erdos64-lean/commit/e7881308bf74d375198f9098f63f085a9deff232).
The proof inputs are from
[`29cc37d`](https://github.com/Bropdrop/erdos64-lean/commit/29cc37dcc7c0efb46cec27e18b53bc88cdba823d)
and also passed [hosted verification](https://github.com/Bropdrop/erdos64-lean/actions/runs/49032539456).
The new packet and its workflow are from
[`91ce6cf`](https://github.com/Bropdrop/erdos64-lean/commit/91ce6cf480fb010d339628c74ad5ce8ff9afc5a0).
Source commits identify the bytes checked, including when runs used
the working tree. Verification records and status documents are added
afterward to avoid self-referential hashes.

The [build](result.json) and [audit](axiom-audit.log) passed for 1,492
declarations in 47 proof modules, including 607 names with `_private.`.
The signature and definition checks precede the declaration list.
Only `propext`, `Classical.choice` and `Quot.sound` are allowed.
The three independent challenge files have one deliberate placeholder
each and are excluded from the proof import graph.

| Independent target | Sandbox and external kernels |
|---|---|
| [Abelian](comparator-result.json) | [Passed](comparator.log) |
| [Affine](affine-comparator-result.json) | [Passed](affine-comparator.log) |
| [Global contraction invariants](contraction-comparator-result.json) | [Passed](contraction-comparator.log) with 14,789 declarations in the con-ron export |

All three used the same 62 source/configuration hashes and no definition
holes. The contraction statement covers the five conjuncts in
[the independent challenge](../../ContractionChallenge.lean). It assumes
a globally order-minimal counterexample. It does not assert its existence
or nonexistence. The separate sufficient escape criterion is audited
in Lean, outside this comparison. The older bounded implications retain
their explicit `CubicBound48` hypothesis.

The [preservation check](preservation.log), [004 replay](replay004.json),
[full 005 replay](boundary005.json) with the verified large checkpoints
and [006 regeneration and replay](boundary006.json) passed. Packet 006
checks the matching controls and new degree-count certificate. The
arithmetic tests on path spectra are regressions. No graph enumeration
or written theorem is certified by the axiom audit.

~~~sh
python3 scripts/verify_lean.py --fetch-cache
python3 scripts/verify_comparator.py
python3 scripts/verify_comparator.py --target affine
python3 scripts/verify_comparator.py --target contraction
python3 evidence/verify_preservation.py
python3 evidence/replay_boundary004.py
python3 evidence/replay_boundary005.py --full
python3 evidence/replay_boundary006.py --rebuild
python3 verification/research007/check_records.py
~~~

Omitting the two checkpoint directories in the 005 replay regenerates
missing large streams. The last command checks current hashes against
archived records and verifies internal consistency. It does not repeat
any proof check. The earlier `research006` records remain associated
with the prior affine source, and their checker should run at that
revision.
