# A linear number of four-edge cuts is necessary

Let $Q$ be a finite simple 3-connected cubic graph whose only
three-edge cuts isolate a vertex. Let $U$ be any set of $m$
sites, $b$ its outgoing edge count. Use any of the
[seven assignments](../../boundary046/obstruction/README.md#seven-exact-regions)
on $U$, including all singletons. A four-edge shore has four
outgoing edges in $Q$ and at least four sites on **each** side.

**Theorem.** There are absolute constants $C,M$ such that if
the expansion on $U$ has no simple dyadic cycle, then
$$
               m\le C(1+b+r),
$$
where $r$ is the maximum number of disjoint four-edge shores
of order at most $M$ contained in $U$. No upper bound on
their separations and no conditions on the uncovered sites
are imposed. More strongly, given any $a$ and $\epsilon>0$,
there are $M,N,\eta>0$ such that if $m\ge N$ and
$b\le\eta m$, **disjoint** four-edge shores inside $U$ of
orders in $[a,M]$ cover at least $(1-\epsilon)m$ sites.

In particular, if $Q$ is cyclically 5-edge-connected then
$m\le C(1+b)$. Such a graph has no four-edge shore, since
a forest of order $s$ has at least $s+2$ outgoing edges.
This applies to whole cores and cores with one site omitted,
even at unbounded genus and treewidth. The constants are
non-effective. We do not infer that every smaller core works.

## A small set controls every short bond meeting it on both sides

Suppose along a sequence $m\to\infty$, $b=o(m)$ the expansions
are dyadic-free. By the [local theorem](../../boundary048/local/CORES.md)
every collection of $o(m)$ disjoint simple paths in $Q[U]$
covers $o(m)$ sites, and $Q[U]$ is uniformly hyperfinite.
Call the path assertion (P).

Take any subgraph $G$ of $Q[U]$, a set $Y$ of $o(m)$ sites,
and a fixed integer $k$. In components of $G$, consider all
cuts of size at most $k$ such that the two sides are connected
and each meets $Y$. Then **the union of all their crossing
edges** has size $o(m)$.

In each component meeting $Y$ take a minimal tree spanning
its marked sites, allowing singletons. The trees cover $o(m)$
sites. Their leaves belong to $Y$, so in total they have
$o(m)$ branching vertices. Removing these leaves a packing
of $o(m)$ paths by the degree bound, and (P) applies. Delete
all tree vertices and mark all their surviving neighbors.
Repeat for $k$ rounds. This still deletes only $o(m)$ sites.

For any cut under consideration, in every remaining component
meeting both sides there are marks on **both** sides at the
start of each round. Initially this is the assumption.
After deletions each surviving site has a path on its original
side back to an original mark, which was deleted in the first
round. The path up to the first deleted vertex shows that
the component has a surviving neighbor of a deleted vertex
on that side. Such neighbors remain marked until deleted
(retain older marks as necessary). Thus each round with a
surviving crossing edge deletes at least one crossing edge
on a spanning tree. After $k$ rounds all such edges are
incident to deleted sites. Bounded degree proves the claim.

## Reducing an arbitrary fixed boundary to five

Fix along this sequence **any** family $\mathcal F$ of
2-connected subgraphs of $Q[U]$, allowed to vary with the graph.
Say a connected induced set qualifies if it contains a member
of $\mathcal F$. For each integer $d$ let $p_d$ be the maximum
number of pairwise disjoint qualifying sets with at most $d$
edges leaving each in $Q$.

**Reduction.** If $p_4=o(m)$ then $p_d=o(m)$ for every fixed
$d\ge5$. Otherwise choose the least $d$ for which the limiting
upper density is positive. On a subsequence $p_d=\Omega(m)$
and $p_{d-1}=o(m)$.

Choose a maximum packing for $p_d$. Discard any set containing
a qualifying subset of boundary below $d$. This costs at most
$p_{d-1}$ sets. Each remaining piece has boundary exactly $d$
and no bridge. Indeed in a bridge split one side would still
contain the entire 2-connected witness. The other side has
boundary at least three by 3-connectivity, so the witness
side has boundary at most $d+2-3<d$, impossible. Thus each
piece is 2-connected by cubicity with distinct inner endpoints
at its exits.

Choose a maximal disjoint family of inclusion-minimal qualifying
sets in $U$ of boundary at most $d-1$. Put in $X$
a representative and all inner boundary vertices of each,
all sites incident to edges leaving $U$, and one arbitrary
site if needed. Then $|X|=o(m)$ and $X$ meets **every**
qualifying set in $U$ of boundary below $d$. Indeed
such a set contains a minimal one, which must meet a chosen
one. If it is contained in that chosen one, minimality gives
equality. Otherwise it contains a boundary vertex of that
chosen one by connectivity. Discard every packed piece meeting
$X$, still leaving linearly many candidates.

Identify $X$ to a formal vertex $z$ in $Q[U]$, dropping loops.
The result is connected since every component met $X$.
Keep **all** candidate pieces uncontracted. Impose the following
invariant on the graph after edge deletions.

> Every cut separating $z$ from all vertices of any one
> candidate piece costs at least five.

It holds initially. The component of the side away from $z$
containing the candidate has all its outgoing edges counted
in the cut and misses $X$, so has boundary at least $d$.
Take an inclusion-maximal selection of candidates for which
one can delete $d-5$ exits of each simultaneously, preserving
the invariant. Require selected candidates to be pairwise
nonadjacent and delete just those edges. No candidate is
split internally by these deletions.

**The selection has positive linear size.** If it had size
$o(m)$ on a subsequence, there would still be linearly many
candidates neither selected nor adjacent to one selected.
For any such candidate $D$, try deleting any $d-5$ of its
exits. In the case $d=5$ this already contradicts maximality.
Otherwise by maximality a cut separating $z$ from some entire
candidate $A$ now costs at most four. Prior to this trial the
cut had size at most $d-1$. In the pretrial component of $z$,
which contains $A$ by the invariant, take a minimal subset
of those pretrial crossing edges separating $z$ from $A$.
This is a bond, since $A$ is connected and can be identified
to one vertex when minimizing. It has at least five edges
by the invariant. Thus at least one of its edges belongs to
the trial deletions at $D$. The bond may depend on $D$.

Restore the separate sites of $X$ and work in the subgraph
of $Q[U]$ induced by the restored pretrial component of $z$,
with just the successful deletions. This graph is common to
all trials.
Let $Y$ consist of $X$ and both endpoints of every successful
deletion. Thus $|Y|=o(m)$. The side of the bond away from
$z$ is connected, contains $A$ and meets $Y$. Otherwise
it has boundary at most $d-1$ even in $Q$, a contradiction
to the choice of $X$. On the other side every component
meets $X$ by connectivity before undoing the identification.
The tree deletion proof above therefore applies unchanged.
More explicitly, every site on either side has a path within
that side to $Y$. In each graph component meeting both sides
the initial tree crosses, and the same argument works after
each deletion. So the union of these bond edges has order
$o(m)$. Each trial had to touch one of them at its own
candidate. Disjointness permits at most two such candidates
per edge, contradicting the linear number of trials. This
proves the assertion.

## Lifting without a length assumption on the quotient

In the graph with $X$ identified, contract **only the selected
pieces** to marks, deleting loops. Also mark $z$. Every mark
other than $z$ has degree five. Every cut separating marks
has at least five edges by the invariant, since the side
opposite $z$ contains a whole selected piece. Every unmarked
vertex has degree at most three, with arbitrary adjacencies.
By the [five-edge terminal theorem](../hyper/FIVE.md) there
is a connected even subgraph through all the marks. Take an
Euler circuit. At a piece visited once use an internal simple
path. At a piece visited twice, Menger gives two disjoint
paths across the outside pairing, keeping the circuit single.
Make the replacements successively, allowing whole segments
to reverse. The unmarked vertices used have degree two.

Open at every visit to $z$. This leaves at most
$3|X|/2=o(m)$ disjoint simple paths in $Q[U]$. Retain the
internal path of a piece even if both its adjoining edges
were removed. The paths cover at least one site of each of
linearly many disjoint pieces. This contradicts (P), proving
the reduction. The only use of the contraction was to find
paths. The dyadic conclusion concerns the actual expansion.

## Almost every site is covered at a bounded scale

Fix $a\ge4$. Suppose some positive fraction $\gamma$ of all
sites do not belong to any four-edge shore inside $U$ of
order between $a$ and $L_m$, where $L_m\to\infty$ along a
subsequence. Mark these sites. Take $\mathcal F$ to consist of
2-connected subgraphs of order at least $a$ meeting the marks.
Then $p_4=o(m)$. In a disjoint packing of size at least two,
each set has at least four vertices on each side, hence boundary
exactly four by primitivity. It must therefore have more than
$L_m$ vertices. By the reduction $p_d=o(m)$ for every fixed $d$.

Delete at most $\delta m$ sites leaving components of bounded
order $L=L(\delta)$ by uniform hyperfiniteness. In each component
remove all bridges. Each resulting block is a singleton or
2-connected by cubicity. If a component has $j$ blocks and
boundary $c$, their boundaries in $Q$ sum to $c+2(j-1)$,
since the bridges form a tree after contraction. Each block
has boundary at least three for $m>L$, so $j\le c$. The sum
of all $c$ is at most $b+3\delta m$. Thus at most
$\delta m+a(b+3\delta m)$ sites were deleted or belong to
blocks of order less than $a$. For sufficiently small fixed
$\delta$ at least $\gamma m/2$ marked sites remain on large
blocks. They give at least $\gamma m/(2L)$ disjoint qualifying
sets of boundary at most $3L$, a contradiction.

Consequently, for each $\epsilon>0$ a fixed upper bound $L$
on the shore order suffices to cover all but $\epsilon m/2$
sites in the regime of the theorem, so far allowing overlaps.
This uniformity follows by taking successively larger failing
bounds, with $m\to\infty$ and $b/m\to0$, if it were false.

## Making the covering disjoint

Keep four arbitrary sites and the sites touching outgoing edges
in a set $Z$. Discard the covering shores meeting $Z$. This
costs $o(m)$ sites on any sequence above, since the discarded
shores lie within fixed distance $L$ of $Z$. Group the rest
by chains of nonempty intersections. The union within each
group is a four-edge shore. Indeed intersecting shores share
at least one edge by internal minimum degree two and cubicity.
Their intersection and union thus each have boundary at least
four, since the exterior contains $Z$. Submodularity forces
equality. These group unions are disjoint.

The union of groups of order tending to infinity costs only
$o(m)$ sites. To see this, take any $o(m)$ groups. In each
start with one shore and build the union by adding one
overlapping shore at a time, omitting redundant steps. Every
intermediate union is a shore. Mark one site of the first
shore in each group and all sites of $Z$. Every intermediate
cut of size four separates the first mark from $Z$, with
both sides connected in $Q$ by 3-edge-connectivity. In
$Q[U]$ every component on the outside still meets the marks,
since it either reaches a site of $Z$ or meets an outgoing
edge. The tree deletion argument therefore puts **all**
these intermediate crossing edges in a set of size $o(m)$.
Every site added after the first shore lies within distance
$L$ of one of these edges, since the added shore is connected
and intersects the previous union. The total size of the
selected groups is thus $o(m)$, as asserted.

In particular groups above some larger fixed bound $M$ lose
at most $\epsilon m/2$ sites including the loss at $Z$.
Otherwise take a sequence of failing bounds tending to
infinity, so the large groups number $o(m)$, a contradiction.
This proves the disjoint covering theorem. Taking $a=4$ and
$\epsilon=1/2$ gives $r\ge m/(2M)$ in that regime. Outside
it, $m<N$ or $m<b/\eta$, proving the displayed inequality
at the start.

See also [maximal shores away from a sparse set](EXPOSURE.md)
and [the limit at a typical vertex](LIMIT.md).

The proof stops at four. A four-edge shore cannot supply a
fifth independent exit by discarding edges. The [next
question](../../../docs/CONTINUATION.md#after-the-minor-and-routing-tests)
concerns routing among these shores in the presence of
arbitrary residual cubic vertices.
