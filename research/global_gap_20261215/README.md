# All-order geodesic bounds and the remaining global gaps

15 December 2026. Continuation of the twelve-vertex block classification.

**Outcome:** three stronger analytic bounds now exclude additional families of
larger blocks, and a complete arithmetic application improves 44 of the 121
general twelve-block profiles. Independent investigations also prove that two
tempting global shortcuts do not follow from the available finite premises.
The unrestricted Erdős–Gyárfás conjecture is not proved or refuted here.

The parent is `e316d9cb31c99e4d15a44f191dc43b62e9850f7a` on
`research/twelve-block-families`. This continuation is preserved separately on
`research/global-gap-geodesic`. The parent contains the ten twelve-vertex
shapes, 127 marked interface classes, 121 path-spectrum profiles, independent
classification checks, and the earlier all-order three-terminal inequalities.
Those files are inputs; their full classification is not rerun in this packet.

These are written mathematical arguments with independent agent review and
exact computational checks. They have not been formalized in Lean or externally
peer reviewed. No claim of priority over the mathematical literature is made.

## 1. Three bounds valid at every graph order

Let B be finite, connected, simple, and subcubic, with no cycles of lengths
3, 4, or 8. Let p and q be distinct vertices of degree at most two. Write

\[
 N=|V(B)|,\qquad D=\sum_v(3-\deg_B(v))=3N-2|E(B)|,
 \qquad d=\operatorname{dist}_B(p,q).
\]

Then the following implications hold:

| Additional hypothesis | Proven inequality | For an intermediate block, D=6 |
|---|---|---|
| None | `3N+4D >= 7d+15` | `3N >= 7d-9` |
| No simple p-q paths of lengths d+1,d+2,d+3 | `N+2D >= 3d+7` | `N >= 3d-5` |
| No simple p-q paths of lengths d+1 through d+5 | `2N+5D >= 7d+17` | `2N >= 7d-13` |

The missing lengths refer to **all simple terminal paths**, not just shortest
paths. They can follow from the old block's exact spectrum, bipartite parity,
or the elementary upper bound N-1 on a simple path's length. Intermediate
blocks have even order; expanded terminal tails have D=5 and odd order.

All three displayed inequalities attain equality on a graph consisting of a
single p-q path. This establishes the stated constants' sharpness in the full
class, but does not establish optimal growth coefficients at fixed D.

### Why the proof extends beyond finite catalogs

Fix a shortest path P and examine its outside neighbors X. Every P-X edge is
part of a matching: a repeated outside contact would give a triangle, a
four-cycle, or a shortcut, and every path vertex has at most one free degree.
Number the path vertices by integer positions.

An edge in X can join only contacts two or three positions apart. Four
consecutive X vertices leave just two possible contact patterns, and both
contain an eight-cycle. Thus every X component has at most three vertices.
A vertex farther out that meets an endpoint of a three-vertex X component
cannot use all three of its incidences to meet X. This extra capacity loss
gives the coefficient 7/3 in the first bound.

Three missing successor lengths force X to be a matching and every next-layer
vertex to have at most one X neighbor. Five missing lengths constrain one more
layer. Degree counting, with all deficits retained explicitly, gives the two
stronger inequalities. The proofs do not bound the total order or enumerate
possible whole graphs.

Full arguments and sharpened deficit terms are in [LARGE_CORES.md](LARGE_CORES.md).
Independent local proofs and explicit cycle/shortcut witnesses are in
[ADVERSARIAL.md](ADVERSARIAL.md).

## 2. Applying the bounds to every twelve-block profile

An old internal path of length l, a neighboring terminal path of length m, and
two matching interface edges give a simple cycle of length `l+m+2`. Thus a
neighboring pair must avoid every positive length

\[
 2^k-l-2\qquad(k\ge2)
\]

for every l in the certified old path spectrum. The rule retains actual
lengths; it does not use unweighted kernel contraction.

[profile_bounds.py](profile_bounds.py) combines this rule with the three new
inequalities, the inherited Steiner lower bounds, the cyclic metric inequality,
the triangle inequalities, and integer/parity constraints. It covers all 121
profiles for larger intermediate neighbors, meaning even N at least 14 and
D=6. It evaluates three assumptions separately:

| Neighbor assumption | Profiles with a strictly stronger order bound |
|---|---:|
| General subcubic neighbor | 44 of 121 |
| Actual neighboring graph is bipartite | 44 of 121 |
| Bipartite, all three terminals in one part | 42 of 121 |

