# Orders five through eight on ordinary and theta blocks

Use the [block graph and hypotheses](../long/README.md). Its
vertices have types O, T, B and U and it is simple. A circuit
is eligible if it contains U or has even sign sum. In this note
$C$ is a shortest eligible circuit, of order $m$ between five and
eight, **using only O and T**. Its exterior neighbors may have
any of the four types.

**Theorem (finite checks).** Such a $C$ is impossible. We find
a simple cycle of length at most ten using more than one block,
or a simple cycle of length 16, 32 or 64. Both conclusions
contradict the hypotheses.

Run from the repository root

~~~sh
g++ -std=c++17 -O3 -Wall -Wextra -pedantic research/boundary030/lengths/check.cpp -o /tmp/lengths30
/tmp/lengths30
python3 -B research/boundary030/lengths/seven.py
~~~

## Geometry of the alternatives

Use the [meeting restrictions](../long/README.md#meeting-restrictions)
and [simple paths](../long/README.md#paths-and-lengths) there. Give
the edges of $C$ sign zero by switching. There is at most one
chord. Every exterior block meets at most two positions of $C$.
Indeed any two incident edges from the block to $C$ have opposite
signs, since their two-step route must have sum one. Signs at U
can be arbitrary, since shorter circuits also avoid U. Two
different exterior blocks cannot meet the same pair of positions
since that would give a balanced square.

At a position $i$, call an exterior block fresh if it meets $C$
only at $i$. Each nonfresh neighbor gives a two-step route back
to $C$. Two such routes from $i$ have distinct ends separated
along $C-i$ by at least $m-4$, by using both routes and the
intervening arc. Thus there are at most three nonfresh neighbors
at $m=6$, and at most two at $m=7,8$.

If $i$ is incident to a chord $ij$, each two-step return at $i$
must end at distance at least $m-3$ from $j$ along $C-i$. Indeed
its sign and that of the chord are both one, and their closure
with the intervening arc is balanced. This includes a return to
$j$ with zero-length arc. Number the positions beginning at $i=0$
so $2\le j\le m-2$. The distance condition leaves only $m-1$
when $j=2$, only 1 when $j=m-2$, and no return otherwise.

Take a simple path between the two scheduled marks of each
block, starting and ending on one endpoint each and avoiding
both unused endpoints. At each join take the shared edge if
needed. Every other mark touched is traversed in full. Exclude
choices using both marks of a chord. Thus the paths and joins
give a simple cycle, called a lift. Its length is even. We call
a length at most ten or equal to 16, 32 or 64 a direct hit.
In particular a ten-cycle is impossible since each ten-cycle
lies in one block whereas the lift uses edges exclusive to
different blocks.

## Path table

An entry $(x,y,w,t)$ of the table `paths` in [check.cpp](check.cpp)
specifies the incoming and outgoing end bits, the length of a path,
and the mask of additional marks traversed. A join from $(x,y)$
to $(x',y')$ costs $y\mathbin{\rm xor}x'\mathbin{\rm xor}b$,
with twist $b$ independently tried in both ways. Relabeling
the ends of either mark only changes a twist. The marks other
than the two scheduled ones may be renamed freely.

The [Python checker](seven.py) reads this table directly. It
builds O as a ten-cycle with alternate edges marked and T as
three paths of lengths 3, 7, 7 with the middle edge marked on
the short path and edges 2, 4, 6 marked on each long path.
For all $5\cdot4+7\cdot6=62$ ordered pairs of scheduled marks it
deletes those edges and follows simple paths from either starting
end, forbidding the other starting end and stopping on reaching
either far end. It makes a shortest path use end bits zero and
sorts the rows by the end bits and lengths. These triples are
distinct within a type. Each extra mark now has a column of bits
indicating which paths use it. Sorting these nonzero columns
accounts for mark renaming. The 13 resulting types are precisely
the ones in the C++ table. In particular an ordinary position
has alternatives of lengths 1 and 7 or 3 and 5.

One can always avoid a specified spare mark with cost at most
seven. A minimum cost of seven occurs only for the types having
path lengths $4,7,8,11$. Without that restriction the minimum
is at most six. These bounds are also checked in `verify`.

## Orders five and six

### Enumerating the words

Use position zero as an anchor, at an end of the chord if present.
Take a shortest path avoiding its chord mark, or just a shortest
path without a chord. Let its cost be $s$.

For each $1\le s\le7$ first look for direct hits using this
fixed anchor path. Grow two words from the anchor in opposite
directions, of lengths two and $m-3$. Each position in each
word takes one of the 13 types and one of two incoming twists.
Use bit zero at the anchor on both sides, adjusting the twists
when restituting its original end labels. To extend a word,
maintain two length sets $P,Q$ indexed by the final bit,
initially $\{0\},\varnothing$. For incoming twist zero, the
costs through the next join are
$$
            P\cup(Q+1),\qquad Q\cup(P+1).
$$
Interchange them for twist one. For each path add its length to
the corresponding set and accumulate by the outgoing bit. Each
word position costs at most 14 including its preceding join.
The words have at most three positions so the length sets fit
in 64 bits.

The two words end at a common join. Exactly one choice of this
last twist gives even total length. All lifts have the same
parity for fixed twists since both kinds of blocks are bipartite.
Both zero-end sets are nonempty, so `main` uses their least
members together with $s$ to choose that twist. The function
`forbid` computes all costs on the other word that would give a
direct hit with some cost on the first and this last join.
These hits are always simple because the anchor avoids the
chord. No further check of these words is needed.

For the remaining words `test` tries each anchor type and every
choice of chord mark, also allowing no chord. Retain cases with
the specified $s$ and restore the two anchor twists. Read the
second word backwards, interchanging incoming and outgoing
bits. This enumerates every circular assignment, possibly many
times. No restriction is placed on which mark roles can be
matched across blocks. Such relaxation is harmless since all
realizable assignments are included.

Try **all** paths at the anchor again. Record the intersection
of the sets of used marks over all direct hits, since any chord
must have both its marks there to obstruct all hits. Also record
all lifts of lengths 24, 48 and 56. Marks use seven bits per
position. Try every possible second chord mark at a nonadjacent
position, discarding a lift exactly when it uses both marks of
the chord. Neither chord mark is available for an exterior
detour.

### One replacement

For lengths 24 and 56, a single exterior block meeting the lift
at just one mark gives a contradiction. Use any ten-cycle in
that block through the mark, replacing the edge by the other
nine, to obtain a simple 32- or 64-cycle. There is such a
ten-cycle at every mark in all four block types.

Group the spare nonchord marks by their signatures, the lists of
these lifts using them. Each nonempty signature must occur an
even number of times. Indeed each appearing mark must be paired
via an exterior block to another mark with the same signature.
At a position with $r$ such marks they must lead to $r$ distinct
other positions since two exterior blocks cannot meet the same
two positions. Thus the number of positions supporting this
signature must exceed $r$. In `one_detour` these tests also use
the fact that signatures restricted to any prefix still have to
pair. At each new lift split the previous groups by membership
in this lift and add the class of newly visited marks. An odd
intersection with a previous group already suffices to reject.

### Two simultaneous replacements

Only at order six are there unresolved cases. For each remaining
placement use all allowed lifts of length 48, say $N$ of them.
Let $V$ be the total number of visits to spare nonchord marks.
A visit contributes one exterior block meeting the lift at
exactly one mark, except when two visited marks on the same lift
share the same exterior neighbor.

For each possible pair of positions $i,j$, let $a_{ij}$ be
the largest number of lifts in this list simultaneously
visiting a specified mark at $i$ and a specified mark at $j$.
Take zero if the chord-end distance condition above forbids
a two-step route between them. At most one exterior block
joins the positions. At each $i$ at most three $j$ can
actually arise. Consequently if $A_i$ sums the three largest
such entries in row $i$ (padding by zeros), the total number
of single meetings is at least
$$
                           V-\sum_i A_i .
$$
This subtracts both ends of every possible double meeting.
The check `two_detours` finds the bound strictly greater than
$3N$ in every unresolved case. Thus on some lift at least
four exterior blocks each meet it in just one mark.

They cannot be pairwise adjacent. A clique of four in the signed
block graph has a theta on at most five edges, giving a shorter
eligible circuit. Take two nonadjacent ones. Their ten-cycles
give disjoint replacements with fresh interiors, hence a simple
cycle of length $48+8+8=64$.

| Order | Anchor tests after first filter | Of these without chord | Choices requiring the two-detour test |
|---|---:|---:|---:|
| 5 | 42,086 | 7,628 | 0 |
| 6 | 263,733 | 31,441 | 10,704 |

The last column counts choices after specifying the other chord
mark when applicable.

## Orders seven and eight

Here a lift of length 24, 48 or 56 using any mark to a fresh
neighbor suffices. Use the
[successive detours](../long/README.md#successive-detours)
for increases of eight or sixteen. Once the mark has a fresh
neighbor this works also at a chord endpoint. In fact the first
replacement is always available, and the second increase is
either a single 18-cycle replacement or two successive ten-cycle
replacements. In the latter case if all three compatible exits
from the first neighbor have their next neighbors meeting $C$,
the three routes back of length three have sum one by minimality,
as $3+\lfloor m/2\rfloor<m$. The three end positions must
therefore be separated cyclically by at least $m-4$ using the
two-step returns from the first neighbor. This contradicts
$3(m-4)>m$. These facts include exterior blocks of types B and U.

### Cost at most six

With a chord choose as anchor $p$ the endpoint with smaller
minimum cost avoiding its chord mark, and fix that path.
For the moment assume its cost $s$ is at most six. Without a
chord choose any anchor with a shortest path.

Suppose some position other than the chord ends is not an
ordinary piece with gaps 3 and 5. Use this position as $u$.
In the chordless case choose the anchor distinct from $u$.
The checker proves there is a direct hit or at least three
distinct spare marks at $u$ each available on some lift of
length 24, 48 or 56. Since at most two lead to nonfresh
neighbors, one of these lifts works.

Here is the finite argument tested by `arbitrary` in `seven.py`.
The two strings from $p$ to $u$ have $j,n-j$ interior positions,
$n=m-2$ and $0\le j\le n/2$ after choosing the direction.
For each string independently use the two length sets as in
the word enumeration, including the final join at $u$ by the
same rule. They count all costs other than the two fixed
positions. For each pair of end bits $x,y$ at $u$ take all sums
from the corresponding sets. A path of length $w$ there adds
$s+w$ to those sums. Keep only even total parity. The checker
simultaneously tests all $1\le s\le6$ by representing the
successful translations by bits, separately for direct hits and
the three lengths permitting a detour. Take the union of the
marks on paths working for a detour when no direct hit exists.

A state whose two sets contain those of another can be dropped.
Every extension and closure preserves inclusion. The end sets
can also be interchanged before this test since both twists at
the next join are tested. After closing a string, both orders
are again tried, corresponding to the possible final twists.
The retained subsets are nonempty at closure so parity is
unchanged. Thus a successful test on every retained pair proves
the claim. The numbers of retained closed states for string
lengths zero through six are
$$
                      1,13,67,233,321,142,30 .
$$

### Cost seven

Now both chord ends must have one of the types with path
lengths $4,7,8,11$. Fix the avoiding path of length seven at
one of them. Choose the next position as $u$. It is not a
chord end. In the string of $m-2$ remaining positions try the
other special type at each possible location, allowing both
orientations. All other positions are arbitrary. After the
same subset tests, `close` checks every type of $u$ and both
twists on the single join between $u$ and $p$. In the absence
of a direct hit, **every** spare mark at $u$ can be used at
one of the three detour lengths. This suffices by the same
fresh-neighbor argument.

### The ordinary remainder

All positions other than the chord ends now have to be ordinary
with gaps 3 and 5. In `ordinary` in `check.cpp` try all placements
of a possible chord up to rotating an endpoint to zero and using
the direction giving the shorter separation. Try every type of
each endpoint, every choice of the two marks of the chord and
all twists with even parity. Also try the case with no chord.
Traverse all path choices avoiding simultaneous use of the
chord marks. If no direct hit occurs, take the union of all
spare nonchord marks used by lifts of lengths 24, 48 and 56.
The resulting count at some position always exceeds the bound
on nonfresh neighbors there. The checker uses two as the bound
at ordinary positions and zero or one as established above at
chord ends.

| Order | Cases | Needing detours |
|---|---:|---:|
| 7 | 476,352 | 0 |
| 8 | 1,428,992 | 25,006 |

This exhausts the stated orders without making any assumption
on the absence of shorter unbalanced circuits.
