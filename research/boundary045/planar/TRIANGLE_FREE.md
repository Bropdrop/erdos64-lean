# Four, eight or sixteen in triangle-free planar graphs

**Theorem.** Every nonempty finite simple triangle-free planar
graph of minimum degree at least three contains a simple
cycle of length **4, 8 or 16**.

In fact let a simple triangle-free plane graph have at least
two vertices. Write
$$
                 D(G)=\sum_{x\in V(G)}(3-\deg_G(x))_+ .
$$
It suffices that $D(G)\le3$ and that all vertices with positive
deficit are incident to one common face. In particular total
deficit at most one suffices without an embedding condition.

The proof is by hand. It uses a minimal region, a restriction
on a cut consisting of two edges and a vertex, and a local
count on faces. The cut restriction is important at vertices
of degree greater than three. No order threshold, computational
search, regularity, or initial connectivity is assumed.

## A minimal region with three ports

Assume there is no cycle of any of the three lengths. In the
given embedding choose a subgraph $F$ of least order at least
two with $D(F)\le3$ and all deficient vertices on one face.
Allow disconnected subgraphs. Orders two and three are
impossible by the deficit bound and triangle-freeness.

An isolated vertex or a leaf could be deleted. This decreases
deficit and retains the common face condition. If there is a
degree-two vertex and $D(F)\le2$, deleting it adds at most one
to total deficit. Both neighbors are on the resulting common
face because the deleted vertex was incident to the old one.
If $D(F)=0$, the triangle-free planar edge bound gives a
degree-three vertex. Delete it. All new deficiencies are on the
face exposed by deletion. Each possibility contradicts the choice
of $F$. Hence $F$ has exactly three vertices of degree two,
called ports, with all other degrees at least three.

Put a new vertex $v$ in the common face and join it to the
three ports to obtain a plane graph $J$. This placement is
possible even before we know connectivity, by drawing a tree
in the face with the three ports as leaves and taking its
branch point as $v$. We claim
$$
       2\le |S|<|V(F)| \quad\Longrightarrow\quad D(F[S])\ge4.       \tag{1}
