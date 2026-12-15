# Terminal-distance exclusions for arbitrary-size neighbors

15 December 2026. Written analytic results under explicit graph hypotheses.
These are not Lean-formalized and do not solve Erdős #64. Separate research
agents reviewed the proofs below; the precise review scope and supporting
finite checks are recorded in `AUDIT.md`. This is not external peer review.

## 1. A strict metric bound for every cyclic subcubic graph

Let B be a finite connected simple graph of maximum degree at most three,
with no C3, C4, or C8. Let p,q,r be three distinct vertices, each of degree
at most two in B. Define

    N = |V(B)|,
    D = sum_v (3-deg_B(v)) = 3N-2|E(B)|,
    s = d_B(p,q)+d_B(p,r)+d_B(q,r).

If B contains a cycle, then

    N + D >= s + 5.

Since N+D is even, the equivalent rounded form is

    N + D >= 2 floor(s/2) + 6.

This improves the earlier metric consequence N+D>=2ceil(s/2)+4 whenever
s is even, at every graph order. The constant 5 is sharp: on C5 choose
terminals 0,2,4 in cyclic order 0,1,2,3,4. Then N=5,D=5,s=5.

### 1.1. No cycle can be fully attached to an isometric tripod

We first prove a small structural lemma whose scope has no order bound.
Let T be a path or a subdivided three-leaf star, isometric in B: the
distance in B between any two vertices of T equals their tree distance.
In the three-arm case its central degree-three vertex has no neighbor
outside T, because B is subcubic.

Suppose an outside cycle C has one neighbor f(x) in T for every x in C,
and f is injective. Put L=|C|. For any x,y in C, isometry gives

    d_T(f(x),f(y)) <= d_C(x,y)+2.

In particular consecutive cycle contacts have tree distance at most three.
They cannot have distance one, which would form C4 together with their
two attachment edges and the cycle edge. Thus consecutive contact distances
are exactly two or three. Also L>=5, since B has no C3 or C4.

**Contacts on one path.** If T is a path, or all contacts lie on one arm,
let h be the span of their integer positions on that path. Injectivity
gives L<=h+1; the distance inequality at the extreme positions gives
h<=floor(L/2)+2. Hence h<=5. The possible consecutive-contact graph on
positions 0,...,5 has an edge exactly at distance two or three. It is a
theta graph with branch vertices 2 and 3 and paths

    2-0-3,    2-5-3,    2-4-1-3.

Its only simple cycles have lengths 4,5,5. A permitted outside cycle must
therefore be one of the two five-cycles. Up to translation and reflection
the contact sequence is

    0,2,4,1,3.

The contacts at positions 0 and 4 have a two-edge outside arc. That arc,
their attachment edges, and their four-edge tree path form C8. Contradiction.

**Contacts on multiple tripod arms.** Let the largest contact depths on
the three arms be a>=b>=c>=0; here b>0. There is no contact at the center.
Injectivity gives L<=a+b+c. The contacts at depths a,b on different arms
give

    2(a+b-2) <= L <= a+b+c,

so a+b-c<=4 and therefore a<=4. All contacts lie within four edges of the
center, irrespective of L or the order of B.

A depth-three contact can only have a cycle neighbor at depth one on its
own arm: every other contact has tree distance outside {2,3}. It cannot
have two distinct cycle neighbors and is impossible. A depth-four contact
must have its two cycle neighbors at depths one and two on its own arm.
The depth-two contact's other cycle neighbor must then lie at depth one
on a different arm. This gives a two-edge outside arc from a depth-four
contact to a depth-one contact on another arm. Their tree distance is five,
but the arc and attachment edges have length four, contradicting isometry.

Thus only depths one and two occur. The three depth-one positions form
a triangle in the possible contact graph; the depth-two positions are
independent, and each is adjacent precisely to the depth-one positions on
the other two arms. A cycle of length at least five in this six-vertex
graph must contain a segment

    depth-two contact -- depth-one contact -- depth-two contact.

