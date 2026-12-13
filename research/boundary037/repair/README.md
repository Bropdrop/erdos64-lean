# Paying for every port of a cyclic block

Use the [return-bearing subgraph](../../boundary034/rotations/BRIDGE.md)
$H$ of a one-deficit minimum $B$, with terminals $x,y$ and
3-connected completion $J=H+xy$. Fix any simple terminal path
$A$ in $H$ and any component $Z$ off $A$. The following are
written proofs. A cyclic block $C$ means a maximal 2-connected
subgraph of $Z$ with at least three vertices. Write $p_C$ for
the number of degree-two vertices **in $C$**, called ports, and
$c_C$ for the length of a longest simple cycle in $C$.

## A mandatory power path in each block

For every cyclic block $C$, $p_C\ge3$. In $C$ two ports
have a simple path of length $P-2$ for a power $P\ge4$ of
two. If $p_C\ge4$ one port may be excluded as an endpoint in
advance. The path extends to a detour through $Z$ between two
distinct positions on $A$, of length
$$
                              P+e ,
$$
where $e$ is the total number of vertices strictly internal
to the two arms from the ports to $A$. The arms need not go
through trees. This localizes the
[whole-core test](../../boundary035/ports/README.md), even
when there are many blocks in the one core.

Indeed each component of $Z-V(C)$ attaches to a single vertex
of $C$, since a path between two different vertices through
it would enlarge the block. It must reach at least **two**
distinct positions on $A$. Otherwise removing the attaching
vertex and at most one position disconnects $J$. Thus each
port, having another incident edge in $H$, admits an arm to
$A$ internally outside $A,C$. If just one position is possible
it is a direct neighbor. Arms from different ports cannot
intersect except at a common position.

The deficit of $C$ in isolation is $p_C$, at least two by
order minimality of $B$. If it were two, use the two arms
and the intervening segment of $A$ (possibly of length zero)
as a return for $C$. This contradicts the choice of $H$.
Now join a fresh vertex to every port except the optional
omission. It has degree at least three and total deficit
is at most one. The graph has smaller order than $B$ since
it omits $A$. A forced dyadic cycle uses the fresh vertex
and opens to the stated path. Its endpoints cannot both
have the same sole position, as two direct edges to it would
restore a dyadic cycle in $H$. Extending by disjoint arms to
distinct positions gives the detour.

In particular, if $A$ is longest and the two positions have
index difference $\delta$, every such extension satisfies
$\delta\ge P+\max(1,e)$. Equality $\delta=P$ at $e=0$
would give a $2P$-cycle. For any actual return of length $t$
both $\delta+P+e$ and $|E(A)|+t-\delta+P+e$ are simple cycle
lengths by the segment and its complement.

## Aggregate bound in one exterior component

Now take $A$ longest. List the distinct attachment positions
of $Z$ on it in order as $i_1<\cdots<i_r$. We have $r\ge3$
by 3-connectivity of $J$. Let $s_j$ count edges from position
$i_j$ into $Z$, and $w=i_r-i_1$. For any edge $f$ from a
position to $Z$, define its representative at $C$ as its
endpoint in $C$, or the unique vertex of $C$ to which the
component of $Z-V(C)$ containing that endpoint attaches.
Write $q_C$ for the number of different representatives.
It is at least $p_C$ by the arm argument.

**Theorem.** Simultaneously for all cyclic blocks in $Z$,
$$
 \sum_C(q_C-1)\lceil c_C/2\rceil
   \ \le\ \sum_{j=1}^{r-1}(s_j+s_{j+1}-1)
                         (i_{j+1}-i_j-2).                    \tag{1}
$$
In particular if each position sends just one edge to $Z$,
as when $H$ has maximum degree three, then
$$
                  w\ge 2(r-1)+
                        \sum_C (p_C-1)\lceil c_C/2\rceil .    \tag{2}
$$
The cost is paid per port regardless of the order of
positions along $A$ and even for intervening blocks with
no direct edge to $A$.

To prove this, take any two attachment edges $f,h$ at
consecutive positions $i_j,i_{j+1}$. In the incidence tree
of blocks and vertices of $Z$ (including bridges as blocks),
the route between their endpoints in $Z$ traverses precisely
the cyclic blocks at which their representatives differ,
as well as possibly some bridges. Indeed removing the node
of a cyclic block leaves one branch at each of its vertices,
grouping endpoints precisely by their representative.

