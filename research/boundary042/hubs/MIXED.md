# Keeping two prescribed targets when a third arm is needed

Use the [selected graph](../../boundary041/powers/SELECTION.md)
$K$ of order $n$. We prove a simultaneous form of the
[subdivision conclusions](SUBDIVISIONS.md). The same argument
applies to simple even cycles by using the exterior count
of packet 041 instead.

Let $X$ be a forbidden set of $o(n)$ vertices. Let $T$ be
an arbitrary set of at least $\epsilon n$ other vertices,
for fixed $\epsilon>0$. A configuration consists of a
subdivision of $K_4$ and three vertex-disjoint simple paths
to different vertices of that subdivision, each meeting it
only at its end, with zero lengths allowed. The following
hold, with all disjointness counting both the subdivision
and the paths.

1. For every fixed degree threshold $\Delta$, there are
   $\Omega_{\epsilon,\Delta}(n)$ pairwise disjoint bounded
   configurations in $K-X$. In each, two starting vertices
   belong to the original $T$. The third belongs to $T$ or
   is adjacent to a vertex of degree greater than $\Delta$.
   If the maximum degree is bounded, all three starts can
   be taken in $T$.
2. On a subsequence of growing orders one can choose
   $X'\supseteq X$ of order $o(n)$ and obtain $\Omega(n)$
   pairwise disjoint bounded configurations in $K-X'$,
   each with **two original starts in $T$**, and a third in
   $T$ or adjacent to $X'$. The added vertices outside
   $\Sigma$ can all be chosen with degrees tending to infinity.
   In particular for $T=N_K(X)\setminus X$ this preserves
   two starts adjacent to original hubs, with only the third
   possibly requiring an added hub.

The subdivision case uses the [computer-assisted exterior
count](../packing/README.md#the-charge-at-a-deleted-set). All
width and path hypotheses are those of one common selection.

## Two allowed sets of starts in one decomposition

For the moment take any disjoint sets $H,Z$ with
$\Sigma\subseteq H$, $|H|\ge4$, leaving a graph
$G=K-(H\cup Z)$ with components of order at most $s$.
Write $Y=H\cup Z$, $T_0=T-Y$, and choose any
$T_1\subseteq V(G)$ containing $T_0$. Put
$$
                     W=N_K(Y)\setminus(Y\cup T_1).
$$
Call a component successful if it gives a configuration
with at least two starts in $T_0$ and all three starts in
$T_1$. If $q$ components are successful then
$$
 |T|\le qs+(C+1)\left[
     |Y|\bigl(1+2\lfloor\log_2(s+2)\rfloor\bigr)+2|W|
                   \right],                                 \tag{1}
$$
where $C$ is the exterior count constant.

Use two separate collections of maximal connected sets in
$G$. Within each collection the sets are disjoint.

* Take the $T_0$-free sets with at most one external
  neighbor in $G$. Their external neighbors together number
  at most $2|Y|\lfloor\log_2(s+2)\rfloor$ by the
  [private-position count](TWO.md#charging-all-cut-positions-at-once).
* Take the $T_1$-free sets with at most two external
  neighbors in $G$. Each contains a vertex of $W$, since
  otherwise those at most two neighbors would separate it
  from $Y$ even in the 3-connected completion. Thus all
  their external neighbors number at most $2|W|$, by
  [maximal-side disjointness](THREE.md#a-general-bound-for-an-arbitrary-decomposition).

In unsuccessful components discard the sets in both
collections and their external neighbors. A surviving
subdivision would admit two disjoint paths to $T_0$ and
three to $T_1$, separately by Menger. Otherwise deleting
at most one or two vertices respectively would leave a
surviving subdivision vertex in one of the discarded
maximal sets.

These two conclusions combine. Send two units from $T_0$
to vertices of the subdivision through the
[unit-capacity vertex network](EVEN.md#bounding-the-cost-of-disjoint-links).
Use capacity one on source and sink arcs as well. Allow
starts throughout $T_1$, and augment once along a simple
residual path, possible by the three-path assertion. The
two used source arcs stay used, since a simple augmenting
path cannot revisit the source. Removing circulations
does not change this as no forward arc enters the source.
Extracting paths and trimming them at first contacts gives
the claimed simultaneous choice. Thus the remaining set
induces no subdivision.

The remaining vertices have full degree at least three in
$K$, with all exterior neighbors among $Y$ and the charged
external neighbors. The [exterior count](../packing/README.md#the-charge-at-a-deleted-set)
bounds their number by $C$ times the bracket in (1).
Neither kind of maximal set contains a target of $T_0$.
These observations give (1), irrespective of any overlap
between the two collections.

## A fixed degree threshold

Include $X,\Sigma$ in $H$, padding to four vertices if
necessary. Take $Z$ by [recursive separation](../../boundary041/recursive/README.md)
outside $H$, so $|Z|\le n/D_s^{1/10}$. To $T_0$ add all
remaining vertices with a neighbor in $Y$ of degree above
$\Delta$ to make $T_1$. We have $|W|\le\Delta |Y|$.
Since $D_s^{1/10}/\log s$ tends to infinity, fix $s$
large enough in terms of $\epsilon,\Delta$ and then take
$n$ sufficiently large to make the last term in (1) at
most $\epsilon n/2$. Taking one configuration per
successful component proves assertion 1, including the
stronger option in bounded degree.

## Allowing only a vanishing number of additional hubs

Initially take $H=X\cup\Sigma$, padded to size at least
four if necessary. Padding may be dispensed with by taking
the extra constant number of vertices in $Z$ instead:
the argument of (1) needs only $|Y|\ge4$ and
$\Sigma\subseteq Y$. We use this latter convention.
Keep $T$ fixed through the construction. At any stage
$|H|=o(n)$. Use the same separation $Z$, with the possible
constant padding, and set
$$
         T_1=T_0\cup\bigl(N_K(H)\setminus Y\bigr).
$$
If a fixed $s$ gives $q\ge\epsilon n/(2s)$ on infinitely
many members, we are done on a subsequence with $X'=H$.
Otherwise let $s$ tend to infinity sufficiently slowly
along a subsequence with $q<\epsilon n/(2s)$ at each step,
as in the [three-arm proof](THREE.md#the-subsequence-and-the-original-set).
Choose the members large enough that
$|H|\log(s+2)=o(n)$. Then $|Y|\log(s+2)=o(n)$ as well.
It follows from (1) that $|W|\ge\epsilon n/(8(C+1))$
for large orders.

Every member of $W$ has a neighbor in $Z$, and none has a
neighbor in $H$. Retain from $Z$ only the vertices of
degree above $\sqrt{n/|Z|}$, interpreting the case $Z$
empty as already impossible. The discarded vertices
touch at most $\sqrt{n|Z|}=o(n)$ members of $W$. Adjoin
the retained vertices to $H$. The external neighborhood
of $H$ increases by at least $\epsilon n/(16(C+1))$
for large orders, since at most $|Z|$ old external
neighbors cease to be external. All the added vertices
have degrees tending to infinity.

Iterating this increase more than $16(C+1)/\epsilon$
times is impossible. After finitely many steps the
successful alternative holds on a subsequence. The two
starts still belong to the original $T$ by construction,
and the final forbidden set has order $o(n)$. This proves
assertion 2.
