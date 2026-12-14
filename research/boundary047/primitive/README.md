# Two-end surgery at the full two-deficit minimum

Suppose $H$ is a nonempty finite simple graph of **least order**
without a simple cycle of dyadic length and with
$D(H)=\sum_z(3-d_H(z))_+\le2$. A dyadic cycle has length a power
of two at least four. The minimum ranges over **all** simple graphs,
including irregular ones. We can take the minimum-edge tie too. By
[the prescribed-edge reduction](../../boundary007/rooted/README.md)
there are two degree-two terminals $x,y$, and every other vertex has
degree at least three. Write $J=H+xy$.

Here are necessary conditions even if $J$ has **no nontrivial
three-edge cut**. They need neither a missing shortest-cycle turn
nor a girth-ten assumption. In the cubic primitive case all edges
except the four at $x,y$ qualify, since a triangle would give a
nontrivial three-edge cut (the case $J=K_4$ gives a square in
$H$). In general take **any edge** $e=uv$ of $H$ with cubic ends
$u,v$ lying on no triangle. Call such an edge eligible. The
exterior degrees and the locations of the terminals are unrestricted.

## The local alternative

Use powers $P,Q$ allowing **two** for local path lengths. Take
$N(u)\setminus\{v\}=\{a,b\}$ and $N(v)\setminus\{u\}=\{c,d\}$.
The four vertices, called ports, are distinct and independent by
the exclusions of triangles at $u,v$ and squares. In the graph
$X=H-\{u,v\}$ give each pair $ij$ of ports the labels $s\in\{0,1\}$
for which a simple $i,j$ path of length $P-s$ exists. Call a pair
**full** when it has both labels, possibly from different powers.
In $H$ this means the following.

* $ab$ or $cd$ full gives both a $(P+2)$-cycle and a
  $(Q+1)$-cycle on the same turn opposite $e$, **avoiding** the
  other end of $e$.
* A full pair across the two sides gives both a $(P+3)$-cycle and
  a $(Q+2)$-cycle on the very same three-edge path through $e$.

Take any of the three perfect matchings $\pi$ of the four ports.
If neither pair is full, choose an absent label $s$ at the first
and an absent label $t$ at the second, independently. Then $X$
contains **two vertex-disjoint simple paths** pairing all four
ports according to some matching $\lambda\ne\pi$, of total length
$$
                          R-s-t,                              \tag{1}
$$
for a power $R\ge4$. This holds for **every** such choice. On
restoring $u,v$ this gives one of the following.

1. If $\lambda$ pairs across the sides there is a simple cycle
   of length $R+4-s-t$ with chord $e$.
2. If $\lambda=\{ab,cd\}$ there are two vertex-disjoint simple
   cycles, one at each end of $e$, of total length $R+4-s-t$.

Use the two original turns opposite $e$ to obtain these cycles.
For girth $g$, case 1 gives $R+6-s-t\ge2g$ by splitting at the
chord, and case 2 gives $R+4-s-t\ge2g$. In particular when $\pi$
is the same-side matching, **only the chord** is possible.

### Proof

Use the paired repair from [packet 024](../../boundary024/surgery/README.md),
here with **no intermediate vertex**. For an absent 0 identify
the two ports, and for an absent 1 join them by an edge. An absent
0 guarantees there is no common neighbor in $X$, since length two
would give the label. The ports are independent, so simultaneous
repairs do not create parallel edges or loops.

Edges put back the lost degrees. An identification of two port
vertices of original degrees $d_i,d_j$ gives degree $d_i+d_j-2$.
For $d_i,d_j\ge2$ its deficit is at most the sum of their two
original deficits. Thus the new graph retains $D\le2$ even if
**neither** terminal was deleted or repaired. It is nonempty and
strictly smaller, so it contains a simple dyadic cycle. A use of
an identification means that the two neighbors on the cycle come
from different original sides. Otherwise the cycle lifts there to
one original vertex. With no used repair the cycle already existed
in $H$. With one it opens in $X$ to the path giving the supposedly
absent label. With two it opens in $X$ to the two paths (1),
vertex-disjoint since the cycle was simple. Each connects the two
repairs, so the matching is different. This proves the assertion.

In contrast with the one-deficit surgery, simply deleting a cubic
center and joining or identifying two of its neighbors can leave
**three** deficits here. The argument does not assume either
label at any individual turn. The second side pays for its own
repair because the edge between the two deleted vertices needs
no replacement.

## Counting the forced alternatives

For each eligible $e$ let $b_e$ count how many of the three matchings
$\lambda$ can occur in a disjoint linkage of total length $R-j$
for some $R\ge4$ a power of two and $j\in\{0,1,2\}$. Write $f_e$
for the number of full pairs. Then
$$
                          f_e+2b_e\ge3.                       \tag{2}
