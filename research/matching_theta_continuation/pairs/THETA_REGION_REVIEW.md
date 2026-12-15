# Independent review: theta regions and the 13/36 edge bound

15 December 2026. Separate internal mathematical review of the proposed
theta-region argument. This is not a Lean proof, external peer review, or a
proof of the unrestricted Erdős–Gyárfás conjecture.

**Verdict: the argument is valid with the hypotheses and conventions below.**
In particular, its use of all dyadic scales is essential. The earlier cubic
C3/C4/C8-free sharpness examples do not contradict the new conclusion.

## 1. Passage sets and simple lifting

Use the theta gadget with paths

    u-a-b-v,  u-c-d-v,  u-w-v.

Its five ports are a,b,c,d,w. Every port has exactly one exterior edge in a
cubic ambient graph. The lengths below include the local simple port-to-port
path and one exterior edge:

| Port pair type | Pairs | Passage lengths |
| --- | --- | --- |
| A | {a,b}, {c,d} | {2,5,6} |
| B | {a,c}, {b,d} | {3,5,6} |
| C | {a,d}, {b,c} | {4,5,7} |
| D | {w,a}, {w,b}, {w,c}, {w,d} | {3,4,6,7} |

Direct enumeration of every simple path in the seven-vertex gadget confirms
all ten pairs, including the longer alternatives. The adjacent independent
checker performs that enumeration from the edge list.

Contract each of a selected collection of disjoint induced theta gadgets to
one macrovertex, retaining only edges directly joining two selected gadgets.
The resulting Q is a loopless multigraph. A simple macrocycle visits distinct
macrovertices, except for its return. Two distinct parallel edges form a
permitted simple macrocycle of length two. Choosing a simple local passage in
each visited gadget lifts the macrocycle to a simple ambient cycle: different
gadgets have disjoint vertices, and every chosen exterior edge is used once.
The lifted length is the sum of the displayed passage lengths.

The assertion is about a simple macrocycle. An arbitrary closed trail that
revisits a gadget would not justify independently combining its passages.

## 2. All-scale passage arithmetic

For a compatible macrocycle, forbid type C. Thus each turn has set A, B, or D.
For k>=2, a sum of k such passage sets contains a power of two unless every
turn is B and 3k+1 is itself a power of two.

Here is a short finite-base induction proving the universal statement, rather
than inferring it from a bounded search.

For k=2,3,4, every mixture containing A or D contains respectively 8,16,16.
For k=5, every such mixture contains the full interval [16,30]. There are only
5,9,14,20 non-B-only type-count triples at these four sizes. Their complete
sumsets are checked independently in `verify_theta_passage_arithmetic.py`.

Suppose a k-fold mixture contains the interval I=[3k+1,6k], with k>=5.
For each X in {A,B,D}, the translates I+x, x in X, overlap or abut and their
union contains [3k+4,6k+6]. This is the required interval
[3(k+1)+1,6(k+1)]. Every non-B-only mixture with more than five terms can
delete a term and remain non-B-only. Induction therefore proves that every
non-B-only mixture of k>=5 terms contains [3k+1,6k]. The smallest power of two
strictly greater than 3k lies in that interval: 3k cannot be a power of two,
and the chosen power is less than 6k.

For B alone, subtracting 3 from every summand gives k copies of {0,2,3}.
Their sumset is {0} union [2,3k], by induction. Hence

    kB = [3k,6k] minus {3k+1}.

There is exactly one power of two in [3k,6k], because neither endpoint can be
a power of two. It is missing precisely when it equals 3k+1. With k>=2, an
exceptional k therefore has the form (4^j-1)/3 for j>=2, and in particular
k>=5. This proves the claimed exception completely at all scales.

## 3. Yeo's theorem and the local-color edge bound

The external input is Anders Yeo, *A Note on Alternating Cycles in
Edge-Coloured Graphs*, Journal of Combinatorial Theory, Series B 69(2)
(1997), 222–225, DOI <https://doi.org/10.1006/jctb.1997.1728>.
The publisher's statement says that a graph with no properly colored cycle
has a vertex z such that each component after deleting z is joined to z
using at most one color.

The needed consequence is:

> A loopless multigraph with local incident-edge color classes of size at
> most two, and no compatible simple cycle, has at most 2(n-c) edges, where
> c counts its connected components, including isolated vertices.

To apply the edge-colored theorem, subdivide each macroedge once. Give the
halfedge at an original vertex the color of its local class, using disjoint
palettes at different original vertices. The subdivided graph is simple,
even if the original multigraph has parallel edges. At every midpoint the
two colors differ, so its properly colored cycles correspond exactly to
compatible simple macrocycles, including macrocycles of length two.

It suffices to prove the bound on a connected graph by induction. If the
vertex supplied by Yeo is a midpoint, its two differently colored neighbors
must lie in different components after its deletion. The corresponding
macroedge is a bridge. Splitting along it and applying induction gives
strictly fewer than 2(n-1) edges.

If Yeo's vertex is an original macrovertex v, all edges from v into any one
component of Q-v share a local color. Thus there are at most two such edges.
If those components have orders n_1,...,n_r, induction gives

    m <= sum_i 2(n_i-1) + 2r = 2(n-1).

