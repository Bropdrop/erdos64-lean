# Bounded pieces and parallel pairs at discarded vertices

Let $G$ be a finite simple graph without a simple cycle of length a
power of two at least four. Let $Y$ be any vertex set and $R=G-Y$.
All lengths below count edges. We show that a large number of
disjoint small pieces with at most one neighbor in $R$ requires
repeated contacts to the **same pairs** in $Y$, even if no one
piece contains a power-length passage to $Y$.

## An edge with a choice of costs

A passage between distinct $y,z$ in $Y$ is a simple path between
them with nonempty interior disjoint from $Y$. All passages for
one edge must have interiors in one assigned support outside $Y$.
Supports of different edges must be vertex-disjoint. Fix a bound
$b$ on support order. Call an edge flexible when its passage costs
include a set $A$ satisfying either of the following conditions.

1. $A$ contains a power of two, allowing two.
2. $|A|\ge2$ and $\gcd(A)$ is a power of two, allowing one.

**Lemma.** A simple graph on $Y$ with such flexible edges has
$O_b(|Y|)$ edges. No condition on unchosen passages is required.

Only finitely many cost sets in $[2,b+1]$ are possible. Work with
one common set $A$ at a time. For the first case, a simple dyadic
cycle of the graph of pairs lifts to one in $G$ by taking the
same power-length passage at each edge. This is impossible and
gives the asserted bound by the average degree theorem below.

In the second case put
$$
  a=\min A,\quad d=\gcd\{x-a:x\in A\},\quad
  M=(\max A-a)/d,\quad c=(\min A+\max A)/2.
$$
Here $d,M$ are positive. For every sufficiently large $k$, take
an **even** integer $h_k$ such that
$$
                   h_k=2^k/c+O_A(1),\qquad
                   a h_k\equiv2^k\pmod d .
$$
Indeed $\gcd(a,d)=\gcd(A)$, so $\gcd(2a,d)$ is a power of two
and the congruence in $h_k/2$ is soluble with bounded spacing.

Every sufficiently late $h_k$-cycle in the graph of pairs lifts
to a simple $2^k$-cycle. To see the arithmetic, let
$D=\{(x-a)/d:x\in A\}$. It contains $0,M$ and has gcd one. Each
residue modulo $M$ is a sum of a bounded number of its members,
since they generate the cyclic group and inverses are nonnegative
multiples. This includes $M=1$. Now
$$
                      (2^k-a h_k)/d=h_k M/2+O_A(1)
$$
is an integer. Take the fixed sum for its residue, complete with
copies of $M$ and pad by zeros to exactly $h_k$ terms. This is
possible for all large $k$ by the last estimate. Returning to
$A$ gives the prescribed total. All choices are independent,
and the lift is simple since only successive passages meet, at
their shared endpoint in the simple cycle.

