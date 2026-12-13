# A single component cannot carry the long contacts alone

For stronger bounds see [the path estimate](GAPS.md) and
[the degree-free cycle estimate](UNBOUNDED.md).

Consider either of the following settings in a finite simple
3-vertex-connected graph $J$.

* **Terminal path.** Delete an edge $xy$ to get $G$. Let $P$
  be a longest simple $x$–$y$ path in $G$, of length $D$.
* **Even cycle.** Let $G$ be $J$ or $J$ with one edge deleted.
  Let $P$ be a longest even cycle of $G$, of length $D$.
  Open its order at any edge.

Suppose $G$ is dyadic-free. Use the [bridge convention](../../boundary036/path/LOCAL.md)
of path span or shortest covering arc on a cycle. Fix **any**
one component $Z$ of $G-V(P)$ and call its $r$ distinct
positions on $P$ contacts. There is no assumption on their
order in $Z$ or the sizes of the other components.

For an integer $a\ge5$ let $W$ be the set of positions on $P$
that are **neither** contacts of $Z$ **nor** incident with any
bridge of span at most $a$. In the path case count only
internal positions in $W$. For the cycle choose one edge to
$Z$ at each contact and a tree through the selected neighbors
in $Z$, with these contact edges adjoined as leaf edges.
Let $\Delta$ bound the degree in this tree. No degree parameter
is needed for the terminal path.

**Concentration bound.** There are absolute $c,C>0$ such that
$$
  r\le Ca\left(|W|+E+D\exp(-c\sqrt{\log D})\right),          \tag{1}
$$
where $E=1$ for the path and $E=a+\Delta$ for the cycle.
In particular, if all vertices other than contacts of $Z$
have a short option, the contact count is sublinear for
fixed $a$ (in the cycle case take $\Delta=o(D)$).
This is an actual dyadic forcing criterion. All steps in
the proof under the dyadic-free assumption either force a
four- or eight-cycle or construct a simple cycle using a
tree route in $Z$ and a segment modified **outside** $Z$.

## Proof

For cycles with $D<40a$ the bound follows at once from $r\le D$.
Set $b=20a$. In the cycle case discard the exceptional positions
of the [even-cycle version](../order/EVEN.md) of the local
exchange theorem, numbering $O(a+\Delta)$. There are no
such exceptions in the path case. Treat the two ends of
the linear order as exceptional also.

Consider contacts $x$ for which the forward segment $[x,x+b]$
lies in the order and avoids all exceptions and all positions
of $W$. At most $O(b(|W|+E))$ contacts are lost, by charging
at most $b+1$ preceding positions to each obstruction. Select
the first remaining contact, skip all positions up to and
including the end of its segment, and continue greedily.
At least a $1/(b+1)$ fraction survive, with vertex-disjoint
segments. Use one tree in $Z$ as above and keep a larger
parity class of selected contacts, as in the
[tree criterion](BRIDGES.md). Write $m$ for the number kept.

By [local exchange](../order/LOCAL.md) in the path case,
or its even-cycle version in the other case, each selected
segment has traversal savings with gcd one or two. Indeed
every position in its inner part at distance at least $a$
from both ends is either a contact of $Z$ or incident with
a short bridge different from $Z$. That whole bridge has
attachments in the segment, by the span bound. The choices
are mutually compatible since distinct segments have no
shared vertices and use only bridges internal to them.
All choices avoid $Z$.

Between any two retained contacts at rank difference $h$ there
are $h$ such segments, beginning with the segment starting
at the first contact and excluding the segment of the last.
They all avoid the interior of the closing tree route. Apply
[the criterion](BRIDGES.md) with $f=0$ to get
$m=O(D\exp(-c\sqrt{\log D}))$ whenever $4(b^2+1)\le D^{2/3}$.
Otherwise $a$ is at least a constant times $D^{1/3}$ for
large $D$, and (1) is immediate from $r\le D+1$ after
enlarging $C$. Restoring the discarded positions proves (1).

## Many long contacts remain after removing all contacts of one component

For the terminal path impose also the following conditions
of the [local bridge bound](../../boundary036/path/LOCAL.md).
There is a simple exterior return of length $t\le D/10$
meeting $G$ only in the two terminals, using no edge of $G$,
and its union with $G$ is dyadic-free. Require $D+t$ even
or a parity-changing detour in a bridge of span at most $a$.
In the cycle case there is no additional condition on returns.

Put $U_a$ equal to the positions touching any bridge of span
greater than $a$. Let $R_Z$ be the set of **all** contacts of
$Z$. Then for some absolute $K>0$ and all sufficiently large
$D$,
$$
 |U_a\setminus R_Z|+E
             \ \ge\ D\exp(-K(\log a)^2)
 \quad\text{if}\quad 5\le a\le\exp((\log D)^{1/5}).          \tag{2}
$$
Every position in $W$ belongs to $U_a\setminus R_Z$, by
minimum degree on internal path positions and on the cycle,
except possibly the two endpoints of a deleted edge on the
cycle. Absorb these into $E$. The local bridge bound gives
$|U_a|\ge D\exp(-K_0(\log a)^2)$, since its size requirement
holds uniformly in this range. Apply (1) to
$|U_a|\le r+|U_a\setminus R_Z|$. The error
$CaD\exp(-c\sqrt{\log D})$ is uniformly $o(|U_a|)$.
Absorb the remaining factor $1+Ca$ and absolute constants
by increasing $K$. This proves (2).

In particular, for a fixed cutoff a positive fraction of the
positions must have a long bridge **and no attachment to $Z$**,
in the terminal setting above or on the longest even cycle
with $\Delta=o(D)$. For $a=\lfloor\exp((\log D)^{1/5})\rfloor$
this still gives $D^{1-o(1)}$ such positions on a terminal
path with the stated return and parity, or on a longest even
cycle if, for example, $\Delta\le D^{1-\eta}$ for fixed
$\eta>0$. The assertion holds separately for every choice
of $Z$. It does not remove an arbitrary collection of
components at once.
