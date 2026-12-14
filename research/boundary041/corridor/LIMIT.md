# A stationary strip from long geodesics with small neighborhoods

All graphs are simple. A dyadic cycle is a simple cycle of
length $2^j$ with $j\ge2$. Here is the limit step, including
the exclusion of small separators in the limit. The graphs
in the sequence need no degree bound.

**Lemma.** Suppose finite dyadic-free graphs $G_h$ contain
geodesics $P_h$ of lengths $n_h\to\infty$. Suppose that

* adding $o(n_h)$ edges to $G_h$ suffices to make it
  3-vertex-connected, and
* for radii $r_h\to\infty$ at most $C n_h$ vertices of
  $G_h$ are at distance at most $r_h$ from $P_h$, with $C$
  fixed.

Then there is a random graph with these properties.

1. Its levels are indexed by $i\in\mathbb Z$. Level $i$
   has vertices $(i,a)$ for $1\le a\le q_i$, with
   $1\le q_i<\infty$ and $\mathbb E q_0\le C$. The law,
   including these labels, is invariant under integer shifts
   of the level index.
2. Edges change level by at most one. The vertices
   $x_i=(i,1)$ in order form a doubly infinite geodesic.
3. Almost surely the graph is connected, locally finite,
   dyadic-free and remains connected after any two vertex
   deletions. It has exactly two ends, represented by the
   two directions of the geodesic.

The neighborhood hypothesis includes graphs of order
$O(\operatorname{diam} G_h)$ with diameter tending to infinity,
using a diametral geodesic. It also includes a ball of radius
$b_h\to\infty$ containing a vertex at distance $b_h$ from
its center and having order $O(b_h)$. Take the first
$\lfloor b_h/2\rfloor$ edges of a geodesic to that vertex
and the same number as neighborhood radius. In either case
the permitted edge additions are measured against the chosen
length. For instance a single missing edge is allowed, as
in the [selected graph $K=J-e$](../../boundary039/pairs/REDUCTION.md).

## Sampling the layers

Work in the induced graph $H_h$ on the indicated neighborhood
of $P_h$. We may take integer radii. This graph is connected
since shortest paths to $P_h$ stay in the neighborhood.
Give a vertex height equal to its distance in $H_h$ from
the initial vertex of $P_h$. Adjacent heights differ by at
most one, and the successive axis vertices have heights
$0,\ldots,n_h$ because $P_h$ remains geodesic. Number each
level consecutively starting at one, putting the axis vertex
first whenever present. Retain all levels, including those
above $n_h$, and pad with empty levels elsewhere on the
integer line.

Choose $I$ uniformly in $\{0,\ldots,n_h\}$ and shift heights
by $-I$. In any fixed window $[-b,b]$ record the ordered
level sizes and every edge induced by these levels. The
expected size of any shifted level is at most
$|H_h|/(n_h+1)\le C$, since different choices of $I$ sample
different levels. The window has countably many possible
records. For any $s>0$ the probability of more than $s$
vertices in it is at most $(2b+1)C/s$, and there are only
finitely many records of size at most $s$.

By diagonal selection take a subsequence on which every
record probability converges. The tail bound shows that
each window's limiting probabilities sum to one and that
restriction to smaller windows is consistent, by truncating
the possible records before passing to the limit. These
probabilities define a random nested sequence of records.
For example, partition the unit interval into subintervals
of the prescribed probabilities for the central level,
then subdivide each according to its extending records
and continue, ignoring the countably many endpoints.
The resulting graph has stationary law. Indeed translating
a window by any fixed integer $j$ changes its record
probabilities in the finite sample by at most
$2|j|/(n_h+1)$ by comparing the two ranges of $I$.

The expected size of each level in the limit is at most
$C$ by first bounding the size truncated at an arbitrary
constant. Every fixed window almost surely has a vertex
numbered one at every level with the required consecutive
edges, since this holds whenever the sampled window is
inside $[0,n_h]$ before shifting. Taking all windows
gives the geodesic axis, using the bound on height changes.
Every finite cycle is seen in some window, so almost
surely there is no dyadic cycle.

Keep just the component containing the axis, renumbering
the surviving vertices in each level in their former order.
This is a measurable operation commuting with shifts, since
a connection to the axis is witnessed by a finite path and
the whole axis lies in one component. Stationarity remains
true and the level sizes can only decrease. Call the resulting
graph $G$ and its level sizes $q_i$. It is locally finite by
the finite levels and the edge restriction.

## Excluding finite sides

Almost surely every nonempty finite vertex set $A$ in $G$
has at least three outside neighbors. To check this, work
before the component restriction. A violation in the axis
component has a witness in a fixed finite window. Include
all vertices of $A$, a spare layer on each side to see every
neighbor, and paths from the vertices of $A$ to the axis.
All neighbors also belong to the axis component. There are
only countably many such witnessed records, so a violation
of positive probability would give a particular record of
positive limiting probability.

In the finite samples it can then be realized with the
window lying over the axis and avoiding the endpoints of
all added edges. Indeed for a fixed window $[-b,b]$ each
endpoint in $H_h$ excludes at most $2b+1$ choices of $I$,
and there are only $o(n_h)$ endpoints. Also $r_h$ eventually
exceeds the lengths of all the witnessing paths. Thus each
vertex of the realized $A$ has distance strictly less than
$r_h$ from $P_h$, so every neighbor in the original $G_h$
still belongs to $H_h$. The spare layers show that its full
neighborhood is recorded. The added edges leave the boundary
of $A$ unchanged. Deleting that boundary separates $A$ from
vertices outside the pattern, which exist since $n_h\to\infty$.
This contradicts 3-connectivity after the additions.

