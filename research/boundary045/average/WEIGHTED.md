# A positive average forces a balanced heavy cycle at large girth

A turn at $y$ is an unordered pair of distinct incident edges.
Let $Q$ be a nonempty finite simple graph of **minimum degree
at least three**. Assign every edge an arbitrary bit and each
turn a real weight in $[-K,K]$, where $K>0$. Call a cycle
balanced if its edge bits sum to zero modulo two. Write $w_y$
for the mean weight of a uniformly chosen turn at $y$. Assume
$$
            \frac{\sum_y \deg(y)w_y}{2|E(Q)|}\ \ge\ \eta>0 .
$$
No condition is imposed on the individual means. In particular
bridges and vertices at which every turn is bad are allowed.

**Theorem.** Take positive integers $F,L$ with
$$
  2^{-F}\le\eta/(16K),\qquad L\ge64K(F+1)/\eta.
$$
If the girth $g$ of $Q$ satisfies $g\ge160KL/\eta$, there is
a balanced simple cycle of mean turn weight at least $\eta/16$.

We first find many long paths using a stationary random walk
without immediate reversal. At a join between two such paths
a little backtracking is harmless. Cancelling the common part
allows us to keep two genuinely different continuations,
without requiring any prescribed departure at an individual
vertex. This is the step that permits an average hypothesis.

## Choosing many useful paths

Sample a directed walk of $L$ edges by taking a uniform
directed edge and then choosing each subsequent edge uniformly
except for reversal of the preceding edge. Each directed edge
at each step has probability $1/(2|E(Q)|)$, by summing over
its possible preceding edges. Thus each of the $L-1$ internal
turns has expected weight at least $\eta$. Every sampled walk
is a simple path by girth. Call it good if its internal score,
the sum of internal turn weights, is at least
$\eta(L-1)/2$. Good paths have probability at least
$\alpha=\eta/(2K)$, since all scores are at most $K(L-1)$.

The probability of a specified oriented path is the uniform
first-edge probability times the product of $1/(\deg(y)-1)$
over its internal vertices. Hence reversal preserves both
probability and goodness. Use the starting masses
$\mu(x)=\deg(x)/(2|E(Q)|)$. Repeatedly discard an endpoint
$x$ if good paths from $x$ to still surviving endpoints have
total mass **less** than $\alpha\mu(x)/2$, removing all good
paths starting or ending there. Discarding all endpoints
would remove total mass strictly less than
$\alpha\sum_x\mu(x)=\alpha$, impossible. Keep the surviving
paths. Interior vertices along a path need not be surviving
endpoints.

At a surviving $x$ the mass of paths having any one prescribed
initial segment of $F$ edges is at most
$$
                   \mu(x)\,2^{1-F}/3 .
$$
Two such classes together have mass strictly less than
$\alpha\mu(x)/2$. There are therefore at least three
distinct initial segments at every surviving endpoint.

## Two returns and a parity choice

Start with one surviving good path. At its current end $x$
append a surviving path starting there, requiring its initial
$F$ edges to differ from the reverse suffix of the current
path of that length. Erase the backtracking at the join,
which cancels fewer than $F$ edges on either side. Allow
the append only when the result is simple. Each such move
increases length and leaves the new final block of length
at least $L-F$. In the resulting decomposition every
block has lost fewer than $F$ edges at each of its two
ends. Choose a simple path so obtained with the **most
blocks**. It has at least two, since any permitted two-block
join after cancellation is nonbacktracking of length at most
$2L<g$ and hence simple.

Return to the stage just **before** its last append, with
simple path $P$ ending at $x$. Call the last appended block
$U$. Choose a second permitted block $V$ with a different
$F$-edge prefix from $U$. A permitted block here satisfies
the prefix condition, before testing simplicity. For each of
$U,V$ try the append. If successful try one more permitted
block at the new end. The second append must fail if tried,
by the choice of the number of blocks.

