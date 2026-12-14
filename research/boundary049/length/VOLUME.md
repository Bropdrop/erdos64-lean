# How much space a surviving ordered minor costs

Let $Q$ be a finite simple **cubic 3-connected** graph
containing a [three-rail diagram](README.md) with $n$ columns
and all arm and gap lengths at most five. We do not require
a restriction on three-edge cuts. If $Q$ is dyadic-free,
then for large $n$,
$$
             |V(Q)|=\Omega(n^2\log\log\log n).                \tag{1}
$$
Thus cubic completion costs more than quadratic order in the
number of ordered tripods, even if one chooses their extra
contacts arbitrarily. The assertion concerns the number of
columns **after** ordering, and assumes the specified bounds
on actual lengths.

By the [arithmetic theorem](README.md) the diagram contains
a band of $m=\Omega(n)$ consecutive columns in which all
individual arm and rail segment lengths are equal to one
$p\in\{3,5\}$. We work only with this band. The argument also
gives (1) directly for a uniform band of any fixed odd prime
length $p$ with $2$ generating the nonzero residues modulo
$p$, with a constant depending on $p$.

## The external components

Delete the edges of the band and its vertices of degree
three within the band. Keep the band vertices of band degree
two as leaves. Thus the remaining graph $H$ has maximum
degree three. Its leaves are the internal subdivision points
and the six extreme rail points. Give all leaves on the same
arm a common color private to that arm. Give every other leaf
color zero.

For every arm at least one of its $p-1$ leaves belongs to a
component with two or more colors. Indeed in $Q$ delete the
two branch vertices at the ends of the arm. From an interior
point of the arm one can still reach a band vertex not on
it, by 3-connectivity. Up to the first such contact take the
part after the final visit to the arm. This runs in $H$,
since the only edges of the band leaving its arm interior
would have to reach one of the two deleted ends first.
Its endpoints have different colors.

## Counting short connections

Let $\beta=2^{-p-20}$ and put
$r=\lfloor\beta m/(16p)\rfloor$. Call an arm close if some
leaf of its color reaches another color in $H$ by a path of
length at most $r$. If there are $k$ close arms, keep one
such path for each and take their union. It has at most $kr$
edges. Every component of this union has at least two colors.
Only the chosen terminal leaves need be counted below, and
each nonzero color occurs at most $p-1$ times.

Take a spanning tree of each component. In it one can pair
terminals of different colors by vertex-disjoint paths with
at least one pair per $4p$ nonzero terminals in total.
Root the tree arbitrarily. Choose a deepest node whose
descendant subtree has two different terminal colors.
Join two terminals of different colors in that subtree and
remove the entire subtree. Each child subtree was
monochromatic or empty of terminals, so at most
$3(p-1)+1$ nonzero terminals were removed. The remainder
is again a rooted tree or empty. When finished at most
$p-1$ nonzero terminals remain, which can be charged to
the first pair since the original component was mixed.
This proves the stated count, even if a component is just
one edge.

We obtain at least $k/(4p)$ disjoint paths. At most
$kr/(\beta m)\le k/(16p)$ of them can be longer than
$\beta m$. At most six meet extreme rail points. Every
other one is an ear of the kind counted by the
[packing theorem](EARS.md), since the internal vertices
of a leaf-to-leaf path in $H$ are outside the band and
different colors imply an arm endpoint and a different
underlying edge at the other end. It follows that
$k=O_p(1)$.

## Disjoint balls around the other arms

For each arm which is not close choose a leaf of its color
in a mixed component as above. The corresponding balls in
$H$ of radius $\lfloor r/3\rfloor$ are disjoint. An
intersection would put different colors within distance
$r$. Each chosen center has eccentricity greater than $r$
in its component and its ball contains at most $p-1$ leaves,
all of the same color.

Already the nonempty distance layers give the elementary
lower bound $\Omega_p(m^2)$. For the stronger estimate,
each component is a connected dyadic-free subgraph of the
3-connected graph $Q$, and only leaves can have lost edges.
Apply [the layered volume estimate (1a)](../../boundary044/expansion/DIAMETER.md)
to the first $\lfloor r/3\rfloor+1$ distance layers of
each chosen component, with its own center. There are at
most $p-1$ exceptional vertices in these layers. The
individual balls therefore cost
$\Omega_p(m\log\log\log m)$ vertices each. There are
$3m-O_p(1)$ disjoint balls, proving (1).
