# Cycles of odd part three as building blocks

A single cycle of length $3\cdot2^s$ never has dyadic length. We
give two ways to combine disjoint cycles of this length to force a
dyadic cycle. The second replaces a logarithmic girth requirement by
triangle-freeness at length twelve.

A **block** is a chosen simple cycle. The family of blocks is finite,
nonempty and vertex-disjoint. A link is a selected edge between
different blocks. There is at most one selected link between each pair.
Write $Q$ for the simple graph whose vertices are the blocks and whose
edges are these links. The ambient graph may have other vertices and
edges. We do not assume bipartiteness of either graph.

**Theorem 1.** Suppose all blocks have length $3\cdot 2^s$ with
$s\ge2$. Every corner has a link, except in one designated starting
block where a single link suffices. If $Q$ has girth at least $2s+5$,
the ambient graph contains a simple cycle of length $2^k$, $k\ge2$.
Multiple links at a corner are allowed.

**Theorem 2.** Suppose all blocks have length twelve, each corner has
at least one link, and $Q$ is triangle-free. Then the same conclusion
holds. In one designated starting block a nonempty subset of the
corners suffices. Multiple links at a corner are allowed.

In particular Theorem 2 applies to cubic graphs with a factor of
induced twelve-cycles having simple triangle-free quotient. A block
is induced if it has no chord. The [hexagon argument](reroute/HIGH.md)
uses different turn choices for $s=1$, including parallel links
compatible with girth six. The [triangle argument](../../Erdos64/TriangleReduction.lean)
covers a reduction relevant to $s=0$.

These tests apply also to any eligible graph in the
[uniform subdivision reduction](ODD_PART.md). An actual simple
dyadic cycle in that graph expands to one in the original graph,
since edge lengths are multiplied by a common power of two and
the new interiors are disjoint. The tests do not show that a
single occurrence of odd part three forces any such family.

## The common construction

In a block of length $2h$ a turn of circular distance $d>0$
contributes either $1+d$ or $1+2h-d$ vertices, taking the two
simple arcs. If $d=0$ use just the common corner of the two
links, contributing one. Every choice of contributions on a ring
of distinct blocks gives a simple cycle of the summed length.
Indeed each local route is simple, distinct blocks have disjoint
vertex sets, and consecutive routes are joined by the specified
links. All contributions have a fixed parity at a given turn.
For each link count one plus the two contact colors in independent
alternating colorings of the blocks. The total modulo two is the
parity of the lift. Accordingly two odd returns to a common path
give an even ring whenever canceling their common links leaves
one simple ring.

Take a longest path $v_0,\ldots,v_t$ of distinct blocks from the
designated block with prescribed turns at its positive internal
indices. A first edge exists. Each allowed distance at the endpoint
offers two exit corners, provided it is strictly between zero and
$h$. Choose one link at each such corner. Neither returns immediately
to the predecessor, because that pair already has its unique link.
The targets are different for the same reason. They must be on the
path by maximality.

## Proof of Theorem 1

Write $h=3\cdot 2^{s-1}$ and $m=s+1$. Use the following periodic
list of $2m$ turn distances starting with the first positive index.
For $j=0,\ldots,s$ in succession use
$$
                       h-2^j,\qquad 1.
$$
These are all available distances. One full period allows a
continuous range of increments in steps of two. Indeed a turn $d$
has increment $2(h-d)$, and in units of two the first turns of
the pairs supply $1,2,4,\ldots,2^s$. Their subset sums fill
$[0,2^{s+1}-1]$, of span at least $h-1$. Every remaining scaled
increment is at most $h-1$, including zero at a coincidence, so
adding each preserves a full interval.

Consider a ring with at least $2m$ consecutive prescribed turns
and at most three further arbitrary turns. Let $L,U$ be the sums
of minimum and maximum weights. A turn with scaled increment
$q=h-d$ contributes $3q-h-1$ to $U-2L$ for $d>0$, and a coincident
turn contributes $-1$. One full period thus contributes
$$
 3(2^{s+1}-1)-m(h+1)+m(2h-4)=(m+4)h-5m-3.
$$
Every low contribution is at least $-(h-2)$ and alternates with
$2h-4$. The rest of the prescribed segment therefore costs at
most $h-2$. Each arbitrary turn costs at most $h+1$. Consequently
$$
 U-2L\ge m(h-5)-4\ge-1 .
$$
If the lifted length is even then the least power of two at least
$L$ is present. It is even and strictly less than $2L$. Therefore
a failure means that every lift is odd.

Each of the two returns at $v_t$ gives a simple ring with at least
$2m+3$ blocks by the girth hypothesis. Only the turn at the target
is uncontrolled. Suppose both returns are odd. Use the path
segment between the targets and the two exit links to $v_t$.
This is an even ring. It again has at least $2m+3$ blocks, of
which only the two targets and $v_t$ are uncontrolled. The same
interval calculation gives a dyadic cycle, proving Theorem 1.

## Proof of Theorem 2

Here $h=6$. At successive positive indices use the period
$$
                   1,\quad\{4,5\},\quad 3,\quad\{4,5\}.
