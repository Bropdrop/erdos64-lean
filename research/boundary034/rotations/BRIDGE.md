# An actual return path in every one-deficit minimum

Suppose Erdős 64 fails. Choose the [one-deficit minimum](../../../docs/TERMINAL_SELECTION.md)
$B$, of least order and then fewest edges among nonempty dyadic-free
graphs with total deficit at most one. This choice retains both
the irregular and cubic alternatives. There is no assumed
connectivity above two and no assumption about short cycles.

**Theorem.** There exists a subgraph $H\subseteq B$ with exactly
two degree-two vertices $x,y$, all others of degree at least three,
and all the following properties.

1. The terminals $x,y$ are nonadjacent in $H$. There is a simple
   $x$–$y$ path in $B$ using no edge of $H$ and no internal
   vertex of $H$. Call such a path a return.
2. $J=H+xy$ is simple and 3-vertex-connected. The graph $H$
   contains an odd cycle.
3. Write $L$ for the set of simple terminal path lengths in $H$
   and $T$ for the set of lengths of **all** returns. Then
   $L+T$ consists of simple cycle lengths in $B$. If $H$ is
   vertex-proper, $L$ includes $P-1$ for some power $P\ge4$
   and a power of two at least two. If $H$ spans, $B$ is
   cubic and $H$ is obtained by deleting a single edge of $B$.
4. Put $d=\min L$, $D=\max L$. For the interior layers of
   $H$ in the [path lattice theorem](README.md) let $a\ge2$
   bound the individual orders, $\ell$ count the layers, and
   set $F=(9a+6)(a-1)$. If $\ell\ge9a+2$, then
   $$
                     [d+F,D-F]\cap\mathbb Z\ \subseteq L,
   $$
   and $L$ contains a run of $3a$ consecutive lengths. For
   **every** $t\in T$ and power of two $Q\ge2a$ with $d\ge Q+1$,
   the following inequalities cannot hold simultaneously.
   $$
                   Q+a+F\ \le\ d+t\ \le\ 2Q-F .                \tag{1}
   $$

This uses a different choice from the global two-deficit minimum
in [the earlier reduction](../../boundary007/rooted/README.md).
The new choice keeps a path in the original graph with which to
close the terminal paths. It does not entitle us to apply order
minimality at deficit two. The numerical constant here uses the
more general [actual-edge theorem](EDGE.md).

## Retaining a return

In the irregular case remove the exceptional vertex of $B$.
Its two neighbors were cubic, so it supplies a return of length
two. In the cubic case remove one edge, which itself supplies
a return. Among all subgraphs of deficit at most two with two
degree-two terminals, other degrees at least three, and a return,
choose $H$ of least order. Fix a return $P_0$.

Every nonempty vertex-proper subgraph of $B$ has deficit at
least two. If that deficit is exactly two, the graph has two
degree-two terminals as above. Indeed an isolated vertex costs
three and peeling a leaf lowers deficit by at least one, leaving
a nonempty graph. The graph $H$ is connected, since otherwise
each component costs at least two. It has at least four vertices.

If $x,y$ are adjacent in $H$, delete them. Only their other
neighbors can lose degree, so the remaining deficit is at most
two, hence exactly two. These neighbors must be distinct, since
a single neighbor losing two would either save a unit of deficit
or become a leaf. Both neighbors are now terminals. The three-edge
path via $x,y$ gives a return, contrary to minimality of $H$.

## The completion

Form $J=H+xy$. If $J$ had a separator $S$ of size one or two,
there would be a component $U$ of $J-S$ containing neither
terminal, since any surviving terminals are together. All edges
incident with $U$ are edges of $H$. For $v\in S$ write $p_v$
for the number of its neighbors in $U$. Keep $U$ and the vertices
of $S$ with at least two neighbors in $U$, taking the subgraph
induced in $H$. It is vertex-proper. The deficit is bounded by
$$
             \sum_{v\in S}\min\{p_v,(3-p_v)_+\}\le |S|.
