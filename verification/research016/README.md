# Verification of the two-terminal search and structural checks

The [source and certificate revision](https://github.com/Bropdrop/erdos64-lean/commit/174efab95d7f33ad9f84daa0ef072c00ea4a52e9)
on branch research/odd-descent extends
[55cb94c](https://github.com/Bropdrop/erdos64-lean/commit/55cb94c61bc3170b28d12f3ff73518a87accb8d9).
The [research index](../../research/boundary016/README.md) gives the
claims, exact hypotheses and open obstruction. The [replay log](boundary016.json)
contains SHA-256 digests for 28 inputs, the six child commands,
outputs and return codes. [The record](RECORD.json) ties it to the
source commit and the earlier Lean inputs.

Run at the repository root with Python 3 and a C++17 compiler.

    python3 evidence/replay_boundary016.py --output /tmp/boundary016.json
    cmp verification/research016/boundary016.json /tmp/boundary016.json

The fresh replay, with no checkpoint directory, exited zero.
All six child commands exited zero. The two-terminal search
reconstructed 852 frontier entries and reproduced each profile,
with 38,860,133 reported nodes and 19,395,411 dead ends.
The independent one-terminal Python traversal through 14 visited
725,773 nodes. [Coverage](../../research/boundary016/finite/README.md)
explains the two seeds, vertex naming, prunes, and order bound.
The arbitrary-degree conclusion through 23 uses the C++ traversal.

The chain check leaves only four periodic words at length 15.
The stationary check rejects all 79,079 unordered triples. The
window check verifies 4,990 odd and 4,368 even numerical cases.
The eleven-cycle pivot test visits 6,018 joint search nodes and
has no survivor. None of these four checks is an enumeration of
all graphs.

The new results are written mathematics and computer-assisted
proofs. The [earlier audited Lean sources](../research013/README.md)
are unchanged. Their [hosted checks](https://github.com/Bropdrop/erdos64-lean/actions/runs/49063037080)
passed at the baseline. There is no new Lean declaration,
axiom or independent comparison. No result in this packet settles
the full conjecture.
