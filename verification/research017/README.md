# Verification of the exchange, order-24 and direct-return results

Branch research/odd-descent continued from
[be86e2d](https://github.com/Bropdrop/erdos64-lean/commit/be86e2dcde3b96bdaeb49603dca588765c8a2093).
The [packet 017 revision](https://github.com/Bropdrop/erdos64-lean/commit/ef2f0ddc00ec43b76e77e9a93762b7eb5d1b037a)
contains the exchange argument, mixed blocks and two-deficit
search. The [packet 018 revision](https://github.com/Bropdrop/erdos64-lean/commit/cdacc2125cf973f3530cceac46d1fabc34cd9e8f)
adds the direct returns, component splits and triangle controls.
[The record](RECORD.json) identifies exact source revisions,
commands, exit codes and hashes.

## Reproduction

Run from the root with Python 3 and a C++17 compiler.

    python3 evidence/replay_boundary017.py --output /tmp/boundary017.json
    cmp verification/research017/boundary017.json /tmp/boundary017.json
    python3 research/boundary018/control.py > /tmp/triangle018.log
    cmp verification/research017/control.log /tmp/triangle018.log

The [full local replay](boundary017.json) ran without a checkpoint
directory. All seven commands exited zero. All 29 inputs match
both packet revisions. The [hosted replay](https://github.com/Bropdrop/erdos64-lean/actions/runs/49093153568)
also passed at the packet 017 revision.

* [Order 24](../../research/boundary017/cuts/README.md) reproduced
  all 852 frontier rows, 80,004,653 reported nodes and 39,255,223
  dead ends. This is a replay of the same exhaustive C++ program.
  The profiles by themselves are insufficient to prove coverage.
* The [cluster checker](../../research/boundary017/cores/README.md)
  verified the forest arm lengths and all expansions of seven
  subgraphs. No completed expansion survived. The
  [mixed-window checker](../../research/boundary017/window/README.md)
  covered 223,487 parameter cases. The three groups have minimum
  margins 71, 20 and 162809.
* The [triangle traversal](control.log) tested three individual
  graphs. The strengthened 59-vertex graph has 191 simple cycles
  and 41 vertices of degree two. The enumeration tests a weakened
  claim. It cannot be used as a counterexample to Erdős 64.

The previous [Lean archive](../research013/README.md) has the same
135 input hashes. At the packet 017 revision the
[hosted formal and historical checks](https://github.com/Bropdrop/erdos64-lean/actions/runs/49093153572)
passed, including the pinned build and declaration audit, all ten
independent comparisons and the frozen evidence replay. The local
preservation check and packet 004 replay exited zero. There is no
new Lean theorem or axiom in packets 017 and 018. The finite
programs do not verify the mathematical implications in the
written proofs, and the unrestricted conjecture remains open.
