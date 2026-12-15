# Independent audit of finite-cap sharpness

15 December 2026. Review of
`../sharpness/FINITE_CAP_SHARPNESS.md` by the global-descent agent.

**Result: PASS for the arbitrary-cap existence proof and the gadget projection
arguments.** This audit did not re-run the separate 6,526-vertex explicit
control or its bounded voltage search; its scope is the unlimited written
proof, including the finite permutation quotient construction.

## 1. Separating a reduced word by finite permutations

For a reduced word of length m, the construction uses the distinct vertices
0,...,m. Requirements on a generator can share a domain or an image only at
an intermediate vertex j, through the consecutive steps j and j+1. An
inconsistent domain requires the consecutive letters s^-1,s; an inconsistent
image requires s,s^-1. Both are excluded by free reduction. Requirements on
nonconsecutive steps use disjoint possible endpoint indices.

Each generator's partial map is therefore injective. Its unused domains and
images have equal cardinality, so it extends to a permutation. With the right
action convention used in the note, each positive or inverse letter sends
j-1 to j at the required step; the whole word sends 0 to m and is nonidentity.

There are finitely many nonempty reduced words through the prescribed length
L and finitely many generators. Taking the product of the finite permutation
representations and then the generated subgroup Q is therefore legitimate.
Every such word remains nonidentity in at least its own factor.

**Important point correctly handled by the note:** being nonidentity does not
mean a permutation has no fixed points on its original set. The cover uses
the regular multiplication action on Q, not the original permutation sets.
In that action a nonidentity voltage cannot close at any fibre coordinate.

## 2. The finite voltage cover

Local bijectivity, preserved degrees, and preserved bipartition follow
directly from the prescribed lifted edge for each base incidence. The cover
is simple because the base graph has neither loops nor parallel edges.

Connectivity follows from identity labels on a spanning tree and from the
fact that the oriented non-tree edge labels generate Q. Starting at one base
vertex, a tree path, one chord and the return tree path multiply the fibre
coordinate by that chord generator or its inverse. These moves reach every
element of Q, and tree paths then reach every base vertex.

A simple lifted cycle projects to a cyclically nonbacktracking closed base
walk. An immediately reversed base edge would, by local bijectivity, be the
same lifted edge reversed, contradicting simplicity.

Its non-tree-edge word cannot reduce to empty. If it has no letters, the walk
is a nonempty closed walk in a tree and contains an immediate reversal. If
its word reduces to empty, consider a first adjacent inverse pair before any
word cancellation. The tree-only segment between the two inverse chord
traversals starts and ends at the same vertex. A nonempty such segment has
an immediate reversal; an empty segment makes the two chords themselves an
immediate reversal. Both are impossible.

Thus a projected cycle of length at most L gives a nonempty reduced word of
length at most L. That word is nonidentity in Q, contradicting closure in
the regular voltage cover. This proves the required unbounded-girth finite
cover statement. Increasing L makes orders unbounded because a finite graph
with a cycle has girth at most its number of vertices.

## 3. Host cycle projection to a macro closed trail

The gadget replacement gives a bijection between exterior host edges and
macro edges. A simple host cycle cannot repeat an exterior edge, so its
projection is a nonempty closed **trail**, even if it visits a gadget more
than once. A nonempty closed trail contains a simple macro cycle and thus
uses at least g exterior edges when the macro girth is g.

In the 5-regular construction, every transition between consecutive exterior
edges occurs inside a gadget at distinct ports. Its internal path has at
least one edge. With m exterior edges this gives host length at least 2m,
and hence at least 2g.

In the (5,3)-biregular construction, the macro closed trail alternates between
gadgets and centres. Exactly m/2 transitions occur inside gadgets, again at
distinct ports with positive internal cost. The resulting host length is at
least 3m/2 and hence at least 3g/2. Repeated gadget visits do not invalidate
either count.

These inequalities correctly make every host cycle through the selected
finite cap internal to one theta gadget. The restriction B>=6 is sufficient
to identify all pentagons as the gadget pentagons as well.

## 4. Exact density and matching counts

For a 5-regular macro graph on q vertices, the host has 7q vertices and
5q/2 exterior edges. Each port receives one exterior edge and every gadget
edge belongs to a pentagon. Thus F is precisely that exterior matching and
has size 5|V(G)|/14.

For a (5,3)-biregular macro graph with b gadget vertices and c centres,
5b=3c. The host has 7b+c=26b/3 vertices. The F-subgraph is a disjoint union
of c three-edge stars: different centres meet distinct port vertices, even
when they meet the same gadget. Selecting one edge per centre and taking
all centres as a vertex cover certifies matching number c=5|V(G)|/26.

The proposed base graphs K5,5 and K3,5 have the required degrees, are simple
and connected, and contain cycles, so the finite-cover lemma applies.

## 5. Logical boundary

The quantification is correct: for every fixed finite cap there are equality
examples of arbitrarily large order. It does not produce one finite graph
avoiding every dyadic length, and it does not contradict an improvement
derived from the complete all-scale dyadic exclusion. In particular it can
coexist with the root's proposed all-scale theta-region bound, if that bound's
separate proof succeeds.

No issue or counterexample to the unlimited finite-cap sharpness proof was
found in this independent review.
