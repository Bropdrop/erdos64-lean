# Traversing many bounded subdivisions in one order

**Theorem.** Fix $\Delta$. There are an absolute integer $s$
and a constant $C=C(\Delta)$ with the following property.
Let $G$ be a finite simple 2-connected graph of order $n$
with degrees between three and $\Delta$ and no simple
dyadic cycle. For any integer $k\ge2$, if
$n\ge\exp(C k^6)$ there are at least
$$
                           n\exp(-C k^6)
$$
pairwise vertex-disjoint configurations of order at most
$\exp(C k^6)$, each of the following form.

* There are $k$ vertex-disjoint subdivisions of $K_4$ of
  order at most $s$, each with **two distinct** specified
  vertices called entry and exit.
* Vertex-disjoint links go from the exit of each subdivision
  except the last to the entry of the next. These simple
  paths have interiors disjoint from all the subdivisions
  in this configuration.
* In each subdivision there are at least two different
  costs for a simple path from entry to exit. All the
  choices in the configuration work independently on one
  simple path with fixed ends. In particular there are
  $\lceil k/s\rceil+1$ lengths in arithmetic progression
  of some positive step at most $s$.

Without the upper bound on configuration order, a single
such path through $\Omega_\Delta((\log n)^{1/3})$ pieces
exists for sufficiently large $n$.

Here the configurations do not need to be induced. Even
in the bounded-order assertion, the cost per passage is
not bounded uniformly in $k$. The proof forces compatible
paths. It does not yet force a disjoint return in the
correct length range.

## Two ordering observations

Suppose a simple path $P$ has a set of ears. These are
paths between distinct vertices of $P$, internally
disjoint from $P$ and from one another. Suppose each
ear traverses a separate prescribed subdivision at
distinct ports, with the subdivision disjoint from $P$
except possibly at an end of the ear. Suppose also that
the ears and subdivisions belonging to different members
are disjoint except for shared ends on $P$. With maximum
degree $\Delta$, at most $\Delta$ ears can meet at a given
end if each uses a separate edge there.

From more than $2\Delta k^3$ such ears we obtain the
configuration. Greedily keep $k^3$ with all ends distinct.
If $k$ of their closed intervals on $P$ are disjoint,
replace those intervals by their ears. Otherwise the
intervals are pierced by fewer than $k$ points. Repeatedly
take the earliest right end and discard the intervals
containing it. The intervals giving the piercing points
are disjoint. Thus at least $k^2$ intervals contain one
point. Their left ends all precede all their right ends.
Order them by left ends and take $k$ with monotone right
ends, in either direction. This uses the elementary
increasing/decreasing subsequence bound obtained by
assigning to each term the two lengths of longest such
subsequences ending there. Those pairs are distinct.

Traverse the first ear left to right, follow $P$ between
the first two right ends, traverse the second ear right
to left, and so on, alternating sides. On each side
these segments join disjoint consecutive pairs, so the
whole path is simple. Take just the part from the entry
of the first selected subdivision through the exit of the
last, with each selected subdivision fully available.

We also need the case where $P$ itself meets many disjoint
subdivisions at **two or more** vertices each. The following
polynomial bound suffices for fixed $s$.
$$
                    A=s(sk)^{2^{s+2}} .
$$
If there are at least $A$ such subdivisions of order at
most $s$, then a configuration exists in their union
with $P$. Here are details allowing repeated visits to
each subdivision.

Keep a group of at least $A/s$ with the same number $l$
of visits, where each visit is one vertex of the
subdivision on $P$. Use the intervals between the first
and last visits. If $k$ are disjoint, use those portions
with an arbitrary internal path substituted in each
subdivision. Otherwise a piercing point gives a subfamily
of size at least the square root of the previous size.
We may cut $P$ just before or just after this point
so the intervals all straddle the cut, since all ends
are distinct. Keep at least a fraction $1/s$ with the
same number $j$ of visits before the cut. Order by the
$j$-th visits and extract a monotone order of the
$(j+1)$-st visits, keeping at least the square root.

