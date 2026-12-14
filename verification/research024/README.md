# Girth ten, simultaneous path constraints and forced overlap

The starting revision on `research/odd-descent` was
[601fdfa](https://github.com/Bropdrop/erdos64-lean/commit/601fdfafb46fec48d900102f42fee876deb4c42f).
[The Lean revision](https://github.com/Bropdrop/erdos64-lean/commit/d2bf760c3d396e1b4152803b77f4448e0a7a2663)
passed the [hosted workflow](https://github.com/Bropdrop/erdos64-lean/actions/runs/49110819148).
[Packet 024](https://github.com/Bropdrop/erdos64-lean/commit/fa2538b1480b253a73063a119ac205f06ff5fb34)
was extended by [the exterior count](https://github.com/Bropdrop/erdos64-lean/commit/1d5eafb4fe38a6d2209b670510a25f5f80fe3e30).
All 153 formal source digests agree at these three revisions,
at the [status revision](https://github.com/Bropdrop/erdos64-lean/commit/cc930eedf764d3eae5f288ee1348ff51df9920c3)
and in this archive.

## Kernel verification

The [independent statement](../../FanChallenge.lean) specifies
`Erdos64.forced_overlap`. Given $0<s<P$, a simple graph in which
all cycles have length at least $P+s$ and no cycle has length $2P$,
and a cycle of length $P+s$, the [proof](../../Erdos64/TurnFan.lean)
selects that cycle or its reversal and an index $i<P$. Every
simple return of length $P$ from position $i+s$ to $i$ begins
at the next edge of the cycle. Every such return from $i+s+1$
to $i+1$ finishes along the edge from position $i$ to $i+1$.
The theorem requires no degree or finiteness assumption and
does not require $P$ to be a power of two.

The [audit log](axiom-audit.log) prints the exact statement and
dependencies. This theorem uses `propext`, `Classical.choice` and
`Quot.sound`. The [Lean 4.35.0 audit](result.json) found no other
axiom in the 2,626 declarations from 105 proof modules, including
1,301 private declarations. The deliberate challenge placeholders
are outside accepted proof dependencies. All 14 sandboxed
comparisons passed in Lean default, NanoDa and con-ron, including
[the new comparison](fan-comparator-result.json).

## Written and computer-assisted results

The [packet replay](boundary024.json) records the exact sources,
exit codes, census and integer checks for the local coverage bound,
the global estimate $2861U\ge729n$ and the 1,666-vertex extension
bound. The density run includes the 52-vertex example. The
[proofs and hypotheses](../../research/boundary024/README.md)
supply the argument that the enumerated cases suffice. The
certified weights were found by numerical search. A first candidate
failed the separate checker because the generator overwrote a
repeated correction. The corrected certificate sums both ends
and passes using integer arithmetic. No optimality claim is made.

The other checks cover preservation, packet 004, the two
[previous](five.log) [controls](five-face.log) and the active
Lean verification. [RECORD.json](RECORD.json) lists input
revisions, commands, exits and SHA-256 hashes. None of these
results settles Erdős 64 or constitutes a prize submission.

Use `python3 verification/research024/check_records.py` at the
archive revision for integrity checks. Re-run the recorded commands
at the repository root for fresh proof checks and finite
calculations. The record checker alone does not repeat those runs.
