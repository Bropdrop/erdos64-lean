# A short cycle avoiding one vertex in a cubic plane graph

**Theorem.** Let $Q$ be a finite simple 3-connected cubic planar graph
other than $K_4$. Suppose no three edges separate two parts each
containing at least two vertices. For **every** specified vertex $v$,
the graph $Q-v$ has a simple cycle of length 4, 8 or 16.

Equivalently it suffices here that every three-edge cut isolates one
vertex. In a 3-connected cubic graph the shores of such a cut are
connected, and for a shore of order $a$ its number of edges is
$(3a-3)/2$. Thus any shore of order greater than one contains a cycle.
The exclusion of $K_4$ is necessary since deleting a vertex leaves a
triangle. The proof below is by hand.

## The dual and its small patches

Use a sphere embedding and its dual triangulation $D$. For clarity,
3-connectivity precludes edge cuts of size at most two. A loop or two
parallel edges in the dual would give such a cut by the Jordan curve
theorem. The faces of $D$ are triangles by cubicity. Each three-cycle
of $D$ is facial, since otherwise it separates two sets of at least
two faces and gives a forbidden three-edge cut in $Q$. In particular
$D$ has minimum degree at least four. A degree-three vertex would
have a triangle of neighbors separating it from the rest, unless
$D=K_4$. Also the neighbors of each vertex induce a chordless cycle
in their circular order. A chord would give a nonfacial triangle.

Let $B$ be the three vertices of the face corresponding to $v$. Call
the remaining vertices interior. Suppose the theorem fails. We will
only use cuts of $D$ with one shore $X$ entirely interior.

If both shores are nonempty and connected, the edges dual to the cut
give one simple cycle in $Q-v$. Indeed each triangular face meets
zero or two cut edges, and the face on $B$ meets none. Hence the dual
edges form disjoint simple cycles. Any one of them separates the
sphere and so its crossed edges disconnect $D$. The full cut is
inclusion-minimal by connectedness of both shores. Thus there is
only one cycle and its length is
$$
                     \sum_{x\in X} d(x)-2|E(D[X])|,             \tag{1}
$$
where $d$ denotes degree in $D$.

We use $X$ inducing either a tree or a fan consisting of a center
and a proper consecutive run of two or more of its neighbors.
In the latter case the graph is exactly the rim path together with
all spokes, by chordlessness. The triangular faces on these vertices
fill a closed disk. In either case the other shore is connected.
Indeed the sphere minus the tree or closed disk is connected.
Join points near any two surviving vertices by a curve in this
complement, avoiding vertices and crossing edges transversely
finitely often. Every visited face has a surviving vertex since all
faces on $X$ were included, and every crossed edge has a surviving
endpoint since the patch was induced. Inside each triangular face
its surviving vertices are adjacent or equal, giving a walk between
the two vertices in the other shore.

By (1) for a single vertex, no interior degree is 4 or 8. Two
adjacent interior vertices of degree five are impossible, by (1)
on their edge. We call degree-five vertices pentagons and degree-six
vertices hexagons, referring to their corresponding faces of $Q$.

## The hexagon constraints

Consider an interior hexagon with only interior neighbors. Write the
cyclic list of their degrees minus four as a word of length six.
Its letters lie in
$$
                        \{1,2,3,5,6,7,\ldots\}.
$$
The following three restrictions suffice.

1. Two consecutive ones are forbidden by the adjacent pentagon test.
2. Two nonconsecutive positions cannot sum to six. These two vertices
   and the hexagon induce a three-vertex path, hence would give length
   $6+(4+4+6)-4=16$ by (1).
3. No proper consecutive window of the word sums to eight. For a run
   of $j$ neighbors and the center there are $2j-1$ induced edges,
   so (1) gives eight plus the sum of the $j$ letters. This also
   holds for a single neighbor.

The following payment rule supplies the local estimate needed below.
For each letter 5 pay one unit, for each letter at least 6 pay two,
and pay one extra for such a letter flanked by ones. Other letters
pay nothing. **The total is at least the number $t$ of ones.**

To prove this assume $t>0$. We have $t\le3$. If any letter is at
least 6, its payment suffices, since for $t=3$ the ones alternate.
A letter 5 must be next to every one by restriction 2. This excludes
$t=3$, and if $t=1$ the payment suffices. For $t=2$ the pattern
$1,5,1$ occurs and we can assume no second 5. Neither outer neighbor
of that pattern can be 2 by restriction 3. Neither can be 1. Thus
both are 3, contradicting restriction 2.

Only 1, 2 and 3 remain. At most two threes occur, and two must be
consecutive. In that case either a neighboring 2 gives a window
$2,3,3$ or its reverse, or $1,3,3,1$ occurs. With no three, if $t=1$
take four consecutive twos. For $t=2$ the sum is ten, so omit a two.
For $t=3$ the sum is nine, so omit a one. Each gives the forbidden
window of sum eight.

