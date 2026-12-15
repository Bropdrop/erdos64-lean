# Pentagon clusters and long contraction witnesses

15 December 2026. Written graph-theoretic proof and independent standard-library
checks. No novelty claim, Lean formalization, or external peer review is made.
This note does not resolve the unrestricted Erdős–Gyárfás conjecture.

### Relation to the existing literature

MathLab, *Power-of-two cycles in Petersen covers and sparse graphs*,
hexagon:2612.01080v1 (10 December 2026), Section 9, Theorem 9.3, printed
page 20, discusses this pentagon-union problem under the same cubic,
triangle-free, C4-free and C8-free hypotheses:
<https://hexagonmath.org/pdf/2612.01080v1>.
Its list includes a third seven-vertex shape containing an explicit
triangle. That alternative is impossible under its triangle-free assumption.
An impossible extra alternative does not make the stated disjunction false,
but including it in the incidence count yields the weaker bound 3n/14.
Removing it gives 5n/14. Our direct no-third proof establishes the two-shape
classification also for maximum degree three; Sections 5–6 give a matching
bound and explicit sharpness controls. Treat this as a credited refinement
and independent proof, not as a claim of first discovery.

The source cites N. Robertson, *Pentagon-generated trivalent graphs with
girth 5*, Canadian Journal of Mathematics 23 (1971), 36–47, for the earlier
case where all edges belong to pentagons. This note does not use a theorem
from Robertson as a proof dependency.
Journal record: <https://doi.org/10.4153/CJM-1971-004-0>.

## 1. Scope and terminology

Throughout Sections 2–3, let G be a finite simple graph of maximum degree at
most three, containing no simple cycle of length 3, 4, or 8. A pentagon means
a simple cycle of length five, whether or not it was initially specified as
an induced subgraph. In fact every pentagon is induced: a chord of a
five-cycle creates a triangle.

Form the intersection graph whose vertices are the pentagons of G, with two
adjacent when they share a vertex. A pentagon cluster is the union of the
cycles in one connected component of this intersection graph. An isolated
pentagon cluster can still have edges from its vertices to other clusters or
to the rest of G; isolated here concerns intersection of pentagons.

A theta(2,3,3) is the union of three internally vertex-disjoint paths between
two distinct branch vertices, with respective edge counts 2, 3, and 3. It has
seven vertices and eight edges. Its simple cycles have lengths 5, 5, and 6.

## 2. Exact intersection of two pentagons

**Lemma 1.** Two distinct intersecting pentagons share exactly one path of
two edges. Their union is a theta(2,3,3).

**Proof.** At any shared vertex, each pentagon uses two incident edges. Since
the ambient degree is at most three, at least one of these edges belongs to
both cycles. Thus the intersection has no isolated vertices. Its components
are paths with at least one edge: a cycle component would make the two
five-cycles identical.

Write k for the number of shared edges and r for the number of intersection
components. The number of common vertices is k+r, so k+r<=5 and k>=r.
Consequently r<=2.

Suppose first that r=1. The two complementary paths have lengths 5-k each
and have disjoint interiors. Their union is a simple cycle of length 10-2k.
The cases k=1 and k=3 produce C8 and C4. If k=4, both complementary paths are
the single edge joining the same endpoints, hence are equal in a simple
graph; the two pentagons would then coincide. The only possibility is k=2,
and the three paths in the union have lengths 2,3,3.

Now suppose r=2. We have k=2 or k=3. If k=3, all five vertices are common;
distinct pentagons on those same vertices require a chord of the first
pentagon and therefore a triangle.

If k=2, the common components are two vertex-disjoint edges, say ab and cd.
Each cycle has two remaining connecting paths joining the endpoints of
these shared edges, with lengths 1 and 2. All four connector interiors are
disjoint, since the entire intersection consists of the two shared edges.
There are two possible pairings of the endpoints for these connectors.

If the two cycles use the same pairing, corresponding distinct connector
paths have total length at most four, giving C3 or C4. A pair of single-edge
connectors cannot be distinct in a simple graph; if identical, it would be
another shared edge, contrary to k=2.

