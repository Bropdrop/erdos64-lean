# Many different bounded neighborhoods are necessary

Fix integers $\Delta\ge3$ and $t\ge1$. There exist $r,N$
and $\epsilon>0$ such that in any dyadic-free finite simple
3-connected graph of maximum degree at most $\Delta$ and
order $n\ge N$, **any $t$ rooted radius-$r$ ball types together
cover at most $(1-\epsilon)n$ vertices**. Balls include all
edges induced by their vertices. In particular all sufficiently
large such 3-connected graphs with at most $t$ vertex orbits
have a dyadic cycle, with the size threshold allowed to depend
on $t,\Delta$.

The same necessary diversity of neighborhoods holds for the
[selected $K=J-e$](../../boundary039/pairs/REDUCTION.md)
of maximum degree at most $\Delta$. In this version the balls
are taken in $K$. The argument also works for dyadic-free members of any uniformly
vertex-hyperfinite family of connected graphs of bounded
degree that can be made 3-connected by adding $o(n)$ edges.
Here uniform hyperfiniteness means that for each $\delta>0$
deleting at most $\delta n$ vertices suffices to leave pieces
of bounded order independently of $n$.

## A finite list of infinite graphs

Otherwise take a sequence of connected dyadic-free graphs
with orders tending to infinity, with at most $t$ radius-$i$
types covering more than $1-1/i$ of the vertices in graph $i$.
For the first two settings uniform hyperfiniteness follows
from [the splitting theorem](../recursive/README.md).
By diagonal selection, the fractions of vertices of each
fixed rooted ball type converge along a subsequence. There
are finitely many possibilities at any fixed radius. At
each radius the limiting fractions sum to one and at most $t$
are positive, since smaller balls are obtained by restriction.

Restriction maps the positive types onto the positive types
of the preceding radius. Thus their numbers stabilize at
some $m\le t$, and from then on each positive type has
exactly one positive extension by one radius. As in the
[transitive case](README.md), the $m$ chains of positive
types give at most $m$ rooted infinite connected locally
finite graphs. Infinitude follows since a finite connected
limit would display all its vertices and no external neighbor
in a fixed ball, impossible in the growing connected graphs.
Every resulting graph is dyadic-free.

In each such graph $G$, rerooting at any vertex $v$ again
gives one of the listed rooted graphs up to isomorphism.
Indeed if $v$ lies at distance $b$ from the initial root,
its radius-$a$ type occurs at every realization of the
initial radius-$(a+b)$ type. Each occurrence of the former
can be charged at most the maximum order of a radius-$b$
ball, a constant independent of the finite graph. Hence
the new type also has positive limiting fraction for every
$a$. Isomorphisms at all radii give a rooted isomorphism
by diagonal selection. In particular $G$ has at most $t$
vertex orbits.

No nonempty finite set of $G$ has at most two outside
neighbors. Such a pattern, with every neighbor included,
would occur in a fixed-radius ball of positive limiting
frequency, hence in a ball avoiding the endpoints of all
the added edges, since they affect only $o(n)$ balls of
this radius. This contradicts 3-connectivity after the
additions, since there are vertices outside the pattern.
In particular $G$ has minimum degree at least three.

## At least one limit is amenable

Fix $0<\delta<1/2$. Split the finite graphs by deleting at
most $\delta n$ vertices, leaving components of size at most
$s=s(\delta)$. Their boundary orders sum to at most
$\Delta\delta n$. At least $(1-\delta)n/2$ vertices therefore
belong to components $A$ with
$$
            |\partial A|\le 2\Delta\delta |A|/(1-\delta).
$$
Membership in **some** connected set of order at most $s$
with this inequality can be seen in a radius-$(s+1)$ ball.
Thus some positive type witnesses it. Taking $\delta$
tending to zero, one of the finitely many resulting
graphs $G$ has arbitrarily good such ratios. Fix it.
The [end count](ENDS.md) gives at most two ends.

If $G$ stays connected after any two deletions, use the
[finite detour families](README.md#uniform-detours-and-the-finite-cycle)
at one representative of each vertex orbit. The common
length bound exists since there are finitely many orbits.
The same application of the [local connectivity theorem](../corridor/README.md)
inside a finite ball gives the desired contradiction.

## Nested two-vertex cuts

Any cut $S$ of size at most two must leave exactly two
components, both infinite, by the finite-set condition and
the end count. There are then two ends. Take a smallest
such cut and write $L,R$ for its left and right components.
Each vertex of $S$ touches both sides by minimality.

An automorphism $\tau$ preserving both ends carries $S$
strictly inside $R$, arbitrarily far from $S$. Indeed the
subgroup fixing both ends has index at most two and thus
finitely many vertex orbits. Each of these orbits is within
uniformly bounded distance of every vertex, by the connected
orbit graph argument in [the end count](ENDS.md). Take a
vertex of $R$ far from $S$, bring a fixed member of $S$
within this uniform distance, and use the finite diameter
of $S$ in the graph to carry all of $S$ into $R$.

Then $L\cup S\subseteq\tau L$, by connectedness and the
left end. Also $\tau R\subseteq R$. The successive cuts
$S_i=\tau^i S$ are disjoint and ordered, with nested sides.
Between any two such cuts there are only finitely many
vertices, meaning those on the right of the earlier cut
and left of the later one. Otherwise removing both cuts
would give a third infinite component, since deleting a
nonempty finite set leaves only finitely many components.
There are no edges from this middle to the exterior except
through the two cuts. A cut vertex would now contradict the
finite-set condition by taking the middle between $S_0$
and $S_2$, which contains $S_1$.

Thus the cuts are pairs and there is no cut vertex.
Use $S_0,S_3,S_6,\ldots$ as boundaries of consecutive
finite pieces. Each piece is induced on its two boundaries
and the middle. These pieces have equal finite order, share
only consecutive boundaries and have at least four interior
vertices from the two skipped cuts. Adding a clique on the
four boundary vertices makes each piece 3-connected.
Indeed after any two deletions each remaining component
in the original piece contains a surviving boundary vertex.
Otherwise a nonempty finite component has at most two
outside neighbors in $G$.

There are two vertex-disjoint paths from left to right in
each original piece. Even after one deletion some path in
$G$ joins the surviving boundary sets. Stop at its first
right vertex and start at the last left vertex before it.
This segment stays in the piece by separation. Apply finite
Menger with terminal deletions allowed. Omit the possible edges
within each boundary pair so that adjacent pieces share
only vertices. A two-path linkage uses no such edge, since
the two vertices of each pair belong to different paths.
Clique completion restores all the omitted edges. The
hypotheses of [the chain theorem](../../boundary036/path/README.md)
now hold on arbitrarily long finite chains with uniformly
bounded linkage lengths, impossible in a dyadic-free graph.
The clique edges were used only to check a hypothesis.
The resulting cycle uses actual edges throughout.
