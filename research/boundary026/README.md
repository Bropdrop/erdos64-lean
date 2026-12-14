# A dyadic cycle from ten-cycles sharing alternate edges

Here the required third edges supply independent increases of
**eight** to a cycle length. Four consecutive choices on a long enough signed
circuit fix the residue modulo eight. We then count usable
increases even when the shortest circuit of the required parity
has a chord or nearby outside neighbors.

## Strongest result

The theorem below holds whenever the intersection graph is
**triangle-free**. The main text gives a direct proof when it
also has no squares. The [orders four through seven](squares/README.md)
and [orders eight and higher](long/README.md) extend the proof to
allow squares. Order here measures the number of faces in a shortest
balanced cycle of the intersection graph. The extension uses finite
integer checks. All three checks are independent of the order of
the ambient graph.

## Theorem

Let a simple graph $G$ contain a finite nonempty family of distinct
simple ten-cycles, called faces. Form the simple graph $H$ on the
faces, joining two when they share a vertex. Suppose the following.

* Any two intersecting faces meet in exactly one edge and its
  endpoints. On each face exactly five edges are shared, alternating
  with its other five edges. Each shared edge belongs to exactly
  two members of the family.
* $H$ is triangle-free.

Then $G$ has a simple cycle of length a power of two at least four.
The order is unrestricted. There is no minimality assumption,
no required orientation of a shared edge, and no degree assumption
on the ambient graph. We use just the union of the selected faces.

