# Simultaneous contact bounds with no degree ceiling

Let $J$ be a finite simple 3-vertex-connected graph. Use either setting.

* $G=J$ or $J-e$ and $P$ is a longest even cycle of $G$.
* $G=J-xy$ and $P$ is a longest simple $x$–$y$ path in $G$.

Assume that $G$ has no simple cycle of length $2^j$ for $j\ge2$.
Fix an integer $a\ge5$. A bridge is a chord or a component off
$P$ with its edges to $P$. Call it short if its contacts lie on
a segment of at most $a$ edges of $P$, using arcs on a cycle.
Otherwise it is long.

Choose **any** $t\ge1$ pairwise disjoint nonempty connected
sets outside $P$, called the reserved sets. In particular one
can choose $t$ long components. A short bridge is available
if it avoids all the reserved sets. Take any interval $I$ of
$N$ consecutive positions in the linear order on $P$, opening
a cycle at any edge. We may take the full order. Write

* $R$ for the positions in $I$ with a neighbor in some reserved set,
* $F$ for the positions in $I$ without an available short bridge,
* $W$ for the positions in $F\setminus R$ having **another**
  position of $F$ at linear distance one or two in $I$.

**Theorem.** For absolute $C,c>0$,
$$
       |R|\le Ca\big(|W|+a+t^{3/2}\big)
                   +Ca^2t N^{1-c/\log a}.                    \tag{1}
$$
There is no bound on vertex degrees or the number of other
bridges. The terminal case needs no exterior return. We can
always use $F\setminus R$ instead of $W$, but a position in $F\setminus R$
with no other member of $F$ within two steps is not charged. In the cycle case the order can be
opened afresh for each application.

