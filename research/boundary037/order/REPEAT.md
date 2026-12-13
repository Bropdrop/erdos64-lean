# Repeated components used locally

Let $J$ be a finite simple 3-vertex-connected graph. Suppose
$H$ has no four- or eight-cycle, in either setting below.

* $H=J-xy$ and $P$ is a longest simple $x$–$y$ path.
* $H=J$ or $J-e$ and $P$ is a longest even cycle in $H$,
  opened at any edge for ordering.

Designate distinct components $Z,Y_1,\ldots,Y_t$ of
$H-V(P)$. For each use any spanning tree and adjoin one
leaf copy of each of its contacts using one selected edge
to the component. Let $\Delta\ge2$ bound the degrees of
these augmented trees. The component $Z$ is reserved for
closure and the $Y_j$ can supply local choices even when
their spans are arbitrarily large.

Take integers $a\ge5$, $b\ge20a$ and any collection of
vertex-disjoint intervals of $b$ edges in the order of $P$.
In each full interval $I$ fix a core of $20a$ consecutive
edges, with vertices numbered from 0 to $20a$. Extend this
numbering in both directions throughout $I$, allowing negative
indices before the core. Use these options in $I$.

1. The interval itself, together with any ordinary bridge
   of span at most $a$ having all attachments in $I$.
   These are chords and exterior components **other than**
   the designated components.
2. In each $Y_j$ use just the subtree joining the leaf
   copies of its contacts in $I$, replacing the copies
   by the real contacts. Omit this subtree if fewer than
   two contacts occur in $I$.

Assume that at every core index $i\in[a,19a]$ at least one
of the following holds.

* It is a contact of $Z$.
* It is an attachment of an ordinary bridge permitted in 1.
* It is a contact of some $Y_j$ with two other contacts
  of that **same** component in the full interval $I$ at
  indices $p\le i-5$ and $q\ge i+5$. These two other
  contacts need not lie in the core.

**Theorem.** In the terminal case keep all intervals.
In the even-cycle case discard at most
$$
               4+\Delta+t\Delta^{2b+2}+t\Delta^{2b+1}        \tag{1}
$$
intervals. In every remaining interval the savings from $b$
of simple paths between its ends using only the options
above lie in $[0,b]$, include zero and have gcd one or two.
All these choices avoid $Z$.

Join two remaining intervals in a conflict graph if their
allowed supports meet off $P$. This graph has maximum degree
at most $t\Delta^{2b+1}$. Thus the intervals can be partitioned
into at most $1+t\Delta^{2b+1}$ classes within each of which
all choices are simultaneously compatible. In the terminal
case the local savings conclusion alone needs no degree bound.

## Controlling length increases

For the terminal path, a longer traversal of an interval
would give a longer terminal path. In particular each
detour between attachments in an interval has length at most
their spacing. The contacts of $Z$ have spacing at least
three, since spacing one is impossible and spacing two
would give a four-cycle.

