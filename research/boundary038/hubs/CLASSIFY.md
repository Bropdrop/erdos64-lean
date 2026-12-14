# Several reserved components on one path or cycle

Let $J$ be finite, simple and 3-vertex-connected. Use either
setting below, assuming $G$ has no simple cycle of length
four or eight.

* Take $G=J-xy$ for one edge $xy$ and $P$ a longest simple
  $x$–$y$ path in $G$.
* Take $G=J$ or $G=J-e$ for one edge $e$ and $P$ a longest
  even cycle in $G$, opened at any edge for linear ordering.

Reserve $t\ge1$ distinct components $Z_1,\ldots,Z_t$ of
$G-V(P)$. More generally these may be any pairwise disjoint
nonempty connected vertex sets outside $P$, even in the same
component. A position of $P$ has color $i$ if it has a
neighbor in $Z_i$. It can have several colors or none.
A close interval is a linear interval of one or two edges
whose ends both have colors.

**Close-interval theorem.** One can mark at most $t(t-1)$
positions in the path case so every close interval meets a mark.
In the cycle case one can mark at most $2t(t-1)+2$ positions
and choose a single index $i_*$ so the two ends of **every**
unmarked close interval both have color $i_*$ and no other
color. There is no degree bound.

**Local theorem.** Let $a\ge5$ be an integer. A permitted
bridge is a chord of $P$ or an entire component off $P$ with
its attachment edges, subject to the following restrictions.

* It avoids all reserved sets and its span is at most $a$.
  For a cycle use a shortest arc containing all attachments.
* For use in an interval all its attachments must lie in
  that interval.

There is one marking for all the following tests, using at
most these numbers of positions.

| Setting | Maximum number of marks |
|---|---:|
| Terminal path | $t(t-1)$ |
| Even cycle in $J$ | $2a+5+2t(t-1)$ |
| Even cycle in $J-e$ | $4a+9+2t(t-1)$ |

Take any unmarked linear interval $I$ of $20a$ edges.
Number its positions from 0 to $20a$. Assume each position in
$[a,19a]$ has a color or is an attachment of a permitted
bridge in $I$. Let $S_I$ be the savings from $20a$ in length
of all simple paths between its ends using just $I$ and
the permitted bridges in $I$.

Then $0\in S_I\subseteq[0,20a]$. In the path case its gcd
is one or two. In the cycle case its gcd belongs to
$\{1,2,3,4\}$, with these further requirements.

* For gcd three there are consecutive positions with color
  $i_*$ in $[a,19a]$.
* For gcd four there are positions two apart with color
  $i_*$ in $[a,19a]$.

The index $i_*$ is the same for all tested intervals. Choices
of savings on disjoint intervals are simultaneously realizable
and use no vertex from any reserved set.

## Switching two intervals of different colors

Fix a tree spanning each $Z_i$ inside that set. Attach a
separate leaf for every position of color $i$ by one selected
incident edge to $Z_i$. Give the vertices of each tree depths
from any fixed root. A tree path between two leaves represents
a simple path whose only vertices on $P$ are its two ends,
of length at least two.

Call a close interval mixed if we can choose distinct colors
$i,j$ at its first and last positions, respectively. Consider
a family of disjoint mixed intervals and make such a choice
for each. In the cycle case record also one bit per interval,
the parity of its length plus the depths of its chosen first
and last leaves in the two trees.

Two intervals with the same ordered pair and, when required,
the same bit are impossible. Indeed write their positions
as $u<v<w<z$. Replace the arcs $[u,v]$ and $[w,z]$ by the
tree paths from $u$ to $w$ in color $i$ and from $v$ to $z$
in color $j$. These paths are internally disjoint by the
disjointness of the reserved sets. Traversing from $u$ to
$w$, backward on $P$ to $v$, then to $z$ gives a single
simple path or cycle after keeping the rest of $P$. In the
cycle case it is even, since each tree distance has the
parity of the sum of its two leaf depths. At least four
edges were added and at most four removed. A strict increase
violates maximality. Equality would make the two tree paths
and the two removed arcs into a simple eight-cycle.

