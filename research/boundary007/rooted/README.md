# A three-vertex-connected graph with one prescribed edge

The argument gives a sufficient stronger route to the full conjecture,
and structural consequences for any hypothetical counterexample.
The [separator bound](../../../Erdos64/Separator.lean) and the resulting
[connectivity theorem](../../../Erdos64/SeparatorPair.lean) are proved
in Lean. The choice of the critical subgraph, edge-avoidance reduction
and comparisons below are written proofs. The [path consequences](ROUTES.md)
include a restriction on every three-edge path through the prescribed
edge. No classification or historical priority claim is used.

Use finite simple graphs. Call a cycle *dyadic* if it is simple of
length $2^k$ with $k\ge2$. Write
$$
 D(H)=\sum_{v\in V(H)}\max(0,3-d_H(v)).
$$
Consider the following **edge-avoidance problem**. In a nonempty graph
of minimum degree at least three, must every prescribed edge be avoided
by some dyadic cycle? This asks more than the existence of one such
cycle. The argument below does not show that an affirmative answer
to Erdős 64 implies edge avoidance.

## The reduction

The following three existence statements are equivalent.

1. Some graph of minimum degree at least three has an edge meeting
   every dyadic cycle.
2. Some nonempty dyadic-free graph $H$ satisfies $D(H)\le2$.
3. There is a **3-vertex-connected** graph $J$ of minimum degree at
   least three with a prescribed edge $xy$ meeting every dyadic cycle.
   Both endpoints and all their neighbors are cubic. There is no
   upper bound on the degrees of other vertices.

Moreover if the ordinary conjecture fails, **every** ordinary
counterexample contains the graph $H$ of the structural construction
below as a subgraph. Its completion $J=H+xy$ uses one added edge,
which need not belong to the original graph. A possible counterexample
to edge avoidance alone would not resolve the ordinary conjecture.

For (1) to (2) delete the prescribed edge. For (2) to (3) take an
inclusion-minimal nonempty subgraph $H$ satisfying (2). This selection
can be made within any ordinary counterexample. Each proper nonempty
subgraph has deficit at least three. No nonempty forest has deficit
below three, by the edge count. In particular $H$ contains a cycle.
It has minimum degree at least two, since peeling a leaf or an isolated
vertex would strictly lower the deficit. If $H$ has one degree-two
vertex, deleting it increases the deficit by at most one, which is
impossible. If there are none, edge deletion increases the deficit
by at most two, again impossible. Hence there are exactly two degree-two
vertices $x,y$, called terminals. All other vertices have degree at
least three. Deleting either terminal shows that neither has a neighbor
of degree at least four.

For any proper nonempty set $X$ we have
$$
 3\le D(H[X])\le |\delta_H(X)|+|X\cap\{x,y\}|,
$$
where $\delta_H(X)$ is the set of edges leaving $X$.
If $x,y$ were adjacent, their complement would violate this inequality.
Thus $J=H+xy$ is simple. Applying the inequality to both sides shows
that a cut of $H$ has at least three edges unless it separates the
terminals, when it has at least two. The new edge therefore makes
$J$ 3-edge-connected. Every dyadic cycle in $J$ uses the new edge.
Statement (3) implies (1) immediately.

In fact $H$ is 2-vertex-connected. It has no bridge by the cut bound.
At a cut vertex $v$, choose a component of $H-v$ with at most one
terminal. It sends at least two edges to $v$. Together with $v$ this
gives a proper subgraph of deficit at most two.

### Choosing which separator vertices to keep

Let $C$ be a vertex separator of $J$ and let $U$ be a component of
$J-C$ containing neither terminal. There is always such a component,
because any surviving terminals are joined if both survive. For each
$v\in C$ put $p_v=|N_J(v)\cap U|$. These are edges of $H$, since
the extra edge has neither end in $U$.

Form an induced subgraph of **$H$** retaining $U$ and exactly those
vertices of $C$ with $p_v\ge2$. It is proper because a different
component of $J-C$ was omitted. Omitting $v$ costs at most $p_v$ units
of deficit at vertices of $U$. Keeping it costs at most $(3-p_v)_+$
at $v$, even when $v$ is a terminal. Vertices of $U$ had degree at
least three. Consequently
$$
 3 \le D(H[U\cup\{v\in C:p_v\ge2\}])
 \le \sum_{v\in C}\min\{p_v,(3-p_v)_+\}
 = |\{v\in C:p_v=1\text{ or }2\}|.
$$
Each boundary vertex costs **at most one**, regardless of degree. In
particular $J$ has at least four vertices and is 3-vertex-connected.

At equality with $|C|=3$, every $p_v$ is one or two. Every retained
separator vertex has degree exactly two in the retained graph, so
these vertices form an independent set there. Any edge from $U$ to an omitted
separator vertex must leave a cubic vertex of $U$, since any higher
degree there would save at least one unit of deficit. If $|U|\ge2$,
these endpoints in $U$ are distinct. A repeated endpoint would have
degree at most one in the retained graph. Peeling it would lower
deficit and leave a nonempty proper subgraph, a contradiction.