For the even cycle a collection of at most one interval
may be discarded entirely. Otherwise $|C|\ge2(b+1)$,
where $C$ denotes the cycle. Thus any ordinary bridge with
span at most $a$ and all attachments in one interval has
linear attachment span at most $a$ there, as the other
arc between the extreme attachments has length above $a$.
First discard any intervals containing
an endpoint of the deleted edge, or using an ordinary
component that contains such an endpoint. There are at most
two, since the intervals are disjoint and an ordinary
component is used in at most one. Next discard intervals
containing a pair of contacts of $Z$ at distance one or
two. By [the close-contact argument](EVEN.md#separating-close-contacts)
there are at most $\Delta$ such intervals, taking one
pair in each. At most one further interval can admit a
lengthening detour in an ordinary bridge. Any such
replacement reverses parity, so two in different intervals
would combine to give a longer even cycle.

For a fixed $Y_j$, in each interval with a lengthening
detour in its selected tree choose one such detour.
Each reverses parity. Their tree paths must intersect
pairwise or two would lengthen the even cycle. They have a
common tree vertex $v$ by the same rooted-tree argument as
for close contacts. For a single path take any internal
vertex. Group paths by the branch of the tree minus $v$
containing their starting leaf.

For two in the same group, say with contacts $i<j'<k<l$
in global order, the tree path from $i$ to $k$ is disjoint
from that from $j'$ to $l$, since both ending leaves are
outside the common starting branch. Removing the original
two intervals of the detours and using these new paths gives
one even cycle as in the close-contact proof. The sum of
the new path lengths is therefore at most $2b$, the upper
bound on what was removed. All starts in a group lie within
tree distance $2b$ of any one of them. A ball of that radius
has at most $1+\Delta+\cdots+\Delta^{2b}\le\Delta^{2b+1}$
vertices. Thus at most $\Delta^{2b+2}$ intervals must be
discarded per repeated component.

## The conflict bound and the last discard

In either case every remaining subtree used from $Y_j$
has diameter at most $b$. In fact its leaves are the
chosen contacts within the interval, and every tree
detour between them has length at most their spacing.
If another interval uses a subtree of this same tree
intersecting the first one, any leaf in the second is
within distance $2b$ of a fixed leaf of the first.
Different intervals have distinct leaves. This bounds
the number of conflicts per repeated component by
$\Delta^{2b+1}$. No ordinary bridge can cause a conflict.

For the cycle, there could still be a simple lengthening
traversal using several detours in an interval. Intervals
admitting such traversals form a clique of the conflict
graph, since any two nonconflicting traversals would give
a longer even cycle. Discard the clique at cost at most
$1+t\Delta^{2b+1}$. This completes (1). The asserted
partition follows by greedy coloring.

## Why the local savings have gcd at most two

Suppose a common divisor $g\ge3$ of the savings exists,
including the possibility of only zero savings. Every
permitted detour has length congruent to its spacing
modulo $g$. There can be no permitted ordinary exterior
component by the [attachment ring argument](CLASSIFY.md#a-single-available-component).
Its incidence hypothesis holds since an ordinary component
has no endpoint of the deleted edge.

Call a position repeated if it satisfies the third bullet
of the hypothesis. Give it **both** labels L,R. Also label
the left and right endpoints of each permitted chord L,R
respectively. Positions with a label are active. In the
inner range inactive positions attach to $Z$ and hence
are at least three apart. A permitted chord spans at
least four since its positive saving is divisible by $g$.
All divisibility tests refer to traversals of the full
interval $I$, even when their inner crossing positions
are in the core.

We first verify the crossing argument at distance one
or two. Given L at $i$ and R at $j'>i$ with such spacing,
use a chord if the label is from a chord, or the later
detour supplied by repetition at $i$ and the earlier one
supplied by repetition at $j'$, as applicable. Each chosen
detour extends beyond the other inner position. Two
repeated positions cannot use the same tree at this
spacing. Their tree path would be longer than their
spacing, or would give a four-cycle. The two chosen
detours thus have disjoint interiors off $P$. As in
[the local crossing test](LOCAL.md#starting-and-ending-positions),
taking both with the middle segment reversed gives
$$
                         g\mid 2(j'-i).                     \tag{2}
$$

In $[9a,11a]$ there are two adjacent active positions
by the spacing of inactive ones. They cannot both be
repeated by (2), so there is a permitted chord with one
endpoint in this range. Start at its L and take the first
subsequent R. This R and the preceding active position
have spacing at most two, lie in $[8a,12a]$, and the
preceding position has L. By (2) we must have $g=4$.

Every permitted chord now has span at least five. To
extend (2) to spacing three it suffices to rule out two
repeated positions $i,j'=i+3$ using the same tree. Their
tree path must have length three by congruence and
non-lengthening. Write it as $i,u,v,j'$ using the leaf
convention. There is a leaf $p<i$ and one $q>j'$ within
$I$ in this tree by the repetition requirement.

For any three ordered leaves, twice the length of the arm
from the middle leaf to their median is divisible by four.
Indeed the sum of their successive distances minus their
outer distance is twice that arm, and all three distances
are congruent to their spacings. Delete the tree edge
$uv$. If $p$ lies on the $u$ side, the triple $p,i,j'$
has middle arm one. Likewise $q$ cannot lie on the $v$
side. Thus $p$ is on the $v$ side and $q$ on the $u$
side, so the triple $p,i,q$ has middle arm one, again
impossible. This proves (2) also at distance three.

There are now no consecutive L positions in $[3a,17a]$.
Otherwise, from two consecutive L positions the second
cannot itself have R by (2), so is the start of a chord.
The first subsequent R is therefore within $a$ steps.
The preceding position must be inactive by (2), so the
position three steps before this R is active and has L,
contradicting (2) again. Reversal gives no consecutive R
positions either. As in the [modulus-four argument](CLASSIFY.md#modulus-four),
adjacent active positions have exactly labels R,L and
the inner pattern repeats R,L,inactive. In particular
in $[5a,15a]$ every label there is supplied by a chord,
since repeated positions have both labels.

Finally, take L at $i$ in $[8a,9a]$. There is R at $i+5$.
Unless they are joined by a chord, a crossing at these
positions gives $4\mid10$, impossible. The same applies
at $i+3,i+8$. These two forced chords and the two
three-edge portions between their ends form an eight-cycle.
This contradiction finishes the proof.
