# Short circuits involving a three-face path

Use the [hypotheses and notation](../doubles/README.md) for P
and the other blocks. Assume the graph of blocks is simple, with
each mark linked once, and exclude simple dyadic cycles. As in
[packet 030](../../boundary030/README.md) a circuit on bipartite
blocks is eligible when the alternating colorings can be matched
around it. A circuit meeting a flexible block is always eligible.

**Finite checks.** On blocks P,O,T,B,U no eligible triangle or
square contains P. Here U is flexible. For the square case with
U we use the separate exclusions of triangles and squares meeting
both E and U in the graph with P,O,T,B,U,E. For the other cases
we need no assumption on the types of exterior blocks.

After grouping the short O/T circuits as in packet 030, consider
a simple graph of blocks. No eligible triangle on P,O,T,B,U and
R,S,V,W,X,Q contains both P and a new block. Nor is there an
eligible square on these types containing both P and a new block.
In the latter statement Q is also flexible.

Run from the repository root

~~~sh
python3 -B research/boundary031/short/check.py
~~~

## Single links and U triangles

Between the ends of a marked edge use any simple path within
the block other than that edge. At a single link the paths on
opposite sides give a simple cycle. The routine `returns` of
[profiles.py](profiles.py) enumerates all these paths and
`links` checks the following by testing sums 16, 32 and 64.

* P cannot meet B and cannot meet U at U's mark 9.
* No block R,S,V,W,X,Q can meet P or B. It can meet T only
  at mark 0 of T, or U only at mark 5 of U.

Here and below use the numbering in [pieces.py](../pieces.py).
A link joining two central marks is impossible since each
already has two faces. It is safe to include such links in
preliminary tests.

