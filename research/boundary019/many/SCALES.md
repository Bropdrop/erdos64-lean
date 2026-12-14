# Simultaneous turns at every larger scale

Use the [triangle contraction](README.md). Write $G$ for the original
graph, $Q$ for the contraction, $T$ for contracted triangle positions and
$U$ for all other vertices. Assume $G$ has no simple dyadic cycle.
Every cycle of length $g$ in $Q[T]$ satisfies
$$
                     D<g<4D/3
$$
for some power of two $D\ge4$. Indeed $[2g,3g]$ misses the powers
of two, so the largest power below $2g$ is $2D$, and $3g<4D$.
The [pentagon](README.md) and [nine and ten](LONGER.md) arguments
treat $D=4,8$ separately.

## A projection theorem

Fix **any** power $D\ge16$. Choose any vertex-disjoint cycles in
$Q[T]$ with lengths in this range. Call them blocks. Take simple
paths in $Q$ between distinct blocks, one at most per block pair,
with pairwise disjoint interiors missing all blocks. Count two units
per internal $T$ and one per internal $U$. Suppose that

* each link has internal cost at most $D/2$,
* on each block of length $g$, every two link contacts have circular
  distance at most $w(g)=\lfloor(g-D/3)/2\rfloor$.

Then the graph on blocks with these links has no simple dyadic cycle.
If $G$ has minimum order among nonempty dyadic-free graphs of total
degree deficit at most one, **every nonempty subgraph** of this
projection has deficit at least two, so it is 2-degenerate.

For example, at $D=16$ one may mix lengths 17 through 21, use
links of up to five edges freely within the stated disjointness and
contact conditions, and allow arbitrarily high degrees at $U$.
The links and contacts are chosen once for the whole projection.

### Proof

Suppose a simple cycle visits $m$ blocks, with $m$ dyadic. Put
$b$ equal to the total internal cost of its links. At a block the
two actual contacts are distinct by the degree bound three at $T$.
Use the short arc of distance $d$ or the other arc. The number
of visited triangle positions there is $d+1$ or $g-d+1$. Thus
the possible totals $K$ over the blocks are
$$
       S+\sum_{i\in J} I_i,\quad S=\sum_i(d_i+1),\quad
       I_i=g_i-2d_i,\quad J\subseteq\{1,\ldots,m\}.
$$
For any such $K$ the original cycle can have every integer length
from $2K+b$ to $3K+b$. Use two vertices at each internal link
triangle, and independently two or three at each visited block
triangle. All joining edges use distinct corners at each triangle.
The ring visits each block once and the link interiors are disjoint,
so these are simple cycles, including at nontriangle positions.

Set $W=2Dm-b$. It suffices to attain $K\in[W/3,W/2]$, since
$2Dm$ is dyadic. We have
$$
  3Dm/2\le W\le 2Dm,\qquad D/3\le I_i<4D/3.
$$
The all-short sum is at most $m(D/2+1)\le W/2$ and the
all-long sum is at least $m(2D/3+1)\ge W/3$. For $m\ge8$,
changing one arc at a time cannot jump over the target interval,
since its width is $W/6\ge2D$.

For $m=4$ let $L_k,H_k$ be the smallest and largest totals using
exactly $k$ long arcs. Within each such level one can increase
from $L_k$ to $H_k$ by exchanging one selected increment for
a larger or equal unselected one at each step. Each step has
size at most $D\le W/6$. Take the first $k$ with $H_k\ge W/3$.
We claim $L_k\le W/2$.

* For $k\le2$, average over all choices of two long arcs. Each
  turn is long half the time. Thus
  $L_k\le L_2\le\sum_i(g_i+2)/2<8D/3+4\le3D\le W/2$.
* For $k\ge3$, the average of the $k$ smallest increments is
  at most the average of the $k-1$ largest. Since $S\ge0$,
  $L_k\le kH_{k-1}/(k-1)<(3/2)(W/3)=W/2$.

The exchanges at that level therefore hit the desired interval.
This completes the cycle argument. The projection has fewer
vertices than $G$ whenever there is at least one block, giving
the deficit claim by order minimality.

## How many links can survive?

Now assume this minimum order hypothesis. On $p\ge2$ blocks take
**all** the links in any family satisfying the interior and cost
conditions above, dropping the contact restriction. If there is at
most one per block pair then there are at most $9(2p-3)$ links.

Indeed independently retain a uniformly rotated interval of
$w(g)+1$ consecutive positions at each block. Keep links whose
two ends survive. Each position survives with probability
$(w(g)+1)/g>1/3$ since $g>D$. Each link thus survives with
probability greater than $1/9$. Every outcome has at most
$2p-3$ edges by the projection theorem and degree peeling.
Taking expectations proves the bound.

