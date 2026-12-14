# Circuit costs, planar cycles and seven regions

Branch `research/odd-descent` continues from
[`41ef97b`](https://github.com/Bropdrop/erdos64-lean/commit/41ef97bbb250963634bb4ab488ac259ee45c5d30).
The [formal revision](https://github.com/Bropdrop/erdos64-lean/commit/fdd9fbf46268e58403f37efdd938f2b5924cd71e),
[proofs and certificates](https://github.com/Bropdrop/erdos64-lean/commit/caea576451f3a6d70a48467af1376509b9af394d)
and [status revision](https://github.com/Bropdrop/erdos64-lean/commit/1fa9c336690070b7ae03899a8030c97bfbb0d496)
have identical formal inputs. [RECORD.json](RECORD.json)
binds 42 commands and their exit codes to the checked
revisions, plus SHA-256 digests of the reports, logs and
supporting files. [result.json](result.json) and the 35
comparison reports give the 239 formal input digests.
The archive itself contributes no proof inputs.

## Exact new formal scope

See the [proof module](../../Erdos64/CircuitCosts.lean),
[independent statement](../../CircuitCostsChallenge.lean),
[solution imports](../../CircuitCostsSolution.lean),
[comparator configuration](../../circuit-comparator.json),
[comparison result](circuit-comparator-result.json) and
[three-kernel log](circuit-comparator.log).

For a list of turns of type `Fin 4 × Bool` use indices
0 through 3 for orders 1, 3, 7 and 15. A true bit denotes
use of the singleton incidence. The integer ranges in
vertex counts are $[1,1],[2,3],[4,7],[6,15]$ with true
lower endpoints 3 and 4 in the last two cases. Let $a,b$
be the sums of the lower and upper endpoints. The namespace
is `Erdos64`.

* `circuit_reaches` says a natural $m$ is the sum of
  independently chosen counts, related to the turn list
  by `List.Forall₂`, if and only if $a\le m\le b$.
* `circuit_costs` identifies the sum of signed charges
  with $2a-b$ over the integers. Each charge is one at
  the first two types, one or minus one at 7, and minus
  three or minus seven at 15.
* `circuit_dyadic` assumes every such choice gives a
  Mathlib closed walk satisfying `IsCycle` in a simple
  graph, with length the chosen sum. If the total charge
  is at most two then `HasDyadicCycle` holds in this graph.
  `circuit_cost_ge_three` gives the necessary lower bound
  of three under the same realization hypothesis and
  absence of a dyadic cycle.
* `circuit_joins` states that for three turns sorted by
  type, avoiding all sums 4, 8, 16 and 32 is equivalent
  to the order triples $111,133,177$ with both bits false
  at the two 7s in the last case.

The comparison covers `HasDyadicCycle`, `circuitLower`,
`circuitUpper`, `circuitCharge` and all five theorem signatures.
The five theorems and both private helpers `circuit_entry` and
`circuit_order` use precisely `propext`, `Classical.choice`
and `Quot.sound`. The independent statement placeholders
are outside all accepted dependencies.

## What passed

* Pinned [Lean 4.35.0](lean-version.log), cache, build and
  [declaration audit](axiom-audit.log) succeeded locally.
  All 3,163 owned declarations across 128 proof modules,
  including 1,777 private declarations, use only permitted
  foundations. All 35 sandboxed comparisons passed locally
  with Lean, NanoDa and con-ron. These include the
  [affine target](affine-comparator-result.json).
* The hosted [push](https://github.com/Bropdrop/erdos64-lean/actions/runs/49193170412),
  [PR mathematical checks](https://github.com/Bropdrop/erdos64-lean/actions/runs/49193175062)
  and [PR order checks](https://github.com/Bropdrop/erdos64-lean/actions/runs/49193174908)
  passed on the formal revision. Those runs precede the
  new external replay step.
* [Preservation](preservation.log), [packet 004](replay004.json),
  [eight commands for 042](boundary042.json), the
  [043 control](piece043.log) and the [045 checks](boundary045.json)
  passed. The older 024–034 archive is checked for integrity.
* The [046 replay](boundary046.json) compiles and runs two
  local plane transfer checks and two rooted enumerations,
  then verifies all exceptional region spectra. All nine
  commands returned zero and the outputs matched exactly.
  The [coverage proofs](../../research/boundary046/README.md)
  and structural deductions are written mathematics. The
  external computations and graph reductions are outside
  the scope of the new Lean theorems. The full conjecture
  remains open.

Run `python3 verification/research046/check_records.py` to check
the archived results and active source hashes. Use the recorded
commands with fresh output paths to regenerate the checks.