$$
Indeed each pair belongs to just one perfect matching, and a
linkage of a given matching can serve only the other two.
If no pair is full, at least two **different** linkage matchings
are necessary, including at least one chord. If $b_e=0$, a
simultaneous choice of one full pair per matching is a star or
a triangle on the ports, since two disjoint pairs would belong
to the same matching. In particular the two full cross pairs have
a common port. At one end of $e$ **both** turns using $e$ therefore
occur with both shifts $+2,+3$, with a common continuation out of
the other end. The opposite full pair additionally supplies the
shifts $+1,+2$.

There is also a count independent of the cross tests. Write $m$ for
the number of eligible edges, $h$ for the number among them which are
chords of simple cycles of lengths $R+2,R+3$ or $R+4$ ($R\ge4$ a
power), and $U$ for the set of their **eligible-edge** endpoints,
i.e. all vertices incident to at least one of the $m$ edges. At
$v\in U$ count the different turns lying both on some $(P+2)$-cycle
and on some $(Q+1)$-cycle. The total count is at least $m-h$.
Each eligible edge without such a chord needs a full opposite turn,
and a given cubic turn can pay for only one edge. Thus at least
$$
                \max\{0,\lceil(m-h-|U|)/2\rceil\}
$$
vertices have **two or more** of these common turns. In the cubic
primitive case $m=3n/2-5$, $|U|\le n-2$, where $n=|H|$. In particular
at least $n/4-3/2$ distinct vertices are incident to the indicated
chords or carry two or more common turns. For this combined bound charge each eligible edge
to one endpoint, choosing an opposite full turn when the edge has no
such chord. Each vertex outside the indicated union receives at most
one charge, and each inside receives at most three. This proves the
bound without assuming the sets disjoint.

## An even-cycle bound with only one chord length class

Assume now that $J$ is cubic primitive. Form $A$ on **all** the
vertices of $H$ from the union of simple cycles of lengths $P+2$
with $P\ge4$ a power. Let $T$ count the vertices of degree three
in $A$, and let $h_4$ count eligible edges which are chords of
simple cycles of length $R+4$ with $R\ge4$ a power. Then
$$
 \delta(A)\ge2,\qquad
 \frac52 T+h_4\ge n-4,\qquad
 |E(A)|\ge\frac{6n-4-h_4}{5}.
$$
In fact at least $2(n-4)/5$ **distinct vertices** have degree three
in $A$ or are endpoints of those $R+4$ chords. At a trivalent
vertex of $A$ at least two turns occur on $(P+2)$-cycles.

For the minimum degree assertion delete any vertex $v$ of $H$
and identify **all** its neighbors into one. They are independent
and share no other neighbor, by triangle and square exclusion.
For a cubic $v$ the merged degree is at least three, even if
terminal neighbors were involved. For a terminal $v$ the merged
degree is four. The resulting graph is simple, nonempty and
smaller, with $D\le2$. A forced dyadic cycle switches between two
original neighbors at the merged vertex, since otherwise it
lifts unchanged. Restoring their turn at $v$ gives the required
simple cycle of length $P+2$.

Write $Y,Z$ for the degree-two and degree-three classes of $A$,
and let $c,d$ be the edge counts in $A[Y],A[Z]$. Counting degrees
on each side gives
$$
                  c-d=n-\tfrac52T.
$$
For any eligible edge of $A[Y]$ neither opposite turn lies on a
$(P+2)$-cycle, since each endpoint uses that edge as one of its
only two incidences in $A$. Thus both same-side pairs lack label
0. The two-identification test makes the edge a chord of length
class $R+4$, giving $c\le4+h_4$. This gives the second inequality,
and the third follows by $|E(A)|=n+T/2$.

For the distinct-vertex count let $s$ be the size of the union in
the assertion. Every eligible edge of $A[Y]$ lies among the $s-T$
vertices of this union in $Y$, whose degrees in $A$ are two. Hence
$c\le4+s-T$. It follows that $n-4\le s+3T/2\le5s/2$, as claimed.
For instance, if there are no chords of this length class, at least
$2(n-4)/5$ vertices already see two turns in the union of even
witnesses, without any assumption on the odd witnesses.

All arguments here are written proofs. They do not exclude a dense
union of near-dyadic cycles or the alternative with many chords.
Distinct compulsory chords may occur on the same cycle, and no
bound on vertex-disjoint cycles is inferred from these counts.

## When the even witnesses fail to span a single block

Still in the cubic primitive case, every edge $e=uv$ of
$H-E(A)$ is eligible, since the two terminal incidences at
each terminal belong to $A$. These omitted edges form a matching.
Each satisfies at least one of the following.

