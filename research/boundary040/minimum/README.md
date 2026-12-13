# Extending a passage through the third port

Let $F$ be a finite simple graph with distinct vertices $x,y,z$ of
degree two. Suppose adjoining one new vertex adjacent just to
$x,y,z$ gives a 3-connected graph $J$. Initially exclude only
4-cycles in $F$. Write
$$
 d=\operatorname{dist}_F(x,y),\qquad
 a=\operatorname{dist}_F(x,z),\qquad
 b=\operatorname{dist}_F(y,z),
$$
and let $M$ be the maximum length of a simple $x$–$y$ path in
$F$ **through** $z$. The graph $F$ is 2-connected, so such
a path exists by the two-fan lemma. There is no upper bound
on degrees.

**Theorem.** If $d-|a-b|\ge6$, then
$$
                         M\ \ge\ a+b+2.                       \tag{1}
$$
If $F$ also has no 8-cycle and $x,y$ are a closest pair
of the three ports, then
$$
                 d\ge5\quad\Longrightarrow\quad M\ge2d+2.   \tag{2}
$$
Thus even counting the two prescribed edges connecting $x,y$
to a host, the maximum passage length is **at least twice**
the minimum in (2). This compares actual lengths without
a gap assumption. It does not place every intermediate length
in the spectrum. The [short cases](SHORT.md) extend the
charged doubling conclusion to all distances except on a
bare triangle, allowing the longer path to avoid $z$.

In particular the graph of a three-edge component in the
[run theorem](../../boundary039/pairs/RUN.md) meets the
completion hypothesis. Its three outer contacts are distinct.
After deleting up to two inside vertices, the surviving inside
vertices can still be joined in the original 3-connected
completion. Replace excursions outside the component by
walks via the new vertex. That vertex still has a neighbor.
If it is deleted instead, use 2-connectivity of the component
as proved there.

## The two branches of a longest passage

Take a maximizing path through $z$, with branches $X,Y$
from $z$ to $x,y$. If $M\le a+b+1$, one branch is geodesic.
Interchange $x,y$ as necessary so it is $X$. Write
$B=|E(Y)|\le b+1$, so the branch lengths are $a,B$.

A path between two distinct positions on the same branch
with all interior vertices off $X\cup Y$ cannot exceed the
spacing of those positions. Otherwise substitution increases
$M$. It is at most one shorter, by the distance from $z$ to
the end of the branch. On $X$ it equals the spacing.

Consequently a component $C$ off $X\cup Y$ has at most two
distinct contacts on each branch. Indeed, given three contacts
in order, take a tree with these three leaves and interior
in $C$. Let $e_{ij}$ be the spacing minus the tree length
for leaves $i,j$. The arm to the middle leaf has length
$h\ge1$, whence
$$
                        e_{13}=e_{12}+e_{23}+2h\ge2,
$$
a contradiction. No such component touches $z$, whose two
edges are used. Each has at least three distinct contacts in
total, since otherwise deleting them would separate $C$ from
the new vertex in $J$.

We show that with
$$
                              a+d-B>2                         \tag{3}
$$
there is only one possibility for the second edge at $x$,
besides the edge of $X$. It must lead to a two-vertex
component off $X\cup Y$ of the following form:
$$
             x-r-s-q,\qquad wr,ws,\qquad q\in X,\ w\in Y,
             \qquad \operatorname{dist}_X(x,q)=3 .           \tag{4}
$$
Here $w\ne z$, and $r,s$ are the two vertices off the branches.
Writing $j=\operatorname{dist}_Y(z,w)$ gives
$$
                       a-2\le j\le B+2-d.                    \tag{5}
$$

First, the second edge at $x$ cannot reach another vertex
of $X$, by geodesicity. Nor can it reach a vertex on **any**
simple $z$–$y$ path of length at most $B$ avoiding $x$.
Indeed a contact at index $i$ from $z$ would give
$a\le i+1$ and $d\le B-i+1$, contrary to (3). So let $C$
be the component containing the second neighbor of $x$.

## When the opposite branch has two contacts

