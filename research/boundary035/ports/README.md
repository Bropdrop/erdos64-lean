# Detours forced off a terminal path

Use the [return reduction](../../boundary034/rotations/BRIDGE.md).
In a dyadic-free one-deficit minimum $B$ let $H$ be a minimum-order
subgraph with degree-two terminals $x,y$, all other degrees at
least three, and a return in $B$. In particular $J=H+xy$ is
3-vertex-connected. We use both minimalities. Every nonempty
simple graph smaller than $B$ with total deficit at most one
has a simple cycle of length a power of two at least four. There
is no smaller eligible subgraph than $H$ with a return.

Fix **any** simple terminal path $A=(v_0=x,\ldots,v_m=y)$ in $H$.
The following written results allow arbitrary degrees and a single
interior layer. Let $g$ be the girth of $H$ and $b=\lceil g/2\rceil$.
A detour joins distinct positions $i,j$ by a simple path of length
$q$ internally outside $A$ using no edge of $A$.
Put $\delta=|i-j|$. For every actual return length $t$ we have
$$
      m-\delta+q\in L,\qquad
      \delta+q,\quad m+t-\delta+q
                   \quad\text{simple cycle lengths in }B,          \tag{1}
$$
where $L$ denotes the simple terminal lengths in $H$. Indeed the
detour replaces a segment or closes with that segment, and the
replacement path still meets the return only at its ends.

## A power path in each cyclic component

Take **any** component $Z$ of $H-V(A)$ that contains a cycle.
Its 2-core $U$ is the subgraph left by repeatedly deleting vertices
of degree less than two. Call the vertices of degree two in $U$
ports. We claim the following.

1. There are at least three ports.
2. Some two ports are joined **inside $U$** by a simple path of
   length $P-2$, where $P\ge4$ is a power of two. If there are
   at least four ports, any one port can be excluded as an endpoint
   before finding the pair.
3. A path in part 2 can be extended to a detour with
   $q=P+e$, where $e$ counts the vertices of its two arms
   strictly between $U$ and $A$. In particular $e=0$ if $Z$
   itself has minimum degree at least two. This holds for every
   $Z$ if $A$ is shortest and $g\ge5$.
4. For a longest $A$, every such choice of arms with distinct
   positions satisfies $\delta\ge P+\max\{1,e\}$. These are
   constraints on the **same** pair of ports and all their
   positions.

Indeed $U$ is nonempty and connected. The vertices outside it
in $Z$ form trees, each joined to $U$ by one edge. These facts
follow by reversing leaf deletions from a connected graph with
a cycle. Every port has an extra neighbor in $H$, so can be
joined to $A$ by an arm, either one edge or via one such tree.
In a tree take a vertex farthest from $U$. It has at least two
neighbors on $A$ since it has degree at least three in $H$.
Arms from distinct ports are internally disjoint and miss $U$
except at their starts.

The deficit in $U$ equals its number of ports and is at least
two by minimality of $B$. With exactly two, join the ports via
their arms and the segment between their positions on $A$.
If the positions agree just use the two arms. This gives a
return for the smaller subgraph $U$, a contradiction.

Join a fresh vertex to all ports except the optional omission.
It has degree at least three. Only an omitted port has deficit.
The order is at most $|H|-|A|+1<|B|$, counting vertices here.
A forced dyadic cycle must use the fresh vertex since $H$ is
dyadic-free. Removing that vertex gives the asserted simple path.
If no extension to distinct positions were possible, both ports
would have just the same one available position. Both must be
directly adjacent to it by the farthest-vertex observation.
Those edges close the path to a dyadic cycle. This proves part 3.
For a shortest path with $g\ge5$, no exterior vertex has two
neighbors on it. Their spacing would be at most two, giving a
triangle or square. Finally maximality gives $q\le\delta$ on a
longest path. Equality at $q=P$ would give a $2P$-cycle by (1).

For a shortest $A$ and $g\ge5$ this forces a **strict increase**
from every exterior component. Indeed $\delta\le P$, with equality
excluded by the same $2P$ argument. Also $g\le P+\delta<2P$.
If detours obtained in different components have pairwise
disjoint closed intervals of positions, then for every subset
of them we get actual terminal lengths
$$
                   m+\sum (P-\delta)
