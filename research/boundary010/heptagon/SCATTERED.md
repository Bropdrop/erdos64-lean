# Long cycles with links to many other cycles

This theorem concerns a family of disjoint cycles in a graph.
Their lengths may vary and may have either parity. The graph may
have triangles, chords, several links between two cycles, multiple
links from a single corner, and vertices outside the family.

## Statement

Let $h\ge 2^{20}$ be an integer and put
$$
 r=\lceil\log_2 h\rceil,\qquad J=12r,\qquad K=200J=2400r.
$$
Take a finite nonempty family of vertex-disjoint simple cycles,
called blocks, each of length in $[2h,4h]$. A corner is a vertex of
a block. A link is an edge between different blocks.

**Theorem.** Suppose that for every block $B$ and every set of at
most $2K$ other blocks, **fewer than $h/9$ corners of $B$ lack a
link to a block outside that set**. Then the graph contains a simple
cycle of length $2^k$ for some $k\ge 2$.

For instance, suppose every corner has a designated link, and
at any block at most $m$ of its corners designate links to any
one other block. It suffices that
$$
 h>43200mr.
$$
Indeed at most $2Km$ corners lose their designated neighbor when
$2K$ blocks become unavailable. A single corner with no link is
also allowed if $2Km+1<h/9$. The constants are chosen for a short
proof. The theorem is an ordinary mathematical argument.

The idea is to make many routes available at once. Along a path of
blocks, some turns increase the number of attainable sums and others
keep the ratio of longest to shortest length large. The rule leaves
enough choices at every step that maximality produces two well
separated ways back. One of the two suffixes or the cycle between
the two return links has the right parity.

## Local weights

On a simple quotient cycle choose one link on each step. In each
block of length $M$ let $d$ be the shorter distance around it between
the two link contacts. For $d>0$ either arc may be used, giving
weights $l=d+1$ and $u=M-d+1$ when counting one outgoing link.
Write $q=u-l=M-2d$ for the increment. For coincident contacts use
$l=u=1$ and $q=0$. In every case $0\le q\le 4h$.

Every length obtained by choosing one weight per block is realized
by a simple cycle. Traverse the chosen links and the chosen arcs
in order. A block with coincident contacts contributes just that
one corner, and distinct blocks have disjoint vertex sets. Thus
there is no repetition before the final return.

## A choice of increments with many alternatives

For a finite nonempty set $S$ of integers we can enlarge it to
$S\cup(S+a)$ by providing one more increment $a$. We work in
two scales.

* For an odd block the available increments include the odd numbers
  $a=q=1,3,\ldots,2h-1$. Use windows of $2h$ consecutive integers.
* For an even block use the scaled increments $a=q/2=1,\ldots,h-1$
  and windows of $h$ consecutive integers.

Each indicated increment can be realized at **two** outgoing corners
for any fixed incoming corner. In fact $d=(M-q)/2$ is an integer
strictly between zero and $M/2$.

Call a window dense if it contains more than four fifths of its
positions in $S$. We claim that unless some window is dense, at
least $h/18$ of the indicated increments give
$$
 |S\cup(S+a)|\ge (11/10)|S|.
$$
Write $C(a)=|S\cap(S+a)|$. In the odd case,
$$
 \sum_{a\text{ odd},\ 0<a<2h}(2h-a)C(a)
   =\sum_W e_W o_W
   \le\sum_W |S\cap W|^2/4
   \le (4/5)h^2 |S|,
$$
where $W$ runs over all windows of length $2h$, and $e_W,o_W$
count the even and odd elements of $S$ there. Each opposite-parity
pair at distance $a$ belongs to exactly $2h-a$ windows, and each
element belongs to $2h$ windows. The weights on the left sum to
$h^2$. In the even case the corresponding formula is
$$
 \sum_{a=1}^{h-1}(h-a) C(a)
  = \sum_W \binom{|S\cap W|}{2}
  \le \tfrac12 ((4/5)h-1)h |S|
  \le (4/5)\tfrac{h(h-1)}{2}|S|.