Here are two versions allowing multiple links per pair.

1. If $Q[T]$ has girth greater than $D$, **all direct edges**
   between these blocks together satisfy the same bound. Indeed
   $w(g)<D/2$, so two retained parallel links would give a
   cycle of length at most $2(D/2-1)+2=D$ using the arcs inside
   the intervals. Also no block has a chord, since that gives a
   cycle of length at most $g/2+1<D$. If $N$ is the sum of the
   block lengths, at least $N-1-18(2p-3)$ edges go from these
   blocks to the rest of $Q$. Each position has one possible
   outward edge, with at most one deficit overall. In particular
   at $D\ge64$ this lower bound is positive and linear in $N$.
2. Without a girth hypothesis, take the blocks of this scale from
   a maximum packing of cycles in $Q[T]$ with minimum total length
   among ties. For links lying in $Q[T]$ and internally avoiding
   the **entire** packing, at most $36(2p-3)$ links are possible.
   The proof below bounds retained multiplicity by four, so
   thinning to one per pair loses a factor at most four. For
   direct edges the [three-link bound](../../boundary014/orders/README.md)
   applies before the random selection since $Q[T]$ has no
   4- or 8-cycle. This improves the direct bound to $27(2p-3)$.

### Why five retained links suffice for a switch

Consider two retained links between the same two blocks, of edge
lengths $l_1,l_2\le D/4+1$ in $Q[T]$. Write $s=d_1+d_2+l_1+l_2$
for the cycle length using the short arcs and $x,y$ for the
increments $g_i-2d_i\ge D/3$. Both mixed choices $s+x,s+y$
are cycle lengths in $Q[T]$. Their average is
$$
             (g_1+g_2)/2+l_1+l_2<4D/3+D/2+2<2D.
$$
If $s+x\ge2D$, then $s>2D/3$ since $x<4D/3$. The allowed
ranges at the beginning force $s>D$, whence $s+y>4D/3$ and
thus $s+y>2D$, contradicting the average. By symmetry both
mixed lengths are below $2D$, and therefore below $4D/3$.
In particular $l_1+l_2<D/3$.

Suppose five links survive. Order their ends $1,2,3,4,5$ in the
retained interval of the first block. On the second block two
of $3,4,5$ lie on the same open arc between 1 and 2. Pair those
two, and pair 1 with 2. On the first block both connecting arcs
can be chosen disjoint inside its interval. On the second choose
the arc between 1 and 2 avoiding the other pair and connect that
pair inside the opposite open arc. These choices yield two
disjoint cycles. On the first block they leave at least
$g_1-w(g_1)-1>2D/3-1$ vertices unused. The four link interiors
together add fewer than $2D/3-4$ vertices by the pair estimate.
This strictly improves the packing tie-break.

### Two limits of the argument

Four links need not give this switch. Take two 257-cycles with four
consecutive positions in orders 1234 and 1324, joining like labels
by disjoint paths of 17 edges. Treat every vertex as a $T$ position
and expand each into a triangle with separate corners for incident
edges. This meets the $D=256$ cost and window bounds. A cycle
in the contraction uses zero, two or four links. With zero its
length is 257, with two it belongs to $[36,40]$, $[289,293]$ or
$[542,546]$. With four, the arcs on either block sum to 2 or 255,
so the length is 72, 325 or 578. Every indicated length $g$
has $[2g,3g]$ missing the powers of two. Any original cycle other
than a triangle projects to a simple cycle since entering a triangle
twice needs four external edges. A disjoint pair other than the
starting pair must use all four links and the same matching on
both sides. The only common matching into consecutive pairs is
14 and 23, using the wrap on both sides, with total length 578.
No triple is possible. Thus the starting pair really is optimal.
The many degree-two vertices prevent an inference about a minimum.

The hypothesis on the contacts has real content. In a ring of
four blocks of length 33 with contacts at distance
16 and direct links, $K$ ranges from 68 to 72. Thus even the full
range $[136,216]$ misses every power of two. This is a failure of
the ring test, without any assertion that the ring extends to a
minimum. The projection argument has no upper scale cutoff. It
still requires blocks built from triangles and gives no general
lower bound on links joining blocks of a common scale.

As a separate arithmetic check, [scales.py](scales.py) forms the
sumsets of the actual four turn menus at $D=16,32$, with repetitions
and all allowed contacts. It tests the entire integer interval of
possible $W$. The inequalities above establish the unbounded result.
