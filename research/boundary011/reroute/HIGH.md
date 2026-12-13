# A hexagon factor at girth six, with no bound on degree

**Theorem.** Let a nonempty finite simple graph have girth at least
six, total degree deficit $\sum_v(3-\deg v)_+\le1$, and a spanning
family of vertex-disjoint hexagons. It contains a simple cycle of
length $2^k$ for some $k\ge2$.

This argument does not assume bipartiteness, connectedness or
minimality. We extend the [paired schedule](SWAPS.md) by allowing
different links to share a corner. The [odd final index](ODD.md)
and the [even final index](SWAPS.md#an-even-last-index) use the
same structure as before. We detail every change and the extra
calculation needed when two final blocks coincide.

## Link conditions and choices

It suffices to have a finite nonempty collection of disjoint hexagons
with a specified family of edges between different hexagons such that

* every corner has a link, except on one designated starting block
  where a single link suffices,
* at most two links join any two blocks, and any pair has contact
  distances $A,C$ or $B,C$ in either order, where $A,B,C$ mean
  distances one, two and three.

Different links incident at the same corner necessarily have
different far blocks by the second condition. For the graph in the
theorem take all links. Girth excludes chords, and two links between
the same blocks cannot share a corner since the shorter arc at the
other block and the two links would give length at most five.
The [remaining two-link tests](SWAPS.md) apply unchanged in the
absence of a dyadic cycle. Use the block containing the possible
degree-two vertex as start, or any block if there is none.

Suppose there is no dyadic cycle. As in the paired proof use
ordinary turns $B,A$ at positive odd and even indices, allowing the
substitution $A,B$ on a complete pair of turns. Recall this
substitution in blocks $Y,Z$. Instead of taking the ordinary link
$Y_0Z_0$ after a $B$ turn at $Y$, use the parallel link $Y_3Z_5$
and depart from $Z_3$. The new turn at $Y$ is $A$, the new one
at $Z$ is $B$. These choices matter for the following conventions.

* Take a longest path of distinct blocks from the designated block
  satisfying this rule, requiring an unpaired final internal turn to
  be the ordinary $B$. At an odd endpoint choose one link at each
  of the two $B$ exits.
* At an even block with ordinary arrival $Z_0$, if neither near
  corner links back to $Y$, choose one link at each ordinary $A$
  exit. Otherwise arrange labels for the substitution just given.
  Use $Z_1$ with ordinary arrival and $Z_3$ with changed arrival.
  Neither departure can go to $Y$ since both links to $Y$ are
  accounted for.
* When comparing a departure already used by a path with an
  alternative, keep that departure. In particular, when a path
  uses an ordinary $A$ exit at $Z_1$, it is the **other** exit
  $Z_5$ that we test for leading back to $Y$. A further link from
  $Z_1$ to $Y$ would be irrelevant. If the path uses the changed
  departure at $Z_3$, compare it with $Z_1$ under ordinary arrival.
  In each case the two departure contacts are distance two apart.

The parity calculation in [SWAPS](SWAPS.md#the-paired-schedule)
permits replacing one link of a parallel $A,C$ pair by the other.
Both links have the same parity contribution. The combined ring
of two odd returns therefore still has even parity. A coincidence
at an uncontrolled turn uses just one vertex and its two links.
This gives weight $1$, preserves the contact color calculation
and cannot repeat a vertex elsewhere in the lift.

## Adjusted length checks

Use [high.py](high.py) from the repository root.
~~~sh
python3 research/boundary011/reroute/high.py
~~~
The four contact distances $0,1,2,3$ have weights
$\{1\},\{2,6\},\{3,5\},\{4\}$. The checker allows all four
distances at every unrestricted position. In particular it does
**not** discard any possibility with $b-a=2$ for the numbers of
scheduled $B,A$ turns. We still have $|a-b|\le2$.

For at least two scheduled turns and one unrestricted closing turn,
the only possible even failures remain $AA$ closing with $A$ and
$BB$ closing with $C$. The first is excluded as before for a
return ending in a complete pair or an ordinary odd-indexed $B$.
The second would have the last three blocks $Y,Z,T$, with a
changed pair at $Y,Z$ and a return from $T$ to $Y_0$, opposite
$Y_3$. Replace $Y_3Z_5$ by $Y_0Z_0$ on the ring. There is now
a coincidence at $Y$, a turn $C$ at $Z$ from $0$ to $3$, and
the same $B$ at $T$. This gives $1+4+3=8$. Hence the stated
returns are odd. An immediate $B$ return is odd as before.

As in [SWAPS](SWAPS.md#length-calculation), take a gap $g$ between
return targets, using $g-1$ scheduled interior turns and two
uncontrolled turns, or a single uncontrolled turn for $g=0$.
For each multiset of additional turns and each set of extra
weights, only the following gaps can fail for an even ring.

| Other turns | Extra weights | Possible gaps |
|---|---|---|
| $B$ | $0$ | $1,4,10$ |
| $BA$ | $0$ | $3,9$ |
| $BB$ | $0$ | $0,3,9$ |
| $BAA$ | $0$ | $2$ |
| $BBB$ | $0$ | $2,3,8$ |
| $B$ | $4$ | $0,1,2,3,4,9,21$ |
| $B$ | $4,6$ | $2,3,9$ |

The first row requires both target turns to be in $\{B,C\}$,
one of each for gap one. In the row with extra four, gap one or
four requires one coincident turn and one $C$ turn, and gap two
requires two $C$ turns.

The checker forms all possible sums directly for each count vector
up to the same cutoff 40. This includes the two detour tests in
[ODD](ODD.md). Beyond this cutoff the same estimate
$2a-b\ge17$ works, since weight one contributes only $-1$ to
$U-2L$ and in the last row one may use just the fixed four.
There is a turn $B$, so the sums cover the whole interval in
steps of two. This checks the table for unbounded sizes.

## Comparing returns at the same endpoint

Two ordinary or changed exits chosen at the endpoint do not both
lead to the predecessor. An even-indexed endpoint avoids that block
by construction, and an odd-indexed endpoint has at most one more
link to its predecessor. The exits cannot lead to any other common
target. Indeed parity of their odd returns would give an even
distance between contacts there, impossible for a parallel pair
with distance two at the departing block. Thus the two indices
differ by $1,4$ or $10$ by the first row of the table.

## An immediate return at an odd endpoint

Follow [ODD](ODD.md#if-any-longest-path-ends-with-an-immediate-return).
Write $p=t-1$ and $Y=v_{p-1}$. If $v_t$ has an immediate exit
to $v_p$, the last pair cannot be changed. Indeed with the changed
departure $3$ at $v_p$ the immediate return there is opposite
at $0$. In the ring combining the two exits, the turn at $v_p$
is from the arrival $5$ to $0$, a turn $A$. This contradicts the
first row's requirement that the two target turns be $B$ or $C$.

The pair is therefore ordinary, with arrival, departure and return
at $v_p$ numbered $0,1,4$. The other return from $v_t$ to $v_s$
still has $p-s=1$ or $4$ with contact opposite the forward one
at $v_s$. Indeed the [same counts](ODD.md) exclude gap ten, and
coincidence is excluded by the first row.

Test the other ordinary exit $5$ at $v_p$. If it links to $Y$,
change to this link in the ring combining the two exits from $v_t$.
For $s=p-1$ the new contact at $Y$ coincides with the return
contact there. The other turns are $A$ at $v_p$ and $B$ at $v_t$,
giving $1+2+5=8$. For $s=p-4$ the same change gives the length
sixteen in [ODD](ODD.md).

If $5$ does not link to $Y$, follow its link and use the two
disjoint edges $0,1$ and $4,5$ of $v_p$ with the detour through
$v_t$. These passages still have four distinct contacts.
The detour table with coincident closures allowed is identical
to that in [ODD](ODD.md), as verified by the checker. In the
notation there the direct case $f=0$ allows $(i,d)=(4,2),(10,3)$.
For $f=1$ the only possible $i$ are $3,9$. Consequently the
remaining [immediate-return contradictions](ODD.md#if-any-longest-path-ends-with-an-immediate-return)
use unchanged gaps and turns.

## Alternative departures at the preceding block

It remains to compare last steps for an even final index, or for
an odd final index when no longest path has an immediate exit.
We apply the [even](SWAPS.md#an-even-last-index) and
[odd](ODD.md#if-no-longest-path-ends-with-an-immediate-return)
arguments with the revised table.

If the alternative departure leads to an earlier block, combining
its return with either of the two endpoint returns has fixed
turns $BA$ or $BB$. All allowed gaps are multiples of three,
contrary to the gap between the endpoint's targets. If the
alternative leads to a different final block, all four cross gaps
between the two target pairs lie in $\{2,3,8\}$ by rows $BAA$
and $BBB$. This too is impossible. The checker translates one
pair to $(0,g)$ for $g\in\{1,4,10\}$, and tries each other
target at each allowed signed distance from a specified member
of this pair. It checks the remaining cross distances and the
second within-pair gap. No placement survives.

## Two arrivals at the same last block

The remaining case has two opposite arrivals at the final block,
since the preceding departures were at distance two. Both links
to the predecessor are accounted for. All four exits from the
two arrivals lead to earlier blocks strictly before the predecessor.

For any cross pair of exits, connect their two contacts to the
two arrivals by disjoint single edges, pairing them in either
order as necessary. This contributes four vertices as in
[PARALLEL](PARALLEL.md#ordinary-returns), and the predecessor
uses turn $B$. In addition, each exit has **one opposite exit**
in the other pair. For these matched cross pairs one may use
two disjoint two-edge arcs instead, with six vertices in total.
Indeed for arrivals $0,3$ the opposite exits are either $1,4$
or $2,5$. The joins of length two are $0,5,4$ and $3,2,1$
in the first case, or $0,1,2$ and $3,4,5$ in the second.
In both pairings there is one cycle, since the two passages are
connected through the predecessor. Both lengths have even parity.

By the two last rows, all four cross gaps lie in
$\{0,1,2,3,4,9,21\}$ and the matched ones lie in $\{2,3,9\}$.
The checker uses the same signed-distance enumeration, aligning
the two matched pairs. Translating the minimum target index to
zero gives only the layouts below. At each target let $F$ be the
distance from the return contact to the forward contact, and $R$
the distance to the backward contact when needed. In a comparison
of two indices, it is $F$ at the earlier one and $R$ at the later
one that enter the ring. In particular $F,R$ cannot both be three
at one index, since the path uses distinct contacts there.

* **Pairs $0,1$ and $2,3$.** The matched pairs must be $0,2$
  and $1,3$. The gap-two rule forces $F=3$ at $1$ and $R=3$
  at $2$. This is impossible for the gap-one cross comparison
  between $1$ and $2$.
* **Pairs $0,1$ and $3,4$.** The within-pair comparisons give
  $F\ne0$ at $0$ and $R\ne0$ at $4$. The cross gap four
  requires one of these distances to vanish.
* **Pairs $0,4$ and $1,2$.** Both cross gaps from $2$ to
  $0,4$ have size two, forcing $R=F=3$ at $2$.
* **Pairs $0,4$ and $2,3$.** Again the two comparisons with
  $2$ force $R=F=3$ there.

This rules out the last case and proves the theorem.

## One exceptional vertex, an edge or a star

**Corollary.** Let a finite simple graph of girth at least six
contain at least one hexagon, with a family of vertex-disjoint
hexagons covering all vertices except one vertex or two adjacent
vertices. If all vertices on the hexagons have degree at least
three, the graph has a simple dyadic cycle.

More generally the remainder can be a star of any order provided
its center has a link to a hexagon. We may also discard vertices
outside the chosen blocks if every hexagon corner still has a link
to another block, possibly the star. A singleton counts as a star,
and either end of a single edge may be designated the center.
If there are no links at all from the exceptional vertex or edge,
apply the theorem to the hexagons alone. All their corners still
have links by chordlessness and the degree bound.

Take the star as the initial block and require the first link to
leave its center. All scheduled turns are still on hexagons.
A path change at positive indices never changes the first link.
For two links between a hexagon and the star, shared endpoints
are impossible by girth. A distance of one or two within the
star requires distance three on the hexagon. Indeed shorter
distances violate girth, except two against two, giving an
eight-cycle by the longer arc on the hexagon. Thus such pairs
satisfy the same link restrictions. The star and all its paths
have the usual alternating coloring, so parity cancellation
continues to apply.

A return to the star uses weight $w=1$ or $2$ according as it
returns to the center or a leaf. Every scheduled segment starting
immediately after the star has $|a-b|\le1$, since it starts at
index one. These facts give three short arithmetic checks.

1. A return to the star with at least two prescribed turns cannot
   have even length. An immediate $B$ return to it would violate
   girth.
2. Combining a return to the star with a return to a different
   target always gives a dyadic length when the fixed turns are
   $B$, $BA$ or $BB$. Indeed we have the weight $w$, the
   intervening prescribed segment, one unrestricted target turn,
   and those fixed turns. The ring is even. Two returns from
   the same endpoint both to the star are also impossible. The
   two exit contacts have distance two, forbidden for links to
   the star. Thus neither of the paired returns from any longest
   path can have the star as its target. A direct alternative
   departure to the star from the preceding block is ruled out
   by the same check for $BA$ or $BB$.
3. In the [immediate-return detour](ODD.md#if-any-longest-path-ends-with-an-immediate-return),
   if the alternative departure at $5$ returns directly to the
   star, $i=p$ is even. The even detour has fixed contribution
   $4+w$ with $i/2-1$ turns $A$ and $i/2+1$ turns $B$.
   It too gives a dyadic length.

The function `star` in [high.py](high.py) checks items 1 and 2
through 40 intervening scheduled turns and item 3 through $i=40$.
The same $U-2L$ estimate as above works beyond these bounds.
In particular a fixed weight two contributes $-2$, so even with
the four extra vertices the losses remain within the estimate.
Every remaining comparison in the proof uses only hexagons.
This proves the corollary.