The packing bound is therefore $t(t-1)$ for paths and
$2t(t-1)$ for cycles. It also bounds the number of positions
needed to meet all mixed intervals. Repeatedly mark the
smallest right endpoint of any remaining mixed interval and
discard those hit. The intervals supplying the successive
marks are disjoint.

## The one remaining color

A close interval not mixed has the same unique color at
its two ends. The tree path between its leaves is strictly
longer than the interval. Equality could only occur at
length two, producing a four-cycle. Thus no such interval
exists in the terminal setting.

In the cycle setting such a replacement reverses parity.
Two disjoint such intervals of different colors are
impossible, since the replacements are independent and
together would give a longer even cycle. Pick any remaining
close interval and take its color as $i_*$. Mark both of
its endpoints. Every remaining close interval of another
color meets the chosen one and is therefore hit, since
both intervals have one or two edges. If there was no
remaining close interval, use any index $i_*$. This proves
the close-interval theorem.

No three consecutive positions in an unmarked interval can
all have colors. In the cycle case they would all have
color $i_*$. The two successive tree distances would both
be even by parity reversal, so the outer tree distance would
be even as well. Distance two gives a four-cycle and any
greater even distance would lengthen the even cycle.

## Applying the local chord argument

For terminal paths no further marks are needed. Every
replacement in the test extends to a simple terminal path
by retaining the original prefix and suffix. In particular
all savings are nonnegative. An exterior component used in
the test retains all its incidences from $J$, since the
deleted edge has both ends on $P$.

For even cycles, if a test interval can exist then $P$ has
at least $20a+1$ positions. Mark the first and last $a+1$
positions so that a permitted bridge touching an unmarked
position has linear span at most $a$. In the deleted-edge
case mark the endpoints of $e$ lying on $P$ and, for each
endpoint outside $P$ in a component of span at most $a$,
mark all its attachments. This adds at most $2+2(a+1)$
marks. No exterior component used in an unmarked interval
has lost any edge of $J$. Finally mark a position meeting
all $20a$-edge intervals with a strictly lengthening
traversal using their permitted bridges, if any. Such
intervals meet pairwise, since otherwise two independent
parity reversals would lengthen the even cycle. They are
linear intervals and thus have a common position. This
gives the stated budgets and nonnegative savings.

In either setting disjoint test intervals have disjoint
supports. A permitted exterior component has all its
attachments in a single interval if used, and chords have
no interior. Thus even when a choice changes parity the
result of all choices is simple.

Apply the [local classification](../../boundary037/order/CLASSIFY.md)
with the following checks on its use of a single reserved
component. If any permitted exterior component occurs, its
attachment ring and the four-path identity give a gcd
dividing two, since it retains all its incidences in $J$.
Otherwise the only permitted bridges are chords. Inactive
positions in $[a,19a]$ have colors. The proof through
the first transition needs only the absence of three
consecutive inactive positions, proved above. Thus a gcd
other than one or two must be three, four or six. The
modulus-three and modulus-four arguments require respectively
a consecutive inactive pair or an inactive pair two apart.
These are impossible for the terminal path and have the
unique color $i_*$ for the cycle.

Finally, in modulus six the
[least-span chord argument](../../boundary037/order/SIX.md#the-only-possible-order-of-chord-ends)
uses just the chord divisibility tests and the absence of
three consecutive inactive positions. It forces four
disjoint pairs of consecutive inactive positions. They
are impossible on the terminal path. On the cycle all
four pairs have color $i_*$. The
[four-pair contradiction](../../boundary037/order/SIX.md#the-four-pairs-cannot-coexist)
then applies in the single augmented tree of $Z_{i_*}$.
Only paths within this tree are needed, so the argument
also applies to reserved connected sets that are proper
parts of a component. This excludes six and finishes the proof.
