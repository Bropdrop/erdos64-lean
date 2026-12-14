# Alternating shared edges on ten-cycles

The [written proof](../../research/boundary026/README.md)
covers a finite nonempty collection of ten-cycles in a simple
graph. Intersecting cycles share exactly one edge and its endpoints.
Five alternating edges per cycle are shared and each is on exactly
two selected cycles. The graph of intersections is triangle-free.
Under these hypotheses the original graph contains a simple dyadic
cycle, without an order cutoff. The proof does not establish such
a collection in an arbitrary graph of minimum degree three.

The [replay](boundary026.json) checked all three finite calculations
at [`179cc3c`](https://github.com/Bropdrop/erdos64-lean/commit/179cc3ce7dabf2f1e181923b6ffa7b8e3ada8166).
The cases include 512 four-switch inputs, 10,880 even patterns
at orders four through seven, 32,768 chordless patterns at order
eight, a recurrence through order fifteen and 131,072 inputs to
the eight-switch calculation. The last calculation gives at least
twelve internal shared edges for every reachable residue of the
required parity. The graph arguments explaining why these cases
suffice are essential. This theorem has no Lean formalization here.

The [packet 025 archive](../research025/README.md) and its
[hosted Lean](https://github.com/Bropdrop/erdos64-lean/actions/runs/49117050884)
and [finite](https://github.com/Bropdrop/erdos64-lean/actions/runs/49117054945)
runs apply at `cde263b`. The 157 formal inputs and the sources
of the two preceding packet replays are unchanged. The new
[manifest](RECORD.json) pins the updated status pages and
workflow separately. The earlier manifest stays unchanged.

Run `python3 verification/research026/check_records.py` on the
current sources for archive integrity. Run the original packet 025
record checker at `cde263b` to check the exact earlier documentation
and workflow as well. For a fresh run of the new finite calculations
use `python3 evidence/replay_boundary026.py`.
