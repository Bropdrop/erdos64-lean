# Triangles and squares after merging short circuits

Keep the [short circuit hypotheses](../short/README.md) and exclude
64-cycles as well. Work with the blocks O,T,B,U,R,S,V,W,X,Q and
the 30 further representatives D from [blocksD.py](../higher/blocksD.py).
Intersections of distinct blocks consist of identified exterior
marks. Each mark has two degree-two ends within the block, and
different marks in a block are vertex-disjoint. Each exterior mark
is linked to exactly one other block.

Call R,S,V,W,X the triangle blocks. A circuit is eligible if it
contains a flexible block U,Q,D or, on the bipartite blocks alone,
if the sum of the link signs is even.

**Result.** In a simple graph of blocks no shortest eligible circuit
of order three or four contains a triangle block, Q or D. Also,
before merging D, an eligible triangle with a single doubled side
is impossible if one end of that side is a triangle block and the
other is bipartite. The latter assertion uses just those three
blocks and no assumptions on other links outside them.

This is a finite computer-assisted check. Run from the repository root

~~~sh
python3 -B research/boundary030/regroup/check.py
~~~

The [driver](check.py) builds the blocks and compiles
[products.cpp](products.cpp) in a temporary directory.

## Path calculations

For each ordered pair of distinct incoming and outgoing marks,
use the two ends of each as indices 0 and 1. Start at end $p$
of the first mark and follow a simple path to end $t$ of the
last mark without using the other end of either mark. The
entry $p,q$ of the matrix records the length of this path plus
$t\oplus s\oplus q$, where $s$ is one for a reversed identification
at the outgoing link. This cost uses the shared edge exactly
when needed to reach end $q$ in the next block. Both orientations
are tested. The search `matrices` forbids revisiting vertices,
marks both ends of the input as seen, and stops at the first
visit to the output. The equivalent `wide_rows` computes all
outputs at once by recording the first visit to each mark on the
current path and continuing for other marks.

Multiplication uses sums of lengths and unions over the two
possible intervening ends. For a cyclic product take the diagonal.
Lengths below 64 fit in a 64-bit mask. All contributions are
positive, so products for proper substrings can discard lengths
at least 64. For the final test `target` transposes the first
factor and takes the complementary positive lengths for a total
at most ten or equal to 16, 32 or 64. An intersection with the
second factor is a hit. This includes a total of exactly 64.

In the absence of extra intersections the paths form a simple
cycle. Each uses its own block, and at a join the two paths either
share exactly their common end or are connected by the shared
edge. A chord or extra link cannot spoil simplicity if one of
its two marks is avoided. The restricted matrices in `matrices`
are computed for each possible third mark by requiring it to
be unvisited. Checking one end suffices because both ends have
degree two and the path starts and ends elsewhere.

Lengths below ten contradict girth. A ten-cycle in this union
would have a private edge by the A/B structure, hence must be
the constituent face supplying that edge. A simple lift in
these tests cannot be such a face. For every candidate block
there is a neighbor along the circuit sharing just one link
with it, and the path in that neighbor uses an edge outside the
shared mark. The other target lengths are powers of two.

Even with unprotected chords in a square, a hit of length at
most 16 suffices. The resulting walk is cyclically nonbacktracking
because adjacent blocks share just the scheduled mark and the
two paths do not use that edge. A repeated vertex would cut the
walk into two positive closed walks, each containing a cycle
since it has no internal immediate reversal. Together they would
have length at least twenty.

## Coverage and reduction

In each bipartite block, the parity at $p,q$ is
$p\oplus q\oplus b$ for a constant $b$ including the outgoing
identification. The driver checks this from all the recorded
lengths. The sum of these constants gives the sign sum because
the intervening end labels cancel. Restricted matrices inherit
the same tag $b$. A flexible block carries tag 2, which makes
the eligibility test unconditional. Products use XOR with 2
absorbing.

The routine `small` discards a matrix only when a retained matrix
is an entrywise subset and has the same tag or tag 2. A miss
passes to this subset and eligibility is preserved. Products
are monotone for entrywise inclusion, so this reduction applies
also to partial products. It is used separately on families
with different role restrictions.

First omit D. Write the triangle as $ABC$ and the square as
$ABCE$, starting at a triangle block or Q. After reduction there
are 1,444 single matrices and 1,420 allowed at $A$. The respective
product sets for $AB$ and arbitrary pairs reduce to 18,116 and
22,000. Every eligible comparison $AB$ against $C$ and $AB$
against $CE$ gives a hit. This covers ordinary triangles and
chordless squares.

