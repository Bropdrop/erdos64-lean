# Verification of closing positions and structural results

This work on `research/odd-descent` starts at
[`2a5fd9f`](https://github.com/Bropdrop/erdos64-lean/commit/2a5fd9f51fc4eaa2165c054a65561be7c763a59e).
[RECORD.json](RECORD.json) gives the 36 commands, input
revisions, exit codes and SHA-256 digests of the logs,
reports and supporting sources. The [build report](result.json)
identifies all formal inputs.

## Lean statements

[CapPlacement.lean](../../Erdos64/CapPlacement.lean) proves two
theorems. See the [independent specification](../../CapChallenge.lean)
and [declaration audit](axiom-audit.log) for the exact signatures.

* `Erdos64.cap_placement` takes natural-valued sequences $z,r$
  on the naturals and natural numbers $m,B,k$. Write $P=2^k$.
  Assume $z(0)=0$, $1\le z(i+1)-z(i)\le B$ for $0\le i<m$,
  $1\le r(i)\le B$ for $0\le i\le m$, $64B^2\le P$
  and $2P\le m$. Then some $0\le i<j\le m$ and
  $0\le t\le j-i$ give
  $$z(j)-z(i)+r(i)+r(j)+2t\in\{P,2P\}.$$
* `Erdos64.cap_dyadic` takes the same data and a simple graph
  $G$ on a type in `Type`. It assumes that for every such
  $i,j,t$ there is a Mathlib simple cycle of the displayed
  length in $G$. It concludes `Erdos64.HasDyadicCycle G`,
  which requires a closed walk with `IsCycle` and length $2^a$
  for some $a\ge2$. The supply of cycles is an explicit
  hypothesis. These theorems do not derive it from minimum degree.

The [solution](../../CapSolution.lean) imports the proof with
no dependency on the deliberate Challenge placeholders.
The [configuration](../../cap-comparator.json),
[report](cap-comparator-result.json) and [log](cap-comparator.log)
cover both theorem statements and the definition. The sandbox
was enabled and the Lean, NanoDa and con-ron checks passed.
Each theorem has exactly the dependencies `propext`,
`Classical.choice` and `Quot.sound` at the axiom level.

## Inputs and coverage

* The [preservation check](preservation.log) and [packet 004
  replay](replay004.json) passed on the starting revision.
  The cage results and earlier implications with `CubicBound48`
  retain their dependencies.
* At [`0bb1e94`](https://github.com/Bropdrop/erdos64-lean/commit/0bb1e94843d1fa5f0529dee87e49a89dda5e5d0e)
  the Lean 4.35.0 build, audit and 32 sandboxed comparisons
  passed, including abelian, affine and cap. The inventory
  covers 227 inputs, 125 proof modules and 3,109 declarations,
  including 1,736 private ones. Hosted checks passed on this
  formal revision for the [push](https://github.com/Bropdrop/erdos64-lean/actions/runs/49177911562),
  [pull request](https://github.com/Bropdrop/erdos64-lean/actions/runs/49177916710)
  and [prior ordered evidence](https://github.com/Bropdrop/erdos64-lean/actions/runs/49177916726).
* [`fda87ba`](https://github.com/Bropdrop/erdos64-lean/commit/fda87bace8f25347dd71ba1ffdf3d72b45247822)
  records the [research packet](../../research/boundary042/README.md)
  and adds the [new replay](../../evidence/replay_boundary042.py)
  to the ordered workflow. All eight local steps passed.
  [The replay report](boundary042.json) pins the checker
  inputs and records the output. The coverage arguments for
  [treewidth three](../../research/boundary042/tree/README.md),
  [packing](../../research/boundary042/packing/PROFILES.md)
  and [decagons](../../research/boundary042/pivot/README.md)
  use external computation. Those arguments and the
  structural, limit and geodesic proofs are outside Lean.
* [`805957a`](https://github.com/Bropdrop/erdos64-lean/commit/805957a8d76a6cf6f8f8ff79bfbcf22f3535513a)
  records the [remaining obstruction](../../docs/CONTINUATION.md#after-forcing-ordered-choices).
  Both the research and status commits retain all checked formal
  inputs. This archive adds verification records only.

Run `python3 verification/research042/check_records.py` to
check consistency against this checkout. It also checks the
previously archived packet 024–034 results and hashes from
[the prior archive](../research035/RECORD.json). For fresh
runs use the commands in `RECORD.json`. Temporary paths and
timings vary.

## Written continuation

[Packet 043](../../research/boundary043/README.md) at
[`2aba0fa`](https://github.com/Bropdrop/erdos64-lean/commit/2aba0fae71cd9b4566693c753a1ec0c73e825eb9)
adds the argument for independent increases of two on a single
simple cycle and [all closing intervals](../../research/boundary043/CAPS.md).
This is a written theorem. The comparison checks the Lean
placement implication, with its cost bounds still explicit.
The [small external check](piece043.log) covers only the
fixed piece used in [two controls](../../research/boundary043/CONTROL.md).

The [initial archive](https://github.com/Bropdrop/erdos64-lean/tree/0b5a44ba162089f3c683211669856fab18ad2d7d/verification/research042)
preserves the original status texts and hashes. In the
current record the three status texts and the new packet
are hashed at the continuation revision. The original
36 commands and their inputs are unchanged. The new
entry in `continuation_commands` records the separate
piece check. Run `python3 -I research/boundary043/check_piece.py`
to reproduce its output.
