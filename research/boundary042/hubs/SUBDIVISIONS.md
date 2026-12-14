# Reaching the same subdivision of the complete graph on four vertices

The [subdivision packing and exterior count](../packing/README.md)
give the following consequences. They depend on the finite
[series-parallel calculation](../packing/PROFILES.md), together
with the written arguments and high average degree input cited
in that packing theorem.

In each assertion an object consists of one subdivision of
$K_4$ and the specified number of vertex-disjoint simple paths
from different targets to different vertices of the subdivision.
Each path meets the subdivision only at its last vertex and
may have length zero. The last vertices need not be branch
vertices. Distinct objects have no vertices in common.

* **One path, arbitrary degrees and no minimality.** In any
  dyadic-free graph on $n$ vertices let $X$ be forbidden and
  $T$ any set of $t\ge1$ targets outside $X$. If $|X|$ plus
  the number of vertices of degree below three is at most
  $at$ for a sufficiently small absolute $a>0$, then outside
  $X$ there are $\Omega(t)$ objects with one path each.
  The subdivision orders are absolutely bounded and the
  path lengths are $O(\log(2n/t))$.
* **Two paths, arbitrary targets.** In the
  [selected graph](../../boundary041/powers/SELECTION.md)
  $K$ of order $n$, delete any $o(n)$ vertices. For any
  $\epsilon n$ or more targets among the remaining vertices,
  there are $\Omega_\epsilon(n)$ objects of bounded order
  with two paths each, for all sufficiently large $n$.
  The constants may depend on $\epsilon$.
* **Three paths, neighborhood targets.** In $K$ take $X$
  containing both ends of the removed edge, with $|X|\ge3$,
  and use the external neighborhood $T$ of $X$ as targets.
  For every sufficiently large fixed $s$, some further set
  $Z$ of size at most $n/D_s^{1/10}$ gives the following
  alternative when $|X|+|Z|\le c|T|$, for an absolute $c>0$.
  Either at least $|T|/(2s)$ objects of order at most $s$
  with three paths each avoid $X\cup Z$, or adjoining $Z$ to
  $X$ gains at least $c|T|$ new neighbors outside $X\cup Z\cup T$.
  Here $D_s=\exp(10^{-6}\sqrt{\log s})$. In particular for
  $|X|=o(n)$ with $|T|\ge\epsilon n$, the same subsequence
  and possible $o(n)$ enlargement of $X$ as in the
  [three-path argument](THREE.md#the-subsequence-and-the-original-set)
  yield linearly many bounded objects with three paths
  each. If no $o(n)$ enlargement can gain a linear number
  of new neighbors then no enlargement or subsequence is
  needed.

## Which properties are used

These are transfer statements. In fact the arguments apply
to a family of connected subgraphs on at least three vertices
with the following respective inputs.

1. For the first assertion assume the uniform hitting-set
   statement: if at most $\eta |H|$ vertices in a nonempty
   induced subgraph $H$ have degree below three there, every
   set meeting all family members of order at most $s_0$
   in $H$ has size above $\eta |H|$. Here $\eta>0,s_0$ are
   absolute. Use a maximal disjoint collection of these
   members instead of cycles in [the residual path argument](EVEN.md).
   The union $Y$ of their vertices yields exactly the same
   expansion inequality outside $Y$, since a disjoint member
   could be added. None of the flow construction depends on
   edges inside a member. After trimming at first hits, at
   most $s_0$ paths hit each one. This gives $a=\eta/16$ and
   at least $\eta t/(16s_0)$ objects.
2. For the other two assertions it suffices that if a
   vertex set $U$ induces no family member, and all its
   vertices have degree at least three in $K$, then
   $|U|\le C|N_K(U)\setminus U|$ for an absolute $C$.
   Use this count instead of the even-cycle count in
   [TWO](TWO.md) and [THREE](THREE.md). When the surviving
   set in either argument contains a family member, at
   least one of its vertices survives the attempted
   separation by one or two deleted vertices. Menger then
   gives the two or three paths exactly as there. The
   maximal-set estimates are independent of the object.
   All counts and bounds follow with the new $C$.

For subdivisions of $K_4$ the two required inputs are
exactly the theorem and [first fact](../packing/README.md#the-charge-at-a-deleted-set)
of the packing argument. In particular the second and third
assertions use only the counting part of that proof, on top
of the selected graph's separator and power-path bounds.

## Restrictions on the connecting paths

In the selected graph, disjoint paths to the subdivision give route
constraints, even at positions inside its subdivided edges.
For targets adjacent to $X$, suppose $|X|=o(n)$ and that
linearly many bounded objects have at least two paths each.
Except in $O_s(|X|)$ objects of order at most $s$, for every
pair of their paths of lengths $a,b$ and every simple path
of length $l$ inside the subdivision joining the two landing
vertices,
$$
                        a+b+l+2\ne 2^j\qquad (j\ge2).
$$
Indeed the three sections concatenate simply. Appending
edges to $X$ gives either a prohibited cycle or a path of
that power length between distinct members of $X$. For
each length separately at most $2|X|$ offending objects
are possible by the [equal-power bound](../../boundary039/pairs/PACKING.md#counting-private-positions).
The paths used **inside one object** are alternatives, so
it suffices to take one witness per offending object.
There are only finitely many lengths at this order bound.
The argument makes no assumption that paths in different
copies have matching lengths, or that different targets
use different vertices of $X$.