Indeed it uses at least two depth-two positions; avoiding such a segment
would require at least four distinct depth-one positions. The two outer
contacts belong to different arms and have tree distance four. Their
two-edge outside arc, two attachment edges, and the four-edge tree path
form C8. Contradiction.

This proves that no outside cycle with the stated full matching of its
vertices to an isometric path or tripod can occur.

### 1.2. Equality in the earlier Steiner inequality is impossible here

Let tau be the minimum number of edges of a connected subgraph containing
p,q,r. The earlier theorem in `../steiner_metric/STEINER_METRIC.md` proves

    N+D >= 2tau+4 >= s+4.

Suppose the claimed cyclic improvement fails. Integer arithmetic forces
N+D=s+4=2tau+4. Every minimum connecting tree T then has t=tau+1 vertices,
and the sum of its three pair-path lengths equals s. Each of those paths
is therefore geodesic. Every path in T lies in one of these terminal-pair
paths, so T is isometric in B.

An outside vertex cannot have two neighbors u,v in T. Isometry would give
d_T(u,v)<=2. Distance one produces a triangle, and distance two produces
C4. Thus outside neighbors are not repeated. Also every T vertex has at
most one outside neighbor: its nonterminal arm vertices have two tree
neighbors, its terminal leaves have degree at most two in B, and its
degree-three center is saturated. In the path-shaped case the internal
terminal also has degree at most two and is saturated.

Let D_T be the deficit sum over T. Its boundary edge count is t+2-D_T,
and its outside neighbors are all distinct. Hence

    N >= 2t+2-D_T >= 2t+2-D = N.

Equality implies D_T=D and that every outside vertex has exactly one
neighbor in T. Every outside vertex has degree three in B, so the induced
outside graph is 2-regular: its components are cycles. Each such cycle is
fully matched to distinct vertices of the isometric T, which Section 1.1
rules out. Thus there are no outside vertices and B=T, contradicting that
B contains a cycle. The strict cyclic metric inequality follows.

## 2. Consequences for all-order block families

An intermediate block of order N>=6 in the packet 086 chain has six
boundary edges and D=6. Its edge count is (3N-6)/2 and its cyclomatic
number is N/2-2>=1, so it is cyclic. The three incoming terminals have
degree at most two. Therefore

    d01+d02+d12 <= N+1,

or, using the even order,

    N >= 2 floor((d01+d02+d12)/2).

This applies to every larger neighbor, without any classification or cap
on its order, kernel, girth beyond the stated exclusions, or number of
cycles. If an exact prefix profile forbids certain internal path lengths,
the three actual shortest distances must each belong to the corresponding
allowed sets. Minimize their sum over the triangle inequalities, WITHOUT
an even-sum restriction, to obtain a valid necessary order bound here.
Combine it with the earlier minimum-Steiner-path bound, which DOES use an
even sum. The two arithmetic optimizations must not be conflated.

For an entire expanded terminal tail with boundary five, D=5. Once its
order is at least five it is cyclic, and the analogous necessary bound is

    d01+d02+d12 <= N.

Its order is odd. Thus the packet 090 distance profile (8,9,7) forces an
intermediate neighbor to have order at least 24 and either entire terminal
tail to have order at least 25. A shore containing the sixteen-vertex run
of eight two-blocks consequently has order at least 66. The same result
now follows from one all-order theorem instead of separate C9/C10 equality
case arguments.

## 3. Relation to the twelve-vertex profiles

The root computation supplies exact port-pair spectra for every classified
twelve-vertex block and every allowable choice of three incoming ports.
Whenever a pair spectrum forces a neighboring terminal distance at least
seven, every neighbor family whose corresponding terminal diameter is at
most six is excluded at arbitrary order. Such a diameter restriction must
be a verified property of the family, not inferred from its number of
kernel vertices.

For the exceptional twelve-vertex shape obtained from K3,3 by leaving a
perfect matching unsubdivided and subdividing the other six edges once,
the six ports split into two triples. Within either triple the internal
path spectrum is reported as {3,4,5,6,8,9,10}. Adding the two crossing edges
and excluding C4,C8,C16 forces each corresponding neighboring path to have
length seven or at least twelve. Every selection of three ports contains
one such pair, so the terminal-diameter exclusion covers all selections.
These specific spectra are inputs from the root computation and should
be checked against its recorded exact profile certificate before reporting.

