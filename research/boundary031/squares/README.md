# Both orientations of a square through E

Use the simple graph of the [main proof](../README.md). No
triangle contains E by [the all-E](../all_e/) and
[mixed triangle](../flexible/) tests. Thus **any** square
$ABCF$ through an E at $A$ is chordless. This proof applies
both before and after grouping the short O,T circuits. We use
only the triangles and the prescribed blocks at the current
stage.

Run `python3 -B research/boundary031/squares/check.py`.
The [driver](check.py) and [integer checker](test.cpp) use the
same 62,775 [path profiles](../flexible/README.md#path-matrices)
as the triangle test, and the matrix operations from the prefix
of [triangles.cpp](../flexible/triangles.cpp). A profile keeps
both return sets and all four path length sets. A reversal of
the identification at the outgoing mark is incorporated by
interchanging the two columns. All joins are tried at cost
zero or one according to endpoint equality after the twist.

## A sufficient condition at two consecutive positions

Take any profile at $A$ and one at its neighbor $B$. Exclude
a direct return hit at the link between them. This leaves
60,890,234 pairs. The matrix $J A J B J$, with $J$ the join
matrix, charges all three joins to this side. Products take
unions of sums, truncating bits at 64. In each of the four
entries find the complementary costs giving a total at most
ten, 16, 32 or 64. These hits are forbidden for the reasons in
the [triangle argument](../flexible/README.md#testing-the-first-two-positions).
There are two further targets.

**Half count with three joins.** Let $L=24$ or 56, $a$ the cost
on the first side and $u$ an upper bound on the number of
unmarked vertices in $A$ and $B$ together. Then
$$
                      2a>L+3+u
$$
suffices for an increase of eight on this lift, producing 32
or 64. In the [contact inequality](../higher/README.md) now
charge one more join to the first side, so the lower bound on
traversed spares there is $(a-5-u)/2$. The upper bound on the
other side is $(L-a-2)/2$. The exterior neighbors of the first
side are all distinct, since there is no triangle through $A$.
One therefore avoids all the other used marks. We can extend
there even if the block meets an unused part of $C$ or $F$.
The driver checks the upper bounds on unmarked vertices by
counting the vertices and marks in every constructed graph.
For $A$ the bound is twelve.

Intersect the four resulting sets of safe complementary costs.
This permits either identification at each outside end and any
actual endpoints of the outside paths. A quick success test
checks that all costs from 1 to 23 already reach a direct
dyadic target by shifting masks as in [the all-E test](../all_e/).
There is a path of length at most eleven for each ordered
mark pair, as checked in the shared generator, so some cost
in that range is always possible on the other side.

Otherwise use all possible sets of outside costs. For $C$
charge its outgoing join and take unions over entry bits,
giving two sets indexed by the bit at entry to $F$. For $F$
we need the two sets of costs from a given entry bit to either
exit. Use the **reverse** direction of $F$ with zero twist and
take the unions over starting bits. Both directions and twists
are present in the table. Discard componentwise supersets
within each list, as containment persists under sums and unions.
For each pair of lists take the union of the two sums for
matching bits. Discard supersets of these scalar sets to obtain
304 possibilities. Test every one for an intersection with the
safe set. This test only discards a pair if **every** possible
outside placement can be completed to a contradiction.

Only 10,440 pairs remain. Every second block in them is O,T
or P. In particular all squares with an E-E link are excluded.

## Test both neighbors at the same E

Let $i,j$ be the marks on $A$ towards $F,B$. By reversing the
circuit take $i<j$. Write $s,t$ for the reversal bits of the
links at $i,j$ respectively. The previous test must fail on
**both** directed pairs $A,B$ and $A,F$. Restore the actual
E graph and marks for every failed first row and require the
second row to have a realization with zero outgoing twist.
This loses no case since the pair test was universal over the
outer ends. Save the row of $A$ from $i$ to $j$ with twist
$t$, the row of $B$ in traversal order and the row of $F$
in reverse order. This yields 106,980 trials.

Form the matrix for $F,A,B$ including all four joins. In the
code transpose the saved row of $F$, charge its incoming join,
then interchange the columns if $s=1$. The outgoing twist $t$
is already in the row for $A$. Absorb the two outer twists
into $C$. The fast test compares the common safe costs with
all inclusion-minimal sets of single-block lengths. For the
59,232 trials needing the detailed test, enumerate every row of
$C$, with its outgoing twist as given and both choices $u$ for
the incoming twist. Check both remaining links by their return
sets, then test for direct hits on the diagonal of the product.

## Restoring the spare marks

There are 541,752 unresolved rows after the preceding tests.
Recompute simple paths on the actual marked pieces with the
[triangle path routine](../flexible/check.py). For fixed
endpoint bits and length at $A$ use the **largest** possible
number $p$ of traversed spare marks, since this block and both
marks are specified. For the opposite profile at $C$, find
the **least** number of traversed spares for each particular
realization and take the maximum $q$ of those minima. Thus
every realization admits this length with at most $q$ spares.
The profile ensures the endpoint and length options are the
same in each realization. At $B,F$ we need just those options.

If the respective paths at $A,B,C,F$ have lengths $v,l,r,d$
and end pairs $(o,a),(b,e),(c,z),(f,g)$, with the last pair
in reverse order, the total used in `wins` is
$$
 v+l+r+d+(a\oplus b)+(e\oplus c\oplus u)+(z\oplus g)
        +(o\oplus f\oplus s).
$$
Here $a$ includes the twist $t$ and $z$ incorporates the
outgoing twist of $C$.

The $p$ exterior neighbors at $A$ are distinct and mutually
nonadjacent. None meets $B$ or $F$, by the absence of a
triangle through $A$. At most $q$ can meet the lifted cycle
on $C$. Consequently any number up through $p-q$ of the
corresponding edges can simultaneously be replaced by the
other nine edges of a ten-cycle in their neighbor. Their
interiors are fresh and pairwise disjoint. This gives **simple
cycles**. Every trial supplies a length of 24, 40, 48 or 56
and enough such increments to reach 32 or 64. Thus no square
through E remains.
