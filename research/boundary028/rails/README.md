# Five-edge rails and their contact graph

Let $G$ be a nonempty finite simple cubic graph of girth ten with
every edge on a ten-cycle. Use **all** ten-cycles as faces.
Suppose that meeting faces share paths of length one or five.
Call a theta with three five-edge paths a **rail theta** and its
three paths rails. A face belonging to no rail theta is ordinary.
Two faces sharing five edges form a rail theta. Use each ordinary
face and each whole rail theta as a **block**.

Under these hypotheses assume there is no simple dyadic cycle.
We prove the following structural assertions.

* Distinct blocks meet, if at all, along a single edge and its
  two endpoints. This includes two rail thetas.
* Each rail theta has six distinct neighboring blocks. On each
  rail the two contacts are the edges $12,34$, numbering vertices
  from 0 to 5. Each such edge belongs to two faces of this theta
  and to one or two faces of its neighbor.
* Every ordinary face has five alternating contact edges, each
  giving one neighboring block.

Under the dyadic-free assumption these conclusions also follow
if we only require the absence of three-edge contacts. Indeed
the [four-edge exclusion](../interlock/README.md) then leaves
only one- and five-edge contacts, including when distinct rail
thetas can touch.

## Contacts at a theta

A face exterior to a rail theta $T$ meets it in a single shortest
path if at all, as in the [rail theorem](../theta/README.md).
Its two endpoints are internal to rails since the terminals have
no edges leaving $T$. On one rail the shortest path has length
at most three. Since it lies in a constituent face, the overlap
condition forces length one. On different rails the shortest path
goes by one terminal, using positive lengths $p,q$. The overlaps
with the three constituent faces then have lengths $p,q,p+q$,
which cannot all be one or five. This proves the single-edge
contact property for exterior faces.

Distinct rail thetas cannot have a common face. Otherwise one
has a constituent exterior to the other, meeting the common
face along five edges. At a common vertex of two blocks there
is a common edge by cubicity. Two edges of a rail theta lie on
a common constituent face. Hence two common edges of distinct
blocks are impossible by the single-edge contact property.

A contact on $T$ cannot use a terminal. Any exterior face through
the contact uses the third edges at both its endpoints. If two
exterior faces meet the same contact, they share a turn and
thus belong to the same rail theta. Consequently each contacted
edge identifies a unique neighboring block. Covering the third
edges at positions 1 and 4 of each rail forces the six contacts
$12,34$, each with a different neighboring block.

For each of these six contacts choose any one exterior face through
it. The [simultaneous six-detour check](../theta/README.md) proves
that **at most one pair of these six chosen faces** meets, and a
meeting must involve contacts on different rails. Indeed the
contact endpoints are all distinct and the complementary paths
have interiors outside the theta. The claim concerns a fixed
choice of representatives. We do not require an upper bound of
one pair for intersections among the entire neighboring blocks.

Suppose there is another exterior face $E$ at $23$ on some
rail. Fix six representatives as above for the rest of this
argument. Let $D,F$ be those at $12,34$ on that rail. The seven
exterior faces are in seven distinct blocks, so their pairwise
intersections are single edges whenever nonempty.
For either of the remaining rails let $A$ be the face consisting
of that rail and the first one. Then $A,D,E$ share the vertex 2
and meet pairwise in single edges, one per incident edge. Their
union is a 24-cycle with three spokes to vertex 2. Likewise
$A,E,F$ give such a rim at 3.

Each of the two chosen exterior faces $R$ on the other rail
must meet $D$ or $E$. Otherwise its nine-edge path could replace
its marked rim edge, making a simple 32-cycle. Likewise it must
meet $E$ or $F$. It cannot meet both $D$ and $F$ by the
six-detour bound. Hence **all four** chosen exterior faces
on the remaining two rails meet $E$.

Each such meeting uses an edge, accounting for eight vertex
incidences on $E$. They avoid the two vertices on $T$. The two
other vertices of $E$ adjacent to these vertices belong to $D,F$
respectively. Of the eight incidences, let $t$ count those at
these two neighbors. Let $s$ count pairs among the four $R$'s
that share a vertex of $E$. A pair can share at most one such
vertex, since otherwise three of these exterior faces would share
an edge, forcing a common turn by cubicity. Each of the $t$ incidences
gives a distinct pair involving $D$ or $F$. Thus $s+t\le1$ by
the six-detour bound. But $8-s-t$ distinct vertices would be
required among the remaining six on $E$. This excludes $23$.

