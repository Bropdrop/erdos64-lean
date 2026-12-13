# Triangle surgery in the auxiliary graph

Use the [two minima and notation](README.md). Every edge of
the auxiliary graph $M$ has a distinct cubic intermediary with
two high neighbors. The assigned edges occur in pairs with a
common center of degree four in the original graph $G$. Their
two intermediaries are adjacent.

**Proposition.** Every triangle of $M$ has an unassigned edge.
In particular the assigned subgraph has girth at least five.

Suppose a triangle is fully assigned. Its length interval
(2) excludes $s=0$, since $[6,9]$ contains eight. Thus one
vertex $h$ has both incident triangle edges assigned to it.
Call the others $p,q$ in the order for which $pq$ is assigned
to $p$. Write $a,b$ for the two intermediaries at $h$, on
$hp,hq$ respectively. Write $c$ for the intermediary on $pq$
and $d$ for its mate. The edges on these four vertices and
to their high neighbors are exactly
$$
 ha,\ hb,\ ab,\ ap,\ bq,\ pc,\ pd,\ cd,\ cq,\ dz
$$
for a fourth high vertex $z$. Indeed $z$ differs from $h,q$
by simplicity of $M$, and all four low vertices are cubic.

Delete $a,b,c,d$. Insert fresh $x,y$ with edges
$$
                    hx,\ xp,\ xy,\ yp,\ yq .
$$
Each of $h,p,q,z$ has lost one unit of degree in net and still
has degree at least three. Nothing else is deficient beyond
the original allowance. The new graph is simple and smaller,
so it must contain a dyadic cycle.

The only internal cycle of the new piece on $h,p,q,x,y$ is
the triangle $pxy$. A longer cycle using new edges has a
single passage between different members of $\{h,p,q\}$.
Indeed take maximal consecutive runs of new edges around
the cycle. Two separate runs would require four distinct
endpoints. The passage may go through the third contact,
in which case that contact is absent from the rest of the
cycle. The following table gives replacements of equal length
for every passage, allowing reversal.

| New | Old |
|---|---|
| $hxp$ | $hap$ |
| $hxyp$ | $hbap$ |
| $qyp$ | $qcp$ |
| $qyxp$ | $qcdp$ |
| $hxyq$ | $habq$ |
| $hxpyq$ | $hapcq$ |

All internal vertices in the replacements were deleted, except
$p$ in the last row when it was internal already. Hence the
replaced cycle stays simple, with its original dyadic length.
This is a contradiction. The four-cycle exclusion in $M$
follows independently by the ordinary doubled lift.

Every triangle of $M$ thus uses an unassigned edge. Since
triangles sharing an edge would give a four-cycle, $M$ has
at most $u\le3l_0+2l_1$ triangles. This argument is separate
from the quantitative bound in [the main proof](README.md).