If the two cycles use different pairings, the union is a subdivision of K4.
The two opposite shared edges have length one, and the other four edge
paths have total length six. Each of the four triangle circuits of K4 lifts
to a simple cycle. Their lengths sum to twice the total length of the six
edge paths, namely 2(2+6)=16. At least one has length at most four, and its
length is at least three. Again C3 or C4 occurs. Thus r=2 is impossible.
This proves the lemma. QED.

## 3. No third pentagon meets an intersecting pair

**Lemma 2.** No pentagon other than the two defining pentagons intersects a
theta(2,3,3) that is the union of two pentagons of G.

**Proof.** Label its three paths

    u-a-v,    u-b-c-v,    u-d-e-v.

Let C1 be u-a-v-c-b-u and C2 be u-a-v-e-d-u. Vertices u and v already have
three neighbors in this union, so have no additional neighbors in G.

Suppose a third pentagon C meets C1. By Lemma 1, its intersection with C1
is one of the five two-edge paths of C1. Its complementary three-edge path
has interior disjoint from C1.

1. If the shared path is u-a-v, the complementary path must start through
   u-d and finish through e-v, since u and v are saturated. Its length three
   then forces it to be u-d-e-v. Hence C=C2.

2. If the shared path is a-v-c, the edge av is common to C and C2 but cannot
   extend to a common edge at either endpoint. At v, C uses vc rather than
   ve. At a, its other edge belongs to the complementary path and cannot be
   au, since that path's interior avoids C1. Thus av is an entire one-edge
   intersection component of C and C2, contradicting Lemma 1. The shared
   path b-u-a is excluded by the same argument with u and v interchanged.

3. If the shared path is v-c-b, its complementary path is v-e-y-b: the
   first edge is forced by saturation of v. The common edge ve with C2
   cannot extend at v, so Lemma 1 forces extension through ed at e. Thus
   y=d and db is an edge of G. The edges ub,bd,du form a triangle. The case
   c-b-u is symmetric.

These exhaust all five shared two-edge paths. Finally, any pentagon meeting
C2 must also meet C1: its two-edge intersection with C2 cannot avoid all
three vertices u,a,v, since the remaining vertices d,e support at most one
edge. The preceding argument therefore excludes every third pentagon
meeting either C1 or C2. QED.

**Theorem 1.** Every pentagon cluster of G is either one pentagon or one
theta(2,3,3). Different clusters are vertex-disjoint.

This follows immediately from Lemmas 1–2. Neither minimum degree nor
C16-freeness has been assumed. An additional edge between vertices of one
cluster is impossible as well: a pentagon chord creates a triangle; in the
theta, only its five degree-two vertices can be endpoints of an extra edge,
and every nonadjacent such pair is at distance at most three in the theta,
so an extra edge would create C3 or C4.

## 4. Cubic edge density outside pentagons

Assume now that G is cubic. Let a be its number of isolated pentagon
clusters, b its number of theta clusters, and n0 the number of vertices in
no pentagon. Put n=|V(G)|. Let F be the spanning subgraph consisting of all
edges that belong to no pentagon.

The cluster theorem gives

    n = 5a+7b+n0,
    |E(G) minus E(F)| = 5a+8b,
    |E(F)| = (5a+5b+3n0)/2.

Consequently

    |E(F)| - 5n/14 = (5a+8n0)/7 >= 0,

and therefore

    |E(F)| >= ceil(5n/14).

Each isolated pentagon has five vertices of degree one in F. Each theta
has five such vertices and two vertices of degree zero in F. Every vertex
outside the clusters has degree three in F. Thus F has exactly

    P=5(a+b) degree-one vertices, n0 degree-three vertices,
    and 2b isolated vertices.

The coefficient 5/14 is attained by the explicit 224-vertex graph in
Section 6.1. Its hypotheses are exactly those of this section; it is not
claimed to be free of all power-of-two cycles.

## 5. A matching of edges outside pentagons

