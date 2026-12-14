# Compatible detours and a weighted identity for terminal paths

The starting revision for this packet on `research/odd-descent` is
[f8f490b](https://github.com/Bropdrop/erdos64-lean/commit/f8f490bb04281a8091f979415366312d63e1b7b0).
[RECORD.json](RECORD.json) records the input revisions, commands,
exit codes and SHA-256 digests. No general solution or verified
counterexample is claimed.

## Kernel-checked result

[43c1048](https://github.com/Bropdrop/erdos64-lean/commit/43c1048971bd821b53d6ba9b08549ae47480679f)
passed the [build and declaration audit](result.json) on Lean
4.35.0 and the [hosted verification](https://github.com/Bropdrop/erdos64-lean/actions/runs/49147014757).
There are 2,810 declarations in 113 proof modules, including
1,464 private declarations. All 185 formal input hashes agree
between the audit, the 22 sandboxed comparisons and the graph
and status revisions. See [the audit log](axiom-audit.log) for
the types and axiom dependencies.

[TerminalIdentity.lean](../../Erdos64/TerminalIdentity.lean)
proves `Erdos64.terminal_identity`. The graph is a simple graph
on a finite linearly ordered type with decidable adjacency and at
least three vertices. The terminals are the minimum and maximum.
Every interior vertex has degree at least three and neighbors
on both sides. The result chooses an edge $uv$ with $u<v$ and
four Mathlib `IsPath` walks from the first terminal to the last
with $|A|+|D|=|B|+|C|+2$. The same witnesses give
$w(A)+w(D)=w(B)+w(C)+w(uv)+w(uv)$ for every unordered edge
weight function into any additive commutative monoid in `Type`.
The linear ordering remains an input. The theorem uses precisely
`propext`, `Classical.choice` and `Quot.sound`.

The [independent statement](../../IdentityChallenge.lean) and
[solution](../../IdentitySolution.lean) passed the
[new comparison](identity-comparator-result.json). The
[log](identity-comparator.log) records acceptance by con-ron,
NanoDa and the Lean default kernel. The independent statement's
deliberate placeholder is outside the solution dependencies.
The audit checks all owned proof modules, including private
declarations, against the three permitted foundations.

## Graph arguments and external calculations

[c4fdd1b](https://github.com/Bropdrop/erdos64-lean/commit/c4fdd1b3b803b491735d613aa0a321c21f1f2638)
contains the [written proofs and calculation sources](../../research/boundary033/README.md).
The [final replay](boundary033.json) covers ten checks and
100 input hashes, including the earlier calculation sources.
It supersedes intermediate runs on smaller inventories.
The checks cover exit choices, the arithmetic through orders
seven and eight, the residual face bound, short balanced
circuits, rings, the grouped square and two interacting doubles.
The lengths are counted on simple lifts under the hypotheses
proved in the written arguments. The checks do not enumerate
all finite graphs or verify the written arguments in Lean.

All these graph restrictions assume a finite simple cubic
graph of girth ten, each edge on one to three ten-cycles, a
missing turn at every vertex and absence of a simple dyadic
cycle. The [girth bound](../../research/boundary033/high/README.md)
and [clean case](../../research/boundary033/clean/README.md)
require their respective link and grouping hypotheses. The
[status revision](https://github.com/Bropdrop/erdos64-lean/commit/95a45d768a6f71f4d2867e375b102a4208b75e02)
includes the [continuation record](../../docs/CONTINUATION.md).

The archive also includes the preservation check, packet 004,
both five-face checks and the replays for packets 024 through
032. The [packet 004 replay](replay004.json) is separate from
the Lean proofs. The cubic-bipartite result through 70 retains
its external classification inputs. Earlier conditional
statements retain their explicit assumptions.

Run `python3 verification/research033/check_records.py` to
compare the archived reports to the active inputs. For fresh
builds and searches use the commands in the record. The
comparator logs use temporary configuration paths. The
script regenerates the configurations for each invocation
without relaxing the sandbox.
