# What a fixed cycle cap cannot prove

15 December 2026. Independent adversarial review of the proposed global
extension of the twelve-vertex classification.

The principal result here is an obstruction to one proof strategy, not an
Erdős–Gyárfás counterexample. For every fixed cycle cap, the current local
block hypotheses admit arbitrarily large blocks whose six terminals are
all farther apart than that cap. In the truncated transfer calculation,
these blocks erase the incoming frontier profile. Increasing a fixed cap
cannot remove this obstruction.

The last section also records an independent successful audit of the new
geodesic-contact inequalities in `LARGE_CORES.md`. Those inequalities are
useful, but they do not give an upper bound on the order of an arbitrary
block.

## 1. A finite-cap escape theorem

Fix an integer C >= 8. There are arbitrarily large finite connected simple
graphs B with all of the following properties:

1. Every vertex has degree two or three, with exactly six vertices of
   degree two. Consequently `3|V(B)| - 2|E(B)| = 6`.
2. For every A contained in V(B) with |A| >= 3,

       3|A| - 2|E(B[A])| >= 5.

3. B has no cycle of any length at most C.
4. Every two distinct degree-two vertices of B have distance greater than C.
5. B is 2-connected.

The six degree-two vertices may be partitioned into any two triples of
ports. Thus these graphs meet the local deficit, matching-interface,
small-cycle, and cut-inequality hypotheses used to classify intermediate
blocks. This does not assert that they extend to a complete primitive
four-shore avoiding every power-of-two cycle.

### 1.1. The only external existence input

For every integer g >= 5 there are infinitely many finite cubic graphs of
girth g that are cyclically 5-edge-connected. This follows directly from
Theorem 5.3 of Karabáš, Máčajová, Nedela, and Škoviera [1]. Girth at least
five makes these graphs simple. Cyclical 5-edge-connectivity means that
deleting at most four edges cannot leave two components containing cycles.

Choose one such graph G with

    g > 8C + 10.

Let L = 4C + 5. A nonbacktracking walk of length L in G is a simple path,
since a repetition would produce a cycle shorter than g. Write it as

    v_0, v_1, ..., v_(4C+5).

Every subpath is geodesic: if a subpath of length l <= L had a shorter
alternative, their union would contain a cycle of length less than 2l,
and hence less than g.

Delete the matching

    M = {v_0 v_1, v_(2C+2) v_(2C+3), v_(4C+4) v_(4C+5)}

and set B = G - M. Its six ports are the endpoints of these edges.

### 1.2. Connectivity and terminal distances

Every vertex of B still has degree at least two. If B were disconnected,
each of its components would contain a cycle. The three deleted edges
would then be a cycle-separating set in G, contradicting cyclical
5-edge-connectivity. Thus B is connected.

Endpoints belonging to different edges of M were separated by at least
2C+1 along the chosen geodesic in G. Deleting edges cannot decrease their
distance. For the endpoints of the same deleted edge, any path in B,
together with that edge, forms a cycle in G, so their B-distance is at
least g-1. All six ports are therefore mutually farther apart than C.

Every cycle of B is a cycle of G, so B has no cycle of length at most C.

In fact, B has no bridge. If a bridge separated B into two components,
each component would contain a cycle: a tree component would need at
least two leaves, but only the one endpoint of the deleted bridge could
have degree below two inside that component. The corresponding cut in G
would have at most four edges, again a contradiction. Finally, a connected
bridgeless subcubic graph has no cut vertex. Indeed, each component left
after deleting a cut vertex would need at least two incident edges to
that vertex; two such components would require degree at least four.
Hence B is 2-connected.

### 1.3. The full local cut inequality

For A contained in V(B), direct degree counting gives

    3|A| - 2|E(B[A])| = |delta_G(A)| + 2|M intersect E(G[A])|.       (1)

For A = V(B), the right side is six. Suppose A is proper and |A| >= 3.
If |delta_G(A)| >= 5, (1) proves the required inequality.

Otherwise cyclical 5-edge-connectivity implies that at least one of
G[A] and G[V(G)\A] is a forest. A forest on a vertices with c components
has, in a cubic ambient graph,

    |delta_G(A)| = 3a - 2(a-c) = a + 2c.