$$
Indeed suppose $D(F[S])\le3$. If all three ports are in $S$,
they exhaust the deficit and are still cofacial. Otherwise
restore to $S$ every component of $F-S$ that contains no
port, obtaining a still proper $S'$. Each restored vertex
regains its full degree in $F$, so the deficit does not
increase. The complement of $S'$ in $J$ is connected via
$v$. Every deficient vertex of $F[S']$ has an edge to that
complement since $J$ has minimum degree at least three.
The embedded complement together with the interiors of
those edges lies in one face of $F[S']$. Thus both cases
contradict minimality, proving (1).

In particular all nonempty subgraphs of $F$ have deficit
at least three. For a singleton this is direct. Two adjacent
ports could be deleted together at a cost of at most two
lost incidences and a saving of two old deficits, contrary
to (1). Thus $J$ is also triangle-free.

Here is the connectivity argument for completeness. The
graph $F$ is connected by the deficit bound on its components.
At a cut vertex $x$ of $F$, for each component $U$ of $F-x$
keep $U$ alone if it has only one edge to $x$, and otherwise
keep $U$ together with $x$. Each resulting proper subgraph
has deficit at most one plus the number of ports in $U$.
Thus every component would need at least two ports. This
proves 2-connectivity of $F$. If a deletion of at most two
vertices separates $J$ with $v$ surviving, take a component
$U$ away from $v$. It contains no port. Keep $U$ and each
deleted vertex with at least two neighbors in $U$. Each
omitted vertex costs at most one incidence, and each restored
one costs at most one deficit. This gives a nonempty subgraph
of $F$ of deficit at most two, impossible. Thus $J$ is
3-connected.

## Dual patches that give simple cycles

Let $H$ be the plane dual of $J$. Use the standard polyhedral
properties of a simple 3-connected plane graph and its dual.
Both have facial cycles, and two different faces meet in
at most one vertex or one common edge with its ends. Recall
that a repeated vertex on a face boundary gives a cut vertex,
and two separated common vertices of two faces give a
separating pair by joining them through the two faces.
These are also the usual face intersection properties of
convex polyhedra by Steinitz's theorem. The dual is simple
and 3-connected.

Write $B$ for the three vertices of $H$ on the triangular
face corresponding to $v$. Call all other vertices interior.
If $X$ is a nonempty set of interior vertices and both it
and its complement induce connected subgraphs, the dual
edges of its cut in $H$ form a single simple cycle in $F$
of length
$$
                      \sum_{x\in X}d(x)-2|E(H[X])| ,             \tag{2}
$$
where $d$ is degree in $H$. Indeed each face boundary
crosses between the two classes an even number of times.
The resulting even subgraph in $J$ avoids $v$ and contains
a simple cycle. The edges crossed by that cycle disconnect
$H$ by the Jordan curve theorem. Since the original cut is
inclusion-minimal, the cycle uses exactly those edges. This
argument permits faces of any size.

Consequently every interior vertex has degree at least
five and none has degree eight. Two adjacent interior
degree-five vertices are impossible by (2), since deleting
two vertices leaves $H$ connected. We call the interior
vertices of degrees five and six pentagons and hexagons.

Every triangle in $H$ is facial. Otherwise the three dual
edges give a cut with at least two vertices of $J$ on
each side. The side away from $v$ is a proper subset of
$V(F)$ with deficit at most three, contrary to (1).

Call a hexagon $y$ pure if all its incident faces in $H$
are triangles. Its six neighbors in circular order induce
a chordless cycle, since a chord would give a nonfacial
triangle through $y$. Suppose all six neighbors are interior.

**No two nonconsecutive neighbors of $y$ lie on one face
of $H$.** Suppose such neighbors $f,g$ lie on a common
face corresponding to a vertex $z$ of $J$. This face does
not contain $y$, by purity and nonconsecutiveness. Nor is
$z=v$, since $f,g$ are interior. Follow the two spokes
$f y, y g$ and close through that face via $z$. This
can be drawn as a simple closed curve meeting $J$ just
at $z$ and transversely in the interiors of the two
primal edges dual to the spokes. Indeed in the face of
$H$ at $z$ use the two sectors at $z$ belonging to the
primal faces $f,g$. These two crossed edges are
nonconsecutive on the primal hexagonal face at $y$.
Thus each side contains at least two vertices of its
boundary, with $z$ off that boundary.

Take all vertices of $J$ strictly on the side away from
$v$. Restore $z$ if it has at least two neighbors on this
side. At most two lost incidences are due to the crossed
edges. The decision at $z$ costs at most one more deficit.
This is a proper subset of $V(F)$ of order at least two
and deficit at most three, again contradicting (1).

It follows that (2) applies to $y$ together with either
two nonconsecutive neighbors or a nonempty **proper**
consecutive run of neighbors. To see the complement
connectivity, draw the induced tree in the first case,
or fill the triangles of the fan in the second, using
just an edge for a one-vertex run. These sets do not
separate the sphere. Every face outside the patch meets
its vertex set in at most one vertex or the ends of one
edge. This follows from the preceding cofacial restriction,
the polyhedral intersection property on each rim edge,
and the triangular faces at $y$. In particular the
remaining vertices of any such face are connected along
its boundary. A curve outside the patch between surviving
vertices may cross edges transversely away from vertices.
Each crossed edge has a surviving endpoint because the
patch is induced. Routing between those endpoints on the
surviving face boundaries gives a walk in the complement.

## The six neighbors of a pure hexagon

Subtract four from each of their degrees. The resulting
cyclic word has letters $1,2,3,5,6,7,\ldots$. Consecutive
ones are impossible. Nonconsecutive letters cannot sum to
six, since the three-vertex path with center $y$ would
give a cycle of length $6+8+6-4=16$. No proper consecutive
window has sum eight, since (2) for the fan is eight
plus the window sum.

We use the [six-letter argument](README.md#the-hexagon-constraints).
Give one unit for each letter five, two for each letter at
least six and one extra for such a letter flanked by ones.
Then the units cover the number of ones. The linked case
proof uses exactly the three restrictions just verified.
The [independent finite test](../independent/check.py)
is optional.

## Paying for the nontriangular faces

Give every interior vertex $x$ of $H$ charge $5(d(x)-6)$,
and add five units for every incident edge to $B$. In
addition every face of $H$ of length $k\ge4$ holds
$10(k-3)$ units. The total is zero. Indeed Euler's formula
gives
$$
              \sum_{x\in V(H)}(6-d(x))=12+2\sum_f(|f|-3)
$$
and the number of edges from $B$ to the interior is
$\sum_{x\in B}d(x)-6$.

The transfers between interior vertices are as follows.

* Every vertex of degree at least six pays one unit to
  each adjacent pentagon.
* To each adjacent hexagon a vertex of degree nine pays
  one unit and a vertex of degree at least ten pays two.
  In the latter case add one more if the two faces on
  the edge are triangles whose third vertices are both
  pentagons.

A pentagon is covered. It receives at least one per edge,
including five instead of one at each boundary neighbor.
A vertex of degree nine pays at most nine. At degree
$d\ge10$ assign each extra unit to the pentagon immediately
preceding the relevant hexagon in its cyclic order. These
pentagons are distinct. Hence it pays at most
$2d\le5(d-6)$.

For an interior vertex of degree $d$ let $h$ count incident
nontriangular faces, and let $t$ count neighboring pentagons.
Then $2t\le d+h$, since two consecutive pentagons require
a nontriangular face in the gap. Equivalently count the
two sides of each pentagon position on the cyclic list.
A triangular gap receives at most one count and any other
gap at most two.

Each nontriangular face of length $k$ can assign a budget
of two to each of its corners, since $2k\le10(k-3)$.
Give these two units to any incident interior vertex of
degree seven or six. At degree seven this covers the
payments since $t\le(7+h)/2\le5+2h$. At degree six with
$h\ge2$ it suffices since $t\le(6+h)/2\le2h$.

At degree six with $h=1$ only $t=3$ could exceed the two
units. In this case at least one of the two neighbors
bordering the unique nontriangular gap is a pentagon.
Otherwise only four consecutive positions would be
available, supporting at most two pentagons. Take one
extra unit from the budget of that pentagon corner of
the same face. The corner can be asked at most twice,
once on each side, and has spent neither of its two
units elsewhere.

Finally at degree six with $h=0$ and no boundary neighbor
the six-letter estimate supplies the required $t$ units.
With a boundary neighbor the five units from that edge
alone more than cover $t\le3$.

All balances including unspent face budgets are nonnegative.
There is an edge from $B$ to the interior by connectivity
and the order of $H$. Its interior end has positive surplus.
This is immediate for a pentagon and for a pure hexagon,
and all other vertices already covered their payments
without using boundary units. This contradicts zero total.

The contradiction proves the theorem. In particular no
cycle through an artificial center has been counted, and
no length change by contraction needs to be reversed.
