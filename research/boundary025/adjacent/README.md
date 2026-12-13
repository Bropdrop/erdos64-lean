# Compatibility of neighboring ten-cycles

Work in a finite simple cubic graph of girth ten with neither a
16-cycle nor a 32-cycle. A face is a simple ten-cycle. A turn is
an unordered pair of incident edges. It is missing if no face
contains the turn. Join two different faces when they intersect.
Distance here counts steps in this graph of faces.

[Packet 024](../../boundary024/density/README.md) proves that
the vertices of each face are centers of at least four missing
turns in total. Say a face is tight if this count equals four.

The [extension check](../census/README.md) will rule out radius two.
We first isolate what can be proved from the visible faces alone.

**Local test (computer-assisted).** Suppose a face $A$ and all
faces within distance $r$ of it are tight. In a suitable cyclic
numbering of $A$ by $0,\ldots,9$, we have the following restrictions.

* For $r=0$ the missing turns are at four distinct vertices.
* For $r=1$ the directions they use on $A$ alternate between
  forward and backward in cyclic order. The only nonalternating
  mask at round zero, 4227, drops out.
* For $r=2$ the mask is 4626 or 18450.
* For $r=3$ the mask is 18450. In particular the two pairs of
  consecutive vertices $3,4$ and $8,9$ are precisely the centers.
  The missing turn at each of these vertices uses its outside
  edge and the edge leading **away** from the other vertex in
  its pair.
* For $r=4$ a core for $A$ can be chosen from zero-based output
  indices 185, 191, 205 of the 214-core enumeration. Their orders
  are respectively 58, 58, 60. The set of contact intervals in
  this core is
  $$
       (0,1),(1,1),(2,3),(3,1),(5,1),(6,1),(7,3),(8,1).
  $$
  An interval $(i,k)$ uses $k$ edges starting at $i$ in increasing
  cyclic order. The assertion includes every one-edge contact
  position in the host. Additional longer contacts are allowed.

## The information carried by a core

For edge $i,i+1$, the two requests concern the outside turn
at $i$ using $i+1$ and the outside turn at $i+1$ using $i$.
Write their missing bits in that order, over all ten edges.
Read the first bit as the most significant of a twenty-bit integer.
A gap $(i,d)$ denotes a missing turn at $i$ using the neighbor
$i+d$, with $d=1$ or $-1$. Reversing the orientation reverses
the order of all twenty bits and changes signs of the directions.
Allowed rotations shift by even numbers of bits.

We use the four-miss enumeration of this packet. We recall the
choice needed for the compatibility proof. Fix an actual tight
face, choose a numbering giving the least mask under the above
symmetries, and use its exact four omissions in the enumeration.
A surviving core can be chosen so that it embeds in the graph
with that face as root and **contains a one-edge contact at every
position admitting one**. Indeed a one-edge contact, meaning a
face meeting the root in exactly one edge with its endpoints,
covers both requests there. If such a contact exists in the host,
neither bit is omitted. When processing the left request the search
either has such an exterior path already or tries extending by
one, before skipping any already satisfied longer request.
The two zero bits lead to an allowed prefix. Every step of this
particular path in the host can be exposed in the search by using
an existing or new edge and numbering any fresh vertex as it
appears. If no such contact exists, each non-omitted request can
be met separately by an available longer contact. A previously
met request needs no extra edges. This proves the stated choice.
Call such a choice faithful. There is no requirement that the
embedding be induced.

