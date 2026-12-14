# Local exchanges avoiding a designated component

Let $J$ be finite, simple and 3-vertex-connected, $xy$ an
edge and $H=J-xy$. Let $P$ be a longest simple $x$–$y$ path
in $H$. Suppose $H$ has no cycle of length four or eight.
Let $Z$ be one component of $H-V(P)$. A bridge is a chord
of $P$ or an exterior component with its edges to $P$.
Its span is the difference of its extreme attachment indices.

**Theorem.** Take an integer $a\ge5$ and any segment $I$
of $20a$ edges of $P$. Call a bridge available if it differs
from $Z$, has span at most $a$, and has all attachments in
$I$. Suppose each vertex of $I$ at distance at least $a$
along the segment from both ends either attaches to $Z$ or
belongs to an available bridge as an attachment. In particular
this holds if every bridge other than $Z$ touching that inner
segment has span at most $a$.

Use the segment and the available bridges only. The savings
from $20a$ of simple paths between the ends of $I$ lie
in $[0,20a]$, include zero and have gcd one or two. Thus
the choices avoid $Z$ and do not require any bound on
the size, order of attachments or degrees of that component.
Choices in vertex-disjoint such segments can be made
simultaneously, since the available bridges of different
segments are disjoint.

## Starting and ending positions

Number $I$ from $0$ to $20a$. Any replacement in the theorem
extends to a simple $x$–$y$ path by using $P$ outside $I$,
so every saving is nonnegative. More generally any detour
through a bridge between two attachments has length at most
their spacing, by the same argument. Here a detour uses no
edge of $P$ and has all internal vertices outside $P$.

Suppose that an integer $g\ge3$ divides every saving. This
includes the possibility that every saving is zero. Any
detour through an available bridge then has length congruent
to its spacing modulo $g$. No two attachments of such a bridge
are at distance one or two. Consecutive positions cannot
admit a detour by simplicity and maximality. At distance
two a chord saves one, while a detour of length two gives
a four-cycle. In particular, the attachments of $Z$ also
have spacing at least three, since $Z$ is a component and
cannot supply a chord.

Label a position S if it has a later attachment on the same
available bridge, and M if it has an earlier one. Both labels
are allowed. Call a position active if it has a label. On
$[a,19a]$ any two inactive positions are at least three
apart, since both attach to $Z$.

Here is the crossing test. Suppose S at $i$ uses a detour
to $v$ and M at $j$ uses one from $u$, through distinct
available bridges and with $u<i<j<v$. If the individual
savings are $p,q$, the joint replacement from $u$ goes to
$j$, back along the segment to $i$, then to $v$. The
interiors of the detours are disjoint, so this is simple.
Its saving is $p+q-2(j-i)$. Thus
$$
                            g\mid 2(j-i).                     \tag{1}
$$

Choose an active position in $[9a,11a]$. If necessary take
an earlier attachment of its bridge to obtain an S position
in $[8a,11a]$. Find the first M strictly after this S, which
exists within $a$ steps. Its preceding active position is S.
Their spacing is at most two. The corresponding detours
cross as in (1), since each spans at least three and a common
bridge at this spacing is impossible. Consequently $g=4$.

## Short spacings under modulus four

In fact every pair of distinct attachments of one available
bridge must be spaced at least five. Spacing four requires
a length-four detour by congruence and maximality, giving
an eight-cycle. Suppose there are attachments $i,j=i+3$.
Their detours all have length three. The bridge is an
exterior component $W$, and one detour has the form
$i,u,v,j$.

Each of $i,j$ has just one neighbor in $W$. For instance,
a second neighbor $u'$ of $i$ would have to be adjacent
to $v$, by taking a path inside $W$ from $u'$ to $v$
and using the length-three requirement. The case $u'=v$
itself would give length two. This gives the forbidden
four-cycle $i,u,v,u',i$. Also $uv$ is a cut edge of $W$,
since an alternative path in $W$ gives a longer detour.

Each side of $W-uv$ has another attachment besides $i,j$.
On the $u$ side, if it consists of $u$ alone this follows
by degree at least three in $H$. Otherwise without an
additional attachment, deleting $u$ disconnects the rest
of this side even in $J$. Likewise for the $v$ side.
Take further attachments $p$ on the $u$ side and $q$ on
the $v$ side.

For three ordered attachments joined as leaves of a tree
in the bridge, twice the arm to the middle attachment must
be divisible by four. Indeed add the two successive detour
lengths and subtract the outer one, using congruence to
the three spacings. The tree paths are actual detours.
If $p<i$ this test on $p,i,j$ fails since the middle arm
$i,u$ has length one. Hence $p>j$, as no attachment is
strictly between $i,j$. In the same way $q<i$. Now the
triple $q,i,p$ has middle arm $i,u$, again impossible.
For these triples take paths to $u$ and $v$ in their
respective sides and use $uv$ to connect them. This
proves the spacing assertion.

## The remaining order forces an eight-cycle

An S followed one or three positions later by M is impossible.
Their two detours would cross by the spacing just proved,
and (1) would contradict $g=4$.

There cannot be two consecutive S positions in $[3a,17a]$.
If $i,i+1$ are such positions, let $j>i+1$ be the first
subsequent M. It exists within $a$ steps of $i+1$. If
$j-1$ is active it has S, impossible. If inactive, then
$j\ge i+3$, and $j-3$ is active because inactive positions
are spaced at least three apart. It has S, again impossible.
Reversing the order rules out two consecutive M positions
in $[3a,17a]$.

Thus two adjacent active positions there have exactly labels
M,S in that order. Every three consecutive positions in this
range contain one inactive position, since three active
positions are impossible. There is exactly one by the
spacing of inactive positions. Hence the pattern is periodic
with period three, repeating M,S,inactive up to a shift.
In particular no position in $[4a,16a]$ has both labels.

Every available bridge touching $[5a,15a]$ is therefore a
chord. All its attachments lie in $[4a,16a]$. An exterior
component has at least three distinct attachments, since
deleting at most two would otherwise isolate it in $J$.
An intermediate attachment would have both labels.

Choose S at $i$ in $[8a,9a]$. There is M at $i+5$. Unless
there is a chord joining them, the outgoing chord at $i$
and incoming chord at $i+5$ must cross, since each spans
at least five. This violates (1) at spacing five. Hence
$i,i+5$ are joined. Applying the same argument at $i+3$
gives the chord $i+3,i+8$. Together with the two segments
of length three at their ends these form an eight-cycle.
This contradiction proves the theorem.