For each $i<j$ apply the interval argument to the intervals
from visit $i$ to visit $j$. Keep at least the square
root of the current number so that these intervals are
all disjoint or all have a common point. This follows
from the piercing argument by comparing the largest
disjoint family with the square root. Do the same for
each $i>j+1$ using the intervals from $j+1$ to $i$.
At most $s+2$ square-root steps and the one further
factor $s$ loss after fixing $l$ leave at least $k$.

Use these $k$ middle pairs for the alternating construction
above. On the left, between consecutive $j$-th visits in
their spatial order, every intervening visit to a chosen
subdivision belongs to the **later** one of those two.
Indeed for each $i<j$ the common-point case places every
$i$-th visit before all the $j$-th visits. The disjoint
case places it after every earlier $j$-th visit and
before its own. Trim the joining segment at the first
visit to the later subdivision. On the right the reflected
rule allows trimming at the last visit to the earlier
one in spatial order. The resulting segments have
interiors clear of all selected subdivisions. Use the
indicated middle visit at an unjoined end. The two
ports in each subdivision are distinct since they lie
on opposite sides of the cut. These observations allow
an arbitrary traversal through each selected subdivision
without a repeated vertex.

## How many pieces can hide behind a boundary?

Fix any family of disjoint subdivisions of order at most
$s$ in $G$. Take a vertex set $X$ and discard the members
meeting $X$. Mark each vertex of each surviving subdivision
by the identity of its member. Call a vertex of $G-X$
damaged if it has a neighbor in $X$.

**Claim.** If a component $H$ of $G-X$ contains no
configuration on $k$ members of this family and has
$p$ damaged vertices, then the number of surviving
members in $H$ is at most
$$
                     (p+1)\exp(O_{\Delta,s}(k^3)).             \tag{1}
$$

Run depth-first search in $H$. When **first** visiting any
member, give first priority to one edge of that subdivision.
There is such an edge to an unvisited vertex by first
discovery. Call the newly visited vertex the entry of
that member for the search. All other vertices of the
member lie below its first child, since the subdivision
minus the entry is connected. This is the usual search
property that every still unvisited connected set
containing a new vertex is explored before returning
from it.

Take a root-to-vertex tree path $P$ of at least two
vertices. For each child subtree branching off $P$
(including subtrees below its end), all its neighbors in
$H$ outside the subtree belong to $P$. Indeed every edge
of an undirected depth-first search joins comparable
vertices. Consider only such subtrees $B$ without damage.
Then they have no neighbors outside $B\cup P$ even in $G$.

If $B$ contains an entry of a member, it contains that
whole member. There are two vertex-disjoint paths from
that subdivision to distinct vertices of $P$ within
$B\cup P$. No one deletion can separate the two sets
since $G$ is 2-connected and any path from a surviving
vertex in $B$ to $P$ remains in $B$ until its first
visit to $P$. Apply Menger's theorem and trim the paths
at their last visits to the member and first visits to
$P$. This supplies an ear with a whole subdivision in $B$
and distinct ports there. Different subtrees are disjoint.
By the first ordering observation at most
$$
                              h=2\Delta k^3
$$
such damage-free subtrees off any one $P$ contain entries.

There is a second useful kind of ear. Suppose $P$ meets
a member at its entry $v$ and nowhere else. All other
vertices of that member lie in a **single** child subtree
$B$ branching off $P$ at $v$, by the priority rule. If
$B$ has no damage, it has an attachment to $P$ other than
$v$, by 2-connectivity of $G$. Join a vertex of the
member in $B$ to such an attachment inside $B$ until
the final edge, trimming at the last visit to the member.
Prepend a path inside the member from $v$ to that last
visit. This is an ear using $v$ as one port. The relevant
subtrees for different one-visit members are distinct,
since they branch off at different entries. Another such
ear can only meet this subdivision at its end $v$.
Applying the first observation separately to this type
bounds the number of these entries by $h$.

Consequently any segment of $P$ where the off-path
child subtrees are damage-free contains at most $A+h$
entries. Members visited more than once anywhere on $P$
are bounded by the second ordering observation. Members
with one visit use the second kind of ear. For a path
of one vertex the entry count is trivially at most one,
and at most $\Delta$ subtrees can branch off it.

