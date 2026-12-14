# Filling one parity class on blocks of mixed lengths

Let $a$ be a positive integer. Take a finite nonempty collection of
vertex-disjoint simple cycles of lengths in $[a,2a]$, called blocks.
A link is a simple path between distinct blocks with length between
1 and $\lfloor a/32\rfloor$. The link lengths need not be equal.
Link interiors are disjoint from all blocks and from one another.
Shared endpoints are allowed.

Distinguish a starting block with at least one link. On each other
block require that at most $e$ vertices have no link, and that at
most $m$ vertices have links to any one particular other block.
We count **vertices** here. The blocks need not span the graph.

**Theorem.** There is a simple cycle of power-of-two length at
least four in any of these ranges.

| Minimum scale | Pair bound $m$ | Missing contacts per nonstarting block |
|---|---:|---:|
| $a\ge4887$ | 1 | 0 |
| $a\ge12626$ | 2 | $\le\lfloor a/32\rfloor$ |
| $a\ge59000$ | 8 | $\le\lfloor a/32\rfloor$ |
| $a\ge50000$ | any positive integer | $e\le 2\lfloor a/14\rfloor-m(140\lceil\log_2 a\rceil+179)$ |

In particular the last line allows $\lfloor a/8\rfloor$ missing
contacts per block for each fixed $m$ at sufficiently large $a$.
The first three ranges use a finite integer check. The last line is
analytic. **At girth at least $a$ the pair bound 8 is automatic**
(see section 6).

The [uniform rule](../../boundary016/uniform/README.md) controls
one parity of block lengths at a time. Here a single running set
handles arbitrary changes of parity within a group, including
groups containing just one odd block. This gives explicit smaller
scales for mixed blocks than the
[earlier mixed argument](../../boundary010/heptagon/SCATTERED.md).
It does not require the links to have dyadic lengths.

## 1. Parameters of the path rule

For positive integers $R,D$ and a missing-contact bound $e$, require
$$
  2D-e\ge (2R+1)m,\quad D\le\lfloor a/8\rfloor-5,\quad
  h=\lfloor(a-1)/2\rfloor,\quad T=2(D-1),\quad 2T<h.
$$
For $0<s<h$ write $z=\min(s,h-s)$ and set
$$
                 q(s)=\left\lceil\frac{z(h-z-T)}{2h-T}\right\rceil .
$$
Take any $j$ at least the number of iterations to reach $h$ from
1 by $s\gets s+q(s)$. This recurrence increases strictly and
does not overshoot. Also $s+q(s)$ is nondecreasing. Before rounding,
on each half of the interval the derivative of the expression
added to $s$ is greater than $-1$, and the two halves agree at
the midpoint.

Put
$$
 J=2j+1,\quad H=R-2J-12,\quad
 C=a+\lfloor a/32\rfloor,\quad A=a-3D-\lfloor a/32\rfloor.
$$
Our final parameter requirements are
$$
           H\ge26,\qquad 2A\ge C,\qquad
           HA\ge(2J+15)C+6a.                                  \tag{1}
$$

On a block of length $k$, each positive distance $d<k/2$ from
the arrival allows two departure corners. Each such turn gives
two choices of arc length, $d$ and $k-d$, with increment
$k-2d$. We will offer at least $D$ distances per turn.

## 2. A single group with both parities

A group of $J$ growth turns uses the window
$W=\{0,1,\ldots,2h-1\}$. Set $S=\{0\}$. Maintain a baseline
$b$ such that $b+S$ consists of attainable sums of arc lengths
for the processed turns, initially $b=0$. For an increment
$u=k-2d$ in $[1,2h-1]$ one can update
$$
                  S\gets(S\cup(S\pm u))\cap W .
$$
With the plus sign increase $b$ by $d$, with the minus sign by
$k-d$. Both updates are valid and never discard any old offsets.
Every integer $u$ in the indicated range of the same parity as
$k$ is available as a distance since $2h-1\le k-2$.

Set aside the first odd block in this group, if present. At this
one turn offer all distances from 1 to $D$, leaving the turn out
of the running sums. It will be available after the group for
a change of parity. At the other turns stop processing when a
whole parity class of $W$ has been reached, and again offer
distances 1 through $D$ at any leftover turns.

When not yet finished, let the source class be the more occupied
parity in $S$ (break ties arbitrarily). It has size $x\ge1$.
On an even block let the target be this same class. On an odd
block let the target be the other class. Write $s$ for the target
size, so $s\le x$. We can offer at least $D$ increments, each
with a choice of sign increasing the target by at least $q(s)$
if $s>0$, and by at least one otherwise.

