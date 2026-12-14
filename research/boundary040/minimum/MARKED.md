# One residue class forces a short path

Let $G$ be finite and simple with distinct poles $x,y$.
Suppose $G+xy$ is 2-connected, adding the edge only if absent.
Call all vertices of degree two in $G$ other than $x,y$ marks.
Assume

* $G$ has no 4-cycle or 8-cycle,
* no two marks have a common neighbor in $G$.

**Theorem.** If all simple $x$–$y$ paths in $G$ agree in
length modulo four or modulo an odd prime, $G$ consists of
one $x$–$y$ path of at most three edges. Equivalently, in
every other case the gcd of the differences of the path
lengths divides two.

Only the two-edge obstruction between marks is needed. It
suffices even to forbid two marks at graph distance two.
Indeed two adjacent marks with a common neighbor form a
triangle whose only possible attachment to the rest of
$G+xy$ is that neighbor. Since neither mark is a pole,
there is a vertex outside the triangle, contradicting
2-connectivity. There is no degree ceiling.

## Suppression

Fix the modulus $g$. The graph $G$ is connected since $xy$
is not a bridge in $G+xy$. Every vertex other than the poles
has degree at least two. Suppress the marks, keeping $x,y$
even when they have degree two. Each resulting edge represents
a path of length one, two or three. A longer one would have
three consecutive marks. There is no loop, since removing
the sole attachment of a returning chain of marks would
disconnect $G+xy$. The paths representing edges have disjoint
interiors. Edges of length greater than one form a matching,
since two incident ones would give two different marks with
a common neighbor.

Every edge of $G$ lies on a simple $x$–$y$ path. For $xy$
itself this is immediate, and for another edge take a simple
cycle containing it and $xy$ in the 2-connected completion,
then open at $xy$. If there are parallel edges after
suppression, their two represented paths can therefore be
interchanged on a terminal path. Their lengths are equal
modulo $g$, hence equal in $\{1,2,3\}$. Parallel unit edges
are excluded by simplicity and parallel longer edges by the
matching property.

Write $S$ for this simple graph with edge lengths. Simple
terminal paths lift to simple terminal paths in $G$ of the
corresponding total lengths. If only $x,y$ remain we are
done. Otherwise $S+xy$ is 2-connected. After deleting any
retained vertex, paths between the others in the original
completion project to paths by replacing traversed chains
by their edges. All vertices other than $x,y$ in $S$ have
degree at least three.

## A minimal region with two boundary vertices

Choose a nonempty set $D$ in $V(S)-\{x,y\}$ of smallest
cardinality with at most two neighbors outside $D$.
Such a set exists by taking all interior vertices. There are
exactly two neighbors $p,q$ by 2-connectivity of $S+xy$.
At least two vertices lie in $D$ by the degree bound.

Take the induced graph of $S$ on $D\cup\{p,q\}$, omitting
any edge $pq$, and call it $H$. The simple graph $J=H+pq$
is 3-connected. In fact, after deleting at most two vertices,
any disconnection would leave a component missing both poles
$p,q$ since any surviving poles are together. Its vertices
form a nonempty subset of $D$ with at most the deleted vertices
as outside neighbors in $S$. This subset is proper, since a
separated component comprising all of $D$ would leave some
surviving adjacent pole, or would comprise the entire remainder.
This contradicts minimality.

All simple $p$–$q$ paths in $H$ have total lengths congruent
modulo $g$. To see this, take any terminal path in $S$ visiting
$D$, available by the edge observation before suppression.
It must enter through one pole and exit through the other,
and it cannot enter twice. Keep the two exterior sections
and substitute any simple $p$–$q$ path of $H$ in the required
direction. Expanding the result gives a simple $x$–$y$ path
in $G$. The two exterior costs are fixed.

## Reversible edges force a forbidden cycle

Apply the [reversible-edge theorem](../../boundary034/rotations/README.md)
to $J$ with edge $pq$ deleted. An edge of $H$ is reversible
if it can be traversed in either direction on simple paths
from $p$ to $q$. For each reversible edge $f$ that theorem
gives four such paths whose first two incidence vectors
minus the other two sum to twice the vector of $f$. Taking
the scalar product with the edge lengths yields
$$
                          2\,\ell(f)\equiv0\pmod g.
$$
Also every interior vertex has a reversible edge, since
at most one rigid edge enters and at most one leaves, and
its degree is at least three. Thus $g$ is four or three,
and the reversible edges have length two or three,
respectively. These edges are a matching covering exactly
the interior vertices. No edge at a pole can be reversible.
Every other edge has unit length, since it has an interior
end already incident to a long edge.

The [mandatory component result](../../boundary034/rotations/README.md#mandatory-components-and-the-two-edge-cuts)
now gives a chain of layers from $p$ to $q$, each interior
layer a pair of vertices joined by one reversible edge.
There is at least one such layer. The first two vertices
are both adjacent to $p$, the last two both adjacent to $q$,
and consecutive interior layers are joined by two edges
constituting a matching. Indeed all links go between
consecutive layers, at least two cross every cut by
2-connectivity of $H$, and an interior vertex has at most
one rigid edge in either direction.

For $g=4$ the first long edge and the two edges to $p$
expand to a 4-cycle. For $g=3$ any two consecutive interior
layers give an 8-cycle using their two length-three edges
and the two unit links. With just one interior layer its two
vertices and $p,q$ already form a 4-cycle of unit edges.
All expansions are simple because the represented chains
have disjoint interiors and meet the retained vertices only
at their ends. This proves the theorem.
