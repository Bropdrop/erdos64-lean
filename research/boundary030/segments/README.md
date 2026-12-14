# Long circuits after grouping the short ones

Use the ten types of [grouped blocks](../merged/README.md) and
the thirty [D representatives](../higher/README.md). The final
graph of these blocks is simple. Each edge represents a
shared mark and every mark has a partner. Assume all the graph
hypotheses of the [first grouping](../long/README.md). An eligible
circuit either contains U, Q or D, called flexible blocks, or has even
sign sum using alternating colors on the other blocks. Every type
has degree at least five. The [previous argument](../long/README.md#meeting-restrictions)
therefore gives an eligible circuit, the same restrictions on
chords and exterior meetings of a shortest one, and the same
criterion for simplicity in the original graph.

**Theorem (with a finite check).** A shortest eligible circuit $C$
cannot have order $m\ge9$.

## Local calculation

Run `python3 -B research/boundary030/segments/check.py`. It uses
the explicit grouped blocks and the single-block path and cycle
enumerators from [the first grouping](../long/check.py).
The [script](check.py) verifies the local conditions for all of
them, including the exterior tests for the earlier proofs.

1. Any specified spare mark on a signed block can be avoided by
   a path between the scheduled marks of length at most twelve.
   At every block at least three spare marks can each be visited
   with a path of length at most twelve (fifteen for D).
2. For any incoming mark there is a ten-cycle containing it.
   At least four other marks can individually be reached on
   cycles of length 10, 14 or 18 containing the incoming one.
   Also either an 18-cycle is available or at least three exits
   can be reached on ten-cycles.
3. For each ordered pair of marks the local parity
   $x+y+d$ modulo two, for endpoint bits $x,y$ and path length
   $d$, is fixed on signed blocks and takes both values on
   flexible blocks.
4. Given a preceding endpoint, let $l$ be the least cost of a
   path including the incoming join. There is a path of length
   $d'$ **excluding** that join with
   $2l-3\le d'\le l+9$.

With only O,T,B on $C$ the [original proof](../long/README.md#all-larger-orders)
now applies, because the exterior blocks need only property 2.
Otherwise we argue as follows.

## Fixing the start and reserving a segment

In the signed case choose one of R,S,V,W,X on $C$. Protect
against the possible chord at a position $p$ other than this
chosen block. Take one of the two neighbors of $p$ as the
starting position $u$, also different from the chosen block.
Neither neighbor is a chord endpoint when $p$ is one.
In the flexible case take D if present, otherwise U or Q and
one neighbor as $u$. There is no chord and we need no $p$.

At most two exterior neighbors of $u$ can have a second meeting
with $C$. Use property 1 to fix a starting path with a mark
leading to a fresh neighbor, and to fix a protected path when
needed. The cost $h$ of the fixed part, including its internal
join if any, is at most 25 on $q=2$ fixed positions in the
signed case and 12 on $q=1$ in the flexible case without D on $C$. With D on
$C$ use 15 on $q=1$. By property 2
the [detour chain](../long/README.md#successive-detours) through
this neighbor has the same effect as before. Given initial
lengths $L,L+4$ with $4\mid L$, every multiple of four from $L$
to $L+D$ is available, where $D=8m-20\ge52$.

Of the $m-q\ge7$ consecutive free blocks, start at the chosen
block and take the direction with at least three more free
blocks. The next calculation reserves $k=2,3$ or $4$ positions (with D, $k=1,2,3$)
in that order. It includes both joins to the outside. Reversing
the direction of the segment is allowed because the path test
uses all ordered mark pairs.

## Segment certificate

A profile records all triples of endpoint bits and length
$(x,y,d)$ for paths between one ordered pair of marks. Absorb
either incoming join twist into $x$. Forget duplicate triples
and duplicate profiles. The [C++ checker](check.cpp) receives
these data as integers $4d+2x+y$. It extends bit sets of
lengths for both possible starting bits simultaneously, by the
[endpoint recurrence](../long/README.md#segment-calculation).
The last join is evaluated in both orientations. Only lengths
below 128 are retained. This loses no needed witness, since we
only use starts at most 40 and further starts at most 52 above
them, and require their partners four higher. An empty set
fails the test.

For each pair of outside bits and each required residue modulo
four, form the set of $a$ in that residue for which both $a$
and $a+4$ are attained. The required residues are both of the
available parity in the signed case and all four in the flexible
case. In the signed case the total parity is even by balance,
so the residue needed after any choices elsewhere is among
those tested.

For every such set its minimum $a$ must exist and be at most 40.
Take also its largest member $b\le a+52$. For the segment let
$A$ be the maximum of the minima and $B$ the minimum of the
chosen $b$ values. Thus the bounds are uniform even if outside
bits and the required residue both change. Require
$$
 2A-B\le
 \begin{cases}
 23+3(k-2)&\text{signed},\\
 33+3(k-2)&\text{flexible without D},\\
 27+3(k-1)&\text{with D}.
 \end{cases}
$$
Start with the first two profiles. If this test fails, extend
by all possible next profiles. Stop only on success and require
success by four. The signed test starts with R,S,V,W,X and
continues with any signed type. The flexible test starts with
U or Q and continues with any type other than D. With D on
$C$, start at D and try the test immediately. Extend through
all types including D on failure, requiring success by three
positions. This last test starts with 13,742 profiles. In all
three tests a start at a particular type imposes no restrictions
on the exterior of the circuit.

| Test | Pairs | Triples | Quadruples |
|---|---:|---:|---:|
| Signed | 2,768,000 | 138,400 | 0 |
| Flexible without D | 949,584 | 1,144,704 | 138,752 |
| With D | 5,982,160 | 16,800,960 | 0 |

## Reaching a power

Fill the remaining $m-q-k$ free positions greedily, working from
the fixed part toward the reserved segment on either side. Each
position pays its $l$ including its incoming join. Choose the
small reserved value $a$ setting the total $L$ to zero modulo
four, so $L\le h+\sum l+A$. The matching total $L+4$ also
occurs. If $L\le10$ we already have a contradiction.

Next replace each greedy path by its alternative in property 4,
then take the larger reserved value $b$ in the now required
residue. This gives $L'$ and $L'+4$, with
$$
 L'\ge h+\sum (2l-3)+B.
$$
Consequently $2L-L'\le h+3(m-q-k)+2A-B\le3m+36$.
Since $m\ge9$ this is at most $8m-9$. As $2L-L'$ is a multiple
of four we get $2L-L'\le8m-12$.

Let $P$ be the least power of two at least $L$. If $P>L$ then
$L\ge P/2+4$, so $L'\ge P-8m+20=P-D$. Move between the
two assignments one path at a time, resetting the reserved part
to the appropriate minimum after each step. A change increases
the path length by at most ten and the two joins by at most
two, and the reserved minimum increases by at most 40.
Here any join already included in the reserved segment need not
be charged a second time. The final change to $b$ increases
the length by at most 52. Each increase is therefore at most
$D$. At the first total in $[P-D,P]$ the detour chain reaches
$P$ exactly. This contradiction proves the theorem.
