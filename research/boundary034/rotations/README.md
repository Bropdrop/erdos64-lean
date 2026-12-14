# Reversible edges and the integer lattice of simple terminal paths

Let $J$ be a finite simple 3-vertex-connected graph, $xy$ an edge
and $H=J-xy$ (edge deletion). Write $n=|V(H)|$. We consider all
simple $x$–$y$ paths in $H$, always traversing from $x$ to $y$.
An edge is **reversible** if some such paths traverse it in opposite
directions. All other edges are **rigid**. Let $R$ be the spanning
subgraph of reversible edges, keeping isolated vertices.

**Results.** There is no degree ceiling, girth or cycle-exclusion
hypothesis here.

1. For **every** reversible edge $f$ four actual terminal paths
   satisfy
   $$
           \chi_A+\chi_D-\chi_B-\chi_C=2\chi_{\{f\}}.       \tag{1}
   $$
   These are integer vectors of **unoriented** edge use. At least
   $(n-2)/2$ distinct edges admit this identity. This strengthens
   the [single identity](../../boundary032/terminal.md) under
   3-connectivity of the completion.
2. Orient $H$ by any bipolar ordering from $x$ to $y$. With
   $\partial$ its oriented vertex-edge incidence matrix, the exact
   integer span of all $\chi_P-\chi_Q$ for terminal paths is
   $$
     \left\{w\in\mathbb Z^{E(H)}:
        \partial w\text{ has even entries and }
        \sum_{v\in C}(\partial w)_v=0
        \text{ for each component }C\text{ of }R\right\}.    \tag{2}
   $$
3. Every terminal path visits **all** components of $R$ in the
   same order, once per component. Apart from the singletons
   $x,y$, consecutive components are joined by exactly two edges.
   If $x,y$ are cubic in $J$, the same is true at both terminals.
   In that case the components are exactly the layers between the
   successive two-edge cuts, with the two terminal singletons at
   the ends.
4. Suppose $x,y$ are cubic in $J$ and there are $\ell$ interior
   layers. At least $1+\lceil\ell/2\rceil$ distinct terminal
   lengths occur. For every odd integer $m\ge3$, if $\ell\ge2m-3$,
   **all residues modulo $m$ occur**. For even $m\ge4$ the
   threshold $\ell\ge2m-5$ gives an entire parity class, and
   **all** residues in the global two-deficit minimum described
   below. In that minimum the threshold improves to
   $\max(2,2m-7)$ when $4\mid m$.

In the [prescribed-edge reduction](../../boundary007/rooted/README.md),
a failure of Erdős 64 implies such a completion with $x,y$ cubic
and $H$ dyadic-free. We give a written proof. No assertion of
historical priority is needed. In particular the electrical argument
below provides a self-contained way of passing between orientations.

## Orientations and simultaneous ties

A bipolar ordering puts $x$ first, $y$ last, with each interior
vertex having an earlier and a later neighbor. Orient edges forward.
Each directed edge is on a directed terminal path. Every given simple
terminal path can be made directed. Start by ordering that path.
Any not yet ordered component has neighbors at two distinct ordered
vertices by 2-connectivity of $H$. Insert the interior of a path
through that component between these neighbors, preserving all
earlier comparisons. Repeat until done. Here $H$ is 2-connected
since $J$ with any vertex removed is 2-connected, hence has no
bridge. In particular every edge of $H$ occurs on at least one
terminal path.

**Flip lemma.** Any two orientations so obtained can be joined by
a sequence of such orientations changing one edge at a time.

Give the edges arbitrary positive real conductances $c_{uv}$. Take
potential $h(x)=0,h(y)=1$, solving at all other vertices
$$
             \sum_{v\sim u}c_{uv}(h(v)-h(u))=0 .
$$
The interior matrix is invertible by the positive sum of squares
$\sum_{uv}c_{uv}(h(u)-h(v))^2$ on nonzero functions vanishing
at the terminals. The potentials are rational functions of the
conductances with rational coefficients. Every interior value is
strictly between zero and one. Indeed an extremum at an interior
vertex would propagate along a path to either terminal avoiding
the other, by connectedness after deleting one terminal.

