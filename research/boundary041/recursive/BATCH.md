# Splitting many expanding parts with one exterior charge

Use [the three ambient settings](README.md). Let $r$ be
sufficiently large. Take pairwise disjoint induced graphs
$G_i$ of orders $m_i\in[r,2r)$ with no edges between them.
Suppose each has vertex expansion at least $1/D_{m_i}$.
Let $X$ be any set disjoint from all these graphs containing
every outside neighbor in $R$ of their union. Write
$M=\sum_i m_i$.

**Batch lemma.** By deleting at most
$$
                      M/D_r^{1/5}+D_r^{2/5}|X|
$$
vertices of these graphs, all the remaining components in
them can be made to have order at most $D_r^4$. We impose no
size restriction on $X$. In particular the statement is
allowed to be vacuous when $X$ is very large.

The argument uses [packet 040's width proof](../../boundary040/expansion/WIDTH.md)
but takes a cut from the failure of its construction at
whatever boundary is present. It does not need a lower
bound on the treewidth of $G_i$ or its torso.

## What failure of one construction gives

Temporarily fix $G_i$ and abbreviate $m=m_i$, $D=D_m$.
Attempt to construct the families of units in
[periodic placement](../../boundary040/expansion/PERIOD.md)
in this graph. The procedure at each step is the one in
[building one unit](../../boundary040/expansion/WIDTH.md#building-one-unit-at-a-time).
We recall the needed details to specify exactly when to stop.

* Forbid at least four vertices, all previously used units
  including their trees, and all vertices of degree greater
  than $m^{7/10}$ in $G_i$. Also forbid the two possible
  completion terminals in case 1 and all vertices of degree
  below three in $R$ in case 3, when present. The number
  of high-degree vertices is $O(m^{3/10})$ in cases 1 and
  3 by smaller-order minimality as in the width proof. In
  case 2 there are none.
* Use [candidate trees and pruning](../../boundary040/expansion/UNBOUNDED.md#retaining-access-despite-large-degrees).
  They require only expansion and the small forbidden set.
  They give an induced subgraph $F$ of $G_i$ omitting at
  most $m^{2/5}$ vertices, with expansion at least
  $\beta=1/(64D)$. After any two deletions there are
  accessible surviving candidate trees as in that proof.
  Vertices of $F$ seeing those trees number at most
  $m^{4/5+o(1)}$.
* Form the [3-connected torso](../../boundary040/expansion/TORSO.md#removing-small-sides)
  $J$ of $F$. Its order is at least $\beta |F|/4$ and
  its expansion at least $1/(128D)$. Each omitted component
  has order at most $2/\beta$ and one or two neighbors in $J$.
  Neighbor pairs are edges of $J$.
* Use the [flags of the width proof](../../boundary040/expansion/WIDTH.md#charging-the-flags).
  The exceptions in $F$ are its cut vertices, contacts of the
  candidate trees, and the following losses. In case 2 use all
  vertices of $F$ having a neighbor outside $F$ in $R$. In
  cases 1 and 3 use all vertices seeing two or more outside
  neighbors in $R$, and all vertices of an inclusion-maximal
  disjoint family of two-edge paths in $F$ joining distinct
  vertices that see the outside. Flag each exceptional vertex
  retained in $J$ and the one or two neighbors of any omitted
  component containing an exception.

Let $L=\lfloor D^{1/4}\rfloor$. Take an inclusion-maximal
collection of vertex-disjoint cycles of length at most $L$
in $J$. For each such cycle $C$ let $A_C$ consist of $C$
and all components of $J-V(C)$ except the unique one
larger than half the torso. These sets have order at most
$(1+128D)L\le D^2$, and the inclusion-maximal ones are
pairwise disjoint and cover the chosen cycles, by
[the outermost-cycle argument](../../boundary040/expansion/CYCLES.md#short-cycles-and-the-components-they-separate).
Those facts use only the size and expansion of $J$.

If some maximal $A_C$ contains no flag, the
[peripheral cycle proof](../../boundary040/expansion/CYCLES.md#the-peripheral-cycle)
finds an induced cycle there with connected complement.
The [three-arm and congruence argument](../../boundary040/expansion/UNBOUNDED.md#reaching-the-cycle-from-three-directions)
now gives the next unit. Indeed the only conditions it
uses on the exceptions are local. The paths replacing the
cycle edges meet no cut vertex or candidate-tree contact
in their interiors or poles. Internal vertices have degree
at least two, and two of degree two cannot have a common
neighbor there, by the loss flags and maximality of the
two-edge paths. In case 2 they even have degree at least
three. The same reasoning applies in cases 1 and 3 because
$F$ avoids the designated terminals or deficient vertices.
The length bound $D^2$ on the peripheral cycle suffices.

If this were possible throughout, periodic placement would
give a simple dyadic cycle inside $G_i$, which is forbidden.
So there is a step at which **every** maximal $A_C$ contains
a flag. Fix its $F_i=F$, $J_i=J$ and $f_i$ flags. This
includes the possibility of an empty family of short cycles.
In particular there are at most $f_i$ maximal $A_C$.

## A common charge for flags

Let $Y$ be $X$ together with all vertices of every
$G_i-F_i$. Then
$$
             |Y|\le |X|+\sum_i m_i^{2/5}
                    \le |X|+M/r^{3/5}.
$$
For every $F_i$ this same set is disjoint from it and contains
all its outside neighbors. It has size at least four in
the nonempty case. We claim
$$
           \sum_i f_i=O\big((|X|+M/r^{1/10})\log(2r)\big).    \tag{1}
$$
The common exterior is essential here.

For each cut vertex $v$ of each $F_i$ put $A_v$ equal to
$v$ and the small components of $F_i-v$ as in the
[cut-vertex count](../../boundary040/expansion/PENDANT.md#disjoint-witnesses-for-the-outermost-cuts).
Each inclusion-maximal such set costs at most two flags for
all its cut vertices together. In fact only $v$ could belong
to the torso by the large-component property of that torso.
If retained, the small sides have only $v$ as a possible
torso neighbor. Otherwise the whole connected set lies
in one omitted component. The maximal sets are disjoint
even across the different graphs.

In case 2 each maximal set must contain a vertex seeing
$Y$, since otherwise the deletion of $v$ would disconnect
$R$. There are at most $\Delta |Y|$ such vertices in all,
also accounting for the loss exceptions.

In cases 1 and 3 choose **one** power-length path for each
maximal $A_v$ with ends in $Y$ and interior in $A_v$.
In case 1 use [the deleted-set proof](../../boundary040/expansion/PENDANT.md#a-deleted-set-in-place-of-a-path)
with $Y\cup\{v\}$. A small component at $v$ is an entire
component of $R-(Y\cup\{v\})$, as there are no edges from
$F_i$ to any vertex outside $F_i\cup Y$. In case 3 use
[the analogous power-path proof](../../boundary040/expansion/WIDTH.md#the-power-path-in-case-3)
with $Y$ as the exterior. The resulting paths have disjoint
interiors in the full collection and length at most $2r+2$.
For each power of two separately their end pairs form a
simple 2-degenerate graph on $Y$, by the
[equal-length argument](../../boundary039/pairs/PACKING.md#counting-private-positions).
Indeed repeated ends would give a dyadic cycle and a subgraph
of minimum degree three would force a smaller-order dyadic
cycle lifting by that power factor. The order comparison is
valid since $Y$ omits the nonempty $F_i$, and $|R|\le |B|$
in case 1, where $B$ is the one-deficit minimum. Thus the
maximal sets total $O(|Y|\log(2r))$.

For the two types of loss exceptions use the
[two local tests](../../boundary040/expansion/PENDANT.md#two-local-losses)
across all $F_i$ at once. The first incidences give length
two through distinct interior vertices and the chosen
two-edge paths extend to length four with disjoint interiors.
Each test uses the same equal-length argument separately.
Thus these exceptions give $O(|Y|)$ flags altogether.
With the candidate-tree contacts the total is (1).

## Paying for the cycles and the remaining forest

Return to each fixed failure. Delete the cycles defining
its maximal $A_C$, at cost at most $f_i L$ in the torso.
The remaining parts inside these sets are separated from
the outside and each has order at most $D^2$. Outside the
union of the maximal sets there is no cycle of length at
most $L$, by maximality of the original disjoint collection.
The [shell deletion estimate](../../boundary040/expansion/CYCLES.md#a-forest-after-a-small-deletion)
on that outside graph leaves a forest for a cost of at most
$8m\log m/L$ more vertices. This leaves a forest and separate
components of order at most $D^2$ in the torso.

The next step keeps the cost independent of degrees. Give
each torso vertex weight one **plus** the sum of the orders
of all omitted components neighboring it. An omitted component
having two neighbors is counted twice. The total weight is at
most $2m$. On each remaining torso component of order at most
$D^2$ outside the forest, delete the whole component if
its weight exceeds $D^3$. This costs at most $2m/D$ vertices.
On each tree of the remaining forest, root it and process
from leaves to root. If a vertex together with the remaining
parts below it has weight greater than $D^3$, delete just
that vertex. Each resulting part below the deletion has
weight at most $D^3$ by the earlier steps. Charge this
deletion to the weight at that vertex and in those detached
parts, never charged again. This costs at most $2m/D^3$.

In $G_i$ delete the omitted $G_i-F_i$ as well as the
indicated torso vertices. Every surviving connected component
that meets the torso has all its torso vertices in one
remaining torso component. Its order is bounded by the
weight of that component, even for omissions whose second
neighbor was deleted. A component missing the torso lies
in just one omitted component of order at most $2/\beta$.
Thus all orders are at most $D^3$ for sufficiently large $r$,
hence at most $D_r^4$.

The total number deleted is bounded by
$$
  \sum_i \left(m_i^{2/5}+f_i L_i+
      \frac{8m_i\log m_i}{L_i}+\frac{2m_i}{D_{m_i}}+
      \frac{2m_i}{D_{m_i}^3}\right),\qquad
       L_i=\lfloor D_{m_i}^{1/4}\rfloor .
$$
Since $D_{2r}/D_r\to1$ and $\log(2r)=D_r^{o(1)}$, (1)
bounds this by $M/D_r^{1/5}+D_r^{2/5}|X|$ for large $r$.
This proves the lemma.
