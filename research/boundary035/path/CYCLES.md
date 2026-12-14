# Many long chords or exits on every even cycle

Let $G$ be a finite simple 3-vertex-connected graph with no simple
cycle of length a power of two at least four. Consider **any** even
cycle of length $n$ in $G$. The span of a chord is the smaller of
the two arc lengths between its ends.

**Theorem.** For any integer $a\ge2$ with $n\ge40000a^2$, more
than $n/1024$ vertices of the cycle are outside the endpoints of
the chords of span at most $a$ whose two ends are cubic in $G$.

In particular, in a cubic graph every such cycle has more than
$n/1024$ vertices whose third edge leaves the cycle or is a chord
of span greater than $a$. On an even Hamilton cycle in a cubic
graph the latter alternative is forced for all these vertices.
Taking $a=\lfloor\sqrt n/200\rfloor$ for $n\ge160000$ gives
**more than $n/2048$ chords of span greater than $\sqrt n/200$**.
In particular the total of the chord spans exceeds
$n^{3/2}/409600$.

The proof concerns the full length range up to the size of the
given cycle. The constants are chosen to keep the estimates simple.

## A distance estimate with exceptions

Take a connected spanning subgraph $K$ on the $n$ cycle vertices,
and mark $M$ vertices including distinct $x,y$. Suppose every
unmarked vertex has all its incident edges of $G$ in $K$.
Then the distance $d$ in $K$ between $x,y$ satisfies
$$
                       d\le4n/9+7M+7 .                      \tag{1}
$$

Use the distance levels from $x$ in $K$. Edges stay in a level
or join consecutive levels. Partition the first $d+1$ levels
into consecutive groups of four, ignoring any final remainder.
Call a full group dirty if it contains a mark. In a clean group
call it thin if it has a singleton level or some two consecutive
levels **within the group** lack two disjoint edges between them.

A thin group has a vertex whose removal from $K$ blocks passage
from all earlier levels to all later ones. For a singleton use
its only vertex. Otherwise all edges at the indicated cut have
a common end, since the cut graph is bipartite with matching
number one. In a run of clean groups at most two can be thin.
Indeed, take two thin groups with another group strictly between
them. Delete the two blocking vertices. A vertex of the middle
group cannot reach a level outside the range of those groups
in $K$, and all vertices in this range were unmarked. Thus it
cannot escape in $G$ either, contradicting 3-connectivity, since
$x$ lies outside the range. There are at most $M$ dirty groups
and at most $2(M+1)$ clean thin groups.

Every remaining group has at least nine vertices. Otherwise
each level has size two. Choose a perfect matching across each
of the three successive cuts and label the two columns of
vertices along those matchings. Each cut has at most one
additional diagonal edge, by the four-cycle exclusion. If a
middle level lacks an internal edge, its two vertices each need
one additional neighbor since they have degree at least three
in $K$. There must be a diagonal at both adjacent cuts meeting
different vertices of that level. This makes a four-cycle.
Indeed the two middle vertices have a common neighbor in each
adjacent level. Thus both middle levels contain an internal
edge. These two edges and their matching again make a four-cycle.

The exceptional groups still have at least four vertices each.
Consequently
$$
       n\ge9\lfloor(d+1)/4\rfloor-5(3M+2)
         \ge 9(d-2)/4-15M-10 ,
$$
which implies (1).

## Preserving the short chords

Suppose the theorem fails. Break the cycle at an edge $xy$,
giving a spanning path $P$ of length $D=n-1$ on its vertices.
Take $K$ to consist of $P$ and the matching of chords with
cubic ends whose separation **on this path** is at most $a$.
At most $2a$ vertices are affected by dropping chords of
circular span at most $a$ that cross the break, since their
ends are in the first or last $a$ positions. Mark all vertices
not covered by the retained matching and also mark $x,y$.
Every unmarked vertex has its three edges in $K$. Thus (1)
applies, with
$$
             M\le n/1024+2a+2\le n/800 .
$$
The path $P$ is a longest terminal path in $K$, and all its
bridges in $K$ are chords of span at most $a$.

Put $b=32a$. Partition $P$ in order into windows of $b$ vertices,
ignoring a final shorter window. In a window with at most $b/10$
marks, at most $b/10+2a<b/5$ vertices are uncovered by chords
wholly within the window. Indeed a retained chord leaving it
has its inner endpoint in the first or last $a$ positions.
The [chord packing theorem](PACKING.md) implies that the
differences of path lengths between the two ends of this window
have gcd dividing two. Equivalently, take all the savings from
the original window path using only the window and its internal
matching. These are integers in $[0,b-1]$, include zero and
have gcd one or two.

There are at least
$$
              \lfloor n/b\rfloor-10M/b\ \ge\ b+2
$$
such windows, by the order assumption. We use $b$ of them.

## Filling lengths and closing through the missing edge

If $K$ includes a chord whose linear span is even, reserve
its interval separately. Discard the at most two windows it
meets before choosing the $b$ windows. The chord gives two
savings, zero and an odd number smaller than $a$. These form
a seed meeting both parities. The [sumset theorem](../sumset/README.md)
with $g=2$ gives a run of at least $b$ consecutive savings.
The chord and window choices are compatible because their
vertex intervals are disjoint.

Otherwise all edges of $K$ join opposite index parities.
Every terminal path has the odd parity of $D$. Each window
savings set then consists of even numbers with gcd two.
Divide by two and apply the same theorem with $g=1$ and
seed $\{0\}$ to get at least $b$ successive integer sums.
Undoing the division gives a run of step two in the original
savings.

In either case there are at most $r=b+1$ reservations with
total edge length $W\le b^2+a$. The [interpolation rule](EXCHANGE.md)
applies with
$$
                   W+4a(r+1)\le 1200a^2=:E .
$$
Adding back $xy$, we obtain **every even cycle length** in
$[d+1+E,n-E]$. Each cycle uses a simple path in $K$ plus the
single deleted edge. Finally
$$
          n/9\ge 3600a^2+14M+16
          \quad\Longrightarrow\quad
          n-E\ge2(d+1+E)
$$
by (1), and the left inequality follows from $M\le n/800$
and $n\ge40000a^2$. This interval contains an even power of two
at least four, a contradiction.

This proves a necessary condition on all long even cycles.
A matching of many long chords need not supply the independent
short exchanges used here. The bound alone does not rule out
such matchings.

## Use inside the return reduction

The proof still works if only the **completion** is 3-connected.
In detail, let $J$ be 3-connected and let $G=J-e$ have no dyadic
cycle. Count the short chords of a cycle of $G$ using only edges
of $G$ and requiring their ends to be cubic in $J$. Use $J$ as
the ambient graph in (1). Its unmarked vertices have their three
incident edges in $K$. Only $K$ needs the four-cycle exclusion.
All constructed cycles still lie in $G$. Thus the same numerical
bound holds inside the subgraph supplied by the
[return reduction](../../boundary034/rotations/BRIDGE.md).
There is also a [bound for arbitrary partitions](PARTITIONS.md).