The [UOO argument](../../boundary030/doubles/README.md#the-last-free-mark-of-u)
still works in the presence of P and E. The only matrices
missed on triangles containing U but neither P nor E are UOO,
and the resulting 24-cycle uses U's mark 9. Any exterior block
there meeting a second block of the triangle would give a
triangle through mark 9. For O,T,B,U at this mark this was
already excluded. P cannot use that mark, and for E we use the
separate E-U triangle exclusion. The nine-edge replacement
therefore gives length 32. Together with the P triangle
calculation below, this excludes **every** triangle through U
in the first graph. This conclusion precedes the U square test.

## Matrix coverage

At each block the two scheduled marks are ordered as input and
output. Try both orders of identification at the outgoing link.
For O use incoming mark zero and outgoing 1 or 2 by rotation
and reflection of the five marks. For T take the least ordered
pair under rail exchange and simultaneous reversal of all paths.
For P use the lesser ordered pair under reflection of its
central face by $x\mapsto 7-x\bmod 10$. This interchanges
marks 0 and 1, fixes 2, and reverses $3,\ldots,8$. It exchanges
the two other faces. There is no fixed ordered pair of distinct
marks under this reflection. All these isomorphisms preserve
the set of marks. Any change in the order of endpoints is
absorbed by the fresh choice of twists on all incident links.
Other block types use all ordered pairs.

The `masks` search in [profiles.py](profiles.py) follows each
simple path between the scheduled marks without using their
unused endpoints. For a path of length $d$ from end $a$ to
end $b$ and outgoing reversal bit $s$ record $d$ in matrix
entry $(a,b\oplus s)$ and $d+1$ in the other column of row $a$.
The added edge joins opposite ends of the same shared mark.
For bipartite blocks verify that all lengths at $(i,j)$ have
parity $p\oplus i\oplus j$ for the parity $p$ at $(0,0)$.
Summing the $p$ values around the circuit gives its sign sum.

Multiply these two-by-two matrices by adding lengths and
taking unions over intermediate bits. Across the two halves of
a circuit compare opposite entries, so the starting and final
ends agree. The functions `mul` and `goal` in
[circuits.cpp](circuits.cpp) test for total at most ten or
equal to 16, 32 or 64. A proper subproduct may drop bits at
64 and above since all contributions are positive. A sum 64
is tested by complementary bits in two different factors.
In the absence of extra meetings the paths give a simple cycle.
At every join they meet only at the prescribed end or are
connected by the scheduled edge. A ten-cycle is impossible
because the paths use private edges of different blocks.
A hit at most 16 still rules out a configuration with chords,
since along each scheduled link the incident path edges cannot
coincide. A vertex repetition would split the cyclically
nonbacktracking walk into two closed walks each containing a
cycle, requiring length at least twenty.

Group equal matrices within each type. The row retains all
original placements and, for each possible spare mark, the
matrix restricted to paths avoiding that mark. Traversing one
end of any spare mark forces both ends by degree two. There
are 66 P matrices, 4 O, 22 T, 86 B and 174 U.

## Triangles and bipartite squares

Start at P and try all pairs of remaining matrices. Ten eligible
triples miss, all on P,O,T. Restore every representative behind
each triple. This calculation excludes all P triangles involving
U immediately.

For a square $ABCD$ take $A$ of type P. Neither $B$ nor $D$
can be of type B. For a bipartite square at each block designate
the mark of its chord or a spare mark chosen arbitrarily if the
chord is absent. Compare the full matrices first for a hit up to
16. Then try a restricted matrix at each of two adjacent
positions and full matrices elsewhere. Each of the four choices
protects the cycle against both diagonals because at least one
end of each is avoided. The full split is $AB,CD$. The two
restricted positions can be both in one half, or the first in
one half and the last in the other. This tests all four options.

The program checks 49,717,536 balanced quadruples, and 1,832
quadruples with restrictions pass these necessary tests.
[check.py](check.py) restores all placements giving each chosen
full and restricted matrix. Each designated diagonal is tried as
absent or present with either orientation. Discard central-central
links and duplicate specifications. Identify exactly the listed
pairs of marks. The driver computes the incident-face masks of
each remaining mark directly from the resulting faces.

For every such core [core.cpp](core.cpp) applies the unchanged
[packet 030 core and exterior test](../../boundary030/short/README.md#simultaneous-exterior-contacts).
The driver imports the initial part of that checker up to the
triangle-specific `Role` structure. The bounds of its arrays
are checked before use. Reject cycles shorter than ten, additional
ten-cycles, and lengths 16 and 32. At each free mark at least
one exterior face must extend the core. On one such face distinct
meetings must have disjoint old face owners. This still applies
to a P since its three faces are among those counted separately.
An exterior run at a central mark must be narrow. At other
marks on the core it may be narrow or wide. Each proposed face
has at most two wide runs, and the possible gaps and pairwise
overlaps of exterior faces are exactly those covered by the
linked test. Seven of the ten triangle cores and thirteen of the
73,515 square cores reach the exterior test. No assignment passes.

## Squares through U

A chord would give a triangle through U. Compare all 2,506,314,096
quadruples starting with P and containing U using the full matrices.
Of these, 10,276 miss. In every miss there is **exactly one U,
using only marks 0 through 4**, checked for all generating rows.

Each of marks 5 through 9 of U must therefore lead to a distinct
block outside the square. None of those neighbors can meet
either square neighbor of U or another of the five neighbors,
by the exclusion of triangles through U. None can meet the
opposite block either. Otherwise make a new square through U
and the opposite block using the new neighbor and one of the
original two intermediate blocks. Choose that original block
to be P if the opposite block is not P. An E in the new square
would contradict the separate E-U check. In the remaining case
this is another P square through U, impossible because it uses
one of marks 5 through 9. This uses only the raw restriction on
U marks, before using any detours.

Thus all five exterior blocks are mutually disjoint and each
meets the square union only in the intended mark. Every
traversed mark among these five can be replaced by the other
nine edges of a face in its neighbor, independently adding
eight. The path search builds a second U matrix by including
all such additions along each particular path. In every raw
miss replacing the U matrix by this enlarged matrix gives a
hit. All resulting cycles are simple.

## After the next grouping

The single-link tests force any R,S,V,W,X,Q to be opposite P,
so a triangle involving both is impossible. For a square take
$A$ of type P and $C$ of one of the six new types. Allow O,
T and U as the other two blocks, requiring the scheduled link
to $C$ at T or U to use the mark specified by the single-link
tests. A matrix shared by several placements is allowed if
any placement works at that link.

Of the two possible chords only $BD$ remains. A chord in the
presence of U or Q would give a triangle through the flexible
block. For U this includes a P-U triangle, and for Q use the
[earlier triangle calculation](../../boundary030/regroup/).
In all eligible cases with no chord the full matrices give a
hit. For bipartite squares with a chord the last loop of
[circuits.cpp](circuits.cpp) checks the unrestricted test
through 16, then the two possible choices of protecting the
chord at $B$ or $D$. All 85,480,560 eligible comparisons pass.