1. Two vertex-disjoint cycles, one through $u$ and one through
   $v$, have total length $R+2$ for a power $R\ge4$. The two
   cycles cannot both be among the generators of $A$, since
   those lengths are $2\bmod 4$. More precisely either the
   cycles are odd or one has length divisible by four.
2. There are **two different generators** of $A$ through $u,v$,
   each having $e$ as a chord. Deleting $u,v$ from them gives the
   two different cross matchings of $a,b,c,d$. In particular
   $A+e$ is nonplanar, and no simple $u,v$ path in $A$ has all
   its internal vertices of degree two in $A$.

Indeed none of the four cross pairs can have label 1, since a
path of length $P-1$ would yield a $(P+2)$-cycle using $e$.
Use (1) twice, once for each cross matching, with $s=t=1$.
If neither gives the two disjoint cycles, each must give the
**other** cross matching. Restoring the opposite turns gives
the two generators. A $u,v$ path as described would be forced
in both cycles because $u$ and all the internal vertices have
degree two in $A$. This fixes one pairing and hence both pairs,
impossible. For nonplanarity, in any sphere drawing take a
small closed disk neighborhood of the edge $e$ and its two
ends, whose boundary cuts each of the four remaining incidences
once. Each pair of disjoint paths would realize its matching
on these four boundary points in the complementary disk. The
two incidences of each end are consecutive. One of the cross
matchings alternates in boundary order, which is impossible
by separation in the disk.

Consequently if $A$ has $k\ge2$ components, **at least $2k-1$
vertex-disjoint edges of $H$** require the first alternative.
Every component is nontrivial and its complement nontrivial.
Its cut in $J$ thus has size at least four. Summing gives at
least $2k$ edges of $J$ between components, of which at most one
is $xy$. They cannot be chords of generators. The disjointness
refers to the edges, not to the witnesses for different edges.
If instead no omitted edge requires the first alternative, $A$
is a spanning 2-connected subgraph. Indeed it is connected and
every edge is on a cycle, so a cut vertex would need at least
two incidences in each of two directions, exceeding degree three.

## Uniform density with two even shifts

There is an unconditional count **within the cubic primitive minimum**,
with neither a chord parameter nor a linkage alternative. Form $A^+$
by taking the union of all simple cycles of lengths $P+2$ and $R+4$
with $P,R\ge4$ powers of two. Then
$$
        |E(A^+)|\ge\frac{6n-4}{5},\qquad
        |\{\text{turns used by these cycles}\}|\ge\frac{7n-8}{5}.
$$
In particular the edges of $H$ missed by this union are a matching
of size at most $(3n-2)/10$. More locally, **no eligible edge of
$A^+$ joins two vertices of degree two in $A^+$**.

Indeed a vertex of degree two in $A^+$ still has exactly its two
incidences in $A$. An eligible edge between two such vertices in
$A^+$ would lie in $A[Y]$, hence be a chord of an $(R+4)$-cycle.
At both ends the generator of $A$ through this edge uses the edge,
whereas the $(R+4)$-cycle uses the other two incidences. This makes
both ends trivalent in $A^+$, a contradiction. Thus at most four
edges of $A^+$ have both ends of degree two there. With $T^+$ the
number of trivalent vertices in $A^+$, the same degree count now
gives $n-5T^+/2\le4$. The edge count is $n+T^+/2$ and at least
$n+T^+$ distinct turns occur, since a single turn covers just two
incidences. Subtract from $|E(H)|=3n/2-1$ to obtain the matching
bound.

When $A$ itself is 2-regular, every eligible edge in $A$ is one
of the compulsory chords. At every vertex outside the terminals
and their neighbors **all three turns** occur in the two even
length classes. Indeed the two incident edges in $A$ give two
different chord-opposite turns in addition to the original one.
Every edge outside $A$ in this case also requires the disjoint
cycles of total $R+2$, since the endpoints either lie on different
components or are joined by a path of degree-two vertices in $A$.

At each of the at least $(2n-8)/5$ trivalent vertices of $A^+$,
some turn occurs both on one of the two even length classes and
on an odd $(Q+1)$-cycle, with $Q\ge4$ a power. In fact every edge
of $H$ lies on such an odd cycle by the
[single-edge contraction](../../boundary007/rooted/ROUTES.md).
Contracting an edge loses no parallel incidence by triangle exclusion,
and the merged degree is at least three since the terminals are
nonadjacent. A dyadic cycle in the smaller graph must switch sides
there, so reinserting the edge gives the odd cycle. At a cubic
vertex these odd cycles thus use at least two turns, which intersect
the two or more turns supplied by the even cycles.
