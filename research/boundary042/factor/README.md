# Decagon factors with unrestricted triangles in the projection

Take a nonempty finite collection of pairwise vertex-disjoint
simple ten-cycles in a simple graph. Call these blocks.
Select edges between distinct blocks as links. A turn is the
shorter circular distance between two contacts in the same
block, possibly zero. The projection has one vertex per
block and one edge per selected link. A simple cycle in the
projection is **balanced** if its number of links plus the
sum of its turns is even.

**Theorem.** The original graph has a simple cycle of length
$2^k$, $k\ge2$, under these hypotheses.

* Every corner of every block has a link, except on one
  designated starting block where one link suffices.
* For any two links between the same pair of blocks, their
  contact distances on each side belong to $\{0,3,5\}$.
* No square of the projection has any of these four sorted
  lists of turns
  $$
                0114,\qquad1124,\qquad1225,\qquad1445.
  $$
  Here each digit is one turn. All four squares are balanced.
* There is no projected triangle with turns $0,1,2$ in
  any order.

In particular the last condition is automatic if the links
form a matching, or if the graph has no six-cycle. Thus
for a matching the projection may have arbitrary triangles.
There is no requirement on inducedness, maximum degree,
connectivity, minimality or vertices outside the blocks.

For example take a spanning factor of ten-cycles in a finite
nonempty cubic graph of girth ten. Each corner has a link
since a chord would make a shorter cycle. If the projection
is simple and has no four-cycle, the theorem applies. With
arbitrary degrees at girth ten it suffices that all corners,
apart from at most one, have degree at least three, no
parallel pair has a turn of four and none of the four listed
square types occurs. Indeed the two parallel turns sum
to at least eight, so each is at least three.

This result uses the [pivot method for twelve-cycles](../../boundary012/block/README.md)
and a new schedule and check at length ten. Compare the
[bounded-mixture theorem](../../boundary015/QUOTIENT.md),
which only excludes sufficiently large girth of the
projection, and the [uniform factors](../../boundary016/uniform/README.md).
Results requiring every edge to belong to a ten-cycle
concern a different setup. A link here need not belong
to any ten-cycle.

## Arithmetic and parity

At turn distance $d>0$ the two arcs give lengths $d,10-d$.
Including one link gives weights $1+d,11-d$. At $d=0$ use
the common corner and weight one only. In a ring of
distinct blocks every choice is independent and gives
a simple cycle of total weight equal to the sum. Each
block contributes a simple arc or a single vertex, and
the specified links between distinct blocks close just
one cycle. No interior vertex of a block arc belongs to a
different block.

All such lifts have the same parity. Color each block
alternately by zero and one with any origin, and label a
link by one plus its endpoint colors modulo two. The
label sum around a ring is exactly the parity of the
lift, including at coincident contacts. Consequently
when two returns have the same parity, a ring made of
the links appearing in exactly one of them is balanced.

Assume no simple dyadic cycle exists. All balanced rings
used below have minimum lift length at least ten. Indeed
they have at least three blocks and have a turn two or four.
Four and eight are excluded. Six would require a triangle
with turns $0,1,2$ or a larger ring. In each four-block
ring used below there is another positive turn besides
the turn two or four. For a single return there are three
scheduled turns, and for a comparison at least one interior
scheduled turn or a child turn besides the pivot or sibling
turn. Thus even in four blocks the length is at least seven.
In five or more blocks such a turn already forces length
at least seven.

## The four departures

From the starting block take a longest path of distinct
blocks using links, requiring the turns at internal
positions $1,2,3,\ldots$ to satisfy
$$
                  T,\ 1,\ T,\ 1,\ldots,\qquad T=\{2,4\}.
$$
Position zero is the start. The path has at least one
link. Take the last odd position as pivot, counting the
endpoint if odd. Keep the prefix through the pivot. The
longest path continued at most one edge after it.

At the pivot put its arrival at corner zero. Take one link
from each of corners $2,4,6,8$. None leads back to the
immediate predecessor, by the parallel-pair hypothesis.
The four links have different destinations by the same
hypothesis. Each leads either directly back to a block
of the prefix (a **direct return**) or to a new block
(a **child**). In the latter case the extended path is
also longest. At the child use both corners at distance
one from arrival, choosing one link at each. Neither leads
back to the pivot, both must return to the prefix by
maximality, and the two targets are distinct by the
parallel-pair condition. These are **sibling returns**.

The pivot has index zero in backwards coordinates, and a
target has index $x\ge1$ measured in links backwards from
it. A return together with the prefix from target to pivot
is a simple ring. For a direct return $x\ge2$ and the ring
uses $n=x$ alternating scheduled turns, ending in $T$,
then the arbitrary turn at the target. For a child return
$n=x+1\ge2$ scheduled turns end in $1$, followed by the
target turn.

## Comparing two returns

For targets with gap $g>0$ use the prefix between them.
This gives $g-1$ consecutive scheduled turns at its
interior blocks and one uncontrolled turn at each end.
When $g=0$ use just the turn between the two returns at the
common target. Complete this segment as follows.

* For different departures at the pivot use the turn $d$
  between their two pivot corners, either two or four. Add
  $h$ turns of one, where $h\in\{0,1,2\}$ is the number of
  child returns among the two.
