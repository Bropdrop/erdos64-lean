# Forcing simultaneous turns by minimality

In a graph of minimum degree at least three the extra incidences
at a cycle need not be chords. When they give disjoint paths, even
disjointness of **all** the paths need not make their shorter arcs
compatible. We change the choice of base cycles first, then impose
the ordering condition at every block *before* looking for a ring.

## Theorem

Suppose there is a [one-deficit minimum](../../docs/TERMINAL_SELECTION.md)
$B$ of order $n$. Thus $B$ is nonempty and dyadic-free, with
$\sum_v(3-\deg_B v)_+\le1$, and has least order with these properties.
An ordinary counterexample would imply existence of such a minimum.

Choose the maximum possible number $b$ of vertex-disjoint cycles,
breaking ties by **minimizing** the total number of their vertices.
Call them blocks. Take integers $R\ge2$, $q\ge1$, and put
$$
          c=\max(5,2(R-1)),\qquad D=16(R+1)^2 q^2 .
$$
For **any** family of $f$ vertex-disjoint links of common length
$L$ as in [packet 013](../boundary013/README.md), if
$$
                        f>(cL+2D)b,                              \tag{1}
$$
there is a ring on $k=2^j\ge4$ distinct blocks joined by $k$ of
these links, one per consecutive pair, closing at the first block.
At block $i$ of length $M_i$ the shorter arc has length $d_i$ with
$$
       M_i>cL,\qquad 1\le d_i\le M_i/(2R+2),\qquad q\mid d_i .
$$
**All** $2^k$ choices of arcs give simple cycles in $B$. In particular
the following lengths are attained, possibly with repetitions:
$$
    A+\sum_{i\in I}\Delta_i,\qquad
    A=kL+\sum_i d_i,\qquad \Delta_i=M_i-2d_i,\qquad I\subseteq[k].
                                                                    \tag{2}
$$
Their maximum $U$ exceeds $RA$. Thus the range straddles a power
of two, even for $R=2$. The theorem supplies compatible paths,
a power-of-two number of links and a wide range. It does not claim
that the subset sums have no holes.

**Without a given link family**, put
$$
                 C=170(169c+674D).
$$
Either $n<Cb$ or such a ring exists with some common $1\le L\le337$.
In the first case more than $n/(2C)$ vertex-disjoint cycles have
length at most $2C$. In particular failure to find **any** such
ring forces a linear packing of bounded-length cycles. There is no
upper bound on degrees, no girth condition and no initial partition.

## Enforcing the ordering locally

Discard links meeting a block of length at most $cL$. This loses
at most $cLb$ links since all ends are distinct. The
[four- and five-link exchanges](orders/README.md) show that no
retained link is internal and at most four join any fixed pair of
blocks. Indeed an internal link would imply $M_i\le2L$, and five
parallel links would imply $M_i+M_j\le10L$. Keep just one per
pair. Thus we have a simple graph on the blocks with at least
$(f-cLb)/4$ edges.

On each retained block independently, choose a uniformly random
starting vertex in a fixed direction. Take offsets
$0,\ldots,\lfloor M_i/(2R+2)\rfloor$ from it. Independently
choose a uniform residue modulo $q$ and retain only offsets of
that residue. The probability of keeping a given contact is
$$
              \frac{1+\lfloor M_i/(2R+2)\rfloor}{qM_i}
                   >\frac1{2(R+1)q}.
$$
This holds even if the interval crosses the chosen origin of the
block. Retain an edge only if both contacts survive. The two
choices are independent since its blocks are different. By summing
expectations there is a choice giving a simple graph $Q$ with
$$
             |E(Q)|\ \ge\ (f-cLb)/D .                           \tag{3}
$$
The proof requires no independence between edges. Every turn in
$Q$ already obeys the short-distance and congruence conditions,
including the turn where a path closes. Distinct contacts have
different offsets. The interval is shorter than a semicircle,
so the distance is the absolute offset difference.

## What failure contradicts

If (1) holds then $|E(Q)|>2b$. Peeling vertices of degree at most
two leaves a nonempty subgraph of minimum degree at least three.
Its order is at most $b\le n/3<n$. By **order minimality** it
has a simple dyadic cycle. Failure to find a ring with the stated
contacts would therefore produce a smaller dyadic-free graph with
minimum degree at least three.

Now expand that cycle in $B$. Different turns lie on disjoint
blocks. All the links are vertex-disjoint and have interiors outside
the blocks. Either arc connects just the two selected contacts of
the block, and each junction is used once. Hence the traversal gives
a simple cycle for every subset in (2). Directly,
$$
 U-RA=\sum_i\big(M_i-(R+1)d_i-(R-1)L\big)>0 .
$$
This separates the use of minimality in $Q$ from the computation
of actual lengths in $B$. Forcing $k$ itself to be dyadic cannot
justify multiplying it by an arbitrary turn length.

In fact we can remove the edges of each dyadic cycle of $Q$ found
in this way and repeat until at most $2b$ edges remain. This covers
at least $(f-cLb)/D-2b$ different links by such rings. The rings
may reuse blocks. Independence of choices is asserted within each
ring. A different option forces *many* simultaneous choices on
one ring. For any integer $t\ge2$, if $f>(cL+tD)b$, peeling
vertices of degree at most $t$ gives minimum degree at least
$t+1$. The last vertex of a longest path has all its neighbors
on the path. Closing at the earliest one gives a ring with at
least $t+2$ turns, without a guarantee on the odd part of its
number of turns. The same range and simplicity conclusions hold.

## Counting all lengths at once