A further consequence applies to $H$ itself. If a separating pair in
$H$ left any terminal-free component, the identical retention proof
would apply to it, since no edge of $H$ from that component was lost.
Hence every separating pair of $H$ leaves exactly two components,
one containing each terminal.

## All two-edge cuts of the open graph

Include the cuts isolating one terminal. Orient every two-edge cut of
$H$ by its side containing $x$, since every such cut separates $x,y$.
These sides are **linearly ordered by inclusion**, and no two distinct
cuts share an edge. To see nesting, for two incomparable sides $X,Y$
the nonempty differences $X\setminus Y,Y\setminus X$ are terminal-free
and each has boundary size at least three. Yet their boundary sizes
sum to at most $|\delta_H(X)|+|\delta_H(Y)|=4$ by direct edge counting.
For distinct nested sides, the boundary of the difference is the
symmetric difference of their two cut sets. If they shared an edge,
it would have size at most two, which is again impossible.

Each interval between two cuts is connected. It has exactly four
edges leaving it and no terminal. If it were disconnected, each
component would need at least three edges leaving, more than four
altogether. The only two-edge cuts in $H$ are exactly the three-edge
cuts of $J$ containing $xy$, with that edge removed.

For a **nontrivial** two-edge cut, meaning that both sides have at
least two vertices, each side is connected since $H$ has no bridge.
Each side has deficit exactly three. Both crossing endpoints on that
side are distinct cubic vertices different from its terminal. Indeed,
a high-degree attachment would save at least one unit of deficit.
A repeated cubic attachment or an attachment at a terminal would
produce a leaf or isolated vertex. Peeling that vertex would leave
a nonempty proper subgraph of deficit at most two. Thus each side
has exactly three degree-two vertices, consisting of its two attachment
vertices and its terminal, and has order at least three.

## Stronger conditions in the global minimum of (2)

For the rest of the note minimize **order among all graphs in (2)**,
breaking ties by edge count. This additional choice permits comparison
to graphs obtained by rewiring. Its existence would follow from a
counterexample to the original conjecture. It need not be a subgraph
of a particular counterexample. For every simple graph on fewer than
$n=|V(H)|$ vertices with $D\le2$ and at least one vertex, a dyadic cycle
is now forced.

### Path spectra on either side

Let $A,B$ be the two sides of a nontrivial two-edge cut. Put
$S_A(u,v)$ equal to the set of lengths of simple paths in $A$
between any chosen two of its three degree-two vertices.
Paths may pass through the third vertex. Write $P$ for a power of
two at least four, allowed to differ at each occurrence.

* Every pair has a path of length $P-2$. Add a fresh degree-two
  vertex adjacent to the pair. This leaves deficit two and uses
  fewer than $n$ vertices. A forced cycle uses both new edges.
* Every nonadjacent pair has a path of length $P-1$, by adding the
  edge between them. For an adjacent pair the length one is present.
* Every pair has a path of length $P$, allowing also length two
  in the case of adjacent endpoints with a common neighbor. Identify
  the two vertices, removing loops and duplicate edges. In the
  nonadjacent case their merged degree is at least three, since
  they have at most one common neighbor by 4-cycle exclusion.
  The third terminal contributes one unit of deficit, and a
  possible common neighbor loses just one unit of degree, giving
  deficit at most two even if it is that terminal. In the adjacent
  case with no common neighbor, the merged degree is two and no
  other degree drops. In either case a forced cycle must pass
  through the merged vertex and use attachments at different
  preimages, since it cannot already exist in $A$. Opening it
  yields a simple path of the same length. The excluded common
  neighbor case supplies the length-two path directly.

The same holds in $B$. There is also a condition involving *all nine*
combinations of one pair on each side. For any such spectra $S,T$,
$$
 (S+T)\cap\{2^k:k\ge2\}\ne\varnothing,\qquad
 (S+T+1)\cap\{2^k:k\ge2\}\ne\varnothing .
$$
To see this identify both chosen terminal pairs across the cut, or
identify one pair and join the other by an edge. The unused terminal
on each side contributes one deficit. The graph has smaller order.
In the two-identification case there can be a duplicate edge between
the merged vertices. Simplifying costs at most one degree at each,
leaving degree at least three. A forced simple cycle must use both
junctions and traverse a simple path on each side, since neither
side alone can supply it. This remains true for a shared edge,
which can be assigned to either side, since a cycle using it and
a single path on the other side would then already exist in that side.
For a joining edge and one identification the two junction types
also have the required degrees and no duplication occurs.

For the **actual** attachment pairs $S_0,T_0$, in contrast,
$$
 (S_0+T_0+2)\cap\{2^k:k\ge2\}=\varnothing .
$$
Any such pair of paths would close through the original cut to a
simple dyadic cycle. In particular at every scale $P$ and for
$d\in\{0,1,2\}$ it is impossible to have simultaneously
$P-d\in S_0$ and $P-(2-d)\in T_0$, since this gives length $2P$.
The individual forced powers need not match.

### Replacing an entire side by a smaller gadget

