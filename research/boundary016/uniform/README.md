# Uniform cycle factors and a bounded window of signed sums

**Theorem.** Suppose $G$ is nonempty, finite and simple, has
$\sum_v(3-\deg v)_+\le1$, girth at least $k$ and a spanning
factor of $k$-cycles. Then $G$ has a simple cycle of length a
power of two at least four in each of the following cases.

* $k=11$, by the separate [pivot proof](ELEVEN.md).
* $k$ odd and $k\ge1221$.
* $k$ even and $k\ge2464$.

There is no maximum degree requirement. For the last two cases
the proof below works on **any** nonempty finite collection of
disjoint $k$-cycles with links between different cycles. Assume
one starting cycle has at least one link and every corner of
every other cycle has a link. It is enough that each pair of
links between the same two cycles has circular separation
at least $k-2-\lfloor k/2\rfloor$ on **each** cycle. Extra edges
may be ignored.

Indeed girth $k$ excludes chords of these cycles. Two parallel
links with shorter contact distances $a,b$ give a simple cycle
of length $a+b+2$ even if one distance is zero. Thus both
distances are at least $k-2-\lfloor k/2\rfloor$. Take the starting
block to contain the possible degree-two vertex. We use the
term block for a chosen cycle throughout.

The argument gives explicit smaller thresholds for uniform blocks
than the [mixed length argument](../../boundary010/heptagon/SCATTERED.md).
It keeps the running subset sums inside one fixed window by changing
which of two arcs is the baseline. The proof for $k\ge11200$ uses
only inequalities. A short integer recurrence is checked for the
remaining values in the stated ranges.

## 1. The parameters

Define a scale $g$ and window size $h$ by
$$
 (g,h)=\begin{cases}
 (1,k-1)& k\text{ odd},\\
 (2,k/2)& k\text{ even}.
 \end{cases}
$$
Put $w=g(h-1)=k-2$. We specify positive integers $R,J$ below.
Use
$$
 B=\begin{cases}R&k\text{ odd},\\2R+1&k\text{ even},\end{cases}
 \quad T=\begin{cases}4(B-1)&k\text{ odd},\\2(B-1)&k\text{ even},\end{cases}
 \qquad D=\lceil B/2\rceil.
$$
We need $2T<h$ and $2D<k-2-\lfloor k/2\rfloor$.

There will be groups of $J$ growth turns followed by $H=R-2J+1$
short turns, repeated periodically. We use the following bounds
with $C=1+3\lfloor k/2\rfloor-k$ and $A=k-1-3D$.
$$
 \begin{split}
 H\ge J,\quad 4J\le k-2,\quad A\ge C,\qquad HA-JC\ge C,\\
 2HA+3w-J(k+2)-2(J+2)C\ge0.                            \tag{1}
 \end{split}
$$

## 2. Filling a window with many choices at each step

At a turn through a block use either arc between contacts at
distance $d>0$. With the outgoing link the weights are $1+d$
and $k+1-d$. We only prescribe $d<k/2$. The increments in units
of $g$ are $a=(k-2d)/g$. For even $k$ they include every integer
from 1 through $h-1$. For odd $k$ they include every **odd**
integer in that range. Each such increment corresponds to two
possible departure corners.

At the start of a growth group let $S=\{0\}$ in the window
$W=\{0,\ldots,h-1\}$. Maintain that all values $b+gS$ are
attained by the turns of this group so far, with a common baseline
$b$ initially zero. For every possible increment $a$ consider
both signs. For sign $+$ replace $S$ by
$$
                   (S\cup(S+a))\cap W
$$
and increase $b$ by $1+d$. For sign $-$ make the same update
using $-a$ and increase $b$ by $k+1-d$. The latter uses the
longer arc as the baseline, so both updates preserve the claim.

Write $s=|S|$ and $z=\min(s,h-s)$. When $s<h$ allow every
distance for which at least one sign adds at least
$$
              q(s)=\left\lceil\frac{z(h-z-T)}{2h-T}\right\rceil
                                                               \tag{2}
$$
new positions, recording a suitable sign. This is positive. If
$s=h$ allow all indicated distances and keep $S$ full.

**At least $B$ distances are allowed.** Sum the numbers of new
positions over all signed increments. For even $k$ every ordered
pair from $S$ to its complement is counted once, giving $s(h-s)$.
For odd $k$ count only opposite parities. Since $h$ is even, if
$e,o$ count the two parities in $S$, the sum is
$hs/2-2eo\ge s(h-s)/2$. Multiply the odd-case sum and number
of signs by two, so in either case we have at most $2h$ terms
and sum at least $z(h-z)$. Every term is at most $z$. If fewer
than $B$ distances worked, at most $T$ terms could reach $q(s)$.
The sum would be strictly below
$Tz+(2h-T)z(h-z-T)/(2h-T)=z(h-z)$, impossible.
At a full window the number of available distances is also at
least $B$ by $2T<h$ and the listed ranges.

Start the integer recurrence at $s=1$ and replace $s$ by
$s+q(s)$ until $h$ is reached. This lower-bounds the size after
each turn, stopping at $h$. Indeed the real function inside the
ceiling in (2), added to $s$, is increasing on both halves of
$[0,h]$ by differentiation and $2T<h$. Taking ceilings preserves
monotonicity at integers. The choice of $J$ will guarantee completion
in at most $J$ steps.

