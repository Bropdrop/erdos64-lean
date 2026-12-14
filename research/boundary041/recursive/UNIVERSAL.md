# A linear packing of bounded even cycles at arbitrary degrees

**Theorem.** There are absolute constants $\eta>0$ and an
integer $s\ge4$ with the following property. In every finite
nonempty simple graph $R$ on $n$ vertices with no simple
cycle of length a power of two at least four, if at most
$\eta n$ vertices have degree less than three, then every
set hitting all simple **even** cycles of length at most
$s$ has size greater than $\eta n$.

In particular there are more than $\eta n/s$ pairwise
vertex-disjoint such cycles, by taking a maximal packing.
For graphs of minimum degree at least three, sufficiently
large **even girth** alone therefore forces a dyadic cycle.
Short odd cycles are unrestricted. Here even girth means
the length of a shortest even cycle, taken to be infinite
if none exists.

This is a written asymptotic argument. It neither gives a
useful numerical value of $s$ nor assumes the original graph
is a minimum counterexample. All the cycles occur in $R$.

## Relation to earlier results

Nostos, [*Power-of-two cycles in graphs of large girth*](https://doi.org/10.5281/zenodo.24635956),
Theorems A and B, reports a large-girth result and a linear
packing of bounded-length cycles for minimum degree three.
Those statements allow odd cycles in the packing. We use
the idea of charging disjoint paths of fixed dyadic length
to a deleted set, as in Appendix B of that report. The
additional requirement here is a packing entirely of even
cycles, including when odd cycles have no small transversal.
We do not use Theorems A or B as inputs. See the earlier
[attribution record](../../boundary011/README.md#relation-to-the-large-girth-report)
for the version consulted.

We do use the high average degree theorem of Liu and
Montgomery, [*A solution to Erdős and Hajnal's odd cycle
problem*, Corollary 1.3](https://arxiv.org/abs/2010.15802v2).
In particular there is an absolute $d$ such that any
dyadic-free simple graph on $q$ vertices has at most $dq$
edges. Apply their corollary to a tail of the powers of
two, starting sufficiently far out that
$2u\le\exp(u^{1/10})$ for every term $u$.

## Two counting facts

For any vertex set $X$ and any fixed $p=2,4,8$, a collection
of paths in $R$ of length $p$ with distinct ends in $X$
and pairwise disjoint interiors outside $X$ has size at
most $d|X|$. Indeed equal unordered end pairs would give
a dyadic cycle. The graph of end pairs is itself dyadic-free,
since a simple dyadic cycle in it would lift to a simple
cycle of length multiplied by $p$. There is no bound on
how many paths may share one end.

First, there is an absolute $C$ such that whenever $U$
is disjoint from $X$, has all outside neighbors in $X$,
and all its vertices have degree at least three in $R$,
$$
            R[U]\text{ has no even cycle}
                      \quad\Longrightarrow\quad |U|\le C|X|. \tag{1}
$$
Apply the [odd-cycle incidence forest proof](CYCLES.md#deleting-all-even-cycles-costs-a-positive-fraction)
to $R[U\cup X]$, with $F=R[U]$. We detail the change of
constants to cover even the case $X=\varnothing$. There
are at most $d|X|$ vertices of $F$ of degree below two.
The set $Z$ from maximal disjoint paths of lengths two and
six between degree-two vertices has at most $10d|X|$
members, by the length-four and length-eight counts.
At most $|Z|+d(|X|+|Z|)$ degree-two vertices lie in or
touch $Z$, using the length-two count with exterior
$X\cup Z$. No assumption on the degrees in $X$ enters.
Thus the marked nodes of the incidence forest, their
degree sum and the total number of remaining paths are
all $O(|X|)$. The argument excluding three successive
triangles bounds their lengths as before. This proves (1)
without any additive term.

Second, let $F$ be induced in $R$, with all its vertices
of degree at least three in $R$, and suppose $X$ contains
all its outside neighbors and is disjoint from it.
For $v\in V(F)$ let $P$ be a component of $F-v$.
If $F[P\cup\{v\}]$ has no even cycle, then there is a
path of length two or four with distinct ends in $X$
and interior in $P\cup\{v\}$, provided $P$ touches $v$.

Indeed if some vertex of $P$ sees two vertices of $X$
we have length two. Otherwise mark the vertices of $P$
seeing $X$. Take $U=P$ if $v$ has exactly one edge into
$P$, and $U=P\cup\{v\}$ otherwise, leaving $v$ unmarked.
With the degrees in $F[U]$ and one extra unit at each
marked vertex, the total shortfall from degree three is
at most one. In the first case only the neighbor of $v$
can be short. In the second only $v$ can be short.

Two marked vertices must have a common neighbor in $F[U]$.
Otherwise a cycle of odd length $l$ has at most
$\lfloor l/2\rfloor$ marks by taking steps of two around
it. In the connected graph $F[U]$ every block is a bridge
or an odd cycle, except for a possible singleton graph,
by the [incidence argument](CYCLES.md#the-incidence-forest-of-odd-cycles).
In a leaf block that is a bridge, the leaf vertex
contributes at least one shortfall even if marked. In
a leaf cycle the $l-1$ noncut vertices contribute at least
$l-1-\lfloor l/2\rfloor\ge1$. Two leaf blocks give a
contradiction. With a single block the same counts without
a cut vertex give at least two shortfalls, including for
a single edge or a singleton. Thus a common neighbor
exists. Extend the two-edge path at both ends to $X$.
Coincident ends would give a four-cycle, so this proves
the second fact.

## Cutting by expansion at the size of the small side

Fix a small constant $0<a<1/10$ with $aC<1/2$ and use
$\phi(k)=a/(1+\log k)^2$. We will choose $\eta$ sufficiently
small and then $s$ sufficiently large. All bounds below
hold in this order, with absolute constants allowed to
depend on $d,C,a$.

Suppose a set of at most $\eta n$ vertices hits every even
cycle of order at most $s$. Remove it, all vertices of degree
below three and all vertices of degree above a fixed $\Delta$
chosen large enough that $2d/\Delta<\eta$. This costs at most
$3\eta n$ vertices. Every surviving vertex originally had
degree at least three. No even cycle of length at most $s$
survives.

In a current component of order exceeding $s$, if a nonempty
set of size $k$ at most half the order has fewer than
$\phi(k)k$ external neighbors in that component, delete
those neighbors. Continue until no such cut remains, setting
aside components of order at most $s$ as soon as they appear.
Write $X$ for all deletions so far and $U$ for all vertices
in components set aside. Each component set aside has no
even cycle, so (1) gives $|U|\le C|X|$.

Cuts with $k\le s$ cost at most $a|U|$ in total because
the chosen small sides are disjoint and are set aside.
Cuts with $k>s$ cost $O(n/\log s)$. Indeed charge each
vertex on the chosen side $\phi(k)$, and observe that
successive charged sizes for one vertex decrease at least
by half. Thus each dyadic size range $[2^j,2^{j+1})$
charges that vertex at most once. Sum the resulting
inverse squares. Taking $s$ sufficiently large gives
$$
          |X|\le 4\eta n+a C|X|,\qquad
          |X|\le8\eta n,\qquad |U|\le8C\eta n.                \tag{2}
$$

Write $G_i$ for the remaining components, $m_i=|V(G_i)|>s$.
They satisfy the local expansion hypothesis of the
[connected-set lemma](STEINER.md), with maximum degree
bounded by $\Delta$. There are no edges between them or
to $U$. Even if the initial graph is small, (2) forces
at least one such component for small $\eta$, or gives
the contradiction already.

## A failed construction inside each component

In each $G_i$ try the unit production from
[the batch argument](BATCH.md#what-failure-of-one-construction-gives).
We specify all changes, in particular how to charge flags
without any minimality. Temporarily put $m=m_i$ and
$D=D_m$. Since $\phi(m)\ge1/D$ for sufficiently large $m$,
the size estimates for forbidden vertices, candidate trees,
and periodic placement still apply. Forbid at least four
vertices and all previously used units, as there. All
degrees in $G_i$ are bounded by $\Delta$. Use the pruning
argument with the stronger starting expansion $\phi(m)$.
The two prunings producing $F$ retain expansion at least
$$
                  \beta=\phi(m)/64.
$$
Indeed the [first pruning](../../boundary040/expansion/PRODUCTION.md#keeping-large-trees-available)
gives expansion at least $\phi(m)/8$ and the second applies
after excluding the candidate trees. Temporary prunings
to find those trees do not change their ambient graph.
All estimates requiring only $1/(64D)$ remain valid.
In particular $|G_i-F|\le m^{2/5}$, counting omitted
vertices, and the trees are accessible after two deletions.

Use the [torso](../../boundary040/expansion/TORSO.md)
$J$ of $F$ with this $\beta$. Each omitted component of
$F-V(J)$ has order at most $2/\beta$ and at most two torso
neighbors. Use the following exceptions in $F$.

* All cut vertices and contacts of the candidate trees.
* All vertices seeing at least two neighbors in $R-F$.
* All vertices on an inclusion-maximal vertex-disjoint
  family of two-edge paths in $F$ between distinct vertices
  with neighbors in $R-F$.

Flag each retained exception and the at most two neighbors
of each omitted component containing an exception.
As in the batch argument, an induced cycle in $J$ of
length at most $D^2$ avoiding flags and with connected
complement suffices to make the next unit. The hypotheses
on the interior degrees in the
[change of length argument](../../boundary040/expansion/UNBOUNDED.md#a-change-of-length-for-every-required-modulus)
follow exactly from the stated exceptions. Neither the size
of $R-F$ nor any order minimality enters that argument.

If such a cycle can be used at every step, then
[periodic placement](../../boundary040/expansion/PERIOD.md)
gives a forbidden dyadic cycle in $G_i$. Choose a failed
step for each $i$, fixing $F_i,J_i$ and its set of flags.
There is no induced cycle as described in its torso.

## Short sides and the total number of flags

Two types of connected sets in $F_i$ will be small.

* Each inclusion-maximal set $A_v$ consisting of a cut
  vertex and all its small sides has order at most
  $1+1/\beta$. We consider such sets over all cut vertices.
  They are disjoint as in the
  [cut argument](../../boundary040/expansion/PENDANT.md#disjoint-witnesses-for-the-outermost-cuts).
  Each costs at most two flags for its cut vertices together.
  The union of the small sides of one cut has at most one
  external neighbor in $F_i$.
* The omitted components of $F_i-V(J_i)$ are disjoint
  from each other and have at most two external neighbors
  in $F_i$.

For either list call a member damaged if it sees $G_i-F_i$.
There are at most $\Delta m_i^{2/5}$ damaged members in
each list. Every undamaged omitted component has order at
most an absolute $b$. The same holds for the union of
the small sides of an undamaged $A_v$. Indeed such sets
are of order $O_a((1+\log m_i)^2)$, hence less than $m_i/2$,
and have at most two external neighbors **in $G_i$**.
The inequality $k\phi(k)\le2$ bounds their orders by a
constant $b=b(a)$. Take $s>b+2$.

For a common exterior put
$$
                 Y=X\cup\bigcup_i(V(G_i)\setminus V(F_i)).
$$
Every outside neighbor of every $F_i$ is in $Y$, which
is disjoint from all $F_i$. At each undamaged maximal
$A_v$ use any one small component $P$ and the root $v$.
The graph on $P\cup\{v\}$ has at most $b+1$ vertices and
therefore no even cycle. The second counting fact gives
a path of length two or four to $Y$ with interior in
$A_v$. These interiors are disjoint across the collection.
Thus there are at most $2d|Y|$ undamaged maximal sets.
The two loss tests in the exception list also use the
fixed-length count, separately, just as in
[the batch proof](BATCH.md#a-common-charge-for-flags).
Candidate-tree contacts are included among vertices
seeing $G_i-F_i$, of which there are at most
$\Delta m_i^{2/5}$. With $f_i$ the number of flags in $J_i$,
$$
       \sum_i f_i\le C_1\left(|X|+
                  (1+\Delta)\sum_i m_i^{2/5}\right)
              \le C_1\big(8\eta+(1+\Delta)s^{-3/5}\big)n.    \tag{3}
$$
Here $C_1$ is an absolute constant, independent of $\Delta$.

## A forest of short replacements

Choose $\tau>0$ small, then a flag density $\sigma>0$
from [the connected-set lemma](STEINER.md) at parameter
$\tau$. Discard entire components $G_i$ with
$f_i>\sigma m_i$. Their total order is at most the bound
in (3) divided by $\sigma$.

In a remaining $G_i$, write $m=m_i$ and take
$L=\lceil 16\log m/\tau\rceil$. All flags in $J_i$ are
covered by one connected set of order at most $2\tau m$
whose order is greater than $2L/\beta$, by
[projection to the torso](STEINER.md#projecting-to-a-torso).
If the rest of $J_i$ has a cycle of length at most $L$,
that cycle together with all small sides of its deletion
avoids every flag. This union has order at most
$L+2L/\beta\le D_m^2$ for large $s$. The
[peripheral cycle argument](../../boundary040/expansion/CYCLES.md#the-peripheral-cycle)
now gives exactly the cycle forbidden at the failed step.
Thus after deleting the connected set the torso has no
cycle of length at most $L$. Use the
[shell estimate](../../boundary040/expansion/CYCLES.md#a-forest-after-a-small-deletion)
to delete at most $8m\log m/L\le \tau m$ more vertices
and leave a forest in the torso.

Delete from the physical graph all the indicated torso
vertices, $G_i-F_i$, and every damaged omitted component
of $F_i-V(J_i)$. The latter cost at most
$(2/\beta)\Delta m^{2/5}$ vertices. The surviving graph
has no even cycle. To see this, every remaining omitted
component has order at most $b$. Any simple cycle using
at least three torso vertices would project to a simple
cycle in the remaining torso forest, by following its
successive distinct torso vertices. With two torso
vertices it uses at most two omitted components and has
length at most $2b+2$. With at most one torso vertex its
length is at most $b+1$. Taking $s>2b+2$ excludes even
cycles in these last cases by the original hitting set.

## The contradiction

Take as deleted set $Z$ the initial $X$, the set-aside
vertices $U$, all discarded components and the deletions
in the last step. These leave no even cycle. By (1),
$n\le (C+1)|Z|$. But
$$
 \frac{|Z|}{n}\le
  8(C+1)\eta+\frac{C_1}{\sigma}
        \big(8\eta+(1+\Delta)s^{-3/5}\big)
       +3\tau+
       \sup_{m>s}\frac{1+128\Delta/\phi(m)}{m^{3/5}} .
$$
For clarity, fix $a$ as above, then take $\tau$ small
enough that $3\tau<1/(4(C+1))$. Fix $\sigma$ using just
$a,\tau$. Choose $\eta$ sufficiently small for the terms
proportional to $\eta$, then $\Delta$ sufficiently large
for the initial deletion. Finally take $s$ sufficiently
large for all thresholds, the cost of the large-side cuts,
and the terms tending to zero with $s$. This gives
$|Z|/n<1/(C+1)$, the desired contradiction.

The theorem forces many short even cycles, allowing
unbounded degrees and arbitrary incidences between them.
It does not show that these cycles can be combined into
a simple dyadic cycle.
