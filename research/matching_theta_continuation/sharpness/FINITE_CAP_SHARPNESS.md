# Sharp pentagon densities survive every finite cycle-length cap

15 December 2026. Written proofs and a separate explicit finite control.
No Lean verification, external peer review, historical-priority claim, or
solution of the unrestricted Erdős–Gyárfás conjecture is asserted.

## 1. Result

Let `F(G)` be the spanning subgraph consisting of the edges of `G` that lie
on no simple five-cycle. The preceding pentagon packet proves, for finite
simple cubic graphs without C3, C4, or C8,

    |E(F(G))| >= 5|V(G)|/14,
    nu(F(G)) >= 5|V(G)|/26.

Both coefficients remain sharp even after forbidding any prescribed finite
initial set of power-of-two cycle lengths.

**Theorem.** For every integer `B>=6`, there are arbitrarily large finite
connected simple cubic graphs of each of the following two types:

1. Every cycle of length at most `B` is a five- or six-cycle inside one
   theta(2,3,3) gadget, and `|E(F(G))|=5|V(G)|/14`.
2. Every cycle of length at most `B` is a five- or six-cycle inside one
   theta(2,3,3) gadget, and `nu(F(G))=5|V(G)|/26`.

Thus, in particular, C16-freeness does not improve either coefficient.
Neither does forbidding C4,C8,...,C_(2^k) for any fixed finite `k`.
The two equality families are different graphs; simultaneous equality in
both bounds is not claimed.

The result concerns every fixed finite cap separately. It does not construct
one finite graph avoiding all dyadic cycle lengths. In particular, it is not
an Erdős–Gyárfás counterexample construction.

## 2. The gadget

Use a theta with vertices `u,v,a,b,c,d,e` and paths

    u-a-v,    u-b-c-v,    u-d-e-v.

It has seven vertices and eight edges. Its five ports are `a,b,c,d,e`, each
of internal degree two. Its two branch vertices already have degree three.
Its only simple cycles have lengths five, five, and six. Every gadget edge
belongs to at least one of its two pentagons.

Each port will receive exactly one edge outside its gadget. Distinct visits
of a simple cycle to the same gadget are permitted in the argument below;
no assumption that a cycle visits each gadget only once is made.

## 3. Edge-density equality from a high-girth 5-regular graph

Let `H` be a finite connected simple 5-regular graph of girth `g`. Replace
each vertex of `H` by a disjoint theta gadget. At each vertex choose any
bijection between its five incident macro edges and the five gadget ports.
For each edge of `H`, join the assigned ports of its endpoint gadgets.
Call the resulting graph `G`.

The graph `G` is finite, connected, simple, and cubic. No property of the
port assignments is required beyond bijectivity.

### Projection of a cycle, including repeated gadget visits

Let `C` be a simple cycle of `G` using at least one exterior edge. Contract
each gadget to its corresponding macro vertex and omit the contracted
internal segments from the recorded walk. This gives a nonempty closed
trail in `H`: distinct exterior edges of `G` correspond to distinct edges
of `H`, and a simple cycle cannot repeat any of them.

The projected trail need not be a simple cycle. Nevertheless every nonempty
closed trail in a simple graph contains a simple cycle: choose a shortest
closed subtrail between repeated vertices. Consequently, if `m` exterior
edges were used, then `m>=g`.

Between consecutive exterior edges, `C` travels inside a gadget between
distinct ports. The ports are distinct because each has only one exterior
edge; using the same port for entry and exit would repeat that edge or that
vertex. Thus every one of the `m` internal passages has length at least one.
This remains true if different passages occur in the same gadget. Therefore

    |C| >= 2m >= 2g.                              (1)

Choose `g>B/2`. Then every cycle of length at most `B` is internal to a single
gadget. If `q=|V(H)|`, the only pentagons are the two within each gadget, so
`F(G)` consists exactly of the exterior edges. Those edges form a matching:
each port belongs to exactly one of them. Hence

    |V(G)|=7q,
    |E(F(G))|=5q/2=5|V(G)|/14.

The parity required for `5q/2` is automatic in a finite 5-regular graph.

## 4. Matching equality from a high-girth (5,3)-biregular graph

Let `H` be a finite connected simple bipartite graph with parts `L,R`, every
vertex in `L` of degree five, every vertex in `R` of degree three, and girth
`g`. Write `b=|L|` and `c=|R|`, so `5b=3c`.

