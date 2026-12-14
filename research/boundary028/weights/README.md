# Counting uncovered edges by the positions of hubs

Let a finite simple cubic graph of girth ten and order $n$ have no
simple cycle of power-of-two length at least four. Select any family
of distinct ten-cycles, called faces, using each turn at most once.
A turn is a pair of incident edges. Write $O$ and $Z$ for the
numbers of vertices on zero and one selected face respectively.

**Theorem.** We have
$$
                   n-O\le19 Z.
$$
In particular at least $n/38$ edges are uncovered. Indeed an
uncovered edge has two uncovered incidences. A vertex contributes
three such incidences if on no face, one if on one face and none
otherwise, so the number of uncovered edges is $(3O+Z)/2$.

The [earlier estimate](../../boundary027/rim/count.md) charged
a hub to an incident face having a vertex on only one face.
Here we use the joint pattern of shared edges on **all three**
faces through each hub. The numerical certificate consists of 54
weights and one transfer between neighboring hubs in [check.py](check.py). Linear programming was used to
find the integers. Verification uses only integer arithmetic and
the [rim enumeration](../../boundary027/rim/README.md).

## Faces and words

Cubicity and the unique-turn condition give at most two faces
per edge. Two intersecting faces meet exactly on an edge and
its two endpoints by the girth argument in the rim proof.
A vertex on three faces is called a hub. Let $B,Y$ count the
vertices on two and three faces, and let $F$ be the total number
of faces. Counting face incidences gives
$$
 10F=Z+2B+3Y,\qquad 2(n-O)=10F+Z-Y.
$$

Record in cyclic order the ten bits indicating which edges of
each face are shared. The number $y$ of consecutive pairs of
ones counts its hubs. Indeed, by the intersection property
the two neighboring faces using the two edges must be distinct.
The number $z$ of consecutive pairs of zeros counts the vertices
belonging only to this face. Write $b$ for the number of isolated
ones, each with a zero on either side. By the
[hub separation test](../../boundary027/rim/count.md#the-local-count),
two hubs on a face cannot be three steps apart. This restriction
holds even without full coverage.

Write $\mathcal E$ for the nonalternating faces. The alternating
faces form a 2-degenerate intersection graph, since a nonempty
subfamily with minimum degree at least three would satisfy the
[three-contact theorem](../../boundary027/README.md). Every
alternating face has five neighbors, so at least as many edges
leave this induced subgraph as there are alternating faces. Each
such edge reaches an isolated one on a nonalternating face,
because neither endpoint of the shared edge can be a hub.
Different such edges reach different positions. Thus
$$
 F\le\sum_{f\in\mathcal E}(1+b_f),\qquad
 \sum_{f\in\mathcal E} z_f=Z,\qquad
 \sum_{f\in\mathcal E} y_f=3Y .
$$

## Rooted weights

At each incidence of a hub $v$ with a face $f$, omit the two
edges of $f$ incident to $v$. Read the bits of the eight remaining
edges along the resulting path and take the lexicographically
larger of the word and its reversal. Write $w(f,v)$ for the
integer assigned to this word in `WEIGHT`.

We also transfer 30 units across certain edges between hubs.
Consider a spoke $vu$ from a hub $v$ to a neighbor $u$. Exactly
two selected faces contain the spoke. For each, traverse the
face starting with $vu$, recording the next eight bits in
order, omitting the final edge back to $v$. This gives an
**unordered pair of directed words**, without reversing either
word. Define $t(v,u)$ by the following table.

| Pair | $t(v,u)$ |
|---|---|
| `10010101`, `10011100` | $30$ |
| `10011100`, `11010100` | $-30$ |
| All others | $0$ |

In either exceptional pair both words begin with one. At $u$ the
spoke and the next edge on a face are both shared, so $u$ itself
is a hub. Reversing the spoke keeps the same two faces. On each,
the previous final edge at $v$ is now the first bit after the
spoke and is shared because $v$ is a hub. The other seven bits
are the last seven of the old word in reverse order. Thus the
transformation on each word is
$$
                  1a b c d e f g \longmapsto 1g f e d c b a .
$$
It interchanges the two rows of nonzero transfers. Hence the sum
of $t(v,u)$ over hubs $v$ and neighbors $u$ is zero.

Two checks suffice.

1. Every allowable nonalternating face satisfies
   $$
      30(1+b_f)+3z_f-y_f
      \le 114z_f+\sum_{v\text{ hub on }f}w(f,v).
   $$
   The function `face_check` tests all 1,024 words, keeping
   the 646 nonalternating words obeying hub separation.
2. At each hub $v$ the checker verifies
   $$
       \sum_{f\ni v} w(f,v)+\sum_{u\sim v}t(v,u)\le0.
   $$
   Its three
   faces form a 24-cycle with the hub joined by spokes to vertices
   0, 8 and 16. Every other selected face meeting this union must
   be one of the 177 placements in the rim enumeration. In
   particular a single rim-edge contact would already give a
   32-cycle. The placements of the actual faces are pairwise
   compatible and the union of their rim-edge sets gives exactly
   the shared-edge bits on the 24-cycle. The spokes themselves are
   already shared.

   The function `rim_check` uses the existing placement and pair
   tests. At each node it records the union mask and branches
   over every possible next placement in increasing index order,
   keeping only later placements compatible with all chosen ones.
   This visits every pairwise compatible subset, including the
   empty set. It does not require the 21 rim requests to be met.
   Its 24,468 different masks are split into three eight-bit
   sectors. Placing a one at each end restores the full face word
   with its two spokes. After rejecting hub separation violations
   the checker evaluates each remaining mask in its actual
   orientation. At a spoke the two directed words are the next
   sector in rim order and the preceding sector read backwards.
   Only for the face weights are the words individually made
   canonical under reversal. There are 1,851 different unordered
   triples of these canonical words. Allowing subsets that might
   have further conflicts only adds tests.

Summing both inequalities and canceling the transfers gives
$$
 6(n-O)=30F+3Z-3Y
 \le \sum_{f\in\mathcal E}\bigl(30(1+b_f)+3z_f-y_f\bigr)
 \le 114Z.
$$
This proves the theorem. Run
`python3 research/boundary028/weights/check.py` from the repository root.
