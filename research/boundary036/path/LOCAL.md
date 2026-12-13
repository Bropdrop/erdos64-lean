# Many attachments to long bridges

Let $J$ be a finite simple 3-vertex-connected graph. Let $G$
be $J$ or $J$ with one edge deleted. Suppose $G$ has no simple
cycle of length a power of two at least four. There is no
degree ceiling. A bridge of a path or cycle in $G$ is a chord
or a component off it with all its edges to it. Its span is
the length of a shortest interval of the path or arc of the
cycle containing all its attachments.

**Theorem.** Fix $0<\epsilon<1$. For some $c_\epsilon>0$ and
all sufficiently large $n$, every longest **even** cycle of
length $n$ in $G$ has at least $n^{1-\epsilon}$ distinct vertices
incident with bridges of span greater than
$\exp(c_\epsilon\sqrt{\log n})$.

There is also a path version. For $x\ne y$ let $P$ be any longest simple
$x$–$y$ path in $G$, of length $n$. Suppose a simple return of
length $t\le n/10$ uses no edge of $G$ and meets $G$ only at
$x,y$, with $n+t$ even. If the union is dyadic-free, the same
lower bound applies to $P$. The return may be the deleted edge.
For odd $n+t$ the same conclusion holds if there is a
parity-changing detour in a bridge of span at most
$\lceil\exp(c_\epsilon\sqrt{\log n})\rceil$.

This counts distinct attachment **vertices**, which may
belong to the same bridge. The graph $G$ may in particular
be the subgraph in the [return reduction](../../boundary034/rotations/BRIDGE.md).

## Local blocks

Write $a=\lceil\exp(c_\epsilon\sqrt{\log n})\rceil$, with
$c_\epsilon$ to be chosen sufficiently small. Suppose fewer
than $n^{1-\epsilon}$ vertices touch bridges of span above $a$.
Mark these vertices. In the cycle case break the list of
vertices at an arbitrary edge, putting the first and last
$a+1$ vertices aside. This removes from consideration the
attachments of short bridges crossing the break. Also mark
any endpoint of the deleted edge on the list and all attachments
of a short bridge containing an endpoint off the list. This
costs $O(a)$ vertices. In the odd path case set aside a fixed
parity-changing detour in a short bridge and mark all its
bridge's attachments.

A detour through a short bridge between indices $i<j$ uses
the bridge and has interior off the list. On a longest path it
has length at most $j-i$. For a longest even cycle the same holds
apart from one small exceptional region. Among short bridges
whose attachment intervals avoid the break, any with a longer
detour must change parity on that replacement. Two such bridges
with disjoint closed attachment intervals would give a longer
even cycle by simultaneous replacement. Their intervals
therefore intersect pairwise, and their union has length at
most $2a$ by the interval property. Mark this union.

Put $b=240a$ and choose $L$ a multiple of $b$ with
$L\sim n^{\epsilon/2}$. Partition the list into consecutive
chunks of $L$ edges, allowing shared boundary vertices.
Discard an incomplete chunk, chunks touching a marked or
set-aside vertex, and in the odd case chunks meeting the
reserved detour interval. The total length discarded is
$$
                  O(L(n^{1-\epsilon}+a+1))=o(n).
$$
Each remaining chunk $I$ carries the graph $K$ consisting
of its path edges and all bridges with their **whole**
attachment sets strictly inside $I$. All these bridges have
span at most $a$, and each detour has length at most the
separation of its own two attachments. All edges of $J$ incident to any vertex off the
list in $K$, or to a path vertex more than $a$ indices from
both chunk ends, belong to $K$. This includes the case of
one deleted edge by the marking rule.

Partition each such chunk into blocks of $b$ edges, again
sharing boundary vertices, ignoring the two outside blocks.
For a block $[l,r]$ consider the bands
$$
                 A=[l+2a,l+3a],\qquad B=[r-3a,r-2a].
$$
Call the block successful if three vertex-disjoint paths in
$K$ join the two bands and every index $k$ in the block
has a bypass, a detour with attachments $i<k<j$.

## How many blocks can fail?

An index strictly in the chunk lacks a bypass precisely when
its deletion separates the two chunk ends in $K$, by looking
at consecutive visits to the path. In the region more than
$a$ from the ends, at most two consecutive indices can lack
bypasses. Indeed between two such indices at distance at least
two the intervening vertices would be cut off in $J$ by those
two vertices. In $K$ they cannot escape along a bridge since
neither index can be jumped over. In $J$ all their incidences
and those of the relevant bridges are retained. Omit the
blocks containing any such indices and work separately in
the at most two remaining runs.

For a failed block in a run, Menger gives a separator $S$
between the two bands with at most two vertices, permitting
deletions in the bands. One is $v_k$ on the subpath between
the beginning of $A$ and the end of $B$. Its bypass still
visits both bands, since a jump has size at most $a$. The
other vertex is therefore on that bypass route between
visits to the bands, including its ends. Thus $S$ has size
two and lies on the central portion of this block or in one
of its bridges, all of whose attachments are strictly inside
the block.

Deleting $S$ separates the two chunk ends in $K$, since
any path between them visits both bands by the jump bound.
There are exactly two components. The path before the block
and the path after it belong to the two respective sides,
and any extra component could not have an edge escaping $K$
even in $J$. These separators in distinct failed blocks are
disjoint and ordered, with both poles of an earlier separator
on the left of every later one. This also holds for off-path
poles since their bridges attach within their own blocks.