Take a maximum family of $\nu$ vertex-disjoint links of all lengths.
By [packet 013](../boundary013/README.md), $170\nu\ge n+20$.
The lengths sum to at most $n-\nu\le169\nu-20$ since endpoints
also consume vertices. Thus the sum of $(338-L)_+$ over the family
is at least $169\nu+20>169n/170$.

Suppose no ring as above exists for any $1\le L\le337$.
For each length, the number of links remaining after the
small-block discard must be at most $2Db$, by the proof of (3)
applied to the remaining links. Their combined weighted count
is at most $2Db\cdot337\cdot169$.
Charge each discarded link to one endpoint in a block of length
$M\le cL$. This block receives at most $M$ charges, each of
weight at most $338-M/c$. Hence its total charge is at most
$M(338-M/c)\le169^2c$. Summing gives
$$
        169n/170 < (2D\cdot337\cdot169+169^2c)b ,
$$
so $n<Cb$. Fewer than $n/(2C)$ blocks can have length above
$2C$ by counting their vertices. This proves the alternative.

## A stronger threshold for direct links

With $f$ vertex-disjoint **edges** outside $F$ joining block
vertices there is a simpler sufficient condition,
$$
                            f>54b .
$$
One then gets a dyadic number of turns and $U\ge2A$. There are
no internal edges of this kind, and at most three links per pair,
by the [direct four-link test](orders/README.md). Keep one per pair.
On each block take all offsets from zero through
$\lfloor(M_i-1)/3\rfloor$ from a uniform starting point. The chance
per end is at least $1/3$. Some projection has at least $f/27>2b$
edges. As above it has a dyadic cycle. At every actual turn
$M_i-3d_i-1\ge0$, proving the ratio. A block with just one offset
cannot be used twice at distinct contacts and has projected degree
at most one.

For example, if the chosen packing is spanning in a subcubic
minimum, there are at least $(n-1)/2$ such edges. Thus $n>108b+1$
suffices. A spanning packing here must be the one chosen with the
stated two optimizations. Merely having a spanning cycle factor
does not give that hypothesis.

## Exact arithmetic tests on the forced ring

Take $R=2$ or larger. Let $P$ be the least power of two at least
$A$. Then $A\le P<2A<U$. The following provide explicit obstructions
in the minimum.

* For any power of two $h$ dividing $A$, discard those $\Delta_i$
  not divisible by $h$. Sort the remaining $\Delta_i/h$. Starting
  with $s=0$, add the next entry if it is at most $s+1$, otherwise
  stop. Necessarily $hs<P-A$. Indeed each addition preserves
  attainment of every integer from zero to $s$ after scaling.
  Reaching $(P-A)/h$ closes the proof in $B$. The phase choice
  enables a prescribed $h$ whenever $h\mid q$ and $h\mid kL$.
* Write $A=mM$ with $m$ odd and $M$ a power of two. For every
  set $J$ of turns with $\sum_{i\in J}\Delta_i<(m+4)M$,
  if $m$ is the least odd part in $B$ and $A$ is the largest
  length of that odd part, then
  $$
         \sum_{i\in J:\ 2M\nmid\Delta_i}2^{v_2(\Delta_i)}
                     \le 2M-2 .
  $$
  Otherwise the [half-residue theorem](../../DescentChallenge.lean)
  gives an increment congruent to $M$ modulo $2M$. The resulting
  length is divisible by $2M$ and below $(2m+4)M$. Below $2mM$
  it has smaller odd part, at $2mM$ it violates maximal length,
  and $2(m+1)M$ also has smaller odd part. This second test needs
  the indicated extremality, which (1) alone does not provide.

The next section exhibits the remaining arithmetic obstruction.

## A control even with a unique maximum packing

For arbitrarily large $d$ there are examples with a unique maximum
cycle packing, many disjoint equal-length links and an arbitrarily
long ring with a power-of-two number of compatible turns and
$U/A$ arbitrarily large, yet no dyadic cycle. The examples have
degree-two vertices. They show why the missing third incidences
must enter again even after the ordering problem has been addressed.

Fix $d\ge5$. Start with a cycle on $k$ vertices for a sufficiently
large power of two $k$. Add edges between vertices of degree below
$d$ whose current distance is at least $d-1$, until impossible.
The simple graph $J$ keeps girth at least $d$ and maximum degree
at most $d$. All vertices of degree below $d$, if any, are within
distance $d-2$ of one of them. A ball of this radius has at most
$1+d\sum_{j=0}^{d-3}(d-1)^j$ vertices by counting paths. Choose
$k$ larger than twice this number. Then $|E(J)|\ge kd/4$.

Replace each vertex by a $d$-cycle, assigning its incidences to
distinct vertices, with its two original cycle incidences adjacent.
For each edge join its assigned ends. Now replace **every** edge
by a path of three edges with separate fresh interiors. The blocks
have length $3d$, and the $|E(J)|$ links of length three are
mutually vertex-disjoint.

A simple cycle using a link projects to a nonempty closed trail
in $J$, since it cannot repeat a link. It therefore uses at least
$d$ links. Their distinct contacts consume at least $2d$ original
block vertices. A block itself uses $d$ such vertices. Only $kd$
are available, so the $k$ blocks are the unique maximum packing.
The original ring has $k$ independent turns with $A=6k$ and
$U=3dk$. Its increments are all $3(d-2)$. Every simple cycle in
the entire graph has length divisible by three because each
subdivided edge encountered must be traversed in full. Thus even
the wide range straddling many powers can miss all of them.
For fixed $R$ and $q=1$ the example meets the numerical link
threshold (1) once $d$ is large enough. It lacks the deficit
hypothesis and is not a counterexample to Erdős 64.
