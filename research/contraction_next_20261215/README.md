# Full-tree contractions and stronger homogeneous terminal exclusions

15 December 2026. Continuation of `research/global-gap-geodesic`, parent commit
`165ef1f1e3543958fa788124c3afb914328c7195`.

**Result:** the homogeneous neighbour/tail bounds improve from 26/27 to
**30/31**, raising the conditional B12-10 shore bound from 66 to **74**. A new
global-minimality theorem permits simultaneous contraction of **every edge
subset of an isometric tree**, including adjacent selected edges. Its exact
path compatibility condition is stronger than raw witness-row coverage.

There is no unrestricted contradiction here. Explicit controls show why the
new contraction conditions on one geodesic can coexist when degree deficit
is allowed to grow. The remaining global task needs degree saturation or
compatibility across different trees, not another assertion that a single
geodesic has many witnesses.

All new results are written proofs with independent agent review and exact
supporting checks. They are not Lean-formalized or externally peer reviewed.
Historical Lean theorems are contextual dependencies and were not rebuilt.

## 1. An arbitrary-order homogeneous spectrum theorem

Let B be finite, connected, simple, and subcubic, with no C3, C4, or C8.
Let three distinct terminals have degree at most two. Suppose every simple
path between every terminal pair has length in

\[
 H=\{7\}\cup\{12,13,14,\ldots\}.
\]

Put `N=|V(B)|` and `D=sum_v(3-deg_B(v))`. Then

\[
 \boxed{D\le7\quad\Longrightarrow\quad N+D\ge36.}
\]

This does not require a local cut inequality, matching input/output flags,
a prescribed number of leaves, or C16-freeness inside B. The full path-spectrum
hypothesis is essential; a lower bound on shortest distances alone is weaker.

The complete proof is [HOMOGENEOUS_GAP.md](neighbors/HOMOGENEOUS_GAP.md).

### The two tree shapes and their contradictions

If N+D<36, parity gives N+D<=34. The earlier Steiner inequality
`N+D>=2tau+4` makes a minimum terminal-connecting tree have tau<=15 edges.
Its terminal-path lengths lie in H, have even sum, and satisfy the triangle
inequalities. Only `(7,7,12)` and `(7,7,14)` remain. The tree arms are therefore
`(1,6,6)` or `(0,7,7)`.

The proof shows the tree is induced and its outside contacts are distinct.
Let X be its outside neighbours and Y the remaining vertices. For arms
`(1,6,6)`, the H restriction makes B[X] a matching with isolated vertices and
limits each Y vertex's X-neighbours. Degree counting gives

\[
 2N+3D\ge76,
\]

whereas N+D<=34 and D<=7 give 2N+3D<=75.

For arms `(0,7,7)`, X edges can connect only same-arm depths differing by
three. The permitted components have at most three vertices. Counting gives

\[
 9N+11D\ge322,
\]

but the assumed budget gives at most 320. Both cases are impossible.

A stronger bound for the first tree shape is preserved separately:
`N+2D>=46`. It implies intermediate order at least 34 and tail order at least 37
**for that Steiner shape**. It does not raise the general 30/31 conclusion,
because new tree shapes become possible when N+D reaches 36.

### The first remaining boundary has one tree shape

The final review strengthens the second fixed-shape count as well:
for arms `(0,7,7)`,

\[
 3N+5D\ge124+2D_X+5D_Y\ge124.
\]

At N+D=36 and D<=7, the first shape would require 36+D>=46,
while the second would require 108+2D>=124. Both are impossible.
The minimum connecting tree therefore has exactly 16 edges, with its
terminal-path lengths `(7,12,13)` and arms **`(3,4,9)`**, up to relabeling.
This is the unique remaining minimum-tree shape at that boundary.
These are tree-path lengths, not necessarily actual graph distances.
The complete extra count is in [REVIEW.md](review/REVIEW.md), section 7.
The `(3,4,9)` case remains unresolved.

### Consequences for the twelve-block program

The certified homogeneous B12-10 spectrum `{3,4,5,6,8,9,10}`, together with
the two matching crossing edges, forces all neighbouring simple pair paths
into H. Therefore:

