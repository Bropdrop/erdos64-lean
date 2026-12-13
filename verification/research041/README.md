# Verification of common-power lifting and boundary counts

The branch `research/odd-descent` continued from
[`b8fc747`](https://github.com/Bropdrop/erdos64-lean/commit/b8fc7471999c1940a7aed244c4b2b25f96f7afeb).
[RECORD.json](RECORD.json) lists 34 successful commands with
input revisions and exit codes, plus SHA-256 hashes of the
reports, logs, written research and supporting files. See
[the build report](result.json) for the formal input hashes.

## Exact scope

[`BoundaryLift.lean`](../../Erdos64/BoundaryLift.lean)
formalizes ingredients of earlier written boundary counts.
[The independent statement](../../BoundaryChallenge.lean)
defines `HasDyadicCycle` using Mathlib `Walk.IsCycle` and
length $2^k$ for $k\ge2$. It defines `degreeDeficit` as
the sum of the truncated natural differences $3-\deg v$
and `OneDeficitBound N` as the assertion that every finite
nonempty simple graph of order less than $N$ and deficit
at most one has a dyadic cycle.

* `Erdos64.boundary_lift` takes simple graphs $Q,G$, an
  injective map of the vertices of $Q$ to those of $G$
  and a common integer $j\ge0$. For each oriented edge
  of $Q$ there is a specified simple path of length $2^j$
  in $G$ between its images. Interiors miss all vertex
  images and are disjoint for distinct unordered edges.
  No compatibility between opposite orientations is required.
  If $G$ has no dyadic cycle, neither has $Q$. This implication
  needs no finiteness, degree or smaller-order hypothesis.
* `Erdos64.boundary_deficit` assumes `OneDeficitBound N`.
  Any nonempty finite dyadic-free simple graph $Q$ of
  order $n<N$ has deficit at least two.
* `Erdos64.boundary_edges` under the same bound and $n<N$
  gives $|E(Q)|\le 2n-3$ in natural numbers, including
  the empty case with subtraction truncated at zero.

The [import-only solution](../../BoundarySolution.lean)
and [comparison configuration](../../boundary-comparator.json)
are independent of the Challenge placeholders. These
placeholders are absent from proof dependencies. The
[comparison report](boundary-comparator-result.json) and
[log](boundary-comparator.log) show agreement on all three
theorems and all three definitions, with the sandbox enabled
and acceptance by the Lean, NanoDa and con-ron kernels.
Each new theorem uses exactly `propext`, `Classical.choice`
and `Quot.sound`. The [audit](axiom-audit.log) prints the
signatures, hypotheses, axioms and declaration inventory.

## Revisions and checks

* The [preservation check](preservation.log) and [packet 004
  replay](replay004.json) ran on the starting revision.
  Their inputs are unchanged. The earlier cage inputs and
  conditional results using `CubicBound48` retain their scope.
* [`e1f7920`](https://github.com/Bropdrop/erdos64-lean/commit/e1f79204cd50c6bc2f09e8145d4f6155cd16e375)
  is the formal revision. The pinned Lean 4.35.0 build,
  audit and **31** independent comparisons passed, including
  abelian and affine. The inventory has 223 formal inputs,
  124 proof modules and 3,072 declarations including 1,701
  private ones. The hosted [push](https://github.com/Bropdrop/erdos64-lean/actions/runs/49174780264)
  and [PR](https://github.com/Bropdrop/erdos64-lean/actions/runs/49174786222)
  proof checks passed, as did the separate [ordered evidence
  workflow](https://github.com/Bropdrop/erdos64-lean/actions/runs/49174786225).
* [`e4c568f`](https://github.com/Bropdrop/erdos64-lean/commit/e4c568f78914ae5a2e29254c1d835c8ec19028a9)
  records the [written mathematics](../../research/boundary041/README.md).
  [`6c85618`](https://github.com/Bropdrop/erdos64-lean/commit/6c85618de65efe3d88eedfa8265170f2586d52a6)
  records the [open cases](../../docs/CONTINUATION.md#after-the-three-path-construction).
  Both have exactly the checked formal input hashes. The
  results on vertex transitivity, short even cycles, pathwidth,
  local detours, stationary limits and multiple regions are
  written arguments outside this formal comparison. There
  is no new finite search or claim of a general solution.

Run `python3 verification/research041/check_records.py` to
check consistency against this checkout. This also checks
the earlier packet 024–034 reports against
[the prior archive](../research035/RECORD.json) and source
hashes. Those prior reports do not count as fresh local
runs. For fresh proofs and searches use the commands in
`RECORD.json`. Timings and temporary paths vary.
