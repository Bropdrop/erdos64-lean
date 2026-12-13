# Removing the scale immediately below the girth

Let $B$ be a finite nonempty simple cubic graph without dyadic
cycles. Assume every nonempty simple graph of smaller order and
total degree deficit at most one has a dyadic cycle. Here deficit
means $\sum_v(3-\deg v)_+$. This is the cubic branch of the
[one-deficit minimum](../../../docs/TERMINAL_SELECTION.md).

Write the girth as $g=P+s\ge7$ with $P<g<2P$ a power of two.
Fix **any** shortest cycle $C$ and label it cyclically modulo $g$.
Delete $C$ to get $H$. Write $x_i$ for the neighbor of vertex
$i$ off $C$, called its port. Indeed there are no chords and
no two cycle vertices have a common off-cycle neighbor by girth.
For distinct $i,j$ write $d_C(i,j)$ for their cyclic distance.
Closing a path by the two spokes and a shorter arc gives
$$
  d_H(x_i,x_j)\ \ge\ g-2-d_C(i,j)\ \ge\ \lceil g/2\rceil-2.       \tag{1}
$$
All ports have degree two in $H$ and other vertices have degree
three.

**Conclusion.** If $s\ge2$, there is a matching of the ports,
leaving at most one unmatched, such that adding its edges to $H$
forces a dyadic cycle and **every** such cycle has length at least
$2P$. The same holds for girth nine. For other $s=1$ an explicit
simultaneous obstruction is necessary to prevent this choice.
For $s\ge5$ whole families of matchings work even with independent
identifications. This restricts the scale of the records forced
by the general [switching bound](../../boundary034/matching/SWITCHES.md).

## Repairs and opened paths

Every matching covering all but at most one port can be added
by (1). When $g\ge9$ we can also choose independently to
identify any of the matched pairs in place of adding that edge,
since the ports are pairwise at distance at least three. No
parallel edges or loops arise. The resulting graph has deficit
at most one, smaller order, and is nonempty. Thus it has a
simple cycle of some dyadic length $Q\ge4$.

Open the added edges and split visits to identified pairs
where the two representatives differ. Any other visit just uses
its one representative. Some pair opens since $H$ has no
dyadic cycle. As in the switching bound, we get $t\ge1$
vertex-disjoint paths of $H$ joining $2t$ distinct ports.
Their pairing together with the $t$ opened pairs is a single
alternating circuit, allowing a doubled pair for $t=1$.
If $j$ of those opened pairs were added, the paths have total
length $Q-j$. In particular
$$
                 Q\ \ge\ t(\lceil g/2\rceil-2)+j .            \tag{2}
$$
A useful separate exclusion when all pairs are added is that a
single opened pair at distance $s+1$ on $C$ cannot give $Q=P$.
The opened path of length $P-1$, the two spokes and the arc of
length $g-(s+1)=P-1$ give a simple $2P$-cycle in $B$.

### All $s\ge3$

Pair consecutive ports, leaving one if necessary, and add all
pairs. For $t=1$ we have $Q\ge g-2>P$ by (1). For $t\ge2$
we again get $Q\ge g-2>P$ by (2).

### The boundary $s=2$

Here $g=2d=P+2$ with $d$ odd and $d\ge5$. On each orbit of
translation by three modulo $g$ choose an alternating perfect
matching of successive positions. Add all the corresponding
edges between ports. Each orbit has even length
$2d/\gcd(3,d)\ge4$, and translation by $d$ moves through half
the orbit, an odd number of steps. Thus the matching never
contains a pair and its antipodal translate.

For $t=1$ we have $Q\ge g-4=P-2>P/2$, and $Q=P$ is excluded
by the distance-$s+1$ test. For $t\ge2$, (2) gives
$Q\ge2(d-1)=P$. Equality requires exactly two paths of length
$d-2$ each, joining antipodal positions by (1). The matching
then contains two pairs that are antipodal translates, which
we ruled out simultaneously on every orbit.

## The boundary $s=1$

