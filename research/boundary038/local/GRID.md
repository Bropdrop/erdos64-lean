# Four simultaneous switches and a forbidden complete bipartite graph

Use the [close-interval setup](../hubs/CLASSIFY.md) with
$t$ disjoint reserved connected sets off $P$. Require also
absence of a simple cycle of length **sixteen**. A mixed
interval has one or two edges, with its left and right
endpoints attached to different reserved sets, called
their labels. Choose one such ordered pair per interval.

**Theorem.** The number of vertex-disjoint mixed intervals
is at most $16t^{5/3}$. Thus at most that many positions
suffice to hit every mixed interval. In the local theorem
one may replace the terms $t(t-1)$ and $2t(t-1)$ in its
mark budgets by the minimum of the respective term and
$16t^{5/3}$. No upper degree bound is used.

## An ordered bipartite graph

Take a family of $m$ disjoint mixed intervals. Randomly
put each label independently in a row or column class
with equal probabilities. Keep intervals whose left label
is a row and right label a column. Some partition keeps
at least $m/4$. Use the augmented trees and leaf depths
from the close-interval setup. Keep a larger class by the
parity of the sum of the interval length and the two leaf
depths. Thus at least $m/8$ intervals remain. No ordered
label pair can repeat, by the
[two-interval switch](../hubs/CLASSIFY.md#switching-two-intervals-of-different-colors).
Hence the retained intervals give a simple bipartite graph
on the labels. Order its edges by their positions on $P$,
and regard that order cyclically.

## Which rectangles are possible?

Select a complete rectangle of two rows and two columns.
Label its four intervals $1,2,3,4$ in their order on $P$,
ignoring the other intervals. The two row equalities pair
their left endpoints by a perfect matching $M$. Similarly
the columns pair the right endpoints by $N$. These are
different matchings since the four row-column pairs are
distinct. Each matched pair can be joined through its
own reserved set. The four paths are internally disjoint,
each of length at least two, and meet $P$ only at their
prescribed ends.

Remove the four intervals and add these paths. On a cycle
the retained parts of $P$ join right endpoint $i$ to left
endpoint $i+1$ cyclically. For a terminal path temporarily
link its ends outside the graph to perform the same
connectivity test, opening at this link afterwards. Thus,
on the left endpoints, the auxiliary union consists of
$M$ and the matching $N$ shifted by one cyclic position.
This follows by following each column path together with
the two adjoining retained parts. The result is connected
if and only if the two matchings on the left are different.
In that case they give one four-cycle after the contraction
of the indicated paths, so the original traversal is a
single simple cycle or terminal path.

The new traversal has added at least eight edges and
removed at most eight. In the cycle case it is even, as
the four parity bits sum to zero modulo two, and each
path length in a tree has the parity of the corresponding
two depths added together. A strict gain contradicts
maximality. Equality makes all removed and all added paths
of length two. The **removed** paths together with the
added ones form a single simple sixteen-cycle since $M$
and $N$ before the shift are distinct. Thus connectedness
is impossible.

The cyclic shift interchanges the two matchings
$(12)(34)$ and $(14)(23)$, fixing $(13)(24)$. Hence in
every rectangle $M,N$ are precisely the two interchanged
matchings. In particular neither the rows nor the columns
alternate around the four entries.

## Three rows and three columns are impossible

Take two rows sharing three columns. Write $a_i,b_i$ for
the points in column $i$ of these rows. Number the columns
so the first row has cyclic order $a_1,a_2,a_3$. We show
that the second row has the **opposite** cyclic order.

Consider the three open gaps between successive $a$ points.
For any gap with ends $a_i,a_j$, the corresponding $b_i,b_j$
must either both be inside that gap or both be outside,
since the rows cannot alternate. If one such gap contains
both, the third $b$ must also be there. In each of the
other gaps its presence would require one of the first
two $b$ points there. If no gap contains the corresponding
two points, each $b$ has to be in the gap opposite its own
$a$. This gives the cyclic order
$a_1,b_3,a_2,b_1,a_3,b_2$, in which columns one and two
alternate on their four entries, impossible.

All three $b$ points therefore lie in a common gap, say
from $a_3$ to $a_1$ after cyclic renumbering. To avoid
alternating columns in each of the three rectangles,
their order there has to be $b_3,b_2,b_1$, as claimed.
Three rows cannot have pairwise opposite cyclic orders
on the same three columns. This excludes $K_{3,3}$.

## Counting the edges

Write $d_v$ for the column degrees. Counting triples of
rows with a common column gives
$$
                \sum_v\binom{d_v}{3}\le2\binom t3.
$$
Since $(d_v-2)_+^3\le6\binom{d_v}3$, Hölder's inequality
bounds the number of edges by
$$
        2t+t^{2/3}\left(12\binom t3\right)^{1/3}.
$$
More precisely the first term is twice the number of columns.
For a convenient uniform bound let $p$ be the number of
rows and $q=t-p$ the number of columns. The same estimate
gives at most $2q+2^{1/3}q^{2/3}p$ edges. When $t\ge4$,
$2q\le 2t\le t^{5/3}$, and
$2^{1/3} q^{2/3}p\le t^{5/3}$ since either $q\le t/2$
or $p\le t/2$. Thus $m/8\le2t^{5/3}$. For $t<4$ the
trivial bound $pq\le t^2/4$ suffices. The hitting conclusion
follows by greedily selecting the first remaining right
endpoint as in the close-interval theorem.
