# Independent review of the next contraction and terminal attack

15 December 2026. This is internal mathematical review by a separate agent,
not external peer review or a Lean formalization. This reviewer made no
GitHub writes. Written proofs and finite checks are distinguished below.

## 1. Three-terminal excess: accepted

The reviewer derived the refinements in `THREE_TERMINAL_EXCESS.md`; root then
independently checked the three proofs and their exact deficit accounting.

For actual distance excess e=dist(p,w)+dist(q,w)-dist(p,q),

    3N+4D >= 7d+15+c(e),

where c(0)=0, c(1)=3, and c(e)=4 for e>=2. With e>0, the three-length gap
gives `N+2D>=3d+9`, and the five-length gap gives `2N+5D>=7d+22`. The new
terms retain isolated vertices in the first two outside layers. All three
terminals must have degree at most two. The inputs are actual graph distances
and the full simple-path spectrum.

`excess_checks.py` checks exact distances and exhaustive simple-path lengths
on ten certified twelve-vertex representatives and 25 explicit path, tripod,
cycle, and pendant-cycle graphs. Its passing checks include 458 excess-one
triples, 10,841 triples of excess at least two, 9,672 strict three-gap cases,
and 8,780 strict five-gap cases. These are specified-graph checks, not a full
graph census. Six path controls attain the old bounds at excess zero and
would violate the new strict-excess constants. The exact receipt is
`excess_checks.json`.

## 2. Profile integration: independently reproduced

The root implementation `../profiles/profile_excess.py` correctly computes
each excess as `sum(ds)-2*d` from one triangle-feasible actual-distance
triple. It permits odd sums in general graphs and uses parity only for the
bipartite modes. It checks all relevant powers and correctly treats paths
longer than N-1 as absent. Retained triples are explicitly arithmetic
witnesses, not graph constructions.

The separate `profile_excess_audit.py` imports neither profile calculator.
It detects forbidden lengths by checking whether
`neighbor_length+old_path_length+2` is a power of two. It searches the third
coordinate within a triangle-and-sum interval using binary search, rather
than the root's Cartesian-product search.

It reproduced all 363 preceding and all 363 strengthened thresholds:

| Mode | Profiles improved by excess filters alone | Increments |
|---|---:|---|
| General | 4 | Four gain 2 vertices |
| Bipartite | 21 | Twenty gain 2; one gains 4 |
| Bipartite, all terminals in one part | 50 | Fifty gain 2 |

The baseline is the preceding parity-aware geodesic screen. These rows
overlap. `profile_excess_audit.json` contains exact source, script, and target
hashes.

The separate composition in `../profiles/combine_profile_bounds.py` is also
sound: it detects that all three pair spectra are contained in H by verifying
the forbidden lengths {1,...,6,8,...,11}, then imposes the new D=6 order bound
30. Only T059 meets this condition. General T059 rises from 26 to 30;
bipartite T059 rises from its excess-only 28 to 30; same-part T059 already
requires 36. Consequently the combined improvement counts are 5,21,50,
with distributions (four +2, one +4), (nineteen +2, two +4), and fifty +2.
These combined counts must not be confused with the excess-only table.

## 3. Homogeneous H-spectrum theorem: accepted

`../neighbors/HOMOGENEOUS_GAP.md` proves that a finite connected simple
subcubic C3/C4/C8-free graph, with three degree-at-most-two terminals whose
entire pair spectra lie in H={7} union [12,infinity), satisfies

    D<=7  =>  N+D>=36.

Thus the applications give intermediate order at least 30, expanded-tail
order at least 31, and conditional two-tail shore order at least 74.

The independent review checked the following delicate steps.

**Steiner shapes.** If N+D<36, parity gives N+D<=34 and the inherited
Steiner theorem gives tau<=15. The three tree-path lengths lie in H and
sum to 2tau. Exactly two must be seven; the third is twelve or fourteen.
Thus only arms (1,6,6) and (0,7,7) occur. Tau=15 is not omitted.

**Contact matching.** The tree is induced by minimality and C3 exclusion.
Repeated outside contacts on one arm would shorten it or create C3/C4.
Cross-arm contacts have depths at most two by minimality, and the resulting
terminal detours are forbidden by H. This does not assume every minimum
Steiner tripod is isometric. Only its length-seven terminal paths are
known to be geodesic.

