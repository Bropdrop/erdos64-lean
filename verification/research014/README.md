# Cyclic-order checks

The [proof and checker commit](https://github.com/Bropdrop/erdos64-lean/commit/d95865b35258070a1eae1b0cc3e98b60625a2edf)
extends [f430d8b](https://github.com/Bropdrop/erdos64-lean/commit/f430d8b2d7d4223e220e57d2fb89af4b6b6ae3fb)
on branch `research/odd-descent`. The [report](boundary014.json)
records SHA-256 digests, the exact child commands, outputs and
exit codes. [RECORD.json](RECORD.json) also binds the report to
the packet and earlier formal inputs.

Run from the repository root using Python 3 and a C++17 compiler.

    python3 evidence/replay_boundary014.py --output /tmp/boundary014.json
    cmp verification/research014/boundary014.json /tmp/boundary014.json

The local run exited zero, as did each of its four child commands.
The tree calculation checked closure on 25 rooted shapes, the
two-sided chain constraints, and all assignments for triangles
and five consecutive positions. The cyclic-order enumeration
excluded nine disjoint links between the same pair of blocks in
a maximum packing. The ordered-path verifier reconstructed 20
certificates with 423,152 branch nodes. The crossing regression
compared direct enumeration on 7,594 instances with the formulas,
and checked both sides of the threshold for three values of M.

These checks rely on the [written coverage arguments](../../research/boundary014/README.md).
The general forest theorem uses order minimality, the junction
test and the pseudoforest bound in packet 013. The compatible
ring theorem also uses the exchange inequalities for an optimized
packing. No new Lean declaration or axiom is introduced.
The prior [Lean and comparator receipts](../research013/README.md)
apply to the unchanged formal inputs. The baseline passed its
[hosted workflow](https://github.com/Bropdrop/erdos64-lean/actions/runs/49059156372).
The new checks use a separate evidence workflow. Neither the local
checks nor the formal archive proves the full conjecture.
