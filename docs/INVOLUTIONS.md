# A dyadic cycle from involutive triangle transports

**Theorem.** In a positive finite-sheet reversible cover of $K_4$, suppose
the three normalized non-star transports $p,q,r$ are involutions
(identity allowed). Then the original cover contains a simple cycle of
length $2^j$ for some $j\ge2$. Neither transitivity nor any relation on
$rqp$ is required.

This proof is mathematical. The
[Lean six-step theorem](../Erdos64/InvolutionCover.lean) has the extra
product hypothesis and gives the more specific list 4, 8, 16. The
argument below allows the power to grow. It uses the
[interpolation lemma and detour table](../research/boundary005/generalized_dihedral/README.md#interpolation-on-a-cycle-of-sheets),
whose proofs are included in this repository.

## A graph on sheets

Normalize along the star and mark the pairs $12,13,23$ by their respective
transports. Each transposition of a label gives an undirected edge between
its two sheets with that mark. Omit fixed points. Two labels agreeing on
a sheet give a simple C4 whenever both act there by transposition of the
same pair or both fix that sheet. Indeed use the two outer edges through
their common color, putting the given sheet at that color and the common
image at both remaining outer colors. The fourth vertex is color zero
on the image sheet. Reversal is legitimate by involutivity.

We can thus suppose the sheet graph simple with degrees two and three,
with distinct marks on incident edges. At a degree-two sheet the missing
label fixes that sheet. Adjacent degree-two sheets give a C8. If the
joining mark is $ij$, use the cross edges from color $i$ on each sheet
to color $j$ on the other. On each sheet connect $i$ and $j$ by a
three-edge path using its missing mark and the star, in the order
$i,k,0,j$ or $i,0,k,j$ with $k$ the remaining outer color. These two
paths are simple, on disjoint sheets, and the cross edges close them.

It remains to treat a finite simple sheet graph with minimum degree two,
maximum degree three and independent degree-two vertices. **From now on
we only use transpositions.** In fact, for arbitrary normalized labels
the theorem holds if the graph of their transpositions contains any
nonempty simple subgraph with these degree and independence properties.
Choose one witnessing mark per edge in that subgraph.

## A shortest even cycle

In a component with no even cycle, two cycles cannot have two common
vertices. An excursion of one cycle off the other would give three
internally disjoint paths between distinct endpoints, two of the same
parity. Nor can two cycles meet in just one vertex, by the degree bound.
Contract the resulting disjoint cycles. All other edges are bridges, so
the contraction is a tree. A leaf must represent a cycle since the
minimum degree is two. That cycle has at most one vertex with an edge
leaving it, hence two adjacent vertices of degree two. The same
contradiction applies if the component is a single cycle. Thus there is
a shortest even cycle, of length $k\ge4$.

Let $N$ be the smallest power of two at least $2k$. If $N\le3k$,
the interpolation lemma gives the required cycle. Otherwise
$$
 3k<N<4k,\qquad D=N-3k>0,\qquad D\le k-8.
$$
The last bound holds since $4k-N$ is positive and divisible by eight.
Here $k\ge10$, and $D$ is even.

At most one chord joins two vertices of the chosen cycle. Indeed each
chord joins positions of the same parity, since otherwise it shortens
the even cycle. Two chords have disjoint endpoints by the degree bound.
For noncrossing chords, replace the two disjoint even arcs that they
shortcut, giving a shorter even cycle. For crossing chords, the four arcs
have lengths of the same parity. Taking opposite arcs and the two chords
gives two even cycles of total length $k+4$, one shorter than $k$.
Also, an outside vertex has at most two neighbors on the cycle.
Among three neighbors two would have the same parity, yielding an even
cycle of length at most $k/2+2<k$.

At least $k/2$ cycle vertices have degree three by independence. After
discarding the at most two chord endpoints, there are at least
$k/2-2$ positions with a third edge to an outside sheet. Call these
positions available. From any $b$ available positions we can choose
at least $\lceil b/2\rceil$ with pairwise different outside sheets.

## Choosing the orientations and the exact length

Use the notation of the interpolation lemma. At position $i$ let $y_i$
and $x_i$ indicate arrival and departure at the color common to the
incoming and outgoing marks. Thus $y_i=1$ exactly when $x_{i-1}=a_i$,
for a prescribed bit $a_i$. Call a position mixed when $x_i\ne y_i$.
Each mixed position uses a two-edge star connector and allows a gain of
four at an available position by using its outside sheet. A position
with $x_i=y_i=0$ uses a two-edge connector and allows a gain of two
when available. A position with $x_i=y_i=1$ uses a direct join and
saves two edges.

At each step the mixed rule $x_i=1-y_i$ either preserves or flips
$x_{i-1}$. Requiring equality instead switches that choice. A cyclic
assignment exists precisely when the total number of flips is even.
Either value can then be prescribed at any one position, by propagating
around the cycle. In particular, we can make every position mixed, or
if parity prevents this, leave one specified position of type 00.

* For $k=4t$, $D$ is divisible by four. Use the preceding assignment
  with at most one position of type 00. The basic length is $3k$.
  At least $2t-3$ mixed positions are available, giving at least $t-1$
  distinct outside sheets. The required $D/4\le t-2$ gains of four fit.
* For $k=4t+2$, $D\equiv2\pmod4$ and $D\le4t-6$. Choose one
  available position of type 00. If parity requires it, designate one
  more position with equal bits. Propagate with all others mixed.
  If the second equal position is of type 11, the basic length is
  $3k-2$. Use no detour at the 00 position. At least $2t-3$ mixed
  positions remain available, giving at least $t-1$ distinct outside
  sheets, enough for $(D+2)/4$ gains of four.
  Otherwise the basic length is $3k$. Take the gain of two at the
  designated 00 position. Discard the at most two equal positions and
  at most one other position sharing the outside sheet just used.
  At least $2t-4$ mixed positions remain available, enough for
  $(D-2)/4\le t-2$ gains of four.

In each case the result has length exactly $N$. The detour table
verifies every local edge. Its connectors have no repeated vertex, and
fresh sheets are disjoint from one another and from all cycle sheets.
Thus the result is a simple cycle including the closing transition.
Applying the original star transports separately on each color preserves
simplicity and adjacency. This proves the theorem.

The limitation is substantive. A permutation on a long orbit need not
contain any transposition, so this argument does not handle arbitrary
reversible labels.