$$
by making the indicated replacements simultaneously. The paths
are simple since the interiors are in different components and
the retained pieces of $A$ occur in order.

## Simultaneous restrictions on the detours

There is a stronger test with independent choices at the ports.
Take all ports except the optional omission as above. Give each
retained port $u$ a cost $c_u\in\{0,1\}$, independently.
For **every** assignment there is a simple path in $U$ between
two distinct retained ports $u,w$ of length
$$
                   P-c_u-c_w.                                  \tag{2}
$$
Here $P$ is a power of two at least four, with two short
exceptions where $P=2$ is permitted. These are an edge between
ports of different costs or a common neighbor of two zero-cost
ports. Outside these exceptions the path has **no other
zero-cost port** on it.

When no short exception applies, identify all zero-cost ports
into a common vertex and join each cost-one port to that vertex.
Use a fresh vertex if there are no zeroes. Drop loops. No
unidentified vertex loses a neighbor by merging, since no two
zeroes have a common neighbor. No inserted edge duplicates
an existing one. Edges between zeroes form a matching, so
each contributes at least one incidence per zero to the
exterior after identification, counting also the two incidences
of any isolated zero. Thus the common vertex has degree at
least the number of retained ports, at least three. Deficit
and order are again small enough to force a dyadic cycle.
It must visit the common vertex. Its two incidences represent
two different ports, since two from one zero would lift to
a dyadic cycle in $U$, and a one has just one inserted edge.
Opening there and removing the inserted edges used proves (2).
The short exceptions themselves supply (2).

In particular suppose $A$ is shortest and $g\ge9$.
Each port has one direct arm to $A$. Two ports at distance
at most two in $U$ would give a route of length at most four
between positions, with spacing at most four by minimality of
$A$. Even coincident positions give a cycle of length at most
eight. Thus no exception is possible. In (2), the chosen ends
may in principle have the same position if it has high degree.
If costs are assigned **by position** and two ports at a common
position both have cost one, that pair is impossible since its
two arms close a dyadic cycle. For distinct positions (1) holds
with
$$
                q=P+2-c_u-c_w .
$$
For example the all-one assignment always gives a power detour
at distinct positions, and in the cubic case all assignments
give distinct positions. These are actual paths in a single
component, with no alternative requiring two disjoint paths.

## The width of a component on a longest terminal path

Take $A$ longest. Let $Z$ be **any** component outside $A$,
with attachment positions $i_1<\dots<i_r$ on $A$. Then
$r\ge3$. Indeed deleting at most two positions cannot separate
$Z$ from the rest of $A$ in $J$, and $A$ has at least three
vertices. Every consecutive gap is at least $b$, by (1) and
$q\le\delta$. We have
$$
                i_r-i_1\ \ge\ (r-1)b+2
                       \qquad\text{if $Z$ is cyclic}.           \tag{3}
$$
In particular a bridge in the sense of the
[interpolation rule](../path/EXCHANGE.md) of diameter below
$2b+2$ can only be a chord or have a tree as its outside part.

Here is a weighted version. Take the ordinary blocks of $Z$,
including each bridge edge as a block. Give a bridge edge
weight $w(C)=1$ and a cyclic block $C$ weight
$w(C)=\lceil\operatorname{girth}(C)/2\rceil$.
Use the incidence tree of blocks and vertices, including
non-cut vertices as leaves. For a one-vertex $Z$ take the
tree with just that vertex. Write $W(u,v)$ for the sum of
block weights along the tree path from vertex $u$ to vertex
$v$, with $W(u,u)=0$. Let $S_j$ be the neighbors of $v_{i_j}$
in $Z$. Then
$$
       i_{j+1}-i_j\ \ge\ \max\big\{b,\ 2+\max_{u\in S_j,\ v\in S_{j+1}} W(u,v)\big\}.
                                                                    \tag{4}
