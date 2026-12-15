# Three-terminal metric bound in subcubic graphs

15 December 2026. Analytic lemma reviewed by separate mathematical agents and
the coordinating researcher. These internal reviews are not external human
peer review. The result is not Lean-checked and does not solve Erdős #64.

## Statement

Let B be a finite connected simple graph of maximum degree at most three, with
no cycles of lengths 3, 4, or 8. Let p, q, r be three distinct vertices of B,
each of degree at most two in B. Put

    N = |V(B)|,
    D = sum_v (3 - deg_B(v)) = 3N - 2|E(B)|,
    s = d_B(p,q) + d_B(p,r) + d_B(q,r).

Let tau be the fewest edges in a connected subgraph of B containing p, q, r.
Then

    N + D >= 2 tau + 4 >= 2 ceil(s/2) + 4.

In particular N >= s + 4 - D. The constant 4 in the stronger Steiner form
is sharp for trees that are themselves minimal connecting trees of the three
terminals.

## 1. Shape of a minimum connecting tree

A connected subgraph with the minimum number of edges is a tree T, since an
edge of a cycle could be deleted. Every leaf of T is one of p, q, r, since an
unmarked leaf could be pruned. Consequently T is either a subdivided tripod
with the three terminals as leaves, or a path with one terminal internal.
In the tripod case let c be its branch vertex. In the path case let c be its
internal terminal. View T as three arms from c to p, q, r, with one arm of
length zero in the path case. Denote the vertices at distance i on a positive
arm A by a_i, and similarly b_i and c_i for the other two arms. The symbol c
without a subscript denotes the center.

There is no edge of B joining nonadjacent vertices of T. Indeed a chord with
ends on one arm replaces a segment of length at least two by one edge and
shortens a connecting tree. A chord joining different arms at distances a,b
from c likewise permits replacement of either arm segment by that edge, so
minimality forces a=b=1; but then the chord forms a triangle. Chords from c
are included in the one-arm case. Thus T is induced.

Every vertex of T has at most one neighbor outside T. An internal arm vertex
has two tree neighbors; a terminal leaf has degree at most two in B; the
tripod center already has degree three in T; the path center is a terminal
with degree at most two and already has two tree neighbors.

## 2. Repeated contacts lie within two steps of the center

Suppose x outside T has two neighbors u,v in T. They cannot lie on the same
arm: a separation of one or two would produce a triangle or a 4-cycle, and
a larger separation would permit a strict shortening through the two-edge
path u-x-v. Neither can be c, by the center degree observation above.

If u lies at distance a from c on one arm and v on another arm, deleting
the c-to-u segment and reconnecting through u-x-v gives a connecting tree
with tau-a+2 edges. Removed internal vertices carry no terminal. Hence a<=2;
similarly v lies within two steps of c. Every repeated contact is therefore
a group drawn from

    a_1, a_2, b_1, b_2, c_1, c_2,

omitting nonexistent positions. A group has at most one position from each
arm, and cannot contain two distance-one positions, which would form a
4-cycle through c. The groups of different outside vertices are disjoint,
because each T vertex has at most one outside neighbor.

There is in fact no group of three. Such a group uses all three positive
arms, so c is not a terminal. If the contact depths are a,b,d, replacing the
tripod from c to those three neighbors by the three-edge star centered at x
would strictly shorten T unless a+b+d<=3. All three depths are positive, so
this exceptional case would have all depths one, giving a 4-cycle. Thus
each outside vertex meeting T more than once meets it exactly twice.

Let q(T) be the number of these outside vertices; equivalently it is the
excess of the number of edges leaving T over the number of distinct outside
neighbors of T.

## 3. Two contacts on three different arms are impossible

Suppose two repeated-contact pairs together involve all three arms. On
their shared arm the two contacts must be a_1 and a_2. Relabel the other
arms and outside vertices so x joins a_1 to b_2; the b_2 choice is forced
because a_1,b_1 would give C4. The other vertex y joins a_2 to c_j, where
j is one or two.

If j=1, there is the explicit simple eight-cycle

    c, b_1, b_2, x, a_1, a_2, y, c_1, c.