When no edge is tied, orientation by increasing potential is bipolar.
Conversely every bipolar ordering can be realized with **rational**
conductances and strictly increasing potentials in that order. Take
distinct rational potentials in order, with endpoints zero and one.
Sum one directed terminal path flow through each edge to obtain
a strictly positive integer flow on the directed graph, conserved
at interior vertices. Divide each edge flow by its positive
potential increment to get the conductance.

Here is the key restriction on a conductance vector $c$ tying
at least two edges. It can be expressed using rational functions
over $\mathbb Q$ of at most $|E(H)|-2$ real parameters. For the
count write $N=|E(H)|$, $F$ for the set of tied edges and $r$
for the sum of order minus one over the components of
$(V(H),F)$. Call a vertex active if incident to an untied edge,
and write $w$ for the number of inactive vertices.

* Since the two terminals belong to different tied components,
  all potentials use at most $n-r-2$ free parameters.
* On the untied edges there is a positive flow in order of
  increasing potential. Its graph on the active vertices is
  connected. Indeed at every active interior vertex there is
  a strictly lower and a strictly higher neighbor, so following
  decreasing or increasing edges reaches the corresponding
  terminal. The space of flows with conservation at each active
  interior vertex has dimension $N-|F|-(n-w-2)$. The indicated
  rows of the incidence matrix are independent since a linear
  dependence would give a function constant along all edges
  and zero at both terminals. Rational elimination gives this
  many parameters for the flows.
* Use $|F|$ additional parameters for the tied conductances.
  Recover all other conductances by dividing flow by potential
  difference.

The total is $N-r+w$. A tied component with $a$ active vertices
contributes $a-1$ to $r-w$. If it contains an inactive vertex,
then $a\ge3$. Deleting all its active vertices would disconnect
its inactive vertices from a terminal outside it in $J$.
The added edge $xy$ does not meet an inactive vertex. Otherwise
its contribution is just its order minus one. Since the graph
is simple, two or more ties therefore give $r-w\ge2$.

For two rational realizations of bipolar orders take a positive
intermediate vector whose $N$ coordinates are algebraically
independent over $\mathbb Q$. Such numbers can be chosen one at
a time since the algebraic closure of a countable field is
countable. On either line segment from a rational realization to
this vector there cannot be simultaneous ties. Indeed the intermediate
vector could then be recovered from a simultaneous-tie vector and
one segment parameter, using at most $N-1$ real generators over
$\mathbb Q$, impossible by algebraic independence. Each individual
edge ties only finitely many times on either segment, since its
potential difference is rational in the segment parameter and
nonzero at the rational endpoint. The intermediate vector itself
has no tie by the same nonzero polynomial test. Between ties
the orientations are constant. At each tie at most one edge
changes orientation, proving the flip lemma.

## The four paths at a prescribed edge

A reversible edge $f$ occurs in both directions in bipolar orders
by the path extension argument. At a flip of $f$ write the old
direction $u\to v$. There is no other directed $u$–$v$ path,
since it would become a directed cycle on flipping $f$.
There are directed paths in the old orientation
$$
 P:x\leadsto u,\qquad Q:v\leadsto y,\qquad
 S:u\leadsto y,\qquad T:x\leadsto v
$$
with $S,T$ avoiding $f$. Indeed $u$ has another outgoing edge
and $v$ another incoming edge, since the flipped orientation is
bipolar and neither endpoint is a terminal. Any common vertex of
$S,T$ would give an alternate directed $u$–$v$ path. Hence
$$
          A=PuvQ,\qquad B=TQ,\qquad C=PS,\qquad D=TvuS
$$
are simple. The first three are directed and the fourth uses
the disjointness just proved. Cancellation gives (1).

