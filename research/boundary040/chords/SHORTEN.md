# Small even changes throughout a near-spanning range

Let $G$ be a simple dyadic-free graph of order $n$. Assume every
nonempty simple graph of minimum degree at least three and order
less than $n$ has a dyadic cycle. In particular, one may take any
subgraph of an ordinary minimum or of a one-deficit minimum,
including a smaller region satisfying the same order bound.
Only the order and dyadic exclusion are required for this use
of minimality. A dyadic cycle is simple of length $2^j$, $j\ge2$.

**Theorem.** There is an absolute $c>0$ such that for all
sufficiently large $n$ the following holds. Let $P$ be any
simple cycle or simple path with $N$ positions, and put
$h=n-N$. Let $e$ be the number of positions of degree below
three in $G$. If $h,e\le n/200$, there is a simple cycle or
respectively a path with the same ends, shorter by a positive
even number at most
$$
                        T(n)=n\exp(-c\sqrt{\log n}).
$$
There is no bound on degrees elsewhere. Neither longestness nor
any connectivity assumption beyond the existence of $P$ is
needed.

Consequently if $G$ has a spanning cycle (respectively spanning
path) and at most $n/200$ vertices of degree below three, there
is a descending sequence of actual cycle lengths (respectively
path lengths with the original ends). Starting at the spanning
length it goes down by at least $n/200$ in total, with only
positive even decrements bounded above by $T(n)$. Apply the
theorem while fewer than $n/200$ positions are missing. The
individual cycles or paths may have different vertex sets.

The result gives a bound on gaps in a prescribed part of the
spectrum. Gaps below the stated bound can still skip a power.
The [placement argument](PLACEMENT.md) uses a disjoint supply
of adjustments for that remaining distance.

## Restricting the order of short switches

Assume the theorem fails for $P$. Open its linear order at any
edge in the cycle case. Call an edge between positions outside
the edges of $P$ a chord. Use consecutive cells of size at
most $\lfloor T(n)/8\rfloor$, filling all but possibly the
last. We refine this partition into $k=O((n/T(n))^2)$ smaller
paths, allowing singletons. There will be no chord internal to
a part. For each pair of different parts $A,B$ the chords
between them will occur in weakly increasing order at $A$ and
weakly decreasing order at $B$, using the original directions.

First the closed intervals of chords inside any one cell
intersect pairwise. The shortening by any such chord is
positive and must be odd. Two disjoint intervals would allow
both choices together with a total within the bound. Thus one
position hits all these intervals if there are any. Isolate
that position as a singleton, splitting the cell into at most
three subcells. From now on use those subcells as cells, so
none contains a chord.