In particular a whole rooted subtree without damage has
at most
$$
                              (A+h)\Delta^h                  \tag{2}
$$
entries. Prune it to the ancestor paths of those entries,
using the subtree root as the starting point. On any
root-to-leaf path of the pruned tree there are at most
$h$ branching vertices. Each contributes a different
off-path subtree with an entry, using the full path
from the original search root when making that count.
A tree of outdegree at most $\Delta$ with at most $h$
branchings per path has at most $\Delta^h$ leaves, by
induction after suppressing unary steps. The entry bound
on each path gives (2).

Finally take the tree of ancestor paths from the search
root to the $p$ damaged vertices, retaining the root also
when $p=0$. Its leaves and branching vertices number
$O(p+1)$. The rest consists of $O(p+1)$ chains with one
continuing child. For each chain take a full root path
continuing past the chain into that child at the last
step. All other child subtrees off the chain are free of
damage. There are at most $A+h$ entries on the chain and
at most $h$ offshoots containing entries there. At a leaf
or branching vertex count at most one entry and at most
$\Delta$ offshoots. Apply (2) in all counted offshoots.
This bounds the total by
$$
             O_\Delta((p+1)(A+h)(h+1)\Delta^{h+1}),
$$
which proves (1). The argument uses only 2-connectivity
in the ambient graph. The components after deletion
need not be 2-connected.

## A quantitative bound on the total price

Start with at least $cn$ disjoint members of order at most
$s$ by the [packing theorem](README.md), for some absolute
$c>0$. With $X$ empty, (1) gives a configuration whenever
$n$ is sufficiently large compared with $\exp(O_\Delta(k^3))$.
This proves the assertion for a single path.

For many bounded configurations use the
[uniform splitting theorem](../../boundary041/recursive/README.md)
with parameter $b=\lceil\exp(C_0 k^6)\rceil$, where $C_0$
is sufficiently large depending on $\Delta$. It supplies
$X$ with
$$
            |X|\le n\exp(-10^{-7}\sqrt{\log b})
$$
and all components of $G-X$ of order at most $b$. If $X$
is nonempty each component has a damaged vertex since $G$
is connected, and the total number of damaged vertices
is at most $\Delta|X|$. Thus (1) bounds all surviving
members in components without configurations by
$2\Delta|X|\exp(O_\Delta(k^3))$. At most $|X|$ more
members were discarded. If $X$ is empty the corresponding
bound for components without configurations is just
$\exp(O_\Delta(k^3))$. Choosing $C_0$ and the threshold on
$n$ sufficiently large leaves at least $cn/2$ members in
components with configurations. Each component has at most
$b$ members. Take one configuration per such component.
The claimed size and count follow by increasing $C$.

## Distinct lengths at arbitrary ports

For completeness, in a subdivision of $K_4$ all distinct
pairs of vertices admit at least two different simple path
lengths. Otherwise, regarding the two ports as poles,
apply the splitting argument of the
[construction universe](PROFILES.md#construction-universe).
At a cut vertex or parallel split all simple paths of
each child between its poles would also have a single
length, by extension with fixed paths in the other parts.
The children again have 2-connected completions or are
single edges. In the remaining case of two internally
disjoint pole paths and a path crossing between their
interiors, interchange the end portions of the two pole
paths using the crossing in opposite directions. The two
new lengths sum to the original sum plus twice the positive
crossing length, a contradiction.

Thus the network would be series-parallel. Such a network
has a tree decomposition of width at most two with a bag
containing the poles. For a single edge use its ends.
For parallel composition join the pole bags, and for series
composition adjoin a bag with the two new poles and the
junction, attaching both old pole bags to it. A subdivision
of $K_4$ cannot have such a decomposition. Contracting
an edge preserves the width upper bound by identifying
its ends in all bags, since their bag subtrees intersect.
The four subtrees for a clique of order four must have
a common node by the tree Helly property, requiring a
bag of size four.

Take two available lengths per member of the configuration.
Their positive differences are at most $s$. Keep a most
frequent difference and independently use the larger
choice on any number of those members, keeping all other
choices fixed. This supplies the stated progression on
simple paths with the same ends.
