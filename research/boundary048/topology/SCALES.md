# A cut estimate at every scale in a fixed minor class

Use the [wall theorem](WALLS.md) with $k=1$. In particular
$Q[U]$ excludes a fixed $K_t$ minor and its expansion avoids
dyadic cycles of length at most the absolute $W$ in that
theorem. Put $m=|U|$, $b=b(U)$. For every integer $s$ between
$2$ and $m$ one can delete at most
$$
 O_t\left(\frac{m}{s}\log^2(2+s)
          +\sqrt{\frac{bm}{s}}\log(2+s)\right)             \tag{1}
$$
sites and leave connected components of order at most $s$.
The hypotheses are hereditary in the site set, with a changing
edge boundary. Keeping track of this change is essential.

In each component of order $v>s$ and boundary $d$ delete one
bag giving a balanced separator, so each child has order at most
$v/2$. This uses a centroid of a tree decomposition after assigning
each vertex to a bag containing it. By the width estimate, the
cost at this step is at most $C_t\sqrt{1+d}\log(2+v)$, absorbing
the one extra bag position. Write $p$ for the final total deletion.

For $j\ge0$ collect the steps with $2^js<v\le2^{j+1}s$.
Their site sets are disjoint because along any chain orders
at least halve. Their number is at most $m/(2^js)$. Their
boundaries sum to at most $b+3p$, since each outgoing edge
either left $U$ originally or meets an earlier deleted site.
By Cauchy–Schwarz, the sum of costs over all steps is at most
$$
 C_t\sum_{j\ge0}\log(2+2^{j+1}s)
   \sqrt{\frac{m}{2^js}\left(\frac{m}{2^js}+b+3p\right)}
 \ \le\ C'_t\log(2+s)
        \left(\frac ms+\sqrt{\frac ms(b+3p)}\right).
$$
This is an upper bound for $p$. Absorb the term with $\sqrt p$
by $2xy\le x^2+y^2$, taking the cost in $p$ to be $p/2$.
This proves (1).

## Simultaneously short boundaries and near powers

Suppose $b\le (m/s)\log^2(2+s)$. For any fixed $\epsilon>0$
and all sufficiently large $s$ depending only on $t,\epsilon$,
there are disjoint connected induced regions $V$ covering
at least $(1-\epsilon)m$ sites with
$$
   \frac{c s}{\log^2(2+s)}\le |V|\le s,\qquad
   b(V)\le C\log^2(2+s),
$$
for constants $c,C>0$ depending only on $t,\epsilon$.
Indeed (1) costs $o(m)$ as $s$ grows and the boundary sum is
$O_t((m/s)\log^2(2+s))$. Every proper component has positive
boundary and there is at most one with zero boundary. Thus the
total order of smaller components is $O_t(cm)$ and of components
with too many exits is $O_t(m/C)$. Choose $c$ small and $C$ large.

This also forces actual bounded shifts under the **additional**
global minimum hypothesis. Suppose the expansion lies in a
globally least-order dyadic-free graph $H$ of total degree
deficit at most two, every selected expanded region has order
strictly below $|H|$, and the deficit of the graph on each
such region is at most $b(V)+2$. For example this holds for
singletons in $Q-v$ occurring as a proper induced part of a
cubic completion with one edge removed, provided the edges
of the region are present. The degree condition also holds
for the standard seven substitutions since each absent link
can cost at most one unit at its retained end. By minimality
the deficit is at least three. For large $s$ the lower order
bound exceeds four times the deficit. Apply the
[folding theorem](../shift/FOLD.md) separately in every region.
This gives disjoint simple cycles of lengths
$$
                    P+2r,\qquad
          1\le r\le 2C\log^2(2+s),\qquad P\ge4
                       \text{ a power of two}.
$$
We obtain at least $(1-\epsilon)m/s$ such cycles at that scale.
The powers can differ. Their existence does not supply a
way to eliminate the last positive shift.