For **one-vertex** deletion the older
[packet 022 result](../../boundary022/general/README.md)
already excludes the low scale. All shortest cycles through a
covered edge have a fixed continuation at one specified endpoint.
Otherwise two cycles differing at both ends give a cyclically
nonbacktracking walk of length $2g-2=2P$ by removing that edge.
An alternate continuation at the forced end gives an uncovered
turn, meaning a pair of incident edges used by no shortest cycle.
Delete the center of this turn and join the two other endpoints
by an edge. This smaller graph has deficit one and its dyadic
cycles expand to cycles of length $Q+1$ through the turn. Thus
$Q>P$. See also the [turn counts of packet 034](../../boundary034/extremal/README.md).

Here we test the simultaneous deletion of **all** of $C$.
Put $g=2d+1=8r+1$ with $d=P/2=4r$. Define $A$ to be the set
of starts $i$ for which there is a return of length $d+1$
from $i$ to $i+d$ as in [the first part](README.md). This
includes the spokes. Each such return completes the shorter
arc of length $d$ to another shortest cycle. Put
$$
                       S=\{i:i,i+2\in A\}.
$$

Choose the matching that leaves any one port uncovered and
alternates along the rest of the orbit of translation by two.
Add its edges. Every resulting dyadic cycle has $Q\ge2P$
for at least one choice of omitted port, **unless every run
of $3r$ successive positions under translation by four meets
$S$**. In fact this covering condition is exact for these
matchings to all have a cycle of length $P$.

To prove it, first $t=1$ gives $Q\ge g-3=P-2>P/2$ and the
distance-$s+1$ exclusion. By (2), $t\ge2$ gives $Q\ge2d=P$.
Equality requires two paths of length $d-1$ each, hence both
joining positions at cyclic distance $d$. If one matched
pair starts at $i$, so that it joins ports $x_i,x_{i+2}$,
the two other endpoints are obtained by adding $d$ or $d+1$
to their positions. Both translations must be the same
since the resulting positions must again differ by two up
to sign. By interchanging the two matched pairs if necessary,
we get starts $i,i+d$ and $i\in S$.

Conversely, for $i\in S$ the returns starting at $i,i+2$
have disjoint interiors. If they meet, splitting both paths
at a meeting and joining the two start portions by a two-edge
arc gives a closed walk. The two end portions and the other
two-edge arc give another. Each contains a cycle, since the
respective arc has a path between its endpoints off $C$.
Yet the combined length is $2(d+1)+4<2g$. Thus when the
matching contains pairs starting at $i,i+d$, these returns
without their spokes and the two matching edges indeed give
a simple $P$-cycle.

The matching starts form $d$ successive positions under
translation by four, with every initial position possible.
Going from $i$ to $i+d$ takes $r$ steps under this translation
and the opposite journey takes $g-r>d$ steps. Therefore a
given run contains both positions exactly when it contains
$i$ among its first $d-r=3r$ positions. This proves the
covering test.

### Spacing of the required starts

The differences $\pm d$ and $\pm(d-1)$ are forbidden in $A-A$.
For the latter, take returns starting at $i,i+d-1$ and join
their starts and their ends by arcs each of length $d-1$.
These arcs are vertex-disjoint. The resulting cyclically
nonbacktracking walk has length $2P$ and so is simple by
[the first part](README.md), a contradiction.

For difference $d$ the returns have a common endpoint and
their other ends are adjacent on $C$. They share an initial
edge from the common endpoint by cubicity. Delete their maximal
common prefix of length $h\ge1$ when oriented from there.
Their remaining portions and the single edge between their
distinct ends give a cyclically nonbacktracking walk of length
$2(d+1-h)+1\ge g$, forcing $h=1$. Using the complementary
$2d$-edge arc instead gives a cyclically nonbacktracking walk
of length $4d=2P$. Again it must be simple, a contradiction.

In coordinates under translation by four the set $S$ thus
avoids differences
$$
                       \pm r,\ \pm(r+1),\ \pm3r,\ \pm(3r+1).
