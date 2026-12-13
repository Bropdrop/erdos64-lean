# Counting incompatible occurrences on shortest cycles

Work in a **finite simple cubic graph** of girth $g=P+2$, where
$P\ge8$ is a power of two. Assume there is neither a simple
$2P$-cycle nor a simple $4P$-cycle. Write $n$ for the order.
A turn is an unordered pair of distinct edges at a vertex.
The following results need no partition, bipartiteness or upper
bound on $n$.

1. At **girth ten**, at least $n/21$ of the $3n$ turns belong
   to no ten-cycle. In particular if all turns occur on ten-cycles
   then the graph contains a simple **16- or 32-cycle**.
2. At **every** girth above, take any nonnegative weights on the
   shortest cycles, with positive total weight through every turn.
   Some turn has **more than three times** the weight of another.
   In particular no subfamily covers every turn between one and
   three times.

The second assertion has a local strengthening. At some vertex the
largest and smallest of its three turn weights differ by a factor
strictly greater than three. These are written results using the
[five-edge obstruction](../boundary022/general/FIVE.md) and its
[25 symbolic witnesses](../boundary022/general/five.py).

## Counting on the edges

Choose a family of shortest cycles, called faces, with positive
weights. Omit zero weights. Let $m_t$ be the total weight through
turn $t$ and $S=\sum_t m_t$, so $S$ is $g$ times the total face
weight. For each edge $e$ form the two-by-two table of weights
through $e$. Rows are the two turns using $e$ at one end and columns
the two at the other. A face through $e$ is compatible there if the
opposite corner of its entry is positive. By [clean contact](../boundary022/general/CONTACTS.md)
this is equivalent to having another face meeting it just in $e$
and its endpoints.

When all rows and columns are nonempty, the only possible
incompatibility is the corner $x$ in a table which, up to relabeling,
has the form
$$
                     \begin{pmatrix} x & y \\ z & 0 \end{pmatrix},
                     \qquad x,y,z>0 .
$$
Call this a bad entry. Write $B$ for the sum of all such $x$,
once per table, even if some tables have empty rows or columns.

At each end of such an edge draw an arrow between the two turns
using it, from the one containing the bad entry to the other.
For a row arrow the weights of tail and head are $x+y,z$ and
for the column arrow they are $x+z,y$. Thus
$$
             2B=\sum_{a\to b}(m_a-m_b).                         \tag{1}
$$
A turn can be the tail of **at most one** arrow. Two different
continuations across one of its edges force a unique continuation
across the other, by the [path argument](../boundary022/general/README.md).
There is at most one arrow per pair of turns at a vertex, since
they have only one common edge.

## Any weights and full coverage

Assume $m_t>0$ for every turn. All tables have nonempty rows
and columns. The proof of the [five-edge obstruction](../boundary022/general/FIVE.md)
applies to the positive-weight family. In particular two consecutive
compatible edges of a face give a clean triple at their common
vertex. One uses matchings in the three incident tables and the
forced continuation on each turn, all relative to this family.

On a face, write 1 for a compatible edge and 0 otherwise. The
cyclic word avoids $00$ and $11{*}11$ where the star denotes
either bit. Hence the runs of ones between consecutive zeros
have length at most four, and two neighboring runs cannot both
have length at least two. Their mean length is at most $5/2$.
Each face therefore contributes at least $\lceil 2g/7\rceil$
bad entries counted before weighting. Since powers of two modulo
seven are $1,2,4$, we have $7\nmid g$. Thus
$$
                    2B\ge\frac{2\lceil2g/7\rceil}{g} S
                       >\frac47 S.                            \tag{2}
$$

Suppose at every vertex the largest turn weight is at most three
times the smallest. Rescale locally to put all three weights in
$[1,3]$. With one arrow or a directed two-edge path, the sum of
the differences in (1) is at most $2/5$ of the sum of the three
weights, attained at $3,1,1$. With two arrows aimed at the same
turn of weight $c$, the other two weights satisfy $a+b\le6c$, so
$$
             a+b-2c\le\tfrac47(a+b+c).
$$
Three arrows form a directed triangle with sum zero. This exhausts
all possibilities, including the empty case. The estimates are
homogeneous, so summing in the original scale contradicts (2).

## Girth ten with missing turns

Use **all** ten-cycles, each of weight one. Let $U$ be the number
of turns on no face. The following facts about multiplicities
are useful.

* At most two faces contain a fixed path of five edges. Each
  complementary path has five edges. Two different complements
  cannot share an internal vertex by girth ten, and there are
  only two possible first edges.
* A fixed covered turn has at least one continuation forced, so
  all its faces share a three-edge path. We prove $m_t\le5$
  below.
* For a bad entry both adjacent turns branch across the edge
  of its table. The other continuation of each turn is forced.
  All faces in this entry thus share a path of **five** edges.
  Consequently $x\le2$.

### At most five faces through a turn

Fix a three-edge path with endpoints $a,b$. On each face containing
it, the complementary path has seven edges. Grow a tree of its
first three steps from $a$, over all such faces, and another tree
of the last three steps from $b$ in reverse. These really are trees.
Different short paths from one root to the same vertex would give
a cycle of length at most six. The two trees are disjoint since
a meeting would give a simple exterior return of length at most
six, contradicting girth ten with the original three-edge path.
Only the roots are on that path. Each tree has at most two children
per vertex. Each face supplies one middle edge joining leaves at
depth three in the two trees.

For two different faces let $i,j$ be the lengths of their common
prefix and common reversed suffix in the two trees. Then $i+j\le2$.
Otherwise the faces would share a path of at least six edges,
and the remaining arcs would contain a cycle of length at most
eight. In particular all used leaves on each side are distinct.

