# Exact minor lengths and four-edge obstructions

Work continued on `research/odd-descent` from
[aff352e](https://github.com/Bropdrop/erdos64-lean/commit/aff352e2348efa037596e024da8ad069f218bf22).
The [formal revision](https://github.com/Bropdrop/erdos64-lean/commit/e7f8199bf6e3214ab8173ede8477ee2245207ad4),
[research and trail checker](https://github.com/Bropdrop/erdos64-lean/commit/c8a41947f4fac5d0cc85f85cb496eb4a155ad2d6)
and [status revision](https://github.com/Bropdrop/erdos64-lean/commit/470e95d69902de0b471ef05db7e88b9b4bcc1ee8)
share the same 251 formal inputs. The archive itself changes
none of them. [RECORD.json](RECORD.json) lists 47 commands,
input revisions, exit codes and SHA-256 digests of supporting
sources and reports. [result.json](result.json) and each
comparison record the formal input digests separately.

## Scope of the new Lean target

Read the [independent statements](../../MinorLengthsChallenge.lean),
[solution](../../MinorLengthsSolution.lean),
[proofs](../../Erdos64/MinorLengths.lean),
[configuration](../../minor-comparator.json),
[comparison](minor-comparator-result.json) and [kernel log](minor-comparator.log).
The [audit](axiom-audit.log) prints the declarations as checked.

The graph $G$ is an arbitrary Mathlib simple graph. The row
and column index types are arbitrary. `Erdos64.minorRoutes`
requires disjoint row and column sets, contact vertices
$a_{ix}$ in their rows, simple row paths $r_i(x,y)$ between
contacts and, for different rows, simple column routes $q_x(i,j)$
of length at least two between the indicated contacts with
all interior vertices in the column. Row contacts need not be
distinct. In the formulas below a path symbol denotes its length.

* `Erdos64.minor_routes` assumes disjoint branch sets, connected
  spanning subgraphs of their induced graphs and an edge
  between each row and each column. It supplies all contacts
  and routes at once. Row lengths are distances in the chosen
  row subgraphs, and column lengths are the corresponding
  column distances **plus two**.
* `Erdos64.minor_two` takes the route data, distinct $i,j$ and
  distinct $x,y$. It gives a Mathlib `Walk.IsCycle` in $G$
  based at $a_{ix}$ of length
  $q_x(i,j)+r_i(x,y)+q_y(i,j)+r_j(y,x)$.
* `Erdos64.minor_three` requires pairwise distinct $i,j,k$
  and pairwise distinct $x,y,z$. The corresponding length is
  $q_x(i,j)+r_i(x,y)+q_y(i,k)+r_k(y,z)+q_z(k,j)+r_j(z,x)$.
  Both results identify the support exactly as the union of
  the displayed paths' supports.
* `Erdos64.minor_two_dyadic` and `Erdos64.minor_three_dyadic`
  assume the respective sum equals $2^e$ for a natural $e$.
  They prove `Erdos64.HasDyadicCycle G`, which includes the
  lower bound $e\ge2$.

All five depend exactly on `propext`, `Classical.choice` and
`Quot.sound`. The independent specifications contain deliberate
placeholders. No accepted solution depends on these or on
`sorryAx`. No theorem assumes `CubicBound48` here. Forcing a
dyadic sum, the repeated-row constructions, the five-edge
terminal theorem and the packing and limiting arguments in
[packet 049](../../research/boundary049/README.md) are outside
this comparison.

## What passed

* Pinned [Lean 4.35.0](lean-version.log), cache, build and axiom
  audit passed locally. The audit covers 3,267 declarations from
  131 proof modules, including 1,852 private declarations. All
  38 sandboxed comparisons passed locally with Lean, NanoDa
  and con-ron, including the [affine theorem](affine-comparator-result.json).
* The hosted [push](https://github.com/Bropdrop/erdos64-lean/actions/runs/49280588198),
  [PR](https://github.com/Bropdrop/erdos64-lean/actions/runs/49280596392)
  and [order workflow](https://github.com/Bropdrop/erdos64-lean/actions/runs/49280596420)
  passed for the formal revision. The later workflow addition
  runs the new external trail checker.
* [Preservation](preservation.log) and fresh checks of [004](replay004.json),
  [042](boundary042.json), [043](piece043.log), [045](boundary045.json),
  [046](boundary046.json) and [047](boundary047.json) passed.
  The baseline is the input reference for those replays. Their
  scripts and evidence are unchanged through the status revision.
* The [new external checker](../../research/boundary049/ports/verify_four.py)
  verified [40 trails](four049.log) in the two final graphs
  of the [four-mark proof](../../research/boundary049/ports/FOUR.md).
  The reduction to those graphs, symmetry argument and other
  structural results are written mathematics. No finite census
  of all primitive graphs or full conjecture proof is asserted.

Run `python3 verification/research049/check_records.py` at this
revision to check recorded results and the active sources. For
fresh verification use the commands in `RECORD.json` with fresh
output directories.