Suppose $C$ touches $Y$ at $v,w$. Form a graph of $C$
together with $v,w$ and the edges joining them to $C$,
omitting the edge $vw$ if present. Let $U$ be the vertices
on simple $v$–$w$ paths of this graph. A component outside
$U$ attaches to $U$ at just one vertex. To recall the
argument, the union of these paths with the edge $vw$ added
is 2-connected: after one deletion every survivor reaches
a surviving end along one of the paths, and the two ends
are joined if both survive. If a component had two contacts,
adjoin a path through it to this 2-connected graph. It
remains 2-connected, so one of the new path edges and $vw$
lie on a common simple cycle. Opening at $vw$ contradicts
the definition of $U$.

Replacing the $v$–$w$ subpath of $Y$ by any of the paths
defining $U$ gives a $z$–$y$ path of length at most $B$
avoiding $x$. Thus the second neighbor of $x$ is outside
$U$. Its component $R$ there attaches at a vertex $t$ in
$U\cap C$, since $C$ is connected and $U\cap C$ nonempty.

The only other possible outside neighbors of $R$ in $J$
are the at most two contacts of $C$ on $X$. By
3-connectivity there must be two, namely $x$ and some
$q\ne x$. If $R$ is a singleton, the resulting path from
$x$ to $q$ has length two, so their spacing on $X$ is two,
giving a 4-cycle. Otherwise use the
[three-contact spacing argument](../../boundary039/minimum/SPACING.md#any-three-contacts-including-high-incidence)
with $R$ and contacts $x,q,t$. Explicitly keep $R,x,q$ and
the edges from $R$ to these two poles. Include $t$ with
its incidences to $R$ if it has at least two. Away from
the poles the minimum degree is three except for at most
one vertex of degree two. Adding the pole edge gives a
2-connected graph. Deleting either pole or the included
$t$ preserves connectivity. On deleting a vertex of $R$,
each remaining piece touches $x$ or $q$, since otherwise
deleting that vertex and $t$ would disconnect $J$. The
included $t$ still has a neighbor. Thus the spacing theorem
gives two different $x$–$q$ path lengths with interior in
$C$, impossible on $X$.

## When the opposite branch has one contact

The only remaining case has $C$ touching $Y$ at just $w$
and $X$ at $x,q$. Form $G$ of $C,x,q$ and the edges from
$C$ to $x,q$, with no pole edge. Every vertex lies on an
$x$–$q$ path there. Otherwise an omitted component has just
one attachment to the union of these paths as above, and
deleting that attachment together with $w$ disconnects $J$.

In $G$ every simple $x$–$q$ path has the same length. Here
is the short rank argument needed for this special case.
The graph with the pole edge added is 2-connected, by the
same path-union observation. Take a bipolar order from $x$
to $q$ and orient every edge of $G$ forward. Every vertex
is on a directed $x$–$q$ path. Directed prefix length gives
a well-defined rank by appending a common directed suffix.
Every directed edge increases rank by one.

No edge can go from a split (at least two outgoing edges)
to a merge (at least two incoming edges). A directed prefix
to the merge entering by a different edge and a directed
suffix from the split leaving by a different edge are
disjoint by rank. Joining them through the reversed edge
gives a path two longer. If there is any split, take one of
greatest rank. All its successors have indegree one and
are not splits. None can be $q$, since all successors have
the same rank and only $q$ has final rank. Thus each has
degree two in $G$ and must also be adjacent to $w$ in $F$.
Two such successors give a 4-cycle with $w$ and their
common predecessor.

With no split, $G$ is just a path, since all vertices
occur on directed paths from $x$ to $q$. Every internal
vertex has to be adjacent to $w$. Three consecutive
internal vertices would yield a 4-cycle with $w$, and
one internal vertex alone gives a 4-cycle with the
length-two segment of $X$. This proves (4). The path
$x,r,w$ gives (5) by the two terminal distance bounds.

## The constants

If $d-|a-b|\ge6$, then $a+d-B\ge5$. This implies (3)
and contradicts (5), proving (1).

For (2) suppose $M\le2d+1$. Since $a,b\ge d$, the
preceding analysis applies with $a+d-B\ge d-1$. When
$d\ge6$ this already rules out (5). For $d=5$, (5)
requires $a=5$, $B=6$, $j=3$. The segment of $X$ from
$z$ to $q$ has length two. Follow it, take $q,s,r,w$,
and return on $Y$ to $z$. This is a simple 8-cycle,
again impossible.
