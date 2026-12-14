# Passage scale, planar cycles and branching

Branch `research/odd-descent` continues from
[`59ad39a`](https://github.com/Bropdrop/erdos64-lean/commit/59ad39a35bb0e034067f3e18e6d897a4c0f4eb0a).
The [formal revision](https://github.com/Bropdrop/erdos64-lean/commit/9d3f322ec7a478ee0e54fa6cc8758a71bfbb7cdc),
[mathematics and certificates](https://github.com/Bropdrop/erdos64-lean/commit/0aad8f32333a785af1f9924fbef41a7f7aaed823)
and [status revision](https://github.com/Bropdrop/erdos64-lean/commit/4b612253df29c2efa720fc45ed28f29968f78aba)
have identical formal inputs. [RECORD.json](RECORD.json)
lists the input revisions, 40 successful commands and hashes
of logs, reports and supporting sources. Formal inputs have
separate SHA-256 digests in [result.json](result.json) and
each comparison report. The archive adds no proof assumptions.

## The formal statements

Read the [proof](../../Erdos64/PassageScale.lean), the
[independent specification](../../PassageScaleChallenge.lean),
[solution imports](../../PassageScaleSolution.lean) and
[comparison settings](../../passage-comparator.json).
In `Erdos64.passage_scale` let $A$ be a finite set of natural
numbers, $a,b,w,D$ natural numbers, $a\in A$, $w+a$ even
and at least four. Require
$$
                    2(w+a)\le w+b+2D+4 .
$$
For every $y\in A$ with $a\le y<b$ and $w+y$ even suppose
there exists $z\in A$ with $y<z\le y+2D+2$ and $w+z$ even.
Then for some $y\in A$ with $a\le y$ and $w+y$ even, there
are naturals $t\le D$ and $k\ge2$ such that
$$
                        w+y+2t=2^k .
$$

In `Erdos64.passage_scale_dyadic` further assume a simple
graph $G$ on a vertex type in `Type`. For every $y\in A$
with $a\le y$ and $w+y$ even and every $0\le t\le D$ assume
there is a closed walk in $G$ satisfying Mathlib `IsCycle`
of length $w+y+2t$. The conclusion is
`Erdos64.HasDyadicCycle G`. The [comparison](passage-comparator-result.json)
includes this concrete definition. The [log](passage-comparator.log)
records the three kernels. The public theorems and private
helper `passage_cover` each depend precisely on `propext`,
`Classical.choice` and `Quot.sound`. The statement placeholders
are outside accepted dependencies.

## How far verification goes

* Pinned [Lean 4.35.0](lean-version.log), Mathlib cache, build
  and [axiom audit](axiom-audit.log) passed. All 3,135 owned
  declarations across 127 proof modules, including 1,758
  private declarations, use only permitted foundations.
  All 34 sandboxed statement comparisons passed locally
  using Lean, NanoDa and con-ron. These include the existing
  affine target. The hosted [push](https://github.com/Bropdrop/erdos64-lean/actions/runs/49188499507)
  and [PR mathematical evidence](https://github.com/Bropdrop/erdos64-lean/actions/runs/49188618347)
  runs passed on the formal revision.
* [Preservation](preservation.log), [packet 004](replay004.json),
  [eight checks for 042](boundary042.json) and the
  [043 wheel control](piece043.log) passed. The older
  024–034 archive is checked here for integrity.
* The [045 replay](boundary045.json) includes the 29
  [arm parameter cases](../../research/boundary045/average/STRICT.md),
  [independent local wheel tests](../../research/boundary045/independent/check.py)
  and the [integer payment certificate](../../research/boundary045/inflate/README.md).
  These are local exhaustive checks. The mapping from graphs
  to local conditions is proved on paper. The [triangle-free
  planar proof](../../research/boundary045/planar/TRIANGLE_FREE.md)
  uses the hand calculation of the six-letter inequality
  and does not require any of these programs.
* The [structural results](../../research/boundary045/README.md)
  are written proofs, outside the Lean theorem and comparator
  scope. The general conjecture remains unresolved.

Run `python3 verification/research045/check_records.py` to
check archived reports against these sources. Rerun the
commands in the record with fresh output paths for the
proof and certificate checks.
