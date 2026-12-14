# Longest paths inside a single layer

Let $J$ be a 3-vertex-connected finite simple graph with an edge
$xy$ and write $H=J-xy$. Suppose $x,y$ are cubic in $J$ and
$H$ is nonbipartite. Let $P$ be **any** longest simple $x$–$y$
path in $H$, of length $D$, and $d$ the shortest such length.
Number the vertices of $P$ from zero to $D$. Use the
[bridge convention](EXCHANGE.md), and let $a\ge2$ bound the
difference between any two attachment indices of the same bridge.

**Interval theorem.** If $D\ge24a^2$, every integer in
$$
                         [d+12a^2,D-12a^2]
$$
is a simple terminal path length. There is no bound on internal
degrees, the number of vertices off $P$, or the order of any
one layer. This uses no girth assumption.

**Cycle theorem.** Suppose also that no two internal vertices of
$H$ separate a cycle through $x$ from a disjoint cycle through
$y$. Separation means that after deleting the two vertices no
path joins the remaining vertices of the cycles. This condition
holds in particular if $J$ is cubic and $H$ has just one
interior layer, as proved below. Let $T$ be a simple $x$–$y$ path
of length $t$ meeting $H$ only at its ends and using no edge of
$H$. It may be the actual edge $xy$ of $J$. If
$$
                         D\ge108a^2+12a+3t,                  \tag{1}
$$
then $H\cup T$ contains a simple dyadic cycle using $T$.

In particular, in the cubic single-layer branch of the
[return reduction](../../boundary034/rotations/BRIDGE.md), with
the original edge as return, **every** longest terminal path
must have a bridge of span at least $\sqrt{(D-3)/114}$ when
$D$ is large. The statement is an obstruction at all scales.
The existence of a long bridge alone does not supply a cycle
of the desired length.

The [separating pair argument](SEPARATORS.md) removes the
separator hypothesis at a cost depending on how many well-spaced
separating pairs or two-edge cuts occur along the path.

## A local exchange with difference two

By 3-connectivity of $J$, the graph $H$ is 2-connected. Every
interior path vertex has at least one incident edge outside the
path. Each such edge belongs to a bridge with at least two
attachments, since deleting a sole attachment would disconnect
$H$. Two consecutive vertices of $P$ cannot be attachments to
the same bridge. A chord cannot duplicate the path edge, and a
detour through an off-path component would lengthen $P$.

Consider **any** interval of $4a$ edges on $P$, regarding its
indices temporarily as $[0,4a]$. In $[a,3a]$ choose two distinct
attachments $i<j$ of a common bridge with $j-i$ as small as
possible. There is such a pair since the vertex at $2a$ has a
bridge reaching another index within distance $a$. We have
$2\le j-i\le a$.

At every internal index $k$ of $(i,j)$ choose a bridge from $k$
to another attachment. The other index must lie strictly to
the left of $i$ or strictly to the right of $j$ by minimality,
and still lies in $[0,4a]$. Write L or R for that direction.

* If $i+1$ has L, its detour and the $i,j$ detour cross, with
  consecutive inner ends $i,i+1$.
* If $j-1$ has R, the same conclusion holds with $j-1,j$.
* Otherwise the list starts with R and ends with L. Take a
  consecutive R,L pair. Their detours cross with these two
  indices as inner ends.

In each case the bridges are distinct since the inner ends
are consecutive. Thus there are indices $p<q<q+1<s$ and
internally disjoint detours from $p$ to $q+1$ and $q$ to $s$.
Their interiors are off $P$. Let $u,v$ denote their individual
savings, the bypassed lengths minus the detour lengths.
The original segment and both single replacements are available.
One may also go from $p$ to $q+1$ on the first detour, back
over the edge to $q$, then along the second detour to $s$.
This path is simple and the four savings are
$$
                         0,\quad u,\quad v,\quad u+v-2.       \tag{2}
$$
All lie in $[0,2a]$. Nonnegativity of the last follows from
maximality of $P$. Any common divisor of the differences divides
two. This use of two crossings explains why it is insufficient
to consider individual detours only.

## Choosing the parities