The rows overlap and must not be added. Comparison uses the same arithmetic
screen before and after the new inequalities. In bipartite cases, all paths
for one terminal pair have the same parity, so every odd increment from its
shortest length is automatically absent. This matters for the gap bounds.

For the general case the improvements are:

| Previous lower bound | New lower bound | Number of profiles |
|---:|---:|---:|
| 14 | 16 | 4 |
| 20 | 22 | 2 |
| 22 | 24 | 13 |
| 24 | 26 | 25 |

In the bipartite case, 33 improved profiles gain two vertices, eight gain four,
and three gain six. For example, T021 has a pair whose first admissible distance
is eight. Its next five lengths are absent by the combination of exact cycle
complements and parity, so `2N >= 7*8-13 = 43`; even N must be at least 22.
The prior arithmetic threshold was 16.

A surviving arithmetic triple is **not** a graph construction or evidence of
realizability. The output proves exclusions below the retained threshold; it
does not certify existence at that threshold. Likewise, these bounds are
necessary conditions on an occurrence of the specified interface, not a proof
that every counterexample contains one of these blocks.

[profile_bounds.json](profile_bounds.json) records every case, its input spectra,
old and new thresholds, and a distance triple not excluded by the arithmetic.
An independently written calculation uses direct power-of-two tests and a
different triple-search organization; see [PROFILE_AUDIT.md](PROFILE_AUDIT.md)
and its accompanying script and receipt.

## 3. Uniform improvement for B12-10

B12-10 is the twelve-vertex subdivision of K3,3 in which a perfect matching is
left unsubdivided and each other edge is subdivided once. Its six ports split
into the spectrum groups `{0,3,4}` and `{1,2,5}`. Every pair within one group
has the certified internal path spectrum

\[
 L=\{3,4,5,6,8,9,10\}.
\]

These groups are not bipartition classes; B12-10 itself is not bipartite.
Every selection of three ports contains one same-group pair. The corresponding
neighboring simple-path spectrum must be contained in the necessary relaxation

\[
 H=\{7\}\cup\{12,13,14,\ldots\}.
\]

If the actual shortest distance is seven, the three-gap bound applies. If it
is at least twelve, the general geodesic bound applies. Consequently, for a
**complete three-edge matching interface** to a connected neighbor satisfying
the stated cycle and degree assumptions:

| Neighbor type | Necessary order |
|---|---:|
| Intermediate block, D=6 | at least 16 |
| Entire expanded terminal tail, D=5 | at least 19 |
| Bipartite intermediate block | at least 18 |
| Bipartite entire expanded tail | at least 21 |

For the bipartite rows, if d=7 then lengths 8,9,10,11 are already forbidden
and length 12 has the wrong parity. The five-gap theorem gives `N>=18` when
D=6 and odd `N>=21` when D=5. For d>=12 the general theorem gives at least
26 or 27 respectively, so the displayed uniform bounds follow.

This assertion does not cover a two-block that bypasses one interface edge.
Such bypasses retain their separate exact transfer rule. It also does not
raise the earlier stronger homogeneous-interface bounds 26/27 or the
same-part homogeneous bipartite bounds 36/37.

At homogeneous order 26 with D=6, or order 27 with D=5, the new geodesic
bound restricts every terminal distance to at most twelve. Together with the
previous distance-sum bound, only `(7,7,7)` or `(7,7,12)`, up to permutation,
remain possible. These remaining triples have not been eliminated.

## 4. Exclusions at arbitrarily large dyadic scales

For a strong B12-10 pair, the old block plus its two crossing edges supplies
offsets `S={5,6,7,8,10,11,12}`. At every dyadic q, the positive members of
`q-S` are forbidden neighboring path lengths.

If the actual shortest distance is `q-13` or `q-9`, its next three lengths
are forbidden. Thus the corresponding intermediate orders satisfy

\[
 d=q-13\Longrightarrow N\ge3q-44,\qquad
 d=q-9\Longrightarrow N\ge3q-32.
\]

Some other certified pairs have the consecutive old spectrum `{3,...,11}`,
so their crossing offsets contain `{5,...,13}`. If their shortest distance
is `q-14`, the next nine lengths are forbidden, and the five-gap theorem plus
even order gives `N >= 7q/2-54` for q at least 32.

| Pair type | q | Actual shortest distance | Necessary intermediate order |
|---|---:|---:|---:|
| B12-10 strong pair | 32 | 19 | 52 |
| B12-10 strong pair | 32 | 23 | 64 |
| Consecutive offsets 5 through 13 | 32 | 18 | 58 |
| B12-10 strong pair | 64 | 51 | 148 |
| B12-10 strong pair | 64 | 55 | 160 |
| Consecutive offsets 5 through 13 | 64 | 50 | 170 |

