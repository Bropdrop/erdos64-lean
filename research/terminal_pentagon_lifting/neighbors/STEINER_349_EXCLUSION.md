# The (3,4,9) Steiner boundary cannot occur

15 December 2026. A written graph-theoretic proof with a separately implemented
local checker. This is an extension of the homogeneous terminal argument,
not a solution of the unrestricted Erdős–Gyárfás conjecture. No Lean check or
external peer review is claimed.

## Result and exact dependency

Let `G` be a finite connected simple subcubic graph with no cycles of lengths
3, 4, or 8. Let `a,b,c` be distinct vertices of degree at most two. Assume
every simple path between each terminal pair has length in

    H = {7} union {12,13,14,...}.

Write `N=|V(G)|` and `D=sum_v(3-deg_G(v))`. The preceding packet proves
`D<=7 => N+D>=36` and proves that equality requires a minimum terminal
Steiner tree with arms `(3,4,9)`. The argument below excludes that equality.
Consequently,

    D <= 7  =>  N+D >= 38.

This uses only the preceding theorem and its equality-shape reduction.
The new equality exclusion itself is proved here from the graph hypotheses.
It does not assume that the whole Steiner tree is isometric.

For a homogeneous B12-10 interface the consequences are intermediate order
at least 32 (`D=6`), entire expanded tail order at least 33 (`D=5`), and
conditional shore order at least `33+12+33=78`. The old homogeneous bypass
exclusion remains an input to the shore application. None of these claims
forces such an interface to exist in an arbitrary counterexample.

## 1. Set up the hypothetical equality tree

Suppose `N+D=36` and `D<=7`. Let `T` be the required minimum connecting tree,
with centre `o`, arm vertices

    A_1,A_2,A_3;  B_1,B_2,B_3,B_4;  C_1,...,C_9,

and terminals `a=A_3`, `b=B_4`, `c=C_9`. The tree has 16 edges and 17 vertices.
Its three terminal paths have lengths 7, 12, and 13.

A useful minimality observation is the following. If an external path of
length `h`, with interior disjoint from `T`, joins depths `i,j` on different
arms, then `i<=h` and `j<=h`. Otherwise delete the longer arm segment from
`o` to its contact, discard its unneeded interior vertices, and add the
external path. The other two terminal branches remain joined at `o` and
the resulting connected terminal subgraph has fewer than 16 edges. On a
single arm an analogous shortcut forces the contact-depth difference to
be at most `h`.

The tree is induced. A same-arm chord would shorten a tree arm. A chord
across arms has `h=1`, so both depths must equal one by the observation;
the chord would then form a triangle. Chords from `o` are same-arm shortcuts.

Every tree vertex has at most one neighbour outside `T`: noncentral internal
vertices have two tree neighbours; each terminal has degree at most two in
`G`; and `o` already has degree three in `T`.

## 2. No outside vertex has two tree contacts

Such a vertex would give an external path of length two between two distinct
noncentral contact sites. If the sites lie on one arm, the depth difference
is at most two by minimality; differences one and two create C3 and C4.

For different arms, both contact depths are at most two. Call them `i,j`.

* On the A and B arms, the direct replacement terminal path has length
  `9-i-j`. If `i+j=2` the ear creates C4. If `i+j` is three or four this
  terminal path has length six or five, outside `H`.
* On the A and C arms, the corresponding path has length `14-i-j`.
  The sum-two case creates C4; sums three and four give forbidden lengths
  eleven and ten.
* On the B and C arms, use the simple path that starts at `a`, follows A to
  `o`, follows C to `C_j`, crosses the outside vertex to `B_i`, then follows
  B to `b`. Its length is `9+j-i`, one of eight, nine, or ten, all forbidden.

Every displayed path is simple: its tree portions lie on disjoint arm
segments and the connector interior is outside `T`. Extra graph edges do
not invalidate a chosen simple path. This also excludes a vertex with three
tree contacts, because any two of its contacts already contradict a case.

Thus all edges between `T` and its outside neighbours form a matching.

## 3. Equality uses every outside degree

Let `X` be the outside neighbours of `T`, and `Y=V(G)\(V(T) union X)`.
Let `D_T,D_X,D_Y` be the respective deficit sums and write `x=|X|`, `y=|Y|`.
Since `T` is induced and all contacts are distinct,

    x = 3*17 - D_T - 2*16 = 19-D_T.