## Ordinary faces cannot have a triple meeting

Suppose three ordinary faces share a vertex. Their three common
edges form spokes to a 24-cycle as before. A rail theta cannot
meet their union. Indeed a first meeting uses one of its six
marked edges. Each of the two faces of the theta through that edge
must meet the union again or it gives a simple 32-cycle by one
replacement. The marked edge lies on the rim since a common
spoke between two ordinary faces cannot be a rail edge.
Use the ordinary faces that meet this theta as representatives
at their marks, choosing arbitrary representatives at all other
marks. Another
meeting must be with another of the three ordinary faces and
again at a marked edge. By the six-detour bound at most two of
these mutually intersecting ordinary faces meet the theta. Thus
a second ordinary face supplies the only possible additional
mark. That mark would have to be on both of the theta faces
through the first mark, hence on the same rail. This is impossible
since the six-detour check also proves that two chosen faces
on the same rail are disjoint.

All faces meeting the triple are therefore ordinary. The local
[rim lemma](../../boundary027/rim/README.md) now applies. Every
third edge at a rim vertex that needs covering has a face by
hypothesis. All these faces meet each other and the triple only
in single edges when they meet at all. Three ordinary faces
cannot use one edge, since two would share a turn. These are
exactly the local assumptions in the rim check, which forces
length 16 or 32.

## Alternation

Away from the rail thetas, two ordinary faces pass through every
vertex. At least two are needed for coverage, a triple is excluded
and no turn can be repeated. Thus exactly one incident edge
is shared. At a vertex on both an ordinary face and a rail
theta, exactly one ordinary face meets the theta there by the
mark description. Its marked edge is shared and its other edge is private. Thus
on each ordinary face the five shared edges alternate with the
five private ones.

## The resulting incidence graph

Build a graph $H$ on the blocks by joining two when they meet.
This is a simple graph. The ordinary vertices have degree five,
the rail vertices degree six. The edges of $H$ correspond to
distinct shared edges of $G$ that are vertex-disjoint. Indeed
the contacts at each block are disjoint, and distinct blocks
containing the same vertex would have to be neighbors.

An alternating coloring by bits can be fixed on each ordinary
face and each whole rail theta since all three rails are odd.
Label each incidence-graph edge by the modulo-two difference
between the colorings at either endpoint of the corresponding
shared edge. For the two rails carrying two specified marks of
a theta there is a face containing both marks. When both marks
are on one rail either of two faces works.

There is a parity issue in applying
[the three-contact theorem](../../boundary027/README.md)
directly. On a constituent ten-cycle of a rail theta the
four marks occur at positions $1,3,6,8$, which do not all lie
in five alternating slots. Choosing just one ten-cycle per
theta does not restore that hypothesis.

## A short balanced circuit is necessary

A circuit is balanced if its edge labels sum to zero modulo two.
There is a balanced circuit in this graph $H$. An endpoint of a
longest path has at least three neighbors on the path. These give
a theta from that endpoint to the middle of three chosen neighbors.
Two of its paths have equal label sums.

**Theorem.** Under the dyadic-free assumption the shortest balanced
circuit of $H$ has at most eight vertices. This uses no girth bound
on $H$.

Assume the contrary, and take a shortest balanced circuit $C$ of
length $m\ge9$. Switch the colors at whole blocks so that all
edge labels of $C$ are zero. A path of length at most four with
ends on $C$ and interior off it, using no edge of $C$, has sum
one. Otherwise the shorter closing arc gives a balanced circuit
of length at most $4+\lfloor m/2\rfloor<m$. For coincident ends
the same conclusion holds for a simple cycle of length at most
four.

### Protecting the circuit and finding a starting detour

There is at most one chord. Two would both have sum one. If their
four ends alternate on $C$, the two balanced circuits through both
chords and opposite gaps have total length $m+4<2m$. Otherwise
replace the two disjoint arcs joining the respective chord ends
without another end internally. Each replaced length is at least
two. This also works if the two chords share an end, using the two
arcs from that end in opposite directions. Both replacements
together would shorten the circuit while preserving balance.