$$
Omitting a pole costs at most its number of lost incidences,
and retaining it costs at most its own shortfall from three.
Thus there is no one-vertex separator.

For a separating pair $S=\{u,v\}$ there must be equality.
Each pole has one or two neighbors in $U$. A retained pole
is itself a new terminal. An omitted pole leaves its unique
neighbor there as a new terminal. These statements follow by
equality and exclusion of a leaf, so the terminals are distinct.
Every other component of $J-S$ contacts both poles, since
$J$ has no cut vertex. Join the poles through one such component,
adding the edge to the new terminal on each side where a pole
was omitted. This path meets the retained graph just at its ends.
If it uses the artificial edge $xy$, substitute $P_0$ for that
edge. Its interior avoids the entire old $H$, so simplicity
and disjointness persist. We have a smaller eligible subgraph
with a return, again impossible. This proves 3-connectivity.

If $H$ were bipartite, the [incidence theorem](../../boundary011/POLYNOMIAL.md)
would supply a four-cycle or a doubled nonempty graph of deficit
at most one. In the latter case the branch graph has fewer
vertices than $B$, so a dyadic cycle would lift to a simple
cycle of twice its length. This proves nonbipartiteness.

## Closing paths in the original graph

Every path counted by $L$ and every return meet at just their
ends and share no edge. This proves the sumset assertion. If
$H$ is vertex-proper, $J$ is smaller than $B$ with minimum
degree at least three, so a dyadic cycle uses $xy$, giving a
length $P-1$ in $H$. At terminal distance two we have the even
length two. Otherwise identify $x,y$. No common neighbor or edge
is lost, and opening the forced cycle gives a simple path of
power-of-two length, since using just one preimage would give a
cycle already present in $H$.

If $H$ spans then $P_0$ is a single missing edge. It repairs
both terminal degrees, so $B$ has no exceptional vertex.
By the choice of $B$ it is cubic and no other edge can be missing.

Apply the [actual-edge theorem](EDGE.md) to $J$ and subtract
one from the lengths through $xy$. This gives the interval
and run in assertion 4. The cycle lengths obtained in $B$
use the **actual** cost $t$ of the return instead of one.

## Forcing the upper end of the interval

Take a shortest terminal path in $H$. Record the number of edges
within each layer plus one for its outgoing edge. Each contribution
is between one and $a$, and they sum to $d-1$. As $d-1\ge Q$,
take the shortest prefix of contributions of sum $s\ge Q$.
Then $Q\le s\le Q+a-1$ and it uses at least two layers.

Keep $x$ together with the layers of this prefix. The induced
subgraph of $H$ has deficit at most three. It excludes $y$,
retains the deficit at $x$ and loses only the two outgoing cut
edges. The endpoint $z$ of the prefix just before its outgoing
edge is deficient if cubic in $H$. If it has higher degree in
$H$, losing that edge costs nothing and the total deficit is
at most two. In either case adding $xz$ leaves deficit at most
one. This is a new edge since $x$ only contacts the first layer.
The graph is smaller than $B$. A forced dyadic cycle must use
$xz$, yielding a simple path to $z$ of length $P-1$ inside
the prefix, $P\ge4$ a power of two. The original path to $z$
had length $s$, counting the first edge from $x$ in place of
the outgoing edge. The new path splices to the same suffix,
so $P-1\ge s$ and $P\ge2Q$. Consequently
$$
             D+t\ge d+t-s+2Q-1\ge 2Q+F
$$
if (1) holds. Its other inequality gives $d+F\le2Q-t$.
The interval therefore supplies length $2Q-t$ in $H$.
A return of length $t$ closes this to a simple $2Q$-cycle
in $B$, a contradiction.

The proof does not force the number of layers to be large, or
ensure that any return satisfies (1). In particular a single
large layer is compatible with the reduction. No implication
from dyadic cycles in an artificial completion alone is used.
