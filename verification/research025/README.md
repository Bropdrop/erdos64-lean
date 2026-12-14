# Verification of the two-step neighborhood obstruction and endpoint choices

Branch `research/odd-descent` started this stage at
[`d9be06a`](https://github.com/Bropdrop/erdos64-lean/commit/d9be06a8fdafd9961f4b8db2bbb3e36aebea8b7e).
The [formal revision](https://github.com/Bropdrop/erdos64-lean/commit/eb1c8d0b8d446f870ff22a341b018d3c717508fd)
passed [hosted verification](https://github.com/Bropdrop/erdos64-lean/actions/runs/49114742504).
All 157 formal input digests also agree with the
[research revision](https://github.com/Bropdrop/erdos64-lean/commit/f0d542475d66504cc69ada55fc662aa202f5d385)
and the [documentation revision](https://github.com/Bropdrop/erdos64-lean/commit/fabac2b07dd6abba1f9f9004922c090d90e283a4).
See [RECORD.json](RECORD.json) for commands, exits, revisions and digests.

## Kernel proof

[`Erdos64.joint_exit`](../../Erdos64/JointExit.lean) requires a
finite simple graph of minimum degree at least three without a
dyadic cycle. It assumes `OneDeficitBound` at its order, quantifying
over **every** smaller nonempty finite simple graph with total
positive degree deficit at most one. For each distinct pair the
two resulting walks are both simple paths of lengths $2^k,2^l$,
$k\ge2,l\ge1$, with different second vertices and different
penultimate vertices. There is no girth or maximum-degree bound.

The [independent statement](../../ExitChallenge.lean) and
[solution](../../ExitSolution.lean) passed [comparison](exit-comparator-result.json)
in the sandbox, including Lean default, NanoDa and con-ron.
All fifteen comparisons passed. The [Lean 4.35.0 audit](result.json)
checked 2,665 declarations in 106 proof modules, including 1,339
private declarations. The [log](axiom-audit.log) records the printed
statement and the exact dependencies `propext`, `Classical.choice`
and `Quot.sound`. No other axiom occurs in the audited declarations.
Independent challenge placeholders remain outside their dependencies.

## Finite checks and written proofs

The [new replay](boundary025.json) rebuilds the 214 cores, checks
the forced third edge in all 66 remaining cases at radius two,
verifies $46U\ge15n$, and tests the star repairs, control family
and paired returns. The [coverage proofs](../../research/boundary025/README.md)
are part of the argument. These are external calculations.
In particular the proof of the projection restrictions is written
and only its source digest is recorded by the replay.

An exploratory weight search initially skipped some orientations
of tight faces. The independent integer checker rejected its
certificate. The accepted calculation checks all 22 profiles,
allows extra contacts according to the extension census, and uses
two cancelling corrections at each end of an edge. Both minimum
scores are zero. No optimality claim is needed.

The [previous replay](boundary024.json), [preservation](preservation.log),
[packet 004](replay004.json), [packet 022](five.log) and
[packet 023](five-face.log) passed. The verification record
makes no claim of a proof of the full conjecture or a prize entry.

Run `python3 verification/research025/check_records.py` at this
revision for integrity checks. To repeat the computations use
the commands in `RECORD.json`, with a writable output directory.