Replace each vertex of `L` by a disjoint theta gadget. Keep each vertex of
`R` as one ordinary vertex, called a centre. At each `L` vertex assign its
five incidences bijectively to the five gadget ports, and join those ports
to the corresponding centres. Again the assignment can be arbitrary.
The graph `G` is finite, connected, simple, and cubic.

A simple cycle using exterior edges again projects to a nonempty closed
trail in `H`; in particular its number `m` of exterior edges is at least
`g`. The bipartite trail makes `m/2` visits to the L side and `m/2` visits
to the R side, counted with multiplicity. Every L visit contributes an
internal path of at least one edge between distinct gadget ports. R visits
need no additional internal edge. Therefore

    |C| >= m+m/2 >= 3g/2.                         (2)

This proof allows repeated visits to one L gadget. Only the number of
exterior edges, their nonrepetition, and the positive cost of each passage
are used. It does not incorrectly identify the entire projected walk with
a simple macro cycle.

Choose `g>2B/3`. Then every cycle of length at most `B` is internal to one
gadget. Thus `F(G)` is exactly the disjoint union of `c` three-edge stars,
one at each centre, together with the isolated theta branch vertices.

Choose one edge from each star. These edges form a matching because the
stars have disjoint vertices. Conversely every F-edge meets a centre, so
the centre set is a vertex cover of F. The matching and vertex cover both
have size `c`, proving optimality without a matching-algorithm assumption.

Now

    |V(G)|=7b+c=26b/3,
    nu(F(G))=c=5b/3=5|V(G)|/26.

## 5. Existence of the required finite macrographs

For completeness, the needed finite-cover fact has an elementary proof.
There is no appeal here to an unproved existence assertion about cages.

**Finite-cover lemma.** Let `H0` be a finite connected simple graph containing
a cycle. For every positive integer `L`, it has a finite connected simple
cover with no cycle of length at most `L`. A cover preserves every vertex
degree and preserves a bipartition if one is present.

### 5.1. Separate every short word in a finite permutation group

Choose a spanning tree of `H0`. Give its edges the identity label. Orient
each remaining edge and assign a distinct free generator to it; reverse
orientations carry inverses. There are finitely many generators.

For each nonempty freely reduced word `w` of length `m<=L`, construct
permutations on `{0,1,...,m}` as follows. At step `j`, if the letter is `s`,
require its permutation to send `j-1` to `j`. If the letter is `s^-1`, require
the permutation of `s` to send `j` to `j-1`.

For each generator these requirements form a partial bijection. A repeated
domain or image with inconsistent requirements could only arise at two
consecutive steps with inverse letters; free reduction excludes that case.
Extend each partial bijection arbitrarily to a permutation of the whole set.
Reading the word as a right action carries 0 successively to 1,...,m, so its
permutation is not the identity.

Take the direct product of these finite permutation representations over
all nonempty reduced words of length at most `L`. Let `Q` be the subgroup
generated by the images of the free generators. It is a finite group, and
no such short nonempty reduced word evaluates to its identity.

### 5.2. Form the regular voltage cover

The vertices of the cover are `(v,q)` for `v in V(H0)` and `q in Q`. An
oriented base edge `v->w` with label `s` lifts to edges

    (v,q) -- (w,q s),  q in Q.

The inverse label makes this an undirected construction. It is simple
because `H0` is simple, and the projection is locally bijective, so degrees
and bipartition are preserved. It is connected: the spanning-tree labels
allow movement between base vertices at fixed fibre coordinate, while the
fundamental chord cycles generate every element of `Q` in the fibre.

Suppose a simple cycle of length at most `L` exists in the cover. Its base
projection is a nonempty closed walk without an immediate reversal, including
at its cyclic join. Local bijectivity gives this nonbacktracking property:
an immediate reverse base edge would reverse the same lifted edge.

Such a base walk has a nonempty freely reduced chord word. If its nonempty
chord word freely reduced to empty, its first cancellation would concern
two consecutive chord letters that are inverses. The portion of the base
walk between these consecutive chords lies entirely in the spanning tree
and starts and ends at the same vertex. If it is nonempty it has an
immediate reversal; if it is empty the inverse chords themselves immediately
reverse. The chord-free case is simply a nonempty closed tree walk and has
the same contradiction. Thus the projected nonbacktracking walk cannot
have trivial reduced chord word.

