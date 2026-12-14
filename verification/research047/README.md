# Exterior tests and the local primitive cubic theorem

On `research/odd-descent` the baseline was
[99ba600](https://github.com/Bropdrop/erdos64-lean/commit/99ba600653b16c19eb277d085039e8b78fb948c8).
The [formal revision](https://github.com/Bropdrop/erdos64-lean/commit/fcf176e5fddb3d972d6672c1b61211946d78599f),
[proofs and certificates](https://github.com/Bropdrop/erdos64-lean/commit/a62c7d5b02c2da2bf723243a21df94a9a3be2a32)
and [status revision](https://github.com/Bropdrop/erdos64-lean/commit/9eb85d4ed30b4f149b76ec0762e026315c816aab)
have identical formal inputs. [RECORD.json](RECORD.json) binds
44 commands with exit codes to those revisions and includes
SHA-256 digests of supporting sources, logs and reports.
[result.json](result.json) and the individual comparisons
bind the same 243 formal input digests. The final archive adds
no proof inputs.

## Scope of the exterior comparison

See the [proof module](../../Erdos64/ExteriorTest.lean),
[independent specification with exact signatures](../../ExteriorTestChallenge.lean),
[solution](../../ExteriorTestSolution.lean), [configuration](../../exterior-comparator.json),
[comparison](exterior-comparator-result.json) and
[kernel log](exterior-comparator.log). All names here are in
namespace `Erdos64`. Pair $i$ uses $i+1,i+2$ modulo three.
All counts $d$ are **vertices** on the inside path. Region
indices 0 through 6 denote 1, 3, 7, 15, $K,A,B$, in order.
The six concrete definitions are `regionCount`, `exteriorBlocked`,
`exteriorMeets`, `exteriorTwo`, `exteriorForbidden` and `exteriorGraphB`.

* `exterior_test` takes an arbitrary predicate $M(i,d)$.
  It gives seven equivalences characterizing blockage for
  **every** placement of the distinguished port. For instance
  all placements of 7 are blocked iff some pair forbids a
  count from 4 through 7 or two distinct pairs forbid 3.
* `exterior_crossing` takes an arbitrary simple graph with a
  Boolean partition, distinct outside ends, prescribed active
  links giving exactly the crossing edges and the **exact**
  inside path spectrum on each active pair. For any set $P$
  of lengths, blockage under the exterior predicate is equivalent
  to a Mathlib `Walk.IsCycle` crossing the partition with
  length in $P$. An exterior path of edge length $q$ blocks
  a count $d$ when $q+1+d\in P$.
* `exterior_domination` says that safety of $K$ or $A$ implies
  safety of every placement of 7. `exterior_single_pair`
  requires one supporting pair and all placements of indices
  0 through 3 blocked. It forces that pair to forbid counts
  in each of $\{1\},[2,3],[4,7],[6,15]$.
* `exterior_B` assumes distinct outside ends, $P$ consisting
  of powers of two at least four, safety of $B$ at placement
  zero and blockage of every placement of 7. It forces all
  links active, count 3 forbidden precisely at the two pairs
  with nonzero index, and no count 4 through 8 forbidden.
  At each of those two indices there is a simple exterior
  path of length $2^k-4$ with $k\ge3$, $2^k\in P$. On **any**
  pair there is no simple exterior path shorter than this
  witness by one through five edges.
* `exterior_B_spectrum` proves the exact vertex counts for the
  concrete graph on `Fin 8`. `exterior_B_safe` proves safety
  from an injective graph homomorphism of this graph to the
  inside, distinct outside ends, the active links, and absence
  of a cycle of length in $P$. This direction permits extra
  inside edges.

`exterior_single_pair` uses only `propext`. `exterior_B` uses
`propext` and `Quot.sound`. The other five use those and
`Classical.choice`. Independent challenge placeholders are
outside the accepted proof dependencies.

## Checks

* Pinned [Lean 4.35.0](lean-version.log), cache, build and
  [audit](axiom-audit.log) passed. The audit covers 3,225
  declarations from 129 proof modules, including 1,820 private
  declarations. All 36 sandboxed independent comparisons
  passed locally with Lean, NanoDa and con-ron, including the
  [affine target](affine-comparator-result.json).
* The hosted [push](https://github.com/Bropdrop/erdos64-lean/actions/runs/49198303186)
  and [PR mathematical checks](https://github.com/Bropdrop/erdos64-lean/actions/runs/49198308371)
  passed for the formal revision. These runs preceded adding
  the external packet 047 replay to the workflow. The
  [separate order workflow](https://github.com/Bropdrop/erdos64-lean/actions/runs/49198308372)
  checks older packets.
* [Preservation](preservation.log), [004](replay004.json),
  [042](boundary042.json), [the 043 control](piece043.log),
  [045](boundary045.json) and [046](boundary046.json) all
  passed. The older 024–034 archive is checked for integrity.
* [All 11 commands for packet 047](boundary047.json) passed.
  The two width closures, strict surface charges, angle tests,
  pentagons, the shore control and three short local calculations
  are external checks. Their [coverage arguments](../../research/boundary047/README.md)
  and the [structural theorem](../../research/boundary047/primitive/PATCHES.md)
  are written mathematics outside the Lean proof scope.
  The full conjecture remains open.

Run `python3 verification/research047/check_records.py` to verify
the archived logs, source digests and recorded exits. For fresh
verification use the commands in `RECORD.json` with fresh output
directories.
