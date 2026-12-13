# Odd cycles attached directly to a common cycle

There is a second way to get simultaneous length choices.
It allows more than three attachment edges and requires no
minimality for its basic bound.

Let $G$ be any finite simple graph with no dyadic cycle.
Fix a simple cycle $P$ in it. Suppose there are $R\ge1$
pairwise vertex-disjoint cycles off $P$ of the same odd
length $k=2d+1\ge3$. For **each** of the $k$ vertices of
each cycle choose one edge to $P$. Assume the two chosen
positions for vertices at distance $d$ on their cycle are
always distinct. Positions may coincide between different
cycles, as well as within one cycle subject to this condition.
Other edges are unrestricted. In particular these need not
be whole exterior components.

Write $s$ for the largest number of these cycles that can
be used for independent changes of one edge on a single
simple cycle, using the construction below. Put
$$
             U=k\big(1+s(s+2)^2\big)s^k(s+1)^k .
$$
Then
$$
            s\ge1,\qquad R\le 2U^2.                        \tag{1}
$$
If $G$ also has order at most that of a one-deficit minimum
$B$, then $R\le5U$. Thus at fixed $k$ we get **consecutive
integers** as simple cycle lengths in a run of width
$\Omega_k(R^{1/(4k+6)})$, improved to
$\Omega_k(R^{1/(2k+3)})$ with that minimality hypothesis.
The distinctness hypothesis is automatic whenever $d+2$ or
$d+3$ is a power of two, including $k=3,5,11,13$. Indeed a
common position closes both arcs to cycles of those lengths.

## Selecting pairs that change the length by one

On one outside cycle, pair vertices at cyclic distance $d$.
These $k$ possible pairs form an odd cycle on its vertices,
since $\gcd(k,d)=1$. Each pair supplies two routes between
its positions on $P$, of lengths $d+2$ and $d+3$, with
interiors on the outside cycle.

Count a change when the two routes of such a pair may be
interchanged on a simple cycle while keeping all other
passages fixed. We require the changes to use distinct
outside cycles, each used only in that passage, and all
choices to work independently. Fixed parts of the simple
cycle may use other outside cycles. Taking one pair and
closing on $P$ shows $s\ge1$. Making any number of $s$
changes from short to long gives the consecutive lengths.

Take a maximal family designating **one** of the allowed
pairs on each of $r$ distinct outside cycles, with all
$2r$ positions distinct. Let $T$ be these positions. On
each unused cycle the vertices whose positions belong to
$T$ meet every allowed pair, by maximality. This is a
vertex cover of an odd cycle, hence contains more than
half its vertices. It intersects its own translate by two
places along the original outside cycle. The two vertices
so obtained have a two-edge arc, giving with their contact
edges a four-edge path between positions of $T$. Coincident
ends would give a four-cycle. Repeated unordered end pairs
on different outside cycles give an eight-cycle. Thus
$R-r\le\binom{2r}{2}$. With the order bound, the
[equal-length test](PACKING.md#counting-private-positions)
gives $R-r\le4r-3$ instead.

## Getting many changes on the same cycle

Fix a position $h$ of $P$. Among the chosen $r$ outside
cycles, at most one uses it as a designated end. Consider
all others having any chosen contact at $h$. Open at $h$
and pierce the intervals of their designated pairs by at
most $s$ points, since disjoint intervals allow the
corresponding changes simultaneously on $P$.

In a group pierced by one point, order by left ends and take
a subsequence of $j\ge2$ with right ends monotone in either
direction. As in the [shared-contact construction](RUN.md#many-members-sharing-a-third-contact),
start at $h$, use the first outside cycle to reach its left
end, alternate along the two lists using the designated
passages of the interior members, and use the last outside
cycle to return to $h$. Each of the first and last members
provides a fixed passage since its designated positions
differ from $h$. There are $j-2$ independent changes. Thus
$j\le s+2$, and a group has size at most $(s+2)^2$ by the
increasing and decreasing subsequence ranks. In total a
position occurs in at most $1+s(s+2)^2$ chosen members.
Greedily extract members with pairwise disjoint **whole
sets** of positions, losing at most $k(1+s(s+2)^2)$ per
retained member.

Label each retained outside cycle $1,\ldots,k$ in the
cyclic order of the allowed pairs. In a fixed opening of
$P$, form the $k$ intervals from the positions at successive
labels, including last to first. For each label pair
separately the intervals are pierced by at most $s$ points,
again by simultaneous replacement on disjoint intervals.
Group by the vector of piercing choices, at most $s^k$
groups.

In one group, for each label pair give a member the rank
of a longest sequence ending there in which **both**
endpoint positions increase, with endpoints named by
their labels. Such a sequence has size at most $s+1$.
Indeed every pair of intervals in it crosses in the
following precise sense. For the given label pair all
intervals contain a common point. If two members put the
first label on opposite sides of that point, they are
incomparable. Thus within the sequence the two lists of
positions are separate and equally ordered. Keep an odd
number of members, losing at most one. The
[odd crossing construction](RUN.md#the-ordering-argument)
gives one simple cycle with all the corresponding changes.

These $k$ ranks distinguish all members in a group.
For two members mark each label according to which member
has the earlier position there. The marks are well-defined
since whole position sets are disjoint. They cannot alternate
around an odd cycle. Two successive equal marks give an
allowed pair at which one member strictly precedes the
other in both coordinates, hence their ranks differ.
Thus at most $(s+1)^k$ members occur per group. Combining
the bounds gives $r\le U$, proving (1).

This proves a length interval even for arbitrarily sparse
families of the indicated attachments. It neither forces
such a family nor controls where the interval starts.
