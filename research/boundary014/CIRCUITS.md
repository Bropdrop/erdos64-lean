# Alternating gaps and the graph of their cycles

Here is a way to use links even when their shorter arcs overlap.
The input permits an arbitrary order of the link ends. In particular,
the test does not require noncrossing chords. These are written proofs.

## Two explicit exclusions

Suppose a Hamilton cycle in a finite simple graph carries a perfect
matching of chords. Extra edges of the host may be ignored.
Color the cycle edges alternately red and blue. The chords and the
red edges give a disjoint union of cycles, and likewise for blue.
Form the bipartite multigraph $T$ with these two sets of cycles as
its parts, and one edge per chord joining the two cycles containing it.

* Suppose $T$ is simple and regular of degree $d=2^j+2$ with
  $j\ge1$. Then the graph has a simple dyadic cycle.
* Suppose $T$ is simple and has girth at least six. Let all red
  vertices have degree $a=2^j+1$ with $j\ge1$. Each blue degree
  $b$ may vary, subject to $b\ge5$ and $a-1\mid b-1$.
  If even **one** chord joins
  vertices of the same parity around the Hamilton cycle, the graph
  has a simple dyadic cycle. In the [one-deficit minimum](../../docs/TERMINAL_SELECTION.md)
  this configuration is impossible **regardless** of chord
  parity, by the smaller-order argument below.

* In the regular case $d=2^j+1$, $j\ge2$, the second conclusion
  still holds if the girth condition is replaced by the requirement
  that any two blue vertices have at most $\lfloor(d-2)/2\rfloor$
  common red neighbors. Four-cycles in $T$ are allowed for $d\ge9$.

The degree in $T$ counts the chords in an alternating cycle.
In particular, the regular cases cover alternating cycles of lengths
$12,20,36,\ldots$ and $10,18,34,\ldots$ respectively.
The proof works in a more general setup.

## The weighted construction

Take vertex-disjoint base cycles, each carrying a positive even
number of contacts. Pair off all contacts by vertex-disjoint simple
paths of a common length $L\ge1$, called links. Their interiors
avoid every base cycle and their edges are outside the base cycles.
Consecutive contacts along a base cycle delimit nonempty paths
called gaps. Color these gaps alternately red and blue around each
base cycle, choosing the phase separately on each.

All links together with the red gaps give a disjoint union of simple
cycles on the vertices they use, since every such vertex has degree
two. Repeat for blue, and form $T$ as above. Write $C_v$ for the
simple cycle corresponding to a vertex $v$ of $T$, and $\ell_v$
for its length. Cycles of the same color are disjoint. Cycles of
different colors meet **exactly** in their common links, including
the endpoints. Indeed any common gap endpoint is a contact whose
link lies in both cycles, and gap interiors have just one color.

For any nonempty vertex set $S$ of $T$ take the symmetric difference
of all $C_v$ with $v\in S$. This retains all their gaps and precisely
the links used once. The result is a disjoint union of simple cycles.
In fact each used contact has either one gap and one link or two gaps.
The edge count is
$$
             \sum_{v\in S}\ell_v-2L|E(T[S])| .                  \tag{1}
$$
It remains critical to prove that this union is connected.

## An induced tree gives one cycle

If $T[S]$ is a tree, including a single vertex, the result is a
simple cycle of length
$$
                 2L+\sum_{v\in S}(\ell_v-2L).                  \tag{2}
$$
Here a parallel pair counts as a cycle. Induct by removing a leaf
and then adding it back. Its cycle meets the previously constructed
cycle exactly in the unique link to its parent. That link was used
once and hence is present. Deleting the common path leaves two
simple paths between its ends with disjoint interiors. Their union
is one simple cycle. Equation (1) proves (2).

Thus one may start with any such tree and independently add a subset
of pairwise nonadjacent outside vertices having just one edge each
into the tree. Each adds $\ell_v-2L$ to the length. This gives
simultaneous choices even when many links run across a single cut
of a base cycle.

For example, let all gaps also have length $L$, a power of two.
Then $\ell_v=2L\deg_T v$. If $T$ is simple and $d$-regular, any
center and $r$ of its neighbors form an induced star, for $0\le r\le d$.
Consequently every value
$$
                     2L\big(d+r(d-1)\big)
