# A two-edge connection forces three tight cuts

In the [minimum failure](README.md) keep the sets $X,Z$ of
[the distance argument](DISTANCE.md). Suppose $txy$ is a
selected triple, $tz$ is unused and $xw,wz$ are direct links.
The three internal marks $x,w,z$ are distinct and $w$ belongs
to neither $X$ nor $Z$ by the direct-link exclusion. Then

* $x$ is a **leaf** of the selected forest.
* There is a division of the marks with $t,y,w$ on one side
  and $x,z$ and at least one further mark on the other.
  It has cost six. Moving $x$ alone or $w$ alone across
  this division gives **two more** divisions of cost six.
  Both have at least two marks on each side.
* The only selected triple that can contain $x$ is thus the
  displayed one. In particular each nonleaf of the forest
  is at direct-link distance at least three from $Z$,
  allowing infinite distance.

## Forcing the path

Expand $txy$ into $tx,ty$, transferring the selection to
$tx$ and leaving $ty$ unused. Delete $tz$. At each of $x,w$
use two separate unmarked degree-two sites, one continuing
the path $t,x,w,z$, the other joining its two residual
neighbors. Make $z$ unmarked since its degree is now three.
There remain at least the marks $t,y$. A solution would
visit $x,w,z$ by the forced start. Identifying the split
sites and lifting $tx$ through the old center would solve
the original prescription.

Consequently some cut condition must fail, by minimality in
mark count. Take a violating cut. Let the side containing
$t$ have color zero and the other color one. Keep the colors
of all unsplit vertices, including $z$ and the remaining
centers. Restore $x$ and $w$ in the old graph, each on a
majority side of its two residual neighbors, freely choosing
either side in a tie. Put the missing center on the majority
side of $t,x,y$. Write $a,b,c,d$ for the colors of $x,w,z,y$.

If the new cut costs $N$, the restored old cut costs at most
$$
             N + a+|a-b|+|b-c|-ad.                         \tag{1}
$$
Indeed the old path after expansion costs the three positive
terms. The deleted $tz$ costs $c$ in the old graph, offset
by at least $c$ crossings on the new forced path. Each
residual pair costs at most its new path cost. Restoring
the triple saves exactly $ad$ from the expansion.

## The root condition survives

If only $t$ is a remaining mark on its side then $d=1$.
The increase in (1) is at most two. If all of $x,w,z$
are opposite $t$ it is zero, and the old full bound five
suffices. Otherwise both old sides have at least two marks
by [the hand bound](SEVEN.md), since only three marks were
demoted. An increase of at most one is affordable by the
old six-edge bound.

An increase of two requires $a=c\ne b$. For $a=c=1$ the
old root side has precisely $t,w$ among marks. Their cost
is nine since $w$ belongs to neither endpoint set. For
$a=c=0$ it has $t,x,z$. Their degree sum is thirteen.
The only internal direct edge is $tz$. Every triple using
two of them contains $x$, since no triple joins $t,z$.
There are at most three such incidences at $x$ besides $xw$
and no triple inside the set. Its cost is at least
$13-2-3=8$. In either case the old cost exceeds six,
sufficient to preserve five.

## The only possible loss

We must have $N\le3$. If the old side away from $t$ has
a single mark, it is a remaining mark, so $a=b=c=0$ and
(1) permits no loss. The singleton root case was settled
above. Thus the old cut costs at least six. Equality must
hold, $N=3$ and $a=c=1,b=d=0$. In particular the far side
contains $x,z$ and a remaining mark.

These colors are forced for **every** majority choice.
Thus both residual neighbors of $x$ are on its side and
both residual neighbors of $w$ are on its side. In the old
graph each of $x,w$ sees two neighbors on either side,
counting the restored center at color zero. Moving either
one alone retains cost six with the centers held fixed.
Both divisions still have two marks on either side.
Consequently all three costs are also six after minimization
over the centers. Every center must already be placed on
its majority side for **all three** divisions.

If $x$ had another selected triple, its center would be a
residual neighbor of $x$, of color one. After moving $x$
alone that center sees both $x,t$ of color zero, contradicting
the last conclusion. This proves the leaf condition.
