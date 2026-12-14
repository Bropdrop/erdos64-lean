# One choice for repairs, arbitrary cuts and the width bound

Assume a failure of Erdős 64 and take the [one-deficit minimum
and return region](../../boundary034/rotations/BRIDGE.md) $B,H$.
Write $D(G)$ for total deficit from degree three. We use two
different implications of minimality.

* Every nonempty graph smaller than $B$ with $D\le1$ has a
  simple dyadic cycle.
* Every nonempty **subgraph** of $H$ of order below $|H|$ has
  $D\ge3$, by [subgraph minimality](../../boundary039/minimum/README.md#subgraph-minimality-while-keeping-the-return).

Allow the following larger family of real regions. A region
$F$ is **any vertex-proper subgraph of $H$** with three distinct
ports of degree two, all other degrees at least three, and a
tree in $B$ whose leaves are exactly the ports and whose other
vertices are outside $F$. There is no condition on omitted
incidences in $H$. In particular vertices other than the ports
may have additional neighbors in $H$.

**Theorem.** There is a single dyadic-free $K=J-e$, $J$ simple
and 3-connected, with $|K|\le |H|$ and the ends of $e$ of
degree two in $K$, satisfying all of the following.

1. The [two-region tests](../repairs/README.md) apply with the
   larger family above. The one-region, triangle and two-region
   tests have the same order conditions and length shifts.
2. There is a set $\Sigma$ of at most six vertices such that
   for **any** $A\subseteq V(K)$ with $|A|\ge4$, any component
   $C$ of $K-A$ disjoint from $\Sigma$, and **any** contact
   $v\in A$ of $C$, there is a simple path of power length at
   least two between distinct positions of $A-\{v\}$, with
   interior in $C\cup\{v\}$. When there is only one edge to
   $v$, the interior lies in $C$. With three single attachment
   edges at distinct contacts and $|C|\ge2$ the individual
   tests apply to every pair. The two-region tests apply
   to any two such components and any choices of their pairs.
3. For nonempty $S\subseteq V(K)$, $K-S$ has at most
   $6|S|+24$ components. The [packet 040 treewidth bound](../../boundary040/expansion/WIDTH.md)
   for $K$ and its specified induced subgraphs holds with
   the same exponents and without a degree ceiling.

All assertions concern this choice. In particular there is
no need to assume that a region selected in an earlier, smaller
comparison family was already minimal in this one.

## The completion is automatic

Adjoin a center joined precisely to the three ports of a
region $F$. The resulting graph $J_F$ is 3-connected.

First, $F$ is connected since every nonempty component costs
at least three units of deficit. If $s$ were a cut vertex of
$F$, take any component $U$ of $F-s$. If just one edge leads
to $s$, keep $U$ alone. Otherwise keep $U$ with $s$. Its
deficit is at most one plus the number of ports in $U$
itself. By the subgraph inequality each component would need
at least two ports, impossible. Thus deletion of the center
and at most one further vertex preserves connectivity.

If the center survives a separating deletion of at most two
vertices, a component $U$ away from the center has no port.
Every vertex of $U$ had degree at least three in $F$. Take
$U$ and those deleted vertices having at least two neighbors
in $U$, with all available edges in $F$. Each omitted deleted
vertex costs at most one lost incidence in $U$, and each
included one has deficit at most one. Total deficit is at
most two, again impossible. This proves the completion claim.

## The selection and its sum tests

Use exactly the graph operations of the
[two-region comparison](../repairs/README.md#two-region-completions),
now with the larger regions. Include $H$, the
[single-center and triangle forms](../../boundary040/minimum/COLLAR.md#the-choice-of-region)
on one region, and the two-copy forms of the comparison, with
the indicated rule on an edge between two identified ports.
Minimize order among dyadic-free candidates. The earlier
3-connectivity proofs use only the centered completions and
apply by the preceding paragraph. All port identifications
are between different copies. A copy itself embeds injectively
as a vertex set even when the two originals in $H$ overlap.

For clarity, write $L(F)$ for any one pair's simple internal
path lengths between its ports and $L^+(F)$ for those at least
two. The proofs by opening cycles in the smaller candidates
give the following statements.

* If $|F|+1<|K|$, then $L(F)+2$ contains a power. If
  $|F|+3<|K|$, then $L(F)+\{3,4\}$ contains a power.
* For $j=0,1,2$ and $|F_1|+|F_2|-(2-j)<|K|$ the sum
  $L(F_1)+L(F_2)+j$ contains a power. At $j=0$ one can
  use $L^+$ on both sides.

All these powers are at least four. These are tests on every
pair separately, simultaneously over all qualifying regions.
No assertion that two copies can be used disjointly in $B$
is required. The exterior tree of each copy remains available
in $B$ for that region alone.

Take $\Sigma$ to consist of the terminals in form $H$,
the three ports and all new vertices in a one-region form,
or the images of the six ports in a two-region form. This
includes both ends of $e$.

## An arbitrary set of deleted vertices

Take $A,C,v$ as in the theorem. The component has at least
three distinct contacts in $A$ by 3-connectivity of $J$.
Except in form $H$, the whole of $C$ lies in one real side
$F$. Each edge at $C$ has exactly its incidences in **that
copy** of $F$, since $C$ avoids its ports and all changes
between copies affect only ports. This is the incidence
property used in this proof. It is not required of the
embedding into $H$.

Write $m$ for the number of edges from $C$ to $v$, and
$U=C$ when $m=1$, or $U=C\cup\{v\}$ otherwise. Keep the
edges of $C$ and all edges from $C$ to $v$ if retained.
If two different other contacts have a common neighbor in
$C$, they have a two-edge path. If at least three edges
lead from $C$ to other contacts with no such common neighbor,
the [contact comparison](../../../Erdos64/CollapseContacts.lean)
works unchanged. Add one new vertex joined to the neighbors
of the other contacts in $C$. Only the neighbor losing $v$,
or $v$ itself when kept, can be deficient by one. The graph
is smaller than $B$. Opening the forced cycle at the new
vertex gives the claim, since equal ends would give a
dyadic cycle already in $K$.

There remain exactly two edges to other contacts, with
different outer ends and distinct inner ends $p,q$. The
graph on $U$ just defined is a subgraph of $H$, working
in the one copy of $F$ when applicable. Indeed any retained
$v$ has a representative there by an incident edge from $C$.
Even when $v$ is shared, all its used incidences go to $C$
in the same copy. We need no other edges at $v$. This graph
has order at most $|K|-|A|+1<|H|$. Its deficit is at most
two for $m\ge3$ and at most three otherwise. Thus $m=1,2$
and equality holds at three. A leaf is impossible since
peeling it would lower deficit while leaving a nonempty
graph. It follows that $p,q$ and the third port $r$ (the
lost neighbor of $v$ or $v$ itself respectively) are
distinct vertices of degree two.

It remains to supply a real exterior tree. In form $H$ work
in its edge completion. Otherwise work in $J_F$ for the **one
copy** containing $C$. In this ambient graph all edges leaving
$U$ have inner end among $p,q,r$. Indeed $C$ has no old
port and all its edges are accounted for. Any extra edges
at the retained $v$ leave at $r$. This also covers $v$ equal
to an end of the completion edge in form $H$. There are
vertices outside $U$ in this ambient graph, using the center
in the copy case. Every outside component meets all three
ports by 3-connectivity. Through one such component take a
tree meeting $U$ just at these three leaves. Expand any use
of the completion edge of $H$ by its actual return, or of
the center of $J_F$ by the corresponding part of the old
exterior tree. The replacement has interior outside the old
real region and avoids all already used real vertices. Thus
$U$ is an eligible region.

The one-center test at $p,q$ now gives the desired path on
$A-\{v\}$, since $|U|+1<|K|$. If $C$ has order at least
two with three single attachments, its inner ends are
distinct. Order two cannot supply the required degrees, and
in larger order deleting at most two inner ends cannot
separate a remaining vertex from the outside in $J$. Thus
$C$ itself is an eligible region by taking $m=1$. Its three
pairs pass all [individual length tests](../../boundary040/minimum/COLLAR.md#pricing-the-triangle)
since $|C|+3<|K|$. Any two such components have total order
at most $|K|-|A|$, so the sum tests above apply too.

## Counting components despite omitted incidences

In any real copy $F$ used in the selected $K$, let
$S_F\subseteq V(F)$ be nonempty. From each vertex of $S_F$
select three incident edges in $F$, or all if fewer. If
$F-S_F$ had more than $3|S_F|$ components, some component
would meet no selected edge. Delete this component from
$F$. Every surviving vertex keeps its degree capped at three.
The deleted component cannot contain a port, since the
nonempty survivor would then have deficit at most two.
The survivor therefore has precisely the old ports and
the same exterior tree is still valid. Its centered
completion is 3-connected by the automatic completion
argument.

Using this smaller region in place of that copy gives a
smaller candidate contained in $K$. In particular any rule
on an edge between identified ports is unchanged. The
other copy need not be altered even if it comes from the
same region in $H$. This contradicts the selection.
Consequently the bound $3|S_F|$ holds.

To bound components of $K-S$, first remove in each real
copy all its ports and the preimage of $S$ there. Each
copy gives at most $3(|S|+3)$ components. Restoring up to
six ports increases the count by at most six in the
two-side case. In a one-side case restore up to three ports
and at most one connected part from the added clique.
In form $H$ use the [original component bound](../../boundary037/metric/ORDER.md).
This proves $6|S|+24$, sufficient for the flow and path
order bounds of the [two-region comparison](../repairs/README.md#size-and-transfer).

## The width argument uses this same choice

Use [the arbitrary-boundary proof](../../boundary040/expansion/PENDANT.md)
on an induced subgraph disjoint from $\Sigma$ rather than
merely disjoint from the two ends of $e$. Its arbitrary-set
power paths were just proved. Its equal-power counts and
local loss tests use only $|K|\le|B|$, the smaller-order
implication for $B$, and minimum degree three outside
$\Sigma$. They hold with the very same bounds.

In [case 1 of the width proof](../../boundary040/expansion/WIDTH.md#building-one-unit-at-a-time),
initially forbid all vertices of $\Sigma$ that occur in the
current expanding graph. This replaces at most two forbidden
vertices by at most six. The edge count is still linear
since every vertex-proper subgraph of $K$ is 2-degenerate,
and deleting one terminal suffices when the graph is $K$.
Thus the forbidden-set bound and the bound of $n^{2/5}$ on
omitted vertices are unchanged for large $n$. The induced
graph in the unit construction now avoids $\Sigma$, as do
all small cut components and their cut vertices. The
preceding arbitrary-boundary estimates give exactly the
same flag count. All further steps take place inside the
current expanding graph. They yield
$$
              \operatorname{tw}(R)\le N/D_N^{1/20},\qquad
              D_N=\exp(10^{-6}\sqrt{\log N})
$$
for every sufficiently large induced $R$ of order $N$ with
at most $N/D_N^{9/10}$ exterior neighbors in $K$, including
$K$ itself. This use of the width proof makes no assumption
on the degrees of the ports in $H$.
