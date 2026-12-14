# Counting all separating pairs by longest terminal length

Use the same [one-deficit minimum and return-bearing subgraph](README.md)
$H$ with terminals $x,y$, 3-connected completion $J=H+xy$,
longest terminal length $D$ and actual return length $t$. Write
$n_2$ for the number of **all** unordered separating vertex
pairs of $H$, including crossing pairs and pairs sharing a pole.
Let $\ell$ be the number of interior reversible-edge layers and
$h_*$ the number of vertices of degree at least four occurring
in separating pairs of $H$. There exists an absolute $c>0$ with
$$
          n_2+(\ell-1)+h_*
             =O\big(D\exp(-c\sqrt{\log D})\big).                 \tag{1}
$$
In particular if $t\le D/6$, **every** longest terminal path
has a bridge with span $\Omega(\exp(c\sqrt{\log D}))$.
The constants and the exponent here may be decreased as needed.
These are written consequences of the [chain theorem](../path/README.md).

## Bounded multiplicity at a pole

Every separating pair avoids $x,y$ and leaves precisely two
components containing $x$ and $y$ respectively. Each pole
touches both sides and is either cubic or quartic. In the
quartic case it sends two edges to each side, by the
[pole restrictions](README.md#the-form-of-every-separating-pair).

Fix a pole $q$. In the connected graph $H-q$, all its partners
are cut vertices separating $x$ from $y$. List them as
$p_1,\ldots,p_k$ in order on a simple terminal path there.
Writing $X_i,Y_i$ for the two components upon also removing
$p_i$, we have $X_i\subseteq X_j$ and $Y_j\subseteq Y_i$
whenever $i<j$. Indeed $p_j$ lies in $Y_i$ and $p_i$ in
$X_j$, as seen on the fixed path. This also forces the same
order on every such path.

If $k\ge5$, both $Y_1\cap X_3$ and $Y_3\cap X_5$ are
nonempty since they contain $p_2,p_4$ respectively. Each
needs a neighbor of $q$. Otherwise its only possible neighbors
outside it in $J$ are its two bounding partners, contrary to
3-connectivity. These two disjoint sets are also disjoint from
$X_1,Y_k$, each of which needs at least one neighbor of $q$
and in the quartic case two. Either way this is impossible.
Thus $k\le4$.

## Ordering a positive fraction

Take a maximal matching in the graph of separating pairs.
It contains at least $n_2/7$ pairs since each selected pair
meets at most six others. Fix two internally vertex-disjoint
simple terminal paths in $H$, available by 2-connectivity.
Each pair meets each path at exactly one pole, as both paths
must meet the pair and their interiors are disjoint.

List the matching in order on the first path. An inversion
on the second path means the pairs cross. Indeed if $S$ comes
before $T$ on the first path and after it on the second,
one pole of $T$ is on each side of $S$, and conversely.
Their poles must be consecutive on the first path. Otherwise
a vertex strictly between them belongs to the intersection of
the right side of $S$ with the left side of $T$. That
intersection has no terminal and at most two external neighbors
even in $J$. Of the poles of $S$ only the one on the left
of $T$ can touch it, and of those of $T$ only the one on
the right of $S$. This contradicts 3-connectivity.

Taking alternate pairs thus gives a list ordered on **both**
paths. For earlier and later pairs, both poles of the earlier
one belong to the left component of the later, and both of
the later to the right component of the earlier. The left
components are nested, and likewise the right components
in reverse. This follows by connectivity on deleting the
opposite pair, as in the single-pole argument.

## Applying the chain theorem

In this ordered list retain the first pair and every third
pair thereafter, writing them as $S_0,\ldots,S_m$. We may
assume $m\ge1$, since otherwise $n_2$ is bounded. Write
$X_i,Y_i$ for the components of $H-S_i$ on the left and
right. For $1\le i\le m$ take the piece induced by
$$
                  S_{i-1}\cup(Y_{i-1}\cap X_i)\cup S_i .
$$
Its interior contains at least four vertices, those of the
two skipped pairs. The nested sides show that successive
pieces intersect exactly in the shared pair of vertices
and all nonsuccessive pieces are disjoint. Edges within a
shared boundary can be omitted from one piece if needed,
since neither path of a linkage can use one.

Both fixed terminal paths restrict between the two pairs to
a linkage. There is no intermediate visit to either pair
since each path uses just one pole of each. No interior
vertex of the piece has a neighbor outside it in $J$.
Consequently, making the four boundary vertices a clique
gives a 3-connected graph. After any two deletions a path
in $J$ between surviving vertices of the piece can be
shortened across its outside excursions by the clique edges.
This argument also covers the optional edge omission.
The [rigidity theorem](../double/README.md) gives at least
two different total linkage lengths in each piece, since
there are at least four interior vertices and $H$ avoids
both four- and eight-cycles.

Let $M$ be the sum of the maximum total linkage lengths
in the pieces. Then $M\le2D$. Indeed simultaneously choose
maximizing linkages and splice at the common pairs. Each
boundary vertex is used exactly once by the two resulting
paths, irrespective of any permutations. Extend them to
$x,y$ along the two fixed paths before $S_0$ and after $S_m$.
Those exterior portions lie on the unused sides, and the two
extensions give simple terminal paths with total length at
least $M$.

By the [chain theorem](../path/README.md) we have
$m=O(M\exp(-c\sqrt{\log M}))$ for some absolute $c>0$.
Since the bounding function is eventually increasing and
$n_2=O(m+1)$, this gives the desired estimate for $n_2$.
Clearly $h_*\le2n_2$. By the
[layer theorem](../../boundary034/rotations/README.md#mandatory-components-and-the-two-edge-cuts)
there are $\ell-1$ nontrivial two-edge cuts. The two left
ends of each are distinct vertices in the corresponding
interior layer. Removing them separates $x,y$ and these
pairs are different for different cuts, so $\ell-1\le n_2$.
This proves (1).

## Consequence for bridges

In the [separator bound](../../boundary035/path/SEPARATORS.md)
the number $s$ of separated marks is at most $h_*+\ell-1$.
Let $a$ be the maximum bridge span on any one longest terminal
path. It is at least two, by the bypass around an interior
path vertex. The actual return cannot close to a dyadic cycle,
so
$$
                   D-3t<108a^2+48a(s+1).
$$
If $t\le D/6$, either $a>\sqrt{D/432}$ or
$a>D/(192(s+1))$. Both imply the stated lower bound by (1).
Long bridges themselves remain possible under this argument.

## Removing the minimality assumption for separated marks

The **bridge bound** has a more general form. Let $J$ be any
finite simple 3-connected graph with cubic endpoints of an edge
$xy$. Suppose $H=J-xy$ is nonbipartite, and $H$ together with
a simple return of length $t\le D/6$ is dyadic-free. The return
uses no edge of $H$ and meets $H$ just at $x,y$. Then the same
bridge bound holds for every longest terminal path. This
includes a 3-connected dyadic-free graph with $xy$ itself as
the return when the nonbipartite condition holds.

Indeed take a maximal matching of size $k$ in the graph of
separating pairs. The ordering and chain arguments above
do not require minimality or any internal degree bound, so
$k=O(D\exp(-c\sqrt{\log D}))$. Every pair meets the set of
$2k$ matched poles by maximality. In particular $\ell-1\le2k$
since the pairs injected from cuts are vertex-disjoint.

Assign every pole a representative index on the longest path,
its own index when on the path and otherwise any one attachment
of its bridge. Use the representative chosen for the separator
mark at any high pole. The representatives of the two vertices
of a separating pair differ by at most $a$, by the
[bypass argument](README.md#a-boost-at-any-separating-pair),
which uses only 2-connectivity, the two sides of the pair and
the bridge span bound. Thus each high-pole mark lies within
$a$ of one of the $2k$ representatives of matched poles.
An interval of width $2a$ contains at most three indices
separated by at least $a$. We conclude $s\le6k+2k$ even
without bounding the total number of high poles. This is
enough for the preceding bridge argument.

The mark count itself only requires $H$ to be dyadic-free.
In particular, without any return, the distance estimate
$d\le D/3+8a(s+1)$ shows that $d\le D/3+o(D)$ along any
such family with $D\to\infty$ and $a=o(\exp(c\sqrt{\log D}))$.