At an interior vertex $v$, at most one rigid edge enters and at
most one leaves. In fact any two edges there can be used
consecutively on a terminal path in some order. In $J-v$ use
two disjoint paths from $\{x,y\}$ to the two specified neighbors,
by 2-connectivity and Menger's theorem. These paths may have
length zero at common endpoints. They cannot use $xy$, since
they start at different terminals and are vertex-disjoint.
Join them through $v$. In particular at least $\deg_H(v)-2$
edges at $v$ are reversible. The degree sum gives the asserted
number of identities. Reversible edges give a sufficient supply
of four-path identities. We do not claim the converse for
rigid edges internal to one component of $R$.

## The integer span

Write $L$ for the span on the left of (2), and orient edges by
one fixed bipolar ordering. All integral circulations belong to
$L$. Indeed take a strictly positive directed integral terminal
flow as above. Add a given integral circulation to a sufficiently
large multiple of this flow. The result and the multiple both
decompose into directed terminal paths by repeatedly tracing
and subtracting a unit path, using acyclicity and conservation.
They have the same value, and subtracting them gives the
circulation as a sum of path differences.

For any simple terminal path its unoriented vector differs from
its signed flow vector by twice an edge vector supported on
reversible edges. Conversely all $2\chi_{\{f\}}$ there occur
by (1). Thus
$$
   L=\ker_{\mathbb Z}\partial+2\mathbb Z^{E(R)} .
$$
This is exactly (2). For the converse inclusion, a vector on
the right of (2) has half-divergence of sum zero on each
component of $R$. Route these integers on a spanning tree of
each component to get an integer edge vector supported in $R$
with this divergence. Subtract twice that vector.

## Mandatory components and the two-edge cuts

Let $U$ be a component of $R$ disjoint from $x,y$. Suppose a
terminal path $W$ avoids $U$. The edges leaving $U$ are rigid.
Let $A$ be the external neighbors at edges oriented into $U$
and $B$ those at edges oriented out. In $H-U$ there are no two
vertex-disjoint paths from $A$ to $W$. Otherwise connect their
ends back through $U$, and replace the intervening portion of
$W$ with this path. Stop both paths on first meeting $W$. This
would traverse one rigid edge backwards. The same holds for $B$.
By Menger's theorem a set of at most two vertices in $H-U$
therefore separates $U$ from $W$, including the possibility
of deleting some of the neighbors or path vertices themselves.
Since $|V(W)|\ge3$, this contradicts 3-connectivity of $J$.
Indeed adding $xy$ cannot help first reach $W$.

Contract the components of $R$, discarding loops and retaining
parallel edges. Any simple path in the quotient from $x$ to
$y$ lifts to a terminal path using internal paths in the
connected components. Thus it must visit every component.
Taking one such path, there can be no edge skipping a component.
All edges between consecutive components are rigid and oriented
forward since any one may be used in a lift. Hence every terminal
path visits the components in sequence and cannot return to an
earlier one.

There are at least two edges between consecutive components
since $H$ is 2-connected. At the first and last cuts the counts
are the terminal degrees. Consider a cut between two interior
components and write $S,T$ for its connected sides containing
$x,y$, respectively. Its edges $a_i b_i$ with $a_i\in S$ and
$b_i\in T$ form a matching by the one-rigid-edge-per-direction
bound. Assume there are at least three.

If $S$ has a cut vertex $z$, take a component $U$ of $S-z$
avoiding $x$. Put $I=\{i:a_i\in U\}$. We have $|I|\ge2$,
since otherwise deleting $z$ and the at most one corresponding
$b_i$ disconnects $J$. There is an index outside $I$. If
$z\ne x$ and there were none, deleting $z,y$ would isolate
the component containing $x$ from $U$. If $z=x$, another
component of $S-z$ also needs crossing edges.

For distinct $i,j\in I$ and $k\notin I$, there are disjoint
paths $a_i$–$a_j$ in $U$ and $x$–$a_k$ in $S-U$. In $T$ there
cannot be two disjoint paths from the $I$ endpoints to
$\{y\}\cup\{b_k:k\notin I\}$. Otherwise extend one of the
paths to $y$ by going from $y$ to the first meeting of their
union, keeping the segment back to its $I$ endpoint. This
gives disjoint $b_i$–$y$ and $b_j$–$b_k$ paths for some such
indices. Together with the paths in $S$ and the three cut edges
this gives a simple terminal path using $b_j a_j$ backwards.
By Menger's theorem deleting one vertex of $T$ therefore
separates all its $I$ endpoints from the other endpoints and
$y$. Deleting this vertex and $z$ disconnects $U$ from the
nonempty remaining part of $S-U$, contradicting 3-connectivity.

