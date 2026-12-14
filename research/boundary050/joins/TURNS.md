# Compatible turns at vertices of unbounded degree

Use [the factor quotient](EXCESS.md). Take **any** connected
spanning even subgraph $J$ on at least two vertices of that quotient.
Such a subgraph exists by the two-tree construction. Its link ends
at each retained cycle have distinct sites, cyclically ordered by
the cycle. We impose no degree bound, including at $z$ if present.

Call a retained vertex heavy if $d_J(v)\ge6$, and let $X$ be their
set. For $Y\subseteq X$ put
$$
    k(Y)=c(J-Y)+e_J(Y),\qquad
    L=\max_{Y\subseteq X}\big(k(Y)-|Y|\big),
$$
where $c$ counts connected components including isolates, with zero
for the empty graph, and $e_J(Y)$ counts links internal to $Y$.
Equivalently subdivide each link once before counting components
after deleting $Y$. In particular $L\ge1$.

**Routing theorem.** The links of $J$ can be used exactly once
in at most $L$ circuits, using disjoint simple arcs along every
retained cycle. At $z$ unrestricted transitions are allowed. Without
$z$ this gives at most $L$ vertex-disjoint simple cycles of $Q[U]$
meeting **every** factor cycle. With $z$, opening there and breaking
one edge per remaining circuit gives at most $L+d_J(z)/2$ disjoint
simple paths meeting every retained cycle.

In particular $k(Y)\le |Y|+1$ for every such $Y$ suffices for a
single circuit even with arbitrarily large degrees. For example,
when heavy vertices are independent it suffices that removing any
subset of them leaves at most one more component than the number
removed. None of the choices require a particular cyclic order at
the vertices.

## Selecting the turns together

At each retained vertex with $2r$ ends the two alternate matchings
of consecutive ends in cyclic order are allowed. Each uses disjoint
arcs of the original cycle. For $r=1$ the same pair can use either
arc. For $r>1$ specifying **one** consecutive pair determines the
matching containing it.

Subdivide each link of $J$ once. Delete $X$ but retain the new
subdivision sites. There are $n=k(X)$ components. Each heavy vertex
offers a list of edges on these $n$ components, one for each pair
of consecutive ends, joining the components of the two incident
subdivision sites. Loops are harmless. The entire list connects
all components incident to that vertex, since it goes around one
cyclic ordering. For $W\subseteq X$ the union of all lists in $W$
therefore has $k(X-W)$ components, exactly as on putting back the
vertices in $W$. The subdivision sites make this true even for a
link between two heavy vertices.

Choose a forest of maximum size on the $n$ components using at
most one offered edge per list. Its size is
$$
     \min_{W\subseteq X}
        \big(n-k(X-W)+|X-W|\big)=n-L.
$$
Indeed the rank of the incidence columns offered in $W$ is
$n-k(X-W)$. Each other list contributes at most one. Conversely
adjoin to every list the same $|X|-(n-L)$ new independent columns
in a separate coordinate space. This number is nonnegative by
$Y=X$ in the maximum. The displayed minimum guarantees the
dimension condition for each nonempty subfamily in [Rado's
theorem](../hyper/RED.md#assigning-a-resource-to-either-tree).
Discarding the new columns leaves the required forest.

At each chosen vertex use the matching containing its specified
pair, and choose either matching at all other heavy vertices.
After making these transitions the remaining network has at most
$L$ connected components, since it contains the forest connections.
Formally each turn links two subdivision sites, restoring their lost
incidences. All degrees are even. In each component take an Euler
circuit. At every remaining retained vertex with four ends the two
choices allow a pairing different from that given by the outside
segments, so one can keep a single circuit, exactly as in the
[finite routing test](EXCESS.md#a-finite-routing-test-with-no-bound-on-the-cycle-sizes).
The two-end case is automatic. Replace all turns by their disjoint
arcs and undo the link subdivisions. This gives the claimed actual
cycles or paths. Their lengths use the actual links and arcs.
No power of two is implied by the order of a quotient circuit.

## Two further controls

One can process a vertex of arbitrarily high even degree at no
cost when removing it in the current component leaves at most **two**
pieces. Count pieces after link subdivision as above, allowing
earlier transitions. Indeed the union of the two matching lists
connects all the pieces, so one matching must join the two when
there are two. More generally for $h$ pieces the sum of the two
graphic ranks is at least $h-1$. The better choice increases
component count by at most $\lfloor(h-1)/2\rfloor$. After such
choices the forest test can be run on the remaining vertices,
component by component. Subdivision sites on links already joined
by transitions can simply be kept as degree-two sites.

There is also a bound where internal edges of $X$ are immaterial.
Consider the components of **ordinary** $J-X$ that contain retained
vertices. For *any* matching choices at the heavy vertices, each
of those components stays in a single circuit after the Euler step.
Different components may even end up on the same circuit. Therefore
any $p$ of them can be covered by at most $p+d_J(z)/2$ disjoint
paths after opening. This conclusion only counts the retained
vertices of the chosen components.

## A necessary obstruction for every $J$

On the dyadic-free sequences of the [excess theorem](EXCESS.md),
every choice of factor as there and every $J$ must have
$$
               \max_{Y\subseteq X}\big(c(J-Y)+e_J(Y)-|Y|\big)
                         =\Omega(m).
$$
Otherwise we would have $o(m)$ paths meeting $\Omega(m)$
distinct cycles, since $d_J(z)=o(m)$. This contradicts
[the path bound](../../boundary048/local/CORES.md#a-uniform-bound-on-passage-coverage).
Furthermore, any $o(m)$ ordinary components of $J-X$ contain
$o(m)$ retained vertices altogether by the second control. In
a two-tree construction at least half the quotient vertices
have selected degree at most four, since the average is below
four and the minimum is two. So here $J-X$ itself has linearly
many components, even ignoring all links internal to $X$.

The condition for one circuit is sufficient. A large maximum can
overcount obstructions because **one** chosen turn fixes a whole
matching, which can supply further connections beyond the forest.
Exploiting those additional connections or altering $J$ to avoid
the large maximum remains open.
