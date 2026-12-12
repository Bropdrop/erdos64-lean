# Finite design for subcubic bipartite graphs with up to three terminals

**Search universe.** Nonempty finite simple bipartite graphs of minimum
degree two, maximum degree three, with at most three degree-two vertices
(terminals), avoiding simple C4, C8 and C16. Minimize order. This makes
the graph connected by passing to a component. Every component has a
cycle and hence order at least six. The residue of each side's degree
sum modulo three forces zero terminals, two opposite terminals, or
three on the same side. Delete a vertex from a cubic graph, or one
terminal from an opposite-terminal pair if they are nonadjacent. This
leaves a smaller instance with three terminals, since all neighbors
of the removed vertex were cubic. For adjacent opposite terminals,
delete both. The two distinct remaining neighbors are now terminals,
again a smaller instance. Consequently a minimum has exactly three
terminals, all on one side (points). The opposite side (blocks) is cubic.
Writing $v$ for the number of points, degree sums give $v-1$ blocks.

**Roots and coverage.** The no-six-cycle branch is handled analytically
in the accompanying spectral argument. For a six-cycle, its three
blocks consist of the three consecutive pairs of alternating cycle
points 0, 1 and 2, each paired with a distinct third point off the
cycle. Otherwise some two blocks share a pair, producing a C4.
At least one cycle point is cubic. Indeed if all three are terminals,
delete all six cycle vertices. The distinct third points become
degree two, and all other remaining degrees are unchanged. This leaves a
smaller instance. Rotate so point 0 is cubic. By the same pair constraint
the blocks on the cycle can now be labeled 013, 124, 025. The last block
at 0 is either 046 or 067. These are separate checkpoints, roots 1 and 2.

Retain the incidence traversal and direct pair exclusions of packet 005,
with arbitrary deficient pivot choice and consecutive new labels. Add a
branch declaring the current pivot a terminal whenever its present degree
is two and fewer than three terminals were declared earlier. Exclude
declared terminals from the deficient set and from all future insertions.
Thus a target with the future terminal at the pivot is followed when the
pivot reaches degree two. Otherwise every missing block is tried. Every
nonterminal point will reach degree three. A continuation at one pivot
orders its missing pairs by increasing smaller endpoint. Each missing pair
is disjoint from all earlier pairs used there. Fill in old labels first
within each pair and number new labels in first-appearance order. A pair
of two new points comes last. Of eligible degree-one points sharing one
incident block keep only the least label. They are interchangeable in
the current state, since none has yet been declared a terminal. Swapping
an eligible unused twin into the next pair and minimizing that pair
lexicographically preserves all earlier blocks and the current lower
bound. No other ordering constraint is carried to later pivots. A
completion with every introduced point saturated is impossible in an
accepted tree, since neither a pivot nor a packing set is then available.
Every introduced block is full, so no unseen component could attach in
a connected completion. The point cap is never exceeded and linearity
forbids repeated pairs.

**Packing.** As in packet 005 a simple path of length 6 or 14 excludes
two old points from a common future block. Each pair with no such
possibility and a further path of length 4 or 12 cannot share a fresh
partner either. Using distinct future blocks and a new shared point
would close that path to a simple C8 or C16. For each point $p$ of a
pairwise incompatible set put
$f_p=\max(0,2(3-d_p)-a_p)$, where $a_p$ counts all unexcluded deficient
old partners, before any ordering or symmetry pruning. The needed
number of distinct fresh partners is at least the sum of these scores,
minus at most the largest remaining terminal discounts. Each potential
terminal can save at most $\min(2,f_p)$ and at most three minus the
number already declared can still be terminals. The adjusted bound
must strictly exceed the number of point slots left to permit rejection.

**Checkpoints and verification.** One raw stream per root and cap, in
the same little-endian preorder format as packet 005. Each node gives
either a packing set with explicit path records or a pivot, with all
required old-pair exclusions recorded. At an expansion the terminal
child comes first when eligible, then children in lexicographic order
for all possible old and new pairs. Stream completion and exact end of
file are required. An interrupted root earns no exclusion. Retain raw
streams in separate checkpoint directories and verify before reuse.