| Configuration | Previous bound | New bound |
|---|---:|---:|
| Homogeneous intermediate neighbour, D=6 | 26 | **30** |
| Whole expanded homogeneous terminal tail, D=5 | 27 | **31** |
| B12-10 between two homogeneous expanded tails | 66 | **74** |

The last row is `31+12+31`. Its application retains the parent proof's
homogeneous bypass exclusion. No claim is made that every counterexample
contains B12-10 or has this interface assignment. The previous same-part
bipartite bounds 36/37 remain stronger in that narrower case.

## 2. Three-terminal excess improves all three geodesic bounds

Under the same graph and terminal-degree hypotheses, without requiring the
homogeneous H spectrum, write

\[
 d=d(p,q),\qquad u=d(p,w),\qquad v=d(q,w),\qquad e=u+v-d.
\]

The nonnegative integer e measures the third terminal's excess over the
p-q distance. It uses actual graph distances, not arbitrary tree-path lengths.
The positive deficit terms retained in the previous proof now yield:

\[
 3N+4D\ge7d+15+c(e),\qquad
 c(0)=0,\ c(1)=3,\ c(e)=4\ (e\ge2).
\]

If e>0 and lengths d+1,d+2,d+3 are absent from the full simple p-q path
spectrum, then

\[
 N+2D\ge3d+9.
\]

If e>0 and all lengths d+1 through d+5 are absent, then

\[
 2N+5D\ge7d+22.
\]

The strict excess condition cannot be dropped: a graph consisting of one
p-q path, with w internal, has e=0 and attains the previous weaker constants.

The new contribution is the compulsory cost of a third deficient terminal
outside a chosen geodesic. When its two distances have excess two, an
attachment in the first outside layer must be isolated; otherwise an outside
edge shortens one endpoint distance. The gap versions retain analogous
isolated-vertex terms in the next layers. Full derivations and the sharpness
controls are in [THREE_TERMINAL_EXCESS.md](review/THREE_TERMINAL_EXCESS.md).

For example, actual distances `(7,7,12)` give d=12,e=2, hence
`3N+4D>=103`. This alone excludes N26/D6 and N27/D5. The homogeneous theorem
above is stronger because it additionally exploits the entire H spectrum.

## 3. Exact integration across all 121 twelve-block profiles

The new screen retains the previous exact old-block path spectra and parity
logic. It computes e separately for each pair in each candidate actual
distance triple. No odd-sum restriction is imposed on general graphs.
Opposite-parity paths are excluded only in the bipartite modes.

Relative to the already strengthened screen in the parent commit:

| Neighbour hypothesis | Improved by excess bounds alone | Improved after also using the homogeneous theorem |
|---|---:|---:|
| General subcubic | 4 | **5** |
| Bipartite | 21 | **21** |
| Bipartite, all terminals in one part | 50 | **50** |

These are additional improvements over the previous iteration, and the rows
overlap. The combined general improvements are T005: 26 to 28, T062: 16 to 18,
T098: 26 to 28, T112: 26 to 28, and T059: 26 to 30. In the bipartite mode, 19
profiles gain two vertices and two gain four. All 50 same-part improvements
gain two vertices.

Only T059 has all three spectra forced into H. Consequently the homogeneous
theorem is a single extra profile filter, kept separate from the independently
audited excess-only calculation. Its general threshold rises from 26 to 30 and
its bipartite threshold rises from 26 to 30; its same-part threshold remains 36.

The independent audit imports neither the root calculation nor its old
calculator. Direct completed-cycle power tests and a different triangle search
reproduce all 363 preceding thresholds and all 363 excess-only thresholds. The
combined H composition is also independently reviewed.

Files:

- [profile_excess.py](profiles/profile_excess.py) and
  [profile_excess.json](profiles/profile_excess.json): all cases and witnesses.
- [profile_excess_audit.py](review/profile_excess_audit.py) and
  [profile_excess_audit.json](review/profile_excess_audit.json): independent
  arithmetic implementation and agreement receipt.
- [combine_profile_bounds.py](profiles/combine_profile_bounds.py) and
  [combined_profile_bounds.json](profiles/combined_profile_bounds.json): exact
  composition with N>=30 for H-restricted deficit-six neighbours.

