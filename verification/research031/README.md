# Three-face paths, exterior contacts and three simultaneous detours

Work continued on `research/odd-descent` from
[8ab96b9](https://github.com/Bropdrop/erdos64-lean/commit/8ab96b91872cb25ed6d0c500ef6684cfcbdcad14).
[RECORD.json](RECORD.json) lists the input commits, command lines,
exit codes and SHA-256 digests. The full conjecture remains open.

## Lean and the independent comparator

At [33fcc9e](https://github.com/Bropdrop/erdos64-lean/commit/33fcc9ea5a0cc21a5855a5720b9793ea5b1671d1)
the pinned [build and audit](result.json) passed on 111 proof
modules with 2,784 declarations, 1,442 private. The 177 formal
source digests match across all 20 local sandboxed comparisons,
the graph revision and the status revision. [Hosted verification
of this formal revision](https://github.com/Bropdrop/erdos64-lean/actions/runs/49140411248)
also passed.

[MarkSelection.lean](../../Erdos64/MarkSelection.lean) adds
two theorems. Exact signatures and dependency lists appear in
[the audit](axiom-audit.log).

* `Erdos64.independent_marks` gives an independent set of size
  three in any finite simple $K_4$-free graph on at least nine
  vertices.
* `Erdos64.three_mark_detours` takes a simple graph, an
  injective cyclic indexing of a simple cycle of length $n\ge3$,
  and at least nine marks assigned injectively to its edges.
  Each marked edge has a simple alternative path between its ends
  of length $d+1$, for a common natural $d$. All interiors avoid
  the base cycle. There is a $K_4$-free simple conflict graph on
  the marks and paths for distinct nonadjacent marks have disjoint
  interiors. The theorem constructs a Mathlib `IsCycle` of length
  $n+3d$ in the same graph.

Both use `propext`, `Classical.choice` and `Quot.sound`. No
audited declaration exceeds these foundations. The [marks
comparison](marks-comparator-result.json) checks both statements
in [the independent challenge](../../MarksChallenge.lean) against
[the solution](../../MarksSolution.lean). The two deliberate
placeholders in the challenge are outside the proof dependencies.
The [log](marks-comparator.log) records acceptance by Lean
default, NanoDa and con-ron. This verifies the simultaneous
replacement step once its hypotheses hold, including $n=40,d=8$.

## Graph proofs and external calculations

[470d70a](https://github.com/Bropdrop/erdos64-lean/commit/470d70a05cc6c8058038006eb71fffbf71e22d7e)
contains the three-face theorem. [8ea268b](https://github.com/Bropdrop/erdos64-lean/commit/8ea268b16251a2680f30982140f97b4d2a34e390)
adds the exterior-contact theorem and the final replay.
[Packet 031](../../research/boundary031/README.md) gives the
assumptions and the coverage arguments for the [twelve checks](boundary031.json).
The replay includes 80 source digests and command outputs. Its
Python drivers also compile C++17 helpers in temporary directories.

In a finite nonempty simple cubic graph of girth ten, count all
ten-cycles as faces. Assume each edge belongs to one to three
faces and at every vertex some turn belongs to none. Join faces
in $H$ when their intersection is exactly a three-edge path.
If each component of $H$ has at most three faces then a simple
dyadic cycle exists. The proof allows multiple links and handles
all circuit orders. In the square test 541,752 residual placements
admit compatible detours. Without the component bound, a failure
requires $n+80\le24(U+E)$ for every selection per graph component.
Each [four-face path with intersecting ends](../../research/boundary031/chains/four.md)
requires six distinct isolated faces or isolated pairs with no reuse.
These graph results rely on written arguments and external checks.
The marks comparator does not establish their structural hypotheses.

[Preservation](preservation.log), [004](replay004.json),
[022](five.log), [023](five-face.log), [024](boundary024.json),
[025](boundary025.json), [026](boundary026.json),
[027](boundary027.json), [028](boundary028.json),
[029](boundary029.json) and [030](boundary030.json) also passed
with their original scopes and external assumptions. Earlier
replays use unchanged inputs from the baseline. The [status
revision](https://github.com/Bropdrop/erdos64-lean/commit/263456ccf8bdadef8423ce63b58b0ef6e73e74db)
records the open cases.

Run `python3 verification/research031/check_records.py` for
archived digests and inventories. Use the commands in the record
for fresh runs.
