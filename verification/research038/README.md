# Verification of two complementary cycles and the interval count

The branch `research/odd-descent` resumed from
[`29c0664`](https://github.com/Bropdrop/erdos64-lean/commit/29c0664ed5cba84aa533fee9826fba882f214e1f).
[RECORD.json](RECORD.json) contains the 31 fresh commands,
their exact input revisions and zero exit codes, with source
and output SHA-256 digests.

## Lean results

The formal revision
[`11905e1`](https://github.com/Bropdrop/erdos64-lean/commit/11905e18458232b84aaf5ac0f43fdb45090b5222)
passed the pinned [Lean 4.35.0 build and audit](result.json),
all 28 independent sandboxed comparisons and the hosted
[push](https://github.com/Bropdrop/erdos64-lean/actions/runs/49164095926),
[PR proof](https://github.com/Bropdrop/erdos64-lean/actions/runs/49164101070)
and [ordered evidence](https://github.com/Bropdrop/erdos64-lean/actions/runs/49164100912)
checks. There are 211 formal inputs, 121 proof modules and
3,037 audited declarations, including 1,673 private ones.
The formal inputs are unchanged in the subsequent research
and status revisions.

See [the independent challenge](../../CrossingChallenge.lean)
and [the declaration audit](axiom-audit.log) for full signatures.
All five results are in namespace `Erdos64` for a Mathlib
simple graph. Write $P_i$ for the vertex at position $i$.

* [`two_bridges`](../../Erdos64/TwoBridges.lean) takes a walk
  $P$ with prefix through $\max(k,l)$ simple, $i<j<\min(k,l)$,
  $k\ne l$, positions in bounds, and disjoint simple paths
  from $P_i$ to $P_k$ and $P_j$ to $P_l$ meeting $P$ only at
  their own ends. For path lengths $p,q$, it gives a simple
  cycle of length $j-i+|k-l|+p+q$ with exact support.
* `two_bridges_complement` uses $P$ a simple cycle and
  $i<j<k<l$ strictly before the final return. It gives the
  other simple cycle with exact support and length
  $\ell(P)-(j-i)-(l-k)+p+q$.
* [`contact_tree`](../../Erdos64/ContactTree.lean) gives one
  parity function $f$ for a connected set outside a closed
  walk. Every pair of distinct contact vertices at $i,j$
  has a simple return with interior in this set of length
  at least two congruent to $f(i)+f(j)$ modulo two.
* [`crossing_eight`](../../Erdos64/MixedIntervals.lean) uses
  a longest even cycle in the complementary construction.
  If the two removed arcs total at most four, the added
  paths total at least four and parity is preserved, a
  simple cycle of length eight exists.
* `mixed_interval_bound` takes a longest even cycle, no
  eight-cycle, $t$ pairwise disjoint connected sets outside
  the cycle and $m$ ordered, disjoint one- or two-edge
  intervals before the final return. When each interval
  has its ends adjacent to different specified sets,
  $m\le 2t(t-1)$. No degree bound, four-cycle exclusion or
  3-connectivity is a hypothesis of this Lean theorem.

All five depend on exactly `propext`, `Classical.choice`
and `Quot.sound`. The [solution](../../CrossingSolution.lean)
imports only the proof chain. The [comparison](crossing-comparator-result.json)
and [log](crossing-comparator.log) confirm sandbox isolation and
acceptance by Lean, NanoDa and con-ron. The deliberate Challenge
placeholders are absent from accepted proof dependencies.
No added mathematical axiom or `sorryAx` is permitted.

## Written proofs and preserved evidence

[`d873466`](https://github.com/Bropdrop/erdos64-lean/commit/d87346657da08c8f9114f5a9591a0c1560367e37)
records the [mathematical arguments](../../research/boundary038/README.md).
The stronger subquadratic estimates, endpoint residues,
polynomial matching, alternative for complete paths and
treewidth results are written proofs outside the kernel checks.
[`3e38340`](https://github.com/Bropdrop/erdos64-lean/commit/3e38340e2f74320ac7c928386ca7871c06b4e622)
records the [remaining problem](../../docs/CONTINUATION.md).
There is no resolution of the full conjecture in this packet.

The [preservation check](preservation.log) and
[boundary 004 replay](replay004.json) were rerun.
Unchanged 024 through 034 replay reports are linked by digest
to the [earlier archive](../research035/RECORD.json) and their
sources. They are not counted as fresh runs. The earlier
external cage inputs and hypotheses such as `CubicBound48`
retain their original scope. No new computational classification
is claimed.

Run `python3 verification/research038/check_records.py` to verify
the archive against this checkout. For fresh proofs and replays
use the commands in `RECORD.json`. Timings and temporary paths vary.