$$
Indeed $d,d-1,2$ in the original positions correspond to
$r,3r,-4r$ steps respectively. The first two forbidden
differences up to sign also forbid their shifts by $\pm4r$
in $S-S$. For $r=1$ these exclusions leave at most one start,
which cannot meet every three-position run. This proves the
conclusion at girth nine. In general coverage requires
$|S|\ge\lceil g/(3r)\rceil$ and even the gaps between consecutive
members in these coordinates must be at most $3r-1$.

## Many matchings and all binary decisions for $s\ge5$

Use all but at most one port. Partition them into consecutive
blocks of even sizes $2k_i\le s-2$, indexed by $i$, and put
$k=\min_i k_i$. Allow all perfect matchings within each block
and both repair decisions on each pair. For $t=1$ the two
positions are at cyclic distance at most $s-3$, so (1) gives
$Q\ge P+1$ even for an identification. For $t\ge2$, (2)
gives $Q\ge g-4>P$. Thus only $Q\ge2P$ can ever occur.

For this partition count distinct triples $(T,\pi,j)$ where

* $T$ is a set of $2t\ge2$ used ports, meeting each block in
  $2t_i$ ports, with $t_i$ integral,
* $\pi$ pairs $T$ and $0\le j\le t$,
* $H$ contains vertex-disjoint simple paths realizing $\pi$
  with total length $Q-j$ for **some dyadic $Q\ge2P$**.

Here used ports means the ports in the chosen partition.
Count a triple only once even if the paths or powers vary.
Write $R_1$ for the count with $t=1$ and $R_*$ for the rest.
When $k\ge2$ we have
$$
                  \frac{R_1}{2(2k-1)}
                + \frac{R_*}{(k+1)\sqrt{k}}\ \ge\ 1.         \tag{3}
$$

Indeed fix the matching. Compatible triples have $T$ paired
internally by that matching, with the matching on $T$ and $\pi$
forming a single alternating circuit. By opening, every binary
assignment satisfies at least one equation saying that the
sum of the addition bits on the $t$ matched pairs in $T$ equals
$j$. The [binary cover argument](../../boundary034/matching/SWITCHES.md)
therefore gives total weight at least one for the compatible
triples, weighting by $1/(t+1)$.

Average over independent uniform matchings in the blocks. A
single-pair triple is compatible with probability at most
$1/(2k-1)$. For a multi-pair triple and any index with $t_i>0$,
condition on all other blocks. Compatibility requires each
other block's portion of $T$ to be paired internally. If
so, combining those matching pairs on $T$ with $\pi$ leaves
a union of paths ending in block $i$ and possibly some closed
circuits. Any such closed circuit prevents compatibility.
Otherwise the paths induce a fixed pairing of the $2t_i$
positions there. The probability of completing one circuit
is thus at most
$$
 \rho_{k_i,t_i} =
 \frac{2^{t_i-1}(t_i-1)!\,(2k_i-2t_i-1)!!}{(2k_i-1)!!}.
$$
If some $t_i\ge2$, the same switching bound gives
$\rho_{k_i,t_i}/(t+1)\le1/((k_i+1)\sqrt{k_i})$.
If every nonzero $t_i=1$, at least two independent prescribed
pairs must occur. Their probability is at most $1/(2k-1)^2$,
and their record weight at most $1/3$, sufficient for (3).

If $R_*=0$, at least one block has pairs supporting **both**
single-path shifts that meet every perfect matching of that
block. Otherwise in each block take a matching avoiding all
such pairs, and then set the bits independently to avoid every
single-path equation. In that block there must therefore be
at least $2k_i-1$ doubly supported pairs by averaging.

For instance let $R=\lfloor(s-2)/2\rfloor$ and partition
$m=\lfloor g/2\rfloor$ pairs as evenly as possible into
$\lceil m/R\rceil$ consecutive blocks. Then $k_i\le R$ and
$k\ge\lfloor R/2\rfloor$ since $\lceil m/R\rceil\le2m/R$.
This gives a growing restriction involving exclusively the
higher scales. It leaves open how to exclude their joint
coverage in a minimum.
