# Disjoint exterior balls around the 17-link control

**Theorem (computer-assisted).** Let $G$ be a finite simple graph
containing the [92-vertex control $B$](../../boundary020/four/WORDS.md)
as a subgraph. Suppose $G$ has no simple cycle of length 4, 8, 16,
32, 64 or 128.

* With minimum degree at least three, $G$ has at least **355 vertices**.
* If in addition the 92 vertices of $B$ all have degree exactly three
  in $G$, the bound is **388**. Degrees outside $B$ can be arbitrarily
  large.
* With one possible vertex of degree two and every other degree at
  least three, the bound is **331**.

No minimality is assumed. The proof uses the [two-step estimate](../exterior/README.md)
and the [deficit-two result through 24 vertices](../../boundary017/cuts/README.md).
The latter is an earlier computer-assisted theorem. The bounds
here do not exclude larger completions.

## Where the additional vertices come from

Number $B$ by [seventeen.py](../../boundary020/four/seventeen.py).
Write $T$ for its 58 degree-two vertices, called ports. We will allow
a sample obtained by marking, at each port, at most one neighbor off
$B$, and marking at most two more vertices off $B$ adjacent to this
neighbor. The two-step proof finds such a sample whose union with $B$
has size at least 229, or 234 in the second case. It loses at most
three for the possible degree-two exception.

We prove that **any** such sample leaves at least 126 additional
vertices off $B$, or 154 in the second case. In the third case we
lose at most 21 from the additional count. The argument selects
nine ports
$$
               W=\{28,33,43,48,53,58,63,68,73\}.
$$
A return from $p\in W$ to $q\in B-\{p\}$ is a simple path
with interior off $B$. At length one use only an edge outside
$E(B)$. Distances along $B$ are irrelevant to return length.

**Separation.** Every return between two distinct ports of $W$
has length at least 24. This is checked below. For a shorter
return the certificate gives a path of $B$ between its ends
closing it to a forbidden simple cycle.

For $p\in W$ take $Q_p$ to be the subgraph induced by $p$ and
all vertices off $B$. Let $L_j(p)$ be the set at distance $j$
from $p$ in $Q_p$. Define a radius $r_p$ by starting at 11 and,
for every return of length $d$ from $p$ to $q$, lowering it, if
necessary, to
$$
              \max(0,d-2-\mathbf{1}_{q\in T}).
$$
We use the ball consisting of layers 1 through $r_p$, excluding
$p$ itself. The nine balls are disjoint. A point in two gives a
return of length at most 22 by taking the two paths up to their
first meeting, or deleting repetitions.

If $r_p>0$, no vertex of the ball is adjacent to a vertex of $B$
other than $p$. Such an edge at layer $j$ would give $d\le j+1$
and hence $r_p<j$. Likewise no vertex of the ball can be marked
by a different port $q$, since that would give a return to $q$
of length at most $j+2$. Here a concatenation may repeat
exterior vertices, but deletion of closed portions leaves a simple
return. Thus each ball has at most three marked vertices. Extra
edges to $p$ itself cause no problem.

## A layer bound independent of the control

The following local argument applies in any simple graph without
cycles of length 4, 8 or 16. Suppose the ball of radius $1\le r\le11$
around $p$ has at least one neighbor of $p$, and each vertex
at distance $1,\ldots,r-1$ has degree at least three. No degree
assumption on $p$ beyond the one neighbor is needed. The number
of vertices in layers 1 through $r$ is at least
$$
          b(r)=2r-1+
          \begin{cases}
          0 & 1\le r\le3,\\
          \lfloor(r+1)/4\rfloor & 4\le r\le11.
          \end{cases}
$$

We have $b(11)=24$, so suppose those layers together have at
most 23 vertices. For any $2\le i\le r$, keep all layers
through $i$ and also $p$ if it has at least two neighbors.
This graph is nonempty of order at most 24. Its total deficit
from degree three is at least three by the cited finite result.
All layers before $i$ together with the retained root contribute
at most one. If the root is omitted, just its unique neighbor
can lose a degree. All vertices not on the last layer retain
all other neighbors.

