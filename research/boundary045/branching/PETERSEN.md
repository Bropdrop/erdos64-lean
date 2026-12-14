# A power across many of the missing children

Consider the [sparse construction](../../boundary044/tests/SPARSE.md).
A passage without an endpoint inside a cell always loses
a child out of nine. We show that even if the bottom pieces
are varied arbitrarily at bounded order and we ignore their
internal cycles, the branching supplies enough variation to
hit a power. The argument allows different depths.

## The family

Use a finite rooted tree. Each internal node has nine children
indexed by the vertices of $Q-v$, where $Q$ is a Petersen graph
and $v$ is any vertex. A leaf is either a singleton or a finite
simple graph of order at most $b$ with three distinct ports of
degree two, such that adjoining one new vertex adjacent to just
the three ports gives a 3-connected graph. Take $b\ge1$.
All other leaf vertices have degree at least three and may
have larger degree.

At an internal node replace each vertex of $Q-v$ by its child,
assigning the three incidences in $Q$ bijectively to the child's
ports, in arbitrary order. For a singleton use the same vertex
for all three incidences. Each edge not incident with $v$ adds
one edge between the assigned vertices of different children.
The three unused incidences towards $v$ designate the ports
of the parent. Use disjoint vertices in all replacements.

Each resulting nonleaf has three distinct degree-two ports
and 3-connected completion. Indeed the Petersen graph is
3-connected, as checked in [the control](../../boundary044/tests/SPARSE.md).
To replace a cubic vertex by a nonsingleton child, remove it
and the child's added center from their respective 3-connected
graphs, and match their three neighbors. With at most one
deletion per side, both sides remain connected and some
matching edge survives. With two deletions on one side every
remaining component there contains a surviving neighbor of
the removed vertex, by connectivity before removing it.
The other side joins the components. This proof permits high
degrees away from the two vertices being removed.

**Theorem.** Measure depth from the root, at zero. Suppose
the minimum and maximum leaf depths are $h,H$. If an integer
$j$ satisfies
$$
  1\le j<h,\qquad
  8^{h-j}\ge3b\,4^{H-j},\qquad
  4^{j-1}\ge14\left(b\,9^{H-j}\right)^2,                    \tag{1}
$$
the root graph contains a simple dyadic cycle. In fact either
a depth-$j$ cell already has a 4- or 8-cycle, or there is
a dyadic cycle meeting at least $4^{j-1}$ distinct cells at
that depth.

In particular it suffices that $H\le26h/25$ and $h$ be
sufficiently large in terms of $b$. Take $j=\lfloor4h/5\rfloor$.
In the first comparison the exponential growth rates on
the two sides in base two are at least $3/5$ and at most
$12/25$ respectively, ignoring constants. In the second
they are $8/5$ and at most $(12/25)\log_2 9<8/5$.
This includes **every** sufficiently deep equal-height
example with a fixed bound on the leaf orders. Nothing
requires identical leaf graphs or compatible labellings
across generations.

## The two scales

Use the two pentagons $a_i,b_i$ of the Petersen graph
in steps of one and two, with edges $a_i b_i$, indexed
modulo five. For any choice of $v$ and any two neighbors
of it, a simple path between them in $Q-v$ has at least
four vertices by girth five. There are paths of orders
four and eight for each choice. To check this take $v=a_0$
and the pair $a_1,a_4$. Use
$$
  a_1 a_2 a_3 a_4,\qquad
  a_1 a_2 a_3 b_3 b_0 b_2 b_4 a_4 .
$$
The reduction uses the description of the Petersen graph
by disjoint pairs from a five-set. Explicitly label $a_i$
by $\{2i,2i+1\}$ and $b_i$ by $\{2i+2,2i+4\}$ modulo five.
Disjointness gives exactly the stated edges, and permutations
of the five-set act transitively on a vertex with a selected
pair of its neighbors. Girth five follows since three
disjoint pairs need six elements and two different pairs
have at most one common disjoint pair.

Cut the construction at level $j$, calling its cells pieces.
Each has order at most $B=b\,9^{H-j}$. Every turn between two
of its ports admits a passage of order at most $b\,4^{H-j}$
and another of order at least $8^{h-j}$. To see this, choose
the four-vertex route at every internal node in the first
construction and the eight-vertex route in the second. At a
bottom leaf take any simple passage, or the singleton.
Each projected route uses each selected child once. The
parent order of a passage is exactly the sum of the orders
of the child passages. Thus the **maximum is at least three
times the minimum** for every turn of every piece.

## A long circuit with the correct parity

Above the pieces, temporarily represent each piece by a
single vertex. The graph obtained has a theta, three internally
disjoint paths with common distinct ends, such that each
of its three cycles visits at least $4^{j-1}$ piece vertices.
Start with a theta in the root $Q-v$, for instance two
different cycles sharing a path obtained by adding an ear
to a cycle. This graph is 2-connected and is not itself a
cycle, so such an ear exists, possibly a chord.

Expand internal vertices of each theta path by simple passages.
At the two branch points use a minimal tree joining the
three attachment positions. Such a tree has a unique junction
for the three pairwise paths, possibly one of the attachment
positions. This expands a theta to a theta. Each cycle uses
at least one internal vertex of an original theta path,
since the original graph is simple. Its passage through
that vertex expands down $j-1$ generations into at least
$4^{j-1}$ distinct piece vertices by the girth observation
and disjointness. For $j=1$ no expansion is needed.

Use the same theta construction once more in the actual
pieces. One of the three cycles has even length, since two
of the three paths have the same parity. Fix its projected
circuit. The branch trees are no longer constraints on
future choices. The circuit visits every chosen piece
exactly once, so the passage for its specified pair may
now be changed independently in each such piece.

Unless there is already a 4- or 8-cycle in a piece, the
[marked terminal lemma](../../boundary040/minimum/MARKED.md)
gives gcd one or two for the differences at each turn.
The center completion is 3-connected, so each piece is
2-connected, and there is only one degree-two vertex
apart from the chosen poles. For the circuit of $m$ pieces
write $a,c$ for the sums of their minimum and maximum
passage orders. Then $m\ge14B^2$ and
$$
                     c\ge3a\ge 2a+14B^2 .
$$
The [finite lifting lemma](../average/LIFT.md) therefore
produces the required cycle. Every assignment is a simple
cycle in the original construction, because the circuit
uses distinct pieces and only the two specified ports of
each for its joining edges.

This addresses repeated loss of a child at every scale in
this particular construction. Arbitrary three-edge cut
trees need not admit a level with the uniform inequalities
in (1).
