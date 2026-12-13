# Conditions forcing a packing of full returns

Use the [packing theorem](README.md) and notation there.
Write $N=|V(G)|$, and $g$ for the girth of $G$. If $k$ is
the size of any maximal packing with $3k\le m$, let $T$
and the $r$ private positions and components be as in (1)
of that theorem. In particular $r\ge M/2$.
We derive three restrictions on this alternative.

## Order, degree and vertex expansion

First,
$$
         N-n\ge (g-1)r,\qquad
         \sum_{v\in T} \deg_G(v)\ge 2r .                      \tag{1}
$$
Indeed each private component supplies a cycle using at most
one position of $P$, and touches at least two positions of
$T$. Thus $k\ge r/\Delta(G)$ even if the degree bound grows
with $n$. More generally for (1) it is enough to count edges
from $T$ to the private components. In particular a packing
of at least $\lfloor m/3\rfloor$ full returns exists if
$N-n<(g-1)M/2$, or if **every** set of at most $2m/3$
positions has degree sum below $M$. At fixed $a$ the latter
holds, for example, under $\Delta(G)\le n^{1-\epsilon}$ for
any fixed $\epsilon>0$, choosing $c$ smaller if necessary.

Second, write $\xi$ for the minimum ratio of external
neighborhood size to set size, among nonempty vertex sets of
size at most $N/2$. Then
$$
                  \xi\le \frac{1+2k/\lfloor r/2\rfloor}{g-1}.
                                                                  \tag{2}
$$
Take the union of the $\lfloor r/2\rfloor$ smallest private
components, totaling at most half the graph. The external
neighbors all lie in $T$ or are the corresponding private
positions. The size lower bound in (1) applies individually
to each component. This proves (2). Hence if
$(g-1)\xi\ge1+\epsilon$ for fixed $\epsilon>0$ the small
packing alternative is impossible for large $n$, since
$m=o(M)$. These tests do not require bounded maximum degree.

## A graph keeping a separate vertex for each long component

For this last test neither minimality nor dyadic exclusion
is needed. Make a graph $F$ on the positions of $P$ plus
one vertex for each long exterior component. Keep $P$
and every chord, join each component vertex to its actual
contacts, and make the attachments of each short exterior
component a clique. Cliques here encode positions within
span $a$ and are used only for the separation estimate.

For a maximal packing of $k$ full returns,
$$
                     \operatorname{tw}(F)\le 3k+2a+1 .        \tag{3}
$$
Remove $T$ and the component vertices for used long exterior
components. The cost is at most $3k$ vertices. Each surviving
component vertex has degree at most one by maximality. Every
remaining edge between positions has span at most $a$.

To see the treewidth bound directly, use a linear listing
of the positions, opening a cycle at any edge. Take consecutive
windows of $a+1$ positions (or one window for a shorter list),
omitting removed vertices, and include in every bag the
surviving positions among the first $a$ of the listing.
Any short edge crossing the opening has an endpoint among
these first $a$ positions. Every other edge between positions
is covered by a window, and each position appears in a
consecutive sequence of bags. Attach a leaf bag for each
remaining component vertex, containing that vertex and its
unique neighbor if present, at a bag containing that neighbor
or anywhere for an isolate. Reinsert the removed vertices
in every bag. This is a tree decomposition and gives (3).

Consequently large treewidth in this graph forces many full
returns even when the contacts share high vertices. This
criterion keeps long components separate. Replacing a long
component vertex by a clique on its contacts need not preserve
the estimate, since a single used component could make a large
clique.