For each attempt this produces a path from $x$ of length at
most $2L$. Keep the initial backtracking along $P$, but
cancel between the two new blocks if two are used. The latter
cancellation retains the initial $F$ edges of the first block.
The resulting path from $x$ is nonbacktracking, hence simple.
Thus the failed append must hit $P$ after leaving it. Indeed
a hit on the new portion of a previous block in the same
attempt would repeat a vertex of this short path. Follow the
initial backtracking to the departure point $s_i$, fewer
than $F$ edges before $x$, and truncate at this first later
hit $y_i$. This hit must precede $s_i$ on $P$ by simplicity.
Together with $y_i P s_i$ the return gives a simple cycle
$C_i$, so $y_i$ lies at least $g-2L$ edges before $s_i$.

Crucially, **the two paths from $x$ diverge strictly before
either hit**. If both hits are at distance at least $F$
along the paths, use the different prefixes (a shared endpoint
at step $F$ along a shared prefix would make them identical
through that step). A hit before step $F$ is possible for
$V$, but cannot be along a shared prefix, since $U$ appended
successfully. This is why we stepped back one block.
The two paths cannot meet again, as their union has at most
$4L<g$ edges. In particular $y_1\ne y_2$.

Close the segment of $P$ between the two hits by the unique
path between them in this rooted tree of two returns. This
is a simple cycle $C_3$. Both hits precede both departures,
and any part of the closing path on $P$ apart from its ends
is near $x$, between the departure points. The three cycles
have zero symmetric difference, since the shared portions
cancel in pairs. Thus one of them is balanced. This use of
three cycles is related to the [earlier quotient
argument](../../boundary015/QUOTIENT.md).

## Paying for the joins

Each retained block on $P$ contributes at least
$\eta(L-1)/2-2KF\ge\eta L/4$ on its internal turns.
A segment of $r$ edges on $P$ has internal score at least
$$
  \frac{\eta}{4}(r-2L)-2KL-K\left(1+\frac{r}{L-2F}\right)
                         \ \ge\ \eta r/8-4KL .
$$
Indeed the two end fragments cost at most $2KL$, and between
successive joins there are at least $L-2F$ edges. The last
inequality follows from the bound on $L$ and $\eta\le K$.
Each of the three cycles, of length $h$ say, consists of such
a segment with $r\ge h-4L$ and a closure costing at most
$K(4L+1)$ including both boundary turns. Its score is at least
$\eta h/8-10KL\ge\eta h/16$, proving the theorem.

## A dyadic cycle with no parity or connectivity assumption on the quotient

Let $Q$ now be a nonempty finite simple cubic graph. At each
vertex take a separate finite simple graph of at most $B$
vertices with three distinct degree-two ports, one per
incidence. Require that adjoining a vertex adjacent exactly
to the ports gives a 3-connected graph, and exclude bare
triangles. For each edge of $Q$ join the corresponding ports
by an edge. The pieces can all be different, with no upper
degree restriction beyond their order.

**Corollary.** The resulting graph has a simple cycle of
length $2^j$, $j\ge2$, if the girth of $Q$ is at least
$$
       \max\{160KL/\eta,\ 224B^2/\eta\},\qquad
              K=2B,\quad \eta=1/3 ,
$$
with $F,L$ chosen as above. Taking the smallest allowed
integers gives a bound of order $B^2\log B$.

If any piece has a 4- or 8-cycle we are done. Otherwise for
each turn use the lengths in vertices of all simple passages
between the two ports. Denote their extremes by $d+1,D+1$
and give this turn weight $D+1-2(d+1)$. The absolute value
is at most $2B$. The [strict average inequality](STRICT.md),
including its finite check, gives mean at least $1/3$ at
each vertex. Every list of passage lengths has differences
with gcd one or two by the [marked terminal
lemma](../../boundary040/minimum/MARKED.md). Indeed the
piece is 2-connected, and only the third port is a degree-two
vertex off the two specified poles.

Color each bipartite piece properly with bits and assign
arbitrary bits to ports of the others. Give each edge of
$Q$ the bit one plus the two port bits modulo two. A balanced
cycle has an even lift. If every piece visited is bipartite,
the internal edge counts have parity given by the two port
bits and the links supply the ones. Otherwise, in one
nonbipartite piece we can choose either parity. Link the two
ports by disjoint paths to distinct vertices of an odd
cycle, allowing trivial paths, and use either arc. Such
links exist by 2-connectivity and Menger's theorem.

