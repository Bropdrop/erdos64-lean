# At least two high columns at equality

Assume the [hypotheses of the four-linear obstruction](README.md),
including $2u+v-m=4$. Exclude eight-cycles as well as four-cycles.

**Theorem (computer-assisted).** At least two columns have degree
at least four. Equivalently, at this threshold with all rows of
degree two or three, all columns of degree at least three and at most
one column of degree above three, one obtains a four-cycle, an
eight-cycle or a doubled nonempty simple graph of deficit at most
two with columns as branch vertices.

The finite check uses no catalogue of graphs. We reduce to
three sets of binary vectors of small diameter. The [verifier](check.cpp)
reconstructs possible incidences from these vectors and tests a
superset of the required graphs. All-cubic columns are included.
Both degree lower bounds matter here. This is a written proof with
an external enumeration.

## The quotient and the three colors

Suppose at most one column is above degree three. Take it as the
special column $b$, or take any column if all are cubic. There must
be a column by the equation for $m$ and the row degree condition.
Write $d=\deg(b)$. The rank bound in the [preceding proof](README.md)
gives $3\le d\le9$. We have
$$
              m=3(u-1)+d,\qquad v=u+d+1 .
$$
The inequality $2v\le m$ gives $u-1\ge d+4$.

Work over $\mathbb F_2$. Quotient the row space $\mathbb F_2^V$ by the
incidence vectors of the $u-1$ ordinary columns and write $\lambda_r$
for the image of the unit vector at row $r$. The ordinary vectors are
independent, and the $d$ labels at $N(b)$ remain independent, by the
independence proof for the radical bound at $b$. Thus the quotient
has dimension $d+2$. Choose coordinates with the labels at $N(b)$ the
first $d$ unit vectors. Call these $d$ rows special. The last two bits
of any other label will be called its color.

Every nonspecial row $r$ has nonzero color. Otherwise some ordinary
columns taken in full, together with a subset of the incidences at
$b$, give odd degree at precisely $r$. At least one ordinary column
is used since $r$ is nonspecial. Remove one selected incidence in
$r$. If $b$ has selected degree one discard its selected pair.
Each active ordinary column started with three incidences and loses at
most two. The deficit from the first removal is at most one.
Discarding $b$ and its pair costs at most one more, and if retained
as an active column $b$ has deficit at most one. Hence we obtain the
forbidden doubled graph, since all row degrees are now zero or two
and no pair repeats.

For two distinct rows of the same nonzero color their first $d$ bits
differ in **one or two** positions. Indeed select the corresponding
subset of the incidences at $b$ together with ordinary columns whose
vectors represent the remaining difference of the original unit
vectors. This gives just the two odd rows in question. If the
difference had weight zero or at least three, removing one selected
incidence from each odd row would suffice. Neither row meets $b$ and
at least one ordinary column remains active. This proves the claim.

In particular all labels are distinct. At the three rows of any
ordinary column the labels sum to zero, by construction of the
quotient. Such a triple either uses one special row and two rows of
the same color, or uses all three nonzero colors. Two or three
special rows are impossible by independence and the nonzero colors
of all other rows.

## Complete list of shapes

A set of binary vectors with pairwise distances one or two, after a
translation, has at least one of these descriptions. The numbers are
the values of `kind` in the program.

0. Zero and some unit vectors.
1. Some unit vectors without zero, including the empty set.
2. Zero, two unit vectors and their sum.
3. Zero and the three pair sums of three unit vectors.

To see this, translate a nonempty set to contain zero. Its vectors
of weight two correspond to pairwise intersecting pairs, and each
unit position in the set belongs to every pair. If there are no
pairs use kind 0. If the pairs form a triangle use kind 3. Otherwise
they have a common position. Translating by that unit vector gives
kind 0 or 1, except when a single pair and both its unit vectors
occur, which is kind 2. Indeed, for two distinct intersecting pairs
any further pair missing their common position would complete a
triangle.

Translate the first $d$ bits independently in each color to give
these shapes. A same-color pair can still be used with a special
row only when its difference is the corresponding unit vector.
For triples of three different colors the first $d$ bits now sum
to a fixed offset, the sum of the three translations. Allow
**every** offset. The program lists every triple meeting the
respective condition. No two ordinary columns can use the same
triple since that gives a four-cycle.

Order the three kinds nondecreasingly by renaming colors. This
preserves the condition on triples of different colors. At each of
the $d$ positions record a four-bit mask. Its first three bits give
membership in the defining unit position sets of the three shapes.
The fourth is the bit in the offset. Permuting the $d$ special rows
and the first $d$ coordinates together allows the masks to be
nondecreasing. No permutations within equal kinds are required.

A special row needs an ordinary column too. Its coordinate must
therefore occur in at least one kind 0 or 2 position set, since only
these kinds have pairs at distance one. Function `generate` uses
this condition and the exact sizes two and three of the defining
sets for kinds 2 and 3. It visits every permitted mask sequence.
Each color contains at most $d+1$ vectors, so there are at most
$9+3\cdot10=39$ rows.

## Reconstructing the columns

For each shape and offset let $n$ denote the number of rows including
the $d$ special rows. We need $n-d-2=u-1$ ordinary columns, at least
$d+4$. The counter `shapes` counts mask sequences reaching this size.
The counter `eligible` requires also that the triple list be large
enough and that all rows could reach degree two using the whole list.

Start with the single special column. Function `search` branches on
including and excluding each listed triple. It rejects a node when
too few triples remain or some row could no longer reach degree two.
It accepts if the prescribed number has been selected and every row
has degree at least two. Inclusion requires all three rows still
have degree below three and passes through `legal`.

For every two distinct rows `linkId` records their common selected
column if present, including the special column. A second common
column is rejected by the four-cycle test. A new eight-cycle must
use two rows $u,v$ of the new triple and a path between them through
three distinct previous columns and two other distinct rows $x,y$.
The loop in `legal` checks just these paths. The diagonal of the
table is zero. Consequently rejection rules out only forbidden
configurations. Every admissible set of ordinary columns has a
branch throughout this enumeration, regardless of the order of
the triples.

## Replay

From the repository root run

```sh
g++ -std=c++17 -O3 -Wall -Wextra -pedantic research/boundary034/parity/check.cpp -o /tmp/erdos64-unique
/tmp/erdos64-unique
```

The program stops with exit code 1 and prints the incidence lists
of any surviving graph. With exit code 0 the replay gives

```text
d shapes eligible search_calls survivors
3 816 297 84708 0
4 3905 315 24244 0
5 13798 254 67667 0
6 42465 277 185605 0
7 116892 336 393930 0
8 295415 442 692545 0
9 697044 570 1165744 0
```

Thus the assumed degree pattern is impossible. The test supplies no
classification with two or more high columns.
