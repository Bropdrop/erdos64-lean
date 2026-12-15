# Theta regions, boundary expansion, and edges outside pentagons

15 December 2026. Written mathematical proof with separate internal review
and exact finite corroboration. No new Lean formalization, external peer
review, or historical priority claim is made. The unrestricted
Erdős–Gyárfás conjecture remains unresolved.

The principal result is a boundary restriction on any collection of
vertex-disjoint induced theta(2,3,3) gadgets in a subcubic graph. It excludes
a nonempty cubic graph composed entirely of these gadgets from being
dyadic-cycle-free. Combined with the established pentagon-cluster census,
it improves the necessary edge-density bound from 5n/14 to 13n/36 for
triangle-free cubic graphs with no power-of-two cycle. It does not improve
the previously proved matching coefficient 5/26.

## 1. Definitions and regional theorem

A **dyadic cycle** is a simple cycle of length 2^j, for an integer j>=2.
All graphs in this note are finite. The ambient graph G is simple and has
maximum degree at most three.

A theta(2,3,3) consists of three internally vertex-disjoint paths between
two branch vertices, of respective lengths 2,3,3. It has seven vertices,
eight edges, two pentagons, and a hexagon. We label it by

    u-a-b-v,  u-c-d-v,  u-w-v.

The branch vertices u,v already have degree three inside the gadget. The
five **ports** a,b,c,d,w have degree two inside it and therefore have at
most one edge leaving it.

Select t vertex-disjoint induced copies of this gadget. Let Q be the
multigraph whose vertices are the selected gadgets and whose edges are the
ambient edges directly joining two different selected gadgets. Parallel
edges are retained. There are no loops, because each selected gadget is
induced. Write q=|E(Q)| and let c count the connected components of Q,
including isolated macrovertices. If t=0, set c=q=0.

Let beta count ambient edges with exactly one endpoint in the selected
gadgets, and let

    D_T = sum over their vertices x of (3-deg_G(x)).

Thus D_T counts missing exterior port incidences; the branch vertices
contribute zero. The exact incidence identity is

    2q+beta+D_T=5t.                                      (1)

**Theorem 1 — theta-region restriction.** If G has no dyadic cycle, then

    q <= 2(t-c)+floor(2t/5) <= 12t/5-2c,                 (2)
    beta+D_T >= t/5+4c,
    t <= 5(beta+D_T)-20c.                                (3)

In fact it is enough that the subgraph induced by the selected gadget
vertices contain no dyadic cycle. Equivalently, violation of (2) forces a
dyadic cycle inside those 7t vertices. For a fixed region, absence of dyadic
cycles of length at most 7t is sufficient. No optimality claim for this
finite horizon is made.

The theorem makes no triangle-free assumption beyond the displayed induced
gadgets, and no minimum-degree or minimum-counterexample assumption. Missing
exterior port edges are allowed. The all-scale application to arbitrarily
large regions cannot be replaced by one fixed cycle-length cutoff.

## 2. Exact port-passage spectra

A local passage is a simple path between two distinct ports. Include one
exterior edge in its contribution to the length of a lifted macrocycle.
The exact possible contributions are:

| Type | Unordered port pairs | Contribution lengths |
| --- | --- | --- |
| A | {a,b}, {c,d} | {2,5,6} |
| B | {a,c}, {b,d} | {3,5,6} |
| C | {a,d}, {b,c} | {4,5,7} |
| D | {w,a}, {w,b}, {w,c}, {w,d} | {3,4,6,7} |

These sets follow by tracing the three branches of the theta. For example,
the internal a-to-b paths have lengths 1,4,5, giving type A. The independent
checker also enumerates every simple path for all ten unordered port pairs
directly from the seven-vertex edge list.

A **simple macrocycle** visits distinct macrovertices before returning to
its start. Two distinct parallel macroedges form a permitted macrocycle of
length two. Choose any local simple passage at each visited gadget. The
chosen passages and exterior edges form a simple ambient cycle: the gadgets
are vertex-disjoint, each is visited only once, and each local path is
simple. Its length is exactly the sum of the contribution lengths.

This assertion does not apply to an arbitrary closed macrotrail that visits
one gadget several times. The proof below produces simple macrocycles.

## 3. All-scale arithmetic for compatible passages

