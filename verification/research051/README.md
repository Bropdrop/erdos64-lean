# Exact path lifts and routing with sparse links

Work on `research/odd-descent` resumed at
[030179b](https://github.com/Bropdrop/erdos64-lean/commit/030179bdca7a15a44a3004dea94df45766f931e3).
The [formal revision](https://github.com/Bropdrop/erdos64-lean/commit/ee7b80c3ec73402d7885508952e075b0ce3582bb),
[written proofs and certificates](https://github.com/Bropdrop/erdos64-lean/commit/1ecb1d0574596d6d170be30692dbe617b43665f8)
and [status revision](https://github.com/Bropdrop/erdos64-lean/commit/3001f515b196c7f49188f6a08499c882e79c5a90)
have the same 259 formal input hashes. The archive adds no
proof dependencies. [RECORD.json](RECORD.json) gives 53 successful
commands with exact input revisions, exit codes and SHA-256 hashes
for 252 further sources and the archived reports. [result.json](result.json)
and each comparison include the formal source digests.

## Lean scope

Read the [independent statement](../../LinkPackingChallenge.lean),
[solution](../../LinkPackingSolution.lean),
[proofs](../../Erdos64/LinkPacking.lean),
[configuration](../../links-comparator.json),
[comparison](links-comparator-result.json) and
[kernel log](links-comparator.log). The [audit](axiom-audit.log)
also prints the checked signatures and axiom lists.

The following theorems are in the `Erdos64` namespace. The two
Mathlib simple graphs can have different vertex types, without
a finiteness assumption. All path families being counted are finite.
`pathCapacity G k b` says every family of at most $k$ pairwise
vertex-disjoint simple paths in $G$ covers at most $b$ vertices.

* `link_chain_dist` uses pairwise disjoint sets $A_0,\ldots,A_n$,
  connected subgraphs $T_i$ on them contained in the corresponding
  induced graphs, and chosen sites $s_i,t_i$ with edges
  $t_i s_{i+1}$. It produces a Mathlib simple path from $s_0$
  to $t_n$ inside their union containing every chosen link and
  site, of length $n+\sum_i d_{T_i}(s_i,t_i)$.
* `link_chain_path` permits any prescribed first and last sites
  when the sets are connected and each consecutive pair has
  some link. The path meets every set and has length at least $n$.
* `link_chain_packing` lifts a family of chains of possibly
  different lengths with all their sets mutually disjoint. It
  covers at least the total number of sets by disjoint paths.
  `link_chain_capacity` bounds that number by $b$ when the
  family size is at most $k$ and `pathCapacity G k b` holds.
* `link_minor_path` and `link_minor_packing` lift simple paths
  and disjoint path families from $H$ to $G$ for a model by
  disjoint connected branch sets with an actual link for every
  edge of $H$. The endpoints inside the first and last sets can
  be prescribed. Individual lengths and total vertex coverage
  cannot decrease. `link_minor_capacity` proves
  `pathCapacity G k b → pathCapacity H k b` for every such model.

All seven depend exactly on `propext`, `Classical.choice` and
`Quot.sound`. The comparison includes the definition of
`pathCapacity`. No `CubicBound48` assumption enters. Challenge
placeholders are excluded from the solution dependencies.
There is no inference that a minor preserves dyadic cycle lengths.

## Verification results

* [Lean 4.35.0](lean-version.log), cache fetch, build and axiom
  audit passed. The audit covers 3,295 declarations in 133 proof
  modules, including 1,867 private declarations. Only the three
  allowed foundations occur, with no `sorryAx`. All 40 sandboxed
  comparisons passed using Lean, NanoDa and con-ron, including
  the [existing affine comparison](affine-comparator-result.json).
* The hosted [push](https://github.com/Bropdrop/erdos64-lean/actions/runs/49299119047),
  [draft PR](https://github.com/Bropdrop/erdos64-lean/actions/runs/49299131889)
  and [ordered checks](https://github.com/Bropdrop/erdos64-lean/actions/runs/49299131860)
  passed on the formal revision. The research revision adds two
  more external checks to the evidence workflow.
* Fresh [preservation](preservation.log) and checks for
  [004](replay004.json), [042](boundary042.json), [043](piece043.log),
  [045](boundary045.json), [046](boundary046.json), [047](boundary047.json),
  [049](four049.log) and [both](six050.log) [050](rings050.log) checkers
  passed. Their executable inputs and data remain unchanged.
  The [correction](../../research/boundary051/sparse/ROOT.md)
  to the degree-five enlargement is flagged in two 050 documents.
  The historical archive remains tied to its original revision.
* The [order check](orders051.log) verifies the cyclic-order
  tables for three children. The [independent checker](../../research/boundary051/cert/verify.py)
  verified [553,140 masks](rooted051.log). The
  [coverage proof](../../research/boundary051/cert/README.md)
  explains the labeled universe, symmetries and lifting of
  solutions through eight marks.

The other [051 results](../../research/boundary051/README.md)
are written mathematics. The rooted theorem at eight marks uses
the separate computation. The degree-seven block criterion uses
a cut-hitting factor whose existence is credited to Kaiser and
Škrekovski. The full Erdős conjecture remains unresolved.

Run `python3 verification/research051/check_records.py` from the
repository root for consistency checks. For fresh computations
use the commands in `RECORD.json` with fresh output directories.