The reduced chord word has length at most `L`, so its image in `Q` is not
the identity. But closure of the lifted cycle says that its voltage is the
identity. This contradiction proves the lemma.

Apply the lemma to `H0=K5,5` for the 5-regular construction, and to `H0=K3,5`
with the size-three side assigned degree five for the biregular construction.
The required girths can be made arbitrarily large. Their orders must then
be unbounded, so the equality examples above exist at arbitrarily large
orders for each fixed cap `B`.

## 6. Consequence for the proof strategy

Any improvement of the coefficients 5/14 or 5/26 for all hypothetical
counterexamples must use more than cubicity and a fixed finite list of
excluded cycle lengths. Even adding every nonlocal cycle exclusion through
an arbitrarily chosen fixed bound leaves both coefficients sharp.

Possible additional inputs include the full unbounded dyadic exclusion,
global counterexample minimality, or simultaneous compatibility of contraction
witnesses. The theorem does not say that those stronger conditions cannot
improve the bounds. It identifies exactly why eliminating C16 alone—or any
other finite number of dyadic lengths—cannot improve their leading constants.

## 7. Explicit C16-free matching control

The accompanying standard-library checker constructs a cyclic voltage cover
of K3,5 with macro girth twelve, replaces its degree-five vertices by theta
gadgets, and verifies the resulting matching equality. It also constructs
and checks a simple C32, so this concrete graph is explicitly not an
Erdős–Gyárfás counterexample.

The control and its exact matrix, labels, graph hash, girth check, maximum
matching certificate, and C32 witness are recorded by
`verify_sharp_control.py` and `sharp_control_certificate.json`.

### 7.1. Complete construction data

Use modulus 251 and voltage matrix

    0    0    0    0    0
    0  167   52  116  230
    0  195  186   47   36.

The left macro vertices are `(i,s)` for `0<=i<3`, `s in Z/251Z`; the right
vertices are `(j,t)` for `0<=j<5`. Join `(i,s)` to
`(j,s+W_ij)`, with addition modulo 251. There are 753 left vertices of degree
five and 1,255 right vertices of degree three. Their graph is connected.

The checker searches the actual macro graph from every vertex and confirms
there are no cycles of length at most ten. Bipartiteness excludes odd cycles.
It also checks a simple length-twelve macro cycle obtained by alternating
left rows 0 and 1 and using column sequence `0,1,2,0,1,2`.
The six voltages cancel, and all twelve actual vertices are distinct.
Thus the macro girth is exactly twelve.

Replace each left vertex by the theta and assign its five columns to ports
`a,b,c,d,e` in that order. The resulting equality control has:

| Property | Checked value |
| --- | ---: |
| Macro vertices | 2,008 |
| Macro edges | 3,765 |
| Macro girth | 12 |
| Host vertices | 6,526 |
| Host edges | 9,789 |
| Theta gadgets | 753 |
| Five-cycles | 1,506 |
| Six-cycles (all within gadgets) | 753 |
| Edges lying on no pentagon | 3,765 |
| Maximum matching among those edges | 1,255 = 5*6,526/26 |
| Proved lower bound on non-gadget cycle length | 18 |
| Explicit later dyadic cycle | 32 |

The label convention is: each left vertex `i*251+s` becomes gadget vertices
`7*(i*251+s)+k`, where local labels `k=0,...,6` mean `u,v,a,b,c,d,e`.
The right centre `(j,t)` is `7*753+j*251+t`. The full edge list is preserved
in `sharp_control_graph.json`.

To lift the checked macro twelve-cycle to C32, use internal paths of lengths
`3,3,4,3,3,4` at its six gadgets. In order their port pairs are `(c,a)`,
`(a,b)`, `(b,c)`, repeated twice, and suitable paths are

    c-b-u-a,    a-v-c-b,    b-u-a-v-c.

Their total length is twenty; the twelve exterior edges give thirty-two.
The macro cycle uses distinct gadgets and centres, so the chosen paths are
simultaneously disjoint where required. The checker nevertheless verifies
every host edge and the distinctness of all thirty-two cycle vertices
directly.

The matching is certified by one edge per centre together with the set of
all centres as a vertex cover of equal size. The graph is not claimed to be
of minimum possible order. Smaller tested moduli did not yield a control
under the limited randomized voltage search; that search failure is not an
impossibility certificate and is not used in any proof.
