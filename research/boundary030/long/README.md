# Circuits through merged blocks and all large orders

Use the [four blocks](../doubles/README.md) O, T, B and U. Assume
a nonempty finite simple cubic graph of girth ten with no simple
dyadic cycle. The faces are all ten-cycles, they cover every edge
at most three times and at least once, every vertex has a missing
turn, and no face has two wide runs. The pieces O and T therefore
partition the faces. After merging the double links, the graph
$J$ of blocks is simple with degrees 5, 7 and 10. Its links are
vertex-disjoint shared edges called marks. Every mark is paired
with one on another block. On O, T and B fix alternating binary
colors. B permits these since the double links agree in parity.
The sign of a link is the difference of colors at either endpoint.

Call a circuit eligible if it contains U or has even sign sum.
At least one exists in each component. Indeed assign arbitrary
edge signs at U and take a theta from the end of a longest path
using three earlier neighbors. Two of its routes have equal sign
sum. Choose a shortest eligible circuit $C$ and let $m$ be its order.

**Theorem (with finite length calculations).** $m$ cannot be nine
or greater. For $5\le m\le8$, neither B nor U occurs on $C$.
The [smaller O/T calculation](../lengths/README.md) handles the
remaining cases of orders five to eight.

## Meeting restrictions

We use the [signed path argument](../../boundary028/rails/README.md#a-short-balanced-circuit-is-necessary).
Choose signs at U making $C$ balanced, then switch so that every
edge of $C$ has sign zero. Every circuit shorter than $m$ has
odd sum and avoids U. Thus every chord has sum one and at most
one chord is possible for $m\ge5$. For two chords with alternating
ends the two balanced circuits using both chords have total length
$m+4<2m$. For nonalternating ends replace the two disjoint arcs
between the respective ends without another end internally.
They have length at least two each. This also works for a common
end by taking the two arcs in opposite directions. If $C$ contains
U it has no chord, since one of the shorter circuits would contain U.

An exterior block is fresh at a circuit block if it meets no
other block of $C$. A two-step path through a nonfresh neighbor
of a block $u$ on $C$ back to a different circuit block has sign
one, by closing along a shorter arc. The endpoints of any two
such paths starting at $u$ via different neighbors must be
different, by the balanced square exclusion from minimality.
They are separated along $C-u$ by at least $m-4$ edges, by taking
the circuit with both paths. Since this remaining path has length
$m-2$, there are at most three such neighbors when $m=6$ and
at most two for $m\ge7$. At a U block **all** outside neighbors
are fresh when $m\ge5$, and none are adjacent to one another.
The shorter closure or triangle would contain U.

## Paths and lengths

At each block take a simple path from one scheduled mark to the
next, avoiding both of their unused endpoints. Join consecutive
paths by a common endpoint or by traversing the mark. Each spare
mark touched is traversed in full since its ends have degree two
in the block. With a chord it suffices to avoid its mark at one
protected end $p$. These choices give simple cycles in the
original graph, because distinct nonconsecutive blocks have no
other meetings. A length at most ten is impossible. The path in
each block contains an unshared edge since the marks have disjoint
endpoints. Every ten-cycle belongs to a block, so cannot use such
edges of two blocks.

On a circuit avoiding U all lengths are even by balance. Each U
permits either parity of $x+y+d$ where $x,y$ index the ends in
the two marks and $d$ is the path length. Thus even lifts can
be sought even after other positions have been fixed if one U
is left free.

Run `python3 -B research/boundary030/long/check.py`. The checker
imports the explicit blocks from [the double-link test](../doubles/check.py).
For every ordered pair of distinct marks, `routes` traverses every
simple path just described, from both possible starting ends.
It records every additional mark used. The following local facts
are tested in `local`.

* Away from U we can protect any specified extra mark with a
  path of length at most seven.
* At least three spare marks are each available on some path of
  length at most eleven. These need not be the same path.
* Given the preceding endpoint, one can choose a path costing
  at most six including the incoming join, or eight at U.
  At U a path of length between 20 and 27 is also available.
* For a detour entering at one mark there is always a ten-cycle
  through it. At least four other marks each lie with it on a
  cycle of length 10, 14 or 18. Either an 18-cycle contains the
  incoming mark, or at least three exits each lie on a ten-cycle
  with that mark. To test this, `cycles` enumerates simple paths
  between its ends, excluding the edge itself, then adds the edge.

## Successive detours

For $m\ge7$ start at a block $u$ of $C$ not incident to the
possible chord. Among three marks from the eleven-edge bound
one leads to a fresh neighbor $z_1$. Force that mark in the
path at $u$. Its replacement by the other nine edges of a
ten-cycle in $z_1$ gives a simple cycle longer by eight.

An increase of sixteen is also available. If there is no
18-cycle through the incoming edge of $z_1$, try the three exits
from the ten-cycle test. If all their neighbors meet $C$, the
three routes of length three from $u$ via $z_1$ back to $C$ have
sum one, by $3+\lfloor m/2\rfloor<m$. This includes a return
to $u$. Their endpoints must be pairwise at cyclic distance at
least $m-4$, by closing two of the routes from $z_1$. This
contradicts $3(m-4)>m$. So at one exit a second replacement by
nine edges is possible, through a new block avoiding $C$.

Now assume $m\ge9$. Continue to a longest induced chain of blocks
$u,z_1,\ldots,z_k$ with no further meetings with $C$. At each
step require that the incoming and outgoing mark lie on a common
cycle of length 10, 14 or 18. There are at least four possible
exits. If $k\le m-4$, all four neighbors at the last block must
have a further edge to $C$ or the earlier chain, or we could extend.

At most one has such an edge to the earlier chain off $C$.
Two routes back give a theta using the chain up to the earlier
target and both routes, with at most $k-1+4<m$ edges, including
when their targets coincide. Two of its three paths have equal
sign sum. Hence at least three neighbors give two-edge routes
back to $C$. Every pair of these routes must have sum one since
$4+\lfloor m/2\rfloor<m$, also for coincident ends. This is
impossible. Thus $k\ge m-3$.

Use the selected cycles on the chain successively, each time
replacing the incoming edge by the rest of the cycle and
retaining the outgoing edge. Each step adds 8, 12 or 16.
At every step we can instead stop with an increase of eight
using a ten-cycle. All replacements preserve simplicity by the
induced chain property. Consequently the set of available
increments consists of multiples of four and contains a sequence
from zero to at least $8(m-3)$ with gaps at most eight. In
particular if two initial lengths $L,L+4$ with $4\mid L$ are
available with the same start, **every multiple of four** from
$L$ through $L+8m-20$ is available. Different initial paths
can use the same chain independently.

## Segment calculation

For a free segment with both outside endpoints fixed include
both boundary joins. Store two bit sets indexed by the last
endpoint bit. Bit $l$ means length $l$. Initially only one bit
at length zero is present. At each new position, try all ordered
scheduled marks and both relative orientations of the incoming
join. If the previous sets are $A,B$, the sets at entry are
$A\cup(B+1),B\cup(A+1)$ up to interchange. For every path of
length $d$ from entry $x$ to exit $y$, include the entry set
translated by $d$ in the new set for $y$. This is `advance`.
Finally include the unused boundary join in either orientation.

After each position discard supersets componentwise, allowing
swapping the bits because either next orientation is tested.
All updates preserve inclusion. The tests for O,T,B only
consider a final sum with the parity of the required lift.
Pruning preserves this parity because all lengths after fixing
the boundary bits have the same parity for each word of these
blocks and the retained set is nonempty. For a free U the tests
require the desired lengths unconditionally.

### Orders five through eight

* With B and no U, choose $p$ protecting the chord if needed,
  leaving some B free. At order five fix just $p$ with length
  at most seven. For order six do the same, allowing one
  additional eight at the free B whenever a chosen path uses
  at least five spare marks. Indeed at most one can be the chord
  and at most three have nonfresh neighbors. At orders seven
  and eight also fix an adjacent $u$ with a starting mark,
  still leaving B free. The two fixed paths and intervening
  join cost at most 19. Allow increments zero, eight and sixteen.
  In `with_b` use reversal to put the distinguished free B in
  the first half of the segment, with the middle allowed. All
  tests give a forbidden length.
* With U at orders five through seven reserve U and the next
  two positions. Fill the rest successively for a cost at most
  $8(m-3)\le32$, excluding both joins into the reserved segment.
  Each additional mark on the path in U can be replaced
  independently, by freshness and pairwise nonadjacency. The
  checker tests all translations from 1 to 32 with all these
  extra eights. At order eight take $u$ next to the distinguished
  U and force the start, leaving seven free positions beginning
  with U. Test all fixed costs through eleven with increments
  zero, eight and sixteen.

### All larger orders

Without U fix $p,u$ as above. Reserve six consecutive free
positions at one end of the remaining segment. Fill the others
greedily for cost at most six each including the entry join.
For the six reserved positions `bound` verifies that for either
available residue modulo four we can take two lengths four
apart, the smaller at most 39. Therefore we obtain $L,L+4$
with $4\mid L$ and
$$
                     L\le19+6(m-8)+39=6m+10 .
$$
For $m=9$ this is at most 64, so either we are done or
$L\le60$. For $m\ge10$ rounding down to a multiple of four
gives $L\le8m-12$. The least power $P$ at least $L$ satisfies
$P-L\le L-8$ if $P>L$ since $P/2\le L-4$. The chain suffices.

With U, force the start at $u$ just before a distinguished U.
At order nine use six free positions beginning there, and
fill the two others toward the reserved segment from $u$ on the
other side. The fixed cost is at most $11+16=27$. The order-nine
test gives a direct hit or $L,L+4$ spanning a power with the
available extra $8m-20=52$ from $L$.

For $m\ge10$ reserve the first **three** positions starting with
U. The calculation supplies a pair in any residue modulo four
with smaller length at most 33. Let $s$ count U among the
$m-4$ greedily filled positions. Including the fixed start we get
$$
         L\le11+6(m-4)+2s+33=6m+20+2s\le8m+12 .
$$
Suppose the least power $P=2Q\ge L$ is out of reach. Then
$Q+4\le L$ and $P-L>8m-20$, so $8m-16<Q\le8m+8$. Thus
$Q\ge128$, $m\ge15$, and $Q$ is one of $8m-8,8m,8m+8$.
It follows that $s\ge5$. Indeed $Q\ge8m-8$ gives $s\ge m-12$,
and for $m=15,16$ use $Q\ge128$ directly.

At five of those U positions successively use the longer paths
of lengths 20 through 27. Recompute the reserved pair after
each change. The cost outside the reserved segment rises by
at least $5(20-8-1)=55$ in total. The old contribution charged
to any changed position was at most eight including its entry
join, and the adjacent exit join can lose at most one further
unit. The smaller reserved length stays between 3 and 33.
The final lower member is therefore at least $L+25\ge Q+29$,
above $P-8m+20\le Q+28$. In any one change the lower member
increases by at most $27+2+30=59<8m-20$. At the first crossing
of $P-8m+20$ the chain consequently reaches $P$. This proves
the theorem.