**Theorem 2.** Under the cubic hypotheses of Section 4, the matching number
of F satisfies

    nu(F) >= ceil((5n+10a)/26) >= ceil(5n/26).

**Proof.** Take a maximum matching M in F. Write x,y,z for the numbers of
its edges joining degree-three to degree-three, degree-three to degree-one,
and degree-one to degree-one vertices, respectively. Let u be the number
of unmatched degree-three vertices and v the number of unmatched
degree-one vertices. Then

    n0=2x+y+u,       P=y+2z+v,       |M|=x+y+z.

Every neighbor of an unmatched nonisolated vertex is matched, since
otherwise M could be enlarged by one edge. Furthermore the two endpoints
of a matched edge cannot both have unmatched neighbors: if those neighbors
are distinct, there is an augmenting path of three edges; if equal, there
is a triangle. F is triangle-free as a subgraph of G.

For each of the x+y matched edges with a degree-three endpoint, at most
one endpoint therefore meets unmatched vertices and it has at most two
available incidences. Matched edges joining two degree-one vertices have
none. Counting all edges from unmatched nonisolated vertices yields

    3u+v <= 2(x+y).

It follows that

    5n0+7P
      = 10x+12y+14z+5u+7v
      <= 10x+12y+14z+7(3u+v)
      <= 24x+26y+14z
      <= 26(x+y+z).

But 5n0+7P=5n+10a, proving the claim. QED.

The coefficient 5/26 is attained by the 130-vertex graph in Section 6.2.
Thus it cannot be improved using only the stated cubic C3/C4/C8-free
hypotheses. Stronger assumptions from global counterexample minimality
may still allow an improvement.

### 5.1. Extension with degree deficits, including isolated vertices

The cubic restriction can be removed by retaining the deficit

    D = sum_v(3-deg_G(v)) = 3N-2|E(G)|.

For every finite simple subcubic C3/C4/C8-free graph, connected or not,
the same F and isolated-pentagon cluster count a satisfy

    |E(F)| >= max(0, ceil((5N-7D)/14)),
    nu(F) >= max(0, ceil((5N+10a-7D)/26)).

We first prove a general matching lemma. If J is any finite triangle-free
simple graph of maximum degree at most three, and n_i counts its degree-i
vertices, then

    26 nu(J) >= 7n_1+6n_2+5n_3.                         (1)

Give each nonisolated vertex of degree d the weight 8-d, and each isolated
vertex weight zero. Choose a maximum matching. Every nonisolated unmatched
vertex has all its neighbors matched, and its weight satisfies 8-d<=7d.
Thus all unmatched weight is at most seven times the number of incidences
from unmatched to matched vertices. For a matched edge with endpoint
degrees i,j, at most one endpoint can meet unmatched vertices, by the
same augmenting-path/triangle argument as above. There are at most
max(i,j)-1 such incidences. Its two endpoint weights plus the incidence
charge are therefore at most

    16-i-j+7(max(i,j)-1).

For unordered degree pairs (1,1),(1,2),(1,3),(2,2),(2,3),(3,3), these
bounds are respectively 14,20,26,19,25,24, all at most 26. Summing proves
(1). A single K1,3 attains equality in (1).

Now return to G. Let m_i count vertices outside the pentagon union whose
degree in G is i, and put n_out=m_0+m_1+m_2+m_3. Let D_cl be the sum of
deficits on the clusters. Every cluster port has degree two or three in
G, and its deficit is respectively one or zero. The theta branch vertices
have degree three. Hence F has

    n_1(F)=5(a+b)-D_cl+m_1,
    n_2(F)=m_2,       n_3(F)=m_3,

while D=D_cl+3m_0+2m_1+m_2. Direct substitution gives the exact identity

    7n_1(F)+6n_2(F)+5n_3(F)
      = 5N+10a-7D + 16m_0+16m_1+8m_2
      >= 5N+10a-7D.