If j=2, the local tripod on the first two edges of each arm has six edges.
Replace it by the five-edge tree

    b_2 - x - a_1 - a_2 - y - c_2.

This still connects the three terminal tails, removes no terminal, and is
strictly shorter. Both possibilities contradict the hypotheses.

It follows that if q(T)>=2, the pairs all use the same two arms. There are
only four available positions on these two arms, so there are exactly two
pairs. They must have the form

    x adjacent to a_1 and b_2;
    y adjacent to a_2 and b_1.

The alternative matching containing a_1,b_1 is forbidden by C4.

## 4. An exchange gives a minimum tree with at most one repeated contact

Among all trees with tau edges, choose T minimizing q(T). Suppose q(T)=2,
in the configuration just displayed. Replace the nonterminal vertex b_1
by x: delete the edges c-b_1 and b_1-b_2, and add a_1-x and x-b_2, retaining
all other tree edges. The resulting T' is a connected tree with tau edges
and the same three terminals. Its center is a_1. Its three arms begin

    A: a_1, a_2, a_3, ...;
    B: a_1, x, b_2, ...;
    C: a_1, c, c_1, ... .

If T was path-shaped the last arm ends at its terminal c, so c_1 does not
exist. In particular this exchange covers the path-shaped case as well.

The outside vertex b_1 is a repeated contact for T', through c and b_2.
Every other original outside vertex, except possibly a third neighbor z of
x, has no new neighbor in T'; original repeated contact y loses b_1.
The original x cannot have a third neighbor in T by Section 2. If its third
neighbor is y, the edges a_1-a_2-y-x-a_1 form C4. Thus a possible z is outside
the original T and distinct from y. Originally z had at most one T neighbor.

For z to be a second repeated contact in T', it must have an old neighbor v
in T' in addition to x. Apply Section 2 to the equally short T'. Since x
is the distance-one vertex on arm B, v must be a distance-two vertex on a
different arm: v=a_3 or v=c_1. Distance-one choices give C4, and a neighbor
on the same arm is impossible. Nonexistent positions are simply excluded.

If v=a_3, there is the simple eight-cycle

    c, b_1, y, a_2, a_3, z, x, a_1, c.

If v=c_1, there is the simple eight-cycle

    c, b_1, y, a_2, a_1, x, z, c_1, c.

Every named vertex in either list is distinct under the construction, and
every successive pair is an actual edge. Thus neither case occurs. T' has
exactly one repeated contact, contradicting the choice of T. Therefore a
minimum connecting tree with q(T)<=1 exists.

## 5. Counting

Let t=|V(T)|=tau+1, and let D_T be the sum of degree deficits over T.
Since T is induced, the number e_out of edges leaving T is exactly

    e_out = 3t - D_T - 2(t-1) = t+2-D_T.

At most one outside vertex is counted twice, and none is counted three
times, so the number of distinct outside neighbors is at least e_out-1.
Therefore

    N >= t + e_out - 1 = 2t+1-D_T >= 2tau+3-D.

Here D_T<=D because the graph is subcubic. Also N+D=4N-2|E(B)| is even.
The integer inequality N+D>=2tau+3 consequently strengthens to

    N+D >= 2tau+4.

Finally the sum of the three pairwise distances in the tree is 2tau (each
tree edge separates one terminal from the other two). Graph distances are
no larger, so s<=2tau and tau>=ceil(s/2). This proves the statement.

## 6. Conditional application to packet 090

Packet 090's unique surviving strip of eight consecutive two-vertex
intermediate blocks has sixteen actual vertices. Its three unfinished
frontier pair spectra force the three internal distances in a connected
graph glued to that side to be at least 8, 9, and 7, up to permutation.
Those finite spectra and the complete strip classification are inherited
finite-certificate hypotheses here; they are not re-proved by this note.
Thus s>=24.

For the immediately following intermediate block of order at least four,
packet 086's no-bypass property gives exactly six edges to the exterior.
It is subcubic, connected, has total deficit D=6, and its incoming cut is a
matching. It is triangle-, C4-, and C8-free. The lemma gives

    |B| >= 24+4-6 = 22.