Temporarily forbid type C. A macrocycle is **compatible** if every turn is
of type A, B, or D.

**Lemma 2.** A compatible simple macrocycle of length k>=2 has a dyadic lift
unless every turn is B and 3k+1 is a power of two. In the exceptional case
there is no dyadic sum of its passage contributions. Every exceptional
length has the form

    k=(4^j-1)/3,  j>=2,

so k>=5.

**Proof.** Let a,b,d count the turns of types A,B,D, with a+b+d=k. The
minimum possible contribution sum and the maximum are

    m=2a+3b+3d,       M=6a+6b+7d.

Subtract the minimum from each individual contribution. The three increment
sets are

    A0={0,3,4},  B0={0,2,3},  D0={0,1,3,4}.

All interval notation below denotes every integer in the closed interval.

**At least two D turns, or a D turn and a B turn.** The identities

    D0+D0=[0,8],        D0+B0=[0,7]

give a full increment interval. Adding any further A0, B0, or D0 keeps a
full interval, because its translates overlap or abut. Thus every integer
in [m,M] occurs. Since M-2m=2a+d>=0, that interval contains a power of two.

**Exactly one D turn and no B turn.** Here a>=1 because k>=2. Direct
addition followed by induction gives

    aA0+D0={0,1} union [3,4a+4].

Thus the only missing integer in [m,M] is m+2. But m=2a+3 is odd, so m+2 is
odd and cannot be a power of two of length at least four. Again M>=2m, and
a dyadic value occurs.

**Both A and B turns, with no D turns.** Starting from

    A0+B0={0} union [2,7]

and adding further A0 or B0 shows

    aA0+bB0={0} union [2,4a+3b].

Only m+1 is missing from [m,M]. If the first power of two at least m is
that missing integer, its double is 2m+2<=M, since M-2m=2a>=2. Otherwise
the first power itself occurs. In either case the sumset contains a
power of two.

**All A turns.** For k>=2,

    kA0={0,3,4} union [6,4k].

For k=2,3,4,5, the contribution sumsets contain respectively 4,16,8,16.
For k>=6 they contain [2k+6,6k], whose upper endpoint is at least twice
its lower endpoint. Therefore a dyadic value occurs.

**All B turns.** Induction gives

    kB0={0} union [2,3k],
    kB=[3k,6k] minus {3k+1}.

Neither 3k nor 6k is a power of two. Exactly one power of two lies between
them, so the contribution sumset fails precisely when that power is 3k+1.
The divisibility condition 3 divides 2^r-1 requires r even. With k>=2,
this gives k=(4^j-1)/3 for j>=2, beginning with 5,21,85,... . These cases
exhaust all turn mixtures and prove the lemma. QED.

This is an unlimited arithmetic proof. The adjacent exact computations
corroborate the identities and finite small cases; they are not a bound on
the exponents permitted in the theorem.

## 4. A local-color sparsity lemma

At a vertex of a loopless multigraph, assign colors to its incident edges.
The assignment is local: an edge can have different colors at its two
endpoints. A cycle is compatible if its two incident edges have different
local colors at every vertex.

**Lemma 3.** If every local color class has size at most two and the
multigraph has no compatible simple cycle, then

    |E(Q)|<=2(|V(Q)|-c(Q)).                              (4)

The published input is Anders Yeo, *A Note on Alternating Cycles in
Edge-Coloured Graphs*, Journal of Combinatorial Theory, Series B 69(2)
(1997), 222–225, DOI <https://doi.org/10.1006/jctb.1997.1728>.
Yeo proves that an edge-colored graph with no properly colored cycle has a
vertex z such that each component after deleting z is joined to z by edges
of at most one color. A properly colored cycle has different colors on
consecutive edges, including its closing turn.

**Proof of Lemma 3 from Yeo's theorem.** Subdivide every macroedge once.
Color the halfedge incident to an original vertex by its local color,
using disjoint color palettes at different original vertices. The
subdivision is simple, even when Q has parallel edges. At each midpoint,
the two incident colors differ. Thus properly colored cycles in the
subdivision correspond exactly to compatible simple cycles in Q; a pair
of parallel macroedges corresponds to a four-cycle.

