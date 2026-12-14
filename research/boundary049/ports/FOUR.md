# Three children always pass the rooted test

We prove the [rooted test](../packing/BRANCHING.md) for three
children with arbitrary residual vertices. Thus the bounded
failing type in that result must have **at least four children**.

More generally let $G$ be a loopless multigraph with two to
four marked vertices, each of degree four, and with unmarked
degrees at most three. Suppose every cut separating marks has
size at least four. At one mark $t$ prescribe two or four
incidences and a matching on those incidences. Then a closed
trail through all marks can use exactly those incidences at
$t$, traversing the prescribed turns there.

For two or three marks this follows from the
[binary proof](../../boundary048/four/NESTED.md#contraction-and-routing-rules).
Indeed its sole ambient input for the quotient is the
four-edge cut bound between marks. The other marks here
are free to use all possible pairings. For two incidences
close its trail at $t$. For four take a pairing different
from the prescribed one before closing.

## Reduction to two graphs

For four marks induct on the number of vertices, then the
number of edges. Discard unmarked vertices of degree at most
one and suppress unmarked vertices of degree two, deleting
loops produced. The cut bound persists by placing the omitted
vertex with a majority of its neighbors, so no mark can lose
degree. Trails lift by subdivision.

Split at any cut of size four separating marks with at least
two vertices per side. On each side contract the opposite
side to a fresh mark. The cut bound lifts and both orders
decrease. First solve on the side of $t$. At the fresh mark,
cut its trail into outside segments specifying a matching
on the used incidences of the cut. Solve on the other side
with that prescription at its own fresh mark. Replace the
turns there by the corresponding outside segments, retaining
each cut edge just once. This gives one trail and reversals
preserve all turns at $t$.

An edge between unmarked vertices can now be deleted, since
any cut of size four separating marks and using that edge
would permit such a split. Thus the remaining unmarked
vertices are independent and cubic. Each sees three distinct
marks, since a double attachment to a mark would give a
separating cut of size at most three around the two vertices.
Record these stars as triples and call edges between marks
direct.

For marks $i,j$ let $p_{ij}$ count direct edges between them
and $a_{ij}$ count triples containing both. Place the centers
on the majority side in the partition of marks into this
pair and its complement. By the split reduction,
$$
                       8-2p_{ij}-a_{ij}\ge5.
$$
In particular direct edges are simple. The number of triples
is even and at most four by the degree sum 16, and cannot
be zero since eight direct edges are impossible.

* With two triples the direct graph is $K_4-xy$. The two
  triples must each contain $x,y$ by degrees. They are
  $xyz,xyw$.
* With four triples there are two direct edges. For each
  mark the number of triples omitting it equals its direct
  degree. A matching of direct edges is impossible, since
  two triples would then contain both ends of a direct
  edge. Thus the direct edges are $xy,yz$. The four triples
  are $xzw,xzw,yzw,xyw$.

## Explicit trails

In each graph the marks are $x,y,z,w$. Name the centers
$A,B$ or $A,B,C,D$ in the order of triples just displayed.
In the first graph $x,y$ are interchangeable and $z,w$
are interchangeable, with centers relabelled accordingly.
In the second $x,z$ are interchangeable. Hence the five
rows below exhaust the possible roots up to symmetry.

Each string is a vertex sequence of a closed trail. In each
row the six strings before the bar visit the indicated root
just at the ends. Their pairs of neighbors there run through
all pairs in lexicographic order with capitals first. After
the bar the two strings visit the root twice cyclically.
Their **inside** pairings, read from the neighbors at the
ends of each of the two root-to-root segments, differ.
Hence one differs from any prescribed outside turns. Joining
its segments by those prescribed turns gives a single trail.
Adjacency, lack of repeated edges and visits to all four
lowercase letters can be checked directly in each string.

```text
        two selected incidences                               | four selected
I   x   xAyzwBx  xwyzAx   xzwyAx   xwzyBx   xzywBx   xzywx   | xzwxAyBx    xzyAxwBx
I   z   zwxByAz  zxwyAz   zywxAz   zxAywz   zyAxwz   zxwyz   | zxAzywz     zxwzyAz
II  x   xAzyCwBx xAzyCwDx xyzBwAx  xBzyCwDx xyzAwBx  xyzAwDx | xyzAxBwDx   xyzBxAwDx
II  y   yCzAxBwDy yxAzBwCy yzAxBwCy yxAzBwDy yzAxBwDy yxAwBzy | yxAzyCwDy   yxAwDyzCy
II  w   wAxyzBw  wAxyzCw  wAzyxDw  wBxyzCw  wBzyxDw  wCzyxDw | wAxBwCzyDw  wAzyCwBxDw
```