## Two directions give exactly two ends

A ray is an infinite one-way simple path. Two rays represent
the same end if after every finite deletion their tails lie
in the same component. Each ray in $G$ tends in height to
$+\infty$ or to $-\infty$, since each bounded interval of
levels is finite and steps have size at most one. The two
axis tails represent distinct ends, as deleting level zero
separates them.

For a level $i$ let $a_i$ be the least integer $a\ge0$ for
which every vertex of that level is joined to $x_i$ within
the levels $[i-a,i+a]$. It is finite by connectedness and
finiteness of the level. The sequence is stationary. For
any fixed $a$, the set of indices with $a_i\le a$ almost
surely is either empty or unbounded in both directions.
Indeed the events that a specified integer is the last such
index are disjoint and have equal probabilities, necessarily
zero. The same holds for the first index. Apply this for
all integer $a\ge0$. Since $a_0$ is finite, almost surely
some finite $a$ works at arbitrarily large positive and
negative levels.

After deleting any finite set, a ray going to the right
meets such a level far enough to the right that the entire
connecting window avoids the deletion and the meeting is
on the surviving tail. This connects that tail to the right
axis tail. The left direction is identical. This proves the
end assertion.

## A positive frequency of small cuts would give long chains

A vertex cut of size at most two leaves exactly two components.
Neither can be finite by the boundary property, and three
infinite components would give three ends. Here each infinite
component contains a ray by local finiteness, for instance
by taking a branch of an infinite breadth-first tree. Denote
the components by $L(S),R(S)$ according to the axis tails.

For each such cut $S$ there is a finite window containing it
with **all** levels strictly below the window in $L(S)$ and
all levels strictly above it in $R(S)$. Indeed if $L(S)$
reaches arbitrarily high levels, delete from it one entire
level above $S$. Only finitely many components result by
local finiteness. One of them is infinite on the high side,
so a ray in $L(S)$ goes to the right, impossible by the
two-end description. The other side is symmetric.

Suppose with positive probability some cut of size at most
two exists. Choose $k=1$ if a cut vertex occurs with positive
probability, and $k=2$ otherwise. In the second case there
are almost surely no cut vertices. For a fixed integer
$b\ge0$, mark index $i$ if a cut of order $k$ is supported
in $[i-b,i+b]$ with the entire lower and upper exteriors
in its left and right components as above. These events
are measurable by countable tests of connectivity using
finite paths. Some fixed $b$ gives a positive marking
probability $p$ at zero, by the window property. Every
index then has that same probability by stationarity.

For any large $m$ the expected number of marks in $[1,m]$
is $pm$. The probability of at least $pm/2$ marks is at
least $p/2$, since the count never exceeds $m$. Meanwhile
the expected total size of levels $[1-b,m+b]$ is at most
$C(m+2b)$. Hence there is a realization with at least
$pm/2$ marks and at most $4C(m+2b)/p$ vertices in these
levels, also satisfying all the almost sure properties
above. This argument needs no ergodicity assumption.

Greedily keep the first mark and discard all later marks
within $2b$ of it, repeating to retain at least
$pm/(2(2b+1))$ marks with disjoint windows. Choose one
witnessing cut per retained mark. These cuts are ordered.
For an earlier cut $S$ and a later one $T$, we have
$S\subseteq L(T)$ and $T\subseteq R(S)$ by the window
conditions. Then $L(S)\subseteq L(T)$ by connectedness,
disjointness from $T$ and the common left tail. Likewise
$R(T)\subseteq R(S)$. The middle
$R(S)\cap L(T)$ is finite, contained in the levels from the
start of the earlier window to the end of the later one.
Its only possible outside neighbors are in $S\cup T$,
and it contains every retained intervening cut.

If $k=1$, taking the first and third cuts gives a nonempty
finite middle with at most two outside neighbors, impossible.
Thus we need only handle $k=2$, with no cut vertex.

## Applying the finite chain theorem

Take every third retained cut as a boundary pair. A piece
between successive boundaries $S,T$ consists of the two
pairs and their middle, with all induced edges except
edges within either boundary pair. It has at least four
interior vertices from the two skipped cuts. The nesting
proved above gives disjoint nonconsecutive pieces and
exactly the common boundary vertices in adjacent pieces.

Adding all edges among the four boundary vertices makes the
piece 3-connected. Indeed after any two deletions, a component
missing the remaining boundary vertices would be a nonempty
finite set with at most two outside neighbors in $G$. The
surviving boundary vertices are joined by the clique.

In the original piece two disjoint paths join its left and
right pairs. After at most one deletion even allowing boundary
vertices, $G$ is connected, so a path still joins the two
surviving terminal sets. End it at its first visit to the
right pair and start it at the last visit to the left pair
before then. The interior lies in the middle by separation
and no omitted edge is used. Finite vertex Menger gives the
two paths.

The [finite chain theorem](../../boundary036/path/README.md)
now applies in the union of these pieces. Their number is
$\Omega(m)$ with constants independent of $m$. The sum $M$
of their maximum total linkage lengths is $O(m)$, since
each disjoint two-path linkage uses at most the order of its
piece in edges and each vertex in the sampled levels belongs
to at most two pieces. Also $M$ tends to infinity since
each piece contributes at least two. The chain theorem bounds
the number of pieces by $O(M\exp(-c\sqrt{\log M}))=o(m)$
for an absolute $c>0$, a contradiction. All pieces used
actual edges of the dyadic-free graph. Thus almost surely
there is no cut of size at most two, finishing the lemma.
