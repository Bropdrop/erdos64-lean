# A four-edge stem cannot escape through a rail theta

**Theorem.** Let $G$ be a nonempty finite simple cubic graph of
girth ten in which every edge lies on a ten-cycle. Take **all**
ten-cycles as faces. Suppose no pair of distinct faces meets in
a path of length three. If some pair meets in a path of length
four then $G$ contains a simple cycle of dyadic length at least
four.

There is no multiplicity bound. In particular this removes
the disjointness hypothesis of the
[earlier rail extension](../four/five.md). The proof uses the
[local finite check](../four/check.py) and the periodic part of
the [four-edge chain theorem](../four/README.md).
The new step is to force the successor even when a five-edge
contact occurs on one of the original faces.

## No exit through the end of a stem

Assume there is no dyadic cycle. Distinct faces meeting at a
vertex share an edge by cubicity, and their intersection is one
path by the [girth argument](../../boundary027/rim/README.md).
Its length is at most five by girth. Length two gives a simple
16-cycle from the complementary arcs. Thus only lengths one,
four and five remain.

Let $A,B$ share the four-edge path $0,1,2,3,4$, called the
stem. Their remaining paths $P,Q$ from 0 to 4 each have length
six, with disjoint interiors off the stem. We call the pair
a block. At any internal stem vertex a face covering the third
edge must also use one stem edge. If it reaches a terminal,
say 0, at distance $p$, it then follows one of the two sides,
say $P$. Its intersection with $B$ is exactly the $p$ stem
edges, since it diverges at both ends. Thus $p=1$. Its
intersection with $A$ has length four or five. It uses edge
$10$ and the first $j=3$ or $4$ edges of $P$. The remaining
path $R$ from vertex 1 to the cut point on $P$ has length
$9-j$ and has interior off both $A$ and $B$ by the exact
intersections.

* For $j=3$, close $R$ with edge $10$, all of $Q$ and the
  last three edges of $P$. This gives a simple cycle of length
  $6+1+6+3=16$.
* For $j=4$, close $R$ using the stem segment from 1 to 4
  and the last two edges of $P$. This gives a simple cycle of
  length $5+3+2=10$. It meets $B$ in exactly the three-edge
  segment from 1 to 4, contrary to the hypothesis on **all**
  ten-cycles.

This excludes every exit via an end of the stem. Consequently
a face covering a third edge at an internal vertex uses precisely
one of the two middle edges $12,23$, then leaves by the third
edge at its other end. Using both middle edges before leaving
would give a forbidden two-edge intersection. The rest of the
face has interior off the block.

## Every successor has exactly two faces on its stem

Coverage forces faces $D,E$ on the third edges at 1 and 3
respectively. They use edges $12,23$ respectively, and both
use the third edge at 2. Their intersection begins at 2.

* If the length is one, $A,B,D,E$ have exactly the incidence
  pattern of the [finite check](../four/README.md#the-finite-check).
  The two requests on $P$ there cannot both be met. All contacts
  of length five on newly requested faces are allowed by that
  check. It only requires a covering face at each request.
* If the length is five, the two complementary five-edge paths
  together give a face entering through the third edge at 1,
  traversing $1,2,3$ and leaving through the third edge at 3.
  Its intersection with $A$ has length exactly two, impossible.

Hence $D,E$ share a four-edge stem starting at 2. This holds for
every choice of the two covering faces. With $E$ fixed, two
choices for $D$ would share the same four-edge prefix of $E$
starting at 2, edge $12$ and the third edge at 1. Six common
edges are impossible. Likewise $E$ is unique. This defines a
successor on the finite nonempty set of blocks.

No third face can contain the entire successor stem. At its
starting vertex 2 such a face would use the third edge at 2
of the old stem, and edge $12$ or $23$. The exit rule for the
old stem forces it to be $D$ or $E$ by uniqueness. This
argument does not assume that the original block had only
two faces containing its stem.

## Returning to the periodic chain

Iterate the successor until reaching a periodic orbit. Every
orbit block is a successor, so exactly two faces contain its
stem. The exit rule applies to that block too. A face using a
stem edge either covers the whole stem or leaves by a third
edge at an internal vertex. Hence the list on the stem edges
is exhaustive. Their multiplicities in order are $2,3,3,2$.
The center has turn counts $(2,1,1)$ and the two internal
side vertices have counts $(2,1,0)$. Their third edges on
the sides are private.

The repeated turn at each of these three vertices identifies
its two faces and their unique four-edge intersection. Thus
the centers and side vertices in different orbit blocks are
distinct. Each face of a successor meets each preceding face
in exactly the prescribed single edge, by the exit rule.
These are the inputs to the
[periodic argument](../four/README.md#periodicity-and-the-remaining-contacts).
In particular, a face cannot occur in two orbit blocks. As
there, the two stems would be edge-disjoint, and the multiplicity
pattern excludes a second stem. The only possible intersections
between nonconsecutive orbit faces therefore lie in arms of
length four. A five-edge intersection is impossible on such
an arm. The [arm lemma](../four/arms.md) excludes coincidence
of the full arms and proves the contact bounds using single
edges. The [period-six detour](../four/short.md) and
[greedy construction](../four/greedy.md) now give the desired
simple dyadic cycle. None of those arguments requires conditions
on five-edge intersections away from the orbit.

In particular the interlocking subdivision of $K_4$ with
opposite edge lengths $1,4,5$ is excluded. Its two triangles
using a fixed four-edge path are ten-cycles meeting along that
path. Two rail thetas meeting in a single edge without any such
four-edge contact are handled by the [block argument](../rails/README.md).
