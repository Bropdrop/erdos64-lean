# Splitting within nearly closed regions

A **dyadic** cycle is a simple cycle of length $2^k$ with $k\ge2$.
All finite graphs here are simple. A sequence of graphs of orders
$n\to\infty$ is uniformly hyperfinite if for every $\epsilon>0$
one can delete at most $\epsilon n$ vertices and leave components
of bounded order, with the bound independent of $n$.

**Theorem.** Let $G$ range over a sequence of dyadic-free graphs of
orders $n\to\infty$, each admitting a 3-connected completion $J$
on its own vertices by $o(n)$ added edges. Assume that on every
subsequence we can pass to a further subsequence with sets $Y$ of
$o(n)$ vertices satisfying the following two conditions for $R=G-Y$.

1. Degrees in $R$ are uniformly integrable. This means that the sum
   of the degrees above a threshold $d$, divided by $n$, tends to
   zero on first taking the upper limit along the sequence and then
   sending $d$ to infinity.
2. For every fixed $b$, the union of connected sets of order at most
   $b$ with **at most one** external neighbor in $R$ has order $o(n)$.

Then the sequence is uniformly hyperfinite. In particular the
[path obstruction](../../boundary044/speed/HUBS.md) applies,
so every packing by $o(n)$ vertex-disjoint simple paths covers
$o(n)$ vertices. Call this last conclusion (P).

Uniform integrability in $G$ itself suffices. Take $Y=\varnothing$.
Every set in condition 2 must contain an endpoint of an added
edge, since otherwise the completion could not be 3-connected.
Every fixed-radius neighborhood of $o(n)$ vertices still has order
$o(n)$ by truncating degrees, then iterating. In particular **a
fixed maximum degree suffices**, without any extra degree or
connectivity requirement on $G$. For arbitrary degrees see the
[bounded reduction alternative](REDUCTION.md).

This removes the splitting hypothesis in the indicated theorem of
packet 044. The [previous quantitative splitting](../../boundary041/recursive/README.md)
does cover 2-connected graphs of bounded degree and minimum degree
three. It does not directly cover arbitrary induced regions whose
boundary is $o(n)$ on the scale of the region. Its batch charge
multiplies that boundary by an unbounded factor at the largest
scales. We replace that charge by connecting flags in sublinear
total order. The key new step is that **linearly thin balls cannot
pay for a positive fraction of this cost**, even after hub deletion.

## Preparing the pieces