Indeed sum the numbers of new target positions reached from the
source over all admissible signed shifts. This counts exactly
$x(h-s)$ ordered pairs, since each difference has the required
parity. There are at most $2h$ shifts. No one shift contributes
more than $v=\min(x,h-s)$. With
$$
                    Q=\left\lceil\frac{x(h-s)-Tv}{2h-T}\right\rceil
$$
there must be at least $D$ distinct magnitudes allowing gain $Q$.
Otherwise at most $T$ signed shifts reach that many, giving
total strictly less than $Tv+(2h-T)(x(h-s)-Tv)/(2h-T)$.
The numerator is positive since $\max(x,h-s)\ge h/2>T$.
For $s>0$ it is at least $s(h-s)-T\min(s,h-s)$.
To see this, if $h-s<T$ the minimum $v$ is fixed at $h-s$
throughout $x\ge s$. Otherwise the numerator is nondecreasing
in $x$. Thus $Q\ge q(s)$ as claimed. The offer concerns distances
and does not prescribe which of the two arcs will eventually be
used.

The initially occupied parity can be targeted at most $j-1$
times without finishing. The initially empty one can be targeted
at most $j$ times without finishing, allowing a first step to
occupy it. This counts the two fixed classes even though the role
of source may switch repeatedly. At least $2j$ steps are available
after setting one aside. Thus a complete group always provides
an arithmetic progression of step two and span $w=2h-2\ge a-4$.
It uses just the processed turns.

## 3. A long run

Use a period of $P=J+H+12$ turns. First use $J$ growth turns,
resetting the window at each new group. Follow them by twelve
repetitions of two short turns and a bridge turn, then $H-24$
short turns. A short turn permits distances 1 through $D$. A
bridge turn permits every distance with increment in
$$
        [\lceil a/4\rceil+2,\ \lfloor a/2\rfloor-4].
$$
This includes at least $\lfloor a/8\rfloor-5$ increments of
either parity, hence at least $D$ distances.

Consider a ring of distinct blocks with one consecutive run of
at least $R=P+J$ prescribed turns and at most three additional
turns. A run taken backwards has the same arc choices.
There is a complete growth group, and at least twelve bridge
turns. Keep its progression and select twelve bridges.
If all twelve have even increments, add the bridges to the
progression to reach span at least $4a$. If one is odd, adjoin
it first. A step-two progression from $L$ to $U$ and its odd
translate by $u$ together contain every integer in
$[L+u,U]$ when $u\le U-L$. Here the resulting width is at least
$a/2$, enough to add every other bridge without gaps. After
these twelve turns the width is at least
$w+12(\lceil a/4\rceil+2)-2(\lfloor a/2\rfloor-4)>2a$.

All other increments are at most $2a$. If there is still a
step-two progression and some remaining odd increment, add
that one next and use the same translation argument. This
leaves width at least $2a$. Now all other increments extend
the progression without a gap, with step two only if there
was never an odd increment outside the processed group. In
that case every prescribed block is even, since any odd block
in the group would have caused one to be set aside. An extra
turn with coincident contacts contributes zero arc length and
has no alternative.

### Checking the ratio of lengths

Include each link length once, assigning it to its departure
block. Let $L,U$ be the lower and upper lengths of the progression.
For the processed turns in the chosen growth group one can reflect
the entire progression by complementing each arc. Keep the one
with lower initial term. For $b$ such turns its lower term in
arc lengths is at most $(\sum k-w)/2$ on those blocks. Consequently
its contribution to $U-2L$ including the links is at least $-bC$.
Any other individual turn with both options contributes at least
$-C$, since $k-3d\ge-k/2$ and links cost at most
$\lfloor a/32\rfloor$. The same bound applies at coincident
contacts. Every short turn contributes at least $A$. The one
possible passage from step two to step one loses at most $3u$
relative to counting both endpoints normally, since the lower
endpoint increases by $u$ and the upper endpoint decreases by
$u$ from that nominal calculation. This costs at most $6a$.

Each full period therefore contributes at least
$HA-(J+12)C$. A remainder shorter than one period costs at
most $JC$. Indeed there are at most $J$ growth turns. A remainder
meeting a growth turn has at least two short turns for each bridge
it contains, by the separation of bridges from each other and
from growth turns on either side. A remainder without a growth
turn can have one unpaired bridge. Apply $2A\ge C$.
Thus (1), allowing three further turns, gives $U\ge2L$.
The first term is at least four. All these lengths give actual
simple cycles by concatenating the chosen arcs and links. The
blocks on the ring are distinct and the link interiors avoid
them and each other. A coincident contact is visited just once.

Consequently either the ring gives a dyadic cycle or all the
prescribed blocks in the run are even and all its lengths are
odd. In the latter case the processed blocks, being even, have
no hidden changes of parity.