$$
For each traversed cyclic block there are two internally
disjoint paths between the distinct entry and exit vertices,
by 2-connectivity. Their union contains a cycle of at least
the block girth, so choose a path of at least the stated
weight. Concatenating gives a simple path since successive
blocks along the tree path meet only at the required junction
and nonconsecutive ones are disjoint. The two attachment
edges give a detour, proving (4).

Every block node lies in the minimal subtree joining all
vertices in $\bigcup_j S_j$. Otherwise take an omitted block
node nearest the subtree and the vertex node $z$ immediately
before it on the way out. On the far side of that incidence
tree edge there is a nonempty set $Y$ of vertices, with no
attachments to $A$ and no neighbors outside $Y$ in $H$
except $z$. If $z$ has just one neighbor there, $H[Y]$
has deficit at most one. With two or more such neighbors
retain $z$ as well, again with deficit at most one. Both
contradict minimality of $B$.

If all consecutive gaps were below $b+2$, (4) would force
all tree paths between successive groups to use only bridge
blocks. These paths together connect **all** attachment
vertices since each successive pair of groups uses every
choice in their product. This excludes cyclic blocks by
the preceding paragraph, proving (3).

If every $S_j$ is a singleton $\{u_j\}$, in particular when
$H$ has maximum degree three, let $k_C=1$ on the tree path
between $u_1,u_r$ and $k_C=2$ elsewhere. Then
$$
\begin{aligned}
 i_r-i_1 &\ge 2(r-1)+\sum_C k_C w(C),\\
 i_r-i_1 &\ge b(r-1)+2\sum_{C\ \mathrm{cyclic}} k_C .
\end{aligned}
$$
Indeed the tree walk through the $u_j$ in order visits each
block node at least once, and at least twice if the node
is off the tree path between the extremes. In the latter
case some $u_j$ lies beyond that node in a branch containing
neither extreme, by minimality of the subtree. Sum (4).
For the second bound, an interval using $h\ge1$ cyclic
blocks has length at least $2+hb\ge b+2h$ since $b\ge2$.

The detour constraints and the spacing bounds are necessary
conditions. They still allow intersecting position intervals,
and the power path statement needs a cycle outside the chosen
terminal path. They do not force any length in (1) to be
dyadic in general.

## A bound on the next terminal length in the cubic case

Suppose $H$ has maximum degree three and a longest terminal path
of length $m$ leaves a cyclic component outside it. Choose any
cyclic block $C$ of that component and let $a$ be the number of
degree-two vertices of $C$. Put
$$
 f=\max\{3,\min(a,\lceil\operatorname{girth}(C)/2\rceil)\}.
$$
There exists another actual terminal length $m'$ with
$$
                      m-\frac{m}{f-1}+3\ \le\ m'<m .
$$
Thus any fixed return produces two different simple cycle lengths
near the upper end of this family.

Each degree-two vertex has a third edge in $H$ and a path to
$A$ starting there and otherwise missing $C$. Indeed a branch
off $C$ attaches to just one vertex of $C$, since a path outside
between distinct vertices would enlarge the block. A branch
without an attachment to $A$ is impossible by the same deficit
argument as in (4). The arms from different vertices are
disjoint, even at their positions on $A$, by the degree bound.
In particular $a\ge3$ by the two minimalities as for $U$ above.

By the [differing paths argument](../gap/README.md#no-cyclic-component-outside-a-longest-cycle)
we can select $f$ such vertices with two distinct path lengths
in $C$ between **every** pair. To see the parameter explicitly,
if there is a constant pair, the argument gives a cycle of
length $2l$ with one directed side having all $l-1$ interior
vertices of degree two and a directed prefix from a degree-two
source to its start. Here $l\ge3$ since there is no square,
and $l\ge\lceil\operatorname{girth}(C)/2\rceil$. Use the
source and the first $f-1$ interior vertices. Between two of
the latter, or from the prefix end to any one, the two cycle
arcs have different lengths. The prefix avoids the rest of
the cycle. If there is no constant pair any $f$ suffice.

Two among their $f$ positions differ by $\delta\le m/(f-1)$.
Their two different detour lengths are at most $\delta$, and
the smaller $q$ is at least three since it uses both arms and
at least one block edge. Take $m'=m-\delta+q$ in (1).