It suffices to work along a further subsequence with the two
properties. Indeed failure for some $\epsilon$ gives a sequence
where the smallest achievable component cap tends to infinity.
Use the [average degree bound of Liu and Montgomery](../../boundary041/recursive/UNIVERSAL.md#relation-to-earlier-results)
to fix $D$ such that the total of $w(x)=1+d_R(x)$ is at most
$Dn$. Write $w(A)=\sum_{x\in A}w(x)$. Use a large integer $L$,
then a cutoff $\Delta=\Delta(L)$ such that deleting vertices with
$d_R>\Delta$ costs total weight at most $n/L$ for all sufficiently
late indices. Take an order threshold $s$ sufficiently large
depending on $L,\Delta$. In what follows a bound $o_L(n)$ means
the upper limit of the ratio to $n$ tends to zero as $L$ tends
to infinity. We can increase $s$ at each $L$ as necessary.
Constants in $O(n/L)$ are independent of $\Delta$ and $L$.

Use the decreasing function
$$
 \phi(k)=\frac{1}{L(1+\log^+(k/L))^2},\qquad
 \log^+ t=\max(0,\log t).
$$
While a component of order greater than $s$ has a cut with smaller
side **by weight** of weight $k$ and fewer than $k\phi(k)$ crossing
edges, remove all those edges. Ignore components of order at most
$s$. All components are induced on their own vertex sets. The cost
is $O(n/L)$ edges. Indeed charge the smaller side $\phi(k)$ per
unit weight. Each subsequent charged size at a vertex is at most
half the previous size. For $k\le s$ a vertex pays at most once
since the whole side then has order at most $s$. For $k>s$ use
the sum over dyadic ranges starting at $L$, taking $s>L$.
The sum is $O(1/L)$.

Write $G_i$ for the remaining components of orders $m_i>s$.
In one such component put $m=m_i$, $D_m=\exp(10^{-6}\sqrt{\log m})$
and
$$
 \alpha_m=\phi((1+\Delta)m)/(1+\Delta),\qquad \beta_m=\alpha_m/64.
$$
Vertex expansion is at least $\alpha_m$. For an order-$k$ side
with $k\le m/2$, both sides have weight at least $k$ and each
external neighbor accounts for at most $\Delta$ crossing edges.
For large $s$ we have $\alpha_m\ge1/D_m$. Here and below
thresholds on $m$ can depend on $\Delta,L$.

## The failed construction and its flags

We use the [unit construction](../../boundary041/recursive/BATCH.md#what-failure-of-one-construction-gives)
and [stronger pruning](../../boundary041/recursive/UNIVERSAL.md#a-failed-construction-inside-each-component).
We detail the parameters and exceptions, since the hypotheses on
the ambient graph have changed.

In $G_i$ attempt to build the disjoint units for each odd prime
through $\lceil D_m^{30}\rceil$ and for four. The
[periodic placement theorem](../../boundary040/expansion/PERIOD.md)
would give a dyadic cycle in $G_i$ if all constructions succeeded.
At each step forbid at least four vertices and the earlier units
with their trees. The bound $\Delta<m^{7/10}$ makes extra exclusions
for degrees unnecessary. The [two prunings and candidate trees](../../boundary040/expansion/UNBOUNDED.md#retaining-access-despite-large-degrees)
give an induced $F_i\subseteq G_i$ missing at most $m^{2/5}$ vertices,
with expansion at least $\beta_m$ and the same accessibility after
any two deletions. The factor 64 uses the starting expansion
$\alpha_m$, once losing a factor eight before choosing the trees
and once after setting them aside. All bounds requiring only
$1/(64D_m)$ still hold.

Use the [3-connected torso](../../boundary040/expansion/TORSO.md#removing-small-sides)
$T_i$ of $F_i$. It has order at least $\beta_m|F_i|/4$, expansion
at least $\beta_m/2$, and each omitted component has order at most
$2/\beta_m$ and at most two torso neighbors, made adjacent if two.
Mark exceptions in $F_i$ as follows.

* Mark every cut vertex, every endpoint of an added completion edge
  and every vertex having a neighbor in $R-F_i$. This includes
  contacts of candidate trees.
* Mark every vertex seeing at least two vertices of $Y$ in $G$.
  Also mark all vertices on an inclusion-maximal disjoint family
  of two-edge paths in $F_i$ with both ends seeing $Y$.

Flag a retained exception and the at most two torso neighbors of
each omitted component containing an exception. An induced cycle
of length at most $D_m^2$ in $T_i$ avoiding flags and having
connected complement supplies the next unit by the
[three-arm argument](../../boundary040/expansion/UNBOUNDED.md#reaching-the-cycle-from-three-directions).
Indeed the positions and interiors of the edge replacements on
it avoid cut vertices and tree contacts. Unmarked interior
vertices have degree at least two since their only possible lost
incidence is to $Y$. Two of degree two cannot share an unmarked
neighbor there by maximality of the two-edge paths. These are
the degree hypotheses in the [change of length proof](../../boundary040/expansion/UNBOUNDED.md#a-change-of-length-for-every-required-modulus).
We can therefore fix a failed step for each component. From now
on $F_i,T_i$ and the flags refer to that step. The indicated
short induced cycle with connected complement does not exist.

## Total number of flags

Write $Z_i$ for the vertices of $F_i$ with a neighbor in $R-F_i$
or incident to an added edge. We have
$$
  \sum_i |Z_i|=O(n/L)+o(n)+O\left(\Delta\sum_i m_i^{2/5}\right)
              =O(n/L)
$$
for large $s$ and late indices. Use the cost of the degree cutoff
in incident edges, both ends of each removed edge and the at most
$\Delta m_i^{2/5}$ contacts of pruned vertices. The fixed $L$ is
chosen before sending $n$ to infinity.

The second bullet costs $o(n)$ exceptions by the
[fixed-length count](../../boundary041/recursive/UNIVERSAL.md#two-counting-facts)
on $Y$. The two tests give paths of lengths two and four with
interiors outside $Y$, disjoint within each test over all components.
An equal pair of ends on a four-edge extension gives a square.
For each length repeated unordered end pairs give dyadic cycles,
and the simple graph on $Y$ lifts every dyadic cycle by a power
factor. The average degree theorem bounds each family by $O(|Y|)$.

For cut vertices use the [outermost sets](../../boundary040/expansion/PENDANT.md#disjoint-witnesses-for-the-outermost-cuts)
$A_v$ consisting of the cut vertex $v$ and all small sides of
$F_i-v$. The maximal ones are disjoint and account for all cut
vertices. Each contributes at most two flags in total. Only $v$
can be retained by the large-component property of the torso.
If $v$ is omitted the whole set lies in one omitted component.
Sets meeting $Z_i$ already number $O(n/L)$. Of the others take
one small component $B$ per set, of order at most $1/\beta_m$.
It has only $v$ as an outside neighbor in $R$. Its order is
bounded **independently of $m$**. Indeed
$w(B)\le(1+\Delta)/\beta_m=o(m)$, and in $G_i$ its edge
boundary is at most $\Delta$. Thus
$w(B)\phi(w(B))\le\Delta$, which bounds the weight for fixed
$\Delta,L$. Condition 2 makes the number of these sets $o(n)$.
Consequently the total number of flags is $O(n/L)$.

## Connecting flags

We prove that in the physical graphs $F_i$ the flags can be
covered by connected sets of **total order $o_L(n)$**. We may
start with one torso vertex if there are no flags. Take the
metric on each flag set from distances in $F_i$. As in the
[connected-set lemma](../../boundary041/recursive/STEINER.md#connecting-the-terminals),
let $c_{ij}$ count components after joining flag pairs at
distance at most $j$. A minimum spanning tree has cost
$\sum_{j\ge0}(c_{ij}-1)$. Realize the edges by shortest paths.
The additive cost of a starting vertex in each component $G_i$
is at most $n/s$. Representatives of the components counted by
$c_{ij}$ have disjoint radius-$\lfloor j/2\rfloor$ balls in $F_i$.

For $0<\eta<1$ and $A>6$ fixed, sum first over $j<\eta L$.
The cost is $O(\eta n)$ by the flag count. On
$\eta L\le j\le AL$ the number of disjoint balls at each $j$,
over all $F_i$, is $o_L(n/L)$. This is the
[thin-ball lemma](BALLS.md) at radius $\lfloor\eta L/3\rfloor$.
Here $o_L(n/L)$ denotes a quantity whose ratio to $n/L$ tends
to zero in the same order of limits. This range costs $o_L(n)$.

For $j>AL$ we use ordinary growth, with weights essential for
independence of $\Delta$. In $G_i$ a ball of weight $u$ at most
half the component weight grows in one step by at least
$u\phi(u)$ in weight, since the new vertices pay for the
crossing edges. Connectedness gives weight at least $L$ by
radius $L$ for large $s$. From then until passing half weight,
$(1+\log(u/L))^3$ increases by at least $3/(2L)$ per step,
using $\log(1+t)\ge t/2$ for $0\le t\le1$. Thus a radius-$h$
ball for $h\ge L$ has weight at least
$$
          \min\{m/2,\ L\exp(c(h/L)^{1/3}-1)\}
$$
with an absolute $c>0$.

Let $H_i=\lfloor\sqrt{\log m_i}\rfloor$. At most $m_i^{1/2}$
vertices are within this distance of the pruned vertices of
$G_i$, for large $s$, since $\Delta$ is fixed. For other centers
the estimate transfers to $F_i$ up to this radius. Its diameter
is $O_{\Delta,L}((1+\log m_i)^3)$ by expansion $\beta_{m_i}$.
As in [packet 041](../../boundary041/recursive/STEINER.md#ball-growth-and-disjointness)
use $h=\min(H_i,\lfloor j/2\rfloor)$. We can take $s$ so large
that the exponential term at $H_i$ is below $m_i/2$ and $H_i>AL$.
The $m_i^{1/2}$ exceptional centers, even summed over the diameter,
cost $o_L(n)$ on choosing $s$ large enough. So do the terms
truncated at $H_i$, since for fixed $L,\Delta$
$$
 (1+\log m_i)^3\exp(-c(H_i/L)^{1/3})\longrightarrow0.
$$
For untruncated radii sum the disjoint ball weights over all
components, at most $Dn$. Hence the remaining contribution is
bounded by
$$
          O\left(\frac nL\sum_{j>AL}\exp(-c'(j/L)^{1/3})\right)
$$
with absolute $c'>0$. Its ratio to $n$ becomes arbitrarily small
as $A$ grows. First take $\eta$ small and $A$ large, then $L$
large and $s$ sufficiently large for those choices. This proves
the required connected-set bound.

## From the connected sets to a bounded-order splitting

Fix small $\tau>0$ and put $\ell_i=\lceil 16\log m_i/\tau\rceil$.
Project the connected sets to the torsos, then enlarge each
to order strictly greater than $2\ell_i/\beta_{m_i}$ if needed.
This is possible and costs $o_L(n)$ in total, by taking $s$
large for fixed $L,\Delta,\tau$. The
[projection argument](../../boundary041/recursive/STEINER.md#projecting-to-a-torso)
shows that any cycle of length at most $\ell_i$ disjoint
from the enlarged set has all flags in the large complementary
component. The cycle together with everything outside that
component has order at most $\ell_i+2\ell_i/\beta_{m_i}\le D_{m_i}^2$.
The [peripheral cycle argument](../../boundary040/expansion/CYCLES.md#the-peripheral-cycle)
then supplies the very induced cycle forbidden at failure.
Thus after deleting the enlarged sets the torsos have no cycle
of length at most $\ell_i$. The [shell estimate](../../boundary040/expansion/CYCLES.md#a-forest-after-a-small-deletion)
leaves forests on deleting at most $\tau n$ more vertices.

In $F_i$ discard any omitted component touching $G_i-F_i$ by
an edge, at cost at most $2\Delta m_i^{2/5}/\beta_{m_i}$.
The total is $o_L(n)$ for large $s$. Each other omitted component
$B$ has at most two outside neighbors in $G_i$, so its weight
satisfies $w(B)\phi(w(B))\le 2\Delta$ by the same estimate as
for cut vertices. Its order is therefore bounded by a constant
depending on $L,\Delta$.

Finally cut each torso forest into trees of at most
$\lceil1/\tau\rceil$ vertices at cost at most $\tau n$ by
[leaf-to-root processing](../../boundary041/recursive/BATCH.md#paying-for-the-cycles-and-the-remaining-forest)
with unit weights. Each surviving component of the physical
graph meets at most one such tree, since omitted excursions
project to torso edges. Each tree touches at most $\Delta$
omitted components per vertex. This bounds all physical
component sizes, including those missing the torso entirely.
Delete also the pruned vertices, the initial hubs and cutoff
vertices, and endpoints of the ordinary cut edges so they
cannot reconnect components. The total cost is at most
$2\tau n+o_L(n)$, with $s$ sufficiently large and the index
sufficiently late. Choosing $\tau$ and then the other parameters
for the deletion budget proves uniform hyperfiniteness. Now
apply the cited path theorem. No bound on a forbidden power
was inserted into the periodic placement argument.