Consequently the last layer has deficit at least two. If only
one vertex contributes, it must have degree one since it has a
parent. Deleting that vertex leaves a nonempty graph of deficit
at most two, again impossible. Hence every layer from the second
onwards has at least two vertices. In a two-vertex layer both
are deficient in this prefix, so if it precedes layer $r$ both
must have children.

Four consecutive layers of size two among layers $2,\ldots,r$
are impossible. Call them $A,B',C,D$ in order. Between each
consecutive pair the edges contain a matching of size two, since
there is no isolated point on either side. They number two or
three, since four give a square. If the middle transition is a
matching, some member of $B'$ has only one parent and one child,
so the two vertices of $B'$ must be adjacent. The same holds for
$C$ by looking at children. These edges with the matching give
a square. If the middle transition has three edges, the vertices
of $B'$ share a child so cannot share a parent. Likewise the
vertices of $C$ share a parent so cannot share a child. Both
outer transitions are matchings. Some member of each middle
layer again has only one parent and child, forcing both internal
edges and the same square.

### The first five layers

We have the baseline of one vertex in the first layer and two
in each later layer. Every four consecutive layers after the
first contain at least one extra vertex. This already suffices
if $r\le3$. For $r\ge4$, if any of the first three layers
has an extra vertex, group the remaining $r-3$ layers into
fours. This gives at least $1+\lfloor(r-3)/4\rfloor$ extra
vertices as needed.

Suppose instead that the first three layer sizes are $1,2,2$,
with vertices $a$, then $b,c$, then $d,e$. Since $b,c$ share
a parent, they cannot have a common child by square exclusion.
Thus the next edges form a matching, say $bd,ce$. Degrees force
$bc$, so $de$ is absent by square exclusion. Each of $d,e$
needs at least two children, and they share at most one. Layer
four has at least three vertices, proving the claim at $r=4$.

For $r\ge5$ we show that layers four and five have at least six
vertices together. Otherwise their sizes are three and two.
Write the children of $d$ as $x,t$ and those of $e$ as $y,t$.
These are exactly the four edges from layer three to layer four.
A vertex $z$ in layer five cannot be adjacent to $t$ and either
of $x,y$ by square exclusion. It also cannot be adjacent to both
$x,y$, since $d,x,z,y,e,c,a,b,d$ would be an eight-cycle.
There are therefore only two edges to layer five. For the three
vertices of layer four to have degree at least three, there must
be at least two edges within that layer. If $xy$ is one of them,
either $xt$ or $yt$ gives a square through $e$ or $d$, respectively.
Otherwise $xt,yt$ give the eight-cycle $d,x,t,y,e,c,a,b,d$.
Both cases are impossible.

Hence for $r\ge5$ the first five layers in this case supply at
least two extra vertices. Grouping the rest into fours gives at
least $2+\lfloor(r-5)/4\rfloor\ge\lfloor(r+1)/4\rfloor$
extra vertices, completing the proof. In particular the eleven
layers occupy at least 24 vertices.

In our application any $p$ with $r_p>0$ has no extra edge within
$B$ and therefore has a neighbor off $B$ by the degree hypothesis.
The layer hypotheses hold in $Q_p$ by the absence of edges back
to other vertices of $B$. Thus put $a(0)=0$ and
$a(r)=\max(0,b(r)-3)$ for $r>0$. Ball $p$ contributes at least
$a(r_p)$ vertices beyond the sample, with $a(11)=21$.
The possible degree-two exception costs at most one ball,
including when it is the center, by disjointness.

## Simultaneous short returns

It remains to bound the sum of the nine penalties $21-a(r_p)$.
For each positive penalty take **one** return attaining the
largest reduction of its radius. It has length at most 13 for
$q\in T$ and at most 12 otherwise. Include all such triples
$(p,q,d)$ as candidates. Also include lengths through 23 for
$q\in W$ to verify separation. At length one omit an existing
edge of $B$, which cannot be a new edge. No restriction on $q$
other than $q\ne p$ is necessary. In the second case of the
theorem we can later restrict to $q\in T$ since other vertices
already have three incidences in $B$.

