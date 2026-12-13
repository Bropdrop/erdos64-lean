# An exact two-edge identity on three rails

Use the notation and local hypothesis of the
[geodesic theorem](README.md) and three disjoint rails from
[the tube construction](TUBE.md). Height means distance from
$x_0$. Each vertex on a rail at height $i$ is within $R$ of
$x_i$. There are at most $C=C(L)$ rail vertices per height,
and along any rail the height can drop by at most $k$ from
any earlier position. The rails are oriented from height $a$
to height $b$.

A block has three specified start vertices and three end
vertices, one of each on each rail. We shall use **two**
paths, joining the starts of rails 1 and 2 to the ends of
rails 1 and 2, in either order. The paths must be simple
and vertex-disjoint. Call such a pair a linkage. Its cost
is the sum of the two path lengths. We will construct four
linkages of bounded costs satisfying
$$
                         c_1+c_2-c_3-c_4=2.                   \tag{1}
$$
All bounds in a block may depend on $L,C,k$, never on $b-a$.

## Separating the operations

Choose a central height $h$ for a local operation. Its
working interval of heights is $[h-B,h+B]$, $B=20R$.
On each rail take the section from first to last visit
to the interval. It includes every rail vertex in the
interval and lies within $[h-B-k,h+B+k]$. This follows
by applying the drop bound after its first visit and before
its last. We only use intervals with these enlarged ranges
strictly inside $(a,b)$.

Take centers in increasing order with spacing
$S=10(B+k+1)$. Sections for successive operations are
disjoint and ordered on each rail, since going from a later
interval to an earlier one would violate the drop bound.
Any path of height inside the working interval can hit the
rails only in those sections. We also use the unchanged
rail segments in the gaps. Over any bounded number of
successive operations their lengths are bounded, by the
height multiplicity and drop bounds. All off-rail vertices
used for an operation will be inside its working interval.

## Choosing the vacant rail

In an ordinary operation, the three rail vertices at height
$h$, one chosen per rail, are linked via $x_h$ by paths of
length at most $R$ each. Such paths stay in the working
interval. Consequently the graph on rail labels whose edges
are connections in this interval is connected. Here a
connection is a simple path between distinct rails with
interior off all three. Indeed record successive rail
visits along the joining walks, erasing repetitions and
taking the subpaths between visits to different rails.
Use only these connections of length at most $2R$.

Say the state is $i$ when the other two rails are used.
We may always leave the state unchanged. If a connection
joins $i$ to $j$, change state $i$ to $j$ by following $j$
up to that connection and $i$ after it, taking the third
rail straight through. The two used paths are disjoint.
The same connection allows the reverse change of state.
Starting with one state, two successive ordinary operations
make every state reachable. At each operation a nonempty
proper set of reachable states gains at least one state
by connectedness. This also works backwards.

Use five consecutive operations per block. The first two
allow entry to the central operation in any state starting
from state 3. The last two allow exit to state 3 from any
state. For each entry state fix one such prefix, and for
each exit state fix one suffix. These include the adjoining
gaps to the central sections. The block starts and ends at
the first and last endpoints of its sections on each rail.

## A direct edge or a three-armed tree

In the central operation we may first replace a rail section
by another simple path with its same endpoints, disjoint
from the other rails. We prove that after allowed replacements
there is one of the following.

1. Two rails are joined by an edge.
2. A tree with three leaves, one on each rail, has all
   other vertices off the rails and an arm of length one.

Every replacement uses only the original section of that
rail and vertices off all rails in the working interval.
The connecting edge or tree has its ends on these central
sections and has its interior there off the rails.

Join a vertex of rail 1 at height $h$ to a vertex of rail 2
at height $h$ by a path of length at most $2R$ via $x_h$,
erasing loops. Stop upon first hitting rail 2 or 3.
Before choosing a replacement, for **every** consecutive
pair $w,z$ of this path with $z$ off the rails, retain
a finite family of paths from $z$ to rails 2 and 3.
Use the construction below avoiding $w$ and one further
vertex. It only uses the facts that $z$ is within $3R$
of $x_h$ and $w$ is on neither rail 2 nor rail 3.
Stop each retained path at its first visit to rail 2 or 3.