A retained distance triple is only an arithmetic possibility. None of these
files asserts that a graph exists at its retained threshold.

## 4. Global minimality permits every subset of an isometric tree

Let G be a globally minimum-order actual counterexample to Erdős–Gyárfás,
compared against all finite simple minimum-degree-three graphs, including
mixed-degree graphs. Let T be a nontrivial isometric tree in G, and suppose
none of its edges belongs to a triangle of G.

For **every nonempty subset S of E(T)**, including adjacent selected edges,
simultaneously contract the components of the selected forest. The resulting
graph remains simple and has minimum degree at least three.

The exact degree calculation for a selected subtree on k vertices is

\[
 \sum_{v\in U}\deg_G(v)-2(k-1)\ge k+2\ge3.
\]

There is no degree loss from parallel-edge simplification. An outside vertex
cannot contact T twice, and two edges between distinct selected subtrees would
create a cycle in the induced tree. The quotient has |V(G)|-|S| vertices.

Global minimality therefore supplies a dyadic cycle in the quotient. Its
simple lift C satisfies

\[
 \boxed{0<|S\cap E(C)|=|C|-2^{\lfloor\log_2|C|\rfloor}.}
\]

Every selected component must meet C in at most one contiguous path, allowing
a single vertex or no contact. This compatibility requirement is part of the
conclusion.

The metric fact making the exact excess possible is valid in any graph:

\[
 |E(C)\cap E(T)|\le |E(C)\setminus E(T)|
 \quad\text{when T is isometric.}
\]

Replace the outside pieces of C by their unique T paths. The resulting closed
walk crosses each tree-edge cut evenly. Every tree edge used once by C must
be crossed again by the replacement paths, whose total length is no greater
than the actual outside length.

If the quotient cycle has length P and the lift inserts s selected edges,
then |C|=P+s and the metric inequality gives s<=P. Equality at s=0 or s=P
would already give a dyadic cycle in G. Thus 0<s<P, making P exactly the
preceding power of two.

This extends selections inside a tree beyond matchings. The existing
arbitrary-location matching theorem remains a separate useful result; neither
theorem subsumes the other without its structural assumptions.

The complete proof is [GEODESIC_SUBSETS.md](contraction/GEODESIC_SUBSETS.md).

## 5. Path witnesses have an exact gap condition

On a d-edge geodesic Q, put A=E(C) intersect E(Q). Order the components of
C intersect Q, including isolated contact vertices. Let B_j be each intervening
nonempty interval of Q edges not used by C.

The cycle projects to a simple cycle after contracting S exactly when

\[
 B_j\not\subseteq S\quad\text{for every gap interval }B_j.
\]

Thus a signature `(r,A,{B_j})`, with r the positive excess over the preceding
power, witnesses S precisely when

\[
 |A\cap S|=r,\qquad B_j\not\subseteq S\text{ for every }j.
\]

One-edge gaps recover selected chords; longer gaps are additional restrictions
from adjacent contractions. Recording just the edge-count equation loses
genuine simplicity conditions.

### A concrete failure of raw-row coverage

The theta graph with branch lengths 1,4,5 has only cycles of lengths 5,6,9. Choose the
geodesic Q=a-u-v in branches `u-v` and `u-a-b-c-v`.

The C5 witness has target 1 and uses both Q edges. The C9 witness has target 1
and uses the first Q edge, with the second as a gap. These raw rows cover all
three nonempty subsets of Q. But selecting both edges contracts the graph
to a triangle and a five-cycle sharing one vertex. There is no dyadic simple
cycle: the apparent length-eight C9 image is a closed walk, not a simple cycle.

This nine-vertex graph has minimum degree two, so it is a control for the
compatibility test, not a counterexample to the conjecture.

### Joint covering constraints, and their limitation

The full d-dimensional Boolean cube now applies. It forces at least d distinct
witness rows and permits distinct representatives across selected-set sizes
1 through d. The polynomial/Hall argument is inherited; the stronger selection
domain is new.

Keeping the gaps gives an exact witness probability under independent selection
with probability p. For a=|A| and b_j=|B_j| it is