At fixed $a$, if $|R|\ge\epsilon N$ and $t\le N^{c'/\log a}$
for sufficiently small absolute $c'>0$, then for all sufficiently
large $N$ the graph must have $\Omega_{a,\epsilon}(N)$ positions in
$W$. In particular violating this conclusion **forces a simple
dyadic cycle**. Without the eight-interval improvement below,
the same proof gives (1) with $t^2$ in place of $t^{3/2}$ and
the same qualitative conclusion.

## Many independent choices in between

Use the marks from the [local theorem](../hubs/CLASSIFY.md)
and the [eight-interval bound](../hubs/DENSITY.md). Their number
is $O(a+t^{3/2})$. For the terminal case mark also the two
ends of $P$. Add $W$ to these marks and call the result $M$,
restricted to $I$. Partition $I$ in order into blocks of
$b+1$ positions, $b=20a$, leaving out at most $b$ positions.
A block avoiding $M$ is clean.

A clean block has a set of savings containing zero in $[0,b]$
of gcd $g=1,2,3$ or $4$, realized by simple traversals between
its ends using only the block and available short bridges with
all attachments in that block. On a path $g\le2$. On a cycle
$g=3$ requires consecutive contacts of a single designated
reserved set $Z_*$, and $g=4$ requires two contacts of $Z_*$
at distance two. The designation is common to all blocks.

Here is the minor relaxation of the local theorem needed with
our definition of $W$. In the inner range of a clean block
every available short bridge at a position is usable there,
by the span bound. If any usable exterior component exists,
the attachment-ring argument already gives $g\le2$. Otherwise
the inactive positions in the chord proof are precisely the
members of $F$ in the inner range. Two such positions at
distance one or two must **both** be in $R$, since otherwise
one of them belongs to $W$. Hence there is no such pair on a
path, and every such pair on a cycle has the same designated
color. Three consecutive inactive positions are impossible.
These are exactly the inputs about inactive positions used in
[the classification](../hubs/CLASSIFY.md#applying-the-local-chord-argument),
including the exclusion of six. Isolated inactive positions
need no color.

Clean blocks are independent. Indeed all their choices meet
$P$ only within the block, use no reserved vertex, and distinct
blocks cannot use the same exterior component. The tree giving
a closing route in a reserved set is still available after
**every** choice.

## Trimming only once

Discard as endpoint blocks all those whose first position
belongs to a linear interval in $I$ with more than $1/(100b)$
of its positions in $M$. This costs $O(b|M|)$ positions in
total. Greedily select a longest such interval, remove it
and all intervals meeting it from the list, then repeat.
The removed group fits in three times the selected length,
counting vertices. Extending to include entire blocks whose
first positions are there costs at most $2b$ more vertices.
The chosen intervals are disjoint, each contains a mark and
their total size is at most $100b|M|$. In particular every
surviving block is clean.

Between two surviving blocks with starting positions at
distance $\delta_0\ge100b$, at least $\delta_0/(2b)$ whole
intervening blocks are clean. There are $\delta_0/(b+1)-1$
intervening blocks and at most $(\delta_0+1)/(100b)$ marks
in the range of starts, including all these blocks. Clean
blocks discarded as endpoints are still usable in between.

Partition the surviving blocks meeting $R$ by $g$.
For $g=1,2$ assign each block to just **one** of the reserved
sets it touches and choose one such contact. There are at
most $2t$ lists. For $g=3,4$ make one list each, using the
required close pair in $Z_*$, even if the block also meets
other reserved sets. In particular none of the initial
losses above is multiplied by $t$.

## The closing calculation for a list

We spell out how the [single-component proof](../../boundary037/metric/UNBOUNDED.md)
applies to each list. Use the tree of its one reserved set,
with a leaf attached by a selected edge for each contact.
Every tree path between distinct contact leaves becomes an
actual simple return with interior in this set.

* For $g\le2$ keep a larger class by parity of contact position
  plus leaf depth. For two contacts at distance $\delta$
  their tree distance $s$ satisfies $s\le\delta$ and
  $\delta+s$ is even. Replacing the intervening segment
  otherwise contradicts longestness. These contact positions
  will be the marks for the metric estimate.
* For $g=3,4$ the disjoint close pairs have tree paths through
  a common vertex $v$, by the
  [close-contact proof](../../boundary037/order/EVEN.md#separating-close-contacts).
  It uses only paths in the chosen tree. The starts lie in
  distinct branches at $v$, as do the ends. Keep at least
  a third of the pairs so different pairs use disjoint
  branches, by greedy selection since each pair conflicts
  with at most two others. Keep a largest class by residues
  modulo twelve of the two positions and the two arm lengths
  to $v$. For either role the sum of its arm lengths is at
  most $N$ when there are at least two pairs. Indeed two
  successive occurrences of the role have the same parity
  of position plus arm length, so the sum of their arms
  is at most their spacing by maximality. Discard pairs
  with an arm longer than $\sqrt N$, losing $O(\sqrt N)$.
  Singletons can be discarded too.

  For $g=4$ the two arm lengths have opposite parity, since
  an even route at spacing two gives a square or lengthens
  the cycle. Use the even arm role at both ends. For $g=3$
  use a role of arm length nonzero modulo three at both ends
  if possible. Otherwise use the first role in the earlier
  pair and the second in the later pair. Thus the intervening
  segment plus the two arms through $v$ has length congruent
  to $2^j$ modulo $g$ for all $j\ge2$ of one fixed parity.
  This uses the consecutive positions for $g=3$. Use block
  starts as metric marks and put $s=0$, realized by one tree
  vertex. For two marks at distance $\delta$ the actual
  closure has length $\delta+e$ with $|e|\le b+2\sqrt N$.

Thin each resulting list to every $(6b+2)$-nd member. There
are at least $6b$ clean intervening blocks of the same gcd
between any two retained marks. Their separation $\delta$
differs from $\delta_0$ by at most $b$. For
$\delta\ge10^4b^2$ the intervening blocks realize all savings
divisible by $g$ in
$$
                   [36b^2,\ \delta/(100b)].                   \tag{2}
$$
Indeed take $6b$ sets with gcd $g$ and divide by $g$.
The [sumset theorem](../../boundary035/sumset/README.md)
gives $6b+1$ consecutive sums starting at most at $6b^2$.
In original units this is a run of step $g$ starting at
most at $36b^2$. At least $\delta/(4b)$ clean intervening
blocks remain. In each batch of $g$ of them, two prefix sums
of their positive maxima agree modulo $g$, including the
empty prefix among the candidates. Thus a positive increment
divisible by $g$ and at most $gb$ can be chosen or omitted.
It extends the run by at least $g$. This proves (2).

Put $\lambda=1/(1000b)$, $B=100b^2+10\sqrt N$. No power
of the prescribed exponent parity lies in
$$
            [\delta+s-\lambda\delta,\ \delta+s-B].            \tag{3}
$$
For $g\le2$ either exponent parity works. If this interval
contains such a power then $\lambda\delta\ge B$. Subtracting
that power from the actual closure length gives a multiple
of $g$ in (2), even allowing $e$ in the second case. The
modified segment and closing route give a simple cycle of
that exact power length. The endpoint blocks are unchanged,
and no interior of the closing route was used in (2).

Apply the [relative tree estimate](../../boundary037/metric/GAPS.md#a-metric-estimate-with-a-relative-forbidden-interval)
to (3) on an interval of length $N$. For one exponent parity
use the [factor-four version](../../boundary037/metric/UNBOUNDED.md#applying-the-tree-estimate).
Writing $K=10^{14}/\lambda^2$ and $\beta=\log(1+10^{-6})/\log K$,
the count is at most
$$
       2(K(B+1))^\beta N^{1-\beta}
             =O(N^{1-\beta/2}).
$$
The constant is absolute because $K$ is polynomial in $a$
and $\beta=O(1/\log a)$. We have $\beta/2\ge c/\log a$ for
some absolute $c>0$ chosen small. Restoring the thinning and
the other list losses, including the $O(\sqrt N)$ large arms,
and charging $b+1$ positions per block costs
$O(a^2 N^{1-c/\log a})$ per original list. Add the common
trimming cost and the incomplete tail. This proves (1).
