# Verification of the three-contact and cubic cover theorems

Work continued on `research/odd-descent` from
[98c40bc](https://github.com/Bropdrop/erdos64-lean/commit/98c40bc2e13736761b709ae0af40191837bf1e5f).
The full conjecture remains open. [RECORD.json](RECORD.json)
lists the exact inputs, commands, exit codes and digests. Each
revision in the command list identifies the checked input bytes.
The integrity check also compares those bytes with the working tree.

## Formal part

The [Lean source](../../Erdos64/DecagonSwitch.lean) uses type bit
true for short length 1 and false for short length 3. Switch true
takes the short arc. The other length is eight minus the short
length. For four or eight consecutive positions the contribution is
the sum of the chosen arc lengths and the five or nine join costs.
Each cost is the original bit XOR the incident switches within the
block, converted to a natural number.

* `Erdos64.decagon_four` attains every target residue modulo eight
  whose parity is that of the join bits' sum.
* `Erdos64.decagon_eight` attains the same residues with at least
  twelve internal slots, counting $(d-1)/2$ for each chosen arc
  of length $d$. It keeps one whole half of the block long.

Both statements quantify over arbitrary type bits, join bits and
natural targets of that parity. The four-face table is proved by
kernel reduction. The eight-face proof chooses a half using the
number of length-one options. The [independent statements](../../SwitchChallenge.lean)
and [solution](../../SwitchSolution.lean) passed the sandboxed
[comparison](switch-comparator-result.json) of both theorems
and the concrete definition `Erdos64.decagon_arc`, including
Lean default, NanoDa and con-ron. The [audit](axiom-audit.log)
prints the exact signatures and reports only `propext` and
`Quot.sound` for each new theorem. There are no additional
graph assumptions on these arithmetic lemmas.

All 16 comparisons passed. The [build and audit](result.json)
covered 2,680 declarations in 107 proof modules, including
1,351 private declarations. Allowed foundations for the complete
audit were `propext`, `Classical.choice` and `Quot.sound`.
Independent challenge placeholders are outside solution dependencies.
The [hosted run](https://github.com/Bropdrop/erdos64-lean/actions/runs/49119588670)
succeeded on the formal revision `1fa2d2a`. Its 161 formal input
digests agree with both the research and documentation revisions.

## Graph proof and finite checks

The [written graph proof](../../research/boundary027/README.md)
uses the [seven external checks](boundary027.json) on research
revision `f41775c`. These include four pairwise intersecting
faces, short signed circuits, square and triangle neighborhoods,
diamond exits, short lifts, length sets and the cubic rim with
its quantitative weights. Each program rederives its cases.
The proofs of coverage, simplicity, separation and long-chain
extension are mathematical arguments to review alongside the
calculations. There is no Lean proof of the combined graph
theorem in this revision.

The first exploratory rim enumeration fixed a cyclic order
as well as a direction at three separate contacts. This lost
six placements. The archived checker fixes the first direction
and tests both orders of the two other contacts. All 177
surviving placements enter its compatibility test. Weakening
the girth cutoff to nine admits a set of local choices, included
as a control, with no claim they come from a graph.

[Preservation](preservation.log), [boundary 004](replay004.json),
[022](five.log), [023](five-face.log), [024](boundary024.json),
[025](boundary025.json) and [026](boundary026.json) also passed.
Run `python3 verification/research027/check_records.py` to
check archived results and source integrity. Use the recorded
commands for fresh computation.
