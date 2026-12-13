# Linked twelve-cycles without a girth condition

**Theorem.** Consider a finite nonempty collection of disjoint simple
twelve-cycles in a simple graph. Call them blocks and select links
(edges joining different blocks). For any two selected links joining
the same block pair, the circular distances between their contacts
must be at least five on **both** blocks. Every vertex on every block
has at least one selected link, except that on one starting block a
single link suffices. Then the graph contains a simple cycle of length
$2^k$ for some $k\ge2$.

This removes the triangle-free hypothesis on the graph of blocks
from [the earlier theorem](../../boundary011/THREE_BLOCKS.md) and
permits parallel links. There is no girth, regularity, spanning or
inducedness hypothesis on the ambient graph. Chords and unused edges
are harmless. The proof is computer-assisted and uses
[check.py](check.py) and [cluster.cpp](cluster.cpp).

**Corollary.** A nonempty finite simple graph of girth at least
twelve, with a spanning twelve-cycle factor and total degree deficit
$\sum_v(3-\deg v)_+\le1$, contains a simple dyadic cycle.

Indeed, there are no chords and every vertex except at most one
has a link. Use the block with an exceptional vertex as start if
needed. For any parallel pair the two shorter contact distances
must sum to at least ten by girth. The only possibility with one
distance below five is $(4,6)$ in either order. The longer arc of
length eight, the opposite arc of length six and both links then
give a simple sixteen-cycle.

## Reduction of parallel links

Assume throughout that no simple dyadic cycle exists. For each block
pair there are at most two links because three contact separations
of at least five do not fit around a twelve-cycle. Two distances
of five give a sixteen-cycle using the two longer arcs. Thus the
possible parallel types are $(5,6),(6,5),(6,6)$. With two links
closing a ring on just two blocks, only $(6,6)$ has even parity.

## A longest path with ten departures

For an arrival and a departure in a block let $d$ be the shorter
circular distance. With one link included, the available lengths
are $1+d,13-d$ when $d>0$ and just $1$ when $d=0$. For a simple
ring of blocks each choice gives a simple cycle. Each local arc
is simple and vertices in distinct blocks are disjoint. All
cycles on that ring have the same parity. Assign each link the
parity of one plus the colors of its endpoints under fixed
alternating two-colorings of all blocks. The sum of these parities
is the parity of the cycle.

Start at the designated block and take a longest path of distinct
blocks following the links. Constrain the turns at the internal
blocks at indices $1,2,\ldots$ in the path by the periodic rule
$$
                 T,\quad 1,\quad T,\quad 3,\qquad
                 T=\{1,2,3,4,5\}.
$$
An endpoint has no turn constraint until departure. At least one
link is possible. Take the last block of type $T$ on this path,
counting the endpoint according to the next turn it would have to
take. Call the chosen block the pivot and the distance prescribed
immediately after it $t\in\{1,3\}$. Discard the possible last block
after the pivot. Number the pivot corners cyclically with its
arrival at zero. For each of the ten corners $1,\ldots,5,7,\ldots,11$
take one selected link.

* A link back to the prefix gives one **direct return** with weight
  two. At the immediate predecessor this requires a second
  link. Its pivot distance must be five and the other distance
  six, so this case is always odd.
* A link to a block outside the prefix gives a **child**. In this
  case the pivot was penultimate, since otherwise we could extend
  a longest path. By using this child we have another longest path.
  Take one link at each of the child's two corners at distance $t$
  from arrival. Both links must give returns to the prefix by
  maximality. Neither can go to the pivot since $t<5$. If two
  pivot exits lead to the same child, choose a single outgoing link
  at any child corner used by both. These **child returns** have
  weight one each.

Different returns may have common targets and even common target
corners. Each pivot corner contributes weight two, so the total
weight is twenty. The weight counts departures and is unrelated
to the length of the lifted cycle.

## Parities to be compared

A return closes the part of the prefix from its target to the pivot,
possibly via a child. Color the return even or odd by the parity of
this simple ring. First compare two returns of the same parity
that do **not** enter the same child from two different pivot
corners. This gives an **even** ring. The common part of the prefix
cancels in the sum of the link parities. For siblings (the two
returns from a single pivot corner) the link to their child also
cancels. The remaining links form a simple ring. For different
branches it runs via the pivot, with zero, one or two children
and the prefix between the targets. For siblings the child alone
connects the targets off that prefix segment. Equal targets give
just one target turn. Direct links to the same target, or siblings
returning to the same target, give a two-block ring, which as
above must use two antipodal contact pairs.

Index the targets backwards from the pivot, whose index in these
coordinates is zero. Use $x$ for the distance of a target in links
along the prefix. The following lists specify the turns.

* A single return has $x+h$ consecutive prescribed turns and one
  arbitrary turn at its target, where $h=0$ for direct and $h=1$
  for a child return.