$$
is a simple cycle length. For $d=2^j+2$ take $r=2^j-2$.
The parenthesis is $1+(2^j-1)(2^j+1)=2^{2j}$.
This proves the first exclusion.

## A cycle with inconsistent orientations

Give each $C_v$ an arbitrary direction. For an edge $uv$ of $T$
assign bit one if the two directed cycles traverse their common link
in the **same** direction, and zero otherwise. Call a cycle in $T$
inconsistent if its bit sum is odd. Reversing one $C_v$ switches
all incident bits, leaving every cycle sum unchanged. If no cycle
is inconsistent then we can make all bits zero. Indeed make them
zero along spanning trees first. Every remaining edge closes a
cycle with a tree path and must have bit zero.

If $T[S]$ is a simple induced inconsistent cycle, (1) again
represents **one** simple cycle. For each $v$ on the ring erase
the two common links in $C_v$. The two remaining paths connect
opposite ends of the incoming and outgoing links, with head and
tail measured in that cycle's direction. More explicitly one path
joins the head of the incoming link to the tail of the outgoing
link, and the other joins the two unused ends. They have disjoint
interiors and no other intersections with the rest of the ring.
At each step along the ring these paths exchange head and tail.
Passing to the next cycle exchanges them again exactly when the
two directions on the common link disagree. Thus the net change
after one lap exchanges the two starting endpoints exactly when
the sum of the bits is odd. In that case the two paths per cycle
all belong to a single circuit. The degree-two calculation above
then proves simplicity. Adding pendant vertices with a unique edge
into the growing set works exactly as in the tree proof. With one
cycle in $T[S]$ the resulting length is
$$
                      \sum_{v\in S}(\ell_v-2L).                \tag{3}
$$

Suppose now that $T$ is simple and has girth at least six, and
some cycle is inconsistent. Take a shortest inconsistent cycle $K$
of length $k$. It is induced, as a chord splits it into two shorter
cycles with bit sums adding to one modulo two. Moreover every
outside vertex has at most one neighbor on $K$. If it had two,
the two-edge path between them through that vertex would split
$K$ into two cycles, each using one arc of $K$. Each arc has
length at least four by girth, so both cycles would be shorter
than $K$, again with bit sums adding to one.

Here is a weighted criterion. Suppose the red vertices all have
$\ell_v-2L=W$ for the same power of two $W$. For each blue vertex
of degree $b$ require its weight $c_v=\ell_v-2L$ to satisfy
$$
                 0\le c_v\le(b-3)W,\qquad W\mid c_v .
$$
The blue vertices on $K$ have $b-2$ neighbors each outside $K$.
These neighbors are distinct, red and pairwise nonadjacent, and
each has just one edge into $K$. They can all be used as independent
pendant choices. Since $K$ has equally many vertices of each color,
the starting length (3) is
$$
                      P=\sum_{v\text{ blue on } K}(W+c_v).
$$
This is a positive multiple of $W$. The total available increase
is at least $P$, since $(b-2)W\ge W+c_v$ at each blue vertex.
Thus **every** multiple of $W$ in $[P,2P]$ occurs, including the
least power of two at least $P$. The starting length is at least
three by simplicity.

If every link and gap has the same power-of-two length $L$, take
red degree $a=2^j+1$ with $j\ge1$ and blue degrees $b\ge5$
satisfying $a-1\mid b-1$. Then $W=2L(a-1)$ and $c_v=2L(b-1)$.
The required inequality follows from
$(b-3)(a-1)\ge2(b-3)\ge b-1$. This proves the claimed extension
to varying blue degrees.

## Allowing squares in the incidence graph

Let $T$ be simple and regular of degree $d=2^j+1$, $j\ge2$,
with unit links and gaps. Let $\lambda$ bound the number of
common neighbors of any two distinct blue vertices. Suppose
$2\lambda\le d-2$. Take a shortest inconsistent cycle $K$
as before. The chord argument still makes it induced.
Every vertex now has weight $W=2(d-1)$ in (3). If $|K|=4$,
the resulting length is already $4W$.