Each starting distance must also pass the other forbidden-length tests. These
are all-scale implications, not claims that those distances occur. A family
with one of these distance rules and too few vertices is excluded at every
scale. Larger graphs above the bounds remain possible under these inequalities.

## 5. Why a fixed cycle cap cannot remove all large blocks

For every fixed C at least eight, there are arbitrarily large finite simple
2-connected graphs B with:

- exactly six degree-two vertices and all other vertices degree three;
- `3|A|-2e(B[A]) >= 5` for every vertex subset A of size at least three;
- no cycle of any length at most C;
- all fifteen port-pair distances greater than C.

The proof takes a high-girth cyclically 5-edge-connected cubic graph and deletes
three far-apart matching edges. It verifies the full cut inequality, not just
the total deficit. The necessary cubic graphs exist by Karabáš, Máčajová,
Nedela, and Škoviera, Theorem 5.3 [1]. A constructive finite-group variant gives
bipartite examples, using the vertex-transitive cyclic-connectivity theorem [2].
The new block construction and its consequences are proved in [ADVERSARIAL.md](ADVERSARIAL.md).

At any fixed transfer cap C, these blocks have **zero local D/E/F path tensors**.
Here the tensor D is the older transfer notation, distinct from the degree
deficit D used above. Every new crossing cycle and every output-port path is
already longer than C. Such a block accepts any realizable valid incoming state
and leaves an empty retained outgoing profile.

Therefore an acyclic transfer graph obtained from the small catalog cannot be
extended to all block orders merely by choosing a larger fixed cap. The
unrestricted local block class contains this behavior at every fixed cap.

The exact quantifiers are

\[
 \forall C\ \exists B_C\text{ passing the tests through }C,
\]

not one finite B that passes the tests at every cap. A block B_C may contain
a larger dyadic cycle. Nothing here rules out an argument with a cutoff that
depends on the size of the graph; the obstruction is to a uniform fixed cap.

## 6. Why inclusion-minimality does not supply the global reduction

For every finite T, a second construction gives a connected graph G_T with
girth greater than T, precisely two vertices of degree four, and all others
cubic. Every proper subgraph is 2-degenerate, yet G_T has no cubic subgraph and
no cut of size at most four with both shores of order at least three. No set of
at least three cubic vertices has boundary at most four, even with a small
complement.

Start with a high-girth cyclically 5-edge-connected cubic graph F, delete four
far-apart matching edges, and replace each pair of deleted edges by a new
degree-four vertex joined to the four endpoints. The old cubic vertices induce
a connected graph. Retaining any one in a minimum-degree-three subgraph forces
all of them, all their edges, and both degree-four vertices. This proves the
proper-subgraph minimality and absence of any cubic subgraph.

For any shore A, the exact cut identity is

\[
 |\delta_{G_T}(A)|=|\delta_F(A\cap V(F))|+2q(A),
\]

where q counts selected edges whose endpoints are on the side opposite their
assigned new vertex. This controls every small cut. The full proof and girth
argument are in [GLOBAL_REDUCTION.md](GLOBAL_REDUCTION.md).

A completely explicit 92-vertex instance has 90 cubic vertices, two degree-four
vertices, girth nine, 90 cuts of size three, and 133 cuts of size four. All these
cuts have a shore of size at most two. All 92 vertex deletions and 139 edge
deletions leave an empty 3-core. It contains the recorded 16-cycle

`0,17,16,15,14,13,4,3,2,39,38,37,28,29,30,90,0`.

Thus it satisfies the conjecture while disproving the proposed structural
inference from the finite premises. The full certificate includes complete
small-cut enumeration via cycle-space orthogonality, adjacency lists, and
cycle witnesses; [mixed_core_summary.json](mixed_core_summary.json) gives the
compact receipt.

## 7. A valid extra obligation from global minimality

A globally minimum-order counterexample is constrained by comparisons with
all smaller minimum-degree-three graphs, including suitable contractions.
That is stronger than being inclusion-minimal under subgraphs.

The existing repository already proves the simultaneous-matching obligations
in [docs/CONTRACTION.md](../../docs/CONTRACTION.md). They are not new results of
this packet. The single-edge observation also appears in Ducoffe and Dumitru,
Lemma 2.1 [3]: every edge lies on a cycle of length `2^k+1`, with k at least one;
an edge outside triangles has a witness with k at least two.

