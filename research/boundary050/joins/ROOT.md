# Arbitrary prescriptions with potentially disconnected support

This is a companion to the [simultaneous factor](README.md). Here
**every** prescription is allowed at the root, even a pair rejected
by the spanning matching construction. The proof explains where
saturation can fail.

Take a nonformal node with at least one child in the [049 hierarchy](../../boundary049/packing/BRANCHING.md).
Contract its exterior to $t$ and its children to marks. Discard
loops. The four neighbors of $t$ are distinct residual cubic sites.
Alternatively take the reduced hypergraph in
[the six-mark check](../ports/FINITE.md#reduction) of **any** size,
with triples realized by their cubic centers and $t$ a mark.

**Theorem.** Prescribe either two incidences at $t$, deleting
the other two, or all four with any pairing, splitting $t$ into
degree-two copies as prescribed. The resulting multigraph $K$
has a spanning even subgraph of positive degrees. Thus every mark
and every ordinary site, even every center, can be included at
once. Each copy at the root has the required two edges. Connectivity
is open. With no children in the hierarchy the only exception is
a bipartite shore with two selected outlets on the same side.
Then one may omit any one vertex on the opposite side and cover
all the rest.

## A parity calculation

In every case $K$ has all cuts of size at least two. For a
hierarchy node, a cut away from the root lifts before modification
to a cut of size at least four if its away side represents at
least two sites. The exterior is nonsingleton. A single site
loses at most one edge. With two root copies on opposite sides,
move one to the other side at a cost of at most two. If either
side has just its copy the cut already costs two. Otherwise choose
a remaining side representing at least two sites and move its
copy. There are at least four original inner sites. For a reduced
hypergraph the same argument works when the remaining side
contains a mark, using the mark cut bound. A set of $j$ centers
alone has boundary at least $2j$ after deletions, since they are
independent and have distinct neighbors. With just centers and
one root copy it has boundary at least $2+3j-2j$.

All degrees are two, three or four. There are at most three
degree-two vertices. Use the Lovász parity factor theorem
(L. Lovász, *Subgraphs with prescribed valencies*, J. Combin.
Theory **8** (1970), 391–416). Take lower bound two and upper
bound $f(v)$ the largest even number at most $d(v)$, requiring
even degrees. The condition is that for every disjoint $S,T$,
$$
   \delta=f(S)+d(T)-2|T|-e(S,T)-q\ge 0 ,
$$
where $q$ counts components $C$ of $K-(S\cup T)$ with
$b_T(C)=e(C,T)$ odd. Use sums over vertices for $f,d$, write
$b_S(C)=e(C,S)$, count internal edges once in $e(S),e(T)$,
and denote degree counts in the two sets by $s_i,t_i$.
The expression $\delta$ is even by degree summation at $T$.
Directly expanding gives
$$
\begin{aligned}
3\delta={}&2s_2+4s_4+2t_4-2t_2+4e(S)+2e(T)\\
 &+\sum_C \left(2b_S(C)+b_T(C)-3[\,b_T(C)\text{ odd}\,]\right).
\end{aligned}
$$
Every summand in the sum is nonnegative. In particular a component
with only one edge to $T$ has at least one to $S$.

If the condition fails then $3\delta\le-6$. This forces exactly
three degree-two sites, all in $T$, no degree-four vertex in
$S\cup T$, both sets independent, and all remaining components
of boundary at most three. In particular we used a two-incidence
prescription. Both deleted edges had their other end cubic
before deletion and both ends in $T$. Any other mark would
still have degree four and lie in a remaining component. That
component's original boundary is unchanged and separates marks,
contradicting the cut bound. This proves the assertion with children
and for the reduced hypergraph.

For a leaf, every remaining component is a singleton by primitivity,
since its original boundary is unchanged. It has degree three,
and vanishing of its summand implies all its edges go to $T$.
Thus $K$ is bipartite with one part $T$. Removing $t$ leaves
the selected endpoints on the same side, as claimed.

## Exact leaf repair

Let $F$ be a bipartite leaf with parts $L,R$. Counting internal
edges gives $3(|L|-|R|)$ equal to the difference of the numbers
of outlets in the two parts. This is even and of magnitude at
most four, hence zero. Both parts have the same size and two
outlets each. If both selected outlets are in $L$, the required
internal degree sums differ by two, which forbids full coverage.

Choose any $r\in R$. In $F-r$ remove a matching between all
non-outlet vertices of $R-\{r\}$ and $L-N_F(r)$. These two
sets have equal size, whether or not $r$ is an outlet. The
remaining degrees are two apart from the two selected outlets,
which have internal degree one as required.

For Hall's condition let $A$ be a nonempty subset of those
non-outlet vertices, and put $B=N_F(A)\cup N_F(r)$. If
$|B|-d_F(r)<|A|$, the set $A\cup\{r\}\cup B$ has boundary
in the original cubic graph
$$
       3(|B|-|A|+1)-2d_F(r)\le d_F(r)\le3 .
$$
This contradicts primitivity since neither side is a singleton.

One may apply these results recursively. A child receives two
or four incidences from its parent selection. Choose the
corresponding prescription there, and expand, retaining each
selected edge between pieces once. This spans all sites except
the chosen omissions in exceptional leaves and respects the
original root prescription. The support can still split into
many cycles. The [unprescribed construction](README.md) avoids
all omissions by choosing compatible root states in advance.
