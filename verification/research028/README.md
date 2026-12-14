# Verification of the selection and three-edge results

Work continued on `research/odd-descent` from
[8d7c11b](https://github.com/Bropdrop/erdos64-lean/commit/8d7c11b9370b09826467d998a8e1940e9c3384b5).
[RECORD.json](RECORD.json) lists the full input revisions, commands,
exit codes and SHA-256 digests. The full conjecture remains open.

## Lean

At `e9616b6` the [build and audit](result.json) checked 2,709
declarations in 108 proof modules, including 1,375 private
declarations. The [hosted verification](https://github.com/Bropdrop/erdos64-lean/actions/runs/49123331392)
also passed. The 165 formal input digests agree with the research
and documentation revisions. All 17 sandboxed comparisons succeeded.

In [FaceSelection.lean](../../Erdos64/FaceSelection.lean), let $F$
be a finite set of edge sets in a finite simple cubic graph. Each
is a subset of the graph's edges of size at most ten, meeting every
vertex in zero or two edges. $U$ counts uncovered edges and $E$
sums multiplicity in excess of two.

* `Erdos64.face_selection` obtains $T\subseteq F$ whose distinct
  members never share two edges incident to one vertex, with
  $U(T)\le17(U(F)+9E(F))$.
* `Erdos64.face_obstruction` additionally assumes
  $n\le148U(T)$ for **every** such $T\subseteq F$ and concludes
  $n\le2516(U(F)+9E(F))$. This is an explicit hypothesis.
  Its application to actual ten-cycles in dyadic-free cubic girth
  ten uses the [external estimate](../../research/boundary027/rim/count.md).

The [audit log](axiom-audit.log) prints both full signatures and
reports exactly `propext`, `Classical.choice` and `Quot.sound` for
each. No solution declaration exceeds these foundations.
The new [comparison](selection-comparator-result.json) checks
[the independent statements](../../SelectionChallenge.lean)
against [the solution](../../SelectionSolution.lean), including
`Erdos64.faceGaps`, `Erdos64.faceExcess` and `Erdos64.uniqueTurns`.
The deliberate independent statement placeholders are outside
solution dependencies. The [kernel log](selection-comparator.log)
records acceptance by con-ron, NanoDa and Lean default.

## Written results with external checks

The [research revision](https://github.com/Bropdrop/erdos64-lean/commit/c01a32d5199f10df10828d1d017f27e7d3305796)
supplies the [proof](../../research/boundary028/README.md)
of $n\le190U+152E$ in a dyadic-free cubic graph of girth ten and
the necessity of two ten-cycles meeting along exactly three edges
under full ten-cycle coverage. The [nine replays](boundary028.json)
all returned zero. These include the integer weights, 24,468 rim
masks, forced four-edge successors, theta detours, small block
graphs, 666,816 signed arc patterns at orders five through eight,
the residue and length calculations, alternating runs and the
through-edge census. The statements depend on the accompanying
proofs of coverage, lifting, compatibility and counting. They
have no Lean certificate in this revision.

[Preservation](preservation.log), [packet 004](replay004.json),
[022](five.log), [023](five-face.log), [024](boundary024.json),
[025](boundary025.json), [026](boundary026.json) and
[027](boundary027.json) were also replayed successfully.

Run `python3 verification/research028/check_records.py` to verify
the archived results and source integrity. Use the commands in
the record for fresh computations. The verification archive
itself was added after the documentation revision `b57c4c7`.
