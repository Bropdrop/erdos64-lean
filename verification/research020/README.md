# Parallel links and repeated visits, 13 December 2026

The branch is `research/odd-descent`. This record starts at
[e4192cf](https://github.com/Bropdrop/erdos64-lean/commit/e4192cf843bdd974754a42a3ccbc44cb7039cfd1).
The [formal revision](https://github.com/Bropdrop/erdos64-lean/commit/44d0520675a06ed859f3469596ee9afe45abc505)
passed the [hosted workflow](https://github.com/Bropdrop/erdos64-lean/actions/runs/49101310830).
The [initial packet](https://github.com/Bropdrop/erdos64-lean/commit/8a2a16ec0c365ee995c861ddf4590f8df7f6d129)
handles parallel links and shared neighbors.
[Repeated intersections](https://github.com/Bropdrop/erdos64-lean/commit/32e997fdba825427b5bc8d01b391da32198e1b46)
remove the requirement that different paired circuits share at most
one pentagon. The [research revision](https://github.com/Bropdrop/erdos64-lean/commit/d210d54cff0f8e95d7bab08dbc4d0d3db564a14e)
adds the individual circuit bound and 17-link control. All 145
formal inputs are identical at these four revisions and in the
archive commit.

## Formal scope

The [audit](axiom-audit.log) prints the exact signatures and axiom
dependencies. The independent [TurnChallenge](../../TurnChallenge.lean)
specifies both the arithmetic and the graph hypotheses.

* `Erdos64.pentagon_turn_counts` takes $m\ge2$, $b\le m$, $3\mid b$
  and either $f=1$ or $f=2$ with $m-b$ even. It supplies
  $k\ge2$, $x\le m-f$, $y\le f$ in the naturals with
  $3m+f+3x+y=2^k+b$.
* `Erdos64.pentagon_turn_cycle` takes a tagged ring of $m$ disjoint
  pentagons in a Mathlib simple graph, distinct entry and exit
  positions on each, $b$ direct links and otherwise two-edge
  links with separate middle vertices off the pentagons. There
  are $f$ nonadjacent turns. Under the same count conditions it
  proves `HasDyadicCycle G` for the original graph. This includes
  simplicity of the lifted cycle.

Both use exactly `propext`, `Classical.choice` and `Quot.sound`.
Neither requires a finite graph bound, a minimality assumption
or `CubicBound48`. The Lean 4.35.0 audit covers 2,559 declarations
in 103 proof modules including 1,237 private declarations.
All twelve local comparisons passed with sandboxing enabled.
The [turn log](turn-comparator.log) records acceptance of the
solution by con-ron, NanoDa and Lean. Deliberate placeholders on
the challenge side are outside accepted dependencies.

## Written mathematics and finite checks

[Packet 020](../../research/boundary020/README.md) gives written
proofs producing rings and switching between circuits. The
[replay](boundary020.json) records the control calculations, small
intersection cases, degree estimates and the [word check](../../research/boundary020/four/WORDS.md).
There are 36 rows with 439,900 normalized words, of which 438,998
have alternating visits. The separate 92-vertex control has degree
two at 58 vertices. The finite checks have external Python proofs by
exhaustion. No Lean certification of these enumerations or of the
structural arguments is claimed.

[RECORD.json](RECORD.json) records source revisions for the inputs,
commands, exit codes and archived file hashes. [result.json](result.json)
pins the proof inputs, nested build commands and log hashes. Each
comparison includes its own kernel hashes, invocation and input hashes.
Preservation, packet 004 and packet 019 were checked at the initial
packet revision. Packet 020 was replayed at the research revision.
Run `python3 verification/research020/check_records.py` for archive
integrity and use the recorded commands for a fresh verification.
The [continuation](../../docs/CONTINUATION.md) describes the remaining
cases. The general conjecture remains open here. No prize claim
or external submission was made.
