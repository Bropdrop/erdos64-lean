# Removing a small fraction of vertices leaves uniformly small pieces

A separator that is small relative to the **whole** graph need
not be small relative to the pieces on which one wants to use
it again. Here we obtain a uniform bound on piece sizes with
a single budget for the entire recursion. The order of the
original graph can be arbitrarily large compared with this
bound.

Use any of these ambient graphs $R$, always finite, simple
and without a simple dyadic cycle (length $2^j$, $j\ge2$).

1. The [selected graph $K$](../../boundary039/pairs/REDUCTION.md)
   from a hypothetical failure of Erdős 64. There is no degree
   ceiling.
2. A 2-connected graph of minimum degree at least three and
   maximum degree at most a fixed $\Delta$.
3. A graph of least order among all nonempty dyadic-free
   simple graphs of total degree deficit at most two, if
   one exists. Again there is no degree ceiling.

Write $n=|V(R)|$ and $D_s=\exp(10^{-6}\sqrt{\log s})$, using
natural logs.

**Theorem.** For every sufficiently large integer $s$, deleting
at most $n/D_s^{1/10}$ vertices leaves every component of order
at most $s$. The lower threshold on $s$ is independent of $n$.
It may depend on $\Delta$ in case 2. In particular these
families are hyperfinite in the vertex-deletion sense. For
sufficiently small $\varepsilon>0$ one can delete at most
$\varepsilon n$ vertices and leave pieces of order at most
$$
                  \exp(O(\log^2(1/\varepsilon))).
$$

There are two savings. First, all parts of comparable size
in a round charge a **common** exterior. This avoids counting
a vertex of arbitrarily high degree once for every component
it touches. Second, the costly cut used in an expanding part
reduces the size to a fixed power of $D_s$ on its own scale.
While working at that scale, cuts of this type from nearby
larger scales can no longer be incident to the current pieces.

We first prove the [cut for expanding parts](BATCH.md).
The argument below combines that cut with ordinary cuts
from small external neighborhoods. See also the
[consequences for short cycles](CYCLES.md).

## One scale

Keep the current connected components after all deletions.
Use scales $r=2^j$ in decreasing order starting with the
largest power of two at most $n$. Work only at sufficiently
large scales. At the start of scale $r$ all components have
order less than $2r$. In each component $G$ with
$r\le m=|V(G)|<2r$ and vertex expansion less than $1/D_m$,
take a nonempty set $A$ of at most half its vertices with
fewer than $|A|/D_m$ outside neighbors in $G$. Delete those
neighbors and continue at the same scale until no such
component remains. Each $A$ falls below the current scale
and all these sets in the round are disjoint. Thus these
ordinary cuts cost at most $n/D_r$.

The remaining components in the range $[r,2r)$ form a
family as in [the batch lemma](BATCH.md). Let $X_r$ be
the set of vertices already deleted that have a neighbor
in the family, including any from this round. By that
lemma at most
$$
             n/D_r^{1/5}+D_r^{2/5}|X_r|                     \tag{1}
$$
further deletions suffice to split all those components into
pieces of order at most $D_r^4$. Call this second kind of
deletion an expanding-part cut. In particular the order
of each new component is less than $r$.

## Paying for the whole recursion

We claim by downward induction that the expanding-part cut
at each scale $r$ costs at most $n/D_r^{1/8}$. For any fixed
$a>0$, writing $d=10^{-6}\sqrt{\log 2}$ gives
$$
       \sum_{i\ge j}D_{2^i}^{-a}
       =\sum_{i\ge j}\exp(-ad\sqrt i)
       =O_a\big((1+\sqrt j)\exp(-ad\sqrt j)\big).            \tag{2}
$$
This follows by integration with the substitution $u=\sqrt i$.
All ordinary cuts up through the current round therefore
contribute at most $n/D_r^{9/10}$ to $|X_r|$ for large $r$.

Suppose instead that a member of $X_r$ was deleted by an
expanding-part cut at scale $2^i>r$. At that moment it
belonged to the same component as its surviving neighbor
in the current family. Immediately after the cut, the
neighbor's component had order at most $D_{2^i}^4$. All
subsequent deletions can only reduce this order. Consequently
$$
                    4d\sqrt i\ge\log r=j\log 2.
$$
By induction and (2), these earlier expanding-part cuts
contribute at most
$$
       O\big(n(1+j)\exp(-j(\log 2)/32)\big)
                         \le n/D_r
$$
for large $r$. These estimates also hold for the initial
round with no earlier expanding-part cuts. Substituting
in (1) gives the induction claim, because
$D_r^{-1/5}+2D_r^{-1/2}\le D_r^{-1/8}$ for large $r$.
All asymptotic thresholds are uniform in the initial order.

Stop after the round at the largest power of two at most
$s$. If $n<s$ no deletion is required. Otherwise (2) for
$a=1$ and $a=1/8$ bounds the entire cost by $n/D_s^{1/10}$
for sufficiently large $s$. The sizes already lie below
the final scale, proving the theorem.

## Even cycles without any structural hypothesis

A [separate application](UNIVERSAL.md) and its
[connected-set lemma](STEINER.md) give a linear packing of
bounded **even** cycles in every dyadic-free graph of minimum
degree at least three, with no degree ceiling and even with
a small fraction of degree exceptions. This application uses
Liu and Montgomery's high average degree theorem. The
hyperfinite conclusion above remains restricted to the
three stated ambient settings.
