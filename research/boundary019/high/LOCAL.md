# Deleting one triangle, including a high corner

Use a [one-deficit minimum](../../../docs/TERMINAL_SELECTION.md) $G$.
Thus $G$ is a nonempty finite simple graph of least order with
$D(G)=\sum_v(3-\deg_G v)_+\le1$ and no dyadic cycle. Each power
below can be a different power of two at least four. These are
written results. When a tie-break on edge count is used it is
specified explicitly.

## The exterior is always connected

For **every** triangle $C$, its exterior $Y=G-V(C)$ is nonempty
and connected. No vertex of $Y$ can see two corners, by square
exclusion using the longer triangle arc. Nonemptiness follows
from the degree condition. If $Y$ has more than one component,
choose one avoiding the possible degree-two vertex of $G$. It
touches at least two corners by the absence of a cut vertex.
Retaining it and the triangle makes a smaller induced graph of
deficit at most one. Only an untouched corner can be deficient.
This is impossible.

More generally take any nonempty proper subset $U$ of $V(Y)$.
If $b$ vertices of $C$ have no neighbor in $U$, the total
deficit among the vertices of $U$ in the graph induced on
$U\cup V(C)$ is at least $2-b$, by the same argument. Thus
the side of a bridge in $Y$ avoiding the possible degree-two
vertex cannot touch all three corners. If it touches two, the
end of the bridge on that side must be cubic in $G$.

## The three corners are cubic

Write $a,b,c$ for their private exterior neighbors. They are
distinct. Each two of them are nonadjacent since an edge
between them would complete a square. Even when $G$ has
a degree-two vertex elsewhere, **at least two of the three
pairs** admit a simple path in $Y$ of length $P-2$.

Indeed designate $a$ arbitrarily. In $Y$ insert adjacent fresh
vertices $p,q$ with $p$ adjacent to $a,b$ and $q$ adjacent to
$a,c$. All lost incidences are restored, $a$ gains one, and
both fresh vertices are cubic. In this smaller graph a forced
dyadic cycle must use at least one fresh vertex. If it uses
$pq$, the three-edge route between contacts can be replaced
by the corresponding three-edge route through the old triangle.
Equal contacts would give just a triangle. If it uses both
vertices without their edge, it contains $b,p,a,q,c$ in
some direction. This length-four segment can be replaced by
the four-edge route from $b$ to $c$ through all three old
corners. Both replacements are simple because the old triangle
was deleted. Thus exactly one fresh vertex is used. Opening
there gives the required path from $a$ to $b$ or $c$. Each
designated contact therefore lies in some successful pair.

If there is no degree-two vertex, the [earlier split argument](../../boundary018/README.md#3-a-triangle-forces-a-path-for-each-pair)
gives all three pairs. The two-pair argument above applies
with arbitrary degrees off $C$.

## The triangle contains a degree-two vertex

Write $a,b$ for the exterior contacts of the other two corners,
which are cubic by deleting the degree-two vertex if either
neighbor had larger degree. They are distinct and nonadjacent.
Here $D(Y)=2$ exactly, since only $a,b$ can each have lost
one unit and minimality requires at least two. Thus both were
cubic in $G$.

For this pair **all three lengths** $P-2$, $Q-1$, $R$ occur
in $Y$, with no condition on common neighbors. Add a fresh
vertex joined to $a,b$, add the missing edge $ab$, or identify
the two vertices, respectively. Each comparison graph is
smaller and has deficit at most one. For identification, there
is at most one common neighbor by square exclusion. Even if
one edge is lost there, the merged vertex has degree at least
three and only that neighbor can be deficient. A forced cycle
must use incidences of both originals at the merged vertex,
since otherwise it already existed in $Y$. Open the forced
cycle at the inserted vertex, edge or identification to obtain
the respective lengths. All $P-3$ and $P-4$ paths are forbidden
by the original triangle.

## A high corner

Choose the minimum also with fewest edges. Then no two high
vertices (degree at least four) are adjacent, since deleting
their edge would preserve the deficit. In any triangle $hxy$
with $d=\deg_G h\ge4$ both $x,y$ are cubic, since a degree-two
vertex has only cubic neighbors. Let $a,b$ be their respective
private neighbors. Keep the high corner, writing
$$
                         F=G-\{x,y\}.
$$
The vertices $a,b,h$ are distinct and pairwise nonadjacent in
$F$ by square exclusion in $G$. Neither $a$ nor $b$ shares a
neighbor in $F$ with $h$, again by squares using $x$ or $y$.
The exact degree loss is
$$
 D(F)=D(G)+[d=4]+[\deg_G a\le3]+[\deg_G b\le3].
$$
In particular if $d\ge5$, $a$ and $b$ cannot both be high.

**For every $d\ge4$**, $F$ has an $a,b$ path of length $P-2$.
Contract $xy$, keeping just one edge from the merged vertex to
$h$. This costs one degree at $h$, which can afford it. The
merged vertex has degree three. On a forced cycle the two
incidences there cannot include the edge to $h$, since that
turn would transfer via $x$ or $y$ at exactly the same length.
Thus opening there gives the path. The path may pass through $h$.

There is no $a,b$ path of length $P-3$ in $F$, by closing via
$x,y$. Every $a,b$ path of length $P-4$ in $F$ must visit $h$,
by closing through all three corners otherwise. From either
$a$ or $b$ to $h$ neither $P-2$ nor $P-3$ is possible in $F$,
by using the two routes of the triangle. This last restriction
applies also to the two pieces of any $a,b$ path through $h$.

**For $d\ge5$**, $F$ also has an $a,b$ path of length $Q-1$,
and one of length $R$ if $a,b$ have no common neighbor in $F$.
Add $ab$ or identify $a,b$. The original degrees at the contacts
are restored by the edge, and identification leaves degree
at least three since the two degrees in $F$ sum to at least
three. The other degrees remain as in $G$ except that $h$ has
lost two and still has at least three. Open the forced cycle
as above.

**Even for $d=4$**, one of the following must hold in $F$.

* There is an $a,b$ path of length $Q-1$.
* There are both an $a,h$ path and a $b,h$ path of lengths
  one less than powers of two.

To see this add $ab,ah$ to $F$. This costs no deficit beyond
$D(G)$. A forced cycle cannot use both new edges. The segment
$b,a,h$ would transfer to $b,y,h$, with $y$ absent from $F$.
Using just one gives the corresponding path. Repeat with
$ab,bh$ to prove the alternative.

If $b$ is high, both $Q-1$ and $R$ are compulsory lengths for
$a,h$ paths in $F$ at every $d\ge4$. Add $ah$ or identify
$a,h$. The only unrestored contact $b$ can afford the loss,
and there is no common neighbor of the identified pair.
The symmetric statement holds when $a$ is high.

These are path restrictions on the exterior or the exterior
with one corner restored. None yet excludes every placement
of a triangle in the minimum.