For each rejected single triple, verify its explicit path in $B$
and that adding $d$ to the path length gives a forbidden power.
This leaves 111 triples, all with $q\notin W$ and $d\le12$.
In particular the separation assertion holds.

**Disjointness of return interiors is forced.** Two chosen returns
with distinct starts that share an interior point give a return
between their starts of length at most $11+11=22$, contrary to
separation. Their ends may nevertheless coincide. For returns
$(p,q,d)$ and $(s,t,e)$ a pair rejection gives two vertex-disjoint
simple paths of $B$ with ends
$$
                    (p,s),(q,t)\quad\text{or}\quad(p,t),(q,s).
$$
When $q=t$ the first choice uses the trivial path at this point.
No other coincidences are possible. The paths and the two returns
form one simple cycle. Check that its length, the sum of the two
path lengths and $d+e$, is forbidden.

On the 111 triples join every pair with different starts except
the rejected pairs. The chosen triples form a clique. Sum the
radius penalties over each clique, including the empty clique.
The check grows cliques in increasing order, intersecting the
remaining indices with the neighbors of the latest choice.
Thus each clique appears once. The upper bounds on loss are
63 in general and 35 when all 92 control vertices are cubic.

| Case | Cliques by size starting at zero | Additional vertices |
|---|---|---:|
| General | 1, 111, 528, 576, 211, 4 | $189-63=126$ |
| Cubic on $B$ | 1, 50, 28 | $189-35=154$ |

The ambient exceptional vertex allows the additional count
$126-21=105$. Adding the sample bounds gives $229+126=355$ in
general, $234+154=388$ for cubic degrees on $B$ and
$226+105=331$ with one degree-two exception.

## Certificate and replay

Run `python3 research/boundary021/reduce/check.py`. The verifier
reads [paths.txt.gz](paths.txt.gz). Each S line gives $p,q,d$ and
one path listed as its vertex count and ordered vertices. Each P
line gives two zero-based route indices in lexicographic order of
the surviving triples, then two paths in the same format. The
verifier checks the original graph edges, distinct vertices,
required disjointness, endpoints and exact totals for all 10,932
single and 4,942 pair rejections. An omitted rejection merely
weakens the test. Of the pairs with distinct starts 528 remain.

Append `--regenerate` to rebuild the entire decompressed certificate
with [generate.cpp](generate.cpp) and compare its bytes before
verification. The generator enumerates simple paths and groups
connectors by the degree-three vertices visited and length after
excluding the other endpoints. The verifier accepts only explicit
paths and checks them independently of that grouping.

## The other placement of the attachments

The theorem also covers the other possible unlabelled shape of a
nonalternating 17-link circuit in a failure of the
[four-position problem](../../boundary020/four/PENDANT.md).
The middle five-ring has two six-ring leaves. Their attachments
are either nonadjacent, as above, or adjacent. The five-ring
can be rotated and reversed. At each unshared block an adjacent
pair can be taken to any ordered adjacent pair by a pentagon
symmetry. At a shared block use a symmetry to match the ordered
center positions $14$. This determines the leaf pair $23$,
and reversing the order of that leaf if necessary matches its
two ends. Additional positions and edges are ignored. Thus these
two 92-vertex subgraphs cover both placements, independently of
orientation.

For adjacent attachments move the second leaf from block 2 to
block 1. The [constructor](adjacent.py) changes only the control
ends at hubs 76, 77, 86 and 91, keeping the two-edge links.
Run `python3 research/boundary021/reduce/adjacent.py --regenerate`
to check [the adjacent certificate](adjacent.txt.gz) and the
[second sample calculation](../exterior/README.md#adjacent-attachments).
The same nine centers work, with 10,935 single and 4,689 pair
rejections. There are 108 surviving triples with 488 compatible
pairs. The clique counts starting with the empty clique are
$1,108,488,576,211,4$ and $1,46,28$ respectively. The losses
again are at most 63 and 35. Thus the general bound stays 355,
the one-exception bound stays 331 and the sample bound of 238
when all vertices of $B$ are cubic gives a total of **392** vertices after adding 154.