The cyclic inequality is independent of that finite certificate and is
available for every exact profile, including larger blocks. It is a
necessary condition and does not produce a globally compatible smaller
replacement or force a minimal four-shore to exist in a counterexample.

## 4. All neighbors of a homogeneous exceptional port triple are large

Assume the root's exact spectrum certificate for the exceptional
twelve-vertex K3,3 subdivision described in Section 3. Suppose its three
ports on one side constitute one entire strong triple. Any simple path
joining the corresponding terminals on the other side must have length
in

    H = {7} union {12,13,14,...}.

This section proves, analytically and without enumerating the neighbor,
that a neighboring intermediate block has order at least 26 and an entire
expanded terminal tail on that side has order at least 27.

### 4.1. Three auxiliary facts

**A two-block cannot intervene.** It consumes two of the three interface
edges and joins their endpoints by one edge. The matching strong port
pair in the twelve-block has an internal path of length five. The two
crossing edges and the two internal paths form C8. Thus the possible
two-block bypass does not evade the three-terminal argument.

**At most one leaf in a larger intermediate block.** Its total deficit is
six. At orders at least six it is cyclic. Successively prune leaves to
obtain its nonempty 2-core C; each removed leaf decreases the total
deficit by one. The core has at least five vertices since C3/C4 are
excluded. The local cut criterion of packet 086, applied to its vertex
set, gives

    3|V(C)|-2|E(C)| >= 5.

Therefore at most one vertex is pruned. In particular the original
intermediate block has at most one degree-one vertex. This uses the
local cut hypothesis, not just the total deficit.

**The least allowed connecting tree.** The three terminal-pair paths of
a minimum connecting tree have lengths in H, satisfy the triangle
inequalities, and have even sum. Their least possible sum is 26: the
triple (7,7,7) has odd sum, and the next possibility is (7,7,12).
Thus tau>=13. The earlier Steiner theorem gives N>=24 when D=6 and
N>=25 when D=5.

### 4.2. Common structure at the raw lower bounds

Consider either N=24,D=6 or N=25,D=5. Then N+D=30 forces tau=13.
Every minimum connecting tree has terminal-pair path lengths (7,7,12),
up to labeling, and tripod arm lengths (1,6,6). Denote the short-arm
terminal by A, the long-arm terminals by B,C, and the center by o.

There are no repeated outside contacts to the tree. By the contact
analysis in the earlier Steiner proof, a repeated neighbor would join
two arms within two steps of o. Their tree distance is three or four;
distance two is forbidden by C4. Substituting the two-edge outside
shortcut into the corresponding terminal-pair tree path shortens it by
one or two. This produces length five or six from a seven-path, or
length ten or eleven from a twelve-path, contradicting H.

Consequently q=0. Equality in the degree count forces every outside
vertex to have exactly one tree neighbor and degree three, with all
degree deficits on the tree. The outside induced graph is 2-regular.
Its order is ten in the intermediate case and eleven in the tail case.

### 4.3. Intermediate equality N=24 is impossible

The outside graph is C10 or two disjoint C5s. There is at most one leaf
in the intermediate block. It lies in the connecting tree and must be
one of its terminal leaves. Therefore either all three terminal leaves
have degree two and attach directly to outside cycles, or exactly one
terminal has degree one and the other two attach directly.

If there are two C5 components and all three terminals attach directly,
two attach to the same cycle and have a path of length at most four.
This contradicts H. With one degree-one terminal, the two direct
attachments must lie on different C5s, for the same reason.

In this latter case the degree-one terminal has a tree path of length
r<=3 to some vertex having an outside attachment. If the leaf is on a
long arm, it consumes one outgoing incidence; each subsequent tree
vertex without an outside neighbor consumes another, and there are
only three outgoing incidences. If the leaf is the short terminal A,
only two outgoing incidences remain, so at least one of the two long
arms has an outside attachment within two steps of o; its distance
from A is at most three. These paths reach an attachment before any
other terminal.