It is enough to handle connected Q by induction on its order. For one
vertex, there are no edges because loops are absent. Apply Yeo's theorem
to the subdivision.

If its separating vertex z is a midpoint, its neighbors have different
colors and must lie in different components after deleting z. The original
macroedge is a bridge. If its two sides have orders n1,n2 and edge counts
m1,m2, induction gives

    |E(Q)|=m1+m2+1
       <=2(n1-1)+2(n2-1)+1
       <=2(|V(Q)|-1).

If z is an original macrovertex v, each component of Q-v receives at most
two edges from v: the corresponding halfedges all have one color and that
local color class has size at most two. If these components have orders
n1,...,nr, induction yields

    |E(Q)|<=sum_i 2(ni-1)+2r=2(|V(Q)|-1).

Deleting an original vertex from the subdivision creates no component
consisting only of an isolated midpoint, since there are no loops. Thus
the component correspondence used in this case is exact. Summing the
connected bound over all components, including isolated vertices, proves
(4). QED.

## 5. Exceptional cycles and proof of the regional theorem

At each theta macrovertex, give one local color to {a,d}, another to {b,c},
and a third to {w}. Delete nonexistent incidences if a port has no edge to
another selected gadget. Local color classes have size at most two, and
the forbidden same-color turns are exactly type C.

Assume that the selected gadget subgraph has no dyadic cycle. Lemma 2
implies that every compatible simple macrocycle is B-only and exceptional.
The B pairs {a,c} and {b,d} are disjoint. On entering a vertex along an edge
of a B-only cycle, there is at most one edge by which that cycle can leave.
Consequently, if two B-only simple cycles share an edge, continuation
forces them to be the same cycle. Distinct such cycles are edge-disjoint.
They need not be vertex-disjoint: two cycles may use the two different B
pairs at one gadget.

There are at most four B-eligible port incidences per gadget. The union of
the B-only simple cycles therefore contains at most 2t edges. Each
exceptional cycle has at least five edges, so their number r satisfies

    r<=floor(2t/5).

