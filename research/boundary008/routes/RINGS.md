# Reordering bridges and testing terminal spectra at several offsets

This is a written obstruction for case R of the
[one-exception minimum](../../../docs/TERMINAL_SELECTION.md). Write
$N=|V(K)|$. Every nonempty simple graph of order at most $N$ and
deficit at most one has a dyadic simple cycle. The two degree-two
vertices $x,y$ of $K$ are the neighbors of the deleted root $r$.
Every other vertex of $K$ has degree at least three. Paths and cycles
below are simple, and a dyadic length means $2^k$ for $k\ge2$.

## A sufficient criterion for constructing a counterexample

Let $F$ be **any** connected finite dyadic-free simple graph with two
distinct degree-two vertices and all other degrees at least three. Write
$S(F)$ for the set of lengths of paths joining the two terminals, and
$d=\min S(F)$, $D=\max S(F)$. If
$$
 D\le 2d,
$$
then at most $4d+2$ copies of $F$ suffice to construct an ordinary
counterexample. The result is cubic if all nonterminals were cubic.

Indeed put $u=d+1$ and take $P$ the smallest power of two strictly
greater than $u(2u-1)$. As $u\ge2$, the odd factor $2u-1$ is greater
than one. Thus $P<2u(2u-1)$. For $k=\lfloor P/u\rfloor+1$ we have
$3\le k\le 4u-2$ and
$$
  P<ku\le k(D+1)\le(P/u+1)(2u-1)
     =2P-P/u+2u-1<2P.
$$
Use $k$ disjoint copies, connecting the second terminal of each by a
single edge to the first terminal of the next, cyclically. This is a
simple graph with minimum degree at least three. Every cycle crossing
a copy boundary must use both links of that copy by parity, so it
visits every copy in one terminal path each. Its length therefore lies
strictly between $P$ and $2P$. All other cycles lie in one copy.
No graph satisfying the criterion is exhibited here.

In the setting of the minimum, **every** such $F$ must consequently
satisfy
$$
 (4d+2)|V(F)|\le N\qquad\Longrightarrow\qquad D\ge2d+1.
$$
See [the endpoint tests and joining barrier](JOINS.md) for the case
$D=2d+1$. The displayed bound has no requirement that $F$ be a subgraph of $K$. One may take
any graph having the specified degrees and avoiding all dyadic cycles.

## The exact bridge decomposition in R

Delete any collection of $q-1\ge1$ bridges of $K$. This leaves
$q$ connected components $F_i$. Their sum of deficits is at most
$2+2(q-1)=2q$. Each component has deficit at least two by minimality,
hence exactly two. It cannot have a leaf. Deleting a leaf would
strictly decrease deficit in a nonempty smaller graph. A singleton
has deficit three, so each component has two distinct terminals
and all other degrees at least three.

Each deleted incidence must have raised deficit by one. Thus the
deleted edges had cubic endpoints, with no endpoint shared and none
at $x,y$, since otherwise an endpoint would be a leaf or isolated
in its component. The tree of components has maximum degree two
since there are only two terminals in each. It is a path with $x$
and $y$ in its opposite end components.

Write $S_i=S(F_i)$, $d_i=\min S_i$, $D_i=\max S_i$. For any
index set $I$ write $T_I=\sum_{i\in I} S_i$ for the set of all
sums, choosing one term independently from each set. A terminal
path of $K$ has exact length in $T_{[q]}+q-1$, and every such
sum occurs. This follows by concatenating through the bridges
of the path of components. The components are disjoint, so there
is no repeated vertex. In particular
$$
 (T_{[q]}+q+1)\cap\{2^k:k\ge2\}=\varnothing                 \tag{1}
$$
by closing through $r$. The same missing offset holds after any
permutation of the pieces and either orientation of each one.

## Forced offsets on every subset

For $I$ of size $s\ge2$, each of the following sets must contain a
dyadic length.
$$
 T_I+j,\qquad
 \begin{cases}
 0\le j\le s+1,& I\ne [q],\\
 0\le j\le s,& I=[q].
 \end{cases}                                                  \tag{2}
