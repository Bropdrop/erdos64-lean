# Three disjoint paths with a bound on every backward excursion

Fix an integer $L\ge1$. Let $G$ be a finite simple graph with
a geodesic path $x_0,\ldots,x_n$, so the distance between
$x_i$ and $x_j$ in $G$ is $|i-j|$. Assume that whenever
$1\le j-i\le3$, deleting any set of at most two vertices
other than $x_i,x_j$ leaves an $x_i$–$x_j$ path of length
at most $L$. This follows in particular if the same bound
holds for every two distinct vertices at distance at most
three in $G$ and every such deletion. The proof here needs
only the specified pairs on the geodesic.

Write $h(v)=\operatorname{dist}_G(x_0,v)$ in the component
containing the geodesic, and put
$$
          R=3L+5,\qquad C=1+3(2L+1)(1+L+L^2)(L+1).
$$
Let $M$ be **any** function from positive integers to finite
nonnegative integers. For all sufficiently large $n$ in terms
of $L,M$ there are integers $k\ge1$ and $0\le a<b\le n$
with $b-a\ge M(k)$ and three pairwise vertex-disjoint simple
paths, called rails, with these properties.

* Each rail starts at height $a$, ends at height $b$ and
  stays in $[a,b]$. Thus it visits every integer level in
  that interval.
* If $u$ occurs before $v$ on one rail, then
  $h(u)-h(v)\le k$. This compares any two visits on the
  rail, regardless of the distance along it.
* Every rail vertex $v$ of height $i$ satisfies
  $\operatorname{dist}_G(v,x_i)\le R$. Across all three
  rails together at most $C$ vertices occur at any one
  height.

The interval and the value of $k$ are chosen together.
In particular the required number of levels can grow
arbitrarily quickly as a function of the allowed drop.
There is no maximum degree assumption.

## A bounded number of witnesses per level

Use the prefix through $x_{n-L}$, for $n\ge L+5$. For
each pair $x_i,x_j$ in the prefix with $1\le j-i\le3$,
choose a path of length at most $L$ joining its two vertices. For every
internal vertex $u$ of this path choose another such path
avoiding $u$. For every internal vertex $v$ of the latter
path choose one avoiding both $u,v$. These choices exist by
the hypothesis. They give at most $1+L+L^2$ paths per pair.

After any two or fewer deletions avoiding both ends, some
chosen path survives. If the first path is hit, take one
deleted internal vertex $u$ and try its alternative. If that
too is hit, the second deleted vertex $v$ hits it, and the
choice avoiding both survives.

Form a subgraph of $G$ from these paths and the original
geodesic. Every vertex of a witness for the pair $i,j$
lies at distance at most $L$ from $x_i$, including in this
subgraph. Its height lies between $i-L$ and $i+L$. The
prefix restriction ensures all actual heights are in $[0,n]$.
If its height is $t$, it can reach $x_t$ by going to $x_i$
and then along the geodesic, at cost at most $2L\le R$.
For height $t$ there are at most $2L+1$ possible indices
$i$, at most three indices $j$ for each, and at most $L+1$
vertices per chosen path. With the geodesic itself, this
proves the bound $C$ on the whole subgraph.

The first three and last three vertices of the prefix are
disjoint sets. After any two vertex deletions, even allowing
deletions in these sets, both have survivors. Consecutive
surviving positions in the prefix differ in index by at most
three, so the surviving witnesses connect all these positions.
Vertex Menger gives three vertex-disjoint paths between the
two triples. Orient each from the first to the last. Since
heights change by at most one on any edge, trim the paths to
traverse the interval $[2,n-L-2]$. For such a trim, stop at
the first visit to the upper level and begin at the last
visit to the lower level before it. All retained visits lie
within the interval.

## Descent on the total number of visits per level

Set
$$
      N_0=1,\qquad
      N_j=\max\{N_{j-1}+2,\ M(N_{j-1}+1)\}
                          \quad(1\le j\le C).
$$
It suffices to take $n\ge N_C+L+4$. We prove by induction
on $j$ that any three disjoint rails as above traversing
an interval of length at least $N_j$ and staying in it,
with at most $j$ visits per level in total, admit the
desired subpaths. Retain the same height function and
the original geodesic throughout. The case $j=0$ is
vacuous.

If all drops are at most $N_{j-1}+1$, take $k=N_{j-1}+1$.
The present interval already has the required length.
Otherwise on one rail a visit at height $p$ precedes a
visit at height $q$ with $p-q\ge N_{j-1}+2$. Use the interval
$$
                         [q+1,\ q+1+N_{j-1}].
$$
Both endpoints are strictly between $q$ and $p$. Trim all
three rails to forward traversals of this interval by the
same rule as before. On the rail exhibiting the drop, this
keeps a traversal completed before the indicated visit to
$p$. The subsequent drop from $p$ to $q$ contains a further
visit to every level of the new interval, including its ends.
All these visits have been discarded. Thus the total
multiplicity at each level is now at most $j-1$, and
induction applies. The initial three paths have multiplicity
at most $C$, so the assertion follows.

## Ordered slices

For a slab of levels $[s,t]\subseteq[a,b]$ take on each rail
the subpath from its first to its last visit to that slab.
All heights on this slice belong to
$[s-k,t+k]\cap[a,b]$. An excursion below $s-k$ would give
a drop greater than $k$ from the first visit, and one above
$t+k$ would give such a drop to the last visit. Therefore
the three slices together have at most $C(t-s+2k+1)$
vertices. For slabs $[s,t]$ and $[s',t']$ with $s'-t>k$,
the corresponding slices lie in order and are disjoint
on every rail. Indeed any visit
to the later slab before a visit to the earlier one would
already violate the drop bound.