Take two disjoint paths in $K$ from the first $a+1$ vertices
of the first block of the run to the last $a+1$ vertices of
the last block. They exist by Menger, since a single vertex
separating those intervals would lie on the intervening path
and its bypass would still visit both intervals. All separators
are strictly between the intervals. Thus each separator meets
both paths exactly once, as it has just two vertices.

Keep every third separator and form the intervening pieces
as in the [counting proof](../poles/COUNT.md). They have at
least four interior vertices. The terminal-clique completion
of each piece is 3-connected by shortcutting outside excursions
in $J$, since all its internal incidences are retained. The
two paths just obtained supply linkages. All choices of
maximum-total linkages concatenate into two disjoint paths
by retaining the two initial and two final portions of those
paths. Between consecutive visits to the list, at most $a$
edges are used. Hence the sum $M$ of the linkage maxima is
at most $2aL$, since each extended path has both ends on
the list and at most $L$ visits to the list after the first.

By the [chain theorem](README.md), the failed blocks in each
run number at most
$$
                O(1+aL\exp(-c\sqrt{\log L}))
$$
for some absolute $c>0$. Here $x\exp(-c\sqrt{\log x})$ is
eventually increasing. Since $b=240a$, choose $c_\epsilon$
small enough that $a^2\exp(-c\sqrt{\log L})=o(1)$. Thus
the unsuccessful or omitted blocks occupy $o(n)$ edges
in total.

## Independent savings and a power

Use only bridges with all attachments strictly inside each
successful block. The [three-path construction](../../boundary035/path/SEPARATORS.md#joining-in-the-right-order)
works in this restriction. For clarity, form the two
2-connected unions of bypass cycles in the two bands. Truncate
the three connections between these unions. Every retained
connection stays inside the block, since after leaving the
first union it cannot jump back across its whole band, and
likewise at the other end. Any bridge used there has all its
attachments strictly in the block by the span bound. The
unions and truncated connections join into a simple traversal
between block ends as in the cited construction.

If $d_I$ denotes the shortest traversal length in this block,
the three truncated connections each have length at least
$d_I-8a$, since either contact can be reached from its respective
block end in at most $4a$ edges. Thus a traversal of length at
least $3(d_I-8a)$ exists. It cannot exceed $b$ on a longest
path. In the cycle case, at most one successful block can
admit a traversal longer than $b$. Such a traversal changes
parity, and longer traversals in two blocks would combine to
give a longer even cycle. Omit that block as well. Thus
$$
                   d_I\le b/3+8a,\qquad b-d_I\ge 3b/5 .
$$

For each remaining successful block let $S$ contain all
savings from $b$ of these simple traversals. It contains
zero, lies in $[0,b]$ and has gcd one or two. Indeed the
[crossing exchange](../../boundary035/path/README.md#a-local-exchange-with-difference-two)
works on a central $4a$-edge window. Each internal path
vertex there has another incident edge, its bridge has
another attachment by 3-connectivity and the marking rule,
and consecutive attachments are impossible because their
detour would be longer than their separation. The resulting
four savings have gcd dividing two.

At least half the blocks have the same gcd $g\in\{1,2\}$.
Reserve $b$ of them, possible since $b^2=o(n)$. After
division by $g$ the [sumset theorem](../../boundary035/sumset/README.md)
gives $b+1$ consecutive sums. In the original units the
run begins at most at $b^2$ and has step $g$. For each
remaining block the maximum saving is at most $b$ and at
least $3b/5$. If $g=2$, pair up the odd maxima and omit at
most one. Each increment is now divisible by $g$ and is
at most $gb$. Adjoining the option of zero or that increment
extends the run by its full amount. All choices are
simultaneous, since distinct blocks share at most a boundary
vertex and never use the same bridge.

Consequently every even saving between $b^2$ and $0.59n$
is available for large $n$. In the cycle case subtract these
from $n$. In the path case first close by the fixed return
and use the reserved odd detour if needed, for initial even
length $n+t+O(a)$. All witnesses are simple, with lengths
given by actual edge counts. The resulting even lengths
range over an interval whose upper end is more than twice
its lower end, since $1.1<2\cdot0.59$ and $b^2=o(n)$.
This gives a dyadic cycle, a contradiction.

## A bound simultaneous in the span cutoff

The proof also gives an absolute $C$ such that for every integer
$a\ge2$ and $n\ge\exp(3C(\log a)^2)$, the number of vertices
incident with bridges of span greater than $a$ is at least
$$
                         n\exp(-2C(\log a)^2).
$$
Use the same path hypotheses, with the reserved odd detour in a
bridge of span at most $a$ when that option is used. In particular
each **fixed** cutoff forces a positive fraction of the vertices.

Indeed put $X=\exp(C(\log a)^2)$ and take $L$ the next multiple
of $240a$ at or above $X$. If fewer than $n/X^2$ vertices are
marked for long bridges, the fraction of edges lost at the
chunk step is $O(1/X+a/X^2)$ since $n\ge X^3$. The subsequent
block losses within a chunk are at most a fraction
$$
                 O(a/X+a^2\exp(-c\sqrt{\log X})).
$$
Both bounds are uniformly as small as desired for all $a\ge2$
by choosing $C$ sufficiently large. The additional losses for
the exceptional block, the reserved blocks and a possible
unpaired maximum cost $O(a^2/n)$ as a fraction of the length.
Take total losses below one percent. The remaining savings are
then at least $0.6\cdot0.99n>0.59n$, which suffices for the
same dyadic contradiction.
