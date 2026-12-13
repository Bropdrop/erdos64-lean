# Three components at a common pair give a new choice on the other side

Use the [single selection](SELECTION.md), with its protected
set $\Sigma$. Take **any** set $X$ of at least four vertices
of $K$ and distinct $u,v\in X-\Sigma$. Let $C_i$ be different
components of $K-X$ avoiding $\Sigma$, each with exactly three
edges to $X$, meeting $u,v,z_i$ there, with $z_i\notin\{u,v\}$.
In particular $z_i$ is in $X$. Assume at least three such
components. Singletons are permitted, and the degrees of $u,v$
are unrestricted.

**Theorem.** The $z_i$ are pairwise distinct. For **every**
$i\ne j$ and **every** choice of a third index $k$, there is
a simple path of power length from $z_i$ to $z_j$ with
interior in
$$
                        C_i\cup C_j\cup C_k\cup\{u,v\}.      \tag{1}
$$
Only the indicated attachment edges to $u,v$ and the two
outer edges at $z_i,z_j$ are used, besides edges internal
to the three components. In particular the path avoids the
edge $uv$ and the vertex $z_k$. This changes the pair of
ends on which a power is forced, regardless of the powers
available between $u,v$ in the individual components.

Write $A_{ij\mid k}$ for all lengths of such paths
within these permissions. In fact for powers $Q,R,T\ge4$,
$$
                   Q,\quad R+1,\quad T+2\ \in A_{ij\mid k}.  \tag{2}
$$
Also, if at least four vertices of $K$ lie outside (1),
then for some power $S\ge4$
$$
                 \{S-1,S-2\}\cap A_{ij\mid k}\ne\varnothing. \tag{3}
$$
This last order condition holds, for example, when $|X|\ge6$.
The four powers can be different. The chosen paths need not
use the third component.

## A real comparison even when the two common vertices have high degree

Use a triple of indices $i,j,k$ and keep the three components
with $u,v$ and their six attachment edges there. Omit all
other incidences at $u,v$, in particular any edge $uv$.
Call this graph $F$. In the one- or two-region forms it lies
in **one** real copy of the selection. Indeed each $C_h$
lies in a real copy and $u$ outside $\Sigma$ belongs to a
unique copy. The edges to $u$ put all three in that copy.
Thus $F$ is a subgraph of $H$ in its original labelling,
also when $K=H$. It has order at most $|K|-|X|+2<|H|$.

Let $r_h$ be the inner end of the edge to $z_h$ at $C_h$.
Only $r_i,r_j,r_k$ can have degree below three in $F$.
By the subgraph inequality all three have degree two.
This includes the case where $r_h$ is the sole vertex of
$C_h$. The omission of other edges at $u,v$ is precisely why
we use the larger family of regions in the selection.

