# A nonagon factor at girth nine

**Theorem.** Let a nonempty finite graph of girth at least nine
have a spanning factor of nine-cycles and total deficit
$\sum_v(3-\deg v)_+\le1$. It has a simple cycle of length $2^a$
for some $a\ge2$. There is no degree ceiling.

More generally, in a graph of girth at least nine take a nonempty
finite collection of disjoint nonagons with links between blocks.
Require a link at every corner except on a starting block, where
one link suffices. Allow parallel links. This implies the stated
result since girth excludes chords of a nonagon. For the factor
choose the start to contain the possible deficient vertex.

Use the [periodic path and notation](README.md) for $k=9$.
The long-suffix argument and its finite part in
[check.py](check.py) still apply, since every single return to the
earlier prefix goes through distinct blocks before returning.
Here we additionally discard every ring permitting a length below
nine. For two parallel links, if $a,b$ are the contact distances
then $a+b\ge7$. In particular both are at least three. There
cannot be three parallel links. Three contacts on either side
would necessarily all be at pairwise distance three, making the
sum six. Rings of two blocks using distinct parallel links are
simple after lifting, by the same arc construction.

## The pivot

Take the first internal turn to be prescribed distance one, so a
path with two links exists even allowing parallel links. Use the
same longest-path rule with the period
$\{1\},\{1,2\},\{4\},\{2,3\}$ read backwards. At the pivot orient
the corners so that the actual departure to the terminal block is
positive. Use only the following lists of pivot departures.
The first in each list is the actual departure, so its target
is necessarily a child.

| Phase | Terminal distances | Pivot distances | Lists of signed pivot corners |
|---:|---|---|---|
| 0 | 1 | 1, 2 | $(1,2)$ or $(2,1)$ |
| 1 | 1, 2 | 4 | $(4)$ |
| 2 | 4 | 2, 3 | $(2,3,-2,-3)$ or $(3,2,-2,-3)$ |
| 3 | 2, 3 | 1 | $(1)$ |

For each remaining pivot departure pick any link. A direct return
can now have $x=1$ by a parallel link to the predecessor.
If its target is a child, the same maximality argument applies.
At the child use **all** signed corner choices allowed by the
terminal distances relative to the arrival. In addition to the
earlier returns, an exit at signed corner $f$ can now go to the
pivot itself, encoded by $(0,i)$ for the actual pivot corner
$i$. With original pivot departure $c$, this gives the two-block
test with turns $|f|$ and $|i-c|_9$. For positive targets the
old tests give $x\le7$ for direct and $x\le6$ for child returns.
Test all corners at each such target.

## All the comparisons used

For two exits at one child apply the old sibling comparison,
including when the two targets are equal. For a comparison
between $(0,i)$ and $(y,j)$ with $y>0$, the turns on the
prefix including the pivot are
$$
                 |i|_9,\quad p_1,\ldots,p_{y-1},\quad |j|_9.
$$
The other turn is the distance between the two child exits.
This ring omits the original link from pivot to child.

For different pivot departures first consider distinct children,
or one or both departures direct. Each group gives routes from
the pivot to positive targets. Encode by $(u,h,a)$ a route
leaving pivot corner $u$ and reaching contact $a=(x,i)$ after
a child turn $h$, or $h=0$ if direct. Use all the following
possibilities.

* A direct return gives $(c,0,a)$.
* A child exit at $f$ to $a$ gives $(c,|f|,a)$.
* If this same group has an exit at $r$ to $(0,i')$, traverse
  that link in reverse to enter the child instead. This also
  gives $(i',|r-f|_9,a)$. The two exits are different.

Compare every pair of routes, one from each group, using the
ordinary target and prefix turns from [the main argument](README.md).
Add the pivot distance between the departure corners and each
nonzero child turn. This includes two direct returns to the same
target. These are genuine rings since positive targets lie before
the pivot and all the children used in the comparison are distinct.
Each block occurs only once. Even if several links share a corner,
a zero turn joins consecutive links there without revisiting it.

### Two pivot departures to the same child

This is possible only in phase 2, since pivot departures to the
same child must have distance at least three. Let $c,d$ denote
the pivot corners. Use one fixed orientation on this child for
both groups, shifting the origin to the arrival corner of each
group. The second arrival relative to the first is some signed
$s\in\{-4,-3,3,4\}$ with $|c-d|_9+|s|\ge7$.

Both groups use child exits at $-4,4$ relative to their respective
origins. If $|s|=4$, choose the departure at the other arrival to
be the other pivot link. We are free to make this choice in both
groups. Thus in the first group exactly $f=s$ returns to the
pivot at $d$, and in the second exactly $g=-s$ returns to the
pivot at $c$. There is no third link between the same blocks.
If $|s|=3$, no child exit in either group returns to the pivot.

Compare each positive-target return in one group with each
positive-target return in the other. These rings use the child
and the earlier prefix, omitting the pivot. The turn at the child
is $|f-g-s|_9$. The child exits used in the comparisons are at
distinct actual corners, since the difference of two members of
$\{-4,4\}$ cannot equal $s$ modulo nine. The target and prefix
turns are unchanged.

## Exhaustion

Run both commands from the repository root.

    python3 research/boundary015/pivot/check.py
    python3 research/boundary015/pivot/girth9.py

The second [checker](girth9.py) enumerates all eight prefix
assignments for $p_1,\ldots,p_6$ in each phase, as before.
For each departure list it branches over every allowed single
return or complete child group. Each single return and every
sibling comparison must pass the turn test. A pair of groups
can coexist if it passes **either** the shared-child test for
some admissible shift **or** the distinct-group test. This
permits additional choices by not enforcing consistency of the
child identities between different pairs. Every actual configuration
must still survive. The turn test enumerates all contributions,
excluding both dyadic sums and sums below nine.

| Phase | Joint nodes for each list in the order above | Complete survivors |
|---:|---|---:|
| 0 | 20, 8 | 0 |
| 1 | 8 | 0 |
| 2 | 692, 352 | 0 |
| 3 | 8 | 0 |

The first departure is required to be a child from the beginning.
No assignment survives, proving the theorem. These two finite
tests are computer-assisted parts of the proof and are outside
the Lean kernel.
