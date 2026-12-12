# Layouts of minimal counterexamples and the number of cubic vertices

This is a mathematical argument with a separate, optional finite refinement.
It does not prove the Erdős–Gyárfás conjecture. No claim of publication
priority or Lean verification is made.

Consider a graph $G$ minimal in lexicographic order of (number of vertices,
number of edges) among finite nonempty simple graphs of minimum degree
at least three with no simple cycle of length a power of two. Use $n$ for
its order, $H$ for the vertices of degree at least four, $h=|H|$, and
$L$ for the remaining vertices. Put $\ell=|L|$ and $f=n-3h$.
In the formulas below, cutwidth is the least possible maximum number of
edges crossing a prefix of a linear order.

**Layout theorem.** The cutwidth of such a graph satisfies
$$
   \operatorname{cw}(G)\le 4f+1.
$$
There is also a linear order with at most $4f+1$ vertices in any prefix
having neighbors outside that prefix. In particular, if every vertex set
of size $\lfloor n/2\rfloor$ has at least $\alpha n$ edges leaving it,
then
$$
    h\le \frac{n}{3}-\frac{\alpha n-1}{12}.
$$
For example, for $n\ge 2/\alpha$ and fixed $\alpha>0$ this gives
$h\le (1/3-\alpha/24)n$. Thus the constant-factor strengthening asked for
in §6 of [Ducoffe and Dumitru](https://arxiv.org/abs/2609.28594v1)
holds under this expansion assumption. The argument also gives a
restriction without assuming expansion. If $h/n\to 1/3$ in a family
subject to the same structural conditions, it must admit layouts of
sublinear cutwidth. A small balanced separator need not suffice on its own
to find any dyadic cycle.

### Relation to earlier work

[Chengyi Fang, *Power-of-two cycles in Petersen covers and sparse
graphs*, v2](https://zenodo.org/records/25118064), sections “Cubic
components of a minimal counterexample” and “Pathwidth near the cubic
density threshold”, already proves the component and girth restrictions
below, disjointness and a stronger count of the forced triangles, the
cut estimate $l_1$ for the auxiliary graph $M$, and
$\operatorname{pw}(G)\le4f+3$. [Andrew Bisch](https://ajbisch.github.io/papers/erdos-gyarfas.html)
already identifies the common degree-four neighbor. We give the short
arguments for context. The layout refinement here controls edges crossing
cuts of the **whole graph**, including edges at the vertices temporarily
removed, and gives $\operatorname{pw}(G)\le4f+1$. The finite inequalities
below additionally use independently checked certificates.

## Basic reductions

We recall the minimality and doubling arguments of
[Carr](https://arxiv.org/abs/2605.22844v1) and Ducoffe–Dumitru
(§3, in particular Lemma 3.5). No proper nonempty subgraph can have
minimum degree three or more, since deleting edges and vertices creates
no cycles. Thus $H$ is independent by edge deletion, and every vertex
has a neighbor in $L$ by vertex deletion. Write $L_i$ for vertices of
$L$ with exactly $i$ neighbors in $H$, and $l_i=|L_i|$.
Only $i=0,1,2$ occur.

Construct $M$ on $H$ with an edge for each vertex of $L_2$, joining
its two high-degree neighbors. There are no parallel edges because these
would give a simple 4-cycle. Every simple cycle in $M$ expands to one
of twice the length in $G$ by interleaving its edges' distinct witnesses
in $L_2$ with its distinct vertices in $H$. Thus $M$ has no dyadic
cycle. Since $h<n$, every nonempty subgraph of $M$ has a vertex of
degree at most two. Otherwise there would be a smaller counterexample.

Put $\varepsilon=\sum_{x\in H}(d_G(x)-4)$ and $D=2h-|E(M)|$.
Counting the edges from $H$ to $L$ gives
$$
 4h+\varepsilon=l_1+2l_2,\qquad
 D=f-l_0-\varepsilon,\qquad
 l_1=2D+\varepsilon=2f-2l_0-\varepsilon.
$$
In particular $D\ge0$ by 2-degeneracy.

## A restriction from deleting a whole component

For $H\ne\varnothing$, deleting any connected component $Q$ of
$G[L]$ leaves a nonempty proper subgraph. A vertex of degree at most two
there must be in $H$, since no vertex of $L\setminus Q$ lost a neighbor.
Hence some $z\in H$ has at least $d_G(z)-2\ge2$ neighbors in $Q$.
In particular, a component consisting of a single edge $xy$ must be a
triangle with a common degree-four center $z$. This center is unique
by the absence of 4-cycles. No two such pairs have the same center.
Indeed, the other high-degree neighbors of the four low-degree vertices
would be pairwise distinct by the same 4-cycle prohibition. Deleting the
center and both pairs then leaves a nonempty graph of minimum degree at
least three, a contradiction.

**Girth consequence.** Joining two of the neighbors of $z$ by a simple
path in $Q$ yields a cycle of length at most $|Q|+1$, so every
component has order at least $g-1$, where $g$ is the girth. If $c$
is the number of components, then
$$
 4h\le3\ell-2|E(G[L])|\le \ell+2c
       \le (1+2/(g-1))\ell,\qquad
 h\le \frac{g+1}{5g-3}\,n.
$$
This also holds trivially when $h=0$. This part uses only deletions, so
it applies to a lexicographically minimal counterexample within any
subgraph-closed class. In a triangle-free class $g\ge5$ gives
$h\le3n/11$, while in the bipartite class $g\ge6$ gives
$h\le7n/27$. For a general minimal counterexample with $p$ isolated
edge components of $G[L]$, using $c\le p+(\ell-2p)/3$ instead gives
$17h\le5n+2p$. Thus near $h=n/3$ almost all high vertices are
centers of the forced pairs.

Fang also supplies the cycle-length interval for contracting those
triangles. In the present notation a simple $k$-cycle in $M$ using
both arms at $s$ paired centers and just one arm at $t$ others gives
all lengths $[2k-s,2k+t]$ in $G$. The ordinary length-two expansion
is simple. At a double use the middle high vertex can be skipped via
the edge joining its two low neighbors. A single use can detour through
the unused mate, which is absent from the ordinary expansion. Disjointness
of the triangles makes all choices independent. This test alone leaves
cycles whose entire interval avoids powers of two.

## Proof of the layout theorem

Order $M$ by repeatedly deleting a vertex of degree at most two, placing
earlier deletions first. Write $b(v)$ for the number of neighbors later
in the order. For a suffix $S$ the number of crossing edges equals
$$
 \sum_{v\in S}\big(d_M(v)-2b(v)\big)
 \le \varepsilon + 2D - \sum_{v\in S}|N_G(v)\cap L_1|
 =l_1-\sum_{v\in S}|N_G(v)\cap L_1|.
$$
Indeed the internal edges of $S$ count twice in both terms, and the
nonnegative quantities $2-b(v)$ sum to $D$.

Temporarily set aside $R=L_0\cup L_1$ and write $r=|R|$. The graph
$G-R$ is obtained from $M$ by inserting a vertex into each edge,
and adding exactly the edges between paired vertices of $L_2$. Such
vertices have just one neighbor in $L$, so an edge between them is an
isolated edge component of $G[L]$. Place each inserted vertex between
its two endpoints. For a paired vertex use the position immediately next
to its center on the side of its other endpoint. Place both vertices in
the same immediate neighborhood of the center, with no unrelated vertex
between either one and the center. This is possible since centers are
distinct. Unpaired insertions can use gaps between these groups.

Each cut now corresponds to a cut of $M$ by ignoring the inserted
vertices. Each subdivided edge contributes exactly its old crossing
indicator, because the insertion lies between its endpoints. At most one
additional paired edge crosses, since the groups are disjoint. Hence the
cutwidth so far is at most $l_1+1$, with the suffix saving above
still available. Placing all of $R$ first immediately yields the
vertex bound. At most $r$ vertices of $R$ and $l_1+1$ others can
be exposed, and $r+l_1\le4f$.

We can also bound the crossing **edges** in $G$. The following
insertion argument keeps the original triangles grouped and uses the
suffix saving for ties. Select one root in each component of $G[R]$.
First insert all nonroots in decreasing distance from their respective
roots in $G[R]$. Each such vertex has at least one neighbor still missing,
so at most two neighbors have already been placed. If there are two,
put it between them. Otherwise put it anywhere. These insertions may
all use gaps **outside** the triangle groups. Indeed no vertex in $R$
can be adjacent to a paired vertex of $L_2$, so the already-placed
neighbors cannot be in the same triangle group. For any cut in the final
order at most one edge to earlier-placed neighbors crosses per nonroot.
Here "earlier-placed" refers to the construction, independent of position
in the final order.

The roots are independent and each has three neighbors already placed.
For every root, find the middle of its three neighbors in the order.
Insert all roots with the same middle neighbor $v$ together immediately
before $v$. A root has at most one incident edge crossing any cut, except
possibly a cut separating it from its middle neighbor, in which case at
most two of its edges cross. At any cut all exceptional roots have the
same middle neighbor $v$, by construction. We bound the extra cost over
the allowance of one edge per vertex of $R$.

* If $v\in H$, it is still in the suffix $S$ at this cut. Its neighbors
  in $R$ belong to $L_1$. Thus the extra cost is at most
  $|N_G(v)\cap L_1|$, already saved in the suffix estimate.
* If $v\notin H$, at most one root can have chosen it. In $L_2$ it has
  at most one neighbor in $R$, and in $R$ all its neighboring roots
  would be in its own component. Moreover this cut is outside any
  triangle group, since $v$ is an unpaired insertion or a nonroot of
  $R$. No paired edge crosses it, which leaves the unit allowance for
  that edge available.

Counting edges to earlier-placed neighbors charges all edges incident
to $R$ exactly once. The number of crossing edges of $G$ is therefore at
most $l_1+r+1\le4f+1$ at every cut. Taking a prefix of size
$\lfloor n/2\rfloor$ proves the expansion corollary. For the pathwidth
bound one may use the bags consisting of each proper prefix's exposed
vertices together with the next vertex. Each edge is covered when the
later endpoint enters, and each vertex belongs to consecutive bags from
its own entry through the entry of its last later neighbor, if any.

## Optional finite refinement and certificate design

For a graph $J$, define
$$
 b(J)=2|V(J)|-|E(J)|+\sum_{x\in V(J)}\max(0,d_J(x)-4).
$$
Let $D(J)=2|V(J)|-|E(J)|$. The identities above give $b(M)\le f$.
Also $\ell=2h+f$ and the degree sum $3\ell+4h+\varepsilon$ is
even, so $\varepsilon$ and $f$ have the same parity. For odd $s$, if
$f\le s$ then $D(M)\le s-1$. Indeed at equality $f=s$ we have
$\varepsilon\ge1$. Read the deletion order in reverse
to obtain $M$ from the empty graph by adding one vertex at a time, each
with zero, one, or two neighbors among the old vertices. On each such
step both $b$ and $D$ are nondecreasing. Every partial graph has no simple 4-, 8- or
16-cycle. Hence for testing $f\le s$ it suffices to cover **all** such
sequences of insertions with $b\le s$ and $D\le s-(s\bmod 2)$,
excluding these three cycle lengths. Ignoring possible larger dyadic cycles is safe for this
exclusion direction. No unproved restriction on the orders of graphs is
needed if some level is empty.

The certificate records one representative per retained class and
the complete transition data, a level at a time. For each old graph,
in order, try every subset of the old vertices of size 0, 1 or 2 in
increasing size and lexicographic order as the neighbor set of the
new vertex. The verifier discards over-budget proposals itself. For each
other proposal it must receive either an explicit simple forbidden cycle
or a permutation of the new vertex set carrying the resulting edge set
exactly onto one of the next level's listed graphs. An isomorphism of
old graphs transports every possible neighbor set, so induction from the
unique graph of order zero proves coverage even if the stored list has
duplicates. The checker does not depend on the generator's choice of
canonical labels, isomorphism heuristics, or path searches. Each finished
level is a checkpoint. The final empty level and exact end-of-stream
are mandatory for acceptance.

### Verified refinement for budget 9

For $s=9$ there are 38,399 transitions to retained representatives,
141,982 forbidden 4-cycles, and 141,677 forbidden 8-cycles. No
16-cycle rejection was needed. Level 16 is empty. On levels 11 to 15
the smallest values of $D$ are respectively $7,7,7,8,8$. Consequently
a minimal counterexample satisfies
$$
 h\ge11\implies f\ge8,\qquad h\ge16\implies f\ge10.
$$
For the first implication, if $f\le7$ then $D(M)\le6$ by the same
parity argument with $s=7$, but the larger-budget certificate already
rules out such a representative. Both implications use the finite
certificate and no published finite-order bound.

### Recovering the low vertices on levels 14 and 15

Here is an additional test that uses the edges missing from the
double-step graph. At both levels every retained representative has
$D=8$. If $f\le9$, the identity $D=f-l_0-\varepsilon$ and parity force
$l_0=0$ and $\varepsilon\in\{0,1\}$. Thus assign all high vertices
degree four, or raise one of them to five, discarding assignments below
any degree of $M$. For each surviving assignment the multiset of
high-neighbor sets of low vertices is now determined. There is one
two-element set per edge of $M$, and $d_G(x)-d_M(x)$ copies of $\{x\}$
for each high vertex $x$. Copies stand for distinct low vertices.

Suppose two distinct low vertices $u,v$ have a common low neighbor $w$.
Put $A=N_G(u)\cap H$ and $B=N_G(v)\cap H$. Then $A,B$ must be disjoint
or there is a 4-cycle. Moreover, there cannot be a simple path of
length 2 or 6 in $M$ from $A$ to $B$ avoiding the edges $A,B$ themselves
(when of size two). Otherwise expanding the path and adjoining the
four-edge path through $u,w,v$ gives a simple cycle of length 8 or 16.
The low interiors are disjoint by the two exclusions and by $w\in L_1$.
Mark a pair forbidden if the sets intersect or if an explicit path
certificate supplies this obstruction. Treat all other pairs as possible.

For each low vertex $u$ let $k_u$ be its number of possible partners.
There are exactly $l_1$ two-edge paths in $G[L]$ up to reversal,
one centered at each vertex of $L_1$, since $L_0$ is empty. Their endpoint
pairs are distinct by the absence of 4-cycles. Each vertex can participate
as endpoint at most $d_{G[L]}(u)$ times since every neighbor has low
degree at most two within this subgraph. Therefore
$$
   2l_1\le \sum_{u\in L}\min(k_u,3-|N_G(u)\cap H|).
$$
There is a second requirement. If a vertex of $L_1$ with sole high
neighbor $c$ has $k_u=0$, then neither of its low neighbors can lie in
$L_1$, as such a neighbor would lead to a two-edge path starting at
$u$. Thus $u$ centers an isolated three-vertex path in $G[L]$.
Its endpoints must correspond to a possible pair of disjoint edges
of $M$. By the component deletion argument at least one of these edges
must contain $c$, since a repeated high neighbor cannot occur across the
two endpoints. All copies with this sole high neighbor have the same
zero count and must have distinct such pairs.

The extra certificate contains, for each level-14 and level-15 graph,
a list of simple paths that forbid pairs of types. The checker tests
each path, constructs the possible pairs, then checks the two necessary
conditions above over every high-degree assignment. Unlisted paths
are never used to reject a graph.

There were 359 representatives at order 14, with 164,316 certified
paths, and 58 at order 15, with 32,362 paths. At order 14 the capacity
inequality failed in 1,198 degree assignments, and the isolated path
test excluded the remaining 477. At order 15 the capacity inequality
failed for all 268 assignments. Combining these exclusions with the
empty level proves
$$
    h\ge14\implies n-3h\ge10.
$$

**With published input.** Ducoffe–Dumitru, Theorem 5.1(1), report
computational exclusion through 40 vertices for general graphs of
minimum degree at least three. Using that result, $h\le10$ implies
$f\ge41-30=11$, so every minimal counterexample has $f\ge8$.
If $n\ge49$ then either $h\ge14$ or $f\ge49-39=10$, so in this
range $f\ge10$ without the published input. The present computation
does not exhaust all low-vertex attachments on levels 11 through 13.
In particular it leaves open the near-equality cases $h=11,12,13$,
$f=8,9$ at orders $41,42,44,45,47,48$. A next test could combine
the two-edge constraints with disjoint forbidden paths for **two**
chosen low edges. A pair of admissible low edges selected separately
can still jointly create a forbidden cycle. Failure of a capacity
exclusion gives no example.

### Replay and regeneration

From this directory run the following using Python 3 and its standard
library. The first command verifies the included artifacts. The other
commands regenerate them in a separate directory, resuming the first
phase from completed levels if present.

~~~~sh
python3 verify.py
python3 generate.py 9 /tmp/erdos-layout
python3 generate_pairs.py /tmp/erdos-layout
~~~~

Each level file is gzip-compressed JSON with four entries, the budget,
order, representative adjacency lists and transition rows. Row
$[-1,v_0,\ldots,v_{k-1}]$ certifies a simple cycle with the implicit
closing edge. A nonnegative first entry is the target index followed
by a vertex permutation. Each pair file has one list per graph of
triples giving the two types (ordered lists of high neighbors) and a
path between them in $M$. The generator uses simple paths with given
first and last oriented edges to find these witnesses. The verifier
checks vertices and edges directly. A failed generation, interrupted
level or failed verification proves no exclusion. The result is a
computer-assisted proof under ordinary correctness of the checker and
runtime. No Lean or external group classification is used.