The reached C5 contains one of the directly attached terminals. The
two cycle arcs give two distinct simple terminal paths. Each has
length at most r+2+4<=9. Both would have to equal seven to belong to
H, but their difference is odd and nonzero because their cycle-arc
lengths sum to five. Contradiction. Coincident attachment vertices
would already give a terminal path of length at most three and are
also impossible. Thus the two-C5 case is eliminated.

Now suppose the outside graph is C10. If all three terminals attach
directly, their three cycle-neighbor pairs would each have to be at
cycle distance at least five. Three distinct vertices of a ten-cycle
cannot have this property. With one degree-one terminal, the other
two direct attachments must be opposite on C10: their shortest cycle
route gives a terminal path of length at most seven, and H requires
that length to be seven.

If the degree-one terminal is on a long arm, it reaches its closest
outside attachment in r<=3 tree edges, as above. Let x,y be the
opposite direct attachment vertices and z this third cycle vertex.
The two shortest cycle routes from z give paths of lengths

    r+2+d_C10(z,x),    r+2+d_C10(z,y).

Both are at most ten and so both must equal seven. But distances to
opposite vertices of C10 sum to five, forcing 2(5-r)=5, impossible
for integer r.

Finally suppose the degree-one terminal is A on the length-one arm.
All ten outside-cycle contacts lie on the two length-six arms, with
depths 1,...,6 from o. For any outside cycle edge joining contacts on
one arm at depths i<j, the corresponding simple A-to-long-terminal
path has length 10-(j-i). Membership in H forces j-i=3. For an edge
joining different arms at depths i,j, the two corresponding simple
A-to-long-terminal paths have lengths 10+i-j and 10+j-i. Both lie in
H only when |i-j|=3. Thus every cycle edge joins depths differing by
exactly three. A connected component of this contact graph is confined
to one of the depth pairs {1,4}, {2,5}, {3,6}. Each pair has at most four
distinct contact sites, two on each arm. It cannot support the ten
distinct contacts of C10. Contradiction.

All possibilities at N=24 are excluded. Intermediate order is even,
so every such neighbor has

    N >= 26.

### 4.4. Entire terminal-tail equality N=25 is impossible

The outside induced graph has eleven vertices and is either C11 or a
disjoint C5 and C6. All three incoming terminals have degree exactly
two in the expanded tail, so each attaches directly to this outside
graph. In the two-cycle case two terminal attachments lie on the same
cycle and give a path of length at most five, contradicting H.

In the C11 case each pair of attachments must have cycle distance at
least five, since their two attachment edges give a terminal path and
H excludes every length below seven. The three pairwise cycle distances
would then sum to at least fifteen, but on an eleven-cycle their sum
is at most eleven. Contradiction.

Thus N=25 is excluded, and the odd-order tail satisfies

    N >= 27.

The complementary port triple of the exceptional twelve-block is also
homogeneous. If it lies in a chain with that interface assignment, both
entire expanded terminal tails satisfy this bound, giving the conditional
shore estimate

    |S| >= 27+12+27 = 66.

The proof restricts complete families of arbitrarily large possible
neighbors through their path spectra. It does not show that every block
or shore must have this exceptional interface assignment.

## 5. Additional bipartite-family restrictions

For a bipartite neighbor the sum of its three terminal distances is even.
Under the homogeneous H constraints, if the three ports do not all lie
in one bipartition class, the same-class pair has distance at least twelve
and the other pairs at least seven. Thus s>=26. The cyclic metric theorem
gives intermediate order at least 26 and expanded tail order at least 27.

If all three ports lie in one bipartition class, all three pair distances
are even and therefore at least twelve. Now s>=36, and the same theorem
gives intermediate order at least 36 and expanded tail order at least 37.
These are all-order family exclusions. They use bipartiteness of the
actual neighboring block or tail, not just bipartiteness of a suppressed
kernel or of the preceding twelve-vertex block.

