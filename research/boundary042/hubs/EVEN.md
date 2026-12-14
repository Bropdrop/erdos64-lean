# Disjoint short paths from arbitrary targets to bounded even cycles

There are absolute constants $a,b>0$ and an integer $s$ with
the following property. Let $K$ be a finite simple graph on
$n$ vertices with no simple cycle of length a power of two
at least four. Write $S$ for its vertices of degree below
three. Take **any** forbidden set $X$ and **any** target set
$T$ of $t\ge1$ vertices outside $X$. Suppose
$$
                           |X|+|S|\le a t .
$$
Then $K-X$ has at least $bt$ pairwise vertex-disjoint subgraphs,
each consisting of

* a simple even cycle of length at most $s$,
* a simple path of length $O(\log(2n/t))$ from a vertex of
  $T$ to the cycle, meeting it only at its last vertex.
  Length zero is allowed.

In particular when $T$ is the external neighborhood of $X$,
each path extends by one edge to $X$. Different starting
vertices in $X$ are not required. Every edge and every cycle
is in the original graph. The terminal paths forced by this
result need not have any prescribed parity.

The input is [packet 041's universal packing theorem](../../boundary041/recursive/UNIVERSAL.md),
including its use of Liu and Montgomery's average-degree
theorem. Take $\eta\le1/2$ and $s$ from that theorem. In any
nonempty induced subgraph $H$ of $K$ with at most
$\eta |H|$ vertices of degree below three, every set
meeting all even cycles of length at most $s$ has more
than $\eta |H|$ vertices.

## Expansion toward a fixed collection of cycles

Take a maximal vertex-disjoint collection of even cycles of
length at most $s$ in $G=K-X$. Denote their union of vertices
by $Y$. For every nonempty $U\subseteq V(G)-Y$ let $A$ be
its external neighborhood in $G$. We have
$$
                        |A|>\eta |U|-|X|-|S|.                \tag{1}
$$
Indeed in the graph induced by $U\cup A\cup X$, every vertex
of $U-S$ retains all its incidences. Also $A\cup X$ hits
every even cycle of length at most $s$ there by maximality.
If (1) failed, both the number of vertices below degree three
and the size of this hitting set would be at most
$\eta |U|$, contrary to the input.

## Bounding the cost of disjoint links

Set $a=\eta/16$. Use the standard vertex-capacity network
on $G$, with a unit-capacity arc from the incoming copy $v^-$
of each vertex to its outgoing copy $v^+$. For each edge
$uv$ use both arcs $u^+\to v^-$ and $v^+\to u^-$. Join
a source to $v^-$ for $v\in T$, and $v^+$ to a sink for
$v\in Y$. All these other arcs have capacity $n+1$.

Suppose $k<\eta t/8$ vertex-disjoint directed paths carry
a flow of value $k$. We bound the cost of increasing the
value by one, using forward arcs of unused capacity and
reverse arcs of positive flow. Let $A_i,B_i$ be the sets
of vertices whose incoming, respectively outgoing, copies
are reachable from the source by at most $i$ residual arcs.
In particular $|B_2|\ge t-k$ by using unused target vertices.

Every neighbor of $B_i$ belongs to $A_{i+1}$ by the large
edge capacities. Also $B_i\subseteq A_{i+1}$. For a used
vertex take the reverse unit arc. An unused outgoing copy
could only have been reached through its own incoming copy.
Finally
$$
                        |B_{i+2}|\ge |A_{i+1}|-k .
$$
Indeed an unused incoming copy reaches its own outgoing
copy in one step. At a used one, go backwards to the
preceding outgoing copy on its flow path, except at the
$k$ possible starts. All these images are distinct by
vertex-disjointness and the two types of images are
disjoint.

Until $B_i$ meets $Y$, apply (1) to $B_i$ for $i\ge2$.
Since $|B_i|\ge t-k\ge t/2$, we obtain
$$
 |B_{i+2}|\ \ge\ (1+\eta)|B_i|-|X|-|S|-k
                   \ \ge\ (1+\eta/2)|B_i|.
$$
Consequently a residual path to the sink exists with at
most
$$
               L=5+2\left\lceil
                 \frac{\log(2n/t)}{\log(1+\eta/2)}
                    \right\rceil
$$
arcs, since otherwise the outgoing set would grow beyond
$n$. Augment along a simple such path. The integral flow
of value $k+1$ can be decomposed into paths after discarding
circulations. Unit capacities guarantee vertex-disjointness
in $G$. The total number of forward arcs carrying flow,
counted with multiplicity, increases by at most $L$, even
when some earlier paths were rerouted.

Starting with zero flow, stop at
$k_0=\lceil\eta t/8\rceil$. The paths in $G$ have total
length at most $k_0L$. Keep at least half of them of
length at most $2L$ and trim each at its first contact
with $Y$. At most $s$ of these paths can hit one cycle.
Keep one per cycle hit, giving at least $\eta t/(16s)$
paths. No retained path meets any other chosen cycle
because the paths were trimmed. This proves the assertion
with $b=\eta/(16s)$.