## 3. Any long run can hit a power of two, subject to parity

Consider a ring of distinct blocks containing a consecutive run
of at least $R$ prescribed turns and at most three other turns.
On a short turn use any distance from 1 through $D$. A traversal
may also reverse a run built in the forward direction, since the
two weights at each turn then stay the same. We claim the attainable
lengths contain a progression with step $g$, first term $L$ and
last term $U$ satisfying $U\ge2L$.

The period is $P=H+J$, with $R=P+J-1$, so the run contains a
complete growth group. Every complete group provides a progression
of span $w$ by section 2. Complementing all its arc choices reflects
the progression around $J(k+2)/2$. Use the one with smaller initial
term. Its contribution to $U-2L$ is at least
$$
                     F=(3w-J(k+2))/2.
$$
Several such progressions can be summed. Once at least one has
been used, every remaining turn can be added independently without
a gap in the progression. Each increment is divisible by $g$ and
at most $w$. For coincident contacts the only weight is 1.
A short turn contributes at least $A$ to $U-2L$. An arbitrary
turn, even if coincident, contributes at least $-C$.

Here is the count including endpoint effects. For a run of length
$pP+u$ with $p\ge1$ and $0\le u<P$, there are at most
$pJ+\min(u,J)$ growth turns. Count one full group at value $F$,
each other growth turn at $-C$, and the extra three turns at
$-3C$ in total. At $p=1,u=J-1$ the resulting bound is
$$
                   F+HA-(J+2)C\ge0
$$
by (1). Changing the remainder to any other $u$ loses at most
$C$, and adding any full period gains at least $HA-JC\ge C$.
Thus $p\ge2$ works. For $p=1$ we have $u\ge J-1$, and
$u\ge J+1$ works since $A\ge C$.

It remains to check $p=1,u=J$. If fewer than $2J$ growth turns
occur, the first bound still works. Otherwise the run consists
of two full growth groups separated by $H$ short turns.
Indeed its length is $2J+H$, and meeting three growth groups
would require two full intervening runs of $H\ge J$ short turns,
leaving fewer than $2J$ growth turns. Use the second progression
also. It improves the bound by $F+JC\ge C$, since
$F+JC\ge3(w-J)/2$, $4J\le w$ and $C\le k/2+1$.
This proves the claim.

The progression comes from genuine simple cycles. Each visited
block contributes a single simple arc or one common vertex, and
different blocks have disjoint vertex sets. Its first term is at
least four by the run length. Thus if $g=1$, or $g=2$ and the
lengths are even, the first power of two at least $L$ is attained.

## 4. Closing the run

Choose a longest path of distinct blocks from the starting block
using the stated periodic rule at internal turns and no restriction
on the initial link. Growth groups proceed in the order the path
is built. The next permitted distances only depend on choices
already made. Apply the rule for a proposed next step at the last
block. At a growth turn at least $2B$ corners are available.
At most two links can lead to any single target since three
contacts pairwise separated by at least $k-2-\lfloor k/2\rfloor$
do not fit. At a short turn all $2D$ available corners lead to
different targets, since each pair is separated by at most $2D$.
Thus either way the targets include at least $B$ distinct earlier
blocks by maximality.

For odd $k$ take a return at least $R$ steps back along the path.
Its ring has at least $R$ prescribed turns, including the last
departure, and one arbitrary turn. For even $k$ there are at least
$2R+1$ distinct return distances. Choose the $R$-th smallest and
the largest. Each is at least $R$, and their gap is at least $R+1$.
If either ring is even we are done. Otherwise compare them using
the two return links, the earlier segment between the targets and
one turn at the last block. The resulting ring has at least $R$
prescribed turns and at most three others. It is even, since
on every even block the parity of an arc is the difference of the
alternating colors of its ends. Thus the return-ring parities add
modulo two, with the common links canceling. Section 3 finishes
the proof.

## 5. Verifying the numerical hypotheses

For $k\ge11200$ put $r=\lceil\log_2 k\rceil$, $J=7r+2$ and
$R=4J$. Then $k\ge112J$. This holds at 11200 for $r=14$,
and at the first integer of each subsequent dyadic range by
induction, as the lower endpoints double up to rounding. We have
$T/h\le2/7$, $D\le k/16$ and $H=2J+1$. These bounds imply the
two initial conditions and (1) by substitution using
$A\ge13k/16-1$ and $C\le k/2+1$.

Equation (2) adds at least $z/8$ each step and at least $z/4$
when $z\le h/4$. In the initial quarter at most $4(r-2)$
steps suffice since $(5/4)^4>2$. The middle two quarters use
at most six steps each since $(9/8)^6>2$ and $(7/8)^6<1/2$.
In the last quarter $3(r-2)$ steps suffice since $(3/4)^3<1/2$
and an integer deficiency below one vanishes. The total is
at most $7r-2\le J$.

Below 11200 take $R=126$ and $J$ equal to the actual step count
of (2). Run the [integer check](window.py) from the repository root.

    python3 research/boundary016/uniform/window.py

It checks all 4,990 odd sizes from 1221 and all 4,368 even sizes
from 2464 up to but excluding 11200. The largest $J$ in each
range is 40. The minima of the last left side in (1) are 411
and 882 respectively. These are only integer parameter checks,
independent of any finite graph census.
