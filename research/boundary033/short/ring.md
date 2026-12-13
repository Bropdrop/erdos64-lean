# Corollary allowing rings

In the [short-circuit theorem](README.md) allow whole rings of $H$
as well as the clean path components. Keep the hypothesis of at
most one link between any two components under consideration.
Call a circuit eligible if it contains a ring or is balanced on
the paths. **No eligible triangle or square contains a ring.**
Thus the same six types exhaust all eligible triangles and
squares.

Use the [ring theorem](../../boundary032/rings/README.md).
Every ring is unbalanced, has order at least seven and has no
extra internal links. Prove the claim for triangles first.
A chord in a square through a ring would give a triangle
through that ring, so in the square case we can assume there
is no chord.

At all path components take the intervening span as before.
In a ring the two attachment nodes are distinct, since each
face has one singleton and each wide center supports one link.
In all but one ring take a shorter arc of the subdivided ring,
omitting at least two faces. At the last ring choose the arc
giving a balanced incidence circuit. The two choices differ
by the sign of the full ring. There are $k=3$ or $4$ one-edge
joins, one per link, and $m$ faces in all.

By the [ring cut](../../boundary032/parallel/README.md#cutting-a-ring),
there is a further meeting on the last ring only if the
omitted span is one incidence or two incidences between face
nodes. Indeed if the span has length at least three it misses
at least one face and the retained end faces have no shared
wide run across the gap. With two incidences between contact
nodes the intervening face is likewise absent. In these cases
no additional vertex identification occurs among the retained
faces. In the two cases with a further meeting **all ring faces
are retained**. A face end uses its singleton at a scheduled
unit join, a full wide join on the circuit, and a third,
unscheduled run of width three in the omitted direction.

## Without a further meeting

Use the clean case of the [path proof](README.md). For orders
three and four its incidence result already excludes the ring,
whose faces have two wide partners. For orders five to eight
the local tiling calculation applies unchanged, since a clean
incidence circuit is the only circuit on its own faces. In all
remaining rows the ring arms have at most two faces. Adding
the two compulsory neighbors gives a clean path of three or
four faces, since the ring has order at least seven. Hence
the extension test applies and rejects these rows. It needs
only the indicated path segments, and no further tail is ever
required here. At orders nine and above the clean lift
calculation depends only on the widths and balance.

## With a further meeting

Here $m\ge7+(k-1)$, so **none** of the orders through eight
arises. Put a face end of the omitted span at position zero,
with incoming width one and outgoing width three. The other
wide run lies strictly inside one arc. Thus the two arcs have
lengths one and five. Prescribe the arc of length one. This
avoids all vertex identifications in the extra run from one
side, including when the other end lies at a scheduled unit
join. The other joins are unchanged.

At orders 14 through 59 use the protected mask test in the
path proof with $k=3,4$. At orders 60 and above use its
ten-position argument. The mean arc sum is at most $2m+8$
and the same interval follows.

Run `python3 -B research/boundary033/short/ring.py` from the
repository root. This adds the protected three-arm test for
orders 14 through 59 to the earlier four-arm test. At lower
orders the [driver](ring.py) places the first unit join
before position zero. The other $k-1$ precede positions from
7 to $m-1$ because the first arm traverses the entire ring.
The [earlier mask search](../../boundary030/chains/check.py)
`circuit` with `protected=True, wide=True` uses just the
prescribed arc at zero. At $k=3$ and orders 9 through 13 all
35 width words give forbidden lengths for every choice of the
remaining lengths and twists. At $k=4$ and orders 10 through
12 the same holds for all 15 width words.

For $k=4,m=13$ the [last test](ring.cpp) uses `search` from
[the diagonal calculation](diagonal.cpp). Start with the
prescribed length one, leave three more unit joins, and on a
miss require the next unit join to precede position $j\ge7$.
There are 1,444 initial misses with this restriction. The
extra three-edge run in the five-edge arc at position zero
is identified with a run on face $j-1$. For two face ends
try every three-edge run strictly inside either arc there.
For an omitted incidence to the scheduled contact use the
last edge of each arc on face $j-1$ and the unit join between
them. These two arcs must each have length at least two
since there is a private edge on each side of the run.
Try both orientations. This specifies the full union of
the circuit faces, since there is no chord or further meeting.

Of 2,888 gluings tested, 275 remain after the core cycle
test. All fail the same required narrow-face test
`reject_core` as in the path proof. This finishes the corollary.
