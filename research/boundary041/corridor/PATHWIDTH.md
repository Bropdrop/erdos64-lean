# Linear deletion cost for bounded pathwidth

Consider a sequence of finite simple dyadic-free graphs $G$,
of orders $n\to\infty$, that can be made 3-connected by
adding $o(n)$ edges. Write $\partial_G X$ for the vertices
outside $X$ with a neighbor in $X$, and
$$
      I_G(U)=\{v\in U : v\text{ has a neighbor outside }U\}.
$$
Diameters in an induced subgraph are measured **within**
each component of that subgraph.

**Theorem.** Suppose for every sequence of sets $X$ with
$|X|=o(n)$ we have $|\partial_G X|=o(n)$. For each fixed
integer $k\ge0$, an induced subgraph $G[U]$ of pathwidth at
most $k$ with $|I_G(U)|=o(n)$ has order $o(n)$. In particular
reducing pathwidth to at most $k$ requires $\Omega(n)$ vertex
deletions. The same lower bound holds for edge deletions.

The neighborhood assumption holds with uniformly bounded
maximum degree. More generally it holds for uniformly integrable
degrees, meaning the sum of degrees above a cutoff $D$, divided
by $n$, tends uniformly to zero as $D\to\infty$. Indeed
$$
          |\partial_G X|\le D|X|+\sum_{v:\deg(v)>D}\deg(v).
$$
For the induced subgraph assertion it even suffices that
$|\partial_{G[U]} X|=o(n)$ for every $X\subseteq U$ with
$|X|=o(n)$. All these assertions are asymptotic along the
sequence. The arguments apply on subsequences as well, since
one may take empty sets on omitted indices.

## The total of the intrinsic diameters

For this step there is **no** degree or neighborhood
assumption. We claim that whenever $|I_G(U)|=o(n)$,
$$
           \sum_{C\text{ component of }G[U]}
                    (1+\operatorname{diam} C)=o(n).            \tag{1}
$$

Fix the added edges making $G$ 3-connected and let $D_U$
consist of $I_G(U)$ together with the endpoints in $U$ of
the added edges. Thus $|D_U|=o(n)$. Each component of $G[U]$
must contain a member of $D_U$, unless it is the entire
graph, by connectivity after adding edges. There are at most
$1+|D_U|$ components.

Write $d_C=\operatorname{diam} C$ and $b_C=|C\cap D_U|$,
identifying a component with its vertex set. If (1) fails
there is a subsequence with $\sum_C d_C\ge\delta n$ for
some $\delta>0$. Put
$$
             s=\sqrt{n/(1+|D_U|)}\longrightarrow\infty .
$$
Components with $d_C<s$ contribute at most
$s(1+|D_U|)=o(n)$ to the sum of diameters. Those with
$b_C>d_C/s$ contribute at most $s|D_U|=o(n)$.
Those with $|C|>4d_C/\delta$ contribute at most
$\delta n/4$. Thus we can choose one component at each
sufficiently large index with
$$
       d_C\to\infty,\qquad |C|\le 4d_C/\delta,\qquad
       b_C=o(d_C).
$$

Sample the levels of this component along an intrinsic
diametral geodesic, using the entire component as the
sampled graph. The [stationary limit proof](LIMIT.md)
applies with one modification. We detail it because the
component itself may require many edges for 3-connectivity.
Sampling and passing to the axis component require only
that $C$ is connected, dyadic-free and has order $O(d_C)$.
The only use of 3-connectivity of the finite graphs is to
[exclude finite sides](LIMIT.md#excluding-finite-sides).
A finite side having at most two outside neighbors in the
limit would again have a witnessed record of positive
limiting probability in a fixed window $[-b,b]$, including
a spare layer to record all its neighbors. This record can
be realized avoiding $C\cap D_U$, since those vertices
rule out at most $(2b+1)b_C=o(d_C)$ choices of the sampled
height. For each vertex of the realized side, **all** its
neighbors in the completed ambient graph are then in $C$
and all its incident edges are original edges of $C$.
Indeed it has no neighbor outside $U$, no edge in $G[U]$
to another component and no added incidence. The recorded
boundary would therefore be a separator of order at most
two in the completed graph, a contradiction.

The remaining steps in the limit proof, including exclusion
of cuts separating infinite sides, now apply unchanged.
They give a stationary law of dyadic-free 3-connected
graphs with two ends and finite expected level size. This
contradicts [stationary placement](STATIONARY.md), proving
(1).

## Lowering the width

A path decomposition is a finite sequence of bags of vertices.
Each vertex occurs in a nonempty interval of bag indices,
and every edge has both ends in a common bag. The width
is the largest bag size minus one. Pathwidth is the minimum
width. Restricting the bags to any induced subgraph preserves
the decomposition conditions.

Start with $U_0=U$. For each component of $G[U_0]$ take
a path decomposition of width at most $k$ with empty bags
discarded. Choose a vertex in its first bag and one in its
last bag, possibly the same vertex. A shortest path between
them in that component meets every bag. Indeed successive
vertices on the path have overlapping bag intervals, so
their union is an interval containing both extreme indices.
The path has at most $1+\operatorname{diam} C$ vertices.

Delete the vertices of these paths, one path per component.
By (1) the total number deleted is $o(n)$. Every bag loses
at least one vertex, so the remaining components have
decompositions with bag sizes at most $k$. For any remaining
set $U_j$ obtained after a fixed number of such rounds,
$$
          I_G(U_j)\subseteq I_G(U)\cup
                         \partial_{G[U]}(U\setminus U_j).
$$
Hence as long as only $o(n)$ vertices have been deleted the
new inside boundary has order $o(n)$ too. This is the only
step of the induced subgraph argument needing the neighborhood
assumption. Apply (1) again and repeat. After $k+1$ rounds
all bags are empty. As each round deleted only $o(n)$
vertices, the initial $|U|$ was $o(n)$.

Finally if deleting $o(n)$ vertices $X$ left bounded
pathwidth then $U=V(G)\setminus X$ would have order
$n-o(n)$ and $I_G(U)=\partial_G X$ of order $o(n)$,
a contradiction. For a fixed $k$ this also excludes a
subsequence along which the minimum deletion size divided
by $n$ tends to zero, giving the linear lower bound.
Deleting all endpoints of an edge deletion set leaves
an induced subgraph of the graph obtained by deleting
those edges, proving the edge version as well.