To obtain the exterior tree, work in the completion of $H$
in that case, and otherwise in the centered completion of
the single real copy above. Call this ambient graph $J_0$.
All three components avoid its old ports or terminals, and
the edges at each $C_h$ are the same as in $K$. In particular
$z_h$ has an unambiguous representative in this copy, even
if it was a shared port. The graph $J_0-\{u,v\}$ is connected,
and each $C_h$ has just one edge to its outside there.
Removing the three components leaves a connected graph
containing all three $z_h$, since a simple path between
surviving vertices cannot visit a set with just one edge out.
Take a tree there spanning the $z_h$, add the three edges
to $r_h$ and prune to these three leaves. This works even
before proving the $z_h$ distinct. Expand any use of the
artificial center or completion edge by the old exterior
tree or return as in [the selection proof](SELECTION.md#an-arbitrary-set-of-deleted-vertices).
We have the required tree in $B$ whose only vertices of
$F$ are $r_i,r_j,r_k$.

Thus $F$ is an eligible region. Since $|F|+1<|K|$, there
is a simple $r_i$–$r_j$ path in $F$ of length $Q-2$ for a
power $Q\ge4$. Adding the two edges to $z_i,z_j$ gives a
simple dyadic cycle if they coincide. They must therefore
be distinct, giving the first choice in (2).

The vertices $r_i,r_j$ in different components are
nonadjacent in $F$. Adding their edge leaves only one
deficit, so a forced cycle in that smaller graph gives
a path of length $R-1$. They cannot have a common neighbor
in $F$ if both $C_i,C_j$ are nonsingletons: in a
nonsingleton the three inner ends of the attachment edges
are distinct by 3-connectivity, as in the selection proof.
Further, two singleton components with the same contacts
$u,v$ already yield a 4-cycle through $u,v$. Thus at least
one component is a nonsingleton, and its $r_h$ has no
neighbor outside that component in $F$. In particular
$r_i,r_j$ have no common neighbor. Identifying them in
$F$ preserves all other degrees and leaves only one deficit.
A forced cycle opens to an $r_i$–$r_j$ path of power length
$T$, since a cycle using one preimage alone would already
occur in $F$. This proves (2) with the two outer edges
restored. Finally (3) follows from the triangle test for
$F$ when $|F|+3<|K|$.

## The simultaneous arithmetic restriction

For each component let $U_h,V_h$ be the sets of lengths of
simple paths from $z_h$ to $u,v$ respectively, with interior
in $C_h$ and using its attachment edges. Similarly let $W_h$
be the passage lengths from $u$ to $v$ in $C_h$. Set addition
is by all pairwise sums. There is an exact identity
$$
 A_{ij\mid k} =
 (U_i+U_j)\ \cup\ (V_i+V_j)\
       \cup\ (U_i+W_k+V_j)\ \cup\ (V_i+W_k+U_j).             \tag{4}
$$
Indeed a path in (1) first goes through $C_i$ and finishes
through $C_j$. After leaving $C_i$ it cannot traverse it
again because this would require two further incidences at
$u,v$, and there is only one left. Likewise for $C_j$ in
reverse. If it uses both common vertices, the only available
link between them is through $C_k$. Conversely all paths
in each indicated sum concatenate simply, since the
components are different and the common vertices used
occur only once.

In particular if neither $U_i+U_j$ nor $V_i+V_j$ meets the
powers, **each** remaining $k$ satisfies
$$
  W_k\ \cap\
  \bigcup_{b\in (U_i+V_j)\cup(V_i+U_j)}
             \{\,2^e-b:e\ge2\,\}\ne\varnothing.               \tag{5}
$$
The analogous tests for each of the other three targets
in (2)–(3) follow by translation, whenever the two
single-common-vertex sums miss that target. Formula (5)
does not select a common power or prescribe a single
value of $b$ across the different $k$.

## Simultaneous choices using different common pairs

Take any list of such triples, possibly at different common
pairs. For each triple designate two of its $z$ contacts to
be the ends of an edge of an auxiliary graph, and use the
third component for the possible middle passage. Require
the sets in (1) for different triples to be vertex-disjoint
and to avoid **all** designated ends. The designated ends
of different edges may coincide. Every choice from the
corresponding length sets can now be made independently.
A simple cycle on the designated ends, allowing a pair of
parallel edges as a two-edge cycle, lifts to a simple cycle
of the sum length in $K$. No additional order constraint
is needed.

For instance two parallel choices from such triples have
length sets $A_1,A_2$ with $A_1+A_2$ avoiding every power,
but each of
$$
                    A_1+A_2-2,\quad A_1+A_2-3,\quad A_1+A_2-4
$$
meets the powers by the two-region tests. Indeed their
two regions have total order at most $|K|-2$, and both
tested port pairs are nonadjacent. Hence this configuration
forces actual simple cycles of lengths $P_2+2,P_3+3,P_4+4$
with powers $P_j$ allowed to vary. Any disjoint family
on a set of $t\ge2$ designated ends has at most $2t-3$
edges admitting any one specified power length, by the
[common-length proof](../../boundary039/pairs/PACKING.md#counting-private-positions).
No simultaneous use of overlapping triples at the same
$u,v$ is asserted.
