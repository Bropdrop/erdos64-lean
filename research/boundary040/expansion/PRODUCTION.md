# Producing independent changes with room at both ends

Use the [hypotheses and parameters](README.md) of the
expansion theorem. We need $m$ disjoint connected subgraphs.
Each consists of a simple cycle $Y$, two disjoint paths
from distinct vertices of $Y$ to two disjoint trees of
order $t$ and diameter at most $D^5$, and the trees.
The paths meet the cycle and trees only at their prescribed
ends. The two arcs of $Y$ between the chosen vertices
differ by one or two edges. We call the cycle and paths
apart from the vertices of the two trees the **core**.
Its order will be at most $D^{30}$.

## Keeping large trees available

Construct one subgraph after another. Let $Z_0$ contain
all vertices already used, at most $m(2t+D^{30})$. First apply
[pruning](README.md#pruning-while-retaining-contacts) in $G$
with $Z_0$ deleted to obtain $F_0$ of expansion at least
$1/(8D)$. In $F_0$ set aside $b=\lceil D^4\rceil$ disjoint
trees of order $t$ and diameter at most $D^5$. To take each
tree, prune $F_0$ at the union of the trees already set
aside. Take the first $t$ vertices of a breadth-first tree
of the result, in discovery order. The result has more than
$n/2$ vertices and expansion at least $1/(64D)$, giving the
diameter bound for the tree by (2) of the expansion theorem
at zero deletions and doubling the radius.

Now prune $F_0$ at the union $Z$ of the $b$ trees. This
gives an induced graph $F$ on $n-o(n)$ vertices with
expansion at least $\beta=1/(64D)$. Put $M=\lfloor 2/\beta\rfloor$.

## Distinct accessible trees

We can and do require that after removing any two or fewer
vertices of $F$ and ignoring any two trees, some surviving
tree has an edge to the large component of $F$ after deletion.
Here is the argument using only vertex expansion.

If this fails, let $S$ consist of the at most $M+2$ vertices
lost from the large component. Write $Z'$ for the union of
all but the at most two ignored trees. The pruning of $F_0$
at $Z$ left a removed set $U$ and its removed neighbors $W$
as in the [pruning proof](README.md#pruning-while-retaining-contacts).
The outside neighborhood of $Z'\cup U$ in $F_0$ is contained
in $W\cup S\cup(Z\setminus Z')$. This union $Z'\cup U$ is
of order $o(n)$, and $|W|\le |U|/(64D)$. Hence
$$
             \frac{(b-2)t+|U|}{8D}
                    \le |U|/(64D)+M+2+2t ,
$$
impossible since $b\ge D^4$. Thus the requirement holds.

In all these operations we have removed at most
$O(D^2(mt+bt+mD^{30}))\le n^{\gamma/2}$ vertices of $G$.
This follows from $m\le n^{\gamma/10}$ and $D^k=n^{o(1)}$
at any fixed $k$. In particular all the pruning sizes were
$o(n/D^2)$. Call a vertex of $F$ damaged if it had a neighbor
in $G-F$ or is an exceptional vertex from the expansion
theorem. By (1) at most $2n^{1-\gamma/2}$ vertices are damaged.

## Avoiding small separated sets

Mark every damaged vertex and every vertex that lies with
a damaged vertex in a connected set in $F$ of size at most
$M$ and with at most two outside neighbors in $F$. The total
marked is at most $2n^{1-\gamma/2}(1+M(M+1)^2)$.

Indeed fix a damaged vertex $v$. Grow $M+1$ connected
vertices containing $v$. Every candidate set must have
a boundary vertex among those vertices. Branch over at most
$M+1$ possibilities for that boundary vertex and delete it.
If the component of $v$ has size at most $M$, record the
whole component. Otherwise repeat the argument there,
deleting a second boundary vertex. At this point any candidate
set consistent with those choices is precisely the component
of $v$, since both of its possible boundary vertices are
gone. Record it if it has size at most $M$. There are at
most $(M+1)^2$ recorded sets, each of size at most $M$.
This bounds the union without counting the degrees of the
boundary vertices.

Set $L=\lceil D^6\rceil$. For each marked vertex reserve a
connected set containing it of size $\lfloor L/\beta\rfloor+1$
in $F$. These sets need not be disjoint. Their union is
$o(n/D^2)$ by the bound on the number marked. Prune $F$ after
excluding this union. The result still has order $n-o(n)$
and expansion at least $\beta/8$. It contains a cycle.
Indeed a tree has a vertex whose removal leaves components
of at most half its order (move toward a component larger
than half until this stops). One component or a union of
components of order between a quarter and half would then
have at most one outside neighbor. This contradicts expansion.

A shortest cycle $C$ in this pruned graph has length at
most twice the diameter plus one, since each shorter arc
is geodesic. Thus $|C|\le L$ by (2) of the expansion theorem.
Let $R$ be the large component of **$F-V(C)$**. At most
$L/\beta$ surviving vertices lie outside it. Each reserved
connected set is disjoint from $C$ and too large to be
outside $R$. Consequently every marked vertex lies in $R$.
The set $U'=V(F)\setminus V(R)$ has size at most $L+L/\beta$
and no damaged vertices. All its vertices retain their full
degree from $G$.

## A cycle with access at every position

Among cycles in $F[U']$ choose $Y$ maximizing the order of
the component $A$ of $F-V(Y)$ containing $R$, breaking ties
by shortest length. It exists since $C$ qualifies. A chord
of $Y$ would allow shortening without losing any of $A$.
There is no component of $F-V(Y)$ other than $A$. Indeed
such a component $B$ lies in $U'$, so it has at least three
distinct contacts on $Y$ by the local connectivity assumption
in $G$ and absence of damage. Choose a vertex of $Y$
adjacent to $A$ and two contacts of $B$ different from it.
Replace the arc containing the chosen vertex internally by
a path through $B$ between those two contacts. This gives
a cycle still in $U'$, while the omitted vertex joins $A$,
contrary to maximality. Now $Y$ is chordless and each of
its vertices has degree at least three in $F$, so every
one has a neighbor in the connected graph $F-V(Y)$.

## Three short disjoint connections

Adjoin to $F$ one vertex for each candidate tree, adjacent
to its contacts in $F$. There are three vertex-disjoint
paths from $Y$ to three distinct tree vertices. In fact,
upon deleting any two vertices, the large component of
the remaining part of $F$ still contacts a surviving tree
by the accessibility argument. Every surviving vertex of
$Y$ lies in this large component. Otherwise its component
would have size at most $M$ and at most two boundary vertices
in $F$. If it contains damage, the vertex of $Y$ was marked.
If it does not, the same boundary works in $G$, violating
local connectivity. Both are impossible. At least one vertex
of $Y$ survives. Apply vertex Menger with deletions allowed
at the ends of the paths.

For clarity these three paths can be made short, including
when they must be rerouted for disjointness. Use the
vertex-capacity network with a unit arc from the input
copy to the output copy of each vertex, unit arcs in both
directions of every $F$ edge from output to input, a source
sending a unit to each input on $Y$, and arcs from outputs
at contacts to the corresponding tree inputs. Each tree
output leads to the sink with capacity one. With fewer than
three units sent, a residual augmenting path exists. Maintain
a decomposition into paths with no circulations, discarding
cycles after every augmentation.

Suppose the old paths occupy $q$ vertices including tree
vertices. In a simple augmenting path there are $O(q+1)$
visits to their split copies and to the source, sink or
terminal tree vertices. Indeed an unused tree vertex can
only lead to the sink. Between these visits, stretches in
unused vertices of $F$ can be shortened using (2) in $F$
after deletion of the occupied vertices. All forward arcs
between those unused vertices and their unit arcs are
available. Each stretch costs $O((q+\log n+1)/\beta)$
arcs including the joining arcs. A resulting residual walk
can be shortened to a simple augmenting path. Thus the new
number of occupied vertices is at most
$$
                    O((q+1)(q+\log n+1)/\beta).
$$
With $q=0$ initially, three steps cost respectively
$O(D^2),O(D^5),O(D^{11})$ vertices. Trim to last visits
to $Y$, and replace the final edges by the corresponding
edges to the actual trees. The resulting three disjoint
arms have different starts on $Y$, with interiors in
$F-V(Y)$.

## Choosing the two arcs

Color the three arms differently. Extend their colors over
$F-V(Y)$ by a multi-source breadth-first forest starting
from all the vertices of the three arms there. Every vertex of $Y$ is undamaged,
so none has a neighbor
in $G-F$, in particular in a candidate tree. Thus each arm
supplies at least one forest seed. Keep the color of each
arm at its start on $Y$. Each remaining vertex of $Y$ has
a neighbor in $F-V(Y)$. Give it that neighbor's color and
route it via the forest to its arm, then along the arm to
its tree. The forest route stops at its first seed. Routes
of different colors are disjoint since the seed trees of
the forest are disjoint and each has just its seed's color.
The resulting route
lengths are at most $D^{20}$ by (2) in $F-V(Y)$ and the
short-arm bound. We have at least three colors on $Y$.

If $|Y|=2d+1$, the pairs at cyclic distance $d$ form a
connected graph on the positions, since $\gcd(d,2d+1)=1$.
If $|Y|=2d$, the pairs at distance $d-1$ form a graph
with at most two components since $\gcd(d-1,2d)\le2$.
In either case some such pair has different colors.
Use its two disjoint routes, their two trees and $Y$.
The arc lengths differ by one or two as required. The
core has at most $D^{30}$ vertices. Exclude the whole chosen
subgraph, **including both trees**, in the next construction,
so the induction gives all $m$ disjoint subgraphs.