Let $A$ be the graph induced by section 1 together with
the off-rail vertices of the initial path and the off-rail vertices of all these
retained paths. This limits its order to the section size
plus at most $2R+2R(4R+2L+1)^2$, even at unbounded degrees.
Every visit to rail 1 on the paths is within section 1.
Let $U$ be the union of vertices on **all** simple paths
in $A$ between the endpoints of section 1.
A component of $A-U$ has at most one neighbor in $U$.
Indeed add an edge between the two endpoints to the union
of the paths. The result is 2-connected, since after a
single deletion every surviving vertex can still reach
a surviving endpoint, and both endpoints if present are
joined. There are at least three vertices by the section
length. An ear through the component between two distinct
neighbors would preserve 2-connectivity. An ear edge and
the added endpoint edge would then lie on a common simple
cycle. Opening at the endpoint edge contradicts the
definition of $U$.

On the initial path let $w$ be the last vertex in $U$
and $z$ its next vertex. Use a replacement for rail 1 through $w$, which
exists by definition. If $z$ is on rail 2 or 3 we have
the direct edge $wz$. Otherwise $z$ belongs to a component
of $A-U$ whose only attachment to $U$ is $w$.

## Certifying the two arms

In the remaining case $z$ is off all three rails.
We can reach the union of rails 2 and 3 from $z$ by two
paths meeting only at $z$, avoiding $w$, each with no other
rail visit before its last vertex. Here is the local argument,
which also bounds the number of new vertices independently
of the ambient degrees.

Even when $w$ and any one more vertex other than $z$ are
deleted, there is a path from $z$ to one of the two chosen
vertices on rails 2 and 3 at height $h$. Indeed at least
one of these vertices survives. Before deletion its
distance from $z$ is at most $4R$, by the choice of $z$.
Take a shortest path before deletion. Each run of one or two
deleted vertices on that path has surviving neighbors on
the path at distance at most three from one another.
They are both within $7R$ of $x_h$. Use the local hypothesis
to replace those runs, avoiding the full deletion set in
each replacement. Erase loops. The resulting length is
at most $4R+2L$, and the path lies within the working
interval since $z$ has height within $2R$ of $h$.

Take one such path avoiding $w$ only, and for each of its
vertices other than $z$ take another avoiding that vertex
as well. Stop every path at its first visit to rail 2 or 3.
These are precisely the paths retained before defining $A$.
For the finally selected $w,z$, until the first terminal visit
each is confined to the component of $A-U$ containing $z$,
since $w$ is absent and every vertex before the stop
belongs to $A$. Their union has at most
$(4R+2L+1)^2$ vertices. No vertex other than $z$ separates
$z$ from the terminal set there, allowing deletions at the
terminals. By the two-fan form of Menger's theorem there
are two such paths with distinct ends and otherwise
disjoint except at $z$.

If the two ends are on different rails, the paths together
with $wz$ give the second alternative. If both ends lie on
one rail, replace the section of that rail between them
by the path through $z$. Its interior avoids all original
rails and $U$, so the new rail is disjoint from the chosen
replacement through $w$. Now $wz$ is a direct edge. This
proves the alternatives with bounded replacement costs.

## Cancellation of all other costs

Use the resulting three sections in the central operation.
For the direct edge let $i,j$ denote the two incident rails.
For the three-armed tree label the rail on its unit arm $i$,
and the others $j,l$. Mark the attachment position on
each rail, using an arbitrary position on a rail without
an attachment.

Let $q_{uv}$ be the cost with state $u$ on entry to the
central operation and $v$ on exit, changing via the
connection between the marked positions for $u\ne v$.
Use only the pairs specified below. For $u=v$ go straight
through. The cost takes the form
$$
                  q_{uv}=A_u+B_v+d_{uv},\qquad d_{uu}=0 .
$$
Here $A_u$ includes the fixed prefix for $u$ and both
used initial sections up to the marks. The corresponding
final sections and suffix give $B_v$. The connection length
$d_{uv}$ is one in the direct-edge case or the sum of the
two indicated arm lengths. The unaffected rail uses its
two sections joined at its mark. No interior of the
connection meets it. Hence all these are actual linkages
with the required ends, including if the prefix and suffix
induce different permutations.

For a direct edge take
$$
                   q_{ij}+q_{ji}-q_{ii}-q_{jj}=2 .
$$
For the tree use
$$
                   q_{ji}+q_{il}-q_{jl}-q_{ii}=2 ,
$$
since its arm on $i$ is counted twice and the other arms
cancel. This proves (1). The number of vertices in all
five operations and the rail sections between them is
bounded in terms of $L,C,k$, by the finite paths above
and the height multiplicity. Thus so are all four costs.