With exactly one three, if $t=3$ the sum is ten and we omit a two.
Otherwise consider the linear run of five positions excluding the
three. If $t=1$ this run contains two consecutive twos. If $t=2$
there is a consecutive pair containing exactly one one. In either
case omit that pair, leaving a consecutive window with letters
$1,2,2,3$ in some order. Its sum is eight, completing the proof.

## The charge balance

Use units of one fifth. Each interior vertex starts with $5(d-6)$
units. Supply five additional units at its interior end for every
edge from $B$ to the interior. The total is exactly zero, since
Euler's formula gives $\sum_D(6-d)=12$ and there are
$\sum_{x\in B}d(x)-6$ such edges. Only interior vertices now
participate in transfers.

* A vertex of degree at least seven pays one to each neighboring
  pentagon. To each neighboring hexagon it pays zero at degree seven,
  one at degree nine, and two at degree at least ten. In the last
  case it pays one extra if the two facial triangles incident to
  this edge both have interior pentagons as their third vertices.
* Each hexagon pays one to each neighboring pentagon.

A vertex of degree seven has at most three interior pentagons among
its neighbors because they cannot be consecutive. At degree nine it
pays at most nine. Both bounds are within budget. At degree $d\ge10$
charge each extra unit to the interior pentagon immediately preceding
the relevant hexagon in the circular order. These pentagons are
distinct, so the total paid is at most $2d\le5(d-6)$.

A hexagon with a boundary neighbor gets at least five and pays at
most three. With no boundary neighbor the hexagon estimate supplies
its payment, since the two flanking letters of a neighbor correspond
to the two incident triangles on that edge. Each interior pentagon
without a boundary neighbor receives one from each neighbor, since
all five have degree at least six. One boundary neighbor alone would
also cover its entire deficit.

Thus every final charge is nonnegative. There is strict surplus.
Take the third vertex of the other face at an edge of the triangle
on $B$. It is interior and receives ten boundary units. At degree
five or six this more than suffices. At higher degree even the
initial budget already covers its payments. This contradicts zero
total and proves the theorem.

## Two prescribed vertices on one face

The same theorem holds after deleting **any two distinct vertices on
a common face**. This includes any two vertices at distance at most
two, since at a cubic vertex any two incident edges share a face.
The unrestricted two-vertex assertion fails on a cube, where deleting
opposite vertices leaves just a six-cycle.

In $D$ take $B$ to be the union of the two corresponding facial
triangles. They share an edge or exactly one vertex. Write
$b=|B|$, $m=|E(D[B])|$, let $f$ count the all-$B$ triangles, and
let $e$ count edges from $B$ to the interior. All patch arguments
and transfers among interior vertices still apply. Change the external supply as follows. At each interior vertex $x$
with $a_x>0$ neighbors in $B$, supply $a_x$ units if $x$ is a
pentagon, three units if it is a hexagon, and none otherwise.
Each pentagon still receives one for every neighbor and each
hexagon can still pay its at most three pentagons.

If the triangles share an edge, $b=4$, $m=5$, $f=2$. Indeed a
$K_4$ subgraph would force the whole triangulation to be $K_4$
by faciality of every triangle. If the triangles share just one
vertex $u$, the other four are neighbors of $u$ and induce two
disjoint edges together with $c\in\{0,1,2\}$ further edges on the
neighbor cycle of $u$. Here $b=5$, $m=6+c$ and $f=2+c$.

Every touched interior vertex $x$ has an interior neighbor.
Otherwise its degree is at least five, so it sees five vertices
of $B$ and they induce a chordless five-cycle. This is impossible
since for $b=5$ the vertex $u$ is adjacent to all four others.
Thus among the $a_x$ vertices in the neighbor cycle, at most
$a_x-1$ consecutive pairs belong to $B$. Summing counts each face
with exactly two boundary vertices once, so the number of touched
interior vertices is at most $e-(2m-3f)$.

Each needs at most three units, except possibly a pentagon with
four boundary neighbors. At such a pentagon the four must induce
a three-edge path. This is impossible for $b=4$. For $b=5$ they
must be the four other than $u$, since including $u$ gives a
vertex of degree three. At most one such pentagon exists, since
it and $u$ must be the two third vertices of faces at a particular
edge of this path. Thus total supply is at most
$$
                       3(e-2m+3f)+1.
$$
On the other hand the total initial deficit in these units is
$5(12+e+2m-6b)$ by Euler's formula. Subtracting the supply bound
and using $e\ge4b-2m$ gives at least
$$
                  59+2e+16m-30b-9f
                  \ge 59+12m-22b-9f .
$$
This is $13$ for $b=4$ and $3+3c$ for $b=5$. A positive deficit
cannot end with all charges nonnegative. This proves the extension.
