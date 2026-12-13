# What a 17-link circuit forces in its surroundings

Use the [four-position system](../../boundary020/four/README.md).
The graph $J$ of two-edge links is simple. At every pentagon there
are four occupied positions, each used by one link. The link
interiors are disjoint and off the pentagons. Pair the four positions
$12,34$ starting after the missing position. A straight circuit
follows these pairs. Its length counts links. A repetition means a
pentagon visited twice on that circuit.

**Theorem.** Suppose the host has no simple dyadic cycle and a
straight circuit $H$ of length 17 has a repetition. Then some
**other** straight circuit meeting $H$ has at least **244 links
and 23 repetitions simultaneously**. For adjacent attachments the link bound rises to **278**.
It must have alternating
visits by the [tree theorem](../surround/TREE.md). The following
bounds depend on where the two leaves attach to the central
five-ring of $H$.

| Attachments | Repetitions on that circuit | Repetitions across other circuits meeting $H$ | Links across those circuits | Pentagons in system | Host vertices |
|---|---:|---:|---:|---:|---:|
| Nonadjacent | 23 | 94 | 805 | 411 | 2,877 |
| Adjacent | 30 | 147 | 1,311 | 664 | 4,648 |

All entries are lower bounds. The hypotheses on $J$ matter.
[Different estimates](../reduce/README.md) apply in an arbitrary
minimum-degree-three host containing just the 92-vertex subgraph.
The proof here uses [check.py](check.py) for explicit finite tests.
There is **no cutoff** on the length of an exterior path.

## A path test at all lengths

By the [17-link check](../words/README.md) and the
[pendant argument](../../boundary020/four/PENDANT.md), $H$
consists of a central ring of order five and two six-ring leaves.
Only their two joints have both pairs occupied by $H$. Each of
the other 13 pentagons has two remaining links, one at each
position of its other straight pair. Label the five central blocks
$0,1,2,3,4$ in cyclic order with joints $0,b$, for $b=1$ or 2.
The leaves in order are $(0,5,6,7,8,9)$ and $(b,10,11,12,13,14)$.
At a joint fix the incoming and outgoing positions to be $1,4$
on the center and $2,3$ on the leaf. We can orient each leaf
independently. At a free block take the incoming and outgoing
positions of $H$ to be $1,2$, using a reflection if needed.
Thus the complementary pair is $34$ or $45$. The vertex in
position $j$ of block $i$ has number $5i+j-1$. This covers
both possible shapes and all orderings of contacts.

Let $x,y$ be two remaining positions, on distinct free blocks
or forming a complementary pair on one. Let $D$ be the lengths
of simple paths between these vertices in the 92-vertex subgraph.
The function `lengths` uses depth-first traversal, suppressing the
three internal vertices of the long arc from position 1 to 2 on
each free pentagon away from the endpoints. Each such internal
vertex has degree two in the subgraph. If the path uses the
short edge, it can independently take the long arc instead,
adding three. Thus all recorded lengths are realized by simple
paths. Extra edges in the host do not affect them.

Consider any simple path in $J$ between the contact blocks using
$t$ links outside $H$, with all internal blocks outside $H$.
When both ends are on one block take instead a simple ring,
so $t\ge3$. The end links use positions $x,y$. Let $f$ count
internal turns at nonadjacent positions. The exterior paths
including these links have lengths
$$
              3t-1+f+3j+y',\qquad
         0\le j\le t-1-f,\quad 0\le y'\le f.
$$
Indeed there are $t-1$ internal pentagons with arc costs 1 or 4
at near turns and 2 or 3 at far turns. Each exterior path meets
the 92-vertex graph only at the two different end vertices.
Any sum of its length with a member of $D$ is a simple cycle
length in the host.

