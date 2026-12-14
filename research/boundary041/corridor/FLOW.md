# Stationary choices of three rails

**Lemma.** Consider a probability law on graphs with vertices
$(i,j)$, $i\in\mathbb Z$, $1\le j\le q_i$, where every $q_i$ is
finite and positive. Edges join distinct vertices whose levels
differ by at most one. The law is invariant under shifting all
levels by one, retaining the index within each level. Almost
surely the graph stays connected after deletion of any set of at
most two vertices. Then there is a shift-invariant joint law
with the given graph marginal marking three pairwise vertex-disjoint
oriented double rays, one of each of three colors. Each goes
from levels tending to $-\infty$ to levels tending to $+\infty$.

In particular, when each direction has a unique end, these
are three rails between those ends. The lemma does not require
a uniform or expected bound on the level sizes.

## Closed constraints and an initial choice

Record at level $i$ its size, the edges within it, and the edges
from it to level $i+1$, using the indices at the two levels.
This is a countable discrete alphabet. Valid graph descriptions
form a closed subspace of the sequence space, since validity
can be checked on neighboring symbols. Use the product topology
and its Borel sets. For each potential edge between indexed
positions, whether present or absent, record a mark from a
fixed finite alphabet. The mark is either blank or one of the
three colors with a direction specified relative to lexicographic
order. These mark coordinates form a compact countable product.

Impose the following conditions on the pair of descriptions.

1. Only present edges may carry nonblank marks. At each vertex
   either all marks are blank or exactly two incident edges are
   marked, one incoming and one outgoing in the same color.
2. There is no finite directed cycle of marked edges.
3. Across each cut between levels $i$ and $i+1$, in each color
   separately, the number of marked edges going up minus the
   number going down is one.

Together they define a closed shift-invariant set $D$. In fact
every failure can be seen in finitely many coordinates. For
the vertex rule or the signed count first read the sizes of
the relevant levels, then inspect just the finitely many
possible edges there.

Fix a graph satisfying the connectivity hypothesis. Each level
has at least three vertices, since deleting an entire level
disconnects the levels below it from those above. For $n\ge1$
consider the finite slab of levels $-n$ through $n$, with the
two extreme levels as terminal sets. After any two or fewer
deletions, including at terminals, a path joins the surviving
sets in the full graph. Stop at its first visit to level $n$
and start at its last visit to level $-n$ before that. The
segment stays in the slab. Finite vertex Menger gives three
disjoint simple paths across the slab. Orient them upward
from level $-n$ to level $n$, assigning distinct colors, and
leave other edges blank. Each path has signed count one across
every intervening cut, by telescoping the indicator of being
above the cut.

Take a subsequential limit of these marks as $n$ tends to
infinity. At any fixed level the path endpoints eventually lie
elsewhere, and the signed count at its upper cut is eventually
one. No finite directed cycle can appear in the limit. Thus
the fiber of $D$ is nonempty at this graph.

To choose marks measurably, enumerate the potential edges and
order the mark alphabet. For each finite prefix of marks the
graphs admitting an extension of that prefix into $D$ form a
closed set. This follows by projection along the compact mark
space, or by taking converging subsequences of extensions.
On graphs admitting any marks, choose at each step the least
symbol still admitting an extension. These tests are Borel,
and compactness gives membership of the resulting sequence in
the fiber. Use blank marks on the null complement.

## Making the law stationary

Let $\nu$ denote the joint law just constructed, $\mu$ the given
graph law and $T$ the simultaneous shift. Form
$$
             \nu_N=\frac1N\sum_{a=0}^{N-1}(T^a)_*\nu .
$$
Every $\nu_N$ is supported on $D$ with graph marginal $\mu$.
These laws are uniformly tight. For any $\epsilon>0$ choose a
finite set of graph symbols at each level $i$ missing probability
at most $\epsilon 2^{-|i|}/4$ under $\mu$. The product of these
finite sets, restricted to valid descriptions, times the whole
mark space is compact and misses at most $\epsilon$ under every
$\nu_N$. The ambient space is Polish as a closed subspace of a
countable product of countable discrete spaces. By the tightness
theorem of Prokhorov a subsequence converges weakly to a law
$\lambda$. It retains marginal $\mu$ and gives mass one to the
closed set $D$. The shift is continuous and the two end terms
of the averages give
$$
       \left|\int f\circ T\,d\nu_N-\int f\,d\nu_N\right|
                            \le 2\|f\|_\infty/N
$$
for every bounded continuous $f$. Hence $\lambda$ is stationary.

## Removing extra components

In each color the components of marked edges are oriented
double rays by the vertex rule and the absence of cycles. Each
tail tends in level to one of the two infinities. Indeed it
eventually leaves every finite slab, and cannot go from below
a slab to above it without visiting it.

For a fixed color consider the set of minimum levels of
components whose two tails both tend to $+\infty$. This is a
stationary random subset of $\mathbb Z$. At most $q_0$ such
components have minimum at most zero, since each must meet
level zero and they are disjoint. Hence if the set is nonempty
it has a least element. By stationarity the probability of its
least element being $i$ is the same for each integer $i$,
necessarily zero. Thus almost surely there are no such
components. The same argument with maximum levels excludes
components whose two tails both tend to $-\infty$.

Now every component meets level zero, so there are finitely
many. Each contributes $+1$ or $-1$ to the signed count there
according to its orientation, again by telescoping. For each
color the total is one, so at least one component has the
required positive orientation.

All these component tests are Borel. Starting at any specified
marked vertex, follow the successor and predecessor edges for
any finite number of steps. The tail limits, minimum and
maximum tests use only countable unions and intersections
of tests on these finite traversals. Membership in a common
component is witnessed by a finite traversal.

Conditionally on the marked graph choose independently in each
color one positive component uniformly and erase the other
marks. One measurable enumeration uses the smallest index at
level zero attained by each positive component. Although this
enumeration uses a fixed level, the uniform kernel commutes
with shifts because shifts biject the finite sets of positive
components. Its output law is therefore stationary. Erasing
marks preserves the original graph and disjointness, proving
the lemma.