Thus $S$ and similarly $T$ are 2-connected. For any three
indices there are at least two choices of index $k$ for which
$x$ can be joined to $a_k$ disjointly from a path between the
other two endpoints in $S$. Indeed by Menger one can join
$\{x,a_i\}$ to the other two endpoints disjointly, for any
$i$ in the triple. The same holds at $y$ in $T$. Pick different
distinguished indices on the two sides and again use the third
crossing edge backwards, a contradiction.

This proves the claimed cut sizes. Conversely every two-edge
cut of $H$ separates $x,y$ because $J$ is 3-edge-connected.
Each terminal path crosses it exactly once, so both edges are
rigid and its sides are unions of components of $R$. The
quotient path with multiplicities at least two shows that
such a cut must be a single boundary of successive components.
By (2) an edge across any component boundary cannot give (1).

## A growth rule for actual lengths

Now let both terminal degrees in $H$ be two. Write the components
as $x,C_1,\ldots,C_\ell,y$. At each layer $C_j$ there are two
incoming edges indexed by $i=0,1$ and two outgoing edges indexed
by $k=0,1$. Define $W_{ik}$ as the set of lengths of simple paths
**inside** $C_j$ from the attachment of incoming edge $i$ to the
attachment of outgoing edge $k$, plus one for the outgoing edge.
Use the zero-edge path if the two attachments coincide. All sets
are nonempty by connectedness. Every sequence of compatible
choices gives an actual simple terminal path, since the layers
are disjoint, and all terminal paths arise this way.

Use values either in the integers or in $G=\mathbb Z/m\mathbb Z$,
reducing all sets modulo $m$ in the latter case. Suppose $S_0,S_1$
are the nonempty finite sets of possible lengths on reaching this
layer via the respective edges. The next two sets are
$$
             T_k=(S_0+W_{0k})\cup(S_1+W_{1k}).
$$
The sum of the two cardinalities cannot decrease since each
output size is at least the larger input size.

**Growth rule.** If the sum stays unchanged then both inputs
and both outputs are invariant under translation by two.

Indeed equality makes the four cardinalities equal, and for
every $w\in W_{ik}$ the translate $S_i+w$ is exactly $T_k$.
All four sets are translates of the same set, with the same
stabilizer subgroup $D$ of translations. Write $S_i=S_0+s_i$
and $T_k=S_0+t_k$. Then in the quotient by $D$
$$
                    w=t_k-s_i\quad (w\in W_{ik}).
$$
Give each edge inside this layer weight one, incoming edge $i$
weight $s_i$, outgoing edge $k$ weight $1-t_k$, and all other
edges zero, in that quotient group. Every terminal path has
total weight zero since it traverses this layer once.
But there is a reversible edge inside this layer, and (1)
applied with these weights implies $2=0$ in the quotient.
Thus $2\in D$, proving the rule.

In the integers no finite nonempty length set is invariant
under adding two. Starting just after the first cut with
$S_0=S_1=\{1\}$, the sum therefore increases by at least one
through each layer. At the final cut the union is the terminal
spectrum and has size at least $\lceil(\ell+2)/2\rceil$.

In a finite cyclic group any translate of a parity class
(a coset of the subgroup generated by two) is a parity class.
If an input contains one, so does every subsequent output.
For odd $m$ this is the whole group. Without it each output
has size at most $m-1$ and the sum must keep increasing,
giving $2+\ell\le2m-2$. For even $m$, without a whole
parity class each output has size at most $m-2$ and similarly
$2+\ell\le2m-4$. These prove the stated residue thresholds.

## Applying the rule to a global minimum

