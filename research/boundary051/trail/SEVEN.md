# The protected terminal theorem through seven marks

**Corollary.** The [rooted assertion with the full root cut
bound](README.md) holds through **seven marks**. The number
and adjacencies of unmarked vertices are unrestricted subject
to their degree bound. In particular this proves the original
degree-four assertion through seven marks and the
[branching test](../../boundary049/packing/BRANCHING.md)
through six children.

Assume a failure with at most seven marks and take a minimum
failure. Let $s$ count selected root incidences. The forest
of $s$ selected triples has endpoint set $X$ of size at least
$s+1$. There are $5-s$ distinct direct neighbors $Z$ of
the root, [disjoint from $X$](DISTANCE.md). Thus there must
be exactly six nonroot marks. We have equality throughout,
so the selected forest on its endpoints is a tree and
$X,Z$ exhaust the nonroot marks. There are no direct edges
from $X$ to $Z$.

Let $p$ be the number of triples avoiding the root and $D$
the number of direct edges avoiding it. Summing nonroot
degrees gives
$$
                   2D+3p=24-2s-(5-s)=19-s .
$$
By [the preceding bound](THREE.md), $p\ge5$. Since $p$ is
odd, both cases force $p=5$.

We use the nonroot pair restrictions throughout. A pair in a
triple cannot occur as a direct edge, cannot occur in another
triple with a different third member, and belongs to at most
two copies in total.

## Two selected incidences

Here $D=1$. The tree on $X$ is a path of order three with
ends $u,v$ and middle mark $w$. Both remaining incidences
at $w$ must be triples with their other two members in $Z$.
Indeed $w$ already shares a selected triple with each of
$u,v$, and direct edges to $Z$ are forbidden. Of two pairs
on three members of $Z$ some member is common, so the two
triples coincide.

There are now three nonroot triples left. Each of $u,v$
needs three more incidences. If $uv$ is direct the three
triples must supply at least four incidences on these two
marks, without using them together. If $uv$ is not direct,
neither end admits a direct edge, so both must occur in all
three triples. Both alternatives violate the pair restrictions.

## Four selected incidences

Now $D=0$. There are at most three distinct nonroot triples,
since each consumes three different pairs among the six
marks, the four selected triples already consuming four of
the fifteen available pairs. Thus the five copies have
multiplicities $2,2,1$.

The sole direct neighbor $a$ of $t$ has three other incidences,
so it must belong to a doubled triple $axy$ and the single
copy $auv$. Here $x,y,u,v$ are distinct and belong to $X$.
The other doubled triple is entirely in $X$ and cannot use
both $u,v$. It must therefore use at least one of $x,y$,
as $|X|=5$. That vertex would have four incidences off the
root and at least one at the root, impossible.

This excludes both cases. For the branching application a
leaf is immediate from its 2-connectivity. With at least
one child, the root and child marks all have degree four,
and the required cut conditions follow by lifting.
