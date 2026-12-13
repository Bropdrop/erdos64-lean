# Exactly when doubling can continue

A uniform subdivision of a graph $Q$ by two replaces each edge by
two edges. Its branch vertices are distinct and each middle vertex
is outside the branch set and assigned to just one edge. When the
host has no four-cycle we can detect certain such subdivisions by
binary linear algebra. Write $D(Q)=\sum_v(3-d_Q(v))_+$.

## The cubic test

Let $G$ be simple, finite, cubic and four-cycle-free, with adjacency
matrix $A$ over $\mathbb F_2$. The following are equivalent.

1. $G$ contains the subdivision by two of a nonempty simple graph
   $Q$ with $D(Q)\le1$.
2. There is a nonempty independent set $I$ of vertices with
   $|\operatorname{supp}(A1_I)|\le1$.

Indeed in the first assertion all but at most one branch vertex
must use all three of its edges. At most one edge incidence in total
is missing at the branch vertices. An edge between two of them
could not be used and would cost two incidences. Thus they are
independent. Every other vertex contributes zero or two used
incidences into $I$, which proves the parity assertion.

Conversely in the second assertion, use every vertex outside $I$
with two neighbors in $I$ to join those neighbors. At the possible
one odd vertex omit one incidence to $I$ and pair the remaining
two if present. All pairs have distinct ends. Two vertices giving
the same pair would give a four-cycle. This produces a simple $Q$
with at most one incidence missing in total, and the indicated
distinct middle vertices give its actual subdivision. Requiring
$A1_I=0$ instead gives the same equivalence with cubic $Q$.

## A larger independent family of possible branch vertices

Use a simple four-cycle-free graph with a nonempty independent set
$U$ of possible branch vertices of degrees $d_u\ge3$. Put
$V=N(U)$, $c_v=|N(v)\cap U|$ and
$$
        b=\sum_{u\in U}\left(d_u-\lceil\log_2(d_u+1)\rceil\right),
        \qquad r=\sum_{v\in V}\max(1,c_v-2).
$$
**Test.** If $b\ge r-1$ and every $c_v\le3$, there is a nonempty
$Q$ as above with $D(Q)\le1$. For arbitrary $c_v$ the condition
$b\ge r$ suffices. If $b>r$ one can ensure $D(Q)=0$.

Work with one bit per edge from $U$ to $V$. At $u$ allow any vector
in the kernel of a matrix with $d_u$ distinct nonzero columns of
height $\lceil\log_2(d_u+1)\rceil$. Include among the columns two
basis vectors and their sum. A nonzero local choice has at least
three ones, and a choice with exactly three is possible. The
product of the local spaces has dimension at least $b$.

At $v$ force all but at most three preselected incidences to zero
and impose even parity on the rest. This takes $\max(1,c_v-2)$
equations. When $b>r$ a nonzero simultaneous solution exists. At
$b=r$ omit one parity equation and then, if necessary, discard
one used incidence at that vertex. Before this discard some $u$
used at least three edges, so its surviving degree is at least two.
Every retained row now pairs zero or two edges. Keep the vertices
of $U$ with nonzero local choice as the branch set. The same
four-cycle argument proves simplicity, and at most one unit of
deficit has been introduced.

Finally suppose all $c_v\le3$. We need only the row parity map
into $\mathbb F_2^V$. If it has a nonzero kernel vector we are done.
If it is injective with image dimension at least $|V|-1$, the image
is either the full space or a hyperplane. The only hyperplane
avoiding every unit vector is the even-weight hyperplane, since its
normal would have to be nonzero in every coordinate. But the image
contains a vector of weight three from a single local choice.
Thus some unit vector occurs, which again costs just one incidence.

## A branch of the terminal problem excluded

The following argument describes the reach of the binary test alone.
The [polynomial test](POLYNOMIAL.md) now excludes the whole one-edge
case, including the higher degrees left over here.

Take the [minimum with deficit at most one](../../docs/TERMINAL_SELECTION.md).
If one edge can be deleted to make a bipartite graph $H$, then
[the one-edge theorem](../boundary006/rooted/README.md#an-obstruction-that-becomes-bipartite-after-one-edge-deletion)
places three degree-two terminals in one part $V$, every other
degree being at least three. Write $U$ for the other part.
The binary test applies **in $H$**, so its conclusion is impossible.
In fact $|V(Q)|\le|U|$ is smaller than the order of the minimum,
hence $Q$ would have a simple dyadic cycle. Its double would be a
simple dyadic cycle already in $H$. No parity assumption on $Q$
is needed.

In particular **the subcubic one-edge case cannot occur**. Indeed
$3|U|=3|V|-3$ in that case, so $b=|U|=|V|-1=r-1$ and the sharper
test applies. This goes beyond the previous path coverage necessity.
It uses minimum order across all graphs with $D\le1$. It does
not eliminate an independent minimum taken only among bipartite
graphs, since $Q$ might not be bipartite.

More generally, if $V$ has no degree above three, put
$e=\sum_{u\in U}(d_u-3)$ and $f=\sum_{u\in U}(d_u-1-
\lceil\log_2(d_u+1)\rceil)$. We obtain the strict restriction
$$
                             3f<e .
$$
Indeed $|V|-1=|U|+e/3$ and $b=|U|+f$. A degree four contributes
$-1$ to $3f-e$, a degree three contributes zero and every degree
at least five contributes positively. The last claim follows from
$2d-3\lceil\log_2(d+1)\rceil>0$ at $d=5,6,7$ and on each later
range $2^j\le d<2^{j+1}$ by checking its left endpoint.
Consequently such a remaining case must contain degree-four vertices
on $U$, even if higher degrees are allowed there.

## A concrete stop for uniform compression

Irreducibility does **not** imply that the shortest cycle has odd
part one. On a Hamilton cycle $0,1,\ldots,19,0$ join each vertex to
the mate with the corresponding index in this list:
~~~
14 8 12 16 10 19 13 17 1 15 4 18 2 6 0 9 3 7 11 5
~~~
This simple cubic graph has girth six. For example
$(7,17,16,15,9,8)$ closes to a six-cycle. Yet
$(11,12,13,14,15,16,17,18)$ closes to an eight-cycle.

No smaller graph of deficit at most one occurs with a uniform
power-of-two replacement length. For length one, every proper
nonempty vertex set has at least two Hamilton edges leaving it,
so its deficit is at least two. Omitting an edge on the full
vertex set also costs two. At length two the test above fails.
At length at least four, a graph with deficit at most one needs
at least four vertices and at least six edges, hence at least
$4+3\cdot6=22$ vertices after replacement.

The [checker](irreducible.py) enumerates the independent sets by
including or omitting the next vertex, excluding only choices
adjacent to a previous selection. Among 6,060 nonempty sets, the
least weight of $A1_I$ is two. The separate short-cycle recursion
starts at the least vertex and breaks reversal by comparing its
two neighbors. It finds eight cycles of length six, 28 of length
seven and 21 of length eight, with no shorter cycles. This single
control has dyadic cycles. It refutes a claim about a shortest
cycle at the end of a reduction, not the conjecture.
