# Interpolating between a shortest and a longest path

Let $H$ be a connected finite simple graph with distinct vertices
$x,y$. Fix a longest simple terminal path
$P=(v_0=x,\ldots,v_D=y)$, and write $d$ for the shortest
terminal distance in $H$. A bridge of $P$ here means either a
chord or a component of $H-V(P)$ together with its edges to $P$.
Its attachments are its vertices on $P$. Suppose their indices
have diameter at most $a$ for each bridge, where $a\ge2$.

A detour between two distinct attachments is a simple path using
the bridge, internally off $P$. Every detour from $v_i$ to $v_j$
has length at most $|j-i|$, by maximality of $P$. A detour
changes parity if its length has different parity from $|j-i|$.
If none does, every terminal path has parity $D$ by listing its
successive visits to $P$.

## The interpolation rule

Reserve disjoint closed index intervals on $P$, with total length
$W$ in **edges** and count $r$. For each, use a collection of simple
replacements between its ends, using vertices on $P$ only in that
interval. Suppose no bridge is used in different reservations, even
by alternative choices. Assume that the sums of the replacement
lengths contain a run of at least $a$ consecutive integers. Then
every integer in
$$
                  [d+W+4a(r+1),\,D-W]
$$
is a terminal path length. There is also a run of at least $a$
lengths even if this interval is empty.

If all terminal paths have the same parity, a run of $a$ terms
with step two instead suffices to realize **every integer of that
parity** in the displayed interval.

## Proof by first crossings and final minima

The gaps before, between and after the reservations are intervals
$[u,v]$, including their boundary vertices. Fix a shortest terminal
path $Q$. The indices on successive visits to $P$ along $Q$ differ
by at most $a$, since the path between these visits is either an
edge of $P$ or a detour. No order of visits is assumed.

On a gap of length at most $4a$ just keep the original segment.
In a longer gap, on $Q$ take the first visit with index at least
$v-2a$, and the last visit before that one with index at most
$u+2a$. Write $l,h$ for the latter and former indices, respectively.
Then
$$
       u+a\le l\le u+2a < v-2a\le h\le v-a .
$$
This follows from the jump bound, including when the chosen visits
are successive. All intermediate visits have indices strictly
between $l$ and $h$. Follow $P$ from $u$ to $l$, then this
subpath of $Q$, then $P$ from $h$ to $v$. This is a simple path.

The selected subpaths of $Q$ for distinct gaps are disjoint. For
two ordered gaps the first crossing for the later one comes after
the first crossing for the earlier one. The latter crossing is
already a candidate for the preceding low-index visit in the later
gap. Thus the chosen subpaths occur in order. Moreover a detour
of such a subpath cannot meet any reserved replacement internally
off $P$. Otherwise a bridge would have an attachment inside a
reservation and another at distance at least $a$ inside the gap.
In the possible equality case the only attachment of the bridge
in the gap's trimmed range would be the boundary point of that
range. A detour there requires **two distinct** such attachments.
All intersections on $P$ are just the allowed joining vertices.
Thus choices really do concatenate. The sum of the short gap
lengths is at most $d+4a(r+1)$.

Now move a single gap back toward its original segment. In the
list of visited indices on the chosen subpath of $Q$, mark the
entries strictly smaller than every later entry, including the
last entry. These marks increase from $l$ to $h$. For consecutive
marks $i<j$, the index $j$ is the smallest of all entries after
$i$. Thus $j\le i+a$ by looking at the very next visit after $i$.

For any mark $i$ follow $P$ from $u$ to $i$, then the remaining
part of the chosen $Q$ subpath to $h$, then $P$ to $v$. Simplicity
follows from the defining property of the mark. Passing from $i$
to $j$ adds
$$
                   (j-i)-|Q[v_i,v_j]|\in[0,a],
$$
since subpaths of $Q$ are shortest. At the last mark we have the
original gap. Change the gaps one at a time. This interpolates
from the short gap total to the original one in steps of at most
$a$, maintaining compatibility with **all** the reserved choices.

Adding the reserved run to this list leaves no intervening hole.
In the parity version each change is even by fixing any one
reserved choice, so the same statement holds with step two.
Each reserved replacement is no longer than its original interval
by maximality of $P$. Hence the low end is at most
$d+4a(r+1)+W$ and the high end at least $D-W$. This proves
the rule. In particular, simplicity follows from the control of the
internal vertices of the detours.
