# A triangle group opposite a path or ring

Use the hypotheses of the [clean block theorem](../clean/README.md).
In particular the graph of blocks is simple. Its blocks are whole
components of $H$ without internal links, or balanced triangles of
isolated pairs grouped as R, S, V, W, X with exactly their indicated
internal links. A circuit of blocks is eligible if it contains a
ring or has even sign sum.

**Theorem.** No eligible triangle or square contains a triangle
group. There is no bound on the order of the opposite block.

Let $A$ be a triangle group. Its neighbors must be O or T. Indeed
the [single-link test](../../boundary030/regroup/README.md#chorded-squares)
excludes every other triangle group and requires any T neighbor
to use its central mark. For a longer path or ring choose three
consecutive faces containing the shared mark. Include both wide
owners for a center, use the middle face for an interior singleton
or the end face at a path endpoint. These three faces form a P
with this mark in its canonical list. Even at the ends of a longer
component the same three-face subgraph and indicated mark are
present. By simplicity it meets the group just there, impossible
by the [P return test](../../boundary031/doubles/README.md#meetings-with-short-blocks).

Thus every triangle through $A$ involves only O and T as other
blocks. The [old matrix test](../../boundary030/regroup/README.md#coverage-and-reduction)
excludes eligible triangles and all eligible squares on O, T and
triangle groups through $A$. For chorded squares these types are
all bipartite, so the chorded test uses no shortestness assumption.
It remains to consider
$$
                          B,A,D,Z,B
$$
with $B,D$ of types O or T and $Z$ a longer path or ring. There
can be no chord $AZ$. **We allow a chord $BD$.**

Run `python3 -B research/boundary033/square/verify.py` from the
repository root.

## The three blocks opposite the long component

Use the [ordered path matrices](../../boundary031/short/README.md#matrix-coverage)
of [packet 031](../../boundary031/short/profiles.py). In each block
order two distinct marked edges as entrance and exit. Record the
lengths of all simple paths between their endpoints, avoiding
the unused endpoint of either mark. A bit $i$ in a mask means
length $i$. Include the outgoing unit join, paying one if the
endpoint bits differ after the chosen link reversal and zero
otherwise. The matrices have two rows and two columns indexed by
input and output bits. A restricted matrix avoids one further
chosen mark. This checks one endpoint since the mark has two
degree-two ends and is traversed in full if visited. The 64-bit
limit of `masks` loses no path here. The largest individual
block is a triangle of three 16-vertex T pieces, with six
endpoint identifications.

Multiply matrices by adding lengths and taking unions over
the intermediate bits. For $B,D$ designate a spare mark at
each, taking the two chord marks if present. With primes denoting
restrictions, the matrix used is
$$
                  U=J_1\big((B' A D)\cup(B A D')\big),
$$
where $J_a$ has diagonal sets $\{0\}$ and off-diagonal sets
$\{a\}$. Thus both outer unit joins are included, and each path
avoids the possible chord identification on at least one side.
Try every choice of the internal reversals and independent
permutations of the two row and two column indices for the
outer labels. All ordered pairs of marks are covered. For O
one may rotate and reflect, and for T exchange the two rails
and reverse all paths together, as in packet 031. A T adjacent
to $A$ must use its central mark towards $A$.

A row of the search is a matrix. We may discard any row
containing another entrywise by monotonicity. All unreduced
matrices for a fixed placement have lengths at index $i,j$
of parity $\epsilon\oplus i\oplus j$ for the placement's bit
$\epsilon$ by the alternating colorings. The full matrices
at $A$ are nonempty, and every reduced $U$ is also nonempty in
all four entries, with the parity rule checked explicitly.
Consequently reduction preserves the bit. At $A$ we retain
1,160 matrices. At the other two positions both the full and
restricted matrices come from the same placement before taking
the union. The [checker](verify.py) obtains the following counts.

| $B$ | $D$ | Distinct products | Minimal products |
|---|---|---:|---:|
| O | O | 6002 | 514 |
| O | T | 6468 | 292 |
| T | O | 9862 | 464 |
| T | T | 9712 | 144 |

There are 796 minimal products after combining the four rows,
and 1,292 after allowing both outer label permutations and
reducing again. Every entry of each minimal product has minimum
at most 21, maximum at least 41, and consecutive lengths
differ by at most eight. This is a property of the retained
subsets of lengths, which suffices below.

## The route through the opposite block

In a path take the span between the attachments as in the
[short-circuit theorem](../short/README.md). For a ring take
the direction giving even total length. The two directions
differ by the sign of the ring. If both directions are clean,
nothing more is needed. If the chosen direction introduces an
additional meeting, use the [ring cut](../short/ring.md).
There are then at least seven faces on the span. By traversing
the square in the appropriate direction put the face end of
the omitted incidence span first, and require the arc of length
one on it, avoiding the extra wide run. The orientation of the
whole square was arbitrary. All four choices of $B,D$ types
are present.

Let $n$ be the number of faces in this span. Only the outer
joins have width one. The rest have width three. On each
face with incident widths $a,b$ the two arcs have positive
lengths summing to $10-a-b$, and if $a=b=3$ they have lengths
one and three. Label the two options successively so equal
choices pay zero between consecutive faces. This leaves the
outer endpoint labels arbitrary, already accounted for in
$U$. Use a diagonal matrix containing the two arc lengths at
each position, allowing all possible orders and omitting the
second entry when the first arc is prescribed. Between them
multiply by $J_3$ for each full wide join. Call the result $V$.

All lengths on the diagonal of $UV$ are simple cycle lengths.
The chosen arcs are disjoint except for their scheduled joins
and the extra ring contact avoided on one side when necessary.
Each path in the other blocks avoids both unused terminal ends
and any chord collision. All remaining meetings are scheduled
links. On each link the paths agree at just the chosen end or
use the shared edge to connect opposite ends. A length at most
ten contradicts girth or the use of private edges of different
faces. In particular a route between distinct marks passes
between distinct contacts, hence uses a private edge.

## Finite orders

Function `opposite` constructs the matrices $V$ and uses
entrywise subset pruning at each prefix. A nonempty entry
retains its parity. The entry at $(0,0)$ is always nonempty
for the full span, including when the first option is required.
Use the parity bit there to compare only products with even
diagonal lengths. For each entry in $U$ take the complementary
lengths to targets $2,4,6,8,10,16,32,64,128$ and compare to
the transposed entry of $V$ by mask intersection. Every one
of the 4,239,052 eligible comparisons hits a target.

| $n$ | Ordinary matrices | With prescribed first arc |
|---|---:|---:|
| 1 | 7 | — |
| 2 | 25 | — |
| 3 | 50 | — |
| 4 | 100 | — |
| 5 | 200 | — |
| 6 | 400 | — |
| 7 | 718 | 50 |
| 8 | 1200 | 44 |
| 9 | 968 | 47 |
| 10 | 1336 | 49 |
| 11 | 1328 | 40 |

## Arbitrary orders

Let $n\ge12$ and $N=n-2$. Fix the choices on the two end faces,
of lengths $d,e$. The intervening $N$ faces have width three
at both ends. Include the two boundary wide joins with this
strip. The [strip estimate](../../boundary032/rings/README.md#a-strip-estimate)
gives every length of its parity in $[2N+6,5N-6]$ at these
fixed sides. The proof uses just the rail lengths one and
three and the intervening rungs.

Add $d+e$ and any length in the corresponding entry of $U$.
The translated intervals cover all even values between their
extremes since consecutive shifts differ by at most eight and
the strip interval has width at least 18. For fixed $d,e$ the
least length obtained is at most $2N+7+d+e+21$ and the greatest
at least $5N-7+d+e+41$, allowing one unit of parity rounding.
The intervals for different choices of $d,e$ overlap because
$2\le d+e\le10$. Choose shorter arcs for the low end, giving
$d+e\le6$. Choose longer arcs where allowed for the high end,
giving $d+e\ge4$ even when the first arc is prescribed. Thus
we obtain all even lengths in
$$
                       [2n+30,5n+28].
$$
This contains 64 for $12\le n\le17$, contains 128 for
$20\le n\le31$, and spans a ratio at least two for $n\ge32$.

For the two intervening orders, `strips` starts with $J_3$
and appends every ordered one-and-three arc pair followed by
$J_3$, coalescing identical matrices. For $N=16$ the 2,772
matrices give every length of the required parity from 36
through 79 at each entry. For $N=17$ the 3,344 matrices do
so from 39 through 84. With the same translations and rounding
the former contains 64 since $36+1+6+21=64$ and the latter
contains 128 since $84-1+4+41=128$. This proves the exclusion
at every order.