$$
The weights now sum to $h(h-1)/2$. In either case at least a ninth
of the total weight has $C(a)\le (9/10)|S|$. Dividing by the
largest weight, bounded respectively by $2h$ and $h-1$, proves
the claim.

Start from $S=\{0\}$. For $J$ steps in one scale choose any
increment satisfying this growth condition while no dense window
exists. Once a dense window exists, allow every indicated increment.
In either case the rule permits at least $h/9$ outgoing corners.
The final set contains a dense window. Otherwise the set has
size at least
$$
 (11/10)^{12r} > 3^r > 2^r(24r+1)\ge 2hJ+1,
$$
although it lies in $[0,2hJ]$. Here $(11/10)^{12}>3$ and
$(3/2)^r>24r+1$ follows by induction from $r=20$. Every element
of the set is an attainable subset sum of that group of $J$ increments.

## The path rule

Work with simple paths of distinct blocks, specifying each link.
Number the initial block zero and take the first link freely.
At every subsequent position apply the following rule, relative
to the incoming contact.

* At positions not divisible by three allow the two corners at
  each distance $1\le d\le\lfloor M/10\rfloor$.
* At positions divisible by three use the increment rule above.
  Keep separate subsequences for the even and odd blocks at these
  positions. Split each subsequence into successive groups of $J$
  turns, starting a fresh set $S=\{0\}$ at each group boundary.

The first type also offers at least $h/9$ distinct corners. The
rule depends only on the path so far. It is imposed on internal
turns, with the same rule used for a proposed extension at the end.

## A long interval of prescribed turns

Consider any simple quotient cycle with a consecutive run of
$R\ge K$ prescribed turns from such a path, and at most three
other turns. The run may be traversed in either direction since only
the distances matter. A final proposed extension is allowed to be
the last prescribed turn. Write $L$ and $U$ for the sums of all
lower and upper weights on this cycle.

**Range.** At a prescribed turn with $d\le M/10$ the contribution
$u-2l=M-3d-1$ is at least $1.4h-1$. At every turn, including a
coincidence, it is at least $-2h-1$. Every three consecutive
prescribed turns therefore contribute at least $0.8h-3\ge 3h/4$.
There are at least $66J$ disjoint triples and at most five leftover
turns including the unrestricted ones. Thus, with $E=16hJ+4h$,
$$
 U-2L\ge49hJ-5(2h+1)\ge 3E.
$$

**Filling the range.** The run contains at least $66J$ turns at
positions divisible by three. At least $33J$ are in the same
parity subsequence. They are consecutive in that subsequence,
so even after discarding partial groups at the two ends we may
choose eight complete groups of $J$ each.

Two dense windows of the same size $w$ give, by summing their
sets, an interval of length at least $6w/5-2$ measured as endpoint
difference. To see this, translate each window to $[0,w-1]$.
Each integer from $\lfloor 2w/5\rfloor$ through
$2w-2-\lfloor 2w/5\rfloor$ has more than $2w/5$ representations
as a sum of two window positions. Fewer than $2w/5$ are lost to
missing positions. Hence the full interval occurs.

Pairing the eight groups gives an interval of endpoint difference
at least $24w/5-8$ in the working scale. In original units this
is at least $8h$ in either case ($w=2h$ in the odd case, $w=h$
with scale factor two in the even case). The sumset therefore
contains a progression with step one or two of span at least $8h$.
The total of all original increments in these eight groups is at
most $16hJ$.

If the step is one, each remaining increment extends this interval
without a gap since it is at most $4h$. If the step is two and
there is an odd increment elsewhere, first add that increment.
The progression and its translate cover every integer between
the lower endpoint plus the odd increment and the old upper
endpoint. This interval still has endpoint difference at least
$4h$, so each remaining increment now extends it without a gap.
Finally, if every increment is even, each remaining increment
extends the progression of step two without a gap in its parity
class.