For a >= 3 this is at least five. Therefore G[A] is not the forest,
and the complement is a forest on at most two vertices.

If the complement is one vertex, its cut has size three and at most one
edge of the matching M meets it. At least two edges of M lie inside A,
so (1) is at least seven. If the complement consists of two vertices,
the cut-size assumption forces them to be adjacent, with cut size four.
At most two edges of M meet the complement, so at least one lies inside
A and (1) is at least six. This proves the cut inequality for every A.

For fixed g, the existence theorem supplies infinitely many isomorphism
types, hence unbounded orders. The construction applies to every one of
them. This proves the stated arbitrary-size version.

## 2. The exact implication for finite transfer profiles

Let a transfer calculation retain path and cycle lengths only up to C.
Partition the six ports of B above into three incoming and three outgoing
ports, and attach a preceding graph across the three incoming edges.
Assume that preceding graph contains no prohibited cycle of length at
most C.

No new cycle of length at most C can be created. A cycle crossing the
three-edge interface uses exactly two of its edges. Its portion inside B
is a path between distinct incoming ports and already has length greater
than C. A cycle contained in B is also longer than C.

Likewise there is no outgoing-port pair path of length at most C. Such a
path either stays in B, or crosses into and out of the preceding graph.
In the latter case its segment from an outgoing port to the first
incoming port is already longer than C. The ports are all distinct.

Consequently, in the notation of the existing transfer code, the local
truncated signature is

    D = E = F = 0.

Here D records local incoming-pair paths, E records direct outgoing-pair
paths, and F records the extensions through a virtual incoming-pair edge.
The statement is unaffected by conventions that include the two pending
crossing edges in a recorded length. All these added lengths are positive.

This block accepts every realizable incoming state that is valid at cap C
and sends it to the empty retained frontier profile. In particular, an
acyclic finite transfer graph built only from blocks of order at most
twelve cannot be extrapolated to the unrestricted block universe. The
unrestricted finite-cap universe includes this reset behavior.

This is stronger than the observation that an enumeration might have
missed some large shapes. It is an analytic family of shapes that must
exist at every fixed cap.

## 3. Consequences for the proposed global reductions

### 3.1. Bounded exclusions cannot force a nontrivial four-shore

The original graph G in the construction has no edge cut of size at most
four for which both shores contain at least three vertices.

To see this, a forest shore on at least three vertices has boundary at
least five by the forest calculation above. If both shores contain a
cycle, cyclic 5-edge-connectivity also gives boundary at least five.

Thus, for every C, there are finite cubic graphs that avoid every cycle
of length at most C and admit no nontrivial three- or four-edge cut.
Any claim that derives a nontrivial four-shore using only a fixed finite
list of excluded cycle lengths is false. A valid reduction of an actual
Erdős–Gyárfás counterexample to a primitive four-shore would have to use
an additional hypothesis not enjoyed by these graphs, for example the
simultaneous exclusion of powers at all relevant scales.

### 3.2. Inclusion minimality does not supply such a cut

Every finite connected cubic graph is already inclusion-minimal among
its nonempty subgraphs of minimum degree at least three. If one vertex is
retained in such a subgraph, all three of its incident edges and neighbors
must be retained; connectivity propagates this requirement to the entire
graph.

Therefore the instruction "take an inclusion-minimal subgraph of minimum
degree three" adds no extra structure in the cubic case. In particular it
cannot by itself force a nontrivial cut. This does not address the stronger
condition of being globally minimum-order among genuine counterexamples
to the full conjecture.

### 3.3. The terminal span is unbounded

For any chosen port triple in B, every pair distance exceeds C. A minimum
connecting tree with tau edges has the sum of its three tree-path lengths
equal to 2tau. Each such length is at least the corresponding graph
distance, so

    tau >= ceil(3(C+1)/2).

The kernel comparison `tau <= sigma + 6` from
`../twelve_blocks/FAMILY_APPLICATIONS.md` therefore gives

    sigma >= ceil(3(C+1)/2) - 6.