There is a parity-changing detour. Indeed by the
[integer lattice theorem](../../boundary034/rotations/README.md#the-integer-span)
the signed circulation around any odd cycle is a sum of terminal
path differences. Its coordinate sum is odd, so some two actual
terminal paths differ in parity. If every detour preserved parity,
successive visits to $P$ would give parity $D$ for every path.

Reserve one interval for this detour. Its span is at most $a$
and the two possible savings are zero and an odd number at most
$a$. On the longer remaining side of $P$ place $2a-2$ windows
of length $4a$ as above, leaving $2a$ unused before each
window, starting at the detour interval and moving away from it.
This fits since
$$
                      (D-a)/2 \ge 6a(2a-2).
$$
Keep the windows and their intervening unused edges as a single
reservation. No bridge is used at different windows or in both
reservations by the span bound.

Use the [sumset theorem](../sumset/README.md) with $b=2a$,
$g=2$, seed consisting of the two savings at the first detour
and one set (2) per window. Each set has diameter at most
$2a$, the seed lies in $[0,2a)$ and meets both parities, and
the number of windows plus seed size is $2a$. Thus we get a
run of $2a$ consecutive savings. These are realized by compatible
simple paths, and subtracting from a fixed length reverses the
run without creating gaps.

Apply the [interpolation rule](EXCHANGE.md) with two reservations.
Keep the separating $2a$ edges between the two reservations
as a free gap instead of part of the window reservation. Thus
$W\le a+4a(2a-2)+2a(2a-3)=12a^2-13a$, giving
$W+12a\le12a^2$. This proves the interval theorem.

## Forcing enough width

We prove $D\ge3d-6a$. This is automatic when $d\le 2a$.
Otherwise there is a cycle $C_x$ in $H$ through $x$ of length
at most $2a$. Use the edge at $x$ off the path, follow its
bridge to another attachment and close along $P$. The span
is at most $a$ and the detour no longer than that span.
Take $C_y$ similarly. Their vertices are within distance
$a$ of the respective terminals, so the cycles are disjoint.

There are three vertex-disjoint paths between the cycles by
Menger's theorem. For two internal vertices separation of
these cycles is excluded by hypothesis, and for fewer vertices
by 2-connectivity. A set containing a terminal cannot
separate the remaining cycle vertices because deleting it and
at most one other vertex leaves $J$, hence also $H$, connected
after those deletions. Truncate the three paths so their
interiors avoid both cycles. Each has length at least $d-2a$.

Neither terminal can be a contact of the truncated paths,
since its two edges in $H$ are already used on its cycle.
On $C_x$ two of the three contacts can be reached first from
$x$ by choosing a direction. In either case the other two
can be joined along the unused portion of the cycle disjointly
from that first leg. The same is true on $C_y$. Choose different
paths to be the first from $x$ and the last toward $y$. Use
the remaining path in reverse between them, using the disjoint
legs on the two cycles. This gives one simple terminal path
using all three connectors. Hence $D\ge3(d-2a)$.

Now (1) implies
$$
               D-12a^2+t \ \ge\ 2(d+12a^2+t).
$$
The interval theorem and closing along $T$ realize every integer
from $d+12a^2+t$ to $D-12a^2+t$.
That interval contains a power of two at least four, proving
the cycle assertion.

## Where the separator hypothesis holds

Suppose $J$ is cubic and $u,v$ separate two such cycles.
There are exactly two components of $H-\{u,v\}$, one containing
$x$ and one containing $y$, because restoring $xy$ connects the
graph by 3-connectivity of $J$. Each pole touches both components
by 2-connectivity of $H$. If the poles are nonadjacent, place
each with the component to which it sends two edges. If they
are adjacent, place both with the same component. In either case
we obtain a two-edge cut of $H$.

The only way the $x$-component alone can be a singleton is if both
of its neighbors are $u,v$. Then the cycle through $x$ must be the
triangle $xuv$, since all of its surviving vertices lie in the
$x$-component. Put both adjacent poles on this singleton side.
The other cycle is disjoint from that triangle and remains entire.
The same choice works with $x,y$ interchanged. Thus the cut can
always be chosen with at least two vertices on each side.
Such a cut would yield multiple interior layers by the
[canonical layer description](../../boundary034/rotations/README.md#mandatory-components-and-the-two-edge-cuts).
