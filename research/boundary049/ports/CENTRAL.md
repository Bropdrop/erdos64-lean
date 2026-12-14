# The exact six-terminal exception inside a bridgeless piece

Let $F$ be a finite simple connected bridgeless subcubic graph.
Designate six distinct degree-two vertices as terminals. There can
be arbitrarily many undesignated vertices of degree two. Add a
perfect matching $M$ of the terminals, allowing new edges parallel
to old ones. Call these three new edges marks. A successful
routing is a simple cycle through all three marks in $G=F+M$.
Deleting the marks leaves three vertex-disjoint simple paths in
$F$. In particular all six terminals occur and there is only
one circuit after the outside pairs are restored.

**Theorem.** Failure occurs exactly in the following configurations.
Partition the vertices of $F$ into connected nonempty parts
$$
                 A,\ B,\ S_1,\ldots,S_h,\qquad 1\le h\le3.
$$
The **only** edges of $F$ between parts are one edge from each
$S_i$ to $A$ and one from each $S_i$ to $B$. Each $S_i$ contains
exactly one matched pair. Each of the remaining $3-h$ pairs has
one end in $A$ and one in $B$.

A cycle containing all marks would have to enter and leave
each $S_i$ once. On replacing those passages by edges, it
would cross between $A,B$ exactly three times. This proves
failure for every displayed configuration.

## Compression of single marked pairs

Assume failure. The multigraph $G$ is bridgeless and subcubic.
Every two-edge cut in $G$ consists of original edges, by the
bridgelessness of $F$. The two sides of any such cut are
connected since every component on either side needs at least
two outgoing edges.

Call one side of such a cut a pocket if it contains exactly
one mark. It meets no mark at its boundary. There is a simple
path between its two attachment vertices through the mark.
Indeed the attachment vertices are distinct, since two edges
leaving at one vertex would leave at most one edge from it
to the rest of the pocket, a bridge. Join the attachments
by an extra edge inside the pocket. The resulting subcubic
multigraph is bridgeless. A bridge would have both attachments
on one side and give a bridge of $G$. A connected bridgeless
subcubic multigraph on at least three vertices has no cut
vertex, since two components at a cut vertex would require
four edges. Thus the extra edge and the mark belong to a
common cycle by subdivision and Menger's theorem. For two
vertices use the two edges directly. Removing the extra edge
gives the path.

Consequently three disjoint pockets partitioning $G$ and
joined in a triangle are impossible under failure. Their
three paths would combine to a successful routing.

Take a collection of pairwise disjoint pockets maximizing
the **total number of vertices** covered. It may be empty.
No two of them are adjacent. Indeed at most one edge can
join two of them, since a third mark is outside. If one
edge does, their union has boundary two and the complement
is a third pocket. This gives the forbidden triangle.

Replace each chosen pocket and its two outgoing edges by
one **marked** edge between its outside neighbors, called
a proxy. These neighbors are distinct for the same reason
as the attachments, since the opposite side of its cut
contains two marks. All proxies can be introduced at once
because the pockets are disjoint and nonadjacent. Call the
result $G_1$. A cycle containing its three marks would lift
by the prescribed paths to a cycle containing all marks in
$G$. Degrees at the remaining vertices are unchanged.

Any nontrivial cut of $G_1$ lifts to a cut of the same size
in $G$. Put an omitted pocket with both ends of its proxy
if those ends are on the same side. For a crossing proxy,
choose either side and exactly one edge of this pocket
will cross. In particular $G_1$ is connected and bridgeless.

## All remaining two-edge cuts have an unmarked side

Consider any cut of size two in $G_1$. No original mark
crosses, by lifting. Let $r$ be the number of crossing
proxies, so the two sides together contain $3-r$ marks
strictly inside them.

If $r>0$ and one side has no mark, that side can enlarge any
one of the crossing pockets. Lift assigning just that pocket
among the crossing pockets to this side. The enlarged side
has one mark and boundary two, is disjoint from the other
chosen pockets and covers more vertices, impossible.
Otherwise both sides have marks and $r>0$ forces $r=1$ and
one mark on each side. Restoring the noncrossing pockets
on their sides, these sides and the crossing pocket form
three pockets joined in a triangle, also impossible.

Thus $r=0$. If both sides contain marks, one has just one.
On lifting it is a pocket. It can either be added to the
chosen collection or strictly enlarge a chosen pocket,
according as its mark is original or a proxy. Either violates
maximality. Hence every two-edge cut misses all three
marks and has a side without a mark.

## Eliminating unmarked sides

While such a cut exists, replace its unmarked side by one
unmarked edge between its outside neighbors. They are distinct
since their side contains the three marks. This also works
for a deleted singleton. The connected deleted side supplies
a simple passage for a lift if the replacement edge is used.
Every cut still lifts with the same size, with all three marked
edges unchanged. Hence the property of two-edge cuts just
proved persists. Order decreases at each replacement.

The final graph is loopless, subcubic and has no cut of
size one or two, hence is cubic. The [three-edge lemma](THREE.md)
applies. Since any success lifts, deleting its three marks
disconnects it. There are exactly two components, each
with boundary three, since the total boundary is at most
six. All marks cross between the components.

Undo the unmarked replacements. Each unmarked replacement
edge has both ends in one component, so restoring its
connected set there leaves exactly these two connected
parts after dropping the marks. Write $A,B$ for the resulting
parts of $G_1$. Every marked proxy crosses between them,
as does every remaining original mark. The omitted pockets
are connected in $F$ as well as in $G$, since their two
boundary edges form a cut in the bridgeless $F$ too. On
undoing the proxies we obtain precisely the displayed
partition of $F$. At least one pocket was used, since
$F$ itself is connected. This proves necessity.