Here sigma is the minimum number of kernel edges in a connected subgraph
reaching at least one endpoint of each of the three terminal support
edges. Consequently there can be no uniform upper bound on sigma derived
only from deficit six, the local cut criterion, and exclusions through a
fixed cap. The known exclusions `sigma >= 7`, or `sigma >= 12` under the
additional bipartite same-part hypothesis, are compatible with this
unbounded escape.

## 4. The escape also exists in the bipartite setting

The existence input in Section 1 can be replaced by a constructive finite
group argument, together with a second established connectivity theorem.
This supplies bipartite examples as well.

Fix R >= 1. Let W_R consist of the empty word and all words of length at
most R in three letters a,b,c with no repeated consecutive letter. For
each letter i define a permutation s_i of W_R:

- if the word ends in i, delete that last letter;
- if it does not end in i and has length less than R, append i;
- otherwise fix the word.

Each s_i is an involution. Let Gamma be the finite permutation group they
generate. The three generators are distinct and nonidentity, as witnessed
by their action on the empty word. The undirected Cayley graph

    Cay(Gamma, {s_a,s_b,s_c})

is therefore a finite connected simple cubic vertex-transitive graph.

A nonempty reduced word of length at most R in the three generators moves
the empty word to the corresponding nonempty word, with order reversed
if the opposite convention for permutation composition is used. Hence no
such word represents the identity. A simple cycle of length at most R
would give a reduced identity word of that length. The Cayley graph thus
has girth greater than R.

For each i, exactly `2^R - 1` pairs are exchanged by s_i, an odd number.
Thus all three generators are odd permutations. Permutation sign gives a
bipartition of the Cayley graph.

Theorem 17 of Nedela and Škoviera [2] says that the cyclic connectivity of
a connected cubic vertex-transitive graph equals its girth. Taking
R > 8C+10 therefore supplies a bipartite graph G with all the properties
needed in Section 1. The resulting B is bipartite; put one endpoint of
each deleted edge in the incoming triple and the other endpoint in the
outgoing triple, choosing each triple from a single bipartition class.

This also shows why a same-part parity condition alone cannot repair a
fixed-cap argument. The construction is an existence proof; it is not a
claim that the enormous Cayley graph for cap sixteen was materialized.
The companion script checks the finite-word action and parity formula at
small R without enumerating the whole permutation group.

## 5. Quantifiers and the remaining logical obligation

What has been proved is

    for every fixed C, there exists B_C passing the local tests through C.

It has not been proved that

    there exists one finite B passing the tests at every C.

The graphs constructed here may, and would if the conjecture is true,
contain power-of-two cycles above the chosen cap. Their existence is
therefore consistent with the full conjecture. An infinite limiting graph
does not settle a conjecture about finite graphs either; the infinite
cubic tree already has no cycles.

A complete continuation needs a genuinely size-dependent or all-scale
statement: for example, a usable interval of terminal-path lengths whose
extent grows with the block, or a reduction that preserves the exclusion
of every power of two. Repeating a fixed-cap enumeration does not supply
that statement.

## 6. Independent audit of the new geodesic-contact estimate

The large-core investigation proposes the following valid improvement.
Let B be connected, simple, subcubic, and contain no C3, C4, or C8. Let p,q
have degree at most two, let `d = distance_B(p,q)`, let `N = |V(B)|`, and
let `D = 3N - 2|E(B)|`. Then

    9N + 11D >= 20d + 42.

Here is the independently checked local step. On a geodesic p-q path P,
every outside vertex has at most one neighbor in P, by geodesy and the
C3/C4 exclusions. Every P vertex has at most one outside neighbor by its
degree bound, including the two endpoints. Thus the attachments of the
outside neighbor set X form a matching.

Suppose four distinct vertices x0,x1,x2,x3 form a path in B[X]. Write ai
for the integer position of the P-neighbor of xi. The ai are distinct.
Consecutive gaps have absolute value two or three. For every i<j,

    |ai-aj| <= j-i+2,
    |ai-aj| + j-i+2 != 8.

The first condition is geodesy; the second excludes the cycle formed by
one outside segment and one P segment. Enumerating the 4^3 signed choices
of consecutive gaps leaves exactly two configurations up to translation
and reflection:

| Contact positions | An explicit eight-cycle |
| --- | --- |
| (0,3,1,4) | P4, P3, x1, x0, P0, P1, x2, x3, P4 |
| (0,2,-1,1) | P(-1), P0, x0, x1, P2, P1, x3, x2, P(-1) |

