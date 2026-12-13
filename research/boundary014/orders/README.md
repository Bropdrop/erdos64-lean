# Optimizing the cycles constrains the order of their contacts

Let $F$ be a collection of the **maximum number** of vertex-disjoint
simple cycles in a finite simple graph. Call the cycles blocks. A link
is a simple path between different block vertices, with interior
outside all blocks, using no block edge. Take any family of mutually
vertex-disjoint links, including distinct ends. There are no degree
assumptions.

* Each block has at most three links with both ends on it.
* Each pair of distinct blocks has at most eight links joining them.
  The second bound uses a small finite check.

Among collections with the maximum number of blocks, now minimize
the total number of covered vertices. For links of length **at most**
$L$ we then also have the following restrictions.

* An internal link requires its block to have length at most $2L$.
* Five links between blocks of lengths $a,b$ require $a+b\le10L$.
  Six require $a+b\le8L$.
* If the graph avoids simple cycles of lengths four and eight,
  direct edges give no internal links and at most **three**
  links per pair of blocks.

These last three conclusions have elementary proofs. The choice of
$F$ precedes the choice of links. This is legitimate for the
[linear supply theorem](../../boundary013/README.md), which applies
to every maximal collection in its setting. The new bounds say in
particular that $q$ mutually vertex-disjoint direct links there
represent at least $\lceil q/3\rceil$ different pairs of blocks.

## One block

Two internal links whose ends do not alternate around their block
give two disjoint cycles, each consisting of one link and an arc
between its ends avoiding the other link's ends. Each cycle has at
least three edges because a one-edge link cannot be a block edge.
Replacing the block contradicts maximal cardinality. Thus all
internal links alternate pairwise. Four such links would have order
$1234\,1234$ after relabeling. Indeed each of the others occurs
once on either side of the first link, and a reversal of any pair
between the sides would prevent alternation. Join the two occurrences
of the pair $1,2$ by the two arcs running from 1 to 2 on the two
sides. With links 1 and 2 this gives one cycle. Using 3 and 4
likewise gives a disjoint second cycle, again impossible.

Under the total length tie-break, a single internal link of length
$l$ and the shorter arc of a block of length $a$ give a cycle of
length at most $l+a/2$. It must have length at least $a$, hence
$a\le2l$.

## A switch on four links between two blocks

Label each link by one symbol, using the same symbol at its two
ends. In each cyclic order restricted to four links, two of the
three perfect matchings pair consecutive symbols. Thus there is
a matching common to the two lists. For each matched pair, take
the two links and the arc on each block between their ends that
avoids the other two contacts. This gives two vertex-disjoint simple
cycles. The chosen arcs on each block are disjoint, the two blocks
are disjoint and the links have disjoint interiors outside them.
Other blocks of $F$ are untouched.

The four unused arcs, two per block, will be called gaps. Each
has positive length. By the total length tie-break, their combined
length is at most the sum of the four link lengths. In fact the
change in covered vertices is exactly the length added less the
length omitted, since on a union of disjoint cycles vertex count
equals edge count.

For four direct links the gaps must all be single edges. The two
gaps on each block give another perfect matching of the four
symbols. If the two gap matchings agree, any shared pair gives a
four-cycle using its two links and its two gap edges. If they
differ, their union is an alternating four-cycle on the symbols.
It gives an eight-cycle using the four gap edges and the four
links, crossing between blocks once at each symbol. Its eight
vertices are distinct. This proves the direct-link bound.

If the cyclic orders on the four symbols agree up to reversal,
both consecutive matchings are common. The two switches use
complementary arcs on both blocks. Their gap lengths therefore
sum to $a+b$, proving $a+b\le8L$.

## Five and six links

Suppose no four have agreeing orders up to reversal. Among five
links, two symbols cannot be adjacent in both orders. Otherwise
orient both lists to start with the same adjacent pair. If any
two of the remaining three agree in relative order, those two
together with the first pair give agreement on four. Otherwise
the final triple is reversed, giving agreement up to reversal on
that triple and the first symbol.

The only cyclic order on five symbols avoiding all adjacencies
of $01234$ is the complementary pentagon $02413$ up to reversal
and rotation. Omit symbol 4. The matching $(1,2),(3,0)$ is
consecutive on both remaining lists. On the first block the
chosen arc from 3 to 0 passes through 4, and on the second the
one between 2 and 1 passes through 4. Thus on each block the
chosen arcs use three of the five original intervals and omit
two. Rotate the labels modulo five, preserving both cyclic
orders. Across the five switches each interval is omitted twice.
Consequently $2(a+b)\le5\cdot4L$.

On six symbols any adjacency of the first order would have to
be at cyclic distance at least three in the second. Otherwise
one can delete a single symbol to leave that adjacency in both
orders on five. A symbol has only one opposite symbol on six,
whereas it needs two distinct neighbors. This proves that six
links force an agreeing quadruple, hence $a+b\le8L$.

## Three cycles replacing two

On any six links a perfect matching pairing consecutive contacts
in both restricted cyclic orders gives three disjoint simple cycles
by the same two-link construction. This already contradicts maximum
cardinality. The [checker](check.py) tests just this obstruction,
regardless of link lengths and without the total length tie-break.

Label the first order $0,\ldots,k-1$ and rotate the second to
start with 0. Both orientations are kept. Generate the latter
order by inserting $k-1$ in each of the $k-1$ possible slots after
0, including at the end. Every order arises uniquely by inserting
into the order obtained by removing its greatest label. A rejected
six-subset persists on adding more symbols, so it suffices to extend
surviving orders and test all six-subsets containing the newly
inserted label. For each restricted order the two consecutive
perfect matchings are obtained by starting at offset zero or one.
Reject when the two sets of matchings intersect.

Run from the repository root with Python 3.

    python3 research/boundary014/orders/check.py

| Number of symbols | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Orders surviving the six-subset test | 1 | 1 | 2 | 6 | 24 | 90 | 116 | 2 | 0 |

The survivors at eight advance by 3 or 5 modulo eight. Zero at
nine rules out any nine links by restriction. A surviving order
is only an order passing this one test, without any assertion that
it occurs in a minimum counterexample.