## 6. Kernel-location restrictions exclude arbitrarily large families

This section uses the all-order core description in `CLASSIFICATION.md`,
not merely its order-twelve enumeration. For an intermediate block with
a nonempty cubic suppressed kernel, there are two possibilities: a
leafless 2-core with six degree-two subdivision vertices, or a 2-core
with five degree-two subdivision vertices and one attached leaf. In the
latter case the leaf's parent is a degree-two vertex of the 2-core. The
core is bridgeless; its suppressed cubic kernel is a connected loopless
multigraph, with parallel edges retained. The total of the subdivision
budget and the possible extra leaf edge is always six.

Each incoming terminal of degree two lies at a subdivision position on
one kernel edge. If an incoming terminal is the one leaf, project it to
its parent on a kernel edge. Call these the three terminal support edges.
The small pure-cycle case with no cubic kernel is separate and is already
excluded by the distance requirements below.

### 6.1. A strong pair requires disjoint kernel edges

Suppose a terminal pair has distance at least seven. Its two support
edges cannot be the same or incident at a kernel vertex. On one edge,
the intervening subdivision segment plus the possible leaf edge has
length at most six. On incident edges, use the path through their
shared endpoint: the distances from subdivision positions to that
endpoint cost at most the numbers of subdivision vertices on the two
edges, plus the possible leaf edge. Again the total is at most six.
This includes parallel edges, since those have common endpoints.

Consequently the three support edges of a homogeneous strong triple
must form a matching. They must in fact form an INDUCED matching.
Otherwise let g be a kernel edge joining an endpoint of one support
edge to an endpoint of another. The corresponding terminal path uses
one unsubdivided kernel step (g) and at most the subdivision/leaf budget
on these three edges. The third support edge is vertex-disjoint from
the first two and is not g, so at least its one subdivision unit lies
outside this route. The path therefore has length at most

    1+(6-1)=6,

again contradicting the strong-pair distance lower bound.

This excludes, at every order, neighbor families whose incoming ports
are concentrated on a common kernel edge, on incident edges, or on a
matching with an edge between two matched pairs. It does not say that
the entire kernel must have large girth or large order.

### 6.2. The three support edges require a large connecting subgraph

For three support edges e1,e2,e3 in the suppressed kernel K, let sigma
be the fewest edges of a connected subgraph of K containing at least
one endpoint of each support edge. A one-vertex subgraph is allowed.
Then the corresponding minimum connecting tree in the actual block
satisfies

    tau_B <= sigma + 6.

To prove this, choose a connected kernel subgraph attaining sigma and
expand all its edges. For each terminal support edge not already
included, choose an endpoint present in the subgraph and add the
partial subdivided segment to the terminal. Multiple terminals on
the same support edge can all use that same endpoint, so their union
costs at most the subdivision count of that edge. For a support edge
already included, its expansion contains the required subdivision
position. Add the possible leaf edge if that terminal is the leaf.
The resulting connected subgraph contains all terminals. Its original
kernel-edge cost is sigma, and its total additional cost is at most
the six-unit subdivision-plus-leaf budget. Extracting a connecting tree
cannot increase this cost.

The homogeneous path constraint H forces tau_B>=13, so

    sigma >= 7.

In particular, a homogeneous neighbor is impossible if some kernel
vertex has an endpoint of each terminal support edge within distance
two: the three connecting paths would give sigma<=6. This is an
exclusion of an arbitrarily large family; enlarging the kernel far
from those port locations does not repair the obstruction.

For a bipartite neighbor whose three incoming ports are in one
bipartition class, every terminal-pair tree path is even and at least
twelve. Thus tau_B>=18 and sigma>=12. In particular, placing endpoints
of all three support edges within distance three of one kernel vertex
is impossible, since that would give sigma<=9.

These projection arguments are upper bounds on the lengths of explicit
expanded connected subgraphs. They do not treat the unweighted kernel
as a length-preserving graph minor or infer cycle lengths from it.