These contradictions show that every component of B[X] is a path on at
most three vertices. A possible cycle component would either be C3/C4 or
contain a four-vertex path, so it is excluded as well.

For completeness, let `t=|P|=d+1`, `x=|X|`, let c be the number of X
components, and put `Y=V(B)\(P union X)`, `y=|Y|`. Write D_P,D_X,D_Y for
the deficit sums on these three sets. Counting gives

    x = t + 2 - D_P,
    c >= x/3,
    e(X,Y) = 2c - D_X,
    3y - D_Y >= e(X,Y).

Consequently

    9N + 11D >= 20d + 42 + 8D_X + 14D_Y >= 20d + 42.

### 6.1. A stronger second-layer estimate also passes review

The large-core investigation then strengthened the estimate to

    3N + 4D >= 7d + 15.

The extra local claim is that if a vertex of Y meets an endpoint of a
three-vertex component of X, it has at most two neighbors in X. The
three-vertex component has contact positions (0,3,1), up to reversing its
order and reflecting the P positions. A Y vertex meeting either endpoint
cannot meet either of the other two vertices in that component: this
would create C3 or C4.

If that Y vertex had three X neighbors, write a,b for the two additional
contact positions. Its three X contacts must have span at most three:
a span above four violates geodesy, and a span of four produces C8.
The possible a,b pairs are therefore exactly the following seven.

| Contact of the chosen endpoint | Other two contacts | Obstruction |
| --- | --- | --- |
| 0 | (-3,-2) | A length-five shortcut from P(-3) to P3 |
| 0 | (-3,-1) | C8; also a geodesic shortcut |
| 0 | (-2,-1) | C8 |
| 0 | (-1,2) | C8 |
| 1 | (-2,-1) | C8 |
| 1 | (-1,2) | C8 |
| 1 | (2,4) | C8 |

The companion audit script enumerates these cases independently and
records an explicit C8 or shortcut witness for each. Thus the local claim
holds.

Let p be the number of three-vertex X components, and let H count edges
from their endpoints to Y. Then `H >= 2p-D_X`. At a Y vertex incident with
h of these edges, the established claim gives `degree_X <= 2` and hence
`3-degree_X >= h/2`. At other Y vertices the same inequality with h=0 is
automatic. Summing,

    3y >= e(X,Y) + H/2 >= 2c+p-(3/2)D_X >= x-(3/2)D_X.

The last inequality uses `2c+p = x + (number of one-vertex X components)`.
Substituting `x=t+2-D_P` gives the slightly stronger expression

    3N + 4D >= 7d + 15 + (5/2)D_X + 4D_Y.

The exhaustive local checks and their cycle witnesses are recorded by
`adversarial_checks.py` and `adversarial_checks.json`. This is a separate
audit of the local steps and the algebra, not a formalization in Lean.

The improvement is consistent with Section 1: it forces a block with
distant terminals to be large. It supplies no order-independent ceiling
on the terminal distance or the block size.

### 6.2. A three-length terminal-path gap gives a stronger bound

The additional hypothesis that B has no simple p-q path of any of the
lengths d+1, d+2, d+3 gives

    N + 2D >= 3d + 7.

This implication also passed independent review. An edge in X joins
contacts at distance at most three. Contact distance one makes C4;
distance two gives a simple p-q detour of length d+1. Thus only distance
three is possible. An X vertex with two X neighbors would then have their
contact positions three steps on opposite sides of its own contact,
giving an outside length-four path between P positions six apart. This
violates geodesy. Hence X consists of isolated vertices and isolated edges,
so `2c >= x`.

If a Y vertex met two X vertices, their contact distance would be at most
four. Distance four makes C8; distances one, two, or three give simple
p-q paths of lengths d+3, d+2, or d+1. Each alternative replaces one
segment of P by a path whose internal vertices are outside P, so it is
indeed simple. Thus every Y vertex meets at most one X vertex. It follows
that

    y >= e(X,Y) = 2c-D_X >= x-D_X,
    N >= t+2x-D_X = 3t+4-2D_P-D_X,
    N+2D >= 3d+7+D_X+2D_Y >= 3d+7.