## 4. Returning from a longest path

Take a longest path of distinct blocks from the start, choosing
a first link freely and applying the period to internal turns.
The rule depends only on the prefix, including the running set.
Offer the next prescribed turn at the last block. It has at least
$2D-e$ available corners, giving at least $2R+1$ distinct targets.
They all lie earlier on the path. Take returns at the $R$-th
smallest and the largest of these distinct distances back. Both
suffixes have at least $R$ prescribed turns including the last
departure, with one arbitrary turn at the target. Their gap
is at least $R+1$.

In a failure both rings must be odd, and all prescribed blocks
in the longer suffix are even. Take the ring using the two
returns and the segment between their targets. Its parity is
the sum of the two suffix parities. Shared links cancel, the
far target has the same turn, and at the nearer target and the
last block arc parity is the difference of the alternating colors
of the contacts since these blocks are even. Thus this ring is
even. It has at least $R$ prescribed interior turns and three
others, so section 3 gives a dyadic cycle after all.

## 5. Explicit parameters

For $a\ge50000$ let $r=\lceil\log_2 a\rceil$,
$D=\lfloor a/14\rfloor$, $j=7r+2$, $J=14r+5$ and
$R=5J+64$. Then $2R+1=140r+179$.
We have $T/h\le2/7$. The recurrence $q$ in section 1 adds at least $z/8$ everywhere and at least $z/4$ when
$z\le h/4$. The first quarter takes at most $4(r-2)$ steps,
the two middle quarters at most six each and the last at most
$3(r-2)$, since $(5/4)^4>2$, $(9/8)^6>2$,
$(7/8)^6<1/2$ and $(3/4)^3<1/2$.
This suffices for $j$. For (1) use $H=3J+52$, $A\ge3a/4$
and $C\le33a/32$.

The first two table rows follow here too. It suffices to check
$2(140r+179)+a/32\le2a/14-2$, true at 50000 and at the first
integer of every later dyadic range by doubling the lower
endpoint, while the left constant term grows by only 280.

For $a<50000$ take $R=500$ in the first row, $R=580$ in the
second and $D=\lceil((2R+1)m+e)/2\rceil$, using the maximum
listed value of $e$. Take $j$ from the exact integer recurrence.
The [checker](check.py) runs from the repository root.

    python3 research/boundary017/window/check.py

It checks all 45,113 scales for the first row and all 37,374
for the second. The largest $J$ values are 89 and 103 and the
minimum margins in the last inequality of (1) are 71 and 20.
For the third row use $R=650$ and the same formula for $D$
through $a=199999$. All 141,000 scales pass with largest
$J=117$ and minimum margin 162809. For $a\ge200000$ we have
$8(140r+179)+a/32\le 2a/14-2$ by the same doubling argument.
These are integer checks of a written argument, outside Lean.

## 6. A girth corollary with no pair bound

Suppose the ambient graph has girth at least $a$. Consider any
two blocks and represent each link between them by its contact
pair $(x,y)$ on their product of circles, with coordinates in
arc length. Two different links, together with the shortest
arcs joining the contacts on each block, form a simple cycle.
A shared contact merely means a zero arc. If both contacts
agree the two paths still give a cycle, since the graph is
simple and distinct links have disjoint interiors. Thus the
sum of the circular distances in the two coordinates is at
least $\delta=15a/16$.

Stretch each circle uniformly to circumference $2a$, preserving
this lower bound. On a square torus of side $4a$ mark two
points per link,
$$
       (x+y,x-y),\qquad (x+y+2a,x-y+2a)\pmod{4a},
$$
using the stretched coordinates. All marked points have maximum
coordinate distance at least $\delta$ from one another. Indeed,
if the two coordinate differences have representatives $u,v$
of absolute value less than $\delta$, the original differences
modulo $2a$ have representatives $(u+v)/2,(u-v)/2$. Their
absolute values sum to $\max(|u|,|v|)<\delta$, impossible for
different links. The two marks from one link are also separated.

Any vertical half-open strip of width $\delta$ therefore has
at most four marks by spacing in the other coordinate. Averaging
over its position, $N$ links imply
$2N\delta/(4a)\le4$, so $N\le\lfloor128/15\rfloor=8$.
In particular for $a\ge59000$ at girth at least $a$ it suffices
that all but the starting block lack links at no more than
$\lfloor a/32\rfloor$ vertices each, and that the starting block
has a link. All other block and link hypotheses still apply.

This result does not force a suitable family of blocks in an
arbitrary minimum counterexample. The uniform pair bounds,
abundance of linked corners per block and lengths of usable
paths still matter.
