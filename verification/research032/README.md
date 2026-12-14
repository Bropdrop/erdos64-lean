# Chains, rings and two terminal returns

The baseline on `research/odd-descent` is
[814e6c7](https://github.com/Bropdrop/erdos64-lean/commit/814e6c74f72de877c4a6680f3fecabac7252c748).
[RECORD.json](RECORD.json) gives exact input revisions, command
lines, exit codes and SHA-256 digests. The general conjecture
remains unsolved in this work.

## Kernel proofs

The [Lean revision](https://github.com/Bropdrop/erdos64-lean/commit/2a618aa2c0c68b14b785c723b975bbbdc1ac452d)
passed the [pinned build and declaration audit](result.json) and
[hosted verification](https://github.com/Bropdrop/erdos64-lean/actions/runs/49143478771).
The audit includes 2,795 declarations in 112 proof modules,
including 1,450 private declarations. All 181 formal source digests
agree across the graph, status and formal revisions and the 21
local sandboxed comparisons.

[DoubleReturn.lean](../../Erdos64/DoubleReturn.lean) adds the
following theorems. The [declaration log](axiom-audit.log)
has their Lean signatures and axiom dependencies.

* `Erdos64.double_return` takes a simple graph, a cyclic
  indexing of $n\ge3$ distinct vertices with the indicated
  adjacencies, and two distinct edge positions. Each edge has
  a simple alternative path between its endpoints, with their
  lengths summing to $t+2$. Their interiors avoid the cycle
  and each other. The graph has a Mathlib `IsCycle` of length
  $n+t$. The two base edges can share an endpoint.
* `Erdos64.decagon_returns` takes a ten-cycle and two distinct
  edge positions, each offering a return of length 14 and one
  of length 10 or 12. Each position has its own region for
  return interiors. The regions are disjoint and the interiors
  avoid the base cycle. The theorem gives a Mathlib `IsCycle`
  of length 32. Options at the same position may overlap.

Both theorems depend on `propext`, `Classical.choice` and
`Quot.sound`. All audited declarations use at most these
foundations. The [new comparator](return-comparator-result.json)
compares both theorems and `Erdos64.mark_return` between the
[independent statement](../../ReturnChallenge.lean) and the
[solution](../../ReturnSolution.lean). The [log](return-comparator.log)
records Lean default, NanoDa and con-ron kernel acceptance.
Deliberate statement placeholders are outside all accepted
proof dependencies.

## Written proofs and external calculations

[6919d35](https://github.com/Bropdrop/erdos64-lean/commit/6919d35af8cec6190ccbb09ab0c1821ac3683450)
contains [packet 032](../../research/boundary032/README.md).
The [six-check replay](boundary032.json) archives 87 input digests,
including the earlier calculation sources. The verified output
file `verified032.json` was archived as `boundary032.json`.
The mixed test compiles a C++17 driver from the recorded source
and include file. The spans test runs both arguments, including
the one independent of the gap estimate.

The [parallel](../../research/boundary032/parallel/),
[chain](../../research/boundary032/spans/),
[return](../../research/boundary032/returns/),
[ring](../../research/boundary032/rings/),
[packing](../../research/boundary032/packing.md) and
[selection](../../research/boundary032/mixed/) results assume
a simple cubic graph of girth ten with every edge on one to
three ten-cycles, a missing turn at every vertex and no simple
cycle of power-of-two length. All graphs are finite. The
[control](../../research/boundary032/control/) uses a probabilistic
existence proof, the marked triangle calculation and a rational
rate certificate. Its examples have a longer dyadic cycle.
The [terminal identity](../../research/boundary032/terminal.md)
is a separate written argument without the girth or coverage
assumptions. These results are outside the return comparator.

[Preservation](preservation.log), [004](replay004.json),
[022](five.log), [023](five-face.log), [024](boundary024.json),
[025](boundary025.json), [026](boundary026.json),
[027](boundary027.json), [028](boundary028.json),
[029](boundary029.json), [030](boundary030.json) and
[031](boundary031.json) passed on unchanged earlier inputs.
Their scopes and external assumptions remain as originally stated.
The [status revision](https://github.com/Bropdrop/erdos64-lean/commit/1d1ad264b6b5275967eb12bb2bd0ba088e0e4c9b)
records the outstanding propositions.

Run `python3 verification/research032/check_records.py` for
archived digests and inventories. Use the commands in the
record for fresh builds and calculations.