Otherwise a red vertex off $K$ can meet two blue vertices of
$K$ only at distance two along $K$. If both arcs had length at
least four, its two-edge path would split $K$ into two shorter
cycles of opposite consistency, impossible. Each blue vertex
has at most two blue partners at that distance. For each partner
at least one common red neighbor is already on $K$. Thus at most
$2(\lambda-1)$ of the $d-2$ remaining neighbors are shared
with any other blue vertex of $K$. At least $d-2\lambda\ge2$
private red neighbors remain per blue vertex. All these neighbors
may be added independently. As there are $|K|/2$ blue vertices,
we again attain every multiple of $W$ from $W|K|$ through
$2W|K|$, including a power of two.

## Why an inconsistent cycle is forced in the Hamiltonian case

If all bits can be made zero, orient every gap as in its own directed
cycle. At each contact the two gap directions continue one another,
since the link is traversed oppositely in the two cycles. Hence
the resulting directions follow the base cycle consistently.
The red gap at one end of any link enters that contact and the red
gap at the other end leaves its contact. These two types alternate
around the base. With one base cycle, every link must therefore
join opposite parities of contacts. This proves the second
exclusion for a chord joining equal parities.

For a Hamilton cycle with a perfect matching of chords, if all
chords join opposite parities the cycle plus the matching is a
spanning cubic bipartite subgraph. In the one-deficit minimum this
is impossible. Apply the [parity selection theorem](../boundary011/POLYNOMIAL.md)
to either orientation of its bipartition. The parts have equal size,
each column and row has degree three, and the edge count is three
times the size of either part. We obtain a four-cycle or a uniform
two-edge subdivision of a nonempty simple graph of total deficit
at most one. The latter graph is smaller because a middle vertex
is needed. Order minimality gives a simple dyadic cycle there,
and the distinct subdivision paths lift it to a simple dyadic cycle
of twice the length. Extra edges of the host do not affect this
argument.

## Realizing the incidence hypotheses

Every finite connected simple bipartite $T$ of minimum degree at
least three can occur with unit gaps and links on **one** base
cycle. For each vertex $v$ make a separate cycle of length
$2\deg v$, alternating gaps with prospective links indexed by
its incident edges. For every edge of $T$ we will identify the
two corresponding link edges, pairing their endpoint sets in
one of the two possible ways. Initially all prospective links
are vertex-disjoint, so no identification can merge endpoints
of another prospective link. Gaps cannot become loops since
each joins distinct link labels. Two gaps from different cycles
could become parallel only if those cycles shared two links,
impossible by simplicity of $T$. Within one cycle no vertices
are identified. For the same reason no gap duplicates a link,
whose two endpoints carry the same link label.

Glue along a spanning tree first, adding one vertex cycle at
a time. The gaps together with the still unglued links form
one boundary cycle on the vertices included so far. Each new
gluing splices two such cycles along one link, dropping that
link from the boundary. For each remaining edge of $T$, its
two unglued copies now lie on this same boundary. Erasing them
leaves two paths. Choose the endpoint identification that joins
these paths to each other, preserving a single boundary. At
completion the gaps form one Hamilton cycle, alternating red
and blue because the two gaps at each glued contact are from
opposite parts of $T$. The links form a perfect matching of
chords, and the original alternating cycles recover $T$.

These examples also have inconsistent orientations. Before the
last gluing there is a single boundary containing the two
remaining prospective links. If the final cycles could be
oriented consistently, their directions on the boundary just
before this last step would give a coherent direction around it,
because all earlier identifications would be opposite. To make
the remaining pair opposite would identify the head of each
copy with the tail of the other. This closes each residual path
to itself, contrary to the final choice that joins the two paths.

For the first exclusion use a complete bipartite graph with $d$
vertices per side. For regular examples of the second take the
incidence graph of the projective plane over the field of
$2^j$ elements, $j\ge2$. Its two parts are points and lines,
each vertex has $2^j+1$ neighbors, and two points determine a
unique line, giving connectivity and excluding four-cycles.
The graph is bipartite, hence has girth at least six.

Nothing here forces a Hamilton cycle, a perfect matching of chords,
the indicated degree conditions or high girth of $T$ in general.
Even the many equal-length links in [packet 013](../boundary013/README.md)
need not give equal gap lengths, and an arbitrary choice of links
can leave odd contact counts on individual base cycles.
