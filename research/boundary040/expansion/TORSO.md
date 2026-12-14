# A large 3-connected part with short edge replacements

Use the [diameter and pruning estimates](README.md). Let $F$ be
an induced graph on $N=n-o(n)$ vertices of vertex expansion
at least $\beta=1/(64D)$, where $D=\exp(10^{-6}\sqrt{\log n})$.
We use no connectivity assumption beyond expansion in this file.
Put $M=\lfloor 2/\beta\rfloor$.

## Removing small sides

There is a vertex set $V_*$ of order at least $\beta N/4$
with the following properties.

* Each component of $F-V_*$ has at most $M$ vertices and
  at most two neighbors in $V_*$.
* The **torso** $J$ on $V_*$ keeps the actual edges of
  $F[V_*]$ and joins the two neighbors of each component
  having two. Ignore repeated edges. Then $J$ is 3-connected
  and has vertex expansion at least $\beta/2$.
* For each $S\subset V(F)$, $|S|\le2$, **all** of $V_*-S$
  belongs to the large component of $F-S$.

Start with all vertices retained and maintain the first
property. At any stage where it holds there must be at least
$\beta N/4$ retained vertices. Otherwise a union of omitted
components has size between $N/4$ and $N/2$, by accumulating
components of size at most $M$. Its neighborhood is too small.

For $S$ a subset of the retained vertices, the components
of the current torso minus $S$ are exactly the nonempty
traces of the components of $F-S$ on the surviving retained
vertices. Indeed excursions into an omitted component can be
replaced by its edge or dropped if they return to the same
vertex. Conversely every added edge can be expanded to a
path inside its component.

If some $S$ of at most two retained vertices disconnects
the torso, the large component of $F-S$ contains retained
vertices, since a component without any has order at most
$M$. Drop all retained vertices in the other components
of $F-S$, keeping $S$. Each of these other components has
size at most $M$ and boundary contained in $S$. Old omitted
components in the large component are unchanged. Thus the
first property persists. The order strictly decreases, and
at termination the torso is 3-connected.

For expansion in the final torso, let $A$ have size at most
half its order and let $S=N_J(A)$. If $A$ has no remaining
opposite side then $|S|\ge|A|$. Otherwise take in $F-S$ the
union of components meeting $A$. Its trace is exactly $A$.
If the union has size at most $N/2$, then $|S|\ge\beta|A|$.
If larger, apply expansion to the complementary side of
$F-S$, of size at least $|A|-|S|$. Thus $|S|\ge\beta|A|/(1+\beta)\ge\beta|A|/2$.

For the last property allow $S$ to include omitted vertices.
Deleting an omitted vertex can destroy the use of at most
one torso edge. After deleting $s$ retained vertices, $s\le2$,
the surviving torso is $(3-s)$-connected, so removing at
most $2-s$ edges still leaves it connected by the usual
edge-connectivity inequality. Thus all surviving torso
vertices are together in $F-S$. Their number exceeds $M$,
so they are in the large component.

## A short cycle avoiding a small exceptional set

Assume at most $n/D^{35}$ vertices of $F$ are exceptional.
On $J$ flag the exceptional torso vertices and the at most
two neighbors of every omitted component containing an
exceptional vertex. We can find an induced cycle $Y$ of
$J$ on at most $D^{10}$ vertices, avoiding all flags, with
$J-V(Y)$ connected.

Indeed use the [short cycle argument](PRODUCTION.md#avoiding-small-separated-sets)
in $J$ with expansion parameter $\eta=\beta/2$ and
$L=\lceil D^6\rceil$. The deletion and pruning estimates
work unchanged for its order $N_*\ge\beta N/4$ in place
of $N$, using $\log N_*\le\log n$ and deletions
$o(\eta N_*)$. Reserve a connected set of order
$\lfloor L/\eta\rfloor+1$ around each flag. Their union has
order at most $2(n/D^{35})(L/\eta+1)=o(\eta N_*)$.
Prune after excluding it. The result has order $(1-o(1))N_*$
and expansion at least $\eta/8$, so it has a cycle by the
tree centroid argument. A shortest cycle $C$ there has
length at most twice its diameter plus one, at most $L$.
Each reserved set lies in the large component of $J-V(C)$
by its size.

In the remaining at most $L+L/\eta$ vertices, choose
a cycle $Y$ maximizing the component containing that large
component after deletion of $Y$, breaking ties by shortest
length. The [arc replacement argument](PRODUCTION.md#a-cycle-with-access-at-every-position)
applies directly by 3-connectivity of $J$. Thus $Y$ has
the claimed properties, and each of its positions has
a neighbor in $J-V(Y)$.

## What each edge represents

For any edge $uv$ of $J$, let $H_{uv}$ consist of $u,v$,
the real edge $uv$ if present, and all omitted components
having precisely these two neighbors, with the edges to them.
It has at most $M$ vertices other than $u,v$ **in total**.
They all lie outside the large component of $F-\{u,v\}$.
Different such graphs have disjoint interiors and can
intersect only at a shared pole. All internal vertices have
their full degree from $F$ in $H_{uv}$.

Suppose the exceptions include all cut vertices of $F$.
For an edge of $Y$ there is no exceptional vertex in
$H_{uv}$. If it has interior vertices then $H_{uv}+uv$
is 2-connected. Deleting a pole leaves all components
connected to the other. Upon deleting an interior vertex
every remaining component of the interior touches a pole,
since otherwise the deleted vertex would be a cut vertex
of $F$. The added edge connects the poles. This verifies
the completion hypothesis even for parallel alternatives.
If there is no interior, the edge itself is its only path.