A following two-vertex block is already excluded by packet 087's explicit
nine-block obstruction. Reversing the strip gives the same preceding-block
restriction when that neighboring region is an intermediate region.

One can also use each ENTIRE terminal tail of the strip in the expanded
four-edge shore S. All four marked core edges lie in the terminal regions
of packet 086's nested chain, with two marks on each side. An entire tail
is connected: a three-edge-cut shore of a three-edge-connected graph is
connected, and edge subdivision preserves connectivity. Its boundary in
the original ambient graph is exactly its three matching chain-cut edges
plus the two exterior incidences of its two subdivision ports. Hence D=5.
The three chain-input vertices have degree two in the tail. Triangles in
the expanded shore are excluded by the localized primitive cut condition
(or the packet 084 primitive hypothesis); C4 and C8 are excluded by the
original dyadic-free assumption. The same distance restrictions apply
because tail interiors are disjoint from the strip. Therefore each tail
has at least

    24+4-5 = 23

vertices. The tails are disjoint and, with the strip, partition S. Thus any
such expanded minimum four-shore containing eight consecutive two-blocks
has order at least

    23+16+23 = 62.

This is conditional on the existence of that chain and run. It is not an
unconditional lower bound on a general counterexample, does not bound the
number or size of large blocks, and does not establish a globally smaller
replacement.

## 7. Independent finite falsification checks

`test_metric.py` checks the exact Steiner form using the identity

    tau = min_v (d(v,p)+d(v,q)+d(v,r)).

The center of a minimum connecting tree gives one inequality. Conversely,
the union of three shortest paths from any v is a connected subgraph
containing the terminals, giving the reverse inequality.

The exhaustive generator uses root-neighbor normalization only, which is
isomorphism-surjective, and checks every allowed later adjacency row. It
retains connected subcubic graphs without C3/C4/C8. Counts below concern
normalized labelled graphs with at least one eligible terminal triple,
not isomorphism classes.

| Order | Graphs checked | Terminal triples | Equality cases |
| --- | ---: | ---: | ---: |
| 3 | 2 | 2 | 2 |
| 4 | 6 | 18 | 10 |
| 5 | 28 | 196 | 60 |
| 6 | 219 | 2,640 | 438 |
| 7 | 2,469 | 44,250 | 3,732 |

All 47,106 triples passed. A further 2,000 sampled graphs of orders 8 through
40, using seed 9112215, gave 59,048 passing triples and 93 equality cases.
The samples start with a subcubic tree and add edges only when they create
none of C3/C4/C8. These finite checks are evidence against simple errors,
not a substitute for the all-order proof above.

The C8 exclusion cannot just be dropped. Start with K3,3 on classes
{0,1,2} and {3,4,5}; subdivide edges 0-3, 1-4, and 2-5 with vertices 6, 7,
and 8. The three new vertices are terminals. This graph has N=9, D=3, no
C3/C4, all three pair distances equal to 3, and tau=5. Thus N+D=12 is
less than 2tau+4=14. It has the explicit C8

    0, 6, 3, 1, 5, 8, 2, 4, 0.

This control is not an Erdős–Gyárfás counterexample; its 8-cycle is exactly
the hypothesis violation.

## 8. Equality exclusion strengthens the applications to 24, 25, and 66

The analytic equality argument in this section improves Section 6 without
enlarging the finite enumeration. The graph has the packet 086/090 strip
hypotheses, including that input and output cuts are matchings and all
intermediate vertices are cubic in the ambient core. The expanded terminal
tails have the separate boundary description given in Section 6.

### A. Common equality structure

Suppose that the following intermediate block has N=22 and D=6, or that an
entire expanded terminal tail has N=23 and D=5. In either case N+D=28.
The three incoming distance lower bounds are 8, 9, and 7, with sum 24.
The theorem therefore forces tau=12, s=24, and the three actual distances
equal to those bounds. Every minimum connecting tree T has t=13 vertices,
and its three pair paths are geodesics: their lengths sum to 2tau=24,
the same as the sum of the three actual graph distances. All triangle
inequalities are strict, so T is a tripod with the terminals as leaves.
Its three arm lengths, up to the corresponding terminal labeling, are
5, 3, and 4.