The surplus includes isolated outside vertices explicitly; their weight
in the matching lemma is zero, not eight. Apply (1) to F to obtain the
claimed matching bound. For the edge bound, counting the 5a+8b pentagon
edges gives the exact identity

    14|E(F)| = 5N+10a+16n_out-7D >= 5N-7D.

Nonnegativity and integer rounding yield both displayed inequalities.
The coefficient seven on D cannot be reduced in these forms: the
uncompleted theta gadget itself has N=7, D=5, a=0, and F empty.

For example, an order-32 deficit-six block has at least nine internal
edges on no internal pentagon and a matching of at least five such edges;
an order-33 deficit-five tail has at least ten such edges and a matching
of at least five. These are statements inside the specified graph. An
edge on no pentagon within a block might still lie on a pentagon using
vertices outside the block, so a global witness inference requires that
additional issue to be resolved.

## 6. Explicit sharpness examples

Use the same seven-vertex theta gadget throughout. Its vertices are
u,v,a,b,c,d,e and its edges are

    ua,av,ub,bc,cv,ud,de,ev.

Its five degree-two ports are a,b,c,d,e. Among the ports, the only gadget
edges are bc and de. Every port will receive exactly one exterior edge.

### 6.1. Edge-density equality: 224 vertices

Place one gadget at each of the 32 vertices of the five-dimensional cube
Q5. Its cube vertices are binary five-tuples, with an edge when exactly
one coordinate differs. Number the coordinate directions 0,1,2,3,4.

At a cube vertex of even parity, assign directions 0,1,2,3,4 to ports
a,b,c,d,e, respectively. At a cube vertex of odd parity, assign directions
0,1,2,3,4 to ports a,b,d,c,e, respectively. For each cube edge in direction
i, join the i-port of its two gadgets. This is a finite simple cubic graph.

A cycle using exterior edges projects to a nonempty closed trail of Q5:
no exterior edge can be repeated by a simple cycle. Q5 has girth four, so
at least four exterior edges are used. Between consecutive exterior edges,
the cycle travels between distinct ports in a gadget and uses at least
one internal edge. Thus its length is at least twice its number of exterior
edges, and in particular at least eight.

For an eight-cycle to occur, it must project to a four-cycle of Q5 and use
one internal edge at every gadget. Every cube four-cycle alternates the
same two coordinate directions. At an even vertex, a one-edge port passage
requires the direction pair {1,2} or {3,4}; at an odd vertex, it requires
{1,3} or {2,4}. These two sets of allowed pairs are disjoint. No projected
square can lift with all four internal passages of length one. Thus there
is no C8, and there are no C3 or C4 either.

All pentagons are internal, exactly two per gadget. Therefore

    n=32*7=224,   a=0,   b=32,   n0=0,
    |E(F)|=32*5/2=80=5n/14.

Here F itself is a matching, since every port has one exterior edge.
This graph has the explicit 16-cycle, in the verifier's integer labels,

    0,2,1,4,3,17,14,16,15,18,75,70,73,59,60,5,0.

It is therefore a sharpness control and not an Erdős–Gyárfás counterexample.

### 6.2. Matching equality: 130 vertices

Let X be the fifteen nonzero vectors in the four-dimensional vector space
over F2, encoded by integers 1,...,15 with bitwise XOR as addition. There
are 35 triples {x,y,x XOR y} with x,y distinct nonzero vectors. Every point
belongs to seven triples, and two distinct points belong to exactly one.

Delete the following two collections, each consisting of five disjoint
triples that partition X:

    S1: {1,2,3}, {4,8,12}, {5,10,15}, {6,11,13}, {7,9,14};
    S2: {1,4,5}, {2,8,10}, {3,13,14}, {6,9,15}, {7,11,12}.

Each displayed triple has XOR zero, and the two collections have no triple
in common. The remaining 25 triples form a linear three-uniform incidence
system in which every point lies in five triples.

Place a theta gadget at every point. For each remaining triple, add a fresh
vertex and join it to one unused port in each of its three point gadgets.
Since every point has five incident triples, all five ports are used once.
Any fixed bijection between those five incidences and the five ports works.

