# Prescribed routing with arbitrarily large boundaries

There is **no absolute upper bound** on the number of outlets
here. The main hypothesis compares them to the cyclic edge
connectivity. Let $\lambda\ge5$ and let $Q$ be a primitive
cubic graph as [before](ASSEMBLY.md). Assume every cut with a
cycle on each side has size at least $\lambda$.

Partition a parent region $U$ into at least two connected
children $D$. Suppose the exterior contains a cycle,
$b(U)\le\lambda+1$, and, writing $d=b(D)$ separately at
each child,

* $d\le\lambda+1$, $|D|>d+2$,
* the $d$ outgoing edges of $D$ have distinct endpoints in $D$.

Here $b$ counts outgoing edges. The children are induced as
usual. The assumptions force each to contain a cycle, since
a tree of order $m$ would have boundary $m+2$.

**Theorem.** For **any two prescribed outlets** of the parent
there is a simple path between them in $Q[U]$ visiting every
child. More generally select any positive even number of parent
outlets, at most two at each child, and pair them arbitrarily
outside. There are vertex-disjoint simple visits joining the
selected outlets inside, meeting every child and giving a single
circuit with the outside matching. The path with two prescribed
outlets is obtained by opening that one outside pair.

With an empty prescription, there is a simple cycle meeting every
child. This version also works for $U=V(Q)$ without the exterior
hypothesis. For fixed $\lambda$ both the number of children and
their orders are unrestricted. A single child is never required
to handle more than **three simultaneous visits**.

## Why every local three-visit test succeeds

Each child $D$ has minimum internal degree at least two. An
internal bridge would separate two sides each containing a cycle,
since at most one vertex on each side can have degree less than
two there, and that vertex has at least one remaining neighbor.
Each side has boundary at least $\lambda$ in $Q$, whereas the
boundary sum is $d+2\le\lambda+3<2\lambda$.

So the [local test](README.md) handles any two or four chosen
outlets at $D$. If some six fail, the
[central obstruction](CENTRAL.md) partitions $D$ into
$A,B,S_1,\ldots,S_h$, $1\le h\le3$. Each pocket has boundary at
most $4+(d-6)=d-2$, and $A,B$ have boundary at most $d-3$ each.
All these counts are below $\lambda$. Their complements contain
a cycle in another child. Thus **all the parts are trees**.
There are $2h$ links between them. Summing their boundary sizes
minus two gives
$$
          |D|=d+4h-2(h+2)=d+2h-4\le d+2 ,
$$
a contradiction.

This local argument applies whenever a child has a cyclic
complement. At $d=\lambda$, distinctness of inner endpoints is
automatic for connected children of the indicated order. Removing
a vertex incident to at least two outgoing edges would leave a
set of boundary at most $d-1$ and order above $d+1$, necessarily
containing a cycle.

## A bounded-degree packing of two trees

Here are the matroid details used for the spanning construction.
Let $J$ be a loopless multigraph on $p\ge2$ vertices. Suppose
edge weights $0\le x_e\le1$ satisfy
$$
       x(\delta(\mathcal P))\ge2(|\mathcal P|-1)
$$
for every partition of its vertices, counting each edge crossing
between parts once. If the sum of weights at each vertex $v$
is at most an integer $c_v$, then $J$ has two edge-disjoint
spanning trees whose **union** has degree at most $c_v+1$
at each $v$. One may omit degree requirements at any vertices.

