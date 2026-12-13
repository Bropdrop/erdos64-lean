# At most three repeated paths in a projected cycle

This is a written structural result about the collision alternative
of [packet 024](../../boundary024/minima/README.md). It also works for
the bipartite double cover without any minimum-counterexample
hypothesis.

Let $P\ge 8$ be a power of two and $G$ a finite simple graph of
maximum degree three and girth $g\ge\lfloor2P/3\rfloor$. Its bipartite
double cover has vertices $(v,i)$ with $i\in\{0,1\}$. Each edge
of $G$ lifts twice, switching the bit.

**Theorem.** Suppose a simple $2P$-cycle upstairs does not project
to a simple cycle. Its projection consists of

* one or two vertex-disjoint simple cycles whose edges occur once,
* between one and **three** disjoint nonempty paths whose edges occur
  twice, with distinct endpoints on the cycles and interiors off
  the cycles.

Here the paths are disjoint even at their ends. Each can be a chord
path of a single cycle or a link between cycles. The cycles in the
first item need not be odd. However, **each doubled path has an
endpoint on a different odd cycle of length less than $P$** in
the projection. Three paths force a cycle of length
$\lfloor 2P/3\rfloor$ and an odd cycle of length at most $P-3$
in the projected subgraph. These need not be different cycles.
If $g\ge P-1$ and $G$ has no $P$-cycle, just **one** path is possible.

At $P=16$, girth at least ten, three paths thus require a ten-cycle
and either an eleven- or a thirteen-cycle in that local subgraph.
With girth at least eleven there are at most two paths. This is
stronger than just extracting two odd cycles from a closed walk.
It does not exclude all collisions.

## Application to the two-step graph

Consider the [binary projection](../../boundary024/minima/README.md)
of a cubic one-deficit minimum with girth ten. For every eligible
support $S$ and every pairing, a 16-cycle in the smaller graph
$Q$ expands to a simple 32-cycle in the double cover. Its projection
cannot be simple. All the duplicated paths above lie on the
induced cycles of $G[S]$. In fact their vertex sets are precisely
the maximal runs of adjacent selected middle labels of length at
least two on those cycles. Thus there are at most three such runs
in total, regardless of the number of induced cycles.

To see this, on the 32-cycle all branch vertices have bit zero
and the selected labels have bit one. A repeated vertex lies on
an induced cycle of $G[S]$ and uses both its incident edges there
as a label. At least one of them is also used at the other occurrence
because at most one link is available. For adjacent selected labels
on that cycle, both lifts of the edge between them must be used.
Conversely any doubled edge has both ends repeated, and hence
both ends are selected labels. In particular even a single edge
between different runs of repeated vertices is impossible in
$G[S]$.

