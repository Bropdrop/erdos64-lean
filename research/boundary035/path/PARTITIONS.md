# An inequality for every partition of a cycle

Let $J$ be a 3-vertex-connected finite simple graph. Let $G$
be $J$ or $J$ with one edge removed. Suppose $G$ has no dyadic
cycle. The latter option permits the graph $H$ inside **every**
[one-deficit minimum](../../boundary034/rotations/BRIDGE.md).
Only the actual edges of $G$ are used in cycle constructions.

Fix an even cycle of $G$ on $n$ vertices. Partition its vertices
into $p\ge2$ nonempty consecutive intervals of orders at most
$b$, for any integer $b\ge2$. Keep a chord inside an interval
if both its ends are cubic in $J$ and the chord belongs to
$G$. These chords form a matching. Let $M$ count **all**
cycle vertices missed by the kept chords, including vertices
of higher degree, vertices with an edge going outside, and
vertices matched into other intervals.

**Theorem.** Every such partition satisfies
$$
             7M+22p+\tfrac32 b^2 > n/18.                    \tag{1}
$$
There is no bound on the spans of the discarded chords, and
the intervals can have different orders.

For example when $n\ge10^8$ and the intervals have orders at most
$\lfloor\sqrt n/10\rfloor$ with $p\le11\sqrt n$, one must have
$M>n/500$. For a Hamilton cycle of a cubic graph with no deleted
edge, this means more than $n/1000$ chords between intervals
**for every such partition**. Here (1) uses
$22p\le0.0242n$ and $3b^2/2\le0.015n$.

## Proof

In an interval of order $w$ with $u$ missed vertices, allow just
the path along the interval and the kept chords inside it. Write
$A$ for all savings from the original $w-1$ edges on simple paths
between its two ends. For a singleton take $A=\{0\}$. The set
contains zero and lies in $[0,b-1]$. Call the interval good if
$u<w/3$. On each good interval the gcd of $A$ divides two by
[packing](PACKING.md), using exclusion of both four and eight.
Also its maximum saving is at least
$$
                       5w/9-7u-22 .
$$
Indeed the [distance estimate](CYCLES.md#a-distance-estimate-with-exceptions)
applies with at most $u+2$ marks, including the endpoints. All
unmarked vertices have their three incident edges of $J$ present.
The estimate gives distance at most $4w/9+7u+21$, as needed.

Use only the zero saving on intervals that are not good. This
still meets the same lower bound because $u\ge w/3$. Writing $S$
for the sum of these maxima over the entire partition gives
$$
                       S\ge 5n/9-7M-22p .
$$
If (1) failed we would have $S\ge n/2+3b^2/2$. Thus there
are at least $b$ good intervals since each contributes less
than $b$.

Reserve $b$ good intervals. If any good interval has an odd
saving, include it among the reserved ones. Use zero and this
odd saving as a parity seed, and use the other $b-1$ reserved
sets in the [sumset theorem](../sumset/README.md) with $g=2$.
This gives at least $b$ consecutive sums. Otherwise divide
all good savings by two, use the singleton seed and $g=1$,
and obtain at least $b$ successive sums of step two after
rescaling. In that case all the sums are even.

In either case add all remaining sets, using their extremes.
The run extends by each maximum since each jump is at most
$b$ and, in the second case, even. The reserved maximum total
is at most $b^2$, so every even integer in $[b^2,S-b^2]$ is
attained. Joining the paths using the original edges between
successive intervals gives **simple cycles** since the intervals
have disjoint vertex sets. All even lengths in
$[n-S+b^2,n-b^2]$ therefore occur. The upper endpoint is at
least twice the lower by the assumed bound on $S$. As the
lower endpoint is at least four, this forces a simple dyadic
cycle, a contradiction.

The required number of links between intervals is a lower bound.
It is compatible with many permutations of the endpoints if
one only counts the links. Their actual order must enter any
attempt to conclude from (1) alone.
