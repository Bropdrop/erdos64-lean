# Bipartite graphs with three units of missing degree

**Computer-assisted theorem.** Let $H$ be a finite simple bipartite graph
of maximum degree at most three on $2\le n\le88$ vertices. If its total
deficit
$$
 D(H)=\sum_v (3-d_H(v))=3n-2|E(H)|
$$
is at most three, then it has a simple cycle of length 4, 8 or 16.
The proof also applies to a bipartite graph of arbitrary degrees with
a spanning subgraph of maximum degree three and at least $(3n-3)/2$
edges.

In particular, the [one-edge obstruction](../../boundary006/rooted/README.md)
in the **subcubic** case needs at least 89 vertices. This gives a result
for missing degrees beyond the earlier [cubic argument](../../boundary005/bipartite/README.md).
It does not increase the previous order-128 cutoff for cubic graphs.
It does not cover arbitrary higher degrees with three degree-two
vertices. A separate [spectral argument](SPECTRUM.md) allows unbounded
higher degrees and covers the no-six-cycle case through order 234 for
at most three degree-two vertices and minimum degree two.

The [path consequences](PATHS.md) force first-edge and last-edge choices
at four-terminal cuts and locate collisions in prescribed power-length
paths, with an additional result on cubic graphs becoming bipartite after
two edge deletions. These arguments do not solve the full conjecture.
There is no Lean verification or claim of priority here.

## Proof and scope

If a graph under the finite theorem were a forest, its deficit would be
at least $3n-2(n-1)=n+2\ge4$. Delete vertices of degree at most one
while possible. Each step decreases the deficit and retains a cycle.
It therefore suffices to treat nonempty graphs of minimum degree two
and maximum degree three with at most three degree-two vertices.

The [coverage argument](COVERAGE.md) reduces any smallest counterexample
to a connected configuration with $v$ points, three of them terminals,
and $v-1$ blocks, all of degree three. Here $2v-1\le88$ implies
$v\le44$. A graph without a six-cycle would have girth at least ten,
so the [spectral bound](SPECTRUM.md) gives a C16. With a six-cycle
the two triangle roots are exhaustive, using the minimum-order
argument to find a cubic point on the cycle.

At a point of degree two, in addition to every legal next block the
search permits leaving the point at degree two when a terminal slot
remains. The packing bound discounts up to two fresh partners for each
such slot. The [verifier](verify.cpp) checks every required branch and
every local path certificate, independently of the
[generator](generate.cpp). These programs adapt the matching files of
[packet 005](../../boundary005/bipartite/README.md), retaining the
incidence search viewpoint of
[Tranquilli](https://arxiv.org/abs/2608.02675) and path certification
approach of [Zhuge](https://zenodo.org/records/21981786). See the
earlier attribution notes for details. No external order bound or
classification is a hypothesis here.

| Point cap | Root | States | Packing rejections | Explicit paths |
|---:|---:|---:|---:|---:|
| 40 | 1 | 174,718 | 81,170 | 5,697,950 |
| 40 | 2 | 1,375,630 | 704,479 | 47,257,354 |
| 44 | 1 | 712,147 | 364,480 | 26,073,542 |
| 44 | 2 | 5,398,171 | 2,764,471 | 205,076,222 |

The cap-44 proofs together have 6,110,318 states with 231,149,764
explicit paths. Both roots passed. The deposit includes the compressed
cap-40 proof streams, supporting order 80, and hashes and exact
regeneration code for the larger cap-44 streams. Raw proofs at cap 44
require about half a gigabyte in total. These are finite proofs relying
on the coverage argument, the checker and its runtime.

## Reproduction

Run these commands from this directory using Python 3 and a C++17 compiler.

~~~sh
python3 replay.py
python3 replay.py --cap 44
~~~

The first command replays the [cap-40 receipt](cap40.json) against the
two archived streams. The second checks the [cap-44 receipt](cap44.json),
generating missing raw proofs before checking. The receipts record
source and stream SHA-256 hashes, actual checker commands and exit
statuses. They were recorded using completed generator checkpoints.
Both commands check the integer inequalities in the spectral table.

Use `--checkpoint DIRECTORY` to retain or reuse raw proofs per root.
Each root has its own filename containing both cap and root. An
interrupted generation leaves only a partial stream which the next run
replaces. Use `--rebuild` to regenerate unconditionally. The full
regeneration can take several minutes. An interrupted computation or
passing only one root does not establish the finite theorem. No claim
is made for cap 48, where only the first root completed in a pilot.