There is a stronger constraint than comparing selected powers. Let
$F$ be any dyadic-free graph with three degree-two vertices and
all remaining degrees at least three. Write $f=|V(F)|$ and let
$U$ be **the entire simple path spectrum** for a chosen pair there.
For $c\in\{0,1,2\}$, if
$$
 f-2+c < |V(A)|,
$$
then
$$
 U+c\ \not\subseteq\ S_0+2.
$$
Indeed replace $A$ by $F$ using $c$ joining edges and $2-c$
identifications to the two attachment vertices of $B$. The strict
inequality is exactly the reduction in order. The same simplicity
and deficit argument gives a forced dyadic cycle of length
$u+c+t$, with $u\in U,t\in T_0$. If the containment held this
would be a power in $S_0+T_0+2$. The obstruction is symmetric
in the two sides.

Here are explicit consequences from García's $H_7,H_{15}$, whose
simple path spectra are given in
[packet 004](../../boundary004/gadgets/interval_theorem.txt)
and [checked from edge lists](../../boundary004/gadgets/interval_certificate.py).
Use the designated turns with spectra $[3,6]$ and $[5,14]$
respectively, including all integer endpoints.

| Order of a side $A$ | Interval that cannot be contained in its actual attachment spectrum $S_0$ |
| ---: | ---: |
| at least 6 | $[1,4]$ |
| at least 7 | $[2,5]$ |
| at least 8 | $[3,6]$ |
| at least 14 | $[3,12]$ |
| at least 15 | $[4,13]$ |
| at least 16 | $[5,14]$ |

One smaller gadget works too. With a triangle and two joining edges
we have $U=\{1,2\}$. Thus a side of order at least four cannot have
both lengths one and two between its attachment vertices.

The fourth row is redundant but displays the shift rule. For example,
an entire side isomorphic to $H_7$ cannot present either of its
$[2,6]$ turns to the cut. A side isomorphic to $H_{15}$ cannot
present either of its $[3,14]$ turns. The longer minimum-distance turn
in each case is outside these particular exclusions.

One can also force **exact shifted powers** in the other side.
If $A$ has the $H_7$ spectrum $[3,6]$ and has order seven, replace
it by the same gadget with just one joining edge. This forces a power in
$[4,7]+T_0$. Since $[5,8]+T_0$ avoids powers, $P-4\in T_0$
for some $P$. Likewise an $H_{15}$ side with spectrum $[5,14]$
forces $P-6\in T_0$. These are restrictions on actual terminal
paths, not on abstract intervals filled in between a shortest and a
longest path.

### When the completion itself is dyadic-free

There is a further dichotomy. If $J$ itself has no dyadic cycle,
**every** edge $e$ of $J$ can play the role of $xy$. Indeed $J-e$
has deficit at most two, no dyadic cycle and exactly the order and
size of the chosen minimum $H$. Therefore every edge of $J$ has cubic
endpoints. The graph $J$ must be cubic and 3-vertex-connected.

For any nontrivial three-edge cut of this $J$, deleting any one of
its three edges gives a nontrivial two-edge cut of a minimum $J-e$.
The three attachments on each side are distinct by the deficit
conditions above. Varying the deleted edge shows that the replacement
exclusions hold for **every** turn of that side. Thus no nontrivial
three-edge cut can have a whole side isomorphic to either $H_7$ or
$H_{15}$, irrespective of the wiring. More generally no side of order
at least seven can have any turn containing $[2,5]$.

If instead $J$ has dyadic cycles, every edge common to all of them can
likewise be used in the reduction. In particular an irregular $J$
necessarily has a dyadic cycle, and the edges common to all such cycles
have only cubic endpoints with only cubic neighbors. This does not
show that the common intersection is empty.

**Comparison to an ordinary minimum.** Suppose the least order of an
ordinary counterexample is $N$. We have $n\le N$. If $n<N$, then
the completion above is a strictly smaller 3-vertex-connected graph of minimum degree
at least three **with** dyadic cycles, all through the prescribed edge.

If $n=N$, every ordinary counterexample $G$ of order $N$ must be
cubic. It is connected, and it cannot have minimum degree four since
deleting a vertex would then give a smaller counterexample. An edge
between a cubic vertex and a vertex of degree at least four would,
on deletion, give a single terminal. Removing that terminal gives a
smaller graph of deficit at most two, again impossible. Connectivity
therefore forces all vertices to be cubic. Now $G-e$ for any edge
has order $n$ and exactly $(3n-2)/2$ edges, the least possible
at that order for deficit at most two. Thus each $G-e$ is a tied
minimum above. Every such ordinary $G$ is 3-vertex-connected and
satisfies the all-turn exclusions. This dichotomy leaves a specific
alternative to the highly connected cubic case. It makes no general
reduction from minimum degree three to cubic graphs alone.

### Open step

A sufficient target is to show that the 3-vertex-connected completion
$J$ has a dyadic cycle avoiding $xy$. The nested-cut restrictions above
concern only cuts of size three in $J$ that contain this edge. In
particular there need not be any such nontrivial cut. Even when one
exists, the proof has not forced matching exponents across its two
sides. A negative answer to the stronger avoidance question must be
checked separately against the original minimum-degree conjecture.