Use Hong Liu and Richard Montgomery,
[*A solution to Erdős and Hajnal's odd cycle problem*,
Corollary 1.3, page 3](https://arxiv.org/pdf/2010.15802v2#page=3).
For an infinite increasing sequence of even integers $\sigma_i$
satisfying $\sigma_{i+1}\le\exp(\sigma_i^{1/10})$ for every $i$,
average degree at least $\max\{d_0,\sigma_1^2\}$ forces a cycle
of one of these lengths, with $d_0$ absolute. A sufficiently late
tail of $h_k$ meets these conditions since $h_{k+1}/h_k\to2$.
The same applies to a tail of the powers in the first case.
This proves the lemma.

## Finding a flexible pair in each small piece

Suppose adding edges to $G$ gives a simple 3-connected graph $J$
on the same vertices. Let $Z$ be the endpoints of the added
edges. Fix $b\ge1$ and assume $|V(G)|>b+4$. Consider a family of
connected nonempty sets $U$ of order at most $b$ in $R$, each with
at most one neighbor outside it in $R$. Take
$W=U\cup N_R(U)$, using the external neighborhood. Require the
sets $W$ to be pairwise disjoint. Discard those meeting $Z$,
at most $|Z|$ of them.

**Claim.** Each remaining $W$ supports at least one flexible pair
in $Y$. The pair may depend on the entire piece.

Every vertex of $U$ has degree at least three in $G$. If any one
has two neighbors in $Y$, use length two. Otherwise put
$T=\{u\in U:N_G(u)\cap Y\ne\varnothing\}$ and write $y(t)$ for
the unique neighbor in $Y$ of $t\in T$. In $G[W]$ every vertex
of $U$ has degree at least two and every degree-two vertex of
$U$ lies in $T$. If two members of $T$ have a common neighbor
in $W$, extend their two-edge path by their edges to $Y$.
This gives length four, since coincident outer ends would give
a square. We can therefore assume no two members of $T$ have a
common neighbor in $W$.

Choose a 2-connected block $A$ of $G[W]$ and a vertex $c$ in it
such that every vertex of $A-c$ belongs to $U$ and retains in $A$
all its incidences from $G[W]$. If $G[W]$ is 2-connected take
the whole graph, choosing $c$ as the possible unique vertex of
$W-U$ or arbitrarily if none. Otherwise take a leaf block with
its cut vertex $c$, choosing one whose noncut vertices exclude
the possible vertex of $W-U$. This exists by the block tree
and cannot be a bridge since all its noncut vertices have
degree at least two. The degree conditions also exclude a
graph on fewer than three vertices.

There are at least two distinct values $y(t)$ on $T\cap V(A-c)$.
Indeed in $J$ the outside neighbors of $A-c$ are contained in
$\{c\}$ and these values. If there were at most two such outside
neighbors, deleting them would disconnect $J$ since vertices
remain outside this bounded set and its neighbors.

Let $M$ be the degree-two vertices of $A$ other than $c$. They
belong to $T$ and no two share a neighbor. If $c$ has degree two
in $A$, call a member of $M$ conflicting when it shares a
neighbor with $c$ in $A$. Otherwise take no conflicts. There
are at most two conflicting vertices, at most one per neighbor
of $c$.

Choose $t,u\in T\cap V(A-c)$ with distinct outer ends and
including all conflicting vertices if possible. The
[marked terminal lemma](../../boundary040/minimum/MARKED.md)
applies to $A$ with poles $t,u$. Indeed $A$ is already
2-connected, has no squares or eight-cycles, and its degree-two
nonpoles have no common neighbor in pairs, by the choice of
the poles. It cannot be a single path. Hence the differences
of simple $t$–$u$ lengths have gcd one or two. Extending each
by the two specified outer edges preserves the differences,
so the resulting cost set has at least two elements and gcd
one or two.

The only remaining possibility is two conflicting vertices
$t,u$ with the same outer end $y$. They give a simple path
$$
                            t,a,c,b',u
$$
along the two neighbors $a,b'$ of $c$. Indeed $a\ne b'$ since
$t,u$ have no common neighbor. If $t=b'$ then the neighbors
of $t$ are $a,c$, forcing $u=a$ and making $c$ a common
neighbor of $t,u$, impossible. Likewise $u\ne a$.
Take a third contact $w\in T\cap V(A-c)$ with $y(w)\ne y$.
From $w$ go to a first hit of the displayed path, allowing
an immediate hit. It cannot be $c$ since $c$ has just the
two displayed neighbors. Continuing towards $t$ or towards
$u$ and extending at both ends to $Y$ gives two simple
passages of the **same** outer pair. Their lengths differ
by two or four since the hit is off the midpoint. Their
gcd therefore divides four. This proves the claim, including
the case of many exterior contacts.

## The remaining multiplicity

Select one flexible pair per retained support. The number of
**distinct** selected pairs is $O_b(|Y|)$ by the lemma, using
one representative support per pair, of order at most $b+1$.
Thus if $|Y|+|Z|=o(n)$ along a sequence of order $n$ and there
are $\Omega(n)$ disjoint supports, all but $o(n)$ of them use
pairs occurring arbitrarily often. More precisely, at most
$|Z|+O_b(q|Y|)$ are discarded or use pairs of multiplicity at
most $q$ for any positive integer $q$. One can count multiplicity
separately by the chosen cost set as well, since only finitely
many sets occur at fixed $b$.

At a repeated pair from two different supports with cost sets
$A,A'$, no element of $A+A'$ can be a power of two. Indeed the
two passages would form a simple cycle. In particular a power
in $A$ rules out a second copy with the same costs. The same is
true if $A+A$ contains a power even though $A$ does not. The
argument does not require that every exterior pair of a piece
be flexible, and does not exclude uncontrolled multiplicity
when these two-copy tests fail.

## What survives if there is no small counterexample

The following sharpens the [single-new-vertex reduction](../local/REDUCTION.md#bounded-reductions-when-condition-2-fails).
Suppose additionally that there is **no** nonempty simple
dyadic-free graph of minimum degree at least three and order at
most $2(b+2)$. This extra condition need not be known for a
given $b$. Equivalently the argument below has as another possible
outcome a genuine counterexample of order at most $2(b+2)$.
In particular a nonempty simple dyadic-free graph of deficit
$D\le1$ and order at most $b+2$ is impossible. Here
$D=\sum_x(3-d(x))_+$. For $D=1$ take two copies and join their
deficient vertices by a bridge.

Except for $|Z|+O_b(|Y|)$ supports, the following hold.

* Exactly two vertices $t,u$ of $U$ touch $Y$, each by one edge,
  at distinct ends $y,z$. There is exactly one external neighbor
  $v$ in $R$ and the number $m$ of edges to it is one or two.
* For $m=1$ put $A=G[U]$ and let $c$ be the vertex seeing $v$.
  For $m=2$ put $A=G[U\cup\{v\}]$ and $c=v$. The three vertices
  $c,t,u$ are distinct. In $A$ the degree of $c$ is two,
  $t,u$ have degree at least two with at least one of them of
  degree two, and every other degree is at least three.
  The graph $A$ is 2-connected and adding one vertex adjacent
  to $c,t,u$ gives a 3-connected graph.
* The full cost set
  $$
      E=\{2+\text{length of }P:P\text{ a simple }t\text{–}u
             \text{ path in }A\}
  $$
  has at least two elements, the gcd of its differences divides
  two, and $E+E$ contains no dyadic length. In particular $E$
  contains no power of two. The synthetic graph obtained by
  adding a vertex adjacent to just $t,u$ is dyadic-free and has
  exactly two degree-two vertices, the new vertex and $c$.

Indeed discard the supports meeting $Z$ and any admitting a
power-length passage with distinct outer ends, allowing length
two. For each fixed power at most $b+2$ the pairs supplied
by different supports are distinct by doubling, so the cost is
as stated by the lemma. As before each vertex of $U$ sees at
most one vertex of $Y$. The set $T$ of contacts has at least two
members with distinct outer ends since $U$ has at least three
neighbors outside it in $J$.

Keep $U$ with its external neighbor in $R$ only if that neighbor
has at least two edges to $U$. Add a new vertex adjacent precisely
to $T$. The resulting graph is dyadic-free. A dyadic cycle would
use the new vertex, opening to one of the discarded passages or
giving an original dyadic cycle if the two ends coincide. The new
vertex has deficit at most one, and all old vertices together
also have deficit at most one. Indeed only one old vertex can
lose one degree when a single edge to an outside neighbor is
omitted, or the retained outside neighbor can have degree two.
The assumption on small counterexamples forces **both deficits**
to be one. Thus $|T|=2$, the neighbor $v$ exists and $m=1$ or
$2$ as claimed.

When $m=1$ the attachment $c$ cannot equal $t$ or $u$. Otherwise
removing $t,u$ separates all remaining vertices of $U$ in $J$
from the exterior. There is at least one remaining vertex, since
for $|U|=2$ a single internal edge and three outgoing edges could
not give both vertices degree three. For $m=2$ distinctness is
immediate. Removing the new vertex now gives precisely the degree
description of $A$, with at least one of $t,u$ of degree two by
the exclusion of $D(A)\le1$.

To see 2-connectivity, if deleting a vertex $x$ of $A$ disconnects
it, take a component missing $c$. Its outside neighbors in $J$
can only be $x,y,z$, so it contains both $t,u$ by 3-connectivity.
In particular there is just one component missing $c$, and $x$
is different from all three specified vertices. The component
containing $c$ has a further vertex since $c$ has degree two in
$A$. Removing $x,c$ from $J$ separates this further vertex from
the first component, impossible. After adjoining a vertex adjacent
to all three specified vertices, deleting it and one more leaves
a connected graph by this argument. Deleting at most two old
vertices leaves each remaining component of $A$ touching at
least one of the three, since otherwise the same deletion
disconnects $J$. This proves 3-connectivity.

Finally the marked terminal lemma with $t,u$ as poles applies
directly to $A$, with only one degree-two nonpole. Thus $E$ has
the claimed gcd property and is flexible. Group by the exact set
$E$, of which there are boundedly many for fixed $b$. If $E+E$
contains a power then the outer pairs in that group cannot repeat.
Discard these groups using the lemma, at cost $O_b(|Y|)$. This
proves the reduction.

The two-contact exception is substantive. The new graph of
deficit **two** cannot be doubled with one bridge to obtain
minimum degree three. A second bridge would permit new cycles.
The proof leaves open the existence of the described residual
blocks with repeated exterior pairs.
