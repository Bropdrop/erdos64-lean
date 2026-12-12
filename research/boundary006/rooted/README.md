# Bipartite subgraphs of a smallest obstruction with one allowed exception

These are written necessary conditions for a counterexample to the **full**
minimum-degree problem. They use no finite census or Lean claim. The
choice of minimality below is important. It can give a different graph
from an ordinary minimum-order counterexample.

Call a finite simple graph *dyadic-free* if it has no simple cycle of
length $2^k$ for $k\ge2$. Write $P$ in a length formula for a power
of two at least four. Different conclusions may use different powers.

## The equivalent problem and the choice of minimum

Assume a counterexample exists. Among dyadic-free graphs having at least
one vertex of degree at least three, and at most one vertex below degree
three, choose $B$ of least order and then least size. This allowance of
one exception is equivalent for existence, as proved by
[Ducoffe and Dumitru, Theorem 4.2](https://arxiv.org/abs/2609.28594).
Here is the argument to specify its use.

The graph is connected by taking a component with a high enough degree.
A vertex of degree one could be deleted, leaving at most one exception.
In that case there were at least four vertices before deletion and at least
one unaffected vertex of degree at least three. Thus any exception
$r$ has degree two. Identifying the two copies of $r$ in two disjoint
copies of $B$ gives an ordinary minimum-degree-three counterexample, since
a simple cycle cannot use both copies. Conversely any ordinary
counterexample is itself eligible in the minimization. In particular, one
can use order minimality against graphs with a degree-two vertex throughout
this note. If there is no exception, $B$ is cubic, since removing
an edge incident to any vertex of degree at least four would leave
at most one exception and fewer edges.

The graph $B$ is 2-connected. At a cut vertex retain that vertex and
one component of its deletion not containing the exception, if any.
All the vertices of the retained component keep their degrees, so the cut
vertex is the only possible exception in a smaller graph.

## A cut inequality independent of degree regularity

**Theorem.** If $X$ is a proper subset of at least two vertices of $B$
inducing a bipartite graph, then
$$
 |\delta_B(X)|+\mathbf{1}_{r\in X}\ \ge\ 4,
$$
where $\delta_B(X)$ consists of the edges leaving $X$, and the
indicator is zero if there is no exception. In particular every
two-edge cut with at least two vertices on each side separates **two
vertex-disjoint odd cycles**. In any three-edge cut with both sides of
order at least two, each side avoiding the exception contains an odd cycle.

We prove a stronger subgraph bound. For a graph $H$ write
$$
 D(H)=\sum_{v\in V(H)}\max(0,3-d_H(v)).
$$
Every bipartite subgraph $H$ of $B$ with $2\le |V(H)|<|V(B)|$
satisfies $D(H)\ge4$. Suppose instead $D(H)\le3$. A forest of order
$s\ge2$ has $D\ge3s-2(s-1)\ge4$, so there is a cycle. Delete
vertices of degree zero or one repeatedly. This preserves a cycle
and strictly decreases $D$ at each step. We reach a bipartite graph
of minimum degree at least two with at most three degree-two vertices.
Call those vertices the terminals.

* Zero or one terminal contradicts minimality directly.
* With three terminals, or two in the same part, join two in the same
  part by a new edge. This eliminates two terminals. Every simple cycle
  using this edge is odd, since the path between its ends in the bipartite
  graph has even length.
* With two terminals in opposite parts, identify them, deleting the
  resulting loop if they were adjacent. They have no common neighbor,
  so every other vertex keeps its degree. Only the merged vertex can be
  exceptional. A simple cycle through it uses two incident edges. If
  the original attachments were at the same terminal the cycle already
  existed. Otherwise the cycle opens to a simple path between opposite
  parts with the same length, which is odd.

All cases contradict the minimum order. Finally
$D(B[X])\le |\delta_B(X)|+\mathbf{1}_{r\in X}$ by summing at the
vertices of $X$. This proves the theorem.

## What happens at equality

A proper smaller bipartite subgraph with $D=4$ and a cycle has minimum
degree at least two. Otherwise one peeling step leaves a smaller graph
with a cycle and $D\le3$. So it has exactly four terminals. This applies
in particular to every cyclic bipartite side attaining equality in the
cut inequality. Denote the subgraph by $H$.

The following tests hold **inside** $H$. They constrain the lengths of
paths available at a cut, including pairs that can be used simultaneously.

1. Every nonadjacent opposite-part terminal pair $a,b$ has a simple
   path of length $P-1$. Add $ab$ and a same-part edge joining a third
   terminal to whichever of $a,b$ is in its part. At most one
   exception remains. A dyadic cycle must use $ab$, and cannot use the
   same-part edge by parity. Removing $ab$ proves the assertion.
2. If three terminals are in the same part, any two of those three
   have a simple path of length $P-2$. Join the chosen two to the third
   by two new edges. A forced dyadic cycle must use both by parity,
   hence goes through them consecutively. The remaining path even
   avoids the third terminal.
3. If two terminals $a,b$ are in the same part and the remaining two
   are in the same part as each other, there is a simple $a,b$ path of
   length $P$. Identify $a,b$ and simplify. Their common neighbors number
   at most one by absence of 4-cycles, so at most one vertex outside
   the merged pair loses a unit of degree. Join the remaining two
   terminals by a same-part edge. Even if one of them lost a unit of
   degree, at most one exception remains. The merged vertex has degree
   at least three. A dyadic cycle avoids the added edge by parity,
   so must open at the merged vertex to a path as claimed. When an edge
   has two preimages one can pick either. If the two attachments were
   at the same vertex the cycle would already exist in $H$.
4. Partition the four terminals into two same-part pairs whenever this
   is possible. There are two vertex-disjoint simple paths of total
   length $P-2$, each joining one endpoint from each pair. Add an edge
   within each pair. A dyadic cycle must use both new edges by parity.
   Removing both gives the disjoint paths, since the cycle was simple.
5. In the two-against-two split there are also two vertex-disjoint
   simple paths of total length $P$ joining two opposite-part pairs
   across one another. More precisely, pick a partition into two
   opposite-part pairs, at least one pair nonadjacent. Such a choice
   exists by absence of a 4-cycle. Identify the endpoints within each
   pair, deleting loops and duplicate edges. Each vertex outside both
   pairs retains its degree because an opposite-part pair has no common
   neighbor. There were at most two edges *between* the two pairs, so
   simplifying these costs at most one degree at each merged vertex.
   The nonadjacent pair retains degree at least three. The other may
   be exceptional. A forced dyadic cycle must switch between the two
   original endpoints at both merged vertices. Indeed choose one
   preimage for each traversed edge. With no switch the cycle already
   existed, and with one switch the cycle opens to an odd path.
   Opening at both switches gives the claimed disjoint paths, each
   joining the two pairs. This works even if one path is a single edge.

All five arguments use smaller eligible graphs. The conclusions
describe separate witnesses. They do not guarantee interchangeable
paths with a common exponent or mutually disjoint interiors across tests.

## An obstruction that becomes bipartite after one edge deletion

**Theorem.** If $H=B-e$ is bipartite for some edge $e$, then $H$ has
exactly three degree-two vertices, all in the same part, and every
other degree is at least three. These terminals consist of the original
exception and the two ends of $e$. Each terminal has only cubic
neighbors in $H$. For every terminal $a$ and **every other vertex $z$
in its part**, $H$ contains a simple $a,z$ path of length $P$.

First, $B$ cannot be bipartite. If there is no exception, deleting
a vertex of the cubic graph contradicts the subgraph bound above.
If there is an exception, delete it instead. In either case the rest
has at least two vertices. The ends $u,v$ of $e$ therefore lie in the
same part of $H$. Also $H$ is connected since $B$ is 2-connected.
We have $D(H)\le3$. A leaf or isolated vertex in $H$ is impossible by
peeling as above. Hence there are at most three terminals. With at most
one, $H$ contradicts size minimality. With two opposite terminals one
can identify them as before. With two same-part terminals adding an
edge between them gives an eligible graph with no exception of the same
order and size as $B$. Such a minimum graph would have to be cubic.
But a bipartite graph with all degrees three except for two degree-two
vertices in one part cannot exist, by equality of degree sums modulo
three. This also covers the case where $B$ itself is cubic.

Consequently $u,v$ and the exception $r$ are three distinct terminals.
If $r$ were in the opposite part from $u,v$, merge it with a nonadjacent
one of them. The merged degree is four and only one exception remains.
As before no new even cycle is possible. If it is adjacent to both,
delete $r,u,v$ from $H$. The remainder has at most two units of deficit
and at least two vertices, since the one other neighbor of $u$ and
the one other neighbor of $v$ are distinct by absence of 4-cycles.
Both cases contradict the minimum. Thus all terminals are in one part.
Deleting any terminal would leave deficit at most three if one of its
two neighbors had degree at least four. This proves the cubic-neighbor
assertion.

For the path assertion identify $a,z$ and simplify. As in test 3 a
common neighbor is unique if present. Join the images of the other
two terminals by a new same-part edge. This is legitimate even when
$z$ was one of those terminals. The merged degree is at least three,
and only the possible common neighbor may be exceptional. The graph
has smaller order. A forced dyadic cycle avoids the new edge by parity
and opens to the desired path.

Conversely any dyadic-free bipartite graph with exactly three degree-two
vertices in one part and all other degrees at least three directly gives
an ordinary counterexample by joining two of the terminals and doubling
at the third. This converse needs no minimality. The result does not
assert that a general obstruction must admit such an edge deletion.

## Structure of a three-terminal bipartite obstruction

The next argument applies to the bipartite $H=B-e$ above. It also
applies **independently** to a graph $H$ of minimum order among finite
nonempty dyadic-free bipartite graphs of minimum degree at least two
and at most three degree-two vertices, provided any exist. In this
second formulation the terminals need not be assumed to lie in one part.

In either formulation every smaller subgraph of $H$ on at least two
vertices satisfies $D\ge4$. For the independent version this follows
by peeling as above, using bipartiteness of the remainder. A smallest
such $H$ must have exactly three terminals. Otherwise delete a terminal
if one exists, a cubic vertex if there are no terminals but such a
vertex exists, and any vertex if the minimum degree is at least four.
In each case the remaining deficit is at most three. The remainder
has at least two vertices because $H$ has a cycle and no 4-cycle.
The three terminals are independent and have only cubic neighbors.
Indeed deleting a terminal next to a vertex of degree at least four
leaves deficit at most three. Deleting one next to another terminal
allows peeling the remaining leaf, again leaving deficit at most three.

**Connectivity theorem.** The graph $H$ is 2-connected. Every
two-vertex cut either isolates a single terminal or consists of a
vertex of degree exactly four and a vertex of degree two or three.
In particular, if $H$ is subcubic, suppressing the three terminals
gives a simple **3-connected cubic graph**.

Write $T$ for the terminals. For any proper $X$ with $|X|\ge2$,
$$
 4\le D(H[X])\le |X\cap T|+|\delta_H(X)|.
$$
Applying this to both sides shows that at least three edges cross
whenever both sides have order at least two. Connectivity follows, as
does exclusion of any cut vertex $a$. In fact if two nonempty sides of
$H-a$ had no edge between them, adjoin $a$ to each side. Each of these
two subgraphs has deficit at least four. Together the interiors contribute
at most three and the two copies of $a$ contribute at most four, since
each copy has at least one neighbor.

For a two-vertex cut $a,b$ every component of $H-\{a,b\}$ sees
both poles by 2-connectivity. The poles cannot be adjacent to each other.
Indeed, split the components into two groups, adjoining both poles
to each. With adjacent poles each copy of each pole has degree at
least two, again giving total deficit at most seven.

Let $C$ be one component, $k=|C\cap T|$, and let $p,q$ count its
edges to $a,b$ respectively. In $H[C\cup\{a,b\}]$ we have
$$
 4\le k+\max(0,3-p)+\max(0,3-q).
$$
Thus $k\ge1$, since $k=0$ would force $p=q=1$, contradicting the
cut bound if $|C|\ge2$, and making it a terminal otherwise.
There cannot be three components. Each would have one terminal.
Group any two with both poles. Their two terminals require both poles
to contribute one unit of deficit each, since both have at least two
neighbors in that group. Hence each pole would have exactly one neighbor
in each component, so every component would be a singleton terminal by
the cut bound. This gives a forbidden 4-cycle.

There are thus exactly two components. Suppose both have at least two
vertices. One of them, say $C$, contains exactly one terminal.
Its cut has size at least three. The inequality above then forces
$(p,q)=(1,2)$ after interchanging the poles if necessary.
Let $p',q'$ be the analogous counts on the other side. The cut of
$C\cup\{b\}$ has size $1+q'$, so $q'\ge2$. In particular $b$
is not a terminal. If $a$ is a terminal then $p'=1$ and the other
component contains one terminal. Its deficit inequality forces $q'=2$.
If $a$ is not a terminal then $p'\ge2$ and the other component contains
two terminals. The same inequality forces $p'=q'=2$.
In both cases $b$ has degree four, as claimed.

In the subcubic case, replace the two edges at each terminal by one
edge joining its neighbors. No loops or parallel edges result, since
the neighbors are distinct, in the same part, and a repeated pair would
give a 4-cycle. The graph is cubic. Removing at most two surviving
vertices leaves the others connected. Indeed all surviving nonterminals
in $H$ are in one component after such a deletion by the theorem just
proved, and paths between them shorten to paths in the suppressed graph.
A simple cubic graph has at least four vertices, so this proves
3-connectivity. This last operation describes structure only. A dyadic
cycle in the suppressed graph could acquire one, two or three extra
edges on expansion.

**Additional path condition in the independent minimum.** Any two
distinct vertices in one part are joined by a simple path whose length
is a power of two, allowing length two in this assertion. If either
endpoint is a terminal, a power at least four can be required. Indeed,
when there is a common neighbor and neither is a terminal one may
take the length-two path. Otherwise identify the pair and simplify.
The graph remains bipartite. If there is no common neighbor, the
deficit is still at most three. When one endpoint is a terminal,
a possible common neighbor is cubic and loses only one unit, offset
by the terminal removed. The merged vertex has degree at least
three in all cases. The smaller bipartite graph has minimum degree at
least two and at most three terminals, forcing a dyadic cycle by the
independent minimum. Opening it at the merged vertex gives the assertion.

**Subcubic specialization.** In a smallest bipartite graph as in the
independent formulation, if every degree is at most three then all
three terminals lie in one part by equality of degree sums modulo three.
In the 3-connected cubic graph from suppression, the three replacement
edges are inside the other part, and every remaining edge crosses the
partition. The three edges cannot form a triangle. Its expansion would
be a 6-cycle containing all three terminals. Removing these six vertices
leaves total deficit at most three, because only the three nonterminals
on the cycle have an edge leaving it. At least two vertices remain.
Indeed each nonterminal on the cycle has its third neighbor outside by
the degree-two condition on the entire opposite part on the cycle,
and these outside neighbors are distinct by absence of 4-cycles.
This contradicts the subgraph bound.

**Exact weighted test for that case.** Give each of the three
replacement edges weight two, and every other edge weight one.
Simple cycles correspond bijectively before and after suppression,
because a cycle through a degree-two terminal uses both incident
edges. A projected cycle still has at least three edges by simplicity
of the suppressed graph. Its total weight is precisely the length in
$H$. Thus one can test this case on a 3-connected cubic graph using
all four possibilities of zero through three exceptional edges on a
cycle. Conversely any finite simple cubic graph with a partition of
this form, and no simple cycle of power-of-two total weight at least
four, would give a full counterexample. Subdivide the three edges
once each, join two of the new vertices by one edge, and identify the
remaining new vertex across two copies. This construction proves a
sufficient condition for a counterexample. The reduction to this case
required a subcubic bipartite obstruction.

## Remaining question

For a bipartite region separated by three edges from the exception,
the cut inequality rules out the entire region whenever it has at least
two vertices. Four-edge regions can survive only under the simultaneous
path tests above. A concrete next step is to determine which external
pairings of the four terminals can avoid all the forced lengths. A
separate problem is to rule out the three-terminal bipartite graph in
the one-edge theorem. These arguments do not exclude large regions
with many internal odd cycles.