No outside vertex can meet T more than once. By Sections 1–2 a repeated
contact would join two arms within two steps of the center. The distances
along T between the two contact vertices would be three or four (distance
two is excluded by C4), so the two-edge shortcut would strictly shorten
the corresponding terminal-pair tree path. This contradicts its being
geodesic.

Thus q(T)=0. The exact boundary count from Section 5 gives

    N >= 2t+2-D_T >= 28-D = N.

Equality holds throughout. Hence D_T=D, every outside vertex is adjacent
to T, and each outside vertex has exactly one T neighbor. Since no degree
deficit lies outside T, every outside vertex has degree three in the
block or tail. The induced graph on V(B) minus V(T) is therefore simple
and 2-regular.

For N=22 this outside graph has nine vertices and, because C3/C4/C8 are
excluded, must be C9. For N=23 it has ten vertices and must be either C10
or two disjoint C5s.

### B. The following intermediate block cannot have order 22

There are three incoming and three outgoing incidences of the block.
An incoming terminal can have degree ONE inside the block if it also
has an outgoing incidence; degree two must not be assumed here.

Consider the closest vertex on each tripod arm, measured from its terminal
toward the center, that has a neighbor on the outside C9. If the terminal
has internal degree two, it itself has such a neighbor and the distance is
zero. If it has degree one, it consumes one outgoing incidence. Every
subsequent nonterminal arm vertex lacking a C9 neighbor has internal degree
two, hence consumes another outgoing incidence: it is not an incoming
terminal, and all ambient vertices are cubic.

If all three arms have a C9 attachment before the center, let r_i be these
three closest-attachment distances. The traversed vertices on the three
arms are disjoint and each consumes an outgoing incidence, so

    r_1+r_2+r_3 <= 3.

Let x_i be the respective neighbors on C9. For each terminal pair, traveling
to its arm attachment, crossing to C9, taking a shortest cycle arc, and
returning to the other terminal gives

    d(p_i,p_j) <= r_i+r_j+2+d_C9(x_i,x_j).

The three pairwise distances of three vertices on a 9-cycle sum to at most
9: either all three gaps are at most half the circumference, in which case
the sum equals 9, or the complementary route across the largest gap gives
a smaller sum. Consequently

    s <= 2(r_1+r_2+r_3)+6+9 <= 21,

contradicting s=24.

If one whole arm has no outside attachment before the center, every vertex
of that arm except the center consumes an outgoing incidence. Its length
is at least three, so it consumes all three outgoing incidences (and must
be the length-three arm). The other two terminals then have degree two
inside the block and attach directly to C9. Their distance is at most
2+diam(C9)=6, contradicting that every incoming pair distance is at least
seven. This also rules out the remaining case.

Thus N=22 is impossible. Intermediate block order is even, and Section 6
already gives N>=22. The next possible order is therefore

    N >= 24.

### C. An entire expanded terminal tail cannot have order 23

Here all three incoming terminals DO have degree exactly two: they are
core vertices incident to one chain-cut edge, whereas the two other
boundary incidences belong to distinct subdivision ports. Thus each of
the three terminal leaves has a neighbor in the outside 2-regular graph.

If that graph is C10, every terminal pair has distance at most
2+diam(C10)=7, contradicting the distances eight and nine. If it is two
C5s, two of the three terminal neighbors lie on the same C5; their
terminal distance is at most 2+diam(C5)=4, contradicting the lower bound
seven. So N=23 is impossible.

A cubic shore with five boundary incidences has odd order by the degree
sum identity. Section 6 already gives N>=23, so each entire expanded
terminal tail satisfies

    N >= 25.

### D. Improved conditional shore bound

The two entire tails and the sixteen-vertex strip partition the expanded
shore S. Therefore the strengthened conditional result is

    |S| >= 25+16+25 = 66.

These improvements use the same finite strip spectra as packet 090 and
the all-order theorem above; no enumeration beyond eight-vertex blocks
is needed. They remain conditional on the stipulated minimal-shore chain
and the eight consecutive two-vertex blocks. No claim of an unrestricted
counterexample bound or complete conjecture proof follows.