Let $F$ be the union of $G[S]$ and the actual two-step links.
Every dyadic cycle in $Q$ has length at least 16. For instance if
$F$ has girth at least 15, the only
possible obstruction at 16 is one doubled path and the two odd
cycles in the [high-girth case](#the-remaining-cases-and-the-high-girth-endpoint). If $F$ contains neither such
configuration, the minimum must supply a cycle in $Q$ of dyadic
length at least 32. This conclusion uses the smaller-order
hypothesis of packet 024. The statements about the shape of a
projected cycle use no such hypothesis.

## Structure of the projection

At a repeated vertex both lifts occur. Thus the projection uses
four incidences there, counted with multiplicity. Each incident
edge of $G$ occurs at most twice. The only possibilities are two
doubled edges, or one doubled edge and two single edges. At a
vertex used once there are two different single edges, since a
fixed lift has at most one neighbor above any given base vertex.
Hence the single edges form disjoint simple cycles. The doubled
edges form paths or cycles. A doubled cycle would be the whole
connected projection and would have length $P$. But $P$ is even,
so its full preimage is two separate cycles, impossible.

There is at least one doubled path since some vertex repeats.
Write $r$ for the number of such paths, $l_i$ for their lengths,
$d=\sum l_i$ and $L=2P-2d$ for the total length of the single
cycles. Three or more single cycles would need $d\ge2$ for
connectivity. This would imply $2P\ge 3g+4$, whereas $3g\ge2P-2$.

The projection contains an odd cycle. Splitting upstairs at any
repeated vertex gives two odd closed walks since its two occurrences
have opposite bits. A second parity fact is useful. On a single
cycle the length and the number of path endpoints on it have the
same parity. Indeed each edge switches the bit on the chosen
lift. At a path endpoint, switching between the two single edges
also switches the bit since the two lifts of that vertex each
carry one of them. At other vertices there is no such switch.

## A distinct short odd cycle for each doubled path

Choose a doubled path. The walk follows it end to end twice, since
it cannot immediately reverse at an interior vertex. If the
directions agree, split at the two occurrences of one endpoint.
Both resulting odd walks have no immediate reversal even at the
join. Indeed each join pairs an edge of the doubled path with a
single edge. Take the shorter walk. Its length is less than $P$.

If the directions disagree, write the walk in cyclic order as the
doubled path, a closed walk at one end, the reverse path and a
closed walk at the other end. Both end walks have odd length since
they connect opposite bits of the same vertex. At their joins
they use two different single edges. Their total length is
$2P-2l_i$, so again choose one of length less than $P$.

The chosen walk is simple. Otherwise splitting at a repeated
vertex gives two nonempty closed walks, each with no internal
immediate reversal and thus each containing a cycle. This would
require length at least $2g>P$.

Two different doubled paths cannot give the same odd cycle $A$
of length $a$. The full lift of $A$ is a single cycle of length
$2a$. Each chosen walk on $A$ lifts to an arc of $a$ edges, so
two such arcs intersect since each uses $a+1$ vertices. Their
union misses an edge of the full lift, since the simple $2P$-cycle
cannot contain the shorter $2a$-cycle. The union is therefore
one interval of the full lift. In the order along it the two
arcs have positions $[0,a]$ and $[t,t+a]$ for $0\le t<a$.
Its initial and final $t$ edges project to the same path,
because shifting $a$ steps exchanges lifts of each vertex of $A$.
This doubled segment joins the two chosen endpoints downstairs.
For $t=0$ the endpoints coincide. Either way they belong to a
single doubled path, a contradiction.

## Two single cycles

Suppose $r\ge3$. Every path joins the two cycles. Otherwise the
cycle with a chord path of length $l_i$ has length at least
$2g-2l_i$, by adding the two girth inequalities. Including the
other cycle and doubled paths would give
$2P\ge3g+2(d-l_i)\ge3g+4$, impossible.

If there are at least four paths, choose four. Let $s$ be their
total length. For any two, their lengths plus the shorter distances
between their ends on the two circles sum to at least $g$. On a
circle of length $a$ the six shorter distances between four points
sum to at most $2a$. Indeed the four consecutive distances sum to
at most $a$, and the other two are at most $a/2$ each. Hence
$$
                  6g-3s\le 2L=4P-4d.
$$
Since $4\le s\le d$, this gives $d\le 4P-6g\le4$. Equality is
necessary everywhere. In particular the two opposite pairs on
each circle are antipodal, both lengths are even, and every cycle
formed from two paths with shorter joining arcs has length $g$.
Equality $6g=4P-4$ makes $g$ even. This makes the projection
bipartite. Color the two circles alternately and adjust their
relative colors along the first path. Each of the other paths
respects these colors by the even cycle using it and the first.
This contradicts the existence of an odd cycle.

With exactly three paths, sum the three analogous inequalities.
The sum of the shorter distances on either circle is at most its
length. Thus $3g\le L+2d=2P$. More precisely the projected
subgraph itself has girth at most $\lfloor2P/3\rfloor$, by using
its own girth in the same argument. Both single cycles are odd
by the endpoint parity rule. The shorter one has length at most
$L/2=P-d\le P-3$.

## One single cycle

Let $g_0\ge g$ be the girth of the projected subgraph. Write the
circle length as $2K=L$, so $K=P-d$. All paths are chord paths.
We prove the spacing implication
$$
         r\ge3,\quad 3g_0>2P-2(r-2)
             \quad\Longrightarrow\quad r g_0\le2P .           \tag{1}
$$

Associate to each chord path the midpoint of either arc between
its endpoints, taken modulo $K$. The two choices agree modulo
$K$. For a pair $i,j$ of paths take representatives $c_i,c_j$
of these coordinates at distance $\delta$ equal to their circular
distance modulo $K$. On the original circle the two endpoints of
path $i$ are $c_i\pm h_i$ modulo $2K$ for some $0<h_i<K$.
Both arc lengths $2h_i,2K-2h_i$ are at least $g_0-l_i$. Hence
$$
                  |2h_i-K|\le K-g_0+l_i .
$$
Join corresponding endpoints using shorter arcs and the two chord
paths. Even if the arcs overlap, this is a closed walk without
immediate reversals. The four endpoints are different and each
arc meets a chord path at its ends. Thus the walk contains a simple
cycle and
$$
   g_0-l_i-l_j\le |\delta+h_i-h_j|+|\delta-h_i+h_j|
                 =2\max(\delta,|h_i-h_j|).
$$
But
$$
     2|h_i-h_j|\le 2K-2g_0+l_i+l_j < g_0-l_i-l_j
$$
by the strict hypothesis in (1) and $d-l_i-l_j\ge r-2$.
Thus the midpoints are separated by at least
$(g_0-l_i-l_j)/2>0$. Summing over consecutive midpoints on the
circle of length $K$ gives $K\ge r g_0/2-d$, proving (1).

For $r\ge4$ the strict hypothesis holds, while $4g_0>2P$.
This is impossible. For $r=3$, if $g_0>2P/3$ the strict
hypothesis also holds and gives a contradiction. Thus three paths
force $g_0=\lfloor2P/3\rfloor$. At least one chord path together
with a shorter arc gives an odd cycle, since otherwise the
alternating coloring of the even circle would extend along every
path. Its length is at most $K+l_i\le P-(r-1)$. For $r=3$
the odd length is therefore at most $P-3$.

## The remaining cases and the high-girth endpoint

For one doubled path of length $d$ the possibilities are exact.

* With two single cycles they are odd, say of lengths $a,b$,
  and $a+b+2d=2P$.
* With one single cycle the path cuts it into two arcs. Closing
  each with the path gives two odd cycles sharing exactly that
  path, with lengths $a+b=2P$. Even parity would give a
  bipartite projection.

For two paths and $g\ge P-1$, two single cycles cannot fit,
since $L\le2P-4$. In the one-circle case the shorter arc of each
chord path with that path gives a cycle of length at most
$K+l_i=P-l_j$. Thus both path lengths are one, both endpoints
of each chord are antipodal, and $K=P-2$. The two antipodal
pairs divide the circle into four arcs of lengths
$t,K-t,t,K-t$. Using the two chords gives simple cycles of
lengths $2t+2$ and $2(K-t)+2$. Both are even, at least $P-1$
and sum to $2P$, so both equal $P$. Excluding a $P$-cycle
leaves only one doubled path.

For example, at girth at least ten suppose the graph has no
eleven- or thirteen-cycle, and at most one fifteen-cycle. In a
nonsimple projection with $P=16$ there can then be only one
doubled path. Two disjoint odd cycles would require two
fifteen-cycles since their total length is at most 30. Thus a
fifteen-cycle and a seventeen-cycle sharing precisely one nonempty
path are necessary. This is also sufficient for a simple
32-cycle upstairs. Trace the two odd cycles in succession at one
endpoint of the shared path, using the same direction on it.
The occurrences of each shared vertex are separated by an odd
number of steps, so they use different bits. No other vertex
repeats before closure.

The bound is on the number of repeated paths for one lifted
cycle. It does not forbid their presence, constrain all longer
powers, or identify a cycle free of every conflict.

## Eliminating any one prescribed odd cycle at all scales

Here is an additional freedom in choosing the graph $Q$. No
minimality is used for the selection. Let $G$ be cubic of girth
at least five with adjacency matrix $A$ over the binary field.
Choose a **specified simple odd cycle** $C$ of $G$.

**Selection theorem.** There exists a nonempty support $S$ with
$|\operatorname{supp}(A\mathbf 1_S)|\le1$ and a pairing as in
[packet 024](../../boundary024/minima/README.md) such that for
**every** simple cycle of the resulting graph $Q$, no interval
of its doubled walk projects to one traversal of $C$. We need
not minimize $|S|$ and do not claim that the resulting $Q$ is
bridgeless.

An interval here may cross the chosen starting point in the
cyclic order. At every step its vertex is either a branch in $S$
or a middle label, and these roles alternate. In particular, any
vertex outside $S$ that occurs must be a middle label. Two
consecutive vertices outside $S$ are impossible. It is enough
to arrange that some edge of $C$ is absent in the projection, or
to exclude the alternating roles directly.

* If $A$ is invertible, pick a vertex $v$ of $C$ and solve
  $Ax=e_v$. Then $x_v=0$ by $x^TAx=0$. At the exceptional row
  $v$ one may omit the incidence to a specified cycle neighbor
  when it is selected. Otherwise that edge is already absent.
  This excludes the edge in every expansion.
* If the nullity is greater than two, take a nonzero kernel
  vector vanishing at both ends of one edge of $C$. This also
  works if the nullity is two and the two coordinate functionals
  on the kernel are dependent. No other positive nullity below
  two is possible, since the rank of an alternating matrix is
  even and the order of a cubic graph is even.
* Now assume nullity two and independence at every consecutive
  pair on $C$. If there is **any** vertex $w$ at which every
  kernel vector vanishes, solve $Ax=e_w$. The equation is
  consistent because the image of a symmetric matrix is the
  orthogonal complement of its kernel. Add a kernel vector to
  set both coordinates of one edge of $C$ to zero, using
  independence. The solution remains nonzero.
* In the remaining case color every vertex by its nonzero
  coordinate functional on the two-dimensional kernel. There
  are three colors. The three neighbors of every vertex have
  distinct colors, since their sum is zero by the kernel
  equation. Consecutive vertices on $C$ also have distinct
  colors by independence. Thus every three consecutive cycle
  vertices use all three colors, and the coloring repeats with
  period three. In particular $|C|$ is a multiple of three and
  is at least nine. For **any** nonzero kernel vector exactly
  one of the three colors evaluates to zero. Along $C$ the
  vertices outside its support are spaced three steps apart.
  In any single traversal two such vertices occur three steps
  apart even without wrapping around its ends, impossible since
  both must have the middle-label role.

This proves the selection theorem. For a related simultaneous
version, if a collection of edges meets all the targeted cycles,
restrict the kernel to the coordinates at the ends of these edges.
When this map is not injective, one nonzero kernel vector avoids
all the endpoints at once. When there is a vertex with identically
zero coordinate on the kernel and the map is surjective, the
same conclusion follows with $Ax=e_w$ as above.

**Consequence at girth ten.** In a cubic one-deficit minimum
of girth at least ten with at most one cycle of length 11, 13 or
15 in total, some admissible $Q$ has **no 16-cycle**. Select
against that cycle if it exists. A 16-cycle in $Q$ would project
nonsimply and give a short odd cycle as an actual interval by the
argument above, a contradiction. The same conclusion holds when
the simultaneous version excludes all three lengths. Now
smaller-order minimality and the exclusion of 4 and 8 in $Q$
force a simple dyadic cycle of length at least 32 there. This
only forces a longer obstruction. The argument does not guarantee
a simple projection at that length.

## Simultaneous choices when all three colors occur locally

Suppose the binary adjacency kernel has dimension two and every
vertex has a nonzero coordinate functional on it. Use the same
three colors as in the selection theorem. This part applies also
when adjacent vertices have equal colors. For each of the three
nonzero vectors, its support excludes exactly one color. The
resulting $Q$ is cubic bipartite between the other two colors,
because **every** vertex sees the three colors once each.
In $G[S]$ each vertex has one neighbor of its own color and
one of the other selected color. Thus the induced cycles have
lengths divisible by four.

For these three projections together, an odd cycle of length $a$
can occur as an interval in at most **one** projection if
$a\equiv1\pmod4$, or at most **two** if $a\equiv3\pmod4$.

To prove it, observe that each color occurs at most $(a-1)/2$
times on the odd cycle. Positions two steps apart have different
colors, and the step-two positions themselves form an odd cycle.
Hence all three colors occur. Now take the color excluded by one
projection admitting the interval. Every occurrence of this color
must be a middle label. The repeated endpoint of the interval is
a branch at one occurrence, so cannot have the excluded color.
All gaps between consecutive excluded positions are even except
the one straddling the ends of the interval, which is odd.
Even gaps are at least four by the step-two rule. The odd gap
is at least three because it passes through the repeated endpoint.
Thus the excluded color occurs at most $\lfloor(a+1)/4\rfloor$
times. For $a\ge5$ this precludes three such colors. At
$a\equiv1\pmod4$, even two would leave at least $(a+1)/2$
positions of the third color, also impossible.

In particular, write $c_j$ for the number of $j$-cycles of $G$.
In this kernel case at girth ten, if **all three** projections
contain a 16-cycle and $G$ contains no 32-cycle, then
$$
                         2c_{11}+c_{13}+2c_{15}\ge3 .
$$
For example two thirteen-cycles alone cannot account for the
three projections. At a cubic minimum a failure of the inequality
forces at least one projection past 16. The kernel assumptions
here have not been derived from minimum degree.