This is the upper-degree case of degree-bounded matroid basis
rounding. We include a proof to specify the additive allowance.
Use the [matroid union rank formula](../routing/README.md#a-quota-calculation)
for the union of two copies of the graphic matroid. There is a
fractional basis $0\le y\le x$. Indeed maximize $y(E)$ subject
to these bounds and $y(L)\le r(L)$ for every edge set $L$.
Every edge with $y_e<x_e$ lies in a tight rank set, since
otherwise its weight could increase. Tight sets are closed
under union and intersection by submodularity. For the union
$A$ of those tight sets, possibly empty,
$$
 y(E)=r(A)+x(E-A)
 \ge\min_{\mathcal P}
       \big(2(p-|\mathcal P|)+x(\delta(\mathcal P))\big)
 \ge2p-2 ,
$$
using $x_e\le1$ on the crossing edges in $A$.
Thus $y(E)=r(E)=2p-2$, as needed.

Take an extreme point of the fractional basis polytope with
the degree upper bounds. There is no longer a constraint
$y\le x$. Delete variables equal to zero and contract elements
equal to one, subtracting their degree contributions from all
active budgets. These operations leave a feasible fractional
basis for the remaining matroid. Indeed a zero coordinate can
be deleted without lowering the rank by the basis sum, and
for a one coordinate the rank inequalities with that element
included give the contracted rank inequalities. Drop a degree
constraint if its support now has size at most the remaining
integer budget plus one. This will guarantee its final bound
for every subsequent choice. Repeat with a new extreme point
until integral.

To verify progress, suppose there are $m>0$ strictly fractional
coordinates of total rank $r$, with no integral coordinates
left. Rank equalities have dimension at most $r$. In detail,
take a maximal chain of tight sets from the empty set to the
whole ground set. Each nonempty difference of consecutive
sets has positive integral weight, so there are at most $r$
differences. No other tight set can split one of them, since
intersection with the larger set followed by union with the
smaller would refine the chain. Thus chain rows span all tight
rank equalities.

At least $m-r$ tight degree rows are needed for an extreme
point. If no row can be dropped, each tight row has sum
at least two of the slacks $1-y_e$ over its support. Each
element occurs in at most two degree rows. Hence the number
of tight rows is at most $m-r$. At equality each remaining
element occurs in exactly two tight rows, so their sum is
twice the whole-set rank row, a linear dependence. Full
dimension of the tight equalities is impossible. This proves
progress and the claimed rounding. A basis of size $2p-2$
splits into two spanning trees.

## Restoring the chosen boundary

Let $J$ be the quotient on the children alone, keeping edges
between them. A partition into $q\ge2$ parts has at least
$(\lambda q-b(U))/2$ crossing edges. Indeed each part
contains a cycle and so does its complement. Thus the uniform
weight $x_e=4/(\lambda-1)$ meets the partition bound because
$$
                 \lambda q-(\lambda+1)\ge(\lambda-1)(q-1).
$$
This estimate also works for the whole graph case.

Let $a_v$ count selected outlets at a child contracted to $v$.
By hypothesis $a_v\le2$. Their edges do not occur in $J$, so
$$
         x(\delta_J(v))+a_v
          \le\frac{4(\lambda+1-a_v)}{\lambda-1}+a_v\le6 .
$$
Round with $c_v=6-a_v$. Take the first spanning tree and add a
subset of the second making all degrees even when the selected
incidences are counted. The set of parity errors is even. Use
each second-tree edge exactly when one of its sides has an odd
number of errors. Summing from the leaves proves the correction.

Join the selected incidences by their outside matching. The result
is connected, spanning and even, with degrees at most seven,
hence at most **six**. Take an Euler circuit and
[replace one child at a time](DEPTH.md#why-the-test-is-exact)
using the established local tests. This proves the theorem.

The same conclusion holds for any even prescription for which
$x(\delta_J(v))+a_v\le6$ at every child, without imposing
$a_v\le2$ separately. The arbitrary pair assertion uses only
the two-incident allowance.

## Unbounded branching and depth

A hierarchy of these pieces can be handled without checking
how the top two outlets are distributed at intermediate levels.
Suppose children partition every nonleaf parent, and the final
leaves meet the hypotheses for $D$ above. Use **all leaves
at once** as the partition in the theorem. The resulting path
through all leaves visits every intermediate region as well.
In particular a tree of positive linear size in a growing
root has a positive linear number of leaves, since every
nonleaf has at least two children. The local path theorem then
forces a dyadic cycle for bounded root boundary. The following
argument removes the need for even that fixed bound.

## A uniform packing consequence

Fix $\epsilon>0$. Take a region $V$ with $n$ sites and $b(V)$
edges out. Choose $p\ge\epsilon n$ disjoint connected induced
children inside it. Suppose their union $U$ has boundary
$b(U)$. We do **not** require them to cover $V$ or $U$ to be
connected. There are absolute $\delta>0,N<\infty$ depending
only on $\epsilon$ such that if
$$
                    n\ge N,\qquad b(V)+b(U)\le\delta n ,
$$
then the expansion on $V$ has a simple dyadic cycle under
any of the seven assignments, including all singletons, in
either of the following regimes.

* $Q$ has cyclic edge connectivity at least $\lambda\ge5$
  and the children meet the local size, distinctness and boundary
  conditions of the theorem.
* $Q$ has cyclic edge connectivity at least $\lambda\ge4$,
  each child contains a cycle, has distinct inner outlet
  endpoints and has boundary at most $\lambda$.
  Here no extra size beyond containing a cycle is needed.

In particular this applies to the above trees with a positive
linear number of nodes, taking $V=U$ the root and halving
the density parameter. Indeed every child has a cyclic
complement in the other children and hence at least $\lambda$
outlets, so under distinctness $p\lambda\le n$. Thus
$\lambda$ is bounded by the density and the root's boundary
at most $\lambda+1$ is negligible.

To prove the packing statement suppose there is a sequence of
failures with $n\to\infty$ and $b(V)+b(U)=o(n)$. In both regimes
$p\lambda\le n$ for large indices. Combine the entire exterior
of $U$ and one chosen child into one formal vertex $z$, even
if its preimage is disconnected. Contract the remaining children.
All nontrivial cuts have size at least $\lambda$ by the cyclic
hypothesis. The degree of $z$ is at most $b(U)+\lambda+1$.

On this quotient give every edge weight $4/\lambda$. In
partitions with $q\ge2$ there are at least $\lambda q/2$
crossing edges, so the tree lemma applies. Do not constrain
$z$. In the first regime every other weighted degree is at
most $4(\lambda+1)/\lambda\le5$, so an even spanning support
as above has degrees at most six there. In the second regime
each such weighted degree is at most four, so the even degrees
are at most four. Every child in the second regime is bridgeless
by the same internal bridge argument, since
$\lambda+2<2\lambda$. Thus every requested linkage works in
both cases.

Take a single Euler circuit, realizing each child other than
$z$ while preserving one circuit. Remove all occurrences of
$z$, keeping each realized path even when both adjoining links
were removed. This leaves at most $(b(U)+\lambda+1)/2=o(n)$
disjoint simple paths in $Q[V]$, covering at least $p-1$
sites. The [carrier path bound](../../boundary048/local/CORES.md#a-uniform-bound-on-passage-coverage)
contradicts dyadic exclusion in the actual expansion on $V$.

The packing assumption matters. The proof does not force the
existence of many bounded pieces whose boundary sizes are so
close to the cyclic edge connectivity.

## Arbitrary gaps for boundaries through seven

There is a stronger conclusion at these smaller widths, using the
[five-edge terminal theorem](../hyper/FIVE.md). For any $\epsilon>0$
there are $\delta>0$ and $N<\infty$ with the following property in
a primitive cubic $Q$. In $V$ of size $n\ge N$ suppose there are
at least $\epsilon n$ pairwise disjoint connected sets $D$ with
$$
             d=b(D)\le7,\qquad |D|>d+2.
$$
Write $r$ for the maximum number of pairwise disjoint four-edge
shores wholly in $V$, in the [shore convention](../hyper/README.md).
If $b(V)+r\le\delta n$, every one of the seven-region assignments
on $V$ gives a simple dyadic cycle in its expansion. **No bound**
on the edges leaving the union of the chosen sets is needed.
In particular $r=0$ in cyclically 5-edge-connected $Q$.
Inner outlet endpoints need not be distinct.

For the proof, replace each $D$ by one internal markable piece
as follows. We may take $n$ large enough to have at least
two original sets. Every complement in the construction
contains a whole other set and hence a cycle. Delete any vertex
of internal degree one, decreasing both order and boundary by
one and keeping connectivity. A cycle persists since the initial
set has order greater than its boundary. Thus the remaining
piece has internal minimum degree two, still has order greater
than its new boundary plus two, and has boundary between four
and seven by primitivity.

If this piece has a bridge, each side contains a cycle and
their boundaries sum to at most nine. Each boundary is at least
four, so a side has boundary four. If the piece is bridgeless
and some pairing test through six incidences fails, the partition
in the local argument above has a cyclic part, by the same
tree count. Its boundary is at most five. In either case
take such a connected cyclic part with boundary four or five.
Again prune degree-one vertices. Its boundary stays at least four
and the inner ends are now distinct, giving an ordinary
four- or five-edge shore, as its order is at least its boundary.
In all other cases use the bridgeless piece itself, which passes
every required test.

Now apply the [cut repair and path construction](../hyper/DEFECT.md)
to these disjoint pieces. The repair count there is at most
$r$. On any sequence with $b(V)+r=o(n)$ it yields $o(n)$
disjoint paths in $Q[V]$ together visiting at least
$\epsilon n-o(n)$ sites. This contradicts the same
[carrier path bound](../../boundary048/local/CORES.md#a-uniform-bound-on-passage-coverage)
if the expansion is dyadic-free. The sequential contradiction
again gives uniform $\delta,N$.