**Arms (1,6,6).** Same-arm X-X edges require depth difference three and
form disjoint pairs. Cross-arm edges give forbidden terminal paths. The
short terminal's X contact is isolated: the sole candidate, long-arm depth
two, creates a path of length eleven to the other long terminal.

Every Y vertex has at most two X neighbors. Same-long-arm contacts at Y
must differ by four. Cross-arm contacts would force a terminal path of
length ten or eight. A Y vertex using the short-terminal contact can use
only one further contact, at depth three; using both arms gives length ten.
Three distinct contacts on one arm cannot be pairwise four apart. Counting
therefore gives

    2N+3D >= 76+2D_X+3D_Y+r,

with r the number of isolated X vertices. But N+D<=34 and D<=7 make the
left side at most 75.

**Arms (0,7,7).** Every X-X edge must have depth difference three. A
cross-arm edge gives a forbidden terminal path except at depths one and
four; that exception forms C8. Thus no cross-arm edge occurs. Each arm's
remaining contact graph consists of the path (1,4,7) and pairs (2,5), (3,6).
Every X component has at most three vertices, giving

    9N+11D >= 322+8D_X+14D_Y.

The proposed small order makes the left side at most 320. Both tree shapes
are excluded. No local-cut inequality or packet-093 enumeration is needed.

## 4. All subsets of an isometric tree: accepted

`../contraction/GEODESIC_SUBSETS.md` extends matching contractions to every
nonempty subset S of edges of an isometric tree T whose edges lie in no
triangles. Global minimum order compares against all minimum-degree-three
graphs, including mixed-degree graphs.

The quotient proof is valid. Isometry makes T induced. An outside vertex
has at most one T neighbor by the triangle/C4/shortcut alternatives.
Selected components are subtrees. Contracting them creates no parallel
edges, removes exactly |S| vertices, and gives a component of k vertices
degree at least k+2. Quotient minimum degree remains at least three.

The cycle-intersection lemma is also valid:

    |E(C) intersect E(T)| <= |E(C) minus E(T)|.

Split C at every T contact, including isolated contacts, and project each
outside connector onto its unique tree path. Every tree edge used by C
must occur again among projected connectors because each tree cut is crossed
evenly. Isometry bounds projected lengths by original connector lengths.

A dyadic quotient cycle lifts through each visited selected component by
its unique path. Components are disjoint and visited once, so the lift is
simple. If h selected edges are inserted, L=P+h and the metric lemma gives
h<=L/2. Dyadic freeness excludes h=0 and h=P, leaving `0<h<P` and `h=g(L)`.
Each selected component meets the lifted cycle in one path, one vertex,
or nothing.

For a path, exact compatibility requires every gap between consecutive
components of C's path intersection to retain an unselected edge. Isolated
contacts must be included. The Bernoulli formula is correct because the
used-edge set and gap intervals are mutually disjoint. Duplicate signatures
mean identical full sets, not merely identical cardinalities. The union-bound
inequality is necessary; no completeness bound on the signature family is
supplied.

### Compatibility control

The theta graph with branch lengths 1,4,5 has only cycle lengths 5,6,9.
For Q=a-u-v, the raw C5 and C9 rows cover all nonempty selected subsets.
Contracting both edges nevertheless leaves C3 and C5 sharing one vertex.
The apparent length-eight image of C9 is a closed walk, not a simple cycle.
Its fully selected contact gap explains the failure. The example correctly
shows why exact interval compatibility cannot be omitted.

### Sharp full-cube control

For d>=2 and dyadic P>=4d, the stated series chain of d-1 C5 gadgets has

    N=P+2d-1,      |E|=P+3d-2,      D=P+1.

Its only cycles are local C5s and outer cycles P+1 through P+d. The
designated length-d path is geodesic. Every nonempty selected subset has
a compatible dyadic quotient witness by taking exactly |S|-1 long gadget
arcs. Exactly d relevant raw rows occur, so the d-row lower bound is sharp
in this subcubic setting. Positive degree deficit is the explicit escape;
this is not a minimum-degree-three counterexample.

## 5. Variable dyadic cycle scaling on K4: accepted

On K4 with cyclic vertices 0,1,2,3, assign weight r to the four square
edges, weight 4r to diagonal 02, and weight 10r to diagonal 13, with r
a positive dyadic integer. The four triangles have weights
6r,6r,12r,12r, hence ratios to length three of 2r,2r,4r,4r. The three
Hamilton cycles have weights 4r,16r,16r, hence ratios to length four of
r,4r,4r. Every individual ratio is dyadic, but the edge weights differ.

