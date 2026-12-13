# Three disjoint paths to the same even cycle

Use the [selected graph](../../boundary041/powers/SELECTION.md)
$K=J-e$ of order $n$, with $J$ 3-connected and $K$ dyadic-free.
There is no degree ceiling. Let $X$ contain the ends of $e$
and have size at least three. Write $T=N_K(X)\setminus X$.
Call a configuration a simple even cycle in $K-X$ with three
vertex-disjoint simple paths in $K-X$ from **different**
members of $T$ to three different places on that cycle.
Each path meets the cycle only at its end. Zero lengths are
allowed. One can append one edge to $X$ at each start,
with coincidences in $X$ permitted.

**Quantitative alternative.** There is an absolute $c>0$.
For every sufficiently large integer $s$ there is a set
$Z\subseteq V(K)-X$, of order at most
$$
             n/D_s^{1/10},\qquad
             D_s=\exp(10^{-6}\sqrt{\log s}),
$$
such that at least one of the following holds, provided
$|X|+|Z|\le c|T|$.

* There are at least $|T|/(2s)$ pairwise vertex-disjoint
  configurations of order at most $s$, avoiding $Z$.
* Adjoining $Z$ to $X$ gains at least $c|T|$ **new**
  neighbors outside $X\cup Z\cup T$.

In particular, on a sequence where $|X|=o(n)$ and
$|T|\ge\epsilon n$ for fixed $\epsilon>0$, after passage
to a subsequence and enlarging $X$ by $o(n)$ vertices if
necessary, there are $\Omega(n)$ disjoint configurations of
bounded order with respect to the enlarged $X$. For the
original $X$ no enlargement is needed if adjoining any
$o(n)$ vertices always gives only $o(n)$ new neighbors.
The subsequence and enlargement statements are detailed
below. The theorem does not claim three distinct ends
inside $X$.

## A general bound for an arbitrary decomposition