Using `N=17+x+y` and `D=D_T+D_X+D_Y`, the equality `N+D=36` becomes

    y + D_X + D_Y = 0.

All terms are nonnegative. Hence `Y` is empty, every vertex of `X` has graph
degree three, all deficit is on `T`, and

    x = 19-D >= 12.

Each vertex of `X` has exactly one neighbour in `T`, so `G[X]` is a simple
2-regular graph. In particular every vertex of `X` belongs to a cycle in
`G[X]`.

## 4. All possible edges between outside contacts

An edge of `G[X]` gives an external path of length three between two distinct
contact sites on `T`. The following list contains every possible contact
pair; it is a necessary list, not a claim that arbitrary combinations occur:

| Contact location | Only possible pairs |
| --- | --- |
| One A arm | none |
| One B arm | `B_1 B_4` |
| One C arm | `C_i C_j` with `|i-j|` equal to 2 or 3 |
| A and B arms | `A_1 B_2`, `A_2 B_1` |
| A and C arms | none |
| B and C arms | `B_1 C_3` |

Here is the full derivation.

For contacts on one arm put `d=|i-j|`. Minimality gives `d<=3`; `d=1`
creates C4. On A, the a-b detour has length `10-d`, which is eight or nine
because the A arm has only three vertices. On B the same detour permits only
`d=3`, giving `B_1 B_4`. On C the a-c and b-c detours have lengths `15-d`
and `16-d`; both allow `d=2,3`. No whole-tree isometry is being used.

For contacts on different arms the minimality observation gives `i,j<=3`.
For arm lengths `u,v,w`, the three simple terminal paths supplied by the
connector have lengths

    u+v+3-i-j,  u+w+3+j-i,  v+w+3+i-j.

For A-B, the first expression is `10-i-j`, at most eight. Membership in
`H` requires it to be seven, so `i+j=3`. This gives exactly the two listed
pairs. Their other paths have lengths at least twelve.

For A-C, the direct path `15-i-j` belongs to `H` only if `i+j<=3`, since
`2<=i+j<=6`. But the a-b path `10+j-i` has length between eight and twelve,
so membership in `H` requires `j-i>=2`. These two inequalities are
incompatible with positive `i,j`.

For B-C, the a-b path is again `10+j-i`. Thus `j-i>=2`, and `1<=i,j<=3`
forces `i=1,j=3`. The other paths then have lengths twelve and thirteen.

This proves the complete necessary list.

## 5. The cycle-support contradiction

Make a graph `K` whose vertices are all sixteen contact sites and whose
edges are exactly the pairs in the table. The actual graph `G[X]`, mapped
injectively to its tree contacts, is a subgraph of `K`.

Every cycle of `K` is contained in `{C_1,...,C_9}`. To see this directly,
`A_1 B_2` is an isolated edge; `A_3` and `B_3` are isolated; and the vertices
`A_2,B_4,B_1` form a tree attached to the C sites by the sole edge `B_1 C_3`.
None of those edges can belong to a cycle. Equivalently, pruning vertices
of degree at most one leaves only C-arm sites.

Every vertex of `G[X]` belongs to a cycle. Its injective contact map must
therefore use at most nine sites. This gives `x<=9`, contradicting `x>=12`.

The assumed boundary `N+D=36` is impossible. Since `N+D` is even and the
preceding theorem already gives `N+D>=36`, the stated bound `N+D>=38`
follows.

## 6. Independent exact verification

Run `python3 -I check_shape_349.py` in this directory. This standalone script
imports no repository verifier. It constructs the labelled tree and checks
all 120 unordered contact pairs with a two-edge ear, then all 120 pairs
with a three-edge ear. It independently enumerates actual simple terminal
paths and cycles, computes the exact three-terminal Steiner value as
`min_v(d(v,a)+d(v,b)+d(v,c))`, and rejects any shorter tree.

The results are zero possible repeated contacts and exactly the seventeen
contact edges in the table (thirteen are on the C arm). Iterative degree-one
pruning leaves only the nine C sites. `shape_349_certificate.json` records
every local case, including rejection evidence. These local checks support
the proof; they do not enumerate all large graphs or establish a general
Erdős–Gyárfás contradiction.