* In a comparison with gap $g=|x-y|>0$ there are $g-1$ consecutive
  prescribed turns and two target turns. If $g=0$ there is just
  one target turn and no prescribed interior.
* Add the circular distance between the pivot exit corners and
  one turn $t$ per child used. For siblings replace this whole
  addition by the turn $2t$ in the common child.

## Two pivot links to the same child

Let $d$ be the distance of the two pivot departures and $b$ the
distance of the corresponding arrivals on that child. Compare
one return from each of these branches, of the **same** parity.

**Antipodal case.** If $d=b=6$, the pivot-child pair alone has
even parity. Therefore the comparison after canceling this pair
still has even parity. This leaves the path between the return
targets and the connection through the child. For $t=1$ the
distance between the two child exits is four or six. For $t=3$
it is six unless the exits coincide. Use this distance alone as
the extra turn, imposing the two-block restriction if applicable.
If the exits coincide, both returns use the same outgoing link,
so we allow the pair without any test when both target and contact
agree.

**Asymmetric case.** Now $d+b=11$. The two child exits must be
distinct. Otherwise the same outgoing link was chosen, and the
returns would differ by an odd pivot-child pair. Hence if the
targets coincide the target contacts must be at distance at least
five. For different targets use the usual segment between them.

One can join the two arrivals to the two exits by **vertex-disjoint**
arcs within the child, permitting either pairing. Include the pivot
turn of distance $d$, the prefix segment and the target turns,
and the four links to and from the child. The result is one simple
cycle. Indeed the pivot arc and the path between the target contacts
are on disjoint blocks, and the two arcs in the child join their
ends across these two pieces. Either pairing does this. The
contact colors give the same parity for both pairings, so the
cycle length is even. The following list gives the total number
of vertices on the two chosen child arcs, including all four
endpoints.

* If $t=1$ take the two one-edge arcs, contributing four.
* If $t=3,b=6$ the two shortest arcs are disjoint since the exits
  are distinct. They contribute eight.
* If $t=3,b=5$ number the arrivals zero and five. The exits are
  respectively three or nine, and two or eight. The shortest
  arcs are disjoint except for exits three and two. In that case
  take the arcs from zero to two and five to three. Thus use
  either eight or six as the fixed contribution.

There is also a bound on how far these returns can reach.
For each outgoing link, either entry into the child gives a
simple single return, whether or not it follows the schedule.
The two options have opposite parity since they differ by the
odd pivot-child pair. For the even option the $x-1$ turns inside
the prefix are prescribed, the pivot has distance in $T$, the
child distance is between one and six, and the target has an
arbitrary turn. The original child turn is $t$, and an alternate
turn has distance in $\{2,3,4,5,6\}$ since $b\ge5$. The next
calculation shows that neither of the two target positions in
this asymmetric case can exceed twelve.

Every even ring in these tests must fail to attain a dyadic
length. The checks only demand a failure for the contributions
that are actually available, including the fixed child
contribution in the asymmetric comparison. It is enough to allow
any of the applicable failure types for each pair separately.
There is no need to identify the same children consistently
across all pair tests in this relaxation.

## Finite bounds on the positions

Let $L,U$ denote the minimum and maximum sums of the contributions.
For positive distance $d$ the contribution to $U-2L$ is $11-3d$.
A zero turn contributes $-1$. A full prescribed period contributes
at least $2$, and a leftover part costs at most six. Outside this
segment at most three arbitrary turns cost at most seven each.
Any extra turns of distance $t$ have positive contribution.

For at least 56 consecutive prescribed turns we have $U-2L\ge1$.
The increments in units of two are $6-d$ for $d>0$ and zero
otherwise. Four turns of distance five already give every
increment from zero to four. Adding any of the other increments
then preserves a full interval. If there are fewer than four fives,
at least 25 flexible turns improve the lower bound on $U-2L$ by
three apiece. Four increments of three and four of five realize
every integer from eight through 24, as is seen by taking zero
through four fives and then adding multiples of three from zero
through twelve. Inserting the remaining increments, of size at
most five, preserves a full interval with loss eight at each end.
Thus even in this second case every even length from $L+16$ to
$U-16$ is attained when the ring is even. The upper endpoint
is at least twice the lower, so both cases give a dyadic cycle.

For shorter segments, `long_checks` in [the checker](check.py)
enumerates the four starting phases. Only the multiset of turns
matters for the sumset, so it records the fixed counts of ones
and threes and takes all nondecreasing lists of flexible choices.
It checks the following conclusions.

1. A single even return has $x+h\le6$. Check seven through 55
   prescribed turns, adding any one target distance.
2. An alternate even return as above has $x-1<12$. Check
   twelve through 55 prescribed turns, adding a pivot turn in
   $T$, a child turn from two to six and any target turn. If
   the original return was even, item 1 already bounds $x$.
   Thus a comparison in the asymmetric case always has gap
   at most twelve. The fixed two-arc test is only needed for
   these bounded gaps.
