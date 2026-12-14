# Isolated pairs of ten-cycles

A **face** means any simple ten-cycle, with rotations and reversals
identified. Count all of them. A turn is an unordered pair of edges
incident at one vertex. A turn is missing if no face uses it.

**Theorem (written proof with finite checks).** Let $G$ be a nonempty
finite simple cubic graph of girth ten. Suppose every edge lies on
one, two or three faces and every vertex has a missing turn. Make
a graph $H$ on the faces by joining two when their intersection
is exactly a path of three edges. If $G$ has no simple cycle of length
$2^k$ for $k\ge2$, then **each connected component of $G$ contains
a component of $H$ isomorphic to $K_2$**.

Equivalently, a dyadic cycle is guaranteed if in some component
every such pair has a member with another such partner. Isolated
vertices of $H$ are allowed. There is no lower bound on the girth
of the incidence graph other than the one proved below.

This gives a way past the [selection obstruction](../boundary028/incidence/control.md)
when every face has two wide contacts. There may be no selection
with sufficiently small gap and excess. In this case it is the
cycle itself that is forced. The general problem of finding a
selection or a cycle without the stated hypotheses remains open.

## Proof

Work within one connected component, assuming no dyadic cycle.
The [A/B reduction](../boundary028/triple/README.md) uses the absence
of 16- and 32-cycles to show the following.

1. Edges belonging to at least two faces form disjoint **contacts**.
   A contact is one edge used twice or a three-edge path used
   $2,3,2$ times. The latter has two wide faces traversing all
   three edges and a narrow face using just the middle edge.
   Every vertex belongs to one contact. Distinct meeting faces
   share exactly one contact and intersect in their common path.
2. On each face, runs in contacts alternate with single private
   edges. Write $F_i$ for the type with $i$ wide runs. These are
   exactly the faces of degree $i$ in $H$. There are $5-i$
   contacts, and $i$ is zero, one or two.
3. The bipartite incidence graph between faces and contacts is
   simple of girth at least six. Alternately color each face with
   two bits and label each incidence by the color at a fixed
   endpoint of the contact's middle edge. Call a simple circuit
   balanced when the sum is even. Suppressing degree-two contacts
   leaves a graph of minimum degree at least three. A longest
   path gives a theta and two of its routes have equal parity.
   Restoring the suppressed contacts gives a balanced circuit.

Choose a shortest balanced circuit. Its order $m$ is its number
of faces, half its length. This choice controls extra intersections
even when shorter unbalanced circuits occur.

| Order | Consequence |
|---|---|
| $m\ge9$ | A simple dyadic cycle by [successive detours](long/README.md) |
| 7 or 8 | No surviving [placement of contacts](lifts/README.md) |
| 5 or 6 | Two $F_1$ faces sharing a wide run by the [same calculation](lifts/README.md) and [simultaneous six-face test](six/README.md) |
| 4 | Two such pairs by the [square classification](small/README.md) |
| 3 | Three such pairs including faces outside the circuit by the [triangle argument](small/README.md) |

For large orders the [short unbalanced circuits](short/README.md)
restrict how a detour can be blocked. The graph proof supplies
a simple initial cycle and a chain of at least $\lceil m/2\rceil-2$
successive replacements of one edge by nine edges with fresh
interior. Each prefix is a simple cycle. The [length calculation](arithmetic/README.md)
finds choices and a prefix that reach a power of two. This handles
both a single prescribed arc and a prescribed cost at a join with
two complementary realizations.

For orders five through eight the [counts](lifts/counts.txt)
record all surviving patterns after testing the possible additional
intersection, tiling the core by contacts and testing extensions
of each required site. Eight rows of order six still avoid the
pair at this stage. In each, two exterior faces can separately
supply the missing contacts. Taking their mutual intersection
into account rules out all 24 simultaneous placements.

Each surviving case therefore forces an edge joining two vertices
of degree one in $H$, as claimed. Only the three-edge partners
are isolated. The two faces necessarily have other meetings.

