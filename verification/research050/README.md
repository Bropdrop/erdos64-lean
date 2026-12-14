# Even subcubic selections and the four-edge routing problem

Work on `research/odd-descent` resumed at
[fec217f](https://github.com/Bropdrop/erdos64-lean/commit/fec217f1fdba6d698dd9ed4b5d6b8a44862b2717).
The [formal revision](https://github.com/Bropdrop/erdos64-lean/commit/a6ba4fa97b56a8518f0d2063ebc1910f866747db),
[written proofs and checker](https://github.com/Bropdrop/erdos64-lean/commit/9574b71cb124d9a90acff85906d281062858e326)
and [status revision](https://github.com/Bropdrop/erdos64-lean/commit/dea2d9a487f409dd8eb4d0fa2258efb7c24988dd)
share the same 255 formal inputs. This archive changes none.
[RECORD.json](RECORD.json) gives 50 successful commands with input
commits and exit codes, plus SHA-256 digests of the other 227 sources
and of the archived reports. [result.json](result.json) and each
comparison record the formal input digests.

## Exact formal scope

See the [independent statement](../../TerminalPackingChallenge.lean),
[solution](../../TerminalPackingSolution.lean),
[proofs](../../Erdos64/TerminalPacking.lean),
[configuration](../../terminal-comparator.json),
[comparison](terminal-comparator-result.json) and
[kernel log](terminal-comparator.log).
The [audit log](axiom-audit.log) gives the checked signatures.

Let $G,H$ be Mathlib simple graphs on the same finite type,
with $H\le G$. Every degree of $H$ is even and at most three.
There is no degree assumption on $G$. Active components of $H$
are those meeting the set of nonisolated vertices.

* `Erdos64.terminal_component_cycle` gives, for each active
  component $C$, a Mathlib `Walk.IsCycle` in $G$ with vertex
  set exactly $C$, length $|C|$ and every edge in $H$.
* `Erdos64.terminal_component_dyadic` gives `HasDyadicCycle G`
  for any component of size $2^e$ with $e\ge2$.
* `Erdos64.terminal_path_packing` produces one simple path per
  active component in count, with mutually disjoint supports
  and all edges in $H$. Their union of supports is exactly the
  support of $H$, with cardinality $|E(H)|$.
* `Erdos64.terminal_many_components` assumes `pathCapacity G k b`,
  meaning every family of at most $k$ pairwise vertex-disjoint
  simple paths in $G$ covers at most $b$ vertices. If $|E(H)|>b$,
  there are more than $k$ active components of $H$.

All four depend exactly on `propext`, `Classical.choice` and
`Quot.sound`. The independent challenge placeholders are absent
from the proof dependencies. No `CubicBound48` assumption enters
these theorems. The comparison checks the three definitions
`HasDyadicCycle`, `activeComponents` and `pathCapacity` as well.

## Checks

* Pinned [Lean 4.35.0](lean-version.log), fetch, build and axiom audit
  passed. The audit covers 3,279 declarations in 132 proof modules,
  including 1,858 private declarations. All 39 local sandboxed
  comparisons passed with Lean, NanoDa and con-ron, including the
  existing [affine comparison](affine-comparator-result.json).
* The hosted [PR check](https://github.com/Bropdrop/erdos64-lean/actions/runs/49289133481)
  and [order workflow](https://github.com/Bropdrop/erdos64-lean/actions/runs/49289133548)
  passed on the formal revision, along with its
  [push run](https://github.com/Bropdrop/erdos64-lean/actions/runs/49289123119).
  The later workflow addition invokes the new trail checker.
* [Preservation](preservation.log) and fresh checks of
  [004](replay004.json), [042](boundary042.json), [043](piece043.log),
  [045](boundary045.json), [046](boundary046.json), [047](boundary047.json)
  and [049](four049.log) passed. The baseline identifies their inputs,
  unchanged through the status revision.
* The [independent checker](../../research/boundary050/ports/verify.py)
  passed for the 16,596 new [trail masks](six050.log).
  [Coverage](../../research/boundary050/ports/FINITE.md) uses a
  written reduction plus exhaustive generation with symmetry
  transport. These tests concern rooted trails.
* The later [tree extension](../../research/boundary050/joins/BUNDLES.md)
  retains the exact same Lean inputs and six-mark certificates
  as [the earlier archive](https://github.com/Bropdrop/erdos64-lean/tree/2e83a616c35b7e75649646503fc5e65468e5bbd6/verification/research050).
  In addition the [four-link control](../../research/boundary050/joins/FOUR.md)
  passed an [independent check](rings050.log) of every simple
  cycle of its explicit 40-site graph, including cycles with
  unrestricted visits.

The [tree theorem with chords](../../research/boundary050/joins/CHORDS.md),
the [seven-link bound](../../research/boundary050/joins/SEVEN.md),
[simultaneous routing](../../research/boundary050/joins/TURNS.md)
and other structural results in [050](../../research/boundary050/README.md)
are written proofs using the references there. The existence
of the cut-hitting factor is credited to Kaiser and Škrekovski.
The full conjecture is unresolved.

Run `python3 verification/research050/check_records.py` to check
the archived reports against the source. For fresh computations
use the commands in `RECORD.json` with fresh output directories.