In a traversed cyclic block there is a path of length at
least $\lceil c_C/2\rceil$ from entry to exit. Use Menger
in $C$ to join these distinct vertices by two disjoint
paths to distinct vertices of a longest cycle, allowing
trivial paths. Stop at first contact and take the longer
cycle arc. Such choices in the different traversed blocks
concatenate simply by the incidence tree. Adding the two
attachment edges gives a detour, which cannot exceed
$i_{j+1}-i_j$. Thus $i_{j+1}-i_j-2$ pays the sum of these
weights.

Make a graph whose vertices are the attachment edges.
Between consecutive position groups take a spanning tree
of their complete bipartite graph. The union is connected
and the group pair contributes exactly $s_j+s_{j+1}-1$
comparisons. For a fixed block, identifying vertices with
the same representative leaves a connected graph on $q_C$
vertices. At least $q_C-1$ comparisons must therefore have
different representatives, proving (1) by summation.

## Size consequences

If the degrees inside each cyclic block are bounded by a
fixed $\Delta\ge3$, then $c_C=\Omega_\Delta(\log|V(C)|)$.
Indeed any two vertices in $C$ lie on a common cycle so
its diameter is at most $c_C/2$. Counting vertices in a
ball gives the assertion. Hence with one attachment edge per
position,
$$
                  \sum_C p_C\log |V(C)|=O_\Delta(w).
$$
The same holds with a constant depending also on any fixed
upper bound on the $s_j$, by (1). In particular at most
$O_\Delta(w/\log b)$ ports belong to blocks of order at
least $b\ge3$ in the one-edge case. This estimate allows
arbitrarily many supporting blocks, complementing the
[bound for a small number of groups](../blocks/README.md).

Even with unrestricted $s_j$, if $u$ distinct positions
admit arms to $u$ distinct vertices of a single $C$, then
$$
                    w\ge (u-1)(2+\lceil c_C/2\rceil).
$$
Use just those $u$ edges into $Z$ and compare consecutive
members of that sublist by the same detour argument.
In particular $u\log(2+u)=O_\Delta(w)$ under the block
degree bound.

The forced power paths can still overlap outside their own
blocks, and the weighted estimate permits many small blocks
or a tree. Neither result guarantees a target total in the
original graph.

## Simultaneous detours at the periphery

Suppose $H$ has maximum degree three. In one $Z$ containing
at least two cyclic blocks take the minimal subtree of its
incidence tree spanning the cyclic block nodes. For **every
leaf** of that subtree one can select a detour, simultaneously,
so that all the detours are vertex-disjoint. With $e$ counting
strict arm interiors as before, the lengths can be taken as
$$
 \begin{cases}
    P+e, & p_C\ge4,\\
    P+1+e, & p_C=3 ,
 \end{cases}
$$
where the powers $P$ may vary, are at least four in the first
case and may include two in the second case.

Indeed the cyclic blocks are vertex-disjoint by the degree
bound. At a leaf $C$ there is a unique vertex toward the other
cyclic blocks, a port by the external incidence. For $p_C\ge4$
exclude this port as an endpoint before applying the mandatory
power path argument. For $p_C=3$ write $u,v$ for the two
other ports. If adjacent use their edge. Otherwise add $uv$
in $C$ alone. Only the third port is now deficient and a forced
dyadic cycle opens to a path of length $P-1$ between $u,v$.
Attach arms at the two chosen endpoints in each case. The arms
can use only outward branches, which are disjoint between
leaves since their routes avoid the unique direction toward
the rest of the subtree. Distinct attachment edges meet distinct
positions, since a terminal of degree two on $A$ and an internal
vertex of degree three on $A$ both have just one spare incidence.

For a three-port leaf with $u,v$ nonadjacent there is **also**
a choice $Q+2+e$ for a power $Q\ge2$, with the same arms.
Take a two-edge path between $u,v$ if available. Otherwise
identify them in $C$. The merger has degree four without
parallel edges, and only the remaining port is deficient.
The forced cycle switches between the two originals since
$C$ is dyadic-free. Opening gives a path of length $Q$.
This proves the additional choice, which has opposite parity.

In particular any subcollection with disjoint position
intervals gives actual terminal lengths
$$
                   |E(A)|+\sum_i(q_i-\delta_i),
$$
where $q_i$ is chosen independently as above and $\delta_i$
is the corresponding spacing. Add any one fixed return to
obtain simple cycles. This statement preserves exterior
disjointness even before testing the position order. It
does not assert that all the intervals can be replaced at once.