### One doubled side

Here $A$ is a triangle block and $C$ is bipartite. A prime
indicates a restriction avoiding the extra link between them.
A realizable eligible triangle would have to miss both $ABC'$
and $A'BC$. Filter first on the former by comparing the reduced
$AB$ set above with the reduced restricted bipartite matrices.
Only ten reduced $C'$ matrices can miss. Restore every full
pair $(C,C')$ containing such a restricted subset with the
same tag, giving 3,464 possibilities. Test all unreduced $A$
and reduced $B$ against these pairs. Reducing $B$ preserves
both failures, since $B$ has no restriction. For each of the
36 eligible first misses, every corresponding $A'$ gives a hit
on the second comparison. Allowing arbitrary restrictions with
the given full matrix only enlarges the list.

### Chorded squares

A chord splits a square into two triangles. If any vertex is
flexible, at least one of these triangles is eligible, contrary
to shortestness. Thus only bipartite blocks need testing here.

At a single link one can join simple paths between its ends
outside the shared edge, one in each block. The routine `through`
enumerates these paths. In `wide_rows` every mark of a triangle
block is checked against every mark of B and the triangle blocks,
and every noncentral mark of T. Each comparison has complementary
lengths for 16, 32 or 64. Consequently the neighbors of $A$
here are O or T, and a T uses its central mark towards $A$.
The test allows the central mark at either scheduled link.

Designate one spare mark at each of the four positions, using
the chord marks and making arbitrary choices on the missing
diagonal if necessary. Avoiding the designated marks at any two
adjacent positions protects the cycle against both chords.
There are 2,604 reduced products of two restricted matrices.
The filter `testable` retains $AB$ and $EA$ if some such
complementary pair can miss. Then try each possible $C$ with
the right parity. For `works` require a common $C'$ allowing
misses of $ABC'E'$ and $B'C'EA$. For `works2` similarly require
a common $A'$ for $A'B'CE$ and $E'A'BC$. The choices of $B'$
and $E'$ may vary between tests, which only relaxes the
requirements. Of the 320 comparisons reaching the second test,
every case passing both has an unrestricted hit of length at
most 16. Indeed `short_hit` keeps lengths below 16 in each
half, so a sum of 32 or more is impossible.

## Flexible block D

Use $A$ of type D. At every possible single link from D to a
block outside O,T the two path sets around the mark have a hit.
The two neighbors of $A$ must therefore be O or T. In `flexible`
reject incompatible links $AB$ and $CE$ by the same test. Split
$AB$ by the bit $z$ indicating availability of length 19 at the
incoming mark of $A$. For $z=1$ exclude availability of 13 at
the outgoing mark of $E$. Every $AB$ paired with any O or T
as the third block hits, so no triangle contains D. In particular
a square through D has no chord.

For squares the reduced product counts are

| $z$ | $C$ in O,T | $AB$ | $CE$ |
|---:|:---:|---:|---:|
| 0 | no | 5,250 | 10,890 |
| 0 | yes | 5,250 | 594 |
| 1 | no | 19,988 | 7,302 |
| 1 | yes | 19,988 | 240 |

When $C$ is outside O,T every comparison hits directly. Otherwise
also allow a length of 56 with $AB$ contribution at least 44.
This extra alternative is sound by the following contact count.

The path in $B$ has length at most 13 because T has 16 vertices
and two unused mark ends, and O is smaller. The two joins cost
at most two altogether. Thus the path in $A$ has length at least
29 and visits at least 30 vertices. Each D has 48 vertices and
16 marks, leaving only 16 unmarked vertices. At least 14 visited
vertices are marked. Only two are on the scheduled marks, so
at least six other marked edges are traversed in full.

Their exterior neighbors are distinct by simplicity. None is
$C$ because there is no chord. None can meet $B$ or $E$, since
that would give a triangle through D. At most five of them meet
$C$, which is O or T and has at most five spare marks. Therefore
one neighbor meets the square union only in its original shared
mark. A ten-cycle through this mark in that exterior block
supplies a nine-edge path with fresh internal vertices. Replacing
the edge by this path makes a simple cycle of length 64.

This last step uses the required exterior contacts in the finite
graph. A bare union of four blocks with unfilled marks would not
supply that argument.