The subdivision components correspond to the macrocomponents in this case;
there is no isolated midpoint caused by a loop, since loops were excluded.
Summing over connected components proves 2(n-c).

## 4. Deleting exceptional B-only cycles

At a theta macrovertex, color the two C pairs {a,d} and {b,c} separately,
with {w} a singleton third class. Compatible turns are exactly A,B,D.

In a dyadic-cycle-free ambient graph, Section 2 implies that every compatible
simple macrocycle is exceptional and B-only. The B pairs {a,c} and {b,d}
are fixed and disjoint. Once an oriented edge of a B-only cycle is chosen,
the next edge is forced at each vertex. Thus two distinct B-only simple
cycles cannot share an edge. They may share a macrovertex, using its two
different B pairs; the proof does not assume vertex disjointness.

Only four port incidences per theta are available for B turns. Hence all
B-only simple cycles together use at most 2t edges. Each exceptional cycle
uses at least five edges, so their number r is at most floor(2t/5).

Delete one edge from each such cycle. Deletion creates no new cycle. The
remaining locally colored graph has no compatible simple cycle, so if its
component count is c',

    q-r <= 2(t-c'),   c'>=c.

Therefore the exact convenient estimate and its relaxed form are

    q <= 2(t-c)+floor(2t/5) <= 12t/5-2c.

The component count is taken before deletion in the final bound. Allowing
deletion to disconnect Q only strengthens the estimate. Isolated theta
macrovertices are included in c throughout.

## 5. Boundary and global arithmetic

In a cubic graph, t disjoint induced theta gadgets have 5t port incidences.
If q edges join two selected gadgets directly, their external boundary is

    beta = 5t-2q >= t/5+4c,
    t <= 5 beta-20c.

In particular, a nonempty cubic graph partitioned into induced theta gadgets
cannot be dyadic-cycle-free: it would have beta=0 and c>=1.

Now assume a finite simple triangle-free cubic graph with no power-of-two
cycle. The earlier pentagon-cluster theorem applies because C4 and C8 are
absent. Let a count isolated pentagon clusters, t count theta clusters, and
n0 count vertices in no pentagon. Let F contain edges lying on no pentagon.
Then

    n=5a+7t+n0,
    |E(F)|=(5a+5t+3n0)/2.

For the collection of all theta clusters, every boundary edge ends either
at one of the five ports of an isolated pentagon cluster or at an outside
vertex. Consequently beta<=5a+3n0, even when some of those available
incidences are used elsewhere. Thus

    t <= 25a+15n0-20c.

The final identity and bound are exact:

    36|E(F)|-13n
      =25a-t+41n0
      >=26n0+20c.

Hence

    |E(F)| >= ceil((13n+26n0+20c)/36) >= ceil(13n/36).

No global minimum-order hypothesis is needed. The argument uses all-scale
dyadic freeness, triangle-freeness, cubic degree, and the established
pentagon census. If t=0 then c=0, and the same displayed identities remain
valid. No sharpness claim for 13/36 has been established.

## 6. Degree-deficit extension

The extension to finite simple subcubic graphs is also valid. Retain
triangle-freeness and absence of every power-of-two cycle. Let D_T be the
total degree deficit on theta-cluster vertices, D_P the deficit on the
vertices of single-pentagon clusters, and D0 the deficit on vertices outside
all pentagons. Thus D=D_T+D_P+D0. Deficit always means 3-deg in the original
graph, and isolated outside vertices contribute three.

For a selected theta region, its branch vertices already have degree three
inside their theta, and each of its five ports has internal degree two.
Consequently the exact incidence equation is

    2q+beta+D_T=5t.

The local-color argument does not require cubic degree or a full set of
five exterior edges. Missing exterior edges simply remove macroedges. It
therefore still yields q<=12t/5-2c, and hence

    t<=5(beta+D_T)-20c.

For the collection of all theta clusters, the available degrees at the
other ends of boundary edges give

    beta<=5a-D_P+3n0-D0.

Combining these equations gives

    t<=25a+15n0-5D+10D_T-20c.

The exact edge count outside pentagons is

    2|E(F)|=5a+5t+3n0-D.

Therefore

    36|E(F)|-13N
      =25a-t+41n0-18D
      >=26n0+20c-13D-10D_T,

or equivalently

    |E(F)|>=max(0,ceil((13N+26n0+20c-13D-10D_T)/36)).

This statement handles disconnected graphs and isolated vertices. Its
local region version uses the deficit on the selected theta gadgets only;
the substitution involving a,n0,D assumes that the region consists of all
theta clusters. It retains D_T separately because boundary capacity and
missing theta exits contribute with different signs.

## 7. Checks and remaining boundaries

Run

    python3 -I verify_theta_passage_arithmetic.py

This independently recovers all port spectra, checks the 48 finite-base
mixtures used by the proof, and additionally checks all 12,337 type-count
triples for 2<=k<=40. The latter range is corroboration only. The induction
and exact B-only sumset argument supply the unbounded conclusion.

This review checks the new reduction and count, not Yeo's theorem from first
principles. The latter remains a clearly named published mathematical input.
The new edge lower bound does not by itself make the simultaneous
contraction-witness obligations inconsistent, and does not establish the
existence of a dyadic cycle in every cubic or mixed-degree graph.
