# A logarithmic cost for ordered long bridges

There is a uniform obstruction to many **ordered** contacts
interspersed with independent choices. It works even when
all the bridges used are single chords of unbounded span.
No upper bound on the gaps between contacts is needed.

## Three paths

Let $G$ be a finite simple graph of order $N$ with no simple
cycle of length a power of two at least four. Take disjoint
simple paths $A,B,C$. Suppose there are $m+1$ edges $a_i c_i$,
$i=0,\ldots,m$, whose endpoints occur in strict order on
both $A$ and $C$, choosing a direction on each path.
For each $0\le i<m$, suppose three chords from the interior
of $A[a_i,a_{i+1}]$ have ends in a subpath $B_i$ of $B$,
in the same or reverse order. The three ends on either side
must be distinct, and the $B_i$ must be pairwise vertex-disjoint.
There is no order requirement on the different $B_i$.

**Theorem.** Uniformly in these choices,
$$
                         m\log(2+m)=O(N).
$$
In particular such a pattern cannot have positive density
for unbounded orders. One may take $A,B,C$ to be disjoint
intervals of a single path and all the indicated edges to
be chords of that path. Their spans can grow arbitrarily
relative to the local gaps. The bound also holds with $N$
replaced by the order of the union of the three paths.

In fact $B$ can consist of unrelated disjoint paths $B_i$.
If **five** disjoint chords are available in a given
interval and $B_i$, there is no need to check their relative
order. Five distinct numbers have an increasing or decreasing
subsequence of length three. Otherwise the lengths of the
longest increasing and decreasing subsequences ending at
each entry would give five distinct pairs in $\{1,2\}^2$.

## General form and the local changes

Only $A,C$ and their ordered edges are required in the
following version. For each $i<m$, suppose there are four
choices of simple path from $a_i$ to $a_{i+1}$, of lengths
$$
     l_i,\quad l_i+p_i,\quad l_i+q_i,\quad
                            l_i+p_i+q_i-2                    \tag{1}
$$
for integers $p_i,q_i$ of either sign. Lengths can coincide.
Require the supports of all choices in different intervals
to be disjoint except for the prescribed common end of
successive intervals, and to miss $C$. The same theorem
holds under these hypotheses, counting only the vertices
of the supports and $C$.

For the three paths above take the indicated ends in
order $x,y,z$ on the first path, $x',y',z'$ on $B_i$.
Use the original segment of $A$ or bypass $[x,y]$,
$[y,z]$ or $[x,z]$ by its two chords and the portion of
$B_i$ between them. The first two individual changes are
$$
  p_i=2+d_{B_i}(x',y')-d_A(x,y),
  \qquad q_i=2+d_{B_i}(y',z')-d_A(y,z)
$$
where distances are along the named paths. The combined
change is $p_i+q_i-2$ because the middle chord drops out.
The single-interval construction also permits the two
outer chords to be replaced by paths with private interiors.
The middle chord should still have length one.

Another source of (1) is the [crossing exchange](../../boundary035/path/README.md)
with adjacent inner ends, on the side with the order of
its choices reversed if necessary. More explicitly, for
savings $0,u,v,u+v-2$ take the base choice of saving $u$,
then the changes $u,2-v,u-v$ give (1). This application
requires the stated simultaneous disjointness of supports.

## Matching equal changes

For each integer $p$ pair the consecutive occurrences of
$p_i=p$ in order, first with second, third with fourth,
and so on. At the earlier interval $i$ of such a pair
and the later interval $j$ use as base changes
$$
                         (p_i+q_i-2,\ 0).
$$
At unmatched intervals use the original choice. A pair
can be changed to $(q_i,p_j)$, increasing its combined
length by exactly two. The changes for different pairs are
independent. If a subinterval cuts a pair, simply retain
the base choice for its member inside the subinterval.

Write $s$ for the number of distinct values of $p_i$.
The sum of the maximum of the four lengths in each interval
is at most $N$, since even all those longest choices concatenate
simply. Thus $\sum_i |p_i|\le N$. For $s$ distinct signed
integers the sum of their absolute values is at least
$\lfloor s^2/4\rfloor$, by taking the closest integers to
zero. Hence $s\le2\sqrt N+1$.

In any consecutive set of $h$ intervals at most two
occurrences of each value fail to belong to a pair entirely
inside it, one at either end. So from the fixed base choices
one can increase the sum by every even integer from zero
up to at least $h-2s$.

## Paying for a large gap at every scale

At each $a_i$ let $z_i$ count the sum of the lengths along
the base choices up to $a_i$ and along $C$ up to $c_i$,
starting from $a_0,c_0$. The $z_i$ are strictly increasing
integers with span at most $N$. Keep the larger parity class
and relabel its positions $w_0,\ldots,w_r$ in increasing order,
so $r\ge(m-1)/2$. For any $i<j$ and $D=w_j-w_i$ the graph
has simple cycles of every even length in
$$
                 [D+2,\ D+2+(j-i)-2s],                     \tag{2}
$$
and always of length $D+2$. Indeed the original index gap
is at least $j-i$. Join the chosen subpath to the portion
of $C$ by the two indicated edges. The support conditions
give simplicity and exact lengths.

Take any consecutive block of $b\ge b_0=16(s+1)$ gaps of
the retained sequence. Its span $U$ is even. Choose the
largest power of two $R\le U+2$. Then $R>U/2+1$, so
$R\ge U/2+2$. Equality $R=U+2$ is impossible by the
base cycle. Orient this block from the end for which
the first $\lfloor b/2\rfloor$ gaps span at most $U/2$.
Writing $V_k$ for the span of the first $k$ gaps, take
the last $k$ with $V_k+2<R$. No positive prefix can give
equality, and $R\ge4$. Thus
$$
          \lfloor b/2\rfloor\le k<b,\qquad V_{k+1}+2>R .
$$
By (2), $V_k+2+k-2s<R$. Consequently one can select
a gap of length **greater than $b/4$**, namely
$V_{k+1}-V_k>k-2s$.

Split at this gap, retiring it, and repeat on the two
remaining blocks as long as their sizes are at least $b_0$.
At depth $d$ there are at most $2^d$ active blocks.
Whenever $2^d\le r/(4b_0)$ they still contain in total
at least $r/2$ gaps. Indeed fewer than $2^d$ gaps were
retired earlier and at most $2^d$ stopped blocks of size
below $b_0$ are set aside, by counting them as leaves at
this depth. Thus each such depth costs at least $r/8$ in
span, paid by distinct retired gaps.

If $N\ge m^{3/2}$ the theorem is immediate. Otherwise
$b_0=O(m^{3/4})$, so there are $\Omega(\log m)$ such
depths for large $m$. This proves $N=\Omega(m\log m)$.

This restriction on ordered contacts does not force them
in every minimum. A single monotone stack without the extra
choices in (1), or contacts in incompatible orders on the
other path, remains outside the theorem.