Use an endpoint of the chord as a protected position $p$ when
it exists, or any position otherwise. Take its next neighbor
$u$ on the circuit. This is not a chord endpoint.

There are at least three neighbors of $u$ outside the circuit.
At most two can meet $C$ elsewhere. Otherwise take three paths of length two
from $u$ to other vertices of $C$ through distinct such neighbors.
Their sums are all one. No two can end at the same vertex since
this gives a balanced four-cycle. For any two ends, the segment
joining them along $C-u$ has length at least $m-4$, since together
with the two paths it gives a balanced circuit. This would need
$2(m-4)\le m-2$. Thus some neighbor $z_1$ off $C$ has no other
meeting with $C$.

### A long induced chain

Extend $u,z_1$ to a longest path $u,z_1,\ldots,z_k$ with all
the $z_i$ off $C$ and no edges among its vertices or to $C$
other than the prescribed path edges at the $z_i$. Then
$k\ge m-3$. If $k\le m-4$, the tip has at least four neighbors
aside from its predecessor. They are all outside the path and
$C$. Each has an edge to $C$ or the earlier path off $C$,
or we could extend.

At most one can have an edge to the earlier path off $C$.
With two such neighbors follow their two-step routes from the tip
back to the path. Together with the path segment back to the
earlier target they form a theta on at most $(k-1)+4<m$ edges.
The targets may coincide. In either case the theta contains a
balanced circuit.

At least three therefore have edges to $C$. Take one such edge
for each and consider the three routes of length two from the tip.
Each pair has combined sum one by the short path or short cycle
rule. This is impossible since the three pair sums add to zero.
This proves the chain bound.

### Lifting and reaching the next power

At every block of $C$ other than $u$ choose a ten-cycle
containing the two scheduled shared edges. This is possible also
at a rail theta. These choices are made **after** choosing the
circuit. Follow the construction in the
[incidence proof](../incidence/README.md#making-a-simple-initial-cycle),
with every join of width one. Remove the two scheduled edges on
each ten-cycle and choose one of the two remaining arcs. Join
consecutive arcs at the shared edges by using either a common end
or the edge itself. At $p$ avoid the chord contact if present.
Either the chosen ten-cycle does not contain that edge, or it
contains the edge on one option and avoids both ends on the other.
Indeed a rail contact on an omitted rail has both endpoints internal
to that rail.

At $u$ the path between the scheduled contacts must include the
contact with $z_1$. When one ten-cycle contains all three contacts,
choose the arc containing this third edge, of length at most seven.
Otherwise $u$ is a rail theta and the contacts are on three
different rails. Use the full rail containing the third edge.
Approach one terminal on the incoming rail and depart from the
other terminal on the outgoing rail. On a rail with the scheduled
edge removed the distances from the two exposed ends to their
respective terminals are one and three. Choose the orientation
making the incoming part have length one. The outgoing part has
length at most three. This gives a simple path of length at most
nine avoiding the other endpoint of each scheduled contact.

At the position immediately preceding $p$, take the shorter option
of length at most four. All remaining choices give simple cycles
since there are no other intersections of nonconsecutive blocks and
the shared edges are vertex-disjoint. Balance gives even length by
the alternating colorings, valid on whole rail thetas.

There are $m-3\ge6$ consecutive positions outside the three
fixed ones. The [six-position calculation](../incidence/check.py)
therefore gives a length $L$ divisible by eight, with all forced
choices retained. It permits all shorter arc lengths from one to
four at width one, including the even ones on rail thetas. Each
join costs at most one. Hence
$$
                  L\le 9+4+7(m-2)+m=8m-1.
$$

Each successive step along the chain adds eight. At a chain
block use a ten-cycle containing the incoming contact and, if
needed, the outgoing contact. Replace the incoming edge by the
other nine edges, which include the outgoing edge. These
replacements stay simple by the induced chain property and
the single shared edge at each link. Any prefix is available.

Put $a=L/8$ and take the least power of two $b\ge a$. We need
$b-a$ steps. We have $a<m$, and if $a$ is not a power
of two, $b/2\le a-1$ gives $b-a\le a-2\le m-3$. Thus a simple
dyadic cycle always results, proving the theorem.