We rely on the [odd-cycle incidence bound](../../boundary041/recursive/UNIVERSAL.md#two-counting-facts).
In the selected graph there is an absolute $C\ge1$ such that
for any vertex set $U$ inducing no even cycle, with all degrees
in $K$ at least three at $U$, we have
$$
                        |U|\le C|N_K(U)\setminus U|.          \tag{1}
$$
The cited bound uses the uniform-length path count. Here
one can use the selected graph's smaller-order implication
as in [the hub estimate](README.md#the-inputs).

Suppose $Z$ is **any** further set disjoint from $X$ such
that the components of $G=K-(X\cup Z)$ have order at most
$s$. Write
$$
       T'=T-Z,\qquad W=N_K(Z)\setminus(X\cup Z\cup T).
$$
Let $q$ count the components of $G$ each containing a
configuration, entirely within that component. We claim
$$
          |T|\le qs+(C+1)(|X|+|Z|+2|W|).                    \tag{2}
$$

In $G$ consider all maximal nonempty connected vertex
sets disjoint from $T'$ with at most two external neighbors
in $G$. These sets are **disjoint**. Indeed external
neighborhood size is submodular, since the size of the
closed neighborhood is submodular by taking unions and
subtracting the set size preserves submodularity. For
intersecting incomparable connected sets $A,B$ there is
a neighbor of the intersection in $A-B$ and another in
$B-A$, by connectivity in each. Thus if both sets have
at most two external neighbors, so does their union.
That union is connected and avoids $T'$, contradicting
maximality.

Every maximal set has a vertex in $W$. Otherwise it has
no edge to $Z$, and has none to $X$ since it avoids $T'$.
Deleting its at most two neighbors in $G$ would separate
it from $X$ even in $J$, since both ends of $e$ are in
$X$. Thus there are at most $|W|$ maximal sets. Let $A$
be the union of their external neighbor sets in $G$, of
order at most $2|W|$.

Take the components of $G$ counted as **not** containing
a configuration and discard in them the maximal sets and
all of $A$. The remaining vertex set $U$ induces no even
cycle. Suppose an even cycle survived. In its component
there are three vertex-disjoint paths from $T'$ to this
cycle. Otherwise Menger gives a separator of size at most
two, allowing deletion of endpoints. Some cycle vertex
survives that deletion, and its component after the
deletion avoids $T'$ and has at most two external
neighbors in $G$. It would have belonged to one of the
discarded maximal sets. This contradiction proves the
three-path assertion. Trimming at first cycle contacts
gives a configuration in the component, again impossible.

Every external neighbor of $U$ lies in $X\cup Z\cup A$:
no edge from $U$ enters a removed maximal set by definition
of $A$, and different components of $G$ are separate.
Apply (1). The only members of $T$ not accounted for by
$U$ and the $q$ good components are in $Z$ or $A$ since
the maximal sets contain none. This proves (2).

## Choosing the decomposition

By [recursive separation](../../boundary041/recursive/README.md)
we may remove at most $n/D_s^{1/10}$ vertices to leave
components of order at most $s$. The proof uses the induced
width estimate, which holds for this selection by the
[unified choice](../../boundary041/powers/SELECTION.md#the-width-argument-uses-this-same-choice).
Use as $Z$ the removed vertices not already in $X$.
With $c=1/(8(C+1))$, (2) gives the quantitative alternative.
Take just one configuration in each good component.

## The subsequence and the original set

Suppose $|X|=o(n)$ and $|T|\ge\epsilon n$ along a sequence
of growing orders. If for some fixed $s$ there are infinitely
many members with $|T|/(2s)$ disjoint configurations of order
at most $s$, restrict to that subsequence. Otherwise pass
to a subsequence and let $s$ increase to infinity sufficiently
slowly that the first alternative still fails. Explicitly,
for the $j$th sufficiently large integer $s$ take a later
member beyond the last success at that fixed $s$. The
resulting $Z$ has order $o(n)$ and the second alternative
gives at least $c\epsilon n$ new neighbors. Replacing $X$
by $X\cup Z$ loses at most $|Z|$ of the old neighbors.
After discarding finitely many terms the neighborhood
fraction therefore increases by at least $c\epsilon/2$.

Repeat on this subsequence if necessary. Only a bounded
number of such increases is possible. The final set still
has size $o(n)$, and the first alternative holds for a
fixed bound on a subsequence. If no enlargement by $o(n)$
can gain a linear number of new neighbors, the second
alternative in the first step is impossible. In that
case a fixed $s$ suffices for **all sufficiently large**
members: otherwise choose failures at unbounded integer
bounds, using a later member for each bound and taking
the enlargement empty off the resulting subsequence.

## Consequences for the path lengths

For each fixed bound $s$, outside $O_s(|X|)$ of any disjoint
family of these configurations, **no** two of the three
target vertices have a simple path inside the configuration
of length $2^j-2$, $j\ge2$. For each such length up to
$s-1$ choose one offending path per configuration if present
and append edges to $X$. Equal new ends give a dyadic
cycle, impossible. Different ends give paths of that same
power length with disjoint interiors, at most $2|X|$ by
the [equal-length count](../../boundary039/pairs/PACKING.md#counting-private-positions).
Sum over the finitely many powers.

Concretely, if the three arm lengths are $a_i$ and the
cycle has length $l$, for every pair of positions with
one intervening arc of length $d$ the two values
$$
           a_i+a_j+d+2,\qquad a_i+a_j+l-d+2
$$
must both avoid powers of two at least four on these
remaining configurations. This conclusion is simultaneous
over all three pairs. The residue and size restrictions
alone are not a contradiction.

## Structure where the third arm fails

There is an additional restriction before deleting the
boundary vertices $A$. In a component with no configuration,
remove only the maximal connected $T'$-free sets with at most
two external neighbors. On the remaining vertices keep
the original edges and add an edge across each removed
set with exactly two neighbors, suppressing duplicates.
The resulting simple graph is a **cactus**: two distinct
simple cycles have at most one common vertex. This assertion
also works with an arbitrary target subset in place of $T'$
and uses no degree bound.

Indeed any two removed sets having an edge between them
would have a connected union with at most two outside
neighbors, since each uses one of its at most two neighbors
in the other set. Hence the edges added above really join
surviving vertices. Realize each edge by the original
edge when available, otherwise by one path through its
removed set. Different added edges have disjoint interiors.
A theta graph (three internally disjoint paths with the
same two ends) lifts to a theta graph. Two of its paths
have the same parity. Together they give an even cycle
using at least three surviving vertices, since the
auxiliary graph is simple. The Menger argument above gives
three disjoint paths to this cycle: after deleting at most
two vertices, at least one of those three surviving
positions is still available. This contradicts the absence
of a configuration. Two cycles sharing at least two vertices
would give a theta graph, by taking a subpath of one with
ends but no internal vertex on the other and not using
its edges. This proves the assertion. No parity is claimed
for the ordinary edge count of a cycle in the cactus.