$$

Order these pieces cyclically, using both terminals of each, one at
each junction. For $j\le s$, join $j$ junctions with an edge, and
at each other junction identify the corresponding terminals.
For $j=s+1$, use joining edges everywhere but subdivide one joining
edge once. The order in all cases is
$\sum_{i\in I}|V(F_i)|+j-s\le N$. Each identified junction has
degree four and each linked terminal has degree three before any
simplification. With two pieces and both junctions identified there
can be a duplicate edge when both terminal pairs were adjacent.
Removing the duplicate still leaves both junctions at degree three.
There are no other duplicates or loops. Only the possible subdivision
vertex has degree two.

A forced dyadic cycle cannot be internal to a piece. It must pass
once around the ring using one terminal path in each piece. For
clarity, at an identification a transition between pieces is possible
only at that common vertex. If the cycle enters a piece and also uses
edges outside it, the two distinct junctions must both be used, since
the cycle cannot repeat a vertex. This propagates around the ring and
proves the claim. In the duplicate-edge case assign a traversed shared
edge to either piece. A cycle using it and a path in the other piece
would already exist entirely in the latter. Thus no dyadic cycle is
lost to this ambiguity.

For a single piece the same rule holds with $j=0,1,2$, except that
$j=1$ may give length two if its terminals are adjacent. For $j=2$
add a length-two closing path through a new vertex. For $j=1$ add the
edge if absent. For $j=0$ identify the terminals and simplify. A
nonadjacent pair has at most one common neighbor by C4 exclusion,
so the merged degree is at least three and at most one other vertex
loses a degree. An adjacent pair without common neighbor merges to a
degree-two vertex. An adjacent pair **with** a common neighbor cannot
occur. Deleting the two terminals damages only that neighbor, leaving
deficit at most two concentrated in one vertex. If its degree is one,
peel it as well to get deficit at most one. The remainder is nonempty
since a triangle alone would have three terminals. The resulting
contradiction proves the exclusion. With the identification justified,
a dyadic cycle opens to a terminal path of the same length, since
otherwise it already existed inside the piece.

This yields joint restrictions across complementary subsets. For any
proper nonempty $I$, let $J$ be its complement. No power can be present
in **both** $T_I+|I|$ and $T_J+|J|+1$, by (1) and addition. Yet each
side has to supply a power by (2), with the single-edge exception above.
Also, when $2\le |I|=2^a-2$ with $a\ge2$ and $I$ is proper,
$T_I$ realizes **every residue modulo $2^a$**. Indeed the $2^a$ shifts
in (2) give powers of size at least $|I|$, hence divisible by $2^a$
(the smallest allowed power is four).

## If the full spectrum is an interval

Suppose $T_{[q]}$ fills the integer interval $[A,B]$ with
$A=\sum d_i$, $B=\sum D_i$. This would hold, for example, if each
individual spectrum were an interval. Then
$$
 P=A+q \text{ is dyadic},\qquad q\le B-A\le P-2 .
$$
Indeed (2) with $j=q$ gives a power in $[A+q,B+q]$, which must be
its first element by (1). Avoiding $2P$ then gives the upper bound
on width. Since $A\ge q$, we have $A\ge P/2$. Equality would require
every $d_i=1$. Each piece has $D_i\ge4$ by $j=0$ above, contradicting
$B-A\le P-2=2q-2$. Hence $A>P/2$, and (2) with $j=0$ forces $B\ge P$,
proving the lower bound.

If every piece satisfied $D_i\ge2d_i+1$, the width would be at least
$A+q=P$, impossible. Thus **some piece** has $D_i\le2d_i$ and
consequently $(4d_i+2)|V(F_i)|>N$ by the ring construction. In
particular if all pieces have order at most $m$, an interval spectrum
requires $N<(4m-2)m$. This rules out arbitrarily long chains of
bounded pieces with a full interval spectrum. The [large-block argument](BLOCKS.md) removes the interval assumption
at the cost of a weaker numerical bound, and also treats cut vertices
in the absence of bridges.
