# No diamonds or short balanced circuits at rail thetas

Work in a finite simple cubic graph of girth ten and suppose
there is no dyadic simple cycle. Use the following form of the
[rail structure](../rails/README.md), allowing **adjacent rail
thetas**. Each piece is either an ordinary ten-cycle or a theta
of three internally disjoint five-edge paths called rails.
Every ten-cycle belongs to a piece. Distinct pieces are disjoint
or meet exactly in a common edge and its endpoints. These edges,
called marks, are vertex-disjoint. Each ordinary piece has five
alternating marks. Each rail has two marks, at edges 12 and 34
when numbered from 0 to 5.

No mark belongs to three pieces. At either endpoint two would
then have to use the same second edge by cubicity, contradicting
their single-edge intersection. Join two pieces in the incidence
graph precisely when they meet.
The bit on an incidence-graph edge is the difference of the
alternating colors at a common vertex. A circuit is balanced if
the sum is zero modulo two.

**Theorem (with a finite check).** This graph contains no diamond
(a square with just one diagonal), no complete graph on four
vertices, and no balanced triangle or balanced square. In
particular its triangles are pairwise edge-disjoint and every
square is induced and unbalanced.

## Exact form of a small induced subgraph

Fix a rail theta $T$. For each of its six neighboring pieces
choose one constituent ten-cycle containing the respective mark.
For an ordinary neighbor there is just the ordinary face. In a
theta neighbor a constituent can use any prescribed two of its
marks, since they lie on at most two rails.

By the [six-detour result](../theta/README.md), **for each such
simultaneous choice** at most one pair of the six chosen cycles
meets. A meeting pair must use marks on different rails of $T$.
Indeed the six complementary nine-edge paths have distinct ends,
lie internally off $T$, and meet each other, if at all, in a
single edge. This applies regardless of how many neighboring
pieces themselves are thetas.

It follows that in a triangle the two marks on a theta must be
on different rails. For each of the other two pieces choose a
constituent using both its marks in this triangle. These two
constituents meet, proving the assertion.

In a diamond call the ends of its diagonal the centers, and
the other two pieces its tips. If one center is a theta $T$,
the other center must be a theta with its three prescribed
marks on **three distinct rails**. Otherwise the other center
has a constituent containing all three. At each tip choose
a constituent using both marks of the diamond. These choices
produce two meeting pairs among the selected neighbors of
$T$, impossible. Applying the same reasoning in reverse gives
the three-rail condition at both centers. The tips may have
either type.

In a complete graph on four vertices containing one theta,
the same argument applies to any other vertex as the other
center. Thus all four are thetas, each using marks on three
distinct rails. A complete graph on four ordinary pieces is
already excluded by the
[four-face check](../../boundary027/projection/README.md).

Now take the union of the pieces of one of the indicated
induced configurations. The only ten-cycles in that union
are the ordinary faces and the three constituent faces of
each theta present. Any further ten-cycle would belong to
a different piece, which has at most one edge in common with
each of the at most four pieces of the configuration.

## Enumeration

The [checker](check.py) constructs these unions directly. The
four lists of contacts in order are

| Shape | Contacts |
| --- | --- |
| Triangle | 01, 12, 20 |
| Induced square | 01, 12, 23, 30 |
| Diamond | 01, 02, 03, 12, 13 |
| Complete graph | 01, 02, 03, 12, 13, 23 |

On an ordinary piece identify the marks used in contact-list
order. Place the first at edge zero, where edge $i$ joins
$i$ to $i+1$ modulo ten. For two marks, reversal permits
placing the second at 2 or 4. For three marks choose the
orientation that encounters the other two in list order.
Choose their positions in increasing order from $2,4,6,8$.
These choices cover all possibilities since ordinary marks
alternate with private edges.

On a rail theta choose the first mark on rail zero at positions
1 and 2, numbering from one terminal at position 0 to the other
at 5. This uses a permutation of the rails and possibly exchanges
the two terminals. The next mark is either on a second rail
at positions 1 and 2 or 3 and 4, or, when allowed, at positions
3 and 4 on the first rail. This last possibility occurs only
for induced squares. With three marks they lie on three distinct
rails as proved above. The second and third use the other two
rails in order and may each start at 1 or 3.

At each contact independently try the two identifications of
its ends, with bit one for reversal in the chosen directions.
For triangles and squares retain only even sums of these bits.
Indeed on an ordinary piece the initial vertices of its marks
all have color zero when using the numbering just chosen. On
a rail theta the corresponding initial vertices all have color
one using distance parity from terminal zero. These constant
offsets occur twice per piece on the circuit, so the sum of
the reversal bits is exactly the circuit sum. For diamonds and
complete graphs we impose no parity test.

For each placement the program traverses simple cycles of
length at most 32, starting at the least vertex of a cycle and
using only the orientation with second vertex smaller than
last. Reject on any length below ten, 16 or 32, or on exceeding
the exact number of ten-cycles proved above. The census gives
the following numbers. Duplicates up to isomorphism are harmless.

| Shape | No rail theta | One | Two | Three | Four | Survivors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Balanced triangle | 32 | 96 | 96 | 32 | 0 | 1, ordinary only |
| Balanced induced square | 128 | 768 | 1728 | 1728 | 648 | 0 |
| Diamond with ordinary centers | 4608 | 9216 | 4608 | 0 | 0 | 0 |
| Diamond with theta centers | 0 | 0 | 2048 | 4096 | 2048 | 0 |
| All-theta complete graph | 0 | 0 | 0 | 0 | 16384 | 0 |

Run `python3 research/boundary028/diamond/check.py` from the
repository root. No search over larger graphs is needed.

## Closing the ordinary triangle

In a balanced triangle of ordinary faces, the
[both-arcs construction](../../boundary027/clusters/README.md)
gives a simple 24-cycle retaining every edge of each face except
the two it shares within the triangle. Each face has three more
neighbors. Such a neighbor cannot be adjacent to either of
the other two faces, by exclusion of diamonds and complete
graphs on four vertices. Thus its piece meets the 24-cycle
only along the specified mark. In an ordinary piece take the
other nine edges, and in a rail theta use the other nine edges
of a constituent face containing the mark. This replacement has
fresh interior and gives a simple 32-cycle. This excludes the
last case and proves the theorem.
