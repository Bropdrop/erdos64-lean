# Distributed contacts and the metric outside a segment

Let $G$ have no simple dyadic cycle, meaning no cycle whose
length is a power of two at least four. Use either of these
settings for a finite simple 3-connected graph $J$.

* $G=J-xy$ and $P$ is a longest simple $x$–$y$ path.
* $G=J$ or $J-e$ and $P$ is a longest even cycle of $G$.

Let $X$ be an interval of $L$ edges on $P$, a proper arc in
the cycle case. Write $K=G-V(X)$. Importantly $K$ includes
the rest of $P$. It can join ends of arbitrary chords, via the
surviving parts of $P$, other chords and exterior components
in any order. Distances are measured along actual paths in $K$.

Fix $a\ge5$ and call a bridge of $P$ short if its attachment
span is at most $a$, using the minimum covering arc on a
cycle. A bridge is a chord or a component off $P$ with all
its attachments. A position in $X$ is inactive if it has
no short bridge. Let $W$ count inactive positions having
another inactive position in $X$ at linear spacing one or
two. In particular $W=0$ when inactive positions are
separated by at least three. The vertices counted below
need not be inactive.

**Theorem.** There are absolute constants $C,c>0$ and a set
of at most $Ca(W+1)$ exceptional positions of $X$ such that,
simultaneously for all $h\ge0$ and all balls of radius $h$
in $K$, the number of other positions with a neighbor in
that ball is at most
$$
                    C(L+1)^{1-\beta}(h+1)^\beta,\qquad
                        \beta=\frac{c}{\log a}.               \tag{1}
$$
There are no restrictions on degree or on the number
of long bridges or their order. The exceptions are common
to **all** the balls. Consequently, if $m$ positions have
neighbors covered by $k$ such balls then
$$
                   m\le Ca(W+1)+Ck(L+1)^{1-\beta}(h+1)^\beta .
$$
For fixed $a$, if $W=o(L)$ and a positive fraction of $X$
meets one connected subgraph of $K$, that subgraph has
diameter $\Omega(L)$ even allowing shortcuts in all of $K$.
The constants can depend on $a$ and the fraction.

## Independent local savings

Put $b=20a$. Use consecutive disjoint blocks of $b+1$
vertices in $X$, discarding the incomplete tail. Assume
$L\ge 10b$ as otherwise we can except every position.
Flag every block containing a vertex counted by $W$.
Also flag blocks containing an end of the possibly deleted
edge of $J$ or using a short bridge containing such an end
off $P$. Here a bridge is used in a block only when all its
attachments are there. These additional flags cost at most
two blocks. Allow the block path and all short bridges used
in the block. On an even cycle at most one block admits a
longer traversal between its ends. Any longer traversal
changes parity and two longer ones could be used simultaneously.
Flag that block too. On a longest terminal path no longer
traversal is possible.

In any unflagged block the savings from $b$ of all available
simple traversals include zero, lie in $[0,b]$ and have gcd
one or two. This follows from the
[local exchange proof](../../boundary037/order/LOCAL.md) as
follows. Each position in the inner range $[a,19a]$ which
touches no available bridge is inactive, by the span bound.
Thus such positions are at least three apart. This is the
only role of the designated component there. The remaining
proof uses nonnegative savings, no four- or eight-cycle, and
the incidences of available bridges. These hold here even
on a longest even cycle after flagging. In particular each
available exterior component retains all its incidences in
$J$ and has at least three distinct attachments. A covering
arc of length at most $a$ at an inner position cannot escape
the block.

Let $E$ be the flagged indices. Remove as possible endpoint
blocks all indices in any interval of block indices with at
least $1/4$ of its indices in $E$. At most $12|E|$ indices
are removed. Select a longest such interval, deleting from
consideration all intervals meeting it, and repeat. Each group
lies in an interval of at most three times the selected length
and the selected intervals are disjoint. Except all vertices
in removed blocks and in the tail, costing $O(a(W+1))$.

Take two nonexceptional positions at distance $d$ in $X$.
Put $\lambda=1/(100b)$ and $B=4b^2$. Whenever $\lambda d\ge B$,
at least $d/(4b)$ unflagged blocks lie strictly between their
blocks. Indeed the interval of indices containing the two
endpoints has at least $d/(b+1)$ indices and less than a
quarter flagged. Blocks removed as possible endpoints are
still available here if unflagged. At least half of the
available blocks have a common gcd $g=1$ or $2$. Divide
their savings by $g$. The
[sumset theorem](../../boundary035/sumset/README.md) on the
first $b$ such blocks supplies $b+1$ consecutive sums
starting at most at $b^2$. Each further block extends the
run by at least one, by taking either zero or its maximum,
which is at most $b$. Thus **all even savings** between
$B$ and $\lambda d$ are possible. Blocks use disjoint
bridges with all attachments in $X$. No internal vertex of
such a bridge can occur on a simple path in $K$ joining
neighbors of the two positions, unless those neighbors
belong to that very bridge. This exception cannot occur
for an intervening block, since the endpoint positions
are outside it.

## A forbidden interval at every sufficiently large scale

Fix a ball in $K$. For each incident nonexceptional position
choose one neighbor in the ball. Use a breadth-first tree
from the center up to depth $h$, and retain a larger parity
class of position index plus depth of the chosen neighbor.
For two retained positions the two edges and the tree path
give a return of length $t$ between $2$ and $2h+2$, even if
the neighbors agree. The resulting cycle length $d+t$ is
even and the preceding savings apply to this simple cycle.

Put $\eta=\lambda/4$. For every power of two $R$ with
$R\ge R_0=16(B+h+1)/\lambda$, there is **no** difference
between retained indices in
$$
                         [R+B,\ R+2\eta R].                  \tag{2}
$$
Otherwise $B\le d+t-R\le\lambda d$, and the required saving
is even. We would get a simple cycle of length $R$.

Here is the count with a power loss. Take the least power
of two $k\ge 4/\eta$, and a half-open integer interval of
dyadic length $U\ge kR_0$. Subdivide into $k$ equal bins.
Pair each bin of the first half except its last two with
the bin shifted by $R+2U/k$, where $R=U/2$. The pairs are
disjoint. If both bins of a pair contain retained indices
their difference is strictly between $R+U/k$ and $R+3U/k$,
excluded by (2). Thus at most $k/2+2\le3k/4$ bins survive.
Start with the least dyadic length at least $L+1$ covering
the list and recurse to lengths below $kR_0$. Counting
integer points there gives at most
$$
              (2(L+1))^{1-\theta}(kR_0)^\theta,\qquad
                      \theta=\frac{\log(4/3)}{\log k}.
$$
This also bounds the count if the starting length is below
the threshold. Since $kR_0=O(a^4(h+1))$, $a^{4\theta}=O(1)$
and $\theta\ge c/\log a$ for a sufficiently small absolute
$c>0$, restoring both parities proves (1). For $h>L$ the
trivial count suffices.
