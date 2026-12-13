# Uniform restrictions on hypothetical counterexamples

Start from `b76efa191775998ac23dc321e1e2064e9e6cca40` on
`research/odd-descent`. Erdős 64 remains open here. The results
below apply at arbitrary orders. They do not assume that a graph
admits a partition into pentagons, ten-cycles or covers.

All graphs are finite and simple in the written results. A dyadic
cycle is simple of length $2^k$ with $k\ge2$. The degree deficit
is $\sum_v(3-\deg v)_+$. Use least order and then fewest edges for
each indicated minimum. The [one-deficit formulation](../../docs/TERMINAL_SELECTION.md)
is equivalent to the original problem. Allowing two deficits tests
the stronger [prescribed-edge question](../boundary007/rooted/README.md).
A failure of the original conjecture guarantees existence of all
these minima. They need not be the same graph.

## Main written results

* [Actual return path](rotations/BRIDGE.md). Every one-deficit
  minimum has a two-terminal subgraph $H$ with a simple exterior
  return and a 3-connected completion. Its [reversible edges](rotations/README.md)
  yield an exact lattice of terminal path differences, a canonical
  sequence of layers and residue bounds. A separate
  [sumset argument](rotations/EDGE.md) turns these into consecutive
  **actual lengths**. If there are at least $9a+2$ interior
  layers each of order at most $a$, and $d,D$ are the shortest
  and longest terminal lengths, then every integer between
  $d+F$ and $D-F$ occurs, $F=(9a+6)(a-1)$. Every return
  of length $t$ converts each such length $z$ into a simple
  cycle of length $z+t$. The proof gives a forbidden window
  for $d+t$ using only $d,a,t$. There is also an
  [improved bound for the two-deficit minimum](rotations/INTERVAL.md).
* [Polynomial gap in high-degree vertices](surgery/README.md).
  In either an ordinary or a one-deficit minimum, with $h$ vertices
  of degree at least four among $n$ vertices, $n-3h=\Omega(n^\delta)$
  for $\delta=(1-\log_2\varphi)/(2-\log_2\varphi)>0.234$,
  $\varphi=(1+\sqrt5)/2$. The proof converts two disjoint paths
  chosen by integral flow into many intervals of cycle lengths.
  The spacing obstruction below bounds how many intervals can
  avoid all powers simultaneously. A [local replacement](surgery/triangle.md)
  excludes every fully assigned auxiliary triangle.
* [All pairings at once](matching/SWITCHES.md) gives a joint
  inequality on totals along disjoint paths. [Terminal gaps](separators/README.md)
  force large chordless cycles and many contacts, and restrict
  which matching witnesses can cross a separator.
* [Missing turns](extremal/README.md) are quantified for girth
  one more than a power of two. At girth five, [acyclic overlaps](extremal/FOREST.md)
  give $36I+18R\ge7n+47Z$ in a dyadic-free graph of minimum
  degree two or more with independent high vertices. Here $I$
  counts edges outside pentagons, $R$ counts degree-two vertices
  and $Z$ counts cubic vertices outside pentagons. The
  [shared pentagon](extremal/SHARED.md) and [theta block](extremal/LINKS.md)
  results resolve the indicated patterns of contacts.
* At deficit four a bipartite subgraph of a one-deficit minimum
  has [high vertices in both parts and rank restrictions](matching/README.md).
  The [four-linear obstruction](parity/README.md) treats a
  different incidence threshold in the two-deficit minimum.
  Deleting a terminal and any other vertex from that minimum
  [leaves an odd cycle](parity/peel.md) by a written argument.

## Formal proofs

The following two pairs of Lean results use arbitrary Mathlib
simple graphs in `Type`, with no finiteness or degree assumption.

[TerminalSeries](../../Erdos64/TerminalSeries.lean) proves
`Erdos64.terminal_series` and `Erdos64.terminal_series_cycle`.
A chain of regions meets earlier regions only at the prescribed
entry to the new one. Within region $i$ every length
$a_i+s d_i j$ for $0\le j\le r_i$ is realized by a simple path
between its prescribed terminals. Assume
$d_i\le1+\sum_{k<i}d_k r_k$ for each $i$. Then every length
$\sum_i a_i+s q$ with $0\le q\le\sum_i d_i r_i$ occurs on a simple
path through the chain. Indeed the shifted intervals of integer
offsets overlap or are consecutive. Split off the last offset
and concatenate, using the single allowed intersection for
simplicity. With $s>0$, add a simple return whose interior
misses all regions. If the shifted interval contains a power
of two at least four in the correct residue class, closing the
selected path gives a Mathlib `IsCycle` of exactly that length.

For the arithmetic alone one can sort the strides before applying
the interval argument. Once the indices are chosen, the paths
still concatenate in the original graph order. This observation
is a written corollary. The [independent statements](../../SeriesChallenge.lean)
use the actual order.

[DyadicSpacing](../../Erdos64/DyadicSpacing.lean) proves
`Erdos64.dyadic_spacing` and `Erdos64.dyadic_spacing_cycle`.
Take marks with gaps at least $2c$, $c\ge6$. If no difference
is in $[3P/4,P-c]$ at any dyadic scale $P\ge4$, any
$\operatorname{Fib}(k+3)$ consecutive marks have span greater
than $2^{k+3}-c$. Split into the previous two Fibonacci groups,
separated by one gap to pay both errors. The span then exceeds
three quarters of the new scale, forcing it past the forbidden
interval. Thus if the marks fit within this span bound and every
pair at distance $D$ realizes every integer cycle length from
$D+c$ through $\lfloor4D/3\rfloor$, a simple dyadic cycle exists.
See the [independent statements](../../SpacingChallenge.lean)
and [application with $c=6$](surgery/README.md).

The derivations of graph hypotheses above are written mathematics.
The formal results do not assert that every minimum has such a
chain, or sufficiently many marks.

## External calculations

Run `python3 evidence/replay_boundary034.py` for the two C++17
verifiers. The [binary labels](parity/unique.md) and [peeling histories](parity/peel.md)
give the exact search universes, reductions, symmetry arguments and
counts. In particular at least two high columns are needed with
nine or more columns, row degrees at most three, $2u+v-m\le4$,
and the stated exclusions of four-cycles, eight-cycles and doubled
graphs. The small-order applications also use the
[prior enumeration through 24](../boundary017/cuts/README.md).
These checks do not enumerate all graphs in the conjecture.
The [continuation record](../../docs/CONTINUATION.md) distinguishes
the remaining structural targets.
