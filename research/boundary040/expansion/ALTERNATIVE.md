# The price of large treewidth at arbitrary degrees

Here is a consequence in **any** sufficiently large finite
simple graph of minimum degree at least three. No selection,
expansion or degree ceiling is imposed. Put
$$
       N=|V(R)|,\qquad D_0=\exp(10^{-6}\sqrt{\log N}).
$$
Suppose $R$ has no simple cycle of length $2^j$, $j\ge2$,
and
$$
                  \operatorname{tw}(R)>N/D_0^{1/20}.           \tag{1}
$$
Then $R$ has at least $N/D_0^{3/4}$ **pairwise disjoint**
sets $U$ with these properties.

* $1\le |U|\le 64D_0+1$.
* The graph induced on $U$, possibly with **one** new vertex
  joined to specified vertices of $U$, is dyadic-free and
  has total degree deficit at most two.

In particular this gives a failure of the stronger
[two-deficit statement](../../boundary007/rooted/README.md)
at order at most $64D_0+2$. The same alternative holds
if at most $N/D_0^{9/10}$ vertices of $R$ have degree below
three. In a [one-deficit minimum](../../../docs/TERMINAL_SELECTION.md)
every resulting smaller graph must have deficit **exactly
two**. If a new vertex is used there, its degree is exactly
two, and deleting it leaves just the two lost attachment
edges to account for in addition to at most one initial
shortfall. In particular the witnesses in that case cannot
simply be declared ordinary counterexamples.

## Counting equal lengths without minimality

We record an elementary loose edge bound for this purpose,
using the breadth-first layering method for even cycles.
No sharp extremal estimate or priority claim is intended.

A simple dyadic-free graph on $s\ge2$ vertices has
$O(s\log(2s))$ edges. To see this put
$r=\lceil\log_2 s\rceil+1$. If there are more than $200rs$
edges, a bipartite subgraph has more than $100rs$ edges
by taking a random cut. Peel vertices of degree below $100r$.
A nonempty subgraph remains. In one component take distance
layers $V_i$ from a root and fix a breadth-first tree.
Write $a_i=|V_i|$ and $e_i$ for the edge count between
$V_i,V_{i+1}$. All edges go between successive layers.
For some $0\le i<r$,
$$
                         e_i\ge 10r(a_i+a_{i+1})
$$
with $a_i>0$. Otherwise the degree bound forces
$a_{i+1}>2a_i$ at each step. Indeed
$100r a_i\le e_{i-1}+e_i$ with $e_{-1}=0$ and
$a_{i-1}\le a_i$ for the inductive step. This would give
more than $s$ vertices in the last layer.

Peel the indicated two layers using just the edges between
them until minimum degree is at least $10r$. A nonempty
graph survives since every removal costs strictly less
than $10r$ edges. Choose a connected component of it.
Its vertices in $V_i$ have a last common ancestor at some
distance $h$, $1\le h\le i$, above that layer. There are
at least two such vertices by simplicity and the degree
bound. Color them by the first tree edge below this ancestor.
Both colors of some differently colored pair occur at a
common neighbor in $V_{i+1}$, by connectivity.

Let $P$ be the least power of two strictly greater than $2h$.
Then $4\le P\le4h$. Put $d=P-2h$, even and between two and
$2r$. From the common neighbor grow one simple path of length
$d-1$ in the component avoiding both vertices of the pair,
possible greedily by the degree bound. Its last vertex
is in $V_i$ and differs in color from at least one member
of the pair. Prepend that member. The resulting path has
length $d$, with ends joined by the tree path of length $2h$
whose interior is strictly above $V_i$. This gives a simple
cycle of length $P$, proving the bound.

Consequently disjoint interiors of power-length paths between
distinct vertices of a set $X$, avoiding $X$ internally, give
at most $O(|X|\log^2(2N))$ paths if the lengths are at least
two. At a fixed length the unordered pairs are distinct and
form a dyadic-free simple graph by [the equal-length lift](PENDANT.md#disjoint-witnesses-for-the-outermost-cuts).
Use the edge bound on this graph and sum over lengths.

## The disjoint regions

Use (1) in the [width construction](WIDTH.md#finding-a-region-retaining-the-width).
It supplies $G$ on $n$ vertices with $D=D_n=D_0^{1-o(1)}$,
and the construction of each unit supplies $F,J,X$ as there.
The edge bound just proved ensures that in $G$ at most
$O(n^{3/10}\log n)$ vertices have degree above $n^{7/10}$.
This extra logarithm still gives the omission bound $n^{2/5}$.
As in case 2, treat the low-degree vertices as exceptional
instead of forbidding them initially. As before
$|X|\le n/D^{4/5}$, $F$ has expansion at least $1/(64D)$,
and $J$ has treewidth at least $n/D^{1/10}$.

The two [local loss tests](PENDANT.md#two-local-losses)
cost $O(|X|\log^2(2N))$ exceptional vertices by the preceding
count. To control cut vertices, use again the disjoint
maximal sets $A_v$ of the cut argument. Those containing
a vertex of degree below three in $R$ number at most
$N/D_0^{9/10}$. For each remaining maximal set choose
one small component $C$ of $F-v$. Thus $|C|\le64D$.
If there is a path of length $2^j$, $j\ge1$, between distinct
vertices of $X$ with interior in $A_v$, count this set by that path.
The number so counted is $O(|X|\log^2(2N))$.

We claim every other set supplies a witness in the theorem.
Take $U=C$ if there is one edge to $v$, and $U=C\cup\{v\}$
otherwise. Count edges inside $U$ and the edges from $C$
to $X$. The resulting shortfall on $U$ is at most one, as
in [case 3](WIDTH.md#the-power-path-in-case-3).
Let $q$ be the number of these latter edges.

* For $q\le1$ keep just $R[U]$. Its deficit is at most two.
* For $q\ge2$ no vertex in $C$ has two neighbors in $X$,
  since that would already give the power path. Add one
  vertex adjacent to the $q$ distinct inner ends. Its own
  deficit is at most one. A dyadic cycle using the new vertex
  would open to a forbidden power path between vertices of
  $X$, or a dyadic cycle in $R$ if the outer ends coincide.
  Thus the graph is dyadic-free. Its total deficit is at
  most one if $q\ge3$.

Different such $U$ are disjoint since the maximal sets are.
If there were fewer than $N/D_0^{3/4}$ of them, the total
number of flags, including all candidate-tree contacts and
at most two per maximal set, would be at most
$$
 n^{4/5+o(1)}+O\big(N/D_0^{9/10}+|X|\log^2(2N)+N/D_0^{3/4}\big)
                    \le n/D^{3/5}.
$$
Here $n\ge N/(2D_0^{1/20})$. Hence unless the required
witnesses have already been found at some stage, the
[peripheral cycle](CYCLES.md) and [unit construction](UNBOUNDED.md#reaching-the-cycle-from-three-directions)
work at every stage. [Placement](PERIOD.md) gives the
contradiction, proving the alternative.

This argument bounds the price of the high-width case.
Only the comparison graphs on the individual regions are
asserted to avoid dyadic cycles. Their new vertices are
separate, and a path through such a vertex need not have a
same-length replacement in $R$.
