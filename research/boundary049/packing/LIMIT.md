# Exactly four disjoint rays and an exhaustion by four-edge shores

Take a sequence as in the [packing theorem](README.md) with
$m=|U|\to\infty$, $b=o(m)$ and dyadic-free expansions. Root
the carrier $Q[U]$ uniformly at a site and take any subsequential
local limit $(H,o)$. We use the conclusions of
[packet 048 on local limits](../../boundary048/topology/README.md#what-the-local-result-forces-together),
which apply without a minor bound. Almost surely $H$ is a
connected one-ended infinite simple cubic graph. Every finite
connected set of order at least two has at least four external
neighbors. Every finite rooted ball that occurs in the
realization occurs in arbitrarily late carriers, by countability
and convergence. We work on this probability-one event.

**Theorem.** Almost surely every finite set of sites in $H$ lies
inside a finite four-edge shore. The maximum number of disjoint
rays is exactly four, both for vertex-disjointness and for
edge-disjointness. Given any four disjoint rays, every
finite four-edge shore containing all their starts has each of
its outgoing edges used by a different ray, exactly once.

## From typical sites to all finite sets

In $H$ a shore here has at least four vertices, is finite, and
has four outgoing edges. Every finite set of at least two sites
has at least four outgoing edges, since the disconnected case
costs at least six. In particular a shore is connected.

Fix a lower bound $a\ge4$ and $\epsilon>0$. By the packing
theorem there is a finite $M$ such that in all sufficiently
late carriers at most $\epsilon m$ sites
fail to lie in a four-edge shore of order from $a$ to $M$ in
$U$. The assertion of membership up to this order bound is a
ball event away from the $o(m)$ sites within distance $M+1$ of
an outgoing edge of $U$. Indeed the shore is connected and
the ball reveals all edges incident with it. Thus with probability
at least $1-\epsilon$ the root of $H$ lies in such a shore.
Letting $\epsilon$ tend to zero and taking countably many $a$,
we obtain arbitrarily large shores containing $o$ almost surely.

Take any sequence $A_i$ of such shores of orders tending to
infinity. Pass to a subsequence converging pointwise on vertices
to a set $A$. The component of $o$ in $H[A]$ is infinite.
For each fixed radius the $A_i$ contain a path from $o$ to the
sphere inside the closed ball for all large $i$. Moreover at
most four edges leave $A$, since any five would be witnessed
at finite distance. The complement of $A$ is finite by one
end. Indeed removing the endpoints of this finite cut cannot
leave two infinite components, and each side has only finitely
many components by connectedness.

If this complement $B$ were nonempty, for large $i$ it would
miss $A_i$ and all its neighbors outside $B$ would belong to
$A_i$. Adding $B$ to $A_i$ would strictly lower its boundary,
impossible. Hence $A=V(H)$. In fact **every** sequence of
shores through $o$ with orders tending to infinity eventually
contains each fixed ball, by applying the same argument to
any purported bad subsequence.

Every finite set of at least four sites has a unique least
containing shore under inclusion. The intersection and union
of any two containing shores are both shores by submodularity
and the lower bound four on both boundaries. Taking a
minimum-order containing shore and intersecting it with any
other proves the assertion.

## The rays and the layers

Four vertex-disjoint rays exist by the
[finite Menger and diagonal argument](../../boundary048/topology/RAYS.md#the-recurring-connections)
using only the four-neighbor property. Each of any finite
family of edge-disjoint rays has to leave any shore containing
all the starts. This bounds the family by four and proves the
assertion on crossings at equality.

Both sides of every shore are connected. On the exterior side
a finite component could be added to lower the boundary, and
there is just one infinite component. All four inner endpoints
are different and all four outer endpoints are different.
A repeated endpoint would allow deleting or adding one site
to lower the boundary.

Fix four disjoint rays. There is a nested exhaustion by shores
$A_1\subsetneq A_2\subsetneq\cdots$ containing all their starts
such that every layer $A_{i+1}\setminus A_i$ is connected and
contains all four outer endpoints of $A_i$. To construct
$A_{i+1}$, include the next ball, $A_i$, and a finite tree in
the exterior of $A_i$ joining its four outer endpoints. Every
component of the layer touches $A_i$ by connectivity of
$A_{i+1}$, so it meets that tree. In each layer the rays give
four disjoint paths, possibly singletons, joining the four
incoming and four outgoing links. No claim about the resulting
permutation of the links is needed.

## What the four paths must miss

Take any sequence of these layers of orders $s\to\infty$.
One may ensure this growth in the construction by taking
sufficiently large balls. Their boundaries have size at most
eight. The four paths cover $o(s)$ sites by the
[local path bound](../../boundary048/local/CORES.md#a-uniform-bound-on-passage-coverage).
For this application transfer each finite layer, its paths
and all adjacent sites into a sufficiently late finite carrier
using a ball large enough to see all their degrees. The
boundaries agree in the finite and infinite graphs, and the
transferred regions inherit the original assignments.

After removing the paths we still have $s-o(s)$ sites and
boundary $o(s)$. Hence for every fixed $a$ the packing theorem
forces a positive linear number of disjoint four-edge shores
in the remainder, each of order at least $a$ and at most a
constant depending on $a$. These transfer back into $H$ since
the neighborhoods were retained. Also the ratio
$|A_i|/i$ tends to infinity even if some layers were small.
The four initial ray segments inside $A_i$ meet every preceding
layer, while the same path bound covers only $o(|A_i|)$ sites.

Thus the [triangle requirement](../../boundary048/topology/README.md#what-the-local-result-forces-together)
for the graph of recurring connections now applies to a family
of maximum possible size four. The nested cuts permit large
regions off the four rays. Their lengths and the available
transitions through them remain uncontrolled by this argument.

Every component off the four rays is finite, since an infinite
one would contain a fifth ray by local finiteness. A
[partial order of width at most two](LAYERS.md) describes every
choice of subsequent cuts, even with arbitrarily complicated
finite components.