By the [intersection argument](../../boundary024/density/README.md#why-the-contact-test-is-exhaustive),
two intersecting faces share one path of length $1,3,4$ or 5.
Indeed in a cubic graph they first share an edge. On a face $F$
the **trace** of a family of faces is the set of these intervals
where they meet $F$, excluding $F$ itself. The trace ignores
multiplicity. It can be read off from common vertices, because
a face has no chord by girth. In a faithful core the root trace
may omit some long contacts, but no one-edge contact position.

## A pair test on longer intervals

Suppose intervals of lengths $k,l\ge3$ have four distinct endpoints
on $F$. Their exterior paths of lengths $10-k$ and $10-l$ are
vertex-disjoint. To prove this, choose a pairing of the four
endpoints across the two intervals for which the sum of distances
on $F$ is less than $k+l$. Such a pairing always exists.

* If the intervals are disjoint, pair across the intervening
  gaps, totaling $10-k-l<k+l$.
* For nested intervals use the difference of their lengths.
* For crossing intervals choose the cyclic start and names so
  the endpoints are $0,d,k,d+l$ in that order. The pairs
  $(0,d)$ and $(k,d+l)$ have total distance at most
  $2d+l-k<k+l$.

If the exterior paths met, join each paired couple through a
common vertex by their corresponding path segments. Erasing
loops gives exterior returns with total length at most
$20-k-l$. With the chosen shorter arcs on $F$, the two resulting
simple cycles have total length less than 20, contrary to girth.

Consequently we may connect the two exterior paths by opposite
gaps in the cyclic order of the four endpoints. Of the two
choices use each that joins different paths. Such a choice
produces a simple cycle. If its length is 16 the two intervals
cannot coexist. The function `possible` checks exactly this.
It applies equally when the paths come from different embedded
cores, without assumptions on how the rest of the cores meet.

## Iterating the simultaneous test

Initially keep all 214 indices. In each round test each remaining
root core $K$ against the entire set active **before** that round.

1. List all faces visible in $K$ by depth-first traversal starting
   at their least vertex, choosing the orientation with smaller
   next vertex than last. Keep as variables precisely the visible
   faces $F$ other than the root that meet it. Other visible faces
   may still supply known contacts and covered turns.
2. Each variable must admit a mask and trace from a currently
   active index, rotated or reflected onto $F$. The checker tries
   all twenty possibilities per index. For a reversal the initial
   vertex of an interval becomes the image of its former final
   vertex.
3. All one-edge contact positions visible on $F$ must occur in the
   proposed trace. Its union with the visible trace must pass the
   pair test. No proposed missing turn may be visibly covered.
4. At each vertex of a face record either no missing turn or the
   unordered pair of neighbors of the missing turn. The census
   confirms that the four gaps have distinct centers on every
   allowed mask. If a visible vertex has degree two in $K$, use
   the symbol $-1$ for the third neighbor at that vertex. At a
   fixed vertex this represents the same remaining incidence
   for every face. No comparison of these symbols at different
   vertices is used. Require agreement with the root at every
   common vertex and agreement **simultaneously** between all
   variables. The recursive check tries every assignment on
   a smallest remaining domain, restricting the others to
   compatible choices. An empty domain rejects the assignment.

By induction, if the radius-$r$ hypothesis holds then any faithful
root core survives $r$ rounds. For each visible neighboring face
the radius-$(r-1)$ hypothesis holds. Choose any of its faithful
cores, which survives the previous round. All compatibility
conditions hold since the choices occur in the same graph.
In particular choices of traces are never required to predict
absent longer contacts. This proves the needed direction of the
test. Survival alone makes no assertion of realizability.

## Replay

Supply the raw output of the four-miss generator, one line per
core with mask, order and edge list. For the stored output run

~~~sh
python3 research/boundary025/adjacent/check.py research/boundary025/census/cores.txt
~~~

The [checker](check.py) returns the following counts.

| Round | Active cores | Distinct canonical masks |
| ---: | ---: | ---: |
| 0 | 214 | 10 |
| 1 | 158 | 6 |
| 2 | 66 | 2 |
| 3 | 30 | 1 |
| 4 | 3 | 1 |
| 5 | 3 | 1 |

Indices refer to the original line order, beginning with zero.
The input used for these counts has SHA-256
`fb234fbdc7f172b6bdc131324a37975c55f75829a0169b9b983675483ec2927c`.