Apply the theorem to obtain a balanced cycle of length $h$.
Its passage lists meet the [finite lifting lemma](LIFT.md)
since $h\ge4B^2$ and the maximum total exceeds twice the
minimum by at least $\eta h/16\ge14B^2$. Every choice
lifts to a simple cycle because the quotient cycle visits
each piece just once and its passages are simple. The lemma
gives the claimed power of two.

## Removing the girth assumption when short cycles are sparse

There is also an alternative with **no** girth hypothesis.
It suffices that a set of vertices $T$ meeting all cycles
shorter than a chosen threshold $R\ge160KL/\eta$ satisfies
$$
                   \mu(T)\le\frac{\eta}{4K(L+1)}.                 \tag{1}
$$
Then there is a balanced cycle of length at least $R$,
avoiding $T$ and of mean weight at least $\eta/16$.

Indeed, sample in the **original** graph. Every position
of the walk, including both ends, has law $\mu$. Disallow
any path meeting $T$ when trimming the good paths. By a
union bound the remaining good mass is at least
$\eta/(4K)$. Repeat the pruning argument with
$\alpha=\eta/(4K)$. Two prefix classes together have
mass at most $4\mu(x)2^{-F}/3<\alpha\mu(x)/2$. All paths
and all cycles used from this point on lie in $Q-T$,
whose girth is at least $R$. No minimum degree assumption
on $Q-T$ is needed. Even a loopless multigraph $Q$ works
in this argument if parallel edges form cycles of length
two. Sample and distinguish the individual directed edges.
After removing $T$ the graph is simple.

In fact let $T$ instead be **any** set satisfying (1).
The same proof either gives the promised long cycle outside
$T$ or finds a cycle shorter than $R$ outside $T$. This
allows a packing conclusion.

## Partial decompositions and unrestricted degrees

Let $Q$ be any nonempty finite loopless multigraph of minimum
degree at least three. Replace some degree-three vertices
as in the corollary above, using pieces of order at most
$B$, and permit bare triangles as well. Leave all other
vertices unchanged. Require the resulting graph to be
simple, with one linking edge per quotient edge. Count a
vertex as good if it receives a nontriangle piece. Put
$$
       p=\frac{3\,\#\{\text{good vertices}\}}{2|E(Q)|}.
$$
If $p>3/4$, take
$$
   \eta=(4p-3)/3,\quad K=2B,\quad
   R=\max\{160KL/\eta,\ 224B^2/\eta,\ 64B^3/\eta\},
$$
with $F,L$ as in the theorem. Then either the resulting
graph has a dyadic cycle or **every** set meeting all
quotient cycles of length below $R$ has degree mass
greater than $\eta/(4K(L+1))$.

Indeed, assume no dyadic cycle. At unchanged vertices the
passage list is $\{1\}$ for every turn. At a triangle it
is $\{2,3\}$. Both give weight $-1$. Thus the strict
average inequality gives the required global mean
$p/3-(1-p)=\eta$. Use one bit for every incidence at an
unchanged vertex, all equal there, so that the parity
argument still applies. If (1) holds we get the long
balanced cycle, with total excess at least $\eta R/16$.
Since each positive weight is at most $B$, at least
$4B^2$ lists have positive weight. They all have gcd of
differences one or two. The [lifting proof](LIFT.md)
still works with additional singleton lists. Carry their
constant cost throughout and use only nonsingletons
when reserving lists. This gives a dyadic cycle, a
contradiction.

For example with maximum quotient degree $\Delta$ and
$p\ge3/4+\epsilon$ this forces a linear packing of
vertex-disjoint **short quotient cycles** in a dyadic-free
example at fixed $B,\Delta,\epsilon$. Use for $T$ the
union of any maximal packing of cycles shorter than $R$.
Each contributes less than $\Delta R$ to the degree sum,
and $2|E(Q)|\ge3|V(Q)|$. The packing size therefore exceeds
$$
              \frac{3\eta |V(Q)|}{4K(L+1)\Delta R}.
$$
For all good vertices the smaller threshold in the first
corollary suffices. The packing need not contain a circuit
with a dyadic lift. Neither its existence nor this method
forces the assumed proportion of good pieces in an arbitrary
graph.
