# What missing turns force

This stage begins at `601fdfafb46fec48d900102f42fee876deb4c42f`.
All cycles and paths in the conclusions are simple. A turn is an
unordered pair of distinct edges at a vertex. A dyadic cycle has
length a power of two at least four.

## The strengthened target at girth ten

In a finite simple cubic graph on $n$ vertices of girth ten with
neither a 16-cycle nor a 32-cycle let $U$ count turns on no ten-cycle.
We prove
$$
                            U\ge\frac{729}{2861}n>n/4.
$$
This improves the [earlier $n/21$](../boundary023/README.md).
[The local enumeration](density/README.md) forces at least four
missing turns centered on **every** ten-cycle. The [integer
certificate](charge/README.md) handles the fact that vertices
may be counted many times. Both are computer-assisted results
and there is no order cutoff.

In the cubic [one-deficit minimum](../../docs/TERMINAL_SELECTION.md)
each such turn $x,v,y$ requires both a simple $x,y$ path of length
$Q$ and one of length $R-1$ outside $v$, with $Q,R$ powers of two
at least 16. See [the two replacements](../boundary022/README.md).
The count is a **lower bound** on how often the simultaneous demand
arises. The required upper bound remains open.

* [Edge surgery](surgery/README.md) applies to at least
  $\lceil729n/5722\rceil$ distinct edges, since a missing turn uses
  two edges and each edge belongs to at most four such turns.
  Through each edge some three-edge path lies on cycles of both
  types $P+1,Q+2$, or there is a chorded cycle or two disjoint
  cycles of total length $R+1$ or $R+2$ with $R\ge32$. The
  three-edge path need not use the original missing turn.
* [The odd-cycle bound](overlap/README.md) tests a different count
  $U_{17}$ of turns on no 17-cycle. If $s$ vertices are on cycles
  of length 11, 13 or 15, then $3U_{17}+2s\ge n$ and
  $12U_{17}+40s\ge5n$. In a cubic minimum the $U_{17}$ turns
  need odd witnesses of length at least 33. No equality of the
  two sets of missing turns is assumed.
* [A 52-vertex example](density/control.py) shows why even the
  two path lengths together are insufficient as a local test.
  Every missing turn has cycles of lengths 33 and 34 through it.
  There is no dyadic cycle and 34 vertices have degree two.
  [All-pairs minimality](exits/README.md) forces another choice
  of final edge for a specified pair. Any cubic extension of
  girth ten avoiding 16, 32 and 64 has order at least 1,582
  after rounding to even order. This bound is specific
  to that example.

## Other girths and formal scope

[The binary adjacency argument](minima/README.md) gives two
simultaneous smaller graphs in a cubic one-deficit minimum of
girth at least five. Projecting from the graph of two-edge paths
exhibits the precise collisions that obstruct a simple doubled
cycle. Finding one cycle free of these collisions would suffice
in this case.

[The independent Lean statement](../../FanChallenge.lean) and
[proof](../../Erdos64/TurnFan.lean) certify
`Erdos64.forced_overlap`. For integers $0<s<P$, if every cycle
has length at least $P+s$, there is no $2P$-cycle and a
$(P+s)$-cycle is given, then on it or its reversal there is
a segment of $s+1$ edges whose first and last $s$ edges force
each other. Every length-$P$ simple return for the first must
start along the final edge, and every such return for the second
must finish along the first edge. This works without assuming
finite order, cubicity, or that $P$ is a power of two. It
formalizes the overlap principle of [packet 022](../boundary022/general/README.md).

The other results here are written or computer-assisted. None
settles Erdős 64. Run from the repository root with Python 3,
C++17 and the pinned Lean tools

~~~sh
python3 scripts/verify_lean.py --fetch-cache
python3 scripts/verify_comparator.py --target fan
python3 evidence/replay_boundary024.py
~~~