* For siblings omit the pivot and use just the child turn
  of two. Thus use $d=2$, $h=0$.

These are simple rings of at least three blocks. For equal
targets there is at least one child, as direct targets
differ and siblings have distinct targets. All
four departures are on the same pivot block. Distinct
children are off the prefix. The listed ring consists exactly of the links
in the symmetric difference. Thus for returns of the
same parity it is balanced.

## Uniform bounds on even rings

The [finite check](check.py) proves the following two
arithmetic consequences under dyadic exclusion.

1. A single even return must be a child return at index
   $x=4$.
2. Two returns of the same parity have gap at most six.

First we justify why finite checks suffice. For $n\ge50$
scheduled turns with counts $a$ of one and $n-a$ of $T$,
we have $|2a-n|\le1$. Include at most five additional
arbitrary turns, which covers both kinds of ring.
For minimum and maximum possible lengths $L,U$, the
contributions to $U-2L$ are six for a turn of one,
at least minus three for $T$, and at least minus six
for any turn. Therefore
$$
          U-2L\ge 6a-3(n-a)-30\ge 36.
$$
In half-units the available increments are four for a
turn of one and three or one for $T$. There are at least
three fours. If there are at least three ones, their
subset sums fill $[0,3]$. Otherwise there are at least
three threes. Three threes and three fours have subset
sums including $[6,15]$. In either case all other increments
are at most four, so adding each extends the interval
without a gap. For an even ring we obtain every even
length in $[L+12,U-12]$. Since $U-12\ge2(L+12)$,
this contains a power of two, a contradiction.

For single returns with just two scheduled turns the
profile is $1,T$ and one arbitrary turn. With three
scheduled turns the profile is $1,T,1$ or $T,1,T$ plus the
uncontrolled turn. The first 48 checks consider all these
profiles for all choices of $T$ and the last turn. No
balanced profile of minimum length at least ten survives
both the four listed square exclusions and the dyadic test.
For $4\le n\le49$ the checker considers every count of
turns one satisfying $|2a-n|\le1$ and every split of the
remaining $n-a$ between two and four. It tries every
closing turn. The only balanced survivors have $n=5$
and $a=3$, so the alternating sequence must end in one.
This is the child case at $x=4$.

For comparisons with gap at least seven use $n=g-1$.
The checker considers every such count vector through
$n=49$, adding $d\in\{2,4\}$, $h\in\{0,1,2\}$ copies
of one, and two arbitrary turns. Sorting those turns
loses nothing for sums. There is no survivor.

## The final six positions of separation

At most one return is even. Indeed two even returns must
be at the same target $x=4$, so are from different
children. Their comparison is a balanced square of type
$1,T,1$ plus the target turn, ruled out by the same short
checks.

The odd returns are therefore nonempty, and every two
have gap at most six. Translate their indices to the
range $0,\ldots,6$, with zero at the nearest of these
targets. We use the following information only.

* Each of the four pivot corners has either one direct odd
  return or two child odd returns. At most one corner may
  instead have just one child odd return.
* All pairwise comparisons of odd returns must be balanced
  and survive the exclusions above. Comparisons between two
  directs, and between two siblings, require distinct targets.

Here are the precise coordinates used by the checker. At each
possible target orient and number its corners so the contact
towards the pivot is zero and the contact away from the pivot
is $p_x$, its scheduled turn. Only positions 1 to 5 can need
both contacts. Assign any unused turns so that $p_1,\ldots,p_5$
continues the alternating schedule, giving twelve possible
words. At 0 only the contact away from the pivot can be
needed, and at 6 only the one towards the pivot. We put
$p_0=p_6=0$ by labeling the relevant contact zero at each
end. If there is no such contact there, no comparison
requires it. A return target is specified by $(x,c)$,
where $c$ is its corner among all ten possibilities.

For targets $(x,c),(y,f)$ with $x<y$ the two uncontrolled
turns are $|c-p_x|_{10}$ and $|f|_{10}$, where $|z|_{10}$
is the shorter distance to zero modulo ten. For $x=y$
the single uncontrolled turn is $|c-f|_{10}$. All intervening
turns are exactly $p_{x+1},\ldots,p_{y-1}$. Add $d$ and
the $h$ extra turns as in the comparison rule.

For each word the checker starts each pivot corner with
all 70 possible targets for either kind of return. It
chooses in order a direct, an unordered sibling pair or
the one permitted single child. Prior choices restrict
the remaining target lists only by the necessary pair
tests just described. For siblings the same test is
used with $d=2,h=0$. The two sibling links are symmetric
for these constraints, as both have distance one from
arrival and their mutual distance is two. This covers
every possible assignment of the odd returns, even if
some assignments do not correspond to graphs. All twelve
searches are empty, a contradiction.

Run from the repository root with Python 3

```sh
python3 research/boundary042/factor/check.py
```

The checker represents a set of sums by its bit mask.
Each turn shifts the mask by every allowed weight and
takes the union. The largest tested total is at most
$54\cdot 10=540$, so it tests all relevant powers
through 512. It reports 48 short cases,
5,934 further single cases, 123,354 long gap cases and
1,466 nodes over the twelve target words.
A failure raises an exception including the surviving
case. The proof is computer-assisted and does not address
arbitrary short even factors.