The incidence graph between points and triples is bipartite and has no
four-cycle: two distinct points cannot lie together in two triples. Its
girth is therefore at least six. A simple cycle of the constructed graph
using exterior edges projects to a nonempty closed incidence trail, using
at least six exterior edges. For every two exterior edges it must also
travel between distinct ports of a gadget, using at least one internal
edge. Its length is consequently at least nine. All C3,C4,C8 are absent;
all pentagons are the internal gadget pentagons.

The graph is simple and cubic, and

    n=15*7+25=130,   a=0,   b=15,   n0=25.

F is the disjoint union of 25 stars K1,3, one centered at each triple vertex.
It has a matching of size 25, and every matching has at most 25 edges since
each F-edge meets one of those 25 centers. Hence

    nu(F)=25=5n/26.

The verifier's labels give the explicit 16-cycle

    0,2,1,4,3,106,51,49,52,53,123,89,84,86,108,5,0.

This graph too is a sharpness control for the stated structural hypotheses,
not a counterexample to Erdős–Gyárfás. The two 16-cycle witnesses were found
by an independently implemented DFS and are checked directly below.

## 7. Consequence for globally minimal actual counterexamples

Let G additionally be a globally minimum-order actual counterexample to
Erdős–Gyárfás, compared against all finite simple graphs of minimum degree
at least three, including graphs with mixed degrees. Suppose G is cubic
and triangle-free. It is then C4- and C8-free as well, so all preceding
conclusions apply.

For every edge uv in F, contract uv. Since uv lies in no triangle, its
endpoints have no common neighbor; the quotient remains simple. The new
vertex has degree four, and all other degrees remain three. The quotient
has fewer vertices and minimum degree at least three, so global minimality
supplies a simple cycle of power-of-two length P.

This quotient cycle cannot avoid the contracted vertex, because then it
would already be a dyadic cycle in G. Nor can its two incident quotient
edges lift to edges at the same endpoint of uv, for the same reason. Thus
the cycle lifts through uv to a simple cycle of length P+1 containing uv.
P=4 would put uv on a pentagon, contrary to uv in F; the next possible
power of two is at least eight. Therefore every edge in F lies on a cycle
of length

    2^k+1 >= 9.

In particular at least ceil(5n/14) edges, including a matching of at least
ceil(5n/26) edges, have these long singleton-contraction witnesses. Witness
cycles for different edges need not be distinct or mutually compatible.

The global comparison class matters: the contraction has a degree-four
vertex, so minimum order only within the cubic class would not justify
this inference. The note does not show that a globally minimal actual
counterexample is cubic or triangle-free.

## 8. Reproduction and evidence boundary

Run the adjacent standard-library verifier:

    python3 -I verify_pentagon_clusters.py
    python3 -I verify_deficit_extension.py

It independently enumerates every vertex-overlap placement of a second
five-cycle on a first, and of a third five-cycle on the seven-vertex theta,
using injective vertex assignments. Disconnected shared-path patterns are
included. It confirms the two-cycle and no-third assertions after checking
actual degrees and all simple cycles through length eight.

It also constructs both explicit sharpness graphs, enumerates all their
simple cycles through length eight, recovers the actual pentagon clusters,
verifies the edge sets F, and checks the supplied simple 16-cycle witnesses.
Matching optimality in the controls is
certified by a matching and a vertex cover of equal cardinality; no matching
algorithm or external graph package is trusted. Full graph edge lists and
these certificates are written to sharp_examples.json; the check receipt
is verification.json.

The second independent checker enumerates all labeled triangle-free simple
subcubic graphs through seven vertices, including disconnected graphs and
isolates. Exact matching numbers are computed by vertex-subset recurrence.
It checks (1) for every graph and checks the cluster/deficit identities and
both generalized bounds on every C4-free graph in that range. C8 is
automatically absent at these orders. Its receipt is
deficit_extension_checks.json. These counts are of labeled graphs, not
isomorphism classes.

These finite computations support the written proofs above. The universal
classification and density theorems rest on those proofs, not on a bounded
graph search.
