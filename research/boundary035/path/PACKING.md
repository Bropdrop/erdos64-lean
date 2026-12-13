# Chord density and actual path differences

Start with a finite simple path and add a matching of $C$ chords.
Let $U$ be the number of path vertices missed by the matching.
Suppose the resulting graph has no four-cycle. No other edges
are needed here. Terminal paths are simple paths between the
original two ends.

**Packing theorem.** If all terminal path lengths are congruent
modulo some integer $g>2$, then
$$
                            U\ge 2C/3, \qquad U\ge C\quad\text{if there is no eight-cycle either}.
$$
Consequently, if the matching covers **more than three quarters**
of the vertices (in particular, more than four fifths), the
terminal lengths are nonconstant and the gcd of their differences
divides two. With no eight-cycle the same conclusion follows
above two thirds. This implication is local.
Paths constructed in a subinterval using only its own vertices
can be spliced into the original path, so independent applications
on disjoint intervals require no signed choices.

## A forest of spans

Make a graph on the chords, joining two exactly when their endpoints
interlace in the path order. For each connected component use as
its span the interval between its first and last endpoints. A gap
of the component runs from one of its endpoints to the next endpoint
of that same component.

The spans are nested or disjoint. Indeed a chord outside a component
cannot cross any of its chords. If it encloses any endpoint of the
component it encloses both endpoints of the corresponding chord.
By crossing connectivity it then encloses the whole component.
Otherwise it lies in one open gap or entirely to one side. A chord
in an open gap can only cross other outside chords lying in that
same open gap. Therefore every strictly nested component lies entirely
in one open gap of the enclosing one.

Use the containment forest, with maximal proper subspans as children.
Write $k$ for the number of chords in a given component.

## A connected family of at least two chords

Fix a component with $k\ge2$. Compress its gaps to edges, ignoring
all other chords and keeping the $2k$ endpoints in order. Give
the gap edges their original positive lengths as weights, and
the $k$ chords weight one. Let $x,y$ be the first and last
endpoints. Every simple $x$–$y$ path here expands to a simple
path in the span. Entire gaps have disjoint interiors, and
prefix and suffix outside the span can be kept. Thus the weights
of these paths are congruent modulo $g$.

Adding the edge $xy$ gives a simple cubic 3-vertex-connected
graph $J$. Indeed every chord crosses another, so none joins
consecutive points in the cyclic order. The outer cycle prevents
a cut vertex or a cut consisting of two consecutive vertices.
A separating pair would split the cycle into two nonempty open
arcs with no matching edge between them. Each chord is then
contained in one of the closed arcs. A chord joining the two
poles would cross none, and chords in distinct closed arcs
cannot cross. Both arcs contain chord endpoints, contradicting
crossing connectivity.

Apply the [reversible-edge theorem](../../boundary034/rotations/README.md)
to $J-xy$. The four-path identity implies that **twice the weight
of every reversible edge vanishes modulo $g$**. Thus every chord
is rigid. Consequently every interior reversible component is a
consecutive interval of endpoints joined by reversible gaps. By
the same theorem each boundary between successive components
(including the terminal singletons) has exactly two edges, with
no edges skipping a component. One of the two is the gap between
the intervals and the other must be a chord. Each interior
component therefore has exactly two chord incidences with the
outside, one at each boundary.

No chord can have both ends in such an interval. Otherwise using
the chord on the original path would replace a sum of reversible
gap weights by one. Twice that sum is zero modulo $g$, whereas
twice one is nonzero. As every vertex has a chord, each interior
component therefore has **exactly two vertices**.

Write $q_1,\ldots,q_{k-1}$ for the lengths of the reversible
gaps inside these pairs. Set $q_0=q_k=0$. Denote by $z_i$ the
gap length on the boundary between components $i$ and $i+1$,
numbered from the initial singleton as component zero. Then
$$
          2q_i\equiv0,\qquad z_i\equiv 1+q_i+q_{i+1}
                            \pmod g .
$$
For the second congruence compare the original path to the
path using the chord at that boundary instead of the gap.
The two crossing edges at that cut attach to different vertices
of each incident pair, by the matching property of the cut
from the reversible-edge theorem (at a terminal cut this follows
from simplicity). Thus the chord replaces precisely the three
indicated gaps, dropping a zero at either terminal. Negating a
$q$ does not change its residue.

## Paying for the components

Assign a value $p=2$ to a singleton component and also to a
component with $k=3$ when $g=3$. Assign $p=3$ to all others.
A gap costs the sum of the values of the children in its open
interior plus the number of uncovered vertices in that interior.
A gap of length $L$ with no child costs $L-1$, and a gap with a
child costs at least two. Charge each component the total cost
of its gaps **minus its own value**.

We use the following observation about a gap costing exactly
two. It has length three or contains a single child of value
two and no uncovered vertices. In the latter case its length
is the span of that child plus two. A singleton child has span
congruent to one, by the chord shortcut. A child of the other
type has span congruent to zero modulo three, since its two
$q$ gaps vanish and its three $z$ gaps are one modulo three.
Thus a gap costing two always has length congruent to three,
except possibly to two when $g=3$.

For a singleton the span is at least four by the shortcut.
Its one gap costs at least three. Indeed if the cost were two
it would have a child as above, but a span congruent to one
cannot be congruent to three modulo $g>2$ or two modulo three.
Its charge is therefore at least one.

For $k\ge2$ consider the following cases.

* If some $q_i$ is nonzero modulo $g$, there are at least two
  residue changes in $q_0,\ldots,q_k$. At each change $g$ is
  even and the corresponding $z_i$ is congruent to $1+g/2$,
  hence has length at least three and costs at least two.
  Each actual reversible gap has length at least two and costs
  at least one. Thus the charge is at least $(k-1)+4-3=k$.
* Suppose all $q_i$ vanish modulo $g$. For $k=2$, the two
  outer gaps cannot both have length one, since they and the
  two interlacing chords would give a four-cycle. A nonunit
  outer gap has length at least four, congruent to one, so
  costs at least three by the observation. The reversible
  gap has length at least three and costs at least two.
  The charge is at least two.
* Still with all $q_i$ vanishing, take $k\ge3$. For $g\ge4$
  each actual reversible gap costs at least three, since its
  length is at least four and cannot be three modulo $g$.
  The charge is at least $3(k-1)-3\ge k$. For $g=3$ each
  costs at least two. This gives charge at least two for
  $k=3$ and at least $2(k-1)-3$ for $k\ge4$. These bounds
  are at least $2k/3$, and at least $k$ for $k\ge5$.

In the last case with $g=3$, if eight-cycles are forbidden,
we gain at least one further unit over the gap bound $2(k-1)$.
Otherwise the first two reversible gaps each cost two, so
both admit a route of length three. Use the original gap if
it has length three, and otherwise use the singleton child's
chord between the two end edges. The other possible child
would give length two modulo three and cannot occur. The
intervening rigid gap costs zero, hence has length one.
Together with the chord across this boundary the two routes
and intervening edge give a simple eight-cycle. This extra
unit makes the charge at least $k$ also for $k=3,4$.

The sum of charges equals the number of uncovered vertices
inside root spans minus the values of the roots, since each
nonroot value cancels. It is at most $U$ and at least $2C/3$,
or at least $C$ with no eight-cycle. This proves the theorem.
