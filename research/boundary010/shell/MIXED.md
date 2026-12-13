# Pentagons covering every vertex, including overlaps

**Theorem.** Let $G$ be a finite nonempty simple graph
in which all vertices have degree three, with at most one exception
of degree two. Suppose each vertex lies on a pentagon. Then $G$
has a simple cycle of length $2^k$ for some $k\ge2$.

There is no minimal-counterexample assumption. In particular no
partition into pentagons is required. We combine the
[local analysis of the overlaps](../patch/README.md) with a variant
of the [periodic path argument](../periodic/README.md).

## Pieces

Suppose there is no such cycle. Start with the pieces in the
[local analysis](../patch/README.md). We give the details allowing
triangles and a deficient vertex.

Every pentagon is induced, since a chord would close a square along
the longer arc. The shorter arc between any two of its vertices is
therefore the unique shortest path in $G$, since competing length-two
paths would also close a square. Thus two intersecting pentagons have
connected intersection. Distinct ones share an edge by the upper
degree bound, and share at most two consecutive edges by uniqueness of
the shorter arc. A single shared edge gives an eight-cycle. Their union
must therefore be a theta $T$ with paths $5,0,6$ and $5,1,2,6$ and
$5,3,4,6$.

The induced graph on these seven vertices has at most one extra edge.
By the degree bound and chordlessness of the pentagons, only
$13,14,23,24$ could be extra. Edges $14$ and $23$ each make a square
with a three-edge path in the theta. Edges $13$ and $24$ together
make the square $1,2,4,3,1$. Denote by $U$ the theta with one extra
edge, labeled $13$ by symmetry. Thus the induced union is either
$T$ or $U$. Write $F$ for an induced single pentagon.

Contacts are the vertices of degree two within these induced pieces.
The table gives all possible vertex counts on simple paths between
two different contacts.

| Row | Piece and contacts | Weights |
|---:|---|---|
| 0 | $F$, adjacent | 2, 5 |
| 1 | $F$, nonadjacent | 3, 4 |
| 2 | $T$, one is 0 | 3, 4, 6, 7 |
| 3 | $T$, same rail $12$ or $34$ | 2, 5, 6 |
| 4 | $T$, $13$ or $24$ | 3, 5, 6 |
| 5 | $T$, $14$ or $23$ | 4, 5, 7 |
| 2 (restricted) | $U$, any pair in $0,2,4$ | 3, 4, 5, 6, 7 |

For $U$ we will use only the weights of row 2. No pentagon can meet
$T$ or $U$ and leave it. Each outside excursion between contacts
would use at least two edges, separated from any next excursion by
at least one inside edge, since a contact has at most one edge out.
So there would be one excursion and an inside path using at most
four vertices. In every applicable row a path using three more
vertices between these contacts exists, giving a simple eight-cycle.
Hence the induced unions $T,U$ and the remaining isolated pentagons
$F$ partition the vertices. Here isolated refers only to intersection
with other pentagons. Each contact has one link to another piece except
for the possible degree-two vertex. There are five contacts at $F,T$
and three at $U$.

A cycle on distinct pieces with specified links lifts to a simple
cycle of any length in the sum of its rows, counting one linking edge
per internal path. This includes two parallel links. The only pairs
of rows possible for parallel links are $\{0,5\}$ and $\{3,5\}$, and
there are no triple links. In particular contact 0 at a theta cannot
belong to a parallel pair and no link at $U$ can be parallel to
another. Three parallel links would require three pairwise adjacent
contacts in a pentagon or three contacts pairwise from the list
$12,34,14,23$ in a theta, both impossible. The [local checker](../patch/check.py) verifies the theta
rows and parallel tests. The [mixed checker](mixed.py) verifies
the $U$ row.

## A path with resets

Take a simple path of pieces $v_0,\ldots,v_t$ with specified links,
starting at the piece containing the degree-two vertex if there is one
and otherwise anywhere. Take any first link, so $t\ge1$. At internal
positions $i\ge1$ impose the following rules.

* At $T$ use row 2 or 3. At $U$ use row 2.
* At $F$ count the current run of consecutive $F$ pieces up to and
  including $v_i$, starting no earlier than $v_1$. If the count is
  $3\bmod 4$ use row 1. Otherwise use row 0.

Take such a path of maximum length. Every contact at the end
piece has a link, since this piece differs from the start.
Consider any exit following the rules there, except links back to $v_{t-1}$. It must lead to an
earlier $v_s$, giving a cycle of $n=t-s+1\ge3$ distinct pieces. Of
its turns the $k=n-1$ positions $s+1,\ldots,t$ follow the rules.
Only the closing turn at $v_s$ is unrestricted.

## The arithmetic of one exit

Write $a,b,c,d$ for the multiplicities of rows $0,1,2,3$ in these
$k$ positions. Four successive positions cannot all be row 0.
Two row 1 positions must be at least four apart, since a run reset
requires a nonpentagon piece and then at least three pentagons. Hence
$$
 a\le k-\lfloor k/4\rfloor,\qquad b\le\lceil k/4\rceil .
$$