## Ten isolated double edges

An isolated double edge here means an edge used twice with all
four other incident edges private. It is a one-edge contact.
Let $c$ be the number of these contacts and also write $F_i$
for the counts of the three types of faces in the component.
By [counting incidences](../boundary028/triple/README.md#counting-the-two-kinds-of-contacts),
$5\mid c$ and
$$
                    2F_0+F_1=4c/5 .
$$
In fact **$c\ge10$**. It suffices to show $2F_0+F_1\ge5$
as the left side is a multiple of four.

* At order three the three wide pairs give six distinct $F_1$
  faces. At order four there are four $F_1$ faces and the
  [two extra narrow faces](small/README.md#the-narrow-faces-on-a-square)
  are distinct and have type $F_0$.
* For orders five and six the [tiling test](lifts/README.md)
  counts these contributions on the circuit alone. After the
  six-face exceptions are eliminated, the only possible shortfall
  has shorter arcs 11141, width mask 18 and no shortcut. At least
  three $F_1$ faces occur there. The [five-face test](five/README.md)
  forces two **distinct** extra faces each contributing at least
  one. All 52 attempts to supply the required partners for the
  alternative fail.

## Removing the multiplicity cap for a weaker conclusion

With the same coverage and missing turns but **no upper bound**
on how many faces use an edge, a dyadic-free graph still requires
**at least one isolated double edge per component**. First use
the [decomposition into trees](exits/higher.md), then the
[four-face argument and count](exits/count.md). If a component
has no isolated pair in $H$, it must have a center of type
$2,2$. Indeed any group of four gives two such pairs and the
case with only types $1,1$ and $1,2$ was proved above.

## Other restrictions and limits

* The [piece calculation](pieces/README.md) classifies multiple
  links between isolated pairs or faces of type $F_0$. The
  balanced double links have maximum degree two and the
  unbalanced ones form a matching. Longer paths and cycles in
  $H$ can still occur outside these pieces.
* Without the missing-turn hypothesis, but retaining edge counts
  from one to three, [triple edges](mixed/README.md) form paths
  of at most three edges. The [turn counts](hubs/README.md)
  force at least as many vertices of type B as of types C and D
  combined. They do not rule out C and D.
* Without the multiplicity cap, [one-edge overlaps](exits/README.md)
  of two exact three-edge intersections on a common face are
  impossible. There are further [restrictions at outward exits](exits/EXTENSIONS.md).
* [Explicit models](small/README.md#what-local-tests-cannot-exclude)
  realize both short balanced configurations with a degree-two
  boundary arbitrarily far away, or in an infinite cubic graph.
  They illustrate why finite closure matters.

## What is checked

Run `python3 evidence/replay_boundary028.py` for the prior reduction
and `python3 evidence/replay_boundary029.py` for these calculations.
Each finite range and its coverage argument are documented beside
the corresponding program. The new replay checks the complete
lift table, including the eight rows passed to the six-face proof.
These are external computations attached to written proofs.

Separately, [OddJoins.lean](../../Erdos64/OddJoins.lean) proves
`Erdos64.odd_joins_six` for arbitrary odd widths, with
[an independent specification](../../JoinsChallenge.lean).
Six free binary choices each have two lengths of equal parity.
The seven joins add their width or zero according to the exclusive
or of an arbitrary twist and the choices at their two ends,
with the two outside bits fixed to zero. Every residue modulo
eight of the forced parity is attainable.

To see why, fix the middle two choices. On either outside pair
the alternating sum of the four costs is twice an odd width up
to sign, hence nonzero modulo four. Some two entries differ by
two modulo eight after ordering. Combining the two pairs gives
three consecutive residues of the prescribed parity. If a target
were always missing, the first of those residues would always
be the target plus two. But the alternating sum across the four
central choices cancels both outside contributions and leaves
twice the odd middle width up to sign. This contradiction proves
the arithmetic assertion. The sharper length bounds, graph
construction and finite checks above are outside this Lean theorem.