For an intermediate block D=6 this gives `N >= 3d-5`. At a strong B12-10
interface, writing q for a power of two, either distance `d=q-13` or
`d=q-9` is followed by three forbidden lengths from the offset set
`{5,6,7,8,10,11,12}`. If such a d is itself admissible after the other
dyadic restrictions are imposed, the gap bound applies. This is a
conditional bound at arbitrary scales, not a statement that all pairs
have such a gap or distance.

### 6.3. A five-length terminal-path gap controls the next layer

If B has no simple p-q path of any of the lengths d+1 through d+5, then

    2N + 5D >= 7d + 17.

This extension also passed independent review. For this paragraph refine
the notation: X is the outside neighbor set of P as before; Y consists
of vertices outside P and X that have a neighbor in X; and Z is the rest
of V(B). The three-length gap argument proves that X consists of isolated
vertices and edges, and that every vertex of Y has exactly one X neighbor,
called its parent. Thus `y=e(X,Y)=2c-D_X >= x-D_X`.

A Y-Y edge cannot join vertices with the same parent, as that makes C3.
With distinct parents it gives a simple length-five connector between
their P contacts. Geodesy and the path-gap hypothesis force the contact
distance to be exactly five. If a Y vertex had two Y neighbors, their
contacts would be five steps on either side of its own contact, or at
the same contact position. Opposite sides produce a length-six connector
across P-distance ten. Equal contact positions mean a shared X parent,
which produces C4. Therefore the graph induced by Y has maximum degree
at most one.

If a Z vertex meets two Y vertices with the same X parent, there is C4.
Otherwise those two attachments give a simple length-six connector
between distinct P contacts. The gap hypothesis forces their distance
to be exactly six. A Z vertex cannot have three Y neighbors, since three
distinct integers cannot be pairwise distance six. Consequently

    e(Y,Z) >= y-D_Y,
    e(Y,Z) <= 2z.

Combining these facts with `x=t+2-D_P` gives

    2N >= 2t+2x+3y-D_Y
       >= 2t+5x-3D_X-D_Y
        = 7t+10-5D_P-3D_X-D_Y,

and hence the more precise estimate

    2N+5D >= 7d+17+2D_X+4D_Y+5D_Z.

The local audit script checks the three possible placements of the two
Y-neighbor contacts, their C4/shortcut witnesses, and the impossibility
of three distinct Z-parent contacts at pairwise distance six. The proof
also explicitly separates shared-parent cases before using the detours,
ensuring that each detour invoked is a simple path.

### 6.4. Cubic diameter corollary

For a connected cubic C3/C4/C8-free graph G of order n,

    7 diameter(G) <= 3n+1.

For a pair at distance d>1, preserve a geodesic P and delete one incident
edge outside P at each endpoint. These are distinct edges. Let H be the
component containing P after deletion. The total deficit across all
components is four, so `D_H <= 4`, and `|V(H)| <= n`. The path remains a
geodesic because deleting edges cannot decrease distance. Its endpoints
now have degree at most two, and the cycle exclusions persist. Therefore

    7d+15 <= 3|V(H)|+4D_H <= 3n+16.

The case d=1 is immediate for n>=4. Taking a diametral pair proves the
corollary. No connectedness assumption is needed after the deletion beyond
selecting the component that contains P.

## Sources

1. Ján Karabáš, Edita Máčajová, Roman Nedela, and Martin Škoviera,
   *Girth, oddness, and colouring defect of snarks*, arXiv:2106.12205v3,
   Theorem 5.3. Primary text checked 15 December 2026:
   <https://arxiv.org/html/2106.12205v3>.
2. Roman Nedela and Martin Škoviera, *Atoms of cyclic connectivity in
   cubic graphs*, Mathematica Slovaca 45 (1995), no. 5, 481–499,
   Theorem 17 (printed page 498). Primary text checked 15 December 2026:
   <https://dml.cz/bitstream/handle/10338.dmlcz/132921/MathSlov_45-1995-5_3.pdf>.

The block construction, finite-transfer consequence, minimality
observation, and finite-word construction above are the arguments of this
research note. The cited sources supply the two explicitly identified
existence/connectivity inputs.