If the general conjecture fails, choose a nonempty dyadic-free
graph of least order and then size with total degree deficit
$\sum_v(3-\deg v)_+\le2$. By the
[earlier reduction](../../boundary007/rooted/README.md)
this is an $H$ as above, and $x,y$ are its degree-two vertices.
The additional minimality matters here.

At every nontrivial two-edge cut each side has three degree-two
vertices, namely its two attachments and its terminal, and all
other degrees at least three. On this side the terminal has
paths of both parities to either attachment, by the
[path spectrum test](../../boundary007/rooted/README.md#path-spectra-on-either-side).
Indeed adding a fresh two-edge path between them forces an even
path in the side. Adding the edge forces an odd path unless it
already exists, when that edge suffices.

Modulo one the assertion is tautological. Modulo two, when
$\ell\ge2$, join across a nontrivial cut, fixing one side
and varying the parity on the other to realize both residues.

Take even $m\ge4$, with $\ell\ge2$. At any cut between two
interior layers, the two sets of lengths from $x$ to the cut
attachments contain both parities, as do the two from $y$.
For the forward and backward computations include the cut edge
at the end of both paths. If any one of these sets contains
a whole parity class then every residue occurs in the terminal
spectrum. Indeed join with the two parities available on the
other side at the same edge and subtract one for counting that
edge twice.

Suppose a residue of the terminal lengths is missing. After
crossing one layer from either end the sum of set sizes is at
least four. Through further layers up to any chosen interior
cut it must grow strictly by the growth rule. At that cut the
combined sum of sizes from the two directions is at least
$8+(\ell-2)=\ell+6$. Yet at each of the two cut edges the
two opposite sizes sum to at most $m$. Otherwise their sumset
is the whole group by pigeonhole. It follows that
$\ell\le2m-6$, proving full coverage once $\ell\ge2m-5$.

### The improvement for multiples of four

Take a side of a nontrivial cut with more than three vertices.
Write $x$ for its terminal and $a$ for either attachment, renaming
the terminals if necessary. Besides the odd path and the path
of length $P-2$ with $P$ a power of two at least four, there
is a path of length $P'$ with $P'$ a power of two at least
four, possibly equal to $P$, by the
same [identification test](../../boundary007/rooted/README.md#path-spectra-on-either-side).
The only possible exception in that test would have $x$ and $a$
adjacent with a common neighbor $v$. In that case $x,a$ have
degree two in the side, so deleting them removes two units of
deficit and costs at most two at $v$. If $v$ were the other
attachment the connected side would be just a triangle. Otherwise
$v$ has degree at least three. If it has degree at least four,
the remaining deficit is at most two. If it is cubic then $v$
becomes a leaf and deleting it drops the deficit by at least
one. Either case leaves a nonempty smaller dyadic-free graph
of deficit at most two, impossible.

Thus when $4\mid m$, such a side supplies at least three residues
for each attachment, since the two even lengths differ modulo
four. At $m=4$ and $\ell\ge2$ take any nontrivial cut.
Both sides have at least three vertices. They cannot both have
order three, since they would be triangles and the two crossing
edges together with the two edges between attachments would give
a four-cycle. Hence the residue sets on the two sides of either
edge have sizes at least three and two in some order. Their sums
cover all residues.

For $4\mid m$ and $m\ge8$, assume $\ell\ge2m-7$, in particular
$\ell\ge4$. Begin the two growth calculations after crossing
**two** layers from each end. Each initial side contains its
terminal and at least four other vertices since every interior
component of $R$ has at least two vertices. Thus both computations
start at a sum of sizes at least six. If any residue were absent
from the full terminal spectrum, choose a cut with at least two
layers on either side and apply strict growth up to that cut in
each direction. The combined sum there is at least
$12+(\ell-4)=\ell+8>2m$, again impossible.

In particular **one nontrivial two-edge cut** suffices to force
all four residues of actual terminal lengths modulo four in this
minimum. The arguments for even moduli use such a cut and give
no corresponding threshold of one layer. None of these residue
bounds supplies an unshifted power or a specific missing
terminal length. The completion $J$ may have dyadic cycles using
$xy$, and there need not be more than one interior layer.
The original conjecture remains open.