Delete one edge from each exceptional cycle. This destroys every compatible
simple cycle and cannot create a new one. Let c' be the resulting component
count. Since c'>=c, Lemma 3 gives

    q-r<=2(t-c')<=2(t-c).

It follows that

    q<=2(t-c)+floor(2t/5)<=12t/5-2c.

Substituting into (1) yields beta+D_T>=t/5+4c and completes Theorem 1.
Every lifted cycle used in this argument stays among the selected gadget
vertices, which also proves the stated finite horizon 7t.

## 6. The all-theta cubic case is excluded

**Corollary 4.** A nonempty finite simple cubic graph whose vertices can be
partitioned into induced theta(2,3,3) gadgets contains a dyadic cycle.

Indeed, for the collection of all its gadgets, beta=D_T=0, while t>0 and
c>=1. Inequality (3) would give t<=-20c if the graph were dyadic-cycle-free.
This is impossible.

This eliminates the all-theta equality configuration of the earlier
5n/14 edge bound when all dyadic cycles are forbidden. The earlier explicit
C3/C4/C8-free sharpness controls contain C16 and are consistent with this
corollary.

## 7. Global edge density outside pentagons

Assume now that G is finite, simple, cubic, triangle-free, and has no
dyadic cycle. It need not be connected or globally minimum by order.

The established pentagon-cluster theorem applies: in a simple subcubic
C3/C4/C8-free graph, every component of the union of pentagons is either
one induced pentagon or one induced theta(2,3,3). Different clusters are
vertex-disjoint. This earlier result, including its literature attribution,
is preserved in
[PENTAGON_CLUSTERS.md](https://github.com/Bropdrop/erdos64-lean/blob/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c/research/terminal_pentagon_lifting/pentagons/PENTAGON_CLUSTERS.md).

Let a be the number of single-pentagon clusters, t the number of theta
clusters, and n0 the number of vertices in no pentagon. Let n=|V(G)|, and
let F be the spanning subgraph consisting of edges that lie on no pentagon.
Then

    n=5a+7t+n0,
    |E(G) minus E(F)|=5a+8t,
    2|E(F)|=5a+5t+3n0.                                  (5)

Take all theta clusters as the selected region. Let c count components of
their direct-connection macrograph, including isolated theta clusters.
Every boundary edge of this region ends at a port of a single-pentagon
cluster or at a vertex outside all pentagons. Those vertices provide at
most 5a+3n0 available incidences. Hence

    beta<=5a+3n0,
    t<=25a+15n0-20c.                                    (6)

Using (5), the exact identity and its consequence are

    36|E(F)|-13n
       =25a-t+41n0
       >=26n0+20c.

**Corollary 5 — improved edge bound.** Under these hypotheses,

    |E(F)|>=ceil((13n+26n0+20c)/36)>=ceil(13n/36).        (7)

When there are no theta clusters, t=c=0 and the same algebra remains
valid. The coefficient 13/36 is greater than 5/14. Its optimality under
the stronger all-scale hypotheses is not established here.

This corollary is an edge-count statement. It does not supply an improved
matching coefficient. The earlier matching bound ceil(5n/26) remains
available with its original proof and hypotheses.

If G is additionally a globally minimum-order actual counterexample,
compared against all finite simple graphs of minimum degree at least three,
then the earlier singleton-contraction argument applies to every edge of
F. Thus at least the number of edges in (7) require witness cycles of
length 9,17,33,... through them. Those witnesses may coincide or overlap;
neither this count nor the regional theorem makes their simultaneous
existence inconsistent.

## 8. Exact extension with degree deficits

The global calculation extends to finite simple subcubic, triangle-free,
dyadic-cycle-free graphs, including disconnected graphs and isolated
vertices. Retain a,t,n0,F,c as above, and write N=|V(G)|. Define

    D=sum_v(3-deg_G(v)),
    D_T=the deficit on theta-cluster vertices,
    D_P=the deficit on single-pentagon-cluster vertices,
    D0=the deficit on vertices outside all pentagons.

Thus D=D_T+D_P+D0. An isolated outside vertex contributes three to D0.
All deficits refer to the original graph, not an induced graph obtained
after removing some of its edges.

The regional theorem gives

    t<=5(beta+D_T)-20c.

Available incidences at the other ends of boundary edges give

    beta<=5a-D_P+3n0-D0.

Therefore

    t<=25a+15n0-5D+10D_T-20c.                            (8)

The exact edge count is now

    N=5a+7t+n0,
    2|E(F)|=5a+5t+3n0-D.

Combining it with (8) yields

    36|E(F)|-13N
       =25a-t+41n0-18D
       >=26n0+20c-13D-10D_T.

**Corollary 6 — deficit form.** Under the subcubic hypotheses,

    36|E(F)|>=13N+26n0+20c-13D-10D_T,

and consequently

    |E(F)|>=max(0,ceil((13N+26n0+20c-13D-10D_T)/36)).

The selected-region theorem uses only the deficit on the selected gadgets.
The substitutions involving a,n0,D in this section use the collection of
all theta clusters. They should not be applied to an arbitrary partial
collection without accounting for its other boundary endpoints.

## 9. Verification, dependencies, and remaining work

The arithmetic case split in Section 3 and the regional/global algebra were
independently reviewed. The review also supplies a separate finite-base
induction proof of the unlimited passage statement. See
[THETA_REGION_REVIEW.md](pairs/THETA_REGION_REVIEW.md).

Run the independent standard-library checker with

    python3 -I pairs/verify_theta_passage_arithmetic.py

It recovers all ten port spectra, checks all 48 small mixtures needed by
the independent induction, and corroborates the arithmetic on all 12,337
type-count triples for 2<=k<=40. The only exceptional B-only lengths in
that range are 5 and 21. Its receipt is
[theta_passage_checks.json](pairs/theta_passage_checks.json).

The all-scale proof is the exact sumset argument, not extrapolation from
those finite checks. The graph-theoretic external input is Yeo's published
separator theorem; the reduction from local colors, the sparsity bound,
and the theta-region counting argument are proved explicitly above.
The global corollaries also use the previously established pentagon census.

These results constrain theta-dominated regions and increase the necessary
number of eligible contraction edges. They leave configurations with
single-pentagon clusters and vertices outside pentagons, the compatibility
of shared contraction witnesses, the unbounded primitive cubic case, and
the unrestricted mixed-degree case unresolved. They do not prove that a
globally minimum counterexample is cubic or triangle-free.
