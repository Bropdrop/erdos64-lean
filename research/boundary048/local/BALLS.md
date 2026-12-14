# A packing of thin balls cannot have positive mass

Use the notation of the [splitting theorem](README.md). In particular
$R=G-Y$, $J$ is the 3-connected completion of $G$, and $F_i$ are
disjoint connected induced subgraphs of $R$. Here we only need
that there are $o(n)$ vertices among the $F_i$ seeing $R-F_i$
in $R$, with the asymptotics taken along the diagonal below.

**Lemma.** For every fixed $\lambda>0$ the total number of disjoint
balls of radius $r=\lfloor\lambda L\rfloor$ in the $F_i$ is
$o_L(n/L)$ if each ball center has eccentricity at least $r$
in its $F_i$. We can ensure this last condition in the splitting
proof by taking $s$ larger than twice $(1+\Delta)^{r+1}$.
No more than this many vertices are reachable in $r$ steps at
that degree bound.

For $Y=\varnothing$ there is a short proof. If there were at least
$\delta n/L$ such balls, at least half would contain a bounded
number of exceptional vertices relative to $J$, since
$\sum_i|Z_i|=O(n/L)$. In each such ball the first $r$ distance layers together cost
$\omega(L)$ vertices by [packet 044, equation (1a)](../../boundary044/expansion/DIAMETER.md),
contradicting disjointness. This proof uses the quantitative
estimate $O(n/L)$ in the splitting theorem. The proof below needs
only $o(n)$ and also allows arbitrarily many contacts to $Y$.

## A limit along the radii

Suppose the bound fails. By choosing successively larger $L$, and
indices arbitrarily large for each $L$ after the choices of
$\Delta,s$, take a diagonal with at least $\delta n/L$ disjoint
balls for fixed $\delta>0$. All $o(n)$ conditions on $R$ are
inherited and $\sum_i|Z_i|=o(n)$. In each ball mark and orient a
shortest path in $F_i$ from the center out to distance
$\lfloor r/2\rfloor$. The paths are disjoint and cover at least
$\theta n$ vertices for a fixed $\theta>0$. Mark also the vertices
of $T=N_G(Y)\setminus Y$ in $R$.

Sample a uniform vertex of the oriented paths. After passing to a
subsequence the marked balls about it in $R$ converge in distribution
at every fixed radius. Indeed the uniform integrability of degrees
in $R$ gives tight ball sizes by [degree truncation](../../boundary042/ordered/LIMIT.md#degree-truncation-and-local-limits).
Conditioning on a path vertex costs at most the constant $1/\theta$.
The probability of seeing a path end at fixed distance tends to zero,
since the path count is $O(n/L)$. The distinguished path becomes an
oriented double ray $X$ in an infinite locally finite connected
limit $H$. The law is stationary along $X$, by moving the sample
one step forward in the finite paths and losing only the ends.
The same finite tests give agreement between the $F_i$ and $R$
balls in probability at each fixed radius. Indeed every disagreement
requires coming within that radius of a vertex in some $Z_i$,
and such neighborhoods in $R$ total $o(n)$.

For each fixed $q$, in the finite graph the sum of the orders of
the radius-$q$ balls **in $F_i$** over all sampled positions is
at most $(2q+1)n$ for $r>2q$. Those balls stay inside their original
disjoint radius-$r$ balls. On any one geodesic the positions within
distance $q$ of the same vertex have index span at most $2q$.
Apply convergence first to ball sizes truncated at any fixed value,
then let the truncation grow. At the limit root $o$ this gives
$$
                   \mathbb E |B_H(o,q)| \le (2q+1)/\theta .
$$
In particular $H$ has only finitely many ends almost surely.
If deletion of a finite set gives $k$ infinite components, take a
ray in each to see $\liminf_q |B_H(o,q)|/q\ge k$. Now use Fatou's
lemma and local finiteness.

Almost surely there are at most two ends. Otherwise take a finite
connected set separating all the finitely many ends. Such a set
exists by taking separators for each pair and connecting their
union. Every ball whose deletion leaves three infinite components
must meet it. Indeed a disjoint ball lies in one component off this
set, containing at most one end, while the other ends remain joined
through the set. For any fixed ball radius there would then be at
most finitely many centers of this kind along $X$. A stationary
random subset of the integers cannot be finite and nonempty with
positive probability, by considering its least element. Taking the
countable union over radii rules out three or more ends since
eventually a ball centered at the root contains the separator.

## Why the high-degree contacts disappear

The limit is dyadic-free. No finite nonempty set has fewer than
two outside neighbors by condition 2 and the negligible size of
fixed neighborhoods of negligible vertex sets. Every degree-two
vertex belongs to $T$ since otherwise it would be an endpoint of
one of $o(n)$ added edges. These statements hold everywhere in the
sampled component by using each fixed radius.

For each fixed $k\ge2$ no two distinct marks in $H$ are joined by
a simple path of length $2^k-2$. In $R$ greedily take disjoint such
paths and extend their two ends by one edge each to $Y$. Identical
ends in $Y$ already give a forbidden cycle. The same unordered pair
on two different paths gives length $2^{k+1}$. Thus distinct pairs
form a simple graph on $Y$ in which a simple dyadic cycle lifts by
the factor $2^k$. There are $O(|Y|)$ such paths by the average
degree bound. By maximality each remaining path meets this negligible
set, and its fixed neighborhood has negligible order. Take the
countable intersection over $k$ and ball radii.

These are precisely the hypotheses of the [stationary mark
theorem](../../boundary044/speed/MARKS.md). It gives $T=\varnothing$
throughout $H$ almost surely. In particular for every fixed $q$
the radius-$q$ ball of a uniform marked path vertex in its $F_i$
contains no vertex of $T$ or $Z_i$ with probability tending to one.
Every vertex of this ball therefore retains every incidence in
$J$. Also its center has eccentricity at least $q$ for large $L$
by the geodesic. Apply the [layered interval bound](../../boundary044/expansion/DIAMETER.md)
to the first $q$ occupied distance layers in $F_i$, viewed as
a subgraph of $J$. Their order divided by $q$ exceeds $4/\theta$
for a sufficiently large **fixed** $q$. This contradicts the
finite average bound $(2q+1)/\theta$. The lemma follows without
assuming hyperfiniteness at any point.