In all cases, after adding the base weight $L$, the attainable
lengths cover $[L+E,U-E]$, with just one possible restriction.
When every increment is even only integers of parity $L$ are
guaranteed. Indeed the losses at the two endpoints from using the
eight groups are at most their total $16hJ$, and making the step
one with an odd increment costs at most $4h$ more at each end.

Since $U-E\ge 2(L+E)$, the interval contains a power of two of
exponent at least two. Consequently **a failure forces all lifts
of this quotient cycle to be odd**. In particular each block in
the prescribed run must then have even length, as its contacts
are distinct and its increment is even.

## Two returns force the right parity

Take a longest path under the rule, with blocks
$B_0,\ldots,B_t$. There is at least one link to start. At $B_t$
the rule offers at least $h/9$ corners. These have links to more
than $2K$ different blocks, since otherwise taking all their
neighbors as the forbidden set would violate the hypothesis.
All these targets are earlier blocks by maximality.

There are at most $K-1$ indices $s$ with $0<t-s<K$. Thus there
are at least $K+2$ different target indices with $t-s\ge K$.
Choose two, $s<u$, with $u-s\ge K+1$, and fix one offered
return link to each. Each suffix closed by its link has at least
$K$ prescribed turns, including the last turn at $B_t$. If either
gives a dyadic cycle we are done. Otherwise both have only odd
lifts. All $B_{s+1},\ldots,B_t$ have even length by the longer
suffix.

Now take the simple quotient cycle along
$B_s,\ldots,B_u,B_t,B_s$. Its $u-s-1\ge K$ interior turns
between $B_s$ and $B_u$ are prescribed. It has just three other
turns. This cycle has an even lift. To see the parity, add modulo
two the lengths of the two odd suffix lifts. Their common path
links cancel, leaving exactly the links of the new cycle.
At $B_s$ use the same arc as in the longer suffix. At each
common interior block with the same two contacts, the arc lengths
have equal parity because the block is even. At $B_u$ and $B_t$
the two arcs from the suffixes share one contact. On an even
cycle the parity of any arc is the difference of the alternating
two-colors of its ends. The sum of the two parities therefore
gives the parity between the other two contacts, also if those
contacts coincide. Hence the new length is odd plus odd modulo
two. Applying the long-interval result gives a dyadic simple
cycle, proving the theorem.

## Short paths in place of links

**Corollary.** The same conclusion holds if the designated links
in the theorem are simple paths of lengths in
$[1,\lfloor h/1000\rfloor]$ between different blocks. Require that
their interiors avoid every block and are pairwise disjoint.
Apply the same corner hypothesis to the endpoints of the paths.

Indeed the block path rule and the choice of the two returns are
unchanged. The disjointness conditions ensure every lifted cycle
remains simple. If a quotient cycle uses paths of lengths $p_i$,
its lower and upper sums are both increased by
$D=\sum_i(p_i-1)$. None of the increments changes. In the long
interval argument $D\le (R+3)h/1000$. Keeping all
$\lfloor R/3\rfloor$ disjoint triples in the range estimate gives
$$
\begin{aligned}
 (U+D)-2(L+D)
 &\ge \tfrac34 h\lfloor R/3\rfloor-5(2h+1)-(R+3)h/1000\\
 &\ge (0.249R-12)h \\
 &\ge (49.8J-12)h \ge 3E,
\end{aligned}
$$
using $R\ge 200J$ and $J\ge 240$. Thus the interval still contains
a power of two. The parity argument counts the actual lengths of
the links. The common links of the two suffixes still cancel
modulo two, so that argument applies unchanged.

## Relation to the open problem

This uses a spread of links at the corners of the given cycles.
A graph of minimum degree three need not come with such a family.
There is no assertion that contracting the blocks preserves cycle
lengths. Every lift above uses explicit arcs of the original
cycles.

The [large-girth report](https://zenodo.org/records/24635956)
cited in [the continuation record](../../../docs/CONTINUATION.md)
may already subsume consequences with sufficiently large girth.
The argument here uses no girth assumption or result from that
report. For example triangles may be present even between blocks.
