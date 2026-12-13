# Orders five through eight with three-face paths

Use the block graph from the [present grouping](../pieces.py), with the
eleven individual types O, T, P, B, U, R, S, V, W, X, Q and the
thirty D and 150 E types. Assume simplicity, all marks paired,
and intersections precisely along the paired marks and their
endpoints. The underlying cubic graph has girth ten, all its
ten-cycles are faces within blocks, and it has no dyadic simple
cycle. The bipartite blocks are O, T, P, B, R, S, V, W and X.
Call the others flexible. A circuit in the block graph is eligible
if it contains a flexible block or has even sign sum.

**Finite theorem.** A shortest eligible circuit $C$ of order $m$
between five and eight cannot contain P or any E. Any number of
occurrences of these blocks is allowed.

Run from the repository root with Python 3 and GCC.

~~~sh
python3 -B research/boundary031/medium/profiles.py
python3 -B research/boundary031/medium/signatures.py
python3 -B research/boundary031/medium/doubles.py
~~~

These are exhaustive finite checks with the following coverage
argument. The second and third programs each build a checker in
a temporary directory.

## Common geometric facts

Apply the [meeting restrictions](../../boundary030/long/README.md#meeting-restrictions)
and [path conventions](../../boundary030/medium/README.md#reducing-to-lengths).
At each position take a simple path between its two scheduled
marks, using only the chosen endpoint at each. Join consecutive
paths at a common endpoint or traverse the shared edge if the
ends differ. The join cost is the xor of the two local end bits
and the twist matching the marks. All twists are tried. A chord
is protected by avoiding its mark at either endpoint. With this
condition the resulting lift is simple. A lift of length at most
ten is impossible by girth and the grouping of all ten-cycles
since it uses edges exclusive to distinct blocks.

Every spare mark met by a path is traversed in full, as both ends
have degree two inside the block. A fresh exterior neighbor meets
the circuit only at its own mark. Substituting the nine-edge side
of a ten-cycle there adds eight and preserves simplicity. We use
the following bounds on unavailable spare marks, counting a chord
mark as unavailable.

* At a signed position on an all-signed circuit, at most four
  are unavailable at order five, three at order six and two at
  orders seven and eight. These are the [two-step return and
  chord-end bounds](../../boundary030/lengths/README.md#geometry-of-the-alternatives).
* At a flexible position none are unavailable. A chord or a
  two-step return there would make a shorter eligible circuit,
  since $2+\lfloor m/2\rfloor<m$. The exterior neighbors there are
  pairwise nonadjacent by the triangle restriction, so any subset
  of replacements works simultaneously.
* At orders seven and eight a fresh mark on an all-signed circuit
  also permits an increase of sixteen by the [successive detours
  argument](../../boundary030/lengths/README.md#orders-seven-and-eight).
  This uses the property of exterior blocks verified in
  [the long circuit check](../segments/).

## Cases without D or E

Use [profiles.py](profiles.py) for the following table. All
permitted blocks may occur in the other free positions of a row.

| Orders | Cases | Distinguished position | Additional lengths allowed there |
|---|---|---|---|
| 5–8 | Contains U or Q | U or Q | Any subset of spare marks used |
| 5–6 | Signed, contains R, S, V, W or X | One such occurrence | At order five, eight if five or more spares are used |
| 5–6 | Only O,T,B,P and contains B | B | Eight at any available mark |
| 7–8 | Signed and contains P | P | Eight or sixteen at any available mark |

The third and fourth rows try every set of unavailable marks up to
padding to the stated bound. Choose a different position as anchor,
protecting the chord there if present. Either chord end works, so
the distinguished position stays free. In the flexible case choose
the preceding position. The checker verifies a path of length at
most twelve at every possible anchor, even after protection in
the signed case. The bound is nine on O,T,B,P.

The [profile and segment calculation](../../boundary030/medium/README.md)
applies with the displayed changes. A local option profile records
all lengths including both joins for every pair of neighboring end
bits. A profile containing another entrywise may be dropped, up to
independent bit flips absorbed into the twists. Undo each such
substitution separately, keeping the current neighboring paths
fixed and matching the total with both joins. Segment states are
the two sets of attainable costs up through the next incoming
join. Start with $\{0\},\{1\}$, shift the incoming sets by the
permitted path costs, collect at each outgoing end and charge the
next join. Drop componentwise supersets up to interchange. Try
every anchor cost up to the bound and every relative position up
to reversal. For signed circuits only even totals need a hit
because every actual lift is even. In every required case there
is a length at most ten or one of $16,32,64,128,256$.

| Order | R,S,V,W,X states | B states | P states | U,Q states |
|---|---|---|---|---|
| 5 | 47,59 | 24,19 | | 640 |
| 6 | 50,47,41 | 22,15,15 | | 296 |
| 7 | | | 62,59,59 | 300 |
| 8 | | | 69,62,62,62 | 341 |

### Orders five and six on O,T,P

Here [signatures.py](signatures.py) generates the entire path table
for [signatures.cpp](signatures.cpp) by enumerating all ordered
mark pairs, allowing independent end flips and renaming the spare
marks by their incidence columns. It checks every spare occurs.
There are two O, eleven T and thirty P rows. Use the
[signature and two-detour tests](../../boundary030/lengths/README.md#orders-five-and-six)
with seven slots per position. Choose an anchor at P if chordless,
otherwise choose the chord end with smaller minimum path cost
avoiding the chord. Let this cost be $s$, taking the ordinary
minimum without a chord. The program checks $1\le s\le9$.

Normalize the anchor ends used by this fixed path to zero. Take
two positions on one side and $m-3$ in reverse on the other.
Each step takes one of 43 rows and one of two twists, encoded in
seven bits. The costs stored for each word include its join at
the anchor but exclude the join between the words. Even total
parity determines the missing twist uniquely. If $a,b$ are costs
in the two end-zero sets, that twist equals $(s+a+b)\bmod 2$.
All costs at the other end have the opposite parity by the
verified local condition on path costs and end bits.

The first filter removes words admitting a direct hit with the
fixed path. For each side relabel the two ends by the parity
offset above, charging $s$ on the left. In these labels the middle
join is untwisted. For each left cost including the middle join
mark the complementary costs to $2,4,6,8,10,16,32,64$ as forbidden
on the right. Each bit of `present` denotes one of up to 64 right
words. Remove precisely the words attaining a forbidden cost at
the indicated end. The 64-bit length sets retain all relevant
costs since the anchor costs at least one, and each two- or
three-position word has cost at most sixty.

The second filter in `Costs` computes all direct closures with
the other anchor paths. If the anchor path avoids the chord mark,
use the whole other string. If it uses that mark, require avoidance
of the other chord mark. Try all slots at nonadjacent positions
whose avoiding minimum is at least $s$. Undo normalization with
the fixed path's bits. This covers all placements, with either
choice of which chord end protects a given lift.

For each remaining placement enumerate the lifts. Every exterior
neighbor used at exactly one mark on a lift of length 24 or 56
provides an increase of eight. In the absence of this opportunity,
the marks visited on precisely the same subset of these lifts must
pair within their class. Every class must be even and a position
can use at most one mate per other represented position, by the
balanced square restriction. The checker tests these necessary
conditions, deleting both chord marks and omitting lifts using
both. At order six only, for length 48 it uses the same
[averaging inequality](../../boundary030/lengths/README.md#orders-five-and-six)
to force four exterior blocks meeting a lift once apiece.
They cannot form a clique, so two substitutions are compatible.

| Order | Anchor placements reaching signatures | Chordless | Cases requiring two detours |
|---|---:|---:|---:|
| 5 | 9,988 | 232 | 0 |
| 6 | 697,063 | 7,324 | 4,904 |


## Cases with a D or E

Choose one such position $F$ and orient $C$ so its scheduled
marks are in increasing order there. The four consecutive positions
$W,X,F,Y$ are distinct. For this section letters denote positions,
not types. Any of the 191 types can occur independently at each
of $W,X,Y$.

### Simultaneous detours

Allow any number of substitutions at $F$. When $m\ge6$, also
permit **one at each of $X$ and $Y$**, if the path there uses
at least two spare marks. Here is why.

At $Y$, a two-step return to a position $j$ must close with an
arc through $F$ of length at least $m-2$. Thus $j$ is one or two
positions forward from $Y$ going away from $F$. Two returns to
the same position from different neighbors are impossible by the
balanced square restriction. Even two returns to the two different
positions from different neighbors are impossible. Each short
closure on the forward arc has to be unbalanced and entirely
signed. Adding their edge sets modulo two gives a balanced
five-cycle, shorter than $C$. Hence at most one exterior neighbor
there is nonfresh. The same applies at $X$.

Choose a fresh neighbor at each of $X,Y$ where required. These
are distinct from each other and from the neighbors used at $F$
by freshness. A meeting between one of them and a neighbor used
at $F$ gives a four-cycle through $F$. A meeting between them
gives a five-cycle through $F$. Both contradict minimality.
Therefore all replacements used on one lift have disjoint fresh
interiors.

### Length sets

[The Python program](doubles.py) enumerates simple paths exactly
as in the [four-position calculation](../../boundary030/ultimate/README.md).
It checks the marks and verifies a path of length at most eleven
between each pair. For each path, count the spare marks met by
discarding the final mark from the visited-mark mask. Form the
following sets.

1. At $F$ charge both joins and every allowed number of additional
   eights. This gives a matrix $P$ indexed by the end bits presented
   by $X$ and $Y$.
2. At other positions face the paths toward $F$, using both
   orientations of each mark pair. Charge only the outer join for
   each possible presentation there. The inner index now records
   the outgoing bit. At $X$ keep the matrix. At $Y$ and $W$ fix
   the external bit and keep a row. Use plain paths at $W$, and at
   $X,Y$ allow the detour just proved when $m\ge6$.

[The arithmetic checker](segments.cpp) compares these choices
after temporarily adding the missing join to each position's cost.
Keep an entrywise subset if there is one, allowing independent flips
at joins still to be tested. As in the earlier profile argument,
each substitution can be undone with both neighboring paths fixed.
This is valid even for adjacent positions since the replacements
above are permitted simultaneously. Use the retained choices in
their original convention so every join is counted exactly once.
Restrict length sets to integers below 128 since the contribution
from the outside is positive and all costs are nonnegative.

Use the [same segment sums](../../boundary030/ultimate/README.md#all-outside-costs),
with targets $16,32,64,128$. Reserve $F,Y$, then add $X$, then
add $W$ as needed. If the segment has $r$ positions, fix paths of
length one through eleven on the remaining positions. Their total
$h$, including joins internal to that string, satisfies
$$
                   m-r\ \le\ h\ \le\ 12(m-r)-1.
$$
Test the full range up to the maximal order in the row of the
table below, including smaller offsets down to $5-r$. The selected
paths on positions still outside stay fixed when the segment grows.
Try all join twists and every presentation from outside. A failure
after reserving all four positions calls for one more test.

* At order five the last position has both endpoints fixed.
  Before any segment tests, choose there an endpoint pair offering
  a path of length at most eleven and maximizing the number of
  possible lengths, breaking ties in favor of the smallest minimum.
  The script tests every resulting mask. Varying its length keeps
  both boundary joins unchanged.
* At order six the outside costs range from two through 23. Check
  all of them.
* At orders seven and eight fix paths at the two outermost positions
  of the outside string. Their paths alone contribute two through
  22. The intervening one or two positions can vary. Use the plain
  boundary rows, one for each presentation from a fixed position.
  For one intervening position, charge the join at the other side
  as well. For two, face them toward each other and charge their
  common join, trying both twists. Keep inclusion-minimal sets of
  scalar costs. All 156 residual sets are tested against every
  required segment after translation by each integer from two
  through 22. The two fixed paths ensure that the inputs to $Y,W$
  are unchanged.

| Orders | Pairs | Triples | Quadruples | Final tests |
|---|---:|---:|---:|---:|
| 5 | 22,615,880 | 4,675,024 | 3,188,360 | 5 |
| 6–8 | 22,191,490 | 45,718,960 | 10,929,632 | 273 |

Each successful sum uses a compatible choice of endpoints,
paths and detours on the original circuit. This finishes the
finite theorem under the stated grouping hypotheses.
