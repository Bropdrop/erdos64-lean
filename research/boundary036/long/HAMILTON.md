# Independent shortenings forced on a Hamiltonian path

Let $G$ be a finite simple graph of minimum degree at least
three, of order $N$, with no dyadic simple cycle. Suppose
$P$ is a Hamiltonian path. No compatibility of its chords
is assumed.

**Theorem.** For all sufficiently large $N$ and an absolute
$c>0$, at least one of the following holds, with
$m=\Omega(\exp(c\sqrt{\log N}))$.

* The path $P$ has $m$ chords with vertex-disjoint closed
  intervals on $P$. Any subset of their shortcuts may be
  used simultaneously to give a simple path with the same
  ends as $P$.
* Two disjoint intervals of $P$ contain two portions joined
  into a simple cycle by two edges. In order along both
  portions, there are $m$ disjoint pairs of intervals, each
  admitting a switch that shortens their combined length.
  Every subset of the switches gives a simple cycle.

In particular, if $G$ is Hamiltonian, apply this to a
Hamiltonian cycle opened at any edge. In either case there
are positive integers $d_1,\ldots,d_m$ and an integer $L$
such that **all** lengths
$$
                        L-\sum_{i\in X} d_i,\qquad
                        X\subseteq\{1,\ldots,m\},
$$
are simple cycle lengths. In the first case close the
shortened path by the original edge. For at least two
disjoint chord intervals none can be that edge, whose
interval would be all of $P$. For a Hamiltonian path alone,
the first case asserts only path lengths.

The integers $d_i$ need not be equal. This does not force
any particular power of two among the sums.

## An interval packing estimate

Take two disjoint finite ordered sets $A,B$ and a finite
family of pairs $(I,J)$ of nonempty intervals, one in
each set. A packing requires pairwise disjoint intervals
on **both** sides. If the greatest packing size is $t$,
at most $16t$ points of $A\cup B$ meet every $I\cup J$.

Here is a proof by finite linear programming duality. For
the nonnegative weights $x_F$ on the sets $F=I\cup J$,
maximize $\sum_F x_F$ subject to
$\sum_{F\ni v}x_F\le1$ at each point. The feasible optimum
is finite. The dual minimizes the sum of nonnegative point
weights subject to weight at least one on each $F$. Write
$W$ for the common optimum.

