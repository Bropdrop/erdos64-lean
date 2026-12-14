# Routing through arbitrarily many pieces with up to six exits

The issue with a spanning Eulerian subgraph of a quotient is
that it can ask a piece to route three or more visits at once.
Here we reserve edges **simultaneously** before fixing parity,
so that two visits always suffice. We also give a
[complete obstruction at a six- or seven-edge parent](SIX.md).

## A quota calculation

Let $H$ be a finite loopless 4-edge-connected multigraph
on at least two vertices.
Either set $J=H,d=0$, or delete one vertex $t$ and set
$J=H-t,d=d_H(t)$. Assume $p=|V(J)|\ge1$. Write $b(A)$ for
the size of a cut in **$H$**, and $d_v=d_H(v)$. All edges
are individually labelled, including parallel ones.

**Claim.** If $d\le5$, choose any nonnegative integer quotas
$f_v$ satisfying
$$
          \sum_v\max(0,f_v-(d_v-4)/2)<3-d/2 .
$$
We can assign each $v$ its quota of incident edges of $J$, all
assigned edges distinct globally, so deleting them together
leaves two edge-disjoint spanning trees. In particular take
$f_v=\lfloor(d_v-4)/2\rfloor$ everywhere. At $d=0$ we can
round up instead at any five odd-degree vertices.

Use the union $M$ of two copies of the graphic matroid of $J$.
By the matroid union theorem its rank on edges $L$ is
$$
       r(L)=\min_{\mathcal P}
       \left[2(p-|\mathcal P|)+e_L(\mathcal P)\right],
$$
where the minimum runs over partitions of $V(J)$ and $e_L$
counts crossing edges. Indeed, in the union formula take the
components of the set charged twice its graphic rank, and
conversely take all within-part edges of $L$. The full edge
set has rank $2p-2$ since a partition into $k\ge2$ parts has
at least $\lceil(4k-d)/2\rceil\ge2k-2$ crossing edges.

For any $S\subseteq V(J)$ write $D$ for all edges of $J$
touching $S$ and $e_D(A)$ for the number inside $A$. Whenever
the full rank is $2p-2$, the dual rank is exactly
$$
 \begin{aligned}
 r^*(D)&=|D|+r(E(J)\setminus D)-(2p-2)\\
 &=\min_{\mathcal P}\left[
 2-d/2+\sum_{A\in\mathcal P}\left(e_D(A)+(b(A)-4)/2\right)\right].
 \end{aligned}                                                    \tag{1}
$$
Indeed the sum of the cut sizes counts each crossing edge
twice and the $d$ deleted incidences once. For $S\ne\varnothing$
each part contributes at least $\sum_{v\in A\cap S}(d_v-4)/2$.
If $A\subseteq S$, its term is $\sum_{v\in A}d_v/2-2$.
Otherwise, with $R=A\setminus S$, it equals
$$
             \sum_{v\in A\cap S}d_v/2+(b(R)-4)/2 .
$$
Here $R$ is a nonempty proper set in $H$. Therefore
$r^*(D)>\sum_{v\in S} f_v-1$. Integrality gives the desired
inequality even at $d=5$.

Apply Rado's independent transversal theorem in the dual to
$f_v$ copies of each incident star in $J$. A subfamily uses
at most $\sum_{v\in S} f_v$ copies when its vertex set is $S$,
and its union is $D$. These are exactly the rank conditions.
For clarity, the independent transversal argument is induction
on the number of sets. If a proper nonempty subfamily is tight,
choose its representatives first, then contract them. They span
its union, so subtracting the tight rank from the inequalities
for enlarged families proves the remaining inequalities. If no
such family exists, take any nonloop from one set and contract
it. Every nonempty remaining inequality had slack at least one.
The one-set case is immediate. Independence in the dual means
that the complement still has full rank, proving the claim.