In particular this applies to a finite simple cubic graph of
girth ten where each edge lies on one or two ten-cycles, those lying
on two form a perfect matching, and the intersection graph of the
ten-cycles is triangle-free. Indeed each vertex has four
face incidences counted on edges, so lies on two faces, both using
its matching edge. Two intersecting faces of this
cubic graph then share a matching edge. They cannot share two
such edges by the
[intersection lemma](../boundary024/density/README.md#why-the-contact-test-is-exhaustive).

The proof extends the [signed hexagon argument](../boundary010/shell/STRICT.md).
The switching lengths for ten-cycles differ from those for hexagons.
A positive circuit alone gives no guarantee that its unmodified
length is dyadic.

## A signed circuit in the intersection graph

The graph $H$ is 5-regular. Give the vertices on each face
alternating colors 0 and 1, independently for each face. Label an
edge of $H$ by the difference modulo two of the colors at one end
of the shared edge. Either end gives the same label. Call a cycle
balanced when its label sum is even.

There is a balanced cycle. Take a longest simple path in $H$. An
end has at least three neighbors on the path. Between that end and
the middle of three such neighbors the edge and the routes via the
other two give three internally disjoint paths. In any such theta,
the sums on the three cycles add to zero modulo two, so some
cycle is balanced. Fix a shortest balanced cycle $C$ of length
$m\ge4$.

We need one observation on shortcuts. A connector of length $r$
joins different vertices of $C$, has interior off $C$ and uses
only edges off $C$. It is a shortcut if **both** arcs between
its ends on $C$ have length greater than $r$. Replacing either
arc by a shortcut gives an unbalanced simple cycle by minimality.
Thus the shortcut differs in parity from both arcs.

Consider two different shortcuts of lengths $r,s$ with disjoint
interiors. In all uses below $r+s<m$.
For identical endpoint pairs the union itself is balanced and
shorter than $C$. For a single shared endpoint take the two
arcs going from it in opposite directions to the other ends
without going through either other end first. For four
nonalternating ends take the two disjoint arcs having the two
specified pairs of ends. In either case replace those arcs by
both shortcuts. Parity changes twice and the resulting simple
cycle is shorter. Thus **four alternating ends are necessary**.

For alternating ends the two cycles using both shortcuts and
opposite gaps between the ends are balanced. For example, add
modulo two the two unbalanced cycles each using one shortcut
and two consecutive gaps, with one gap in common. This gives
one of the cycles, and the other differs by $C$. Their lengths
sum to $m+2r+2s$, so
$$
                         m\le 2(r+s).                         \tag{1}
$$

Every chord is a shortcut. A chord requires $m\ge6$ by triangle
exclusion and (1) gives at most one chord. When $H$ has girth
at least five, every two-edge connector is also a shortcut.
In that case a chord requires $m\ge8$, so excludes any two-edge
connector by (1).

## A simple lift with length divisible by eight

Visit the $m$ faces in order on $C$. In one face remove its
entering and leaving shared edges. The two remaining paths
between these edges have lengths 1 and 7 or 3 and 5, because
shared edges alternate with private edges. Choose one path.
Changing the choice switches both of its endpoints. For each
edge of $C$, join the two contacts by its shared edge if they
differ. If equal, take just their common vertex.

If there is a chord, fix the choice at one of its ends to avoid
both vertices of the chord's shared edge. This is possible because
that edge lies inside exactly one of the two paths. The result
is a **simple cycle** for every remaining choice. Indeed different
visited faces meet only at consecutive junctions or on this one
chord edge. The protected end avoids the latter. At a junction
each path uses just its prescribed endpoint, so joining or
identifying the two contacts causes no other repetition.

Its length $L$ is even. In the alternating face colors each
edge traversed flips the bit, and changing the face at a
junction changes it by the corresponding label. One may count
a joining edge in either face. A closed traversal returns to
its initial color and $C$ is balanced.

For $m\ge5$, leave four consecutive faces free, avoiding the fixed chord end
if present. Take long paths in all other unfixed faces. On the
four free faces start with the long paths and let $d_i\in\{1,3\}$
denote their respective short lengths. Let $b_0,\ldots,b_4$ be
the five original junction costs touching the block. For switches
$x_1,\ldots,x_4\in\{0,1\}$ put $x_0=x_5=0$. The contribution
of these four faces and their five junctions is
$$
 \sum_{i=1}^4\big((1-x_i)(8-d_i)+x_i d_i\big)
     +\sum_{i=0}^4 (b_i\mathbin{\rm xor} x_i\mathbin{\rm xor} x_{i+1}).
$$
Here is a direct proof that the switches attain every even
residue modulo eight. Within this paragraph choose a new starting
path at each free face so changing it adds two modulo eight.
Use $7\to1$ or $3\to5$. Let $b_0,\ldots,b_4$ now be the five
junction bits at these starting choices. Flipping the consecutive
positions $i+1,\ldots,j$ changes only junctions $i,j$. The change
in length, divided by two and read modulo four, is
$$
                         j-i+1-b_i-b_j .
$$
Changes add for intervals separated by at least one unflipped
position. Zero is available by doing nothing.

* For residue one, take adjacent unequal bits. If the string
  is constant, take an interval of length four for all zeros
  or two for all ones.
* For residue two, adjacent zeros or unequal bits two places
  apart suffice. Otherwise the string is two-periodic without
  adjacent zeros. All ones work with an interval of length
  three. In the alternating case flip positions one and three
  separately.
* For residue three, use zeros two apart, unequal bits three
  apart, or ones four apart. If all three options fail, the
  string has form $abcab$ since bits three apart agree. The
  pair $a,b$ cannot both be one by the four-step test or both
  zero by the two-step test at positions one and three of the
  **zero-indexed bit string**. Then $c=1$ by comparison with
  whichever is zero. Up to reversal the string is $01101$.
  Flip positions one and two as a block and position four
  separately, contributing two and one.

Hence the four free faces can achieve $8\mid L$, with
$8\le L\le8m$. The [independent check](check.py) also evaluates
the original long-start formula for all sixteen choices at each
of the $2^4 2^5=512$ inputs. This covers the case where the
two ends of the block meet the same fifth face at different
junctions.

## Detours and the required count

A chosen face path of length $2t+1$ uses $t$ internal shared
edges. These correspond to edges of $H$ off $C$. Let $T$ be
the sum of the $t$ values. There are at most $m$ joining edges,
so
$$
                 T\ge L/2-m,\qquad T\ge 2(m-5).
$$
The second inequality holds because each long choice contributes
at least two. At most four switches and one fixed end can lose
that guarantee.

For such an internal edge we may replace it by the other nine
edges of its second face if that outside face meets the visited
faces only along this edge. Discard an occurrence corresponding
to a chord and any occurrence whose outside face has another
neighbor on $C$. The latter is exactly an attachment belonging
to a two-edge connector. The remaining occurrences are in
bijection with distinct eligible outside faces. For a set of
them independent in $H$ the replacement paths are disjoint,
each meeting the original cycle only in its two endpoints.
Every subset of these replacements thus gives an actual
simple cycle, increasing length by eight per replacement.

Take $P$ to be the least power of two at least $L$. We need
$$
                  q=(P-L)/8\le m-1
$$
independent eligible faces. Indeed $P<2L$ and $L\le8m$. We now
prove availability for all orders.

## Where the two arguments separate

The rest of this page assumes **girth at least five in $H$**.
When $H$ contains a square, keep the signed shortcut and simple
lift arguments above and use the two addenda for the remaining
steps. [Short circuits](squares/README.md) use a direct check,
including the exceptional case of a balanced square. [Longer
circuits](long/README.md) allow local two-edge connectors of
the same length as the arc they replace.

## Orders five through twelve

We first bound losses from $T$ before taking an independent set.
An outside vertex with three neighbors on $C$ would force three
successive gaps of at least three by girth. Each gap together
with its two incident attachments gives a shorter cycle than $C$
and hence an unbalanced one. Adding their parities gives the
parity of $C$, a contradiction. Thus any two different two-edge
connectors have disjoint interiors.

For $m\ge9$ there is at most one such connector by (1). For
$m=5$ none is possible. At six and seven they have pairwise
distinct endpoints by the shortcut argument, so at most three
exist. At eight at most two exist. Indeed three would have
pairwise alternating ends, in order $a,b,c,a',b',c'$ up to
renaming. For each pair of connectors both balanced cycles in
(1) must have length eight. Thus the gaps $ab,a'b'$ sum to
four, as do $bc,b'c'$ and $ca',c'a$. This would require twelve edges on
a cycle of length eight, a contradiction.

Each connector can cost two occurrences. A chord costs at most
one and precludes these connectors. Therefore the number $N$ of
eligible faces is at least $L/2-m$ minus six at orders six and
seven, minus four at order eight, and minus two otherwise.
Also $N\ge1$ throughout. There is at least one fixed long face
other than the protected end, as $m\ge5$ and a chord requires
$m\ge8$. It loses at most one of its two or more internal
edges, by the distinct-end property and chord exclusion.

The graph on eligible faces is triangle-free with maximum
degree at most four since each has an edge to $C$. A maximum
independent set of size $a$ satisfies $7a\ge2N$. At most $a$
vertices outside the set have just one neighbor in it. Two
with the same unique neighbor could replace that neighbor,
since they are nonadjacent by triangle exclusion. Every other
outside vertex has at least two neighbors there by maximality.
Hence $4a\ge2(N-a)-a$. Also if $N\ge6$ then $a\ge3$. Among
six vertices a vertex has either three neighbors, necessarily
independent, or three nonneighbors among which some two are
nonadjacent.

These bounds give $a\ge q$. The [checker](check.py) tests all
multiples of eight between 8 and $8m$ at each of these orders.
To see this directly, below 40 the only positive demand is
one at $L=24$. For $40\le L\le64$ we need at most three and
have $N\ge6$, since $m$ plus the loss bound is at most 14.
For $L\ge72$ the bound $L\le8m$ gives $m\ge9$, so the loss
is at most two, $N\ge22$ and $a\ge7$. The demand is at most
seven since $L\le96$.

## Orders at least thirteen

Discard at most two occurrences for the chord or two-edge
connectors as above. Each conflict among eligible outside faces
gives a three-edge connector since two neighbors of the same
vertex on $C$ cannot be adjacent by girth. Consider first those for which
both arcs have length greater than three. Any two of these
shortcuts must have intersecting interiors by (1). Their
outside edges are therefore pairwise incident. In a triangle-free
graph all such edges have a common vertex if there are any.
Discard that one eligible face. In fact when a chord or two-edge
connector exists there are no such conflicts, by (1) applied
against it. The interiors are disjoint since an eligible outside
face has only one neighbor on $C$. Thus the combined loss so
far is at most **two**, or just **one** if a chord exists.

Any remaining conflict gives an arc on $C$ of length at most
three and at least two, the latter by girth. Together with the
connector the arc gives a cycle of length at most six. The arcs from different conflicts
are edge-disjoint. Otherwise two distinct cycles of length at
most six share an edge. Their union contains a theta, by taking
a segment of the second cycle off the first with its two ends
on the first. The union has at most eleven edges, so the theta
gives a balanced cycle shorter than $C$.

Consequently there are at most $\lfloor m/2\rfloor$ remaining
conflicts. Discard one eligible face per conflict. In the
chord case the resulting independent set has size at least
$$
                         2(m-5)-1-\lfloor m/2\rfloor.
$$
Without a chord we started with at least $2(m-4)$ occurrences,
so the same lower bound works. For $m\ge19$ it is at least
$m-1$. At orders 13 through 16 it is at least nine and $q\le7$.
At 17 and 18 it is at least fifteen and $q\le15$. This finishes
the lift to a simple $P$-cycle.

## Scope and verification

The main proof covers the first check directly. The other two
are part of the triangle-free extension.

~~~sh
python3 research/boundary026/check.py
python3 research/boundary026/squares/check.py
python3 research/boundary026/long/check.py
~~~

No classification or search over
host graphs is used. The statement gives a sufficient family
of configurations. It remains open whether minimality forces
an appropriate family, or how to deal with triangles in
$H$, missing shared positions and longer intersections.

## A limitation at a triangle

For a balanced triangle the short lengths could all be three
and the three joining bits all one. With zero through three
long choices the four arc-and-join totals from the lift formula
are respectively 12, 12, 14 and 18. No total is zero modulo
eight. Any number of independent eight-edge increases still
misses every power of two. This is an arithmetic obstruction
to using just that circuit. It does not show that a graph
meeting all other face assumptions must have this pattern or
that a different circuit would fail.
