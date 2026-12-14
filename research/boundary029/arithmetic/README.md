# Arc choices with a prescribed join

This is the length calculation used in the
[detour argument](../long/README.md). It makes no claim that
a detour itself exists.

Take a circular list of $m\ge9$ positions. The joins between
successive positions have widths one or three. At a position
between widths $a,b$ the options have positive integer lengths
$d,e$ with $d+e=10-a-b$. At a join the cost is zero or its
width, and changing either incident option toggles that cost.
Allow either initial convention at each join. The length $L$
is the sum of the chosen arc lengths and the join costs. Assume
it is even. This parity is independent of all choices, since
$d,e$ have the same parity and a switch changes two odd-width
join costs.

Fix a protected position $p$ to an arc of length $s\le5$.
This bound holds if the shorter arc can be used. It also holds
if we must avoid another contact interval disjoint from both
scheduled intervals. The opposite arc then contains at least
one edge of that interval plus at least one step at each end,
so the retained arc has length at most $8-3=5$.

## Result

We can make $8\mid L$ and reach a power of two by adding eight
at most $D=\lceil m/2\rceil-2$ times in each of the following
cases.

* **Two neighboring positions distinct from $p$.** Prescribe
  the cost of their join as zero or one at width one, or three
  at width three. Both complementary assignments giving that
  cost must be allowed. There is no spacing restriction.
* **One position $u\ne p$.** Fix either of its options. This
  works at all spacings except for the qualifications below.
  Write $h$ for $s$ plus its fixed arc length. A position other
  than $p,u$ is free.
  * At $m=15$, take $u$ nonadjacent to $p$. We need $h\ne12$
    or some free position admitting an arc of length at least
    six. Thus two distinct possible starts, both nonadjacent to
    $p$, suffice. If both have $h=12$, each forced arc has
    length seven since $s\le5$. Use one start and leave the
    other free.
  * At $m=16$, odd distance from $p$ always works. At even
    distance it suffices that **any** of these holds:
    $h\ne8$, a width-three join between free positions, a
    free arc option of length at least six, or two consecutive
    free positions each admitting an arc of length at least five.

Only the two exceptional orders need additional hypotheses in
the single-position case. All statements here are sufficient
conditions.

## Finite certificate

Run `python3 research/boundary029/arithmetic/check.py` from
the repository root. The [checker](check.py) uses exact bitsets
as in the [two-position calculation](../../boundary028/incidence/chain.md).
Bit $i$ represents attainable length $i$. It handles orders
9 through 34, including every spacing. The proof for larger
orders uses just its eight-position bound.

### Free segments

Start from a fixed position. Through a string of free positions
keep two sets $P,Q$ of attainable lengths indexed by the last
choice, and the width $a$ of the next join. Initially the sets
are $\{0\},\varnothing$, with either width. For each outgoing
width $b$ and all $1\le d\le(10-a-b)/2$, put $e=10-a-b-d$.
The next sets are
$$
 ((P\cup(Q+a))+d,\ (Q\cup(P+a))+e).
$$
Here $P,Q$ may be interchanged since either join convention
is possible. Closure against the fixed far endpoint gives
$P\cup(Q+a)$ or $Q\cup(P+a)$. These lengths count every
internal and boundary join, and no arc of either fixed endpoint.
For an empty segment this just counts one join. Each closed set
has constant parity by the switch argument.

At equal width, if one state contains another in both components,
we can drop the larger. Every continuation preserves inclusion
for either convention. The checker compares within buckets only,
so it may retain redundant states. Closure again permits dropping
supersets. Thus each realizable closed set contains a nonempty
tested subset of its parity. If both possible far endpoints
will matter, retain both sets in order along with the width
and prune only by simultaneous inclusion at equal width.

The fixed positions leave two segments of $j,n-j$ free positions,
where $n=m-2$ or $m-3$. Interchanging them permits $0\le j\le n/2$.
Trace both from $p$ outwards. Given fixed endpoint choices, all
sums of their lengths are available. Add the fixed contribution
$h$, consisting of the fixed arcs and in the neighboring case
the one prescribed join. The program allows independently chosen
segment widths even if not compatible with the fixed arcs.
For a sum of two sets translated by $h$, skip odd totals. Test
intersection with the set
$$
 \{k\in8\mathbb{Z}: 8\le k\le8m,\quad
     2^{\lceil\log_2 k\rceil}-k\le8D\}.
$$
The upper limit follows by summing $9-a-b$ over the arcs and
charging each join at most once, giving $9m-\sum a\le8m$.
Every actual length is at least $m$.