For $2\le k\le10$ the [exact sumset check](mixed.py) gives the
following complete list of failures to produce a dyadic length under
just these two inequalities. A string denotes a sorted multiset.

| Ruled rows | Closing row |
|---|---:|
| 00 | 0 |
| 12 | 1 |
| 000 | 4 |
| 0001 | 0 |
| 0002 | 0 |
| 01122 | 1 |

The check takes each sorted string on $0,1,2,3$ passing the two
bounds and appends each possible closing row, totaling 4,224 tests.
Starting with the singleton zero, for each row it replaces the set
by all sums of one current value and one weight in the row.

For $k\ge11$ put
$$
 L=2k+b+c,\qquad U=5k-b+2c+d .
$$
These are the extreme sums before adding the closing row. The
increments above the minimum come from $a+c$ copies of $\{0,3\}$,
$b+c$ copies of $\{0,1\}$ and $d$ copies of $\{0,3,4\}$. In particular
row 2 contributes two independent choices. The attainable increments
contain an interval from $h$ to $U-L$, as follows.

* If $b+c\ge2$, take $h=0$ using two $\{0,1\}$ choices first.
* If $b+c=1$, then $d\ge1$. Take $h=3$ using $\{0,1\}$ and
  $\{0,3,4\}$ first, which give $3,4,5$.
* If $b+c=0$, then $d\ge2$. Take $h=6$ using two $\{0,3,4\}$
  choices first, which give $6,7,8$.

Each initial interval has at least three elements and reaches the
maximum so far. Every further choice, including the closing row,
has gaps at most three, so the translated intervals join. For
closing row minimum $l$ and maximum $u$ we have $u-2l\ge-2$.
The final interval $[L+h+l,U+u]$ contains a dyadic length because
$$
 U+u-2(L+h+l)\ge k-3b+d-2-2h\ge-1.
$$
For $h=0$ use $k-3\lceil k/4\rceil\ge1$ for $k\ge11$.
For $h=3$ use $b\le1,d\ge1$, and for $h=6$ use $b=0,d\ge2$.
The least power of two at least the left endpoint is strictly less
than twice that endpoint.

Two small exceptions disappear immediately. The string 000 with
closing row 4 would have a theta followed by three pentagons, forcing
the third to use row 1. In 01122 the row 1 occurrences must occupy
both ends of the five positions. The last is preceded by two row 0
turns by the run rule, impossible with just one row 0. Thus every
exit as above gives **length three or five**. Its target is an $F$,
and the possible rows are restricted by the remaining four
lines of the table.

## The exits cannot all fail

First let the end piece be $T$. If its incoming contact is nonzero,
the other contact of its rail gives row 3, absent in all exceptions.
Hence that link must return to the predecessor. This parallel pair
has row 3 here, so its other end is a theta. Now exit at 0, which
cannot return to the predecessor. An exception ending in row 2 would
require the preceding turn to be row 1 for length three or row 0 for
length five. Neither is possible at a theta.

If the incoming contact is 0, all four other contacts give row 2 and
none returns to the predecessor. They lead to at least two distinct
targets, since no three links are parallel. At an end piece $U$ we
likewise have two row 2 exits to distinct targets, since its links are
never parallel. In either case we need both lengths
three and five, again demanding incompatible preceding turns.

Now let the end piece be $F$ with row 1 prescribed. The two allowed
exits cannot return to the predecessor, since parallel links at $F$
use adjacent contacts. Nor can they go to a common target, since
that would be a theta and all exceptional targets are pentagons.
But length three would need row 2 just before the final row 1,
whereas the preceding two turns are row 0. So both would have to
give length five, which has only one target.

Finally let $F$ have row 0 prescribed. If one allowed exit returns
to the predecessor, that predecessor is a theta. Use the other exit.
Only length five with string 0002 can fail, with row 2 at the
predecessor. On this cycle change the link from the predecessor to
the end piece to the other parallel link. The theta turn still uses
contact 0, since both parallel contacts are nonzero. At the end piece
the turn changes from adjacent to nonadjacent, because the two
neighbors of its original incoming contact are nonadjacent to each
other. This gives three row 0 turns, one row 2 and one row 1, allowing
$2+2+2+6+4=16$.

Otherwise the two allowed exits go to different targets, as the
two outgoing contacts are nonadjacent to one another. They must
give both lengths three and five. Thus
$$
 v_{t-4},v_{t-3},v_{t-2},v_t,v_{t-4}
$$
is a square of pieces. Both targets are of type $F$. At $v_t$ the two
exits make row 1. At $v_{t-3}$ the turn is unchanged from the
length-five cycle, hence has row 0, 1 or 2. Every row now available
has either the row 0 weights or contains the row 1 weights.
With just one row 1 choice use $5+5+2+4=16$. With $j\ge2$ row 1
choices the attainable sums include $[8+j,20-j]$, since the $j$
unit increments bridge the remaining gaps of three. This interval
contains sixteen, giving the final contradiction.

Run both checks from the repository root.

~~~sh
python3 research/boundary010/patch/check.py
python3 research/boundary010/shell/mixed.py
~~~

The proof is written with exact finite arithmetic checks. It leaves
open vertices uncovered by pentagons and the high-degree case with
overlapping pentagons.
