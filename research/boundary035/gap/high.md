# A gap bound with cyclic edge connectivity as a parameter

**Theorem.** Let $k\ge4$ be an integer. Suppose $G$ is a finite
connected simple cubic graph with girth at least
$$
                         H=2k+3
$$
such that deleting fewer than $k$ edges never separates two
cycles into different components. Write $t$ for the length of
a longest simple cycle. Then there is a simple cycle with length
in
$$
                          ((1-1/k)t,\ t).
$$
For example cyclic edge connectivity four and girth at least
eleven force a cycle strictly between $3t/4$ and $t$. No dyadic
exclusion is assumed. In a dyadic-free graph it follows that
if $(1-1/k)t\ge P$ for a power $P<t<2P$, at least two
distinct cycle lengths must occur between those powers.

## The exterior of a longest cycle

Suppose the interval is empty. Take a longest cycle $C$ and
write $g=\lceil t/k\rceil$, so $t\le kg$. Use
[the return argument](README.md#two-kinds-of-return). A path
of length $p$ returning to $C$ with interior off it, using
no cycle edge, has its shorter endpoint distance $d$ on $C$
satisfying
$$
                         d=p\quad\text{or}\quad d\ge g+p.
$$
There cannot be $k$ contacts pairwise farther than $t/k$ on
the circle. A return between points at distance at most $t/k$
has its length uniquely determined. Also $d=p$ for a return
from a tree or a chord would give a cycle of length $2p$,
so is impossible for $2p<H$.

The graph is bridgeless, since on deleting any bridge each
side would have minimum degree at least two. A cyclic component
outside $C$ would have a maximal 2-vertex-connected subgraph
$B$ with at least $k$ degree-two vertices. Indeed the boundary
of $B$ separates a cycle in $B$ from $C$ and its edges leave
different degree-two vertices by cubicity. As in the
[three-contact proof](README.md#no-cyclic-component-outside-a-longest-cycle)
each has a path to $C$ with all these paths disjoint.

We can choose $k$ degree-two vertices in $B$ such that
every pair permits two different path lengths in $B$. If
some two degree-two vertices $a,b$ have constant path length,
repeat the bipolar ordering argument there. It gives two
internally disjoint directed paths of the same length $l$,
with all internal vertices of degree two, from a split $u$
to a merge $v$. Here $2l\ge H$, hence $l\ge k$. Use $a$
and the first $k-1$ internal vertices on one of those paths.
Any two of them on the path are closer along it than halfway
around the cycle. To include $a$, prepend the directed prefix
to $u$ and again take the two cycle arcs. This proves the
claim, which is immediate if no constant pair exists.
Extending to the $k$ corresponding contacts gives differing
returns between every pair, impossible. Thus every component
outside $C$ is a tree.

As before add to each tree the leaves where it attaches to $C$.
There are fewer than $k$ leaves per tree, by the following
elementary fact.

**Tree diameter bound.** In a tree with at least $k$ leaves
and all other vertices of degree three, some $k$ leaves have
pairwise tree distances at most $k+1$.

If the tree has exactly $k$ leaves it has $k-2$ internal
vertices, so every leaf path has length at most $k-1$.
Otherwise root at a leaf and choose a deepest vertex $w$ with
at least $k$ descendant leaves. It is not the root since the
root's neighbor qualifies. The two descending branches have
$a,b<k$ leaves and $a+b\ge k$. Let $h_A,h_B$ be their heights
measured from $w$. A branch with $b$ leaves contains $b-1$
internal vertices, so $h_B\le b$ and likewise $h_A\le a$.
Label the branches so that
$$
                            a-h_A\ge b-h_B .
$$
Take all leaves of the first branch and $m=k-a$ leaves from the
second. In the latter we can take $m$ leaves at distance at most
$m+1+(b-h_B)$ from $w$. Indeed if $m<h_B$, follow a deepest
path and take a leaf off it at each of steps $1,\ldots,m$.
At most $b-h_B$ internal vertices in the entire branch are off
this path. For $m\ge h_B$ any $m$ leaves suffice. Cross distances
are therefore at most $h_A+m+1+b-h_B\le k+1$, while distances
within either branch are at most its number of leaves by the
internal vertex count. This proves the fact.

If an external tree had these $k$ leaves, all their pairwise
returns would have length at most $k+1<H/2$. All the leaves
would be pairwise farther than $t/k$ on $C$, impossible.

## Selecting short returns

Every tree now has at most $k-1$ leaves, so **all** its leaf
distances are at most $k-2$, and any two of its contacts are
at distance at least $g+2$ on $C$. We select some returns at
each vertex of $C$ as follows.

* Use its chord if present.
* Otherwise if its leaf in the external tree has a sibling,
  use the two-edge return to a sibling.
* If neither applies, take two returns, one to a nearest leaf
  in each of the two other branches at its parent. Each
  branch has at least two leaves, and thus at most $k-4$
  leaves. With $b$ leaves in a branch its nearest leaf is at
  distance at most $1+\lfloor\log_2 b\rfloor$ from the parent,
  by binary branching. Hence each selected return has length
  at most $2+\lfloor\log_2 b\rfloor\le 2+b/2\le k/2$.

Thus every selected return has length $p\le k/2$. At every
start the sum of $H-2p$ over its choices is at least $H-4$,
since two choices give at least $2(H-k)>H-4$.

## A periodic ordering bound

Lift the indexing of $C$ periodically to the integers and take
any number $N$ of consecutive starts. For each choice at $i$
write down the pair $(i,j)$ using the unique lift of its end
in $(i,i+t)$. Then
$$
                   i+g+1\le j\le i+t-g-1 .
$$
Sort by the first coordinate, breaking ties by increasing
second coordinate. Equal second coordinates from different
starts are allowed. Periods count occurrences of choices,
without treating them as disjoint paths in the graph.

Consider consecutive members of a **nondecreasing** subsequence
of the second coordinates. Put $d=i'-i$, $e=j'-j$. We claim
$$
                            d+e\ge g+2.                      \tag{1}
$$
This holds if the starts agree, since the ends are distinct
leaves of one tree, at distance at least $g+2$. Likewise if
the ends agree, the starts are distinct leaves of a tree
or at least a full period apart. Otherwise $d,e\ge1$.
If $i'\ge j$ then $d\ge g+1$. If $j'\ge i+t$ then
$e\ge g+1$. It remains to consider just
$$
                        i<i'<j<j'<i+t .
$$
If the two returns use the same tree then $d\ge g+2$.
Otherwise their interiors are disjoint. Their lengths $p,p'$
together with the two complementary arcs give a simple cycle
of length $t-d-e+p+p'$. Thus either $d+e\ge g+p+p'$ or
$d+e=p+p'$. The latter gives a cycle on the two other arcs
of length $2(p+p')\le 2k<H$. This proves (1).

The increments $d+e$ telescope to at most $2N+t$. So the
longest nondecreasing subsequence has length at most
$$
                      1+\frac{2N+t}{g+2}.
$$
Partition the list into at most that many strictly decreasing
subsequences by grouping terms according to the greatest length
of a nondecreasing subsequence ending there.

On a decreasing subsequence any consecutive terms satisfy
$i<i'<j'<j<i+t$. In this direction we claim
$$
                       i'-i+j-j'\ge H-p-p'.                  \tag{2}
$$
For returns with disjoint interiors, the two indicated arcs
and the returns give a simple cycle. If the returns use the
same tree, the two starts are distinct contacts and the two
ends are distinct contacts. Each of these pairs is joined in
the tree by a path of length at most $k-2$. Thus each indicated
arc has length at least $H-(k-2)$ by girth, which also gives (2).

Summing the left side of (2) telescopes to at most $t-2g-2$,
the range of the end minus the start. Consequently the sum
of $H-2p$ over one decreasing subsequence is at most
$t-2g-2+H-2$. Indeed the endpoint adjustment is $H$ minus the
first and last return lengths. This also holds for a singleton.
Using the lower bound per start gives
$$
         N(H-4)\le
         \left(1+\frac{2N+t}{g+2}\right)(t-2g+H-4).
$$
Divide by $N$ and let $N$ tend to infinity, keeping the graph
fixed. The result simplifies to
$$
                             gH\le2t.
$$
This contradicts $t\le kg$ and $H>2k$. All comparisons used
in the ordering argument that needed actual cycles involved
four distinct endpoints within one period.