### One start

Here $2\le h\le12$. The program tests every such $h$. The
only allowed failures of this first test are as follows.

| Order | Free positions on shorter side | Fixed sum |
|---|---|---|
| 15 | 0 | 10 or 12 |
| 15 | 1 through 6 | 12 |
| 16 | 1, 3, 5 or 7 | 8 |

For each nonempty segment, the supplementary test keeps a flag
recording a free arc option of length at least six or an internal
width-three join. A width at entry to a position counts as
internal only after the first position. The checker separates
the states by this flag before pruning. At the indicated
exceptional sums with both segments nonempty, having either
flag suffices. Finally at order 16 with neither flag it forces
options of length at least five at positions $k,k+1$ of one
segment. Either segment may be taken first. Its possible lengths
are $1,3,\ldots,13$, accounting for $0+2+\cdots+12=42$
placements. Every placement passes.

### Neighboring starts

Write $i,j'$ for the widths at the outside ends of the pair,
$w$ for the intervening width and $r$ for its prescribed cost.
The two possible fixed contributions $h,k$ satisfy
$$
 h+k=2s+(10-i-w)+(10-w-j')+2r .
$$
Order them so $h\le k$. Then $3\le h\le14$, since $r\le w$,
$i,j'\ge1$ and $s\le5$. Both assignments together complement
the chosen endpoints of **both** free segments.

First test all contributions from 3 to 14 with the ends fixed.
When a pair of minimal masks fails at $h$, go back to the
ordered two-closure states. Try all states whose first sets
contain the corresponding failed masks. Any actual failure
must be reached this way, even after simultaneous pruning,
since each retained first set contains a minimal mask. Retest
with those first sets. For a failure try every $1\le s\le5$
and $(w,r)=(1,0),(1,1),(3,3)$, compute $k$ by the displayed
identity and retain $k\ge h\ge s+2+r$. These are necessary
conditions by positivity of the arcs. Test the second sets
translated by $k$. Flipping both ends preserves total parity.
No second test fails. There are 29,926 such tests at order nine
and 283 at order sixteen, with none needed at other orders.
The counts include redundant configurations.

## All orders at least 35

Fix the smaller contribution in the neighboring case. Let $q$
be the number of fixed positions, so $q=2$ with $2\le h\le12$
or $q=3$ with $3\le h\le14$. Reserve eight consecutive positions
at one end of the longer free segment. The checker verifies
that each residue of the segment's parity modulo eight is
available on these eight positions and their nine joins at a
length at most 39 and also at a length at least 22. Inclusion
preserves both facts. After any choices elsewhere we can
therefore correct the total to a multiple of eight, since the
total parity is even.

There are $m-q-8$ remaining free positions in two strings.
For a string of $t>0$ positions with boundary widths $a,b$,
take all internal joins empty. Starting from either initial
option gives complementary assignments. The mean of the arc
totals is $5t$ minus the sum of the internal widths and
$(a+b)/2$. Each included boundary join adds half its width
on average. For the string beside the reserved block one
boundary join is already counted in that block, so the mean
is at most $4t+1/2$ and the smaller integer cost is at most
$4t$. The other string costs at most $4t+1$, or at most three
for its single join if empty. Alternatively take all internal
joins full. The arc and join means then sum to $5t$ with both
boundary joins counted, or at least $5t-3/2$ with one omitted.
Taking the larger integer gives at least $5t-1$ in the latter
case. The empty string contributes at least zero.

After correcting residues we thus obtain lengths satisfying
$$
 L_s\le h+4(m-q-8)+3+39\le4m+14,\qquad
 L_\ell\ge h+5(m-q-8)-1+22\ge5m-31.
$$
Let $P$ be the least power of two at least $L_s$. If the
budget fails, $P-L_s\ge8D+8\ge4m-8$. Since $P<2L_s$ and
both $P/2,L_s$ are multiples of eight in this case,
$$
 4m-8<P/2\le L_s-8\le4m+6 .
$$
Consequently $P/2\ge256$ and $m\ge63$. If $L_\ell\le P$,
the gap is at most $3m+43\le4m-16\le8D$. Otherwise change
the choices outside the reserved block one at a time from
the first assignment to the second, resetting the block after
each step and once more at the end if needed. Each single
switch changes the length by at most eight, since its arcs
differ by at most $8-a-b$ and its two joins cost at most
$a+b$. Consecutive corrected lengths differ by at most
$9\cdot8$. Just before reaching or crossing $P$ the gap is
therefore within budget. This proves the result.
