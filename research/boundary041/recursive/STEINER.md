# Covering many flags at once

This lemma is for the [general even-cycle theorem](UNIVERSAL.md).
A connected set containing all the flags can cost much less
than a separate path from each of them to a common root.

Fix $0<a<1/10$, and put
$$
                   \phi(k)=a/(1+\log k)^2\qquad(k\ge1).
$$
Let $G$ have order $m$ and maximum degree at most a fixed
$\Delta$. Suppose every nonempty vertex set of order
$k\le m/2$ has at least $\phi(k)k$ external neighbors.
Let $F$ be an induced subgraph missing at most $m^{2/5}$
vertices of $G$ and having vertex expansion at least
$\phi(m)/64$.

**Lemma.** For every $\tau>0$ there is $\sigma>0$, depending
only on $a,\tau$, such that any set of at most $\sigma m$
vertices of $F$ is contained in a connected vertex set in
$F$ of order at most $\tau m$, for sufficiently large $m$.
The threshold on $m$ may depend on $\Delta$. In particular
one may choose the permissible flag density **before**
choosing the degree ceiling.

## Ball growth and disjointness

Until a ball in $G$ has more than half the vertices, its
order $u$ increases in one step by a factor at least
$1+a/(1+\log u)^2$. Thus $(1+\log u)^3$ increases by
at least $3a/2$, by $\log(1+t)\ge t/2$ for $0\le t\le1$.
A ball of integer radius $j$ therefore has order at least
$$
           \min\{m/2,\ \exp((1+3aj/2)^{1/3}-1)\}.
$$
Put $H=\lfloor\sqrt{\log m}\rfloor$. At most $m^{1/2}$
vertices are within distance $H$ of the missing vertices
in $G$, since $m^{2/5}(1+\Delta)^{H+1}\le m^{1/2}$ for
large $m$. At every other vertex the estimate holds also
in $F$ up to radius $H$, where the exponential term is
less than $m/2$.

For any terminal set $P$ in $F$, form the graph on $P$
joining pairs at distance at most $j$ in $F$. If $c_j$
is its number of components, take one representative of
each. Their balls in $F$ of radius
$h_j=\min(H,\lfloor j/2\rfloor)$ are disjoint. Consequently
$$
      c_j\le\min\{|P|,\ m^{1/2}+
                     m\exp(1-(1+3ah_j/2)^{1/3})\}.          \tag{1}
$$
The diameter of $F$ is $O_a((1+\log m)^3)$ by ball growth
using its expansion.

## Connecting the terminals

For nonempty $P$, a minimum spanning tree in the finite
metric on $P$ has cost
$\sum_{j=0}^{\operatorname{diam}(F)-1}(c_j-1)$.
Indeed insert shortest available edges joining distinct
components. After distance $j$ has been processed, exactly
$c_j-1$ future edges remain, so each tree edge of length
$d$ contributes once for each $0\le j<d$. Replace the
chosen edges by shortest paths in $F$. Their union with
the terminals is connected and has order at most one
plus the cost.

The series
$\sum_{j\ge0}\exp(1-(1+3a\lfloor j/2\rfloor/2)^{1/3})$
converges. Fix a cutoff $J$ making its tail less than
$\tau/4$. Up to that cutoff use $c_j\le |P|$ and choose
$\sigma$ so that $(J+1)\sigma<\tau/4$. Beyond it use (1).
The sum of the $m^{1/2}$ terms is $o(m)$. Even the sum
of all terms truncated at radius $H$ is $o(m)$, since
$(1+\log m)^3\exp(1-(1+3aH/2)^{1/3})=o(1)$.
This proves the lemma. For no terminals choose any single
vertex.

## Projecting to a torso

Suppose $J_*$ is the [3-connected torso](../../boundary040/expansion/TORSO.md#removing-small-sides)
of $F$. For flags on $J_*$ the connected set supplied in
$F$ projects onto a connected set in $J_*$ of no larger
order by retaining its torso vertices. Indeed every
excursion through an omitted component can be replaced
by one torso edge, or dropped when it returns to its start.
For the empty flag set start with any one torso vertex.

For any $L=O(\log m)$ and $\beta=\phi(m)/64$, grow the
projected set if necessary to have order strictly greater
than $2L/\beta$. This adds at most $O_a((\log m)^3+1)$
vertices. There is room because the torso has order at
least $\beta |F|/4$. The torso has expansion at least
$\beta/2$. For every cycle $C$ of at most $L$ edges avoiding
this enlarged set, the entire set lies in the component of
$J_*-V(C)$ larger than half the torso. Indeed that component
exists by expansion, and all smaller components together
have order at most $2L/\beta$. Thus the short cycle and all
the small sides of its deletion avoid every flag at once.
