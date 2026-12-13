# Linearly many disjoint bounded subdivisions of the complete graph on four vertices

**Theorem.** There are absolute constants $\eta>0$ and an
integer $s$ such that the following holds for every nonempty
finite simple graph $R$ on $n$ vertices. Assume

* no simple cycle has length $2^k$ for $k\ge2$, and
* at most $\eta n$ vertices have degree less than three.

Then every vertex set meeting all subdivisions of $K_4$
of order at most $s$ has size greater than $\eta n$.
In particular $R$ has more than $\eta n/s$ pairwise
vertex-disjoint such subdivisions, by taking a maximal
packing. These are actual subgraphs. They need not be
induced, and the six edge paths may have different lengths.

Thus even the alternative of many bounded cycles with
no local interaction is too weak to describe a counterexample.
Each packed subgraph has four distinct branch vertices,
with six pairwise internally disjoint paths joining all six
pairs and meeting the branch set only at their ends. The
packing alone gives no prescribed connections **between**
different subdivisions, nor a dyadic length among the cycles
within one. In particular this does not settle Erdős 64.

This is a computer-assisted proof for unbounded graph order
and degree. The [finite calculation](PROFILES.md) has a
self-contained [Python verifier](check.py). The remaining
argument is written mathematics. We use the same published
Liu–Montgomery high average degree theorem and acknowledge the
earlier work of Nostos on short cycles as in the
[packet 041 account](../../boundary041/recursive/UNIVERSAL.md#relation-to-earlier-results).
The lift from a short subdivision to a simple cycle is never
assumed to preserve any length.

## The charge at a deleted set

Throughout let $R$ have no dyadic cycle. Use the
[fixed length count](../../boundary041/recursive/UNIVERSAL.md#two-counting-facts)
with its absolute constant $d$. For any set $X$ and any
one length $2,4,8,16$, at most $d|X|$ paths of that length
between distinct ends in $X$ can have pairwise disjoint
interiors outside $X$. The same proof includes 16. Equal
unordered ends would already give a dyadic cycle. The
graph of end pairs is dyadic-free by lifting a cycle with
the uniform power factor. Its edge bound follows from
Liu and Montgomery, [Corollary 1.3](https://arxiv.org/abs/2010.15802v2).

**First fact.** Let $U$ be disjoint from $X$, have all
outside neighbors in $X$, and have all its vertices of
degree at least three in $R$. If $F=R[U]$ contains no
subdivision of $K_4$, then
$$
                             |U|\le C|X|                     \tag{1}
$$
for an absolute $C$.

In $F$ call vertices of degree two low. Each sees a vertex
of $X$. The vertices of degree below two number at most
$d|X|$ by the length-two count. Include all of these in
$Z_0$. For each length in $E=\{2,6,14\}$ choose separately
an inclusion-maximal vertex-disjoint family of simple paths
between low vertices in $F$. Include all their vertices in
$Z_0$. Extending both ends by edges to $X$ gives lengths
$4,8,16$ with disjoint interiors in each family. The ends
in $X$ are distinct because equal ends give a dyadic
cycle. Thus $|Z_0|=O(|X|)$. No path of a length in $E$
between low vertices avoids $Z_0$.

For $i=0,1$ obtain $Z_{i+1}$ from $Z_i$ as follows.
For each length in $H=\{1,3,7,15\}$ take separately an
inclusion-maximal family of simple paths from $Z_i$ to a
low vertex, having all vertices except the start outside
$Z_i$ and disjoint between paths except for allowed
common starts. Add their vertices to $Z_{i+1}$ together
with all of $Z_i$. Each path extends at the low end by
one edge to $X$. Apply the fixed length count on
$X\cup Z_i$ to each family. It follows that
$|Z_{i+1}|=O(|X|)$, and that no path of a length in $H$
from $Z_i$ to a low vertex can have all vertices after
its start outside $Z_{i+1}$. These are exactly the
[profile restrictions](PROFILES.md).

We now count the vertices of $F$ using the usual
block-cut forest, with a node for each block and a node
for each cut vertex, joined by incidence. Count bridges
as blocks and handle isolated vertices separately, since
they lie in $Z_0$. Mark a cut node if its vertex belongs
to $Z_2$, and a block node if its block contains a
noncut vertex of $Z_2$. There are $O(|X|)$ such marks.
Every block node of degree zero or one must be marked.
For a bridge this follows from its endpoint of degree
one in $F$. In a nontrivial block choose as root its
only cut vertex, or any vertex if there is none.
[Conclusion 1](PROFILES.md#closure-and-rooted-blocks)
rules out the block if there is no other special vertex.
Cut nodes already have degree at least two.

By the forest degree sum, the number and degree sum of
nodes of degree at least three are $O(|X|)$. Mark these
nodes as well. The remaining paths of degree-two nodes
number $O(|X|)$ since each touches a mark. Each such path
has bounded length. Indeed drop the first and last block
nodes on the path if present to ensure that both cut
vertices of every remaining block are unmarked. Any
remaining successive blocks satisfy
[conclusion 3](PROFILES.md#a-chain-of-blocks). They have
no other attachments along their interiors and avoid
$Z_2$, so at most seven remain. Thus the forest has
$O(|X|)$ nodes and edges.

In a nontrivial block with $k$ special vertices, meaning
its cut vertices and members of $Z_2$, the order is
$O(1+k)$ by [conclusion 2](PROFILES.md#a-linear-bound-for-a-block-with-special-vertices).
The sum of these $k$ over the blocks is at most the
number of forest edges plus $|Z_2|$, since noncut vertices
belong to just one block. Bridges cost two vertices each.
This proves (1).

## A path out of a small side at a cut vertex

**Second fact.** Let $F$ be induced in $R$ and disjoint
from a set $X$ containing all its outside neighbors.
Every vertex of $F$ has degree at least three in $R$.
Let $P$ be a component of $F-v$ touching $v$. If
$F[P\cup\{v\}]$ contains no subdivision of $K_4$, then
there is a simple path of length $2,4,8$ or $16$ between
two distinct vertices of $X$ with interior in $P\cup\{v\}$.

If a vertex of $P$ sees two neighbors in $X$ we are done.
Otherwise mark each vertex of $P$ seeing $X$. Let $T=P$
if $v$ has just one edge to $P$, and $T=P\cup\{v\}$
otherwise. Count the degrees in $F[T]$ with an extra unit
at each marked vertex. With these counts the total
shortfall from three is at most one, either at the vertex
losing its edge to $v$ or at $v$ itself. In particular
$F[T]$ cannot be a singleton or a single edge.

We claim that two marked vertices have a simple path of
length $2,6$ or $14$ in $F[T]$. Indeed, except for at most
one vertex, all vertices have degree at least two there
and every degree-two vertex is marked. If there is just one
block choose the possible exception as root, choosing any
root if there is none. Otherwise choose a leaf block whose
noncut vertices contain no exception, possible since there
are at least two leaf blocks. Its unique cut vertex is the
root, and it cannot be a bridge because its leaf endpoint
would be an exception. In the chosen block apply the
[unrestricted rooted calculation](PROFILES.md#closure-and-rooted-blocks).
The two nonroot degree-two vertices supplied are marked.
Extending their path by the two edges to $X$ proves the
claim of the second fact, since a coincidence of ends in
$X$ would give a dyadic cycle.

## Applying the local expansion proof

We give the precise changes to the
[general short even-cycle proof](../../boundary041/recursive/UNIVERSAL.md).
In that proof replace the object to be hit by a subdivision
of $K_4$ of order at most $s$, starting from a set of at most
$\eta n$ vertices hitting them all. Take $C$ from (1).

1. Use the same [local cuts](../../boundary041/recursive/UNIVERSAL.md#cutting-by-expansion-at-the-size-of-the-small-side).
   Every set-aside component has order at most $s$ and
   therefore has no $K_4$ subdivision. Their union satisfies
   (1), giving the same estimate (2) there. This argument
   allows the same deletion of high-degree vertices at
   a constant threshold $\Delta$.
2. The [unit construction](../../boundary041/recursive/UNIVERSAL.md#a-failed-construction-inside-each-component)
   uses only dyadic exclusion, the expansion and degree
   assumptions in the retained parts, and the loss flags.
   All remain valid. In the
   [flag count](../../boundary041/recursive/UNIVERSAL.md#short-sides-and-the-total-number-of-flags),
   each undamaged small side with its root has order at
   most $b+1$, for the same constant $b=b(a)$ there.
   For $s>b+1$ these graphs avoid a $K_4$ subdivision.
   Use the second fact to charge each maximal set to the
   common exterior $Y$. This costs at most $4d|Y|$
   instead of $2d|Y|$. All other counts are unchanged,
   so estimate (3) there holds with a different absolute
   $C_1$ independent of $\Delta$.
3. Apply the same [connected cover of flags](../../boundary041/recursive/STEINER.md)
   and [shell cuts](../../boundary041/recursive/UNIVERSAL.md#a-forest-of-short-replacements).
   The torso now remaining is a forest. Each remaining
   omitted component has order at most $b$ and has at most
   two torso neighbors, adjacent in that forest if both
   survive. Take $s>2+\Delta b$, allowed because $s$ is
   chosen after $\Delta$.

Here is the final projection argument for this new object.
Any 2-connected subgraph of the remaining graph meets at
most two surviving torso vertices. In fact all its torso
vertices must be in one tree, since paths project to walks
there by replacing excursions into omitted components.
If the smallest subtree joining these vertices has at least
two edges, deleting an internal vertex of it separates
two of them, again by projection. This is impossible even
if the deleted vertex was outside the 2-connected subgraph.
Thus there is at most a single torso edge involved.
A subgraph with no torso vertex lies in one omitted component.
If both ends of a torso edge occur, every omitted component
it uses must have both ends as neighbors since a sole
neighbor would be a cut vertex in the subgraph. With just
one torso vertex all the other vertices of a 2-connected
subgraph must lie in one omitted component. In particular
any subdivision of $K_4$, which is 2-connected, would have
order at most $2+\Delta b$ by the physical degree bound
and the size of the omitted components. This contradicts
the initial hitting set.

Consequently the final surviving graph contains no
subdivision of $K_4$. It has all outside neighbors among
the final deletions, and every surviving vertex had degree
at least three in $R$. Apply (1) to it. The
[final choice of constants and contradiction](../../boundary041/recursive/UNIVERSAL.md#the-contradiction)
are exactly as before, with the new $C,C_1$ and the last
lower bound on $s$. This proves the packing theorem.

## Ordered passages

For 2-connected graphs of bounded degree the
[depth-first search argument](CHAINS.md) forces many of
these subdivisions onto single paths with independent
changes at distinct ports. The [cost control](CONTROL.md)
shows why even high girth and 2-connectivity alone do not
suffice to make the average cost per visit uniformly bounded.