$$
A set means that either distance can be used independently at
that position. Every comparison of returns will use at most five
turns outside a consecutive segment of prescribed turns. Uncontrolled
turns may have coincident contacts, contributing just one vertex.

### Why the arithmetic check stops

We show that in every comparison below, 60 or more consecutive
prescribed turns guarantee a dyadic length if the lift is even.
The contribution of a positive distance $d$ to $U-2L$ is $11-3d$.
A coincident turn contributes $-1$. A full period contributes at least $8-4+2-4=2$, and an incomplete period
costs at most six. Thus the prescribed part contributes at least
$15\cdot 2-6=24$. The other turns
in the actual rings below cost at most 21. There are
at most two uncontrolled endpoints and one joint departure turn,
each costing at most seven. Up to two other turns have distance
one or three and make positive contributions. A single return
has just one uncontrolled turn. Hence $U-2L\ge3$ for these rings.

There are two cases for the increments, again measured in
units of two.

* If some scheduled distance is five, it gives increment one.
  Every other scheduled choice in a flexible position gives one
  or two. Together these choices give a full range of span at
  least 30. This covers the remaining increments, each at most
  five.
* If there is no such five, the full periods contribute at least
  eight each. Three increments of two and one of three give
  every integer from two to seven. Adding all remaining increments
  preserves an interval with a loss of at most two at each end.
  Thus all even lengths from $L+4$ through $U-4$ occur in original
  units. Here $U-2L\ge 15\cdot8-6-21>12$.

In both cases the resulting even interval has upper endpoint
at least twice its lower endpoint, so it contains a power of two.

### Four alternatives at one place

The [checker](twelve.py) first verifies that for three through
59 prescribed turns and one arbitrary closing turn, every even
lift also permits a dyadic length. Any return in the construction
has at least three prescribed turns because $Q$ is simple and
triangle-free. Suppose no dyadic cycle exists. Every return must
therefore be odd.

At the endpoint if the distance choice is $\{4,5\}$, use its four
exits. Otherwise take the preceding block. It is at a positive
index since any return requires a cycle of at least four blocks.
This preceding block has the flexible choice. Keep the path
through that block as a common prefix and consider each of its
four exits. Number the incoming contact there zero, so their
contacts are $4,5,7,8$ around the block.

An exit to the prefix gives a direct return. If an exit leads
to a new block, append it and obtain another longest path.
At this child take the two exits prescribed at the terminal
distance $t'$, either one or three according to phase. Their
targets both lie on the common prefix since the immediate
predecessor is unavailable. Distinct children are distinct blocks
by simplicity of $Q$. Thus each of the four choices either gives
one direct return or gives two returns via its own child. The
latter option is available only when we took the preceding block.

### A complete finite test of the targets

Combine two distinct returns. Their different links after the
common prefix, together with the segment between their targets,
give a single ring. For two returns through one child the link
to that child cancels. This holds also when targets of different
branches coincide, with just one turn there. The parity calculation
makes every such comparison even.

Let the two target indices have absolute difference $g$. There
are $g-1$ scheduled interior turns and two target turns if $g>0$.
If $g=0$ there is one target turn and no interior. In addition
there is the following list $F$ of fixed turns.

* For returns through the same child use just the distance
  between its two exits, the circular distance from zero to $2t'$.
* For different branches use the distance between their two
  exit corners in $4,5,7,8$, together with one $t'$ per child used.

The number of blocks is $g+1+|F|$ and must be at least four.
For each of the 21 possible lists in the checker, every gap permitting
failure is at most twelve. The checker verifies this through
$g=60$, and for $g>60$ the long-segment calculation applies.

Translate the smallest index to zero. Every return target lies
in $\{0,\ldots,12\}$. Enumerate the four branches in the order of
their corners, using one index or an unordered pair of indices for
each. The two child exits can be treated in either order since
$t'$ is the same in every comparison and their distance from one
another is fixed. The checker discards a layout if any pair has
a gap already excluded for its fixed turns. This leaves four
layouts with four direct returns when the flexible block is
terminal. When children are allowed it leaves 108 layouts for
$t'=1$ and 184 for $t'=3$.

For each survivor try all four phases of the segment from the first
target to the last and every allowed distance word on it. Orient
each target block separately with the forward contact at zero and
the backward contact at the prescribed distance in the positive
direction. The first target never uses its backward contact in
a comparison, so this covers
the initial block as well. An incoming return may have any contact
$0,\ldots,11$, including a contact used by another link. For
different positions use the earlier contact's distance
from zero and the later one's distance from the backward contact.
At equal indices use the distance between the two return contacts.

The checker tries these assignments successively and rejects an
assignment as soon as any completed comparison permits a dyadic
length or fails to be even. No layout admits an assignment.
This proves Theorem 2.

Run `python3 research/boundary011/twelve.py` from the repository root.
The bit at position $j$ of the sumset integer represents attainability
of $j$. Each update is the union of shifts by the two weights,
or a single shift by one for coincident contacts.
All checked words have at most 65 blocks, so testing powers through
$2^{11}$ covers every possible sum. The finite check is on turn
choices and contact distances, with no search over graphs.