The present investigation proves an additional geodesic formulation. In a
globally minimum actual counterexample, let Q be a nontrivial geodesic path
none of whose edges belongs to a triangle. Then there must be a simple cycle
Z meeting Q in exactly one nontrivial contiguous subpath R, with

\[
 |Z|-|R|=2^k,\qquad k\ge2,\qquad 1\le |R|<2^k.
\]

Contract Q. Geodesicity, the triangle restriction, and C4-freeness ensure that
no outside vertex loses degree. The contracted vertex has degree at least
`|E(Q)|+3`. The smaller graph therefore has a dyadic cycle by global minimality.
Its lift uses exactly the segment R. If R were empty, or if its length equaled
the complementary dyadic path length, G would already contain a forbidden
dyadic cycle. This proves the stated strict inequalities. Mixed degrees are
permitted in this argument.

There is also a diameter consequence of the geodesic packing theorem. If G is
connected, simple, C3/C4/C8-free, and of minimum degree at least three, put
`E=sum_v(deg_G(v)-3)`. Then

\[
 7\operatorname{diam}(G)\le3|V(G)|+4E+1.
\]

Preserve a diametral path, trim at most E off-path edges to make the graph
subcubic, then trim at most two more to lower the endpoint degrees. Its path
component has deficit at most E+4. The first geodesic inequality gives the
result. For cubic graphs this is `7 diam(G) <= 3|V(G)|+1`.

Neither the geodesic witness condition nor the diameter bound is a
contradiction by itself. In particular, the finite-cap controls have not been
shown to satisfy the global contraction obligations.

## 8. What remains open and the next exact target

Two obligations remain distinct:

1. **Global applicability.** Establish a valid reduction for arbitrary
   minimum-degree-three graphs, including the mixed-degree case, or prove the
   needed terminal-path statement directly without a four-shore reduction.
2. **Unbounded cores.** Show that the surviving large blocks must contain a
   forbidden terminal path, using all relevant dyadic scales or a genuine
   upper bound on their size. The new lower bounds alone cannot do this.

The existing [terminal formulation](../../docs/TERMINAL_SELECTION.md) is exact:
one must handle both the two-terminal mixed-degree class and the three-terminal
cubic class. Deleting the former from the argument is not justified. Likewise,
all-power avoidance must not be replaced by avoidance through one fixed cap.

One precise route to a contradiction would construct an admissible matching
whose required cycle witnesses cannot exist. For every candidate cycle Z, the
existing matching theorem requires the selected edge count to equal its
positive excess over the preceding power of two, with no selected chord.
The new geodesic estimates and witness lemma add constraints on such cycles;
they have not yet supplied a matching defeating every witness simultaneously.
This is the unresolved step, not a completed selection argument.

## 9. Reproduction and evidence

From the repository root:

```sh
python3 -I research/global_gap_20261215/geodesic_packing.py
python3 -I research/global_gap_20261215/adversarial_checks.py
python3 -I research/global_gap_20261215/mixed_core_obstruction.py
python3 -I research/global_gap_20261215/profile_bounds.py
python3 -I research/global_gap_20261215/profile_audit.py
```

The scripts use the Python standard library and local certified inputs. Local
contact checks include all 64 signed four-contact configurations, all seven
second-layer star configurations, explicit obstruction witnesses, and the
five-gap layer configurations. The finite-group control checks 3,039 reduced
words; it does not materialize the enormous Cayley graphs in the existence
argument. The two profile calculations are independently written. See
`verification_manifest.json` for source and receipt hashes and the exact
preservation scope.

## Primary sources

1. J. Karabáš, E. Máčajová, R. Nedela, M. Škoviera, *Girth, oddness, and
   colouring defect of snarks*, arXiv:2106.12205v3, Theorem 5.3.
   <https://arxiv.org/html/2106.12205v3>
2. R. Nedela, M. Škoviera, *Atoms of cyclic connectivity in cubic graphs*,
   Mathematica Slovaca 45 (1995), 481–499, Theorem 17.
   <https://dml.cz/bitstream/handle/10338.dmlcz/132921/MathSlov_45-1995-5_3.pdf>
3. G. Ducoffe, B. Dumitru, *Towards a more structured search for
   Erdős–Gyárfás counter-examples*, arXiv:2609.28594v1, Lemma 2.1.
   <https://arxiv.org/html/2609.28594v1>

The sources supply the specific existence/connectivity input and the known
single-edge contraction observation identified above. The new written
inequalities, constructions, integrations, and their limitations are contained
in this packet and its stated parent dependencies.