For comparison, the unrooted bounded-degree problem is related
to Hasanvand's results on [spanning trees and degrees](https://arxiv.org/abs/1806.00135)
and [spanning Eulerian subgraphs](https://arxiv.org/abs/2205.09715).
We need control after deleting the parent, with specified
incidences put back. Formula (1) also works beyond the simple
quota bound whenever full rank holds.

## Prescribed exits and actual paths

For $d\le5$ select any even subset of the $d$ edges at $t$,
or none in the unrooted case. In $J$ take one of the remaining
spanning trees. Add a subset of the other to make the total
degree at each vertex even **including the selected edges**.
This is possible because the set of parity errors is even.
Use each second-tree edge exactly when one side contains oddly
many errors. The connected spanning support in $J$ has total
degree, counting the selected incidences, at most
$$
              d_v-\lfloor(d_v-4)/2\rfloor=\lceil d_v/2\rceil+2 .
$$
After rounding down to even this is at most four for $d_v\le6$
and at most six for $d_v\le10$. For $p=1$ the two trees are
empty, and a nonempty prescription uses its selected edges.

Apply this to a simple 3-connected cubic graph $Q$ whose
three-edge cuts all isolate a vertex. Partition a parent into
disjoint induced 2-connected children of boundary at most six.
Contract each child and make the exterior one vertex $t$,
discarding loops. Require at least two exterior sites if
present. Every nontrivial division of these groups costs at
least four, even for disconnected exterior. Each child has
distinct inner endpoints at its boundary since it has internal
minimum degree two. For the parent prescriptions use distinct
inner endpoints too, as holds in a 2-connected parent.

At any child, a prescribed pair can be joined by a simple path.
On four prescribed endpoints at least two of the three pairings
can be realized by two vertex-disjoint simple paths. For any
split into two pairs, Menger gives disjoint paths across the
split, hence a pairing different from the split itself.

Now pair the selected parent edges by **any outside matching**,
regarding each pair as one labelled virtual edge, possibly a
loop. Take an Euler circuit. At each child in turn cut the
circuit at its visits. The other segments give an outside
pairing there. With four ends just one pairing closes separate
circuits, so an available pairing keeps one circuit. With two
ends the choice is forced. Replace the transitions by the
actual paths. Previously realized pieces stay intact even when
a segment reverses. The paths are disjoint within a child and
the children are disjoint. Opening the virtual edges therefore
gives disjoint simple paths meeting **every child**. For two
prescribed ends this gives one path. For four it realizes at
least two different pairings, since for every outside pairing
one can realize a different one. For no selected ends and at
least two children we get a simple cycle. Its length counts
all used inter-child edges plus all actual internal path lengths.

This proves the two- and four-end property at every parent of
boundary at most five, for arbitrary branching. It works
recursively when the children themselves have that property
with the requirement to meet all their designated leaves.
See [the six- and seven-edge version](SIX.md) and the
[alternative using stronger child data](../ports/DEPTH.md).

## No bound on the exterior when the ends are free

Suppose $Q[U]$ contains $k\ge2$ disjoint 2-connected pieces
with at most six outgoing edges each in $Q$. Put all other
vertices of $Q$ into a single group $t$, including sites of $U$
outside the pieces. If this group has just one site, add one
piece to it, losing at most one visit. If empty omit $t$.
Apply the **unrooted** calculation on the whole quotient,
with no degree restriction on $t$. Realize the single circuit
at all groups except $t$, opening there. If $t$ is absent,
break one edge. The resulting paths in $Q[U]$ meet at least
$k-1$ pieces and number at most $1+d_H(t)/2$ (take degree
zero if absent). Here $d_H(t)\le b(U)+3r+6$, where $r$ counts
sites of $U$ missed by the original pieces. This proof allows
the pieces to be of different sizes and the uncovered sites
to have arbitrary contacts. One may even allow five pieces of
boundary seven by rounding up their quotas.

**Consequence.** For every $\epsilon>0$ there is $C_\epsilon$
such that if $m=|U|$, $k\ge\epsilon m$ and the region or its
[seven-region expansion](../../boundary046/obstruction/README.md#seven-exact-regions)
is dyadic-free, then
$$
                   m\le C_\epsilon(1+b(U)+r).
$$
Use the [local path bound](../../boundary048/local/CORES.md)
at $\epsilon/2$, absorbing bounded exceptions. If a boundary-seven
piece was moved to $t$, replace the additive six above by seven.
In particular in large dyadic-free whole cores **every packing
of disjoint cycles of length at most six misses a positive
fraction of the sites**. Take the induced pieces on their
vertices, including any chords. If they cover half the sites
then $k\ge m/12$. This conclusion places no bound on the
number of cycles in the packing or on the topology outside it.
It gives no such estimate yet for an arbitrary packing of
longer cycles.
