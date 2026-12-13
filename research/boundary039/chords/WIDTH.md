# Treewidth forces a matching of paired exits

Use the [close-pair setting](README.md). In a linear interval $X$
of $L$ edges of $P$, a proper arc on a cycle, count by $D$ the
positions having no short bridge and another such position in $X$
at distance **exactly two**. Let $D_*$ count the same on the
whole path or cycle, allowing wraparound on the cycle. No restriction
is placed on consecutive inactive positions.

**Ball theorem.** There are absolute $C,c>0$ and at most
$Ca(D+1)$ exceptional positions of $X$ such that, simultaneously
for every ball of radius $h\ge0$ in $G-V(X)$, the number of
other positions in $X$ with a neighbor in that ball is at most
$$
                    C(L+1)^{1-\beta}(h+1)^\beta,\qquad
                         \beta=c/\log a.                       \tag{1}
$$

Put $n=|V(P)|$. For $1\le w\le n^{1/8}$ let $B_w$ be the
graph on $V(P)$ joining two distinct vertices if they have
a path of length at most $w$ with interior off $P$. In
particular it contains every chord regardless of span.

**Width theorem.** There are absolute $C,c'>0$ with
$$
              \operatorname{tw}(B_w)+1
                 \le C\big(\sqrt{na(D_*+1)}
                              + n^{1-c'/\log a}\big).          \tag{2}
$$

Consequently if $\operatorname{tw}(B_w)+1\ge\tau n$ for fixed
$\tau>0$, then at every sufficiently large order
$$
                D_*\ge\eta_\tau n/a \quad
                 (5\le a\le n^{\kappa_\tau})
$$
for some $\eta_\tau,\kappa_\tau>0$. This includes every family with
a fixed positive lower bound on vertex expansion in $B_w$.
Assume also that all but at most two positions of $P$ have degree
at least three in $G$, allowing the terminals as extra exceptions.
Then throughout
$$
                    5\le a\le\exp(b_\tau(\log n)^{1/3})
$$
there are $\lfloor n^{c_\tau/\log a}\rfloor$ disjoint intervals of
one or two edges on $P$, with both ends inactive and with a long
edge at **each** end so all the chosen edges form a single matching.
Here $b_\tau,c_\tau>0$. There is no triangle alternative. The
intervals in this last assertion can be of either size, and the
far vertices need not lie in distinct exterior components.

The new point in (1) and (2) compared with the
[earlier ball](../../boundary038/distributed/README.md) and
[width bounds](../../boundary038/distributed/WIDTH.md)
is that only distance-two failures are charged. Thus nearby
contacts at a common third vertex cannot account for the
entire density needed in (2).

## Blocks and endpoints

Use $b=20a$ and the disjoint blocks of $b+1$ positions of the
earlier ball proof. Use four separate grids of such blocks,
starting at offsets $0,5a,10a,15a$ from the first position
in $X$, retaining only whole blocks. Apart from the first
and last $2b$ positions, every position belongs to the central
range $[6a,14a]$ of a block in at least one grid. Indeed
successive offsets cyclically modulo $b+1$ are separated
by at most $5a+1$. Assign each such position to one grid.

In each grid flag the blocks containing positions counted by
$D$, plus the deleted-edge and possible lengthening blocks of
the [first proof](README.md#local-structure-and-the-allowed-corrections).
This gives at most $D+3$ flagged blocks per grid. An unflagged
block allows a set of savings containing zero in $[0,b]$. Its
gcd $g$ is one or two in the case of a usable exterior component,
by the same attachment-ring argument. Otherwise usable chords
give $g\in\{1,2,3,6\}$ by the
[enclosure lemma](ENCLOSURE.md), since every short bridge of
an inner position is usable.

For each grid use the
[earlier ball proof's trimming](../../boundary038/distributed/README.md#independent-local-savings).
Discard all indices belonging to any interval of block indices
at least one quarter flagged. This removes at most $12(D+3)$
indices. Except all positions assigned to discarded blocks and
the first and last $2b$ positions, giving $O(a(D+1))$ exceptions
common to all balls. Unflagged blocks discarded as endpoints can
still be used in the middle.

Fix one ball. For each nonexceptional position with a neighbor
in it choose such a neighbor. Use a breadth-first tree from the
center. Group the positions by assigned grid, block gcd $g$, and
parity of position plus depth of chosen neighbor. For $3\mid g$
also group by the sets of changes modulo $g$ in the two roles
of the enclosure lemma, using arbitrary simple routes in the
chord block for each role. The number of lists is bounded by
an absolute constant.

Two positions in one list at distance $d$ have a simple return of
length $2\le t\le 2h+2$ through the ball, with $d+t$ even. For
positions in separate blocks, by changing the route out of the
earlier block and into the later one we can realize all changes
$0,2,4$ modulo $g$ with actual changes $e$ of absolute value
at most $2b$. For $g=1,2$ the unchanged route suffices. The
roles can be combined because the blocks are disjoint. No
short bridge used between their blocks can meet the interior
of the return. Such a component would have no attachments
outside its own block, and neither endpoint has a neighbor
in it. Thus a simple return through $G-V(X)$ cannot enter it.

## Keeping the constant uniform

Take
$$
         \lambda=1/(2000b),\quad B=300b^2,\quad
         \eta=\lambda/4,\quad R_0=16(B+h+1)/\lambda.
$$
For a power of two $R\ge R_0$, two positions of the same list
with more than $50b^2$ members of that list between them
cannot be at distance
$$
                              R+B\le d\le R+2\eta R .           \tag{3}
$$
Indeed there are more than $10b$ intervening unflagged blocks
of that same gcd, since a block contains at most $b+1$ members.
Reserve $10b$ of them. At least $d/(4b)$ additional unflagged
blocks are available since the fraction of flags between the
endpoint blocks is below one quarter and $d\ge 16B/\lambda$.

By the [savings argument](README.md#counting-the-lists), these
blocks supply all multiples of $g$ in $[100b^2,d/(200b)]$.
Choose the endpoint correction making $d+t+e-R$ divisible by
$g$, possible since $d+t-R$ is even. This difference is in the
available range because
$$
              B-2b\le d+t+e-R
                  \le \lambda R/2+2h+2+2b\le\lambda d.
$$
This gives a simple cycle of length $R$, proving (3).

We cannot afford to thin by a factor depending on $b$. Instead
use the [shifted bins](../../boundary038/distributed/README.md#a-forbidden-interval-at-every-sufficiently-large-scale)
with a threshold on counts. Let $k$ be the least power of two
at least $4/\eta$. In a half-open interval of dyadic integer
length $U\ge kR_0$ use $k$ equal bins and $R=U/2$. Pair each
bin of the first half except its last two with the bin shifted
forward by $R+2U/k$. If both bins have more than $50b^2+2$
members of the list, take the earliest and latest. The distance
is between $R+U/k$ and $R+3U/k$, hence in (3), and their index
gap suffices. Therefore at most $k/2+2\le3k/4$ bins can exceed
the count threshold.

Recurse only on bins exceeding the threshold. All bins dropped
at one node cost at most $k(50b^2+2)$. Start with the smallest
dyadic length $U_0\ge L+1$ covering the list, and let $j$ be
the first level with length $U_0/k^j<kR_0$. If $j\ge1$ the
terminal length is at least $R_0$. Thus the sum of all dropped
counts, bounded by
$$
                k(50b^2+2)\sum_{i<j}(3k/4)^i ,
$$
is at most an absolute constant times
$(3k/4)^j(U_0/k^j)$, which also bounds the terminal counts.
This bound holds trivially when $j=0$. Writing
$\theta=\log(4/3)/\log k$, it is
$O((L+1)^{1-\theta}(kR_0)^\theta)$.
Since $kR_0=O(a^4(h+1))$ and $a^{4\theta}=O(1)$, this gives
(1) after decreasing the exponent and using the trivial bound
for $h>L$.

## Consequences

Apply the [tree decomposition proof](../../boundary038/distributed/WIDTH.md)
verbatim with (1) and $D_*$ in place of the old ball bound and
its close-pair count. Every linear interval has $D\le D_*$.
All other inputs of that proof concern only $n,w$, and paths
realizing edges of $B_w$ lifted into $G$. This proves (2) and
the stated density consequence, including the vertex expansion
case.

On opening the cycle if necessary, at most four positions lose
a distance-two partner across the opening. Excluding pairs
meeting either a degree exception or a terminal loses only
constantly many further positions. Every remaining distance-two
pair admits two distinct long neighbors, since a common one
would give a four-cycle. Thus the count $V_*$ in the
[distinct-ends theorem](DISTINCT.md) is at least $D_*-O(1)$.
Its density hypothesis now holds with some $K$ depending on
$\tau$ and a sufficiently small $b_\tau$. This gives the single
matching claimed above.
