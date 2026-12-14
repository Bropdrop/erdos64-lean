# Cycle recombination and primitive cubic cores

On `research/odd-descent` the starting revision was
[25dc6f4](https://github.com/Bropdrop/erdos64-lean/commit/25dc6f436edc86315c73566aa027532c3e7dff81).
The [Lean revision](https://github.com/Bropdrop/erdos64-lean/commit/730769d063b4163fd11ecef4a940e99e92b42b05),
[written research](https://github.com/Bropdrop/erdos64-lean/commit/aa341f2b57e6ce2cfebfb34830c4924759c54943)
and [status revision](https://github.com/Bropdrop/erdos64-lean/commit/7a5bc6dac3b2f38d1d267b3ccf56099b8ee0099a)
have identical formal inputs. [RECORD.json](RECORD.json) lists 45
commands with revisions and exit codes, plus SHA-256 digests of
the supporting sources and reports. [result.json](result.json)
and each comparison independently record the same 247 formal
source hashes. Adding this archive changes no proof input.

## What the independent comparison checks

See the [exact signatures](../../ShiftedCyclesChallenge.lean),
[proofs](../../Erdos64/ShiftedCycles.lean),
[solution](../../ShiftedCyclesSolution.lean),
[configuration](../../shifted-comparator.json),
[comparison](shifted-comparator-result.json) and
[kernel log](shifted-comparator.log). The definition
`Erdos64.HasDyadicCycle` requires a Mathlib `Walk.IsCycle`
of length $2^k$ with $k\ge2$.

All four theorems are in `Erdos64`. They take an arbitrary simple
graph and simple cycles $p,q$ oriented from a common vertex.
In the first three results the initial arcs of lengths $s,t$
are positive, proper, and end at the same vertex.

* `shifted_recombine` assumes $s+t+3\le |p|+|q|$. Either
  there is a shared vertex off **both** initial arcs or the
  remainders form a simple cycle of length $|p|+|q|-s-t$.
  Both the support and the edge membership are specified exactly.
* `shifted_conflict` takes $|p|=2^k+i$, $|q|=2^l+j$ and
  $2^k+i+2^l+j=2^m+s+t$ with $m\ge2$. In a dyadic-free
  graph it forces the additional shared vertex.
* `shifted_dyadic` takes $|p|=2^k+i$, $|q|=2^k+j$ with
  $k\ge1$, $i+j=s+t$, and all shared vertices on the union
  of the initial arcs. It constructs a simple $2^{k+1}$-cycle
  with exactly the union of the two remaining edge sets.
* `shifted_cycles` takes a common initial path of length $s$
  containing every shared vertex. With $P=2^k$, $k\ge2$,
  the triples $(s,|p|-P,|q|-P)$ allowed are
  $(2,2,2),(3,2,4),(3,4,2),(4,4,4)$. The conclusion is
  `HasDyadicCycle`.

All four depend on `propext`, `Classical.choice` and `Quot.sound`
only. The deliberate placeholders in independent specifications
are outside proof dependencies. None of these statements asserts
that the required overlap exists in all graphs.

## Checks and boundaries

* Pinned [Lean 4.35.0](lean-version.log), cache, build and
  [declaration audit](axiom-audit.log) passed. The audit
  covers 3,242 declarations from 130 owned proof modules,
  including 1,833 private declarations. All 37 sandboxed
  comparisons passed locally with Lean, NanoDa and con-ron,
  including the [affine theorem](affine-comparator-result.json).
* The hosted [push](https://github.com/Bropdrop/erdos64-lean/actions/runs/49201322983),
  [PR](https://github.com/Bropdrop/erdos64-lean/actions/runs/49201327865)
  and [separate order workflow](https://github.com/Bropdrop/erdos64-lean/actions/runs/49201327910)
  passed for the formal revision.
* [Preservation](preservation.log) and fresh replays of
  [004](replay004.json), [042](boundary042.json),
  [043](piece043.log), [045](boundary045.json),
  [046](boundary046.json) and [047](boundary047.json) passed.
  The checker also tests the integrity of the 024–034 archive.
* [Packet 048](../../research/boundary048/README.md) adds
  written structural proofs, with earlier external computations
  and published theorems as cited there. The new comparison
  covers only the graph statements described above. No general
  resolution or new exhaustive search is claimed.

Run `python3 verification/research048/check_records.py` at this
revision to validate the archive against the working sources.
For fresh checks use the commands listed in `RECORD.json` with
fresh output directories.