3. Every other same-parity pair has gap at most twelve, **except** possibly
   for gap 24 with the following interior word. Check twelve
   through 55 prescribed interior turns and add the listed three,
   four or five outside turns, with arbitrary target distances.
   The only exceptional interior multisets have 23 turns and
   minimum sum 105 or 106. In 23 turns the maximum such minimum
   sum is $12\cdot6+6\cdot4+5\cdot2=106$. The interior must
   therefore start at a flexible position followed by a three
   and end at a flexible position. The other possibilities have
   either one fewer three in favor of a one or only eleven
   flexible positions, losing at least two. Every flexible turn
   is five, except possibly one four. This gives thirteen words.

The bit at $1024-u$ represents an attainable prescribed sum $u$.
The bit at $v$ of the right shift by $1024-p$ thus tests whether
$u+v=p$. Take the union over powers from four to 1024.
All sums use at most 60 blocks. A first test uses only the minimum
extra contributions of matching parity. If these do not suffice
the checker tests intersections with the full extra sumsets.

## Comparing the two weight vectors

Record a return by its pivot exit corner $i$, its child indicator
$h$, its target position $x$ and its target contact $a$.
At an interior position put the forward contact toward the pivot
at zero and the backward contact at the prescribed distance
in the positive direction, using reflection if needed. For
two distinct targets the nearer turn is the distance from its
contact to the backward contact. The farther turn is the distance
from its contact to zero. For equal targets use the distance
between the contacts. A single return uses the distance to zero.

A vector of twelve entries sums the return weights at each pivot
corner. No entry may exceed two. The vectors for the even and odd
returns must sum to two on each of the ten exits and zero at zero
and six.

**Even vectors.** The first six turns preceding the pivot have
distances $4-t,a,t,b,4-t,c$ in reverse order, with $a,b,c\in T$.
Only the first five can be interior turns in the tests. Shorter
prefixes may be padded arbitrarily since the farthest actual target
never needs a turn beyond it. Enumerate $a,b$, the ten exits,
both child indicators and $2-h\le x\le6-h$. At each target try all
twelve contacts and require an even failure of the single ring.
Generate subsets in increasing array order, testing every pair and
the entry bound. This gives total even weight at most eight.
Consequently the odd weight is at least twelve.

There is one more check at $t=1$. Each of the thirty layouts of
even weight eight consists of four direct returns. For each, build
the graph of the pivot, the actual prefix to the farthest target,
the prefix links and the four specified returns. A depth-first
search finds a 32-cycle in each graph. The checker verifies all
32 adjacencies including closure and checks that the 32 vertices
are distinct. The prefix uses disjoint labeled blocks and the
specified contacts, so each witness is valid in the ambient graph.
The even weight at $t=1$ is therefore at most seven.

**Odd vectors.** Only comparisons are needed, so translate the
nearest target to position zero. Enumerate all gaps from there
to the farthest target from zero through twelve and the exceptional
gap 24. For each gap enumerate the prescribed interior words
including **all orders** of flexible choices. The thirteen
exceptional words are inserted separately. Choose one return
at each extreme, or two distinct returns if all targets coincide.
This is possible since at least six returns are required.

[The C++ search](cluster.cpp) rotates and reflects the pivot so
the two chosen exits are zero and $j$ for $0\le j\le6$. An initial
$j=0$ is allowed for siblings. These labels are temporary, so all
twelve pivot corners are allowed in the search. For a positive
span, put the only needed prefix contact at each extreme at zero
and reflect that target to put the chosen return angle in $0$ to
$6$. At span zero put the first return contact at zero and the
second at any distance from zero to six. At all other returns
allow all twelve contact positions, including at the extremes.

The search uses the same pair tests. When no extreme pair works,
permuting the interior cannot improve this extreme comparison,
so its multiset is cached. Otherwise try every additional event
compatible with the extremes and generate subsets in increasing
array order. At each addition retain only candidates compatible
with the added event, and impose the entry bound. A branch is
discarded when even adding two per remaining event could not
reach twelve. No resulting weight exceeds thirteen.

The independent searches allow extra choices. In particular, the
odd search ignores which phase the pivot had, and the two searches
do not have to use the same prefix. Every actual pair of vectors
must still be represented. The driver tries all rotations and
reflections of each odd vector against the even vectors.

| Child distance | Even weight 7 | Even weight 8 | Odd weight 12 | Odd weight 13 | Complementary pairs |
|---|---:|---:|---:|---:|---:|
| 1 | 16 | 0 | 86 | 4 | 0 |
| 3 | 20 | 4 | 87 | 0 | 0 |

The counts are of distinct stored vectors before the driver tries
the symmetries. There is no possible joint choice, a contradiction.
This proves the theorem.

Run `python3 research/boundary012/block/check.py` from the repository
root with Python 3 and a C++17 compiler. The check is deterministic
and compiles the odd-vector search in a temporary directory.
