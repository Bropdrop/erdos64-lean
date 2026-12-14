# Forcing the requested interval from repeated contacts

Use the [stationary marked-ray law](PATHS.md#the-limiting-path-system)
with the retained disjoint contacts of length at most $r$.
We show that almost surely on $X$ the positions with contacts
to **any one other marked ray** have zero upper density
in either direction. In the contrary case we construct
arbitrarily long systems of [the packet 043 form](../../boundary043/CAPS.md)
with bounded mean travel and all closing costs bounded.
The paths of the ambient graph can have arbitrarily long
detours. We bound the cost on the selected positions by
using recurrence in an order derived below.

## Returning to contacts with the same other ray

Partition the external contact positions on $X$ by their
other marked ray. Almost surely no infinite class has a first
or last element. Indeed, if a pair of rays has a first
contact along $X$, send a unit from each position of
that class to its first position. In the stationary law
on the integers, mean mass sent equals mean mass received
by shifting each summand. This excludes first positions
of infinite classes. **Finite classes are allowed.**
In what follows discard them. The same argument excludes
last positions of infinite classes, and one takes all
integer translates of the null events.

Condition the stationary law on position zero belonging
to an infinite class, when this has positive probability.
Moving from a position to the next one in its class
preserves this conditional law. Indeed send a test at
the successor to the successor, using the bijection
just proved and divide by the conditioning probability.
Write the successive contacts of this class
$$
                    (x_{i_s},y_{j_s}),\qquad s\in\mathbb Z ,
$$
where the other ray is $Y$, $i_0=j_0=0$ and the $i_s$
strictly increase. The direction of $Y$ is initially
its given marking. A contact between these points is a
path, with no marked interior. All the following almost
sure conclusions for a contact at zero hold at every
such contact on $X$ by countability of positions.

Apply the pointwise ergodic theorem for the successor map
to the positive gaps $i_{s+1}-i_s$, first truncated at any
integer. If the conditional mean given the invariant
sigma field is infinite, $i_s/s\to\infty$ at both ends,
by monotone convergence of the truncated means. Otherwise
$i_s/s\to\mu<\infty$ as $s\to\pm\infty$, with the same
$\mu\ge1$ at the two ends. In this application on the
finite-mean part one can first restrict to the invariant
event that the conditional mean is at most each integer.
Only the latter, finite-mean case allows positive upper
density. Thus if positive upper density is possible with
positive probability, we may condition on this invariant
finite-mean case with positive probability.

## Alignment of the two orders

Both rays have [positive speed](README.md#positive-speed-and-arbitrary-intervals).
The contact lengths are bounded, so
$$
           \big|d(x_0,x_{i_s})-d(y_0,y_{j_s})\big|\le2r .
$$
Consequently $|j_s|/|s|\to\nu=\mu v_X/v_Y>0$ at both ends.
Here $v_X,v_Y$ are the speeds and $|j_s|\to\infty$ by
disjointness. The sign of $j_s$ eventually stabilizes
at each end. Otherwise infinitely often $j_s,j_{s+1}$
would be separated by order $|s|$ within a window of
radius $O(|s|)$ on $Y$. The uniform distance estimate
on $Y$ would give distance $\Omega(|s|)$ between those
points. But it is at most $2r+i_{s+1}-i_s=o(|s|)$.
The two limiting signs are opposite. Equal signs would
give $|j_s-j_{-s}|=o(s)$ as $s\to+\infty$, contradicting
the uniform distance estimate on $X$ between $i_s$ and
$i_{-s}$. Orient $Y$ so $j_s/s\to\nu$ at both ends.

This orientation is independent of the contact taken as
origin. In particular every contact has only finitely many
later contacts of the class preceding it on $Y$. Discarding
a bounded fraction below will suffice. We do not assume
the two orders agree on every contact.

## A four-choice operation on two paths

We first work on two unrestricted double rays.
The operation will have fixed incoming and outgoing pairs
on $X,Y$. Use the [piece lemma](../../boundary043/PIECE.md)
to obtain a piece $F$ containing two adjacent points on $X$.
Choose two auxiliary connections of the class, one strictly
before and one strictly after every visit of $F$ to either
ray, in both orders, and both disjoint from $F$. This is
possible by alignment at both ends and disjointness of
the contact paths. The passage in $F$ uses its first
and last $X$ vertices as ports. Between the auxiliary
connections one traveler will use $X$ except for that
passage. It is free to touch $Y$ inside $F$.

To route the other traveler, protect $F$, the two auxiliary
connections and the segments of **both** rails from just
before the first connection to just after the second.
The complementary portions of the
rails are two left tails and two right tails. By the one
end there is a path outside the protected set from a
remaining left tail to a remaining right tail. Trim from the last visit to
either left tail before the first visit to either right
tail. Its interior now misses both rails and the central
construction.

One traveler uses this bypass, entering on whichever rail
it starts on and departing on whichever rail it ends on.
The other uses the complementary rail on each side. At
the first auxiliary connection switch the latter to $X$
if needed, and at the second switch back if needed for
its exit. This gives disjoint paths. Indeed the bypass
interior avoids everything used in the middle, while
outside the middle the two travelers use distinct rail
portions on each side of the bypass ends. One can place
outer gates just beyond both ends and the central sections,
extending by straight travel. All four passages through $F$
work. If $c_1,c_2,c_3,c_4$ are the linkage totals, then
$c_1+c_2-c_3-c_4=2$, since the other costs are fixed.

## Ordering the whole operation after a cap

The bypass has no a priori length bound or left attachment
bound. To justify its position, **first** build the
operation on unrestricted double rays as above, without
requiring an earlier closing path. It occupies finite
sections on the two rays and a finite set of other
vertices. A sufficiently early contact can be its
preceding cap, with strictly positive straight gaps on
both rays, since $i_s,j_s\to-\infty$ towards the left
and the contacts are disjoint. Thus there is at least
one contact in the class with the following finite witness.

* The contact itself is a cap. After it, in both orders,
  an operation has the four costs with signed difference
  two and uses only finite sections and vertices off the
  two rays.
* The cap and all alternatives are disjoint apart from
  the allowed straight joins. All visits to either ray
  are in the reserved sections.

This reasoning does not demand that the bypass chosen
at one contact have its left attachment later than that
same contact. Instead use stationarity under the class
successor. Bound by an integer $B$ the extent of each
reserved section from the cap, the size of the union
of the paths, and the order of the graph ball of radius
twice that size at the cap's $X$ endpoint. Fix also the
four costs. Further bound by an integer $A$ the number
of class steps after this contact beyond which all
$j$ indices exceed its $Y$ index by more than $B$.
Such data exist at some contact by the alignment and local
finiteness. These events are measurable using countable
path, limit and ray tests. By stationarity, countability
of the indices and of the data, some fixed data have
positive probability at the current contact.

## Simultaneous low costs

The pointwise ergodic theorem gives a realization with
positive frequency of these data among class positions
$1,\ldots,m$ for arbitrarily large $m$. In each event
include the straight gaps up to and past the operation
as part of its connected witness, taking the size and
ball bounds for this entire witness. Greedily retain
$\Omega(m)$ occurrences in order with class indices
separated by more than $A+B+2$ and with disjoint witnesses.
The separation gives strictly ordered sections on both
rails. Each choice forbids only boundedly many other
occurrences by intersection. To see this, include the
**exact** order $b$ of the connected witness among the
fixed data from the outset, so that a radius-$2b$ ball of order at most
$B$ includes every center of an intersecting witness.
Its center is the $X$ end of a distinct contact.

Join successive witnesses on $X,Y$, taking straight paths
across the gaps. No off-rail vertices are shared and
all rail visits are in the protected order. Use every
other retained cap and the next two operations after it,
stopping at the last available retained cap. The two
operations with identical four costs give a choice of
totals $c_3+c_4$ or $c_1+c_2$, a difference of exactly
two. On an intermediate unused cap just travel straight
on both rails. Every closure on any two retained gates
is a simple cycle because the two paths are disjoint and
the caps join their ends in pairs.

Write $z$ for cumulative lower travel from the first
such gate and $r_i$ for the cap lengths. Keep the larger
parity class of $z_i+r_i$. Between any consecutive
remaining gates keep just one two-edge increase, fixing
all other choices low. Thus **all** the even lengths
$z_j-z_i+r_i+r_j+2t$ for $0\le t\le j-i$ occur.

There are still $\Omega(m)$ sections. The two rail spans
are $O(m)$ by $i_s/s\to\mu$ and $j_s/s\to\nu$, and the
added travel per operation is bounded. Mean travel is
therefore bounded, and every cap costs at most $r$.
This contradicts the [interval bound](../../boundary043/CAPS.md#either-expensive-travel-or-expensive-closing-paths).
It excludes positive upper density for any target ray.
Reversing $X$ gives the assertion in the other direction.