Consider two distinct cells $A$ before $B$. For chords
$xy,x'y'$ with $x<x'$ on $A$ and $y<y'$ on $B$, bypass
$[x,x']$ and $[y,y']$, following the two chords and reversing
the portion $[x',y]$. This loses
$$
                         (x'-x)+(y'-y)-2 .
$$
Equality to zero gives a four-cycle, so the loss is positive
and must be odd. Thus these two chords have different bits
$x+y\bmod2$ and $x'+y'\bmod2$.

For this pair of cells form all such pairs of closed intervals,
one on each cell. Two pairs cannot be disjoint on both sides.

* In the same order on both sides choose one chord of the
  same bit from each pair. This is possible since each pair
  uses both bits. The new switch has a positive even loss.
* In opposite orders use both switches. The switch earlier
  on $A$ reverses a middle portion containing both intervals
  of the other switch. They and their endpoints still occur
  in the required cyclic or linear order after reversing both
  directions and exchanging the sides. Thus the other switch
  still gives one path or cycle and loses the same odd amount.
  Equivalently the switches are nested, with the entire inner
  operation reversed when doing the outer one.

The total loss in either case is at most $T(n)$ by the cell
sizes. Hence the [two-interval piercing bound](../../boundary036/long/HAMILTON.md#an-interval-packing-estimate)
provides at most 16 positions hitting every such pair. Collect
these positions and the one-cell marks over all pairs and
cells. Make the marked vertices singleton parts and split the
cells into the remaining intervals. This gives the claimed
bound on $k$. A violating pair after refinement would have
avoided its marks. Two new parts from the same
cell have no chord between them.

## Using omitted vertices without controlling their degrees

Write $H=V(G)\setminus V(P)$. For each position with no
incident chord and with degree at least three choose one
neighbor in $H$. Call this an assignment. It exists since
the path or cycle uses at most two incident edges. Each
$z\in H$ receives at most two assignments in any one part.
Indeed two positions of the same parity assigned to it have
spacing at least two. Spacing two gives a four-cycle, and
larger spacing gives a positive even shortening by the
two-edge detour through $z$. Declare exceptional the assigned
positions whose chosen vertex receives assignments from at
most two parts. There are at most $4h$ exceptional positions.
Add the $e$ low-degree positions to the exceptions.

We construct a small vertex cover for the chords, adapting the
[ordered-path argument](../../boundary036/long/PARTITION.md#marking-opposite-vertices).
For each pair of parts list the chords between them in their
two weak orders. Consecutive chords have sum of endpoint gaps
either one or at least three, by four-cycle exclusion even if
an end repeats. Two successive gaps of sum one would give
outer sum two, impossible. Mark one endpoint of each first
or last chord. Every other chord borders a gap of sum at
least three. For each such gap take a side with distance
at least two, say $A$. At both bordering chords let $x$ be
the end on $A$, $u$ the end on $B$, and $y$ the next vertex
from $x$ into the gap. There is no chord at $y$ to $B$ since
it would be between consecutive listed chords.

If $y$ is exceptional, mark $x$ instead of $u$, at total
cost at most $2(4h+e)$ across all pairs of parts, since
these are immediate neighbors of exceptional positions.
Otherwise mark $u$. In this case $y$ has a contact with some
third part $C$, in one of two ways.

1. Use any chord at $y$ when available. Its other end is in
   a part $C$ different from $A,B$.
2. Otherwise $y$ is assigned to $z\in H$ receiving assignments
   from at least three parts. Choose one of its assigned
   positions in some $C$ different from $A,B$ and use the
   two-edge route via $z$.

Group the marks of this latter, nonexceptional procedure by
ordered triple $A,B,C$, direction of the step $x,y$, and type
of contact. In type 2 also group by position of $y$ modulo
six, and by parity of the sum of its position and the
position of the chosen end in $C$.

## Why the contacts are ordered

In one group take one responsible step for each distinct
marked $u$. These steps $x_i,y_i$ are disjoint along $A$
and the $u_i$ are strictly ordered on $B$. Indeed at any
given $x$ and in one direction, the responsible edge must
be the last at $x$ before the gap. No $y$ can serve as an
$x$ since there is no chord from it to $B$. Reading along
the common direction now gives the stated orders.

The chosen ends on $C$ move weakly monotonically in type 1.
In type 2 the vertices $z_i$ are distinct. Repetition would
give a two-edge bypass at positive spacing divisible by six,
a forbidden even shortening. The chosen ends in $C$ are distinct as well, since each was
assigned to a single omitted vertex.

In the original directions two type 2 contacts in the same
strict order at $A,C$ allow the same switch as above with
two-edge routes instead of chords. Their endpoints have gap
sum at least four, since the $y$ positions differ by at
least three and the other ends are distinct. The gap sum
is even by the grouping. Equality to four gives an eight-cycle
using the removed segments and the two disjoint routes.
Otherwise the switch gives a positive even shortening at
most $T(n)$. This proves the missing monotonicity in type 2.

We can now apply the
[ordered three-path bound](../../boundary036/long/DENSITY.md).
For clarity choose the contacts at every third $y_i$,
starting with the first. Between successive chosen contacts
the three $x$ positions have ordered connections to $B$,
and the resulting spans there are disjoint between triples.
This is exactly the
[three-path construction](../../boundary036/long/README.md#three-paths).
In type 1 repeated ends on $C$ are allowed as in the
[repeated-end proof](../../boundary036/long/PARTITION.md#allowing-high-degrees-and-repeated-ends).
In type 2 the contact routes have distinct interior vertices
off all three parts. The only change in the density proof is
that the two closing edges cost four in total instead of two.
Thus its interval of even lengths
$[D+2,D+2+j-2s]$ becomes $[D+4,D+4+j-2s]$, with the same
mark distance $D$, index gap $j$ and $s=O(\sqrt n)$ distinct
changes. The shifted-bin proof still applies since the bin
length exceeds four at its threshold. Consequently each
group contributes $O(n\exp(-c_1\sqrt{\log n}))$ distinct
marks for an absolute $c_1>0$.

## The final count

There are $O(k^3)$ groups. Take the chord cover just marked,
all $e$ low-degree positions, and $H$ as a set $S$. Then
$$
     |S|\le 9h+3e+O(k^2+k^3n\exp(-c_1\sqrt{\log n})).
$$
Every position of $P$ belongs to $S$ or has a neighbor in
$S$ by the cover and the off-path assignments. The
[three-position window bound](../../boundary037/hubs/README.md#windows-and-arbitrary-sets-of-vertices)
gives $N-2\le9|S|$. It uses the minimum-order assumption
only for smaller graphs of minimum degree at least three,
available here. In detail, the windows of three positions
avoiding $S$ give four-edge paths between distinct vertices
of $S$. Each of the three start residues has disjoint
windows. Its graph of end pairs is simple by eight-cycle
exclusion and has fewer than $2|S|$ edges when $S\ne\varnothing$,
by peeling vertices of degree at most two. A smaller subgraph
of minimum degree three would have a dyadic cycle, which
expands by the common factor four. Windows meeting $S$
cost at most $3|S|$.

Choose $0<c<c_1/7$. The error is $o(n)$ since
$k=O(\exp(2c\sqrt{\log n}))$. Thus
$N\le81h+27e+o(n)$, impossible for $h,e\le n/200$ and
$N=n-h$. This proves the theorem.