\[
 f_\sigma(p)=\binom ar p^r(1-p)^{a-r}\prod_j(1-p^{b_j}).
\]

Every minimum counterexample must therefore satisfy, after duplicate signatures
are removed,

\[
 \sum_\sigma f_\sigma(p)\ge1-(1-p)^d\qquad(0<p<1).
\]

This is a necessary test for a complete signature family. It does not provide
an upper bound on all possible signatures.

## 6. A sharp control prevents overstating the global result

For any d>=2 and dyadic P>=4d, construct a separate d-edge path Q in parallel
with a padded series chain of d-1 vertex-disjoint C5 gadgets. The chain offers
outside path lengths P+1-d through P. The complete cycle set consists of local
C5s and the outer lengths P+1 through P+d, so the graph avoids every dyadic
cycle.

It is simple, subcubic, and 2-connected, with

\[
 N=P+2d-1,\qquad |E|=P+3d-2,\qquad D=P+1.
\]

For any nonempty S in Q, choose the outer cycle of length P+|S|. It contains
all Q edges and projects to a simple P-cycle. Hence all subset witnesses on
this geodesic coexist, with exactly d relevant signatures. The weighted cover
inequality is an equality by the binomial theorem.

The escape is explicit: D=P+1 grows with d. This is not a minimum-degree-three
counterexample and does not establish compatibility on every other tree.
It proves that one-geodesic witness coverage alone cannot finish the global
argument, even when simplicity and all dyadic scales are retained.

The next pressure must involve degree saturation or compatibility between
different isometric trees. Merely repeating the d-row lower bound is insufficient.

## 7. A primitive quotient also admits variable dyadic factors

The parallel packet 094 gives an exact characterization for fixed-component
dyadic scaling via nonbridge series classes. We tested the possible stronger
claim that variable per-cycle factors would force uniformity in a primitive
cubic quotient. It is false already for K4.

Give four square edges weight r and the two diagonals weights 4r and 10r, with
r dyadic. The four triangles lift to 6r,6r,12r,12r, and the three four-cycles
lift to 4r,16r,16r. Every individual multiplicative factor is dyadic, although
the weights are unequal and all series classes are singletons.

This does not contradict packet 094's fixed-factor theorem. It shows that the
larger variable-factor strategy genuinely goes beyond fixed-component balancing,
even in a 3-edge-connected cubic quotient. The resulting subdivision contains
dyadic cycles, and no theorem forcing such a model in a counterexample has
been proved.

See [VARIABLE_K4.md](scaling/VARIABLE_K4.md), its exact expanded-cycle checks,
and the complete bounded weight search. No unbounded classification of weight
assignments is asserted.

## 8. Verification and preservation scope

The packet includes:

- Written proofs of the homogeneous theorem, third-terminal excess bounds,
  full-tree subset contraction, exact path compatibility, and the K4 control.
- Independent adversarial review of the proofs and explicit controls.
- Independent reproduction of all 363 preceding and 363 excess-only thresholds.
- 169 repeated-contact exclusions, 169 contact-edge checks, 286 three-contact
  stars, 78 stronger two-contact exclusions, and 124 deficit cases for the
  homogeneous proof.
- 49,491 cycle/subset comparisons and 915 exact weighted-count checks for the
  contraction controls, including actual quotient-cycle enumeration.
- Actual cycle enumeration for four expanded K4 controls, and all 1,000,000
  labelled weights in {1,...,10}^6 as bounded supporting evidence.

All scripts use the Python standard library and the explicitly identified
parent inputs. The local checks support written arbitrary-order proofs;
they are not substituted for those proofs. `verification_manifest.json`
records file hashes and replay scope. The consolidated independent review is
[REVIEW.md](review/REVIEW.md).

The environment had reset at this turn's start. Required inputs were restored
byte-exact from their recorded Git blobs. Packets 093 and 094 were read afresh;
the new homogeneous proof does not depend on 093's finite ball-completion
enumeration. No paid computation, merge, or new claim of a full solution.

**Remaining obligation:** show that a globally minimum-degree-three
counterexample cannot simultaneously satisfy all its compatible contraction
witness conditions, or supply another exact descent. The present results
strengthen that target and exclude more local families, but do not discharge it.