For each $r=0,2$ let $a_r,b_r$ be the minimum and maximum of
$$
       \{d+f+y': d\in D,\ 0\le y'\le f,\ d+f+y'\equiv r\pmod3\}.
$$
The checker uses these when nonempty, with $b_r-a_r\le132$.
For $t\ge45+f$ the attainable sums cover every number of
residue $r-1$ modulo three in
$$
                   [3t-1+a_r,\ 6t-4-3f+b_r].
$$
The two progressions from the extrema overlap because
$3(t-1-f)\ge132$. A power of two is guaranteed whenever
$$
               b_0-2a_2\ge3f-4,\qquad b_2-2a_0\ge3f-4.       \tag{1}
$$
Take the first power of two at least four reaching the lower
endpoint for its own residue. The preceding power uses the other
residue and is below its lower endpoint, hence at most
$3t-4+a_{r'}$ for that residue. Doubling and (1) put the chosen
power below or at its upper endpoint.

## Cutting the exterior circuits

Cut the other straight circuits meeting $H$ at **every** free
block of $H$ they visit. This gives 13 segments. A circuit visits
each of its contact blocks once since $H$ occupies the other
pair. A segment may have both ends on the same block precisely
when its circuit visits only that one contact block.

Remove closed portions between repeated internal vertices of each
segment until the remaining path or ring is simple in $J$. Never
erase the whole segment when its endpoints coincide. All links
were distinct, so each removal erases at least three links. At
every remaining far turn there must have been a removal at that
pentagon, since all original turns were straight. These turn
vertices are distinct, and their two visits were internal to this
segment. Thus with $t,f$ for the simplified connector the segment
accounts for at least $f$ repetitions and at least $t+3f$ original
links. Both lower bounds add across the segments, even if other
pentagons have visits in two different segments.

## Restoring several erased portions

We sharpen the link cost by reusing the very repetitions that
created the far turns. Consider a simplified connector with $f\ge3$.
For each surviving far turn, take the whole portion of the original
segment between the two visits to that pentagon. These $f$ portions
are disjoint in the word. Indeed between any two successive retained
links the omitted part of the word is a single closed excursion,
possibly empty. A far turn requires a nonempty excursion at that
junction. Each has at least three links by simplicity of $J$.

Order these lengths $l_1\le\cdots\le l_f$. Restore the first
$s$ whole excursions, breaking ties arbitrarily, and put
$L_s=\sum_{i=1}^s l_i$. The new walk in blocks lifts to a simple
path of the host. At a restoration junction the original straight
edges $12,34$ are disjoint. Within the restored excursions all turns
are straight. If an interior block is visited elsewhere, both
visits use disjoint straight pairs. Indeed a retained turn made by
skipping a nonempty excursion already uses up both original visits
to its block, so it cannot meet a restored interior. The links
themselves have distinct interiors. We may use the short edges
at every double visit, and the full choice at every single visit.

Consequently there are still $f-s$ single far turns. At least
$t-1-f-L_s+s$ of the original single near turns remain free,
since the restored portions have $L_s-s$ internal visits.
Ignore any additional near choices. Write $m=\min D$, $M=\max D$,
and let $P$ be the first power of two at least $3t-1+f+m$.
With zero restorations the greatest sum is $U=6t-4-f+M$.
With $s$ restorations the greatest sum is at least both
$$
                U+s,\qquad 3t-1+2f+7s+M.
$$
For the first use the free near count above, even if its lower
bound is negative. For the second use $L_s\ge3s$ and no near
increases. Put
$$
 S=\min\left(P-U,\left\lceil\frac{P-3t+1-2f-M}{7}\right\rceil\right).
$$
Only use the improvement when $1\le S\le f-2$. Put $r=f-S$,
and take the final part of the sorted set $D$ starting at $z$
whose successive gaps are at most $r+1$, extending it as far
downwards as possible. At each step $0\le s\le S$ every integer
from
$$
                 3(t+L_s)-1+f-s+z
$$
to the greatest sum is attainable. The $f-s\ge r\ge2$ far
increments fill the gaps between successive increases by three
and the gaps between these inside lengths.

Take the first $s$ whose greatest sum reaches $P$. It exists
by the choice of $S$ and is positive. In a failure the lower
endpoint at $s$ must exceed $P$, whereas the upper endpoint at
$s-1$ is below $P$. Even without near increases the latter is
at least $3(t+L_{s-1})-1+2(f-s+1)+M$. Subtracting gives
$$
        3l_s\ge f-s+M-z+4\ge r+M-z+4 .
$$
At least $f-S+1$ excursions are at least this long after dividing
by three and rounding up. The improved lower bound on link cost is
therefore
$$
        t+3(S-1)+(f-S+1)\left\lceil(r+M-z+4)/3\right\rceil .
$$
This step uses one simultaneous choice of restorations at each
comparison. It needs no assumption of disjointness of the sets
of blocks of different excursions.

## Finite verification of the segment bounds

For each of 702 pairs on distinct blocks and 26 possible pairs
on single blocks the checker bounds $f$ and the original link count from below.
For $0\le f\le72$ it tries all
$$
          f+1\le t<\max(45+f,291-3f)
$$
subject to the ring minimum of three. It computes the lengths
in the displayed path test with all powers from 4 through 1024.
Any omissions of larger powers could only weaken a bound.
For larger $t$ the link bound 291 is automatic, and (1) suffices
for the repeat test. If (1) fails we conservatively allow that
value of $f$. The costs are capped at 30 repetitions and 291
links. At $f\ge30$ no all-large test is needed to certify 30
repetitions. For $f\ge73$ both caps follow from $t\ge f+1$.

The finite results include these constraints.

* Distinct blocks require at least one far turn. One is possible
  in the arithmetic test only for the unordered pair of vertices
  $38,63$ in the nonadjacent shape.
* On a single block the only exceptions to both caps have
  $f=0$ and order 5, or order 6 on a central block. Here the
  order is that of the simplified ring. The all-large test
  verifies that this list of exceptions is complete.

### At most one exception

Suppose two different blocks have exceptional simplified rings.
If the rings meet, start along each from its contact using the
position **other than 4**. Take prefixes to a meeting minimizing
the sum of their lengths. These give a simple connector, all
turns near except possibly the meeting. Its endpoints avoid
the only possible one-far pair, giving a contradiction.

Otherwise switch the two rings into the original 17-link circuit
at the two contacts. Both are straight pairs at their contact.
The [switch](../../boundary020/four/REPEATS.md) replaces two
disjoint edges by an edge and a disjoint two-edge arc and joins
the components. With $27\le N\le29$ links in total, there are
four doubly visited pentagons, including the original two joints
of $H$. All remaining turns are near. Thus we can realize
$3N+2+3j$ for $0\le j\le N-8$. Taking $j=42-N$ gives a simple
128-cycle. This proves the simultaneous restriction.

## From local costs to total and maximum

In `charge`, assign the listed integer weights divided by four to
the middle position 4 and to either outer choice 3 or 5 at each
free block. For every possible endpoint pair the checker verifies
that its two weights sum to at most its cost for a nonexceptional
segment. Summing counts each block's two weights exactly once.
At most one exceptional segment can remove a block's charge and
still supplies at least five links. Subtract the largest possible
loss and round up. This proves the total bounds. For $p$ system
pentagons there are exactly $2p$ links, including the 17 of $H$.
The host contains at least $5p+2p$ distinct vertices.

For the maximum, enumerate the cyclic sequences of distinct
contact blocks on one exterior circuit, starting at its least
numbered block. Try every possible first arrival and every
departure paired with it. After travelling to another block try
each of its three incoming choices and every admissible paired
departure. Add costs until returning to the start, requiring its
original arrival position. Nonnegative costs justify pruning when
the partial sum is at least the target. Single-block circuits
already meet both targets unless exceptional.

Record a subset of the 13 blocks whenever **either** the sum of
repeat costs is below the target (23 or 30), **or** the sum of
link costs is below 244 or 278 respectively, even if the two tests use different
orderings. There are 19 such subsets for nonadjacent attachments
and 29 for adjacent ones. The recursion `cover` tries removing
each recorded subset of the remaining blocks until at most one
remains. It cannot succeed. Actual circuits partition the contact
blocks and at most one block can be exceptional. Therefore one
circuit has to meet both lower bounds at once.