K4 is cubic and 3-edge-connected, with singleton series classes. This
refutes the attempted extension from one common scaling factor to a factor
varying with the cycle, even for a primitive cubic quotient. It does not
refute fixed-factor rigidity, and is not an Erdős–Gyárfás counterexample:
its weighted 4r and 16r cycles are themselves dyadic.

## 6. Scope

The new all-order inequalities and homogeneous theorem exclude additional
families. The isometric-tree theorem strengthens the global witness condition.
The controls identify invalid extensions. None gives a contradiction for
every possible minimum-degree-three graph; no complete solution is asserted.

## 7. The first possible order forces one new Steiner shape

This refinement was independently accepted by root. It does not raise the
unconditional N+D>=36 theorem, but identifies the exact next tree shape at
that first possible value. Retain the full H-spectrum hypotheses and D<=7.

### 7.1. Stronger count for arms (1,6,6)

The contact classification in the homogeneous proof leaves only two types
of potential pairs of X neighbors at a Y vertex: two contacts on one long
arm whose depths differ by four, or the short-terminal contact and a
long-arm contact at depth three. In both cases their T-distance is four.
Their length-four connector through Y therefore makes C8. All other
contact pairs were already excluded by H. Hence every Y vertex has at most
one X neighbor.

With t=14, x=16-D_T, and r isolated vertices in the matching B[X],

    y >= e(X,Y)=x+r-D_X.

It follows that

    N+2D >= 46+D_X+2D_Y+r >=46.                    (6)

At N+D=36 and D<=7, however, N+2D=36+D<=43. Thus arms (1,6,6) are
impossible at this threshold.

### 7.2. Stronger count for arms (0,7,7)

Use b_i,c_i, i=1,...,7, for the two arms, and X for the outside neighbors
of T. The homogeneous proof already shows that every X component has at
most three vertices.

Two X neighbors at one Y vertex give a length-four connector. If both
contacts are on one arm, the A-to-end detour has length 11-|i-j|.
Membership in H forces |i-j|=4, and this connector together with the
length-four T segment makes C8. Thus they cannot be on the same arm.

For contacts b_i,c_j on opposite arms, the two A-to-end detours have
lengths 11+i-j and 11+j-i. Both can lie in H only if |i-j|=4. The
long-terminal route then has length 18-i-j. The depth pairs (1,5),
(2,6), (3,7) give respectively 12,10,8. Only the first lies in H.
Consequently the only possible paired contacts are

    (b_1,c_5) and (b_5,c_1).

No Y vertex can meet three X vertices, since every pair would have to be
one of these two disjoint allowed pairs. Each allowed pair can occur at
at most one Y vertex: two common Y neighbors of its X vertices would
form C4. Thus at most two Y vertices have two X neighbors, and all other
Y vertices have at most one. Therefore

    e(X,Y) <= y+2.

If c counts the X components, their order bound gives c>=x/3 and exact
degree counting gives e(X,Y)=2c-D_X. Since t=15 and x=17-D_T,

    y >= 2x/3-D_X-2,
    3N >= 3t+5x-3D_X-6
        = 124-5D_T-3D_X.

Adding 5D proves

    3N+5D >= 124+2D_X+5D_Y >=124.                  (7)

At N+D=36 and D<=7 the left side is 108+2D<=122. Thus arms (0,7,7)
are also impossible at the threshold.

### 7.3. Unique remaining tree shape at N+D=36

The inherited Steiner inequality gives tau<=16. The H-path constraints
give tau>=13. The two preceding counts exclude tau=13 and tau=14, while
tau=15 has no feasible H-valued terminal tree-path triple of sum 30.
Hence tau=16.

The three tree-path lengths now sum to 32. Two lengths equal to seven
would require the third to be eighteen, violating the triangle
inequality. No length equal to seven would give sum at least 36.
Thus the unique unordered triple is (7,12,13), which has tripod arms

    ((7+12-13)/2, (7+13-12)/2, (12+13-7)/2) = (3,4,9).

Therefore every graph meeting the H hypotheses with D<=7 and N+D=36
must have a minimum Steiner tree with arms (3,4,9), up to terminal
relabeling. This is a constraint on tree-path lengths, not an assertion
that all three are actual graph distances. The (3,4,9) case has not been
eliminated in this iteration.
