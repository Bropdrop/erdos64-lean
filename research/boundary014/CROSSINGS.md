# Simultaneous choices from mutually crossing links

**Sharp chord theorem.** On a simple cycle of length $3M$,
$M$ a power of two at least eight, take $r$ chords with distinct
ends in the cyclic order
$$
                 x_1,\ldots,x_r,y_1,\ldots,y_r .
$$
Join $x_i$ to $y_i$. Suppose all directed distances along the cycle
from $x_i$ to $y_i$ are the same odd number. If
$$
                         r\ge M/2-1 ,
$$
there is a simple dyadic cycle. For every such $M$ there is an
example with $M/2-2$ chords and no dyadic cycle. No degree bound is
assumed here. The examples have vertices of degree two.

The endpoints alternate on every pair of chords. Thus the shorter
arcs of **no two** chords are edge-disjoint. The proof uses many
links simultaneously by a different choice of arcs.

## Exact lengths for arbitrary spans

Let the base cycle have length $n$. In the same order of ends,
take mutually vertex-disjoint simple links of a common length
$L\ge1$ from $x_i$ to $y_i$, meeting the cycle only at their
ends and using no cycle edge. Write $s_i$ for the directed distance
from $x_i$ to $y_i$. For every choice of an odd number $q$ of
links, relabel those in order $1,\ldots,q$ temporarily. The two
lengths
$$
  qL+s_1-s_2+s_3-\cdots+s_q,\qquad
  qL+n-(s_1-s_2+s_3-\cdots+s_q)                                \tag{1}
$$
both occur as simple cycles.

To see this, list the selected contacts in their cyclic order.
Use all the selected links and every other gap between successive
selected contacts. There are two choices. Each gap is the entire
corresponding arc, possibly passing through unused contacts. Each
contact belongs to exactly one selected gap and one link. After
contracting the selected links **just to check connectivity**,
each consecutive pair of link indices in circular order is joined
by one selected gap. Indeed there were two gaps for that pair of
successive indices, $q$ positions apart, and $q$ is odd. This
gives a single circuit. For $q=1$ it is simply a link and one
of its two arcs. The paths have disjoint interiors and the only
coincidences are their junctions, proving simplicity. For the
choice beginning with the first gap, adding the coordinate
differences of its arcs gives the alternating sum in (1). The
other gaps have complementary length.

For completeness, when $q$ is even the alternating choices give
$q/2$ separate circuits, each using two links. Indeed both copies
of a gap between consecutive link indices have the same parity,
so the chosen gaps double a matching on the link indices. For
two links $i<j$, letting $a$ and $b$ be the directed differences
between their respective $x$ and $y$ contacts, their cycles have
lengths
$$
                         2L+a+b,\qquad 2L+n-a-b.                \tag{2}
$$
These rules exhaust all simple cycles in the union of the links
and the base. Any cycle other than the base must traverse whole
links, since the interiors have degree two in the union. At each
selected contact it must use one of the adjacent gaps, and at
each unused contact on the cycle it must continue along the base.
So alternating gap selection is compulsory.

## A subset sum without disjoint shortcut arcs

Keep link 1. Choose any list of disjoint consecutive pairs
$(i_j,i_j+1)$ among the subsequent links in order. For each
subset $J$ of those pairs use both links of each chosen pair.
No span hypothesis is needed. From (1) the following lengths
are attainable independently for every $J$:
$$
 \begin{split}
 L+s_1+\sum_{j\in J}(2L+s_{i_j+1}-s_{i_j}),\\
 L+n-s_1+\sum_{j\in J}(2L-s_{i_j+1}+s_{i_j}).
 \end{split}                                                    \tag{3}
$$
Intervening unchosen links can just be discarded.

For example, in either row let the baseline be $a=mD$ for $D$
a power of two. Take all strictly negative increments in that
row and give each weight the largest power of two dividing it.
If their total weight reaches $D$, the
[weighted subset lemma](../boundary012/ARITHMETIC.md) gives a
nonempty selection with sum divisible by $D$. The new length is
positive by (1), hence equals $m'D$ for $0<m'<m$. At $m=3$
this forces a dyadic cycle. This applies even when none of the
original links could be selected together using disjoint shorter
arcs.

If instead all spans agree, (3) gives both arithmetic progressions
starting at $L+s_1$ and $L+n-s_1$ with step $2L$ through index
$t=\lfloor(r-1)/2\rfloor$. In particular, for either baseline $a$
and any power of two $P\ge4$, it suffices that
$0\le P-a\le 2Lt$ and $2L\mid P-a$.

## Proof of the sharp threshold

Take $L=1$ and write $s$ for the common odd span. The differences
between successive $x$ contacts equal those between the corresponding
$y$ contacts. A difference one gives a four-cycle by (2). Otherwise
the $x$ contacts occupy an interval of at least $2(r-1)$ edges,
and so do the $y$ contacts. The two gaps between these intervals
are positive. In particular both $s$ and $3M-s$ are at least
$2r-1$.

Put $a\le b$ for the two even baselines $1+s$ and $1+3M-s$ in
increasing order. Assume $r\ge M/2-1$. Then
$$
 a\ge M-2,\qquad b\ge 3M/2+1,\qquad
 2t\ge M/2-2 .
$$
If $a\le M$, the first progression reaches $M$. Otherwise
$a\ge M+2$, hence $b=3M+2-a\le2M$. Since $b$ is even and
$3M/2$ is even, $b\ge3M/2+2$. The other progression reaches
$2M$. This proves the theorem.

For sharpness use coordinates modulo $3M$ and put
$$
 r=M/2-2,\qquad x_i=2(i-1),\qquad y_i=x_i+3M/2-1 .
$$
The specified order is immediate. Add only the indicated chords.
In (1) the two progressions start at $3M/2$ and $3M/2+2$
and increase by at most $2t=M/2-4$. Thus both remain strictly
between $M$ and $2M$. In (2) we have $a=b$ even, so both lengths
are two modulo four. The base has length $3M$. By exhaustion
there is no simple dyadic cycle.

Odd span matters. For example keep $n=3M$ and take the even span
$3M/2$, with starts $0,2,\ldots,3M/2-2$. This gives $3M/4$
pairwise crossing chords. Now every length in (1) is odd, and
both lengths in (2) are still two modulo four. This larger family
is also dyadic-free and also has degree-two vertices.