Sample each $F$ independently with probability $x_F/4$.
For each intersecting pair of sets one of the two left
endpoints of one set belongs to the other. Thus
$$
         \sum_{\{F,F'\}\,:\,F\ne F',\,F\cap F'\ne\varnothing}x_F x_{F'}
                  \le 2\sum_F x_F=2W ,
$$
by charging to such a left endpoint and using its constraint.
The expected number of sampled sets minus the number of
sampled intersecting pairs is at least $W/4-2W/16=W/8$.
Deleting at most one per conflict gives a packing, so
$W\le8t$. Now use optimal dual weights. Sweep each side
separately, marking a point whenever the weight accumulated
since the previous mark first reaches $1/2$, then resetting
to zero. Any interval of weight at least $1/2$ contains a
mark. Every $F$ has such an interval on some side and the
total number of marks is at most $2W$. This proves the
estimate.

## Finding compatible intervals

Call a pair $(I,J)$ of subintervals of two disjoint intervals
$A,B$ of $P$ mixed if among the edges between $I,J$ there
is a pair with distinct ends in the same order and another
pair with distinct ends in opposite orders. This property
is unchanged by reversing either side. If a pair of
intervals is not mixed, all edges between them can be
listed weakly increasingly on both sides after a possible
reversal. Indeed choose the direction excluding strict
inversions, sort by the first coordinate and resolve ties
by the second.

Let $q$ be the largest of the following three numbers.

1. One.
2. The maximum number of vertex-disjoint chord intervals
   of $P$.
3. The maximum number of mixed pairs $(I_i,J_i)$ within
   two disjoint intervals $A,B$ of $P$, with the $I_i$
   disjoint and ordered on $A$ and the $J_i$ disjoint
   and ordered on $B$, choosing either direction on $B$.

We produce a partition of $P$ into $O(q^4)$ induced paths
with weak monotonicity between their interiors. First stab
all chord intervals with at most $q$ vertices. Repeatedly
take the smallest right endpoint of a remaining interval
and remove every interval containing it. Intervals giving
successive marks are disjoint. Isolate the marked vertices
as singleton paths, and split what remains into consecutive
intervals. These at most $2q+1$ pieces are induced since a
chord within a nonsingleton piece would be unmarked.

For each pair $A,B$ of these pieces, apply the packing
estimate to all mixed pairs inside them. A packing of size
$t$ has at least $\sqrt t$ pairs in compatible order.
Indeed sort by the first side. The lengths of the longest
increasing and decreasing subsequences of second-side ranks
ending at each position give $t$ distinct ordered pairs.
Thus one of the two maximum lengths is at least $\sqrt t$.
It follows that $t\le q^2$, so at most $16q^2$ vertices
of these two pieces suffice to meet all their mixed pairs.

Collect these marks over all pairs and again isolate them
as singleton paths. The resulting partition has at most
$$
                2q+1+32q^2\binom{2q+1}{2}
$$
pieces. No two nonsingleton pieces coming from different
old pieces are mixed, since they avoid the relevant marks.
Two from the same induced path have at most one edge
between them. Thus the [weak order theorem](PARTITION.md#allowing-high-degrees-and-repeated-ends)
applies and forces $q=\Omega(\exp(c\sqrt{\log N}))$ for
some absolute $c>0$.

## Making the switches

If disjoint chord intervals attain $q$, shortcutting one
saves its length minus one. These choices are independent.

Otherwise, for large $N$ take $q$ mixed pairs in compatible
order. Select one joining edge in the first and one in the
last pair. These two edges and the intervening portions of
$A,B$ give a simple cycle. At each interior pair take edges
$xy'$ and $x'y$ where $x<x'$ on the first side and $y<y'$
on the second, in the chosen directions. They exist by
mixedness. Replace the two portions $[x,x']$ and $[y,y']$
by these two edges. This shortens their total by
$$
                      d_A(x,x')+d_B(y,y')-2>0 ,
$$
since equality would give a four-cycle. Distances here
are along the two paths. Each replacement sends the two
incoming portions to the two outgoing portions in exchanged
order, with disjoint vertices. Thus any selection still
gives two disjoint strands from the first pair to the last
pair. Closing at both ends gives one simple cycle, with
the sum of the selected savings. There are $q-2$ switches,
as required.

## Nearly spanning paths and cycles

If $P$ misses $r$ vertices, put each omitted vertex in a
singleton path when constructing the partition. There is
no order condition on edges at such vertices. The proof
with the constant $c''$ of the weak order theorem now gives
$$
                r+O(q^4)\ge\Omega(\exp(c''\sqrt{\log N})).
$$
In particular the same alternatives hold for a path missing
at most $\exp((c''/2)\sqrt{\log N})$ vertices, with a possibly
smaller positive exponent constant. Opening a cycle meeting
this bound again gives simple cycle lengths for all subsets
in both cases.

## Partitions into cycles

More generally, partition the vertices into $p$ simple cycles
and singletons in total. In particular one may use any
2-factor, with no singletons. Open each cycle at one edge.
Define $q$ as before, with the second maximum taken within
any one of these paths, and the third allowing $A,B$ to be
disjoint intervals of the same path or of different paths.
Splitting at chord marks on each path gives at most
$p(2q+1)$ induced pieces. The packing argument between
every pair of pieces gives at most $O(p^2q^4)$ pieces
after the second split. The weak order theorem therefore
gives
$$
                p^2 q^4=\Omega(\exp(c''\sqrt{\log N})).
$$
If $q$ is attained by disjoint shortcuts on one path and
$q\ge2$, they close using that path's original cycle edge.
The two-portion construction also works unchanged on
different paths. Consequently, for some absolute $a>0$
and large $N$, either $p\ge\exp(a\sqrt{\log N})$ or there
is a simple cycle with at least $\exp(a\sqrt{\log N})$
independent positive shortenings as above. This leaves
the case of many parts open.

## Extracting an arithmetic progression

In any of these conclusions with $m\ge1$ independent positive
savings, the actual cycle lengths (or path lengths in the
path-only case) contain an arithmetic progression of at least
$$
                      \left\lceil
                        \frac{m}{\log_2(N+1)}
                      \right\rceil
$$
steps, with positive stride equal to one of the savings.
Thus an exponential lower bound in $\sqrt{\log N}$ still
holds for the number of steps after decreasing the exponent
constant.

Indeed the savings total at most $N$ by applying all of
them. Repeatedly remove a maximal subfamily of the remaining
indices with all subset sums distinct, until none remain.
Each removed family has size at most $\log_2(N+1)$ since
the sums lie in $[0,N]$. Fix a saving $d$ from the last
family. In each earlier family there are two subsets whose
sums differ by $d$. Otherwise adjoining the chosen index
would preserve distinct subset sums, contradicting maximality
at that step. In the last family the empty set and the
chosen singleton work. Choose independently between the
two options in each family. The attainable total savings
give one step of size $d$ per family, and subtracting
from the original length reverses that progression.
Its residue class and location still matter for hitting
a power of two.