Suppose there are $m\ge6$ such faces. In each tree at most
four parents at depth two support the $m$ leaves. At least
$2(m-4)$ leaves have a sibling. Since $4(m-4)>m$, some middle
edge $e$ has siblings at **both** ends. Let $f$ use the sibling
on the $a$ side and $d$ the sibling on the $b$ side. They are
different by $i+j\le2$. Moreover $f$ uses the opposite first
branch to $e$ at $b$, and $d$ the opposite first branch at $a$.

Go from $a$ to the leaf of $d$, cross $d$, follow the sibling
path to $e$, cross $e$, follow the other sibling path to $f$,
cross $f$ and ascend to $b$. Close on the original path. The
two branches used on each side ensure that the root path avoids
the sibling path. Thus this is a simple cycle of length
$3+1+2+1+2+1+3+3=16$, a contradiction.

For sharpness of this local test, [five.py](five.py) checks a
26-vertex example with five such faces and no 16-cycle. The
example has vertices of degree two.

### Lost contacts on each face

Mark every incompatible edge on a face. In addition, wherever
two consecutive edges are compatible but their common vertex
admits no clean triple with this face, mark one of those two edges.
In the cyclic word of unmarked positions there is no pattern
$11{*}11$ by the five-edge obstruction. At least four positions
are marked. Otherwise add marks up to three, which preserves
avoidance. The three runs of unmarked positions, possibly empty,
have length at most four. Any two of them are neighbors in
cyclic order, so at most one has length greater than one.
This gives at most six unmarked positions instead of seven.

Besides the $B$ bad occurrences, count the following charges.
Choose just one recipient for each charge. Let $M_v$ count charges
to missing turns centered at $v$.

* The incompatible entries in tables with no empty row or column
  account for $B$. Charge any other incompatible occurrence to a
  missing turn $x,v,y$ giving an empty row or column on its edge.
  Such an occurrence uses $vx$ or $vy$. All faces using $vx$
  must use the same other edge at $v$, so there are at most five.
  The same bound applies to $vy$.
* For the additional marks, the two compatible edges at a vertex
  give matchings containing the specified transitions. If the
  table of the third edge has a matching as well, the simultaneous
  choice lemma produces a clean triple. Both turns on that third
  edge at this vertex occur by compatibility of the original two.
  Thus the missing matching requires a missing turn at the other
  end of the third edge. Charge to such a turn $x,v,y$. The marked
  face then passes through $x$ avoiding $xv$, or through $y$
  avoiding $yv$. These are two fixed turns with at most five faces
  each.

There are at most twenty charges per missing turn. We will use
the dependence between their two kinds. Counting marks gives
$$
                  4S\le10 B+10\sum_v M_v.                     \tag{3}
$$

### Combining the counts

Let $H$ be the sum of $m_t-1$ over the **heads** of all arrows,
counted with multiplicity, plus the sum of $m_t-1$ over all
covered turns that are not tails. This is nonnegative. A tail has
weight $x$ plus the weight of the head at the *opposite* end of
the same graph edge. Summing over all tails thus gives
$$
                      S=3n-U+2B+H.                            \tag{4}
$$
Here $3n-U$ counts one per covered turn, and $2B$ counts the
two copies of each bad entry. Tails are counted only once.

Write $X_v$ for the sum of $x$ at the arrow tails at vertex $v$,
$H_v$ for the terms of $H$ at $v$, and $k_v$ for the number of
missing turns there. Thus $\sum_v X_v=2B$. We claim
$$
                  X_v-4H_v+10M_v\le4+164k_v.                  \tag{5}
$$

First $X_v-4H_v\le4$. With at most two arrows we have $X_v\le4$.
With three arrows every turn is a head once and a tail once.
Then $H_v\ge X_v$ since the other entry at each tail is at
least one. This proves (5) for $k_v=0$. For $k_v\ge2$ at most
one turn at $v$ is covered. There are at most five faces through
$v$, each able to contribute at most two incompatible occurrences
there. Additional charges come from at most five faces at each
of the three neighbors. Thus $M_v\le25$ and (5) holds.

Suppose $k_v=1$, with missing turn $x,v,y$. Let $a,b\le5$
be the numbers of faces using $vx,vy$ respectively. If additional
charges come from at most one of $x,y$, then $M_v\le a+b+5\le15$,
which suffices. Otherwise both turns at $x$ involving $xv$ occur,
and both turns at $y$ involving $yv$ occur, by the compatibility
needed for these charges. All faces using $vx$ have the same
turn at $v$, so that turn branches across $vx$. The other
covered turn at $v$ branches across $vy$. Neither can be an
arrow tail, since each branches only across an edge with a
deficient table. Thus $X_v=0$, $H_v\ge a+b-2$ and
$$
      X_v-4H_v+10M_v\le -4(a+b-2)+10(a+b+10)
                      =6(a+b)+108\le168.
$$
This finishes (5). Inserting (4) in (3) and then summing (5) gives
$$
       12n-4U\le 2B-4H+10\sum_v M_v\le4n+164U,
       \qquad U\ge n/21.
$$
This proves the first assertion.

## What remains

In a cubic [one-deficit minimum](../../docs/TERMINAL_SELECTION.md)
of girth ten, each of these missed turns must lie on cycles of
lengths $Q+2$ and $R+1$ for powers of two $Q,R\ge16$ by the
[two replacements](../boundary022/README.md). This gives both
paths at the same turn, even in the presence of many eleven-cycles.
It does not make their interiors disjoint or force $Q=R$.
Larger girths permit more complements to a five-edge path.
Neither full turn coverage nor cubicity follows from the general
minimum degree hypothesis.
