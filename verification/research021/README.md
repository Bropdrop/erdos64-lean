# Exterior separation and shortest cycles, 13 December 2026

Work on `research/odd-descent` began this stage at
[484f436](https://github.com/Bropdrop/erdos64-lean/commit/484f436259b063b7fbadc0e6508d83f18a7cc164).
The [formal revision](https://github.com/Bropdrop/erdos64-lean/commit/cd78814d2081b88e545b991c82ad81521ac07856)
passed the [hosted workflow](https://github.com/Bropdrop/erdos64-lean/actions/runs/49106133493).
The [extension certificates](https://github.com/Bropdrop/erdos64-lean/commit/dffa0497d2cda6af78b7e4e0c51d49a8cac89f47)
and [shortest-cycle proofs](https://github.com/Bropdrop/erdos64-lean/commit/ea4eef47f8645847655272307907083c60e4c5fd)
are separate from those formal results. All 149 formal inputs have
the same SHA-256 hashes at all three revisions, the
[status revision](https://github.com/Bropdrop/erdos64-lean/commit/2dc6880eb25a8f75a91daa9895e0f5d1f60595a7)
and this archive.

## Formal scope

The [independent statements](../../BarrierChallenge.lean) and
[proofs](../../Erdos64/ExteriorBarrier.lean) concern simple graphs
with no simple cycle of length $2^k$ for any $k\ge2$.

* `Erdos64.exterior_barrier` takes distinct $u,v$ in a set $B$
  and for every $2\le d\le R$ a simple $u,v$ path in $B$ of length
  $2^k-d$ for some $k\ge2$. Then any two walks from $u,v$ with
  their support tails outside $B$ and lengths summing to at most
  $R$ have disjoint supports. No finiteness assumption is needed.
* `Erdos64.exterior_packing` takes a finite graph and one simple
  path leaving $B$ per start in a subset of $B$, with tails outside
  $B$. Under the same complement condition on every pair of distinct
  starts, using their two path lengths summed as $R$, the order is at
  least $|B|$ plus the sum of the path lengths.

[The audit](axiom-audit.log) prints signatures and axiom dependencies.
Both new theorems use exactly `propext`, `Classical.choice` and
`Quot.sound`. The Lean 4.35.0 build and audit covered 2,563 declarations
in 104 proof modules, including 1,239 private declarations. No proof
dependency needs any other axiom. Independent challenge placeholders
are outside these dependencies. All 13 sandboxed comparisons passed
with Lean default, NanoDa and con-ron, including the
[exterior comparison](barrier-comparator-result.json). The
[formal report](result.json) identifies the exact sources.

## External evidence

[RECORD.json](RECORD.json) lists the commands, input revisions,
exit codes and SHA-256 digests. Preservation and the 004, 017, 020
and 021 replays exited zero. [Packet 017](boundary017.json) includes
the deficit-two check through 24 vertices. [Packet 020](boundary020.json)
includes the isolated example. [Packet 021](boundary021.json) includes
the 17-link enumeration, return bounds and fresh regeneration and
verification of both exterior certificates. The [symbolic check](five.log)
tests 25 simple cycles for the [five-edge argument](../../research/boundary022/general/FIVE.md).
These checks support the written arguments in [021](../../research/boundary021/README.md)
and [022](../../research/boundary022/README.md). They do not formalize
the numerical bounds, classify all graphs or settle the conjecture.

Run `python3 verification/research021/check_records.py` at the archive
revision for consistency and source checks. For fresh verification run
the commands in the record from the repository root with the pinned
Lean tools, the comparator sandbox, Python 3 and a C++17 compiler.

## Shortest-cycle multiplicity supplement

[Packet 023](../../research/boundary023/README.md) was checked at
[a88e750](https://github.com/Bropdrop/erdos64-lean/commit/a88e7503b5df43a5b4e2237b1bebf0a8b0705bb4).
The general weighted obstruction and the $n/21$ missing-turn bound
at girth ten are written proofs. The packet 022 symbolic calculation
passed again. [The additional check](five-face.log) enumerates each
simple cycle of a 26-vertex control once. The control has 18 vertices
of degree two and illustrates the local bound of five faces per turn.
This supplement updates the status and workflow hashes in the
record. The [original archive](https://github.com/Bropdrop/erdos64-lean/tree/627c74c500c4882da38cf92eb3edbfe6921b81d3/verification/research021)
preserves their earlier versions. The 149 formal input hashes and
all earlier verification logs are unchanged.
