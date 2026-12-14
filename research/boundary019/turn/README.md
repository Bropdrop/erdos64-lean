# Many returns or four-edge departures along a prescribed path

Here is a computer-assisted consequence of two forbidden lengths. It
uses all available edges from the path and does not bound the degrees.
The finite local checks below are independent of any graph census.

**Theorem.** In a finite simple graph $H$ without cycles of lengths
4, 8 or 16, fix a simple $x,y$ path $Q$ of length $m$. Assume
there is no simple $x,y$ path of length $m-1$ or $m-2$.
Let $b$ count vertices of $H$ other than $x,y$ with degree below three.
A return is a simple path with distinct ends on $Q$, internally off
$Q$, using no edge of $Q$. Its span is the distance between its ends
**along** $Q$.

Take any $t$ disjoint intervals of 31 consecutive vertices on $Q$.
In at least $t-b-4$ of these intervals we can select one of the following.

* An endpoint of a return of length at most eight and span at least ten.
* The start of a four-edge simple path with all four further vertices
  outside $Q$.

All the paths in the second alternative can be taken **pairwise
vertex-disjoint**. The first alternative counts intervals with an
endpoint. The returns themselves may meet, including at a common hub.

**Triangle application.** Take the [triangle exterior](../../boundary018/TRIPLES.md)
of a cubic one-deficit minimum. Every pair $x,y$ of its contacts
admits a path of length $P-2$ for some power of two $P\ge4$.
For **every** such path, either shorter length by one or two would
give a simple $P$-cycle through the original triangle. Here $b=1$.
Taking $t=\lfloor(P-1)/31\rfloor$, if $r$ intervals have the first
alternative, $H$ has at least
$$
                       P-1+4\max(0,t-r-5)
$$
vertices. The same applies with arbitrary degrees away from a cubic
triangle if all exterior vertices have ambient degree at least three.
Indeed the three contacts are still distinct by square exclusion, and
the same [contact split](../../boundary018/README.md#3-a-triangle-forces-a-path-for-each-pair)
forces the paths. The argument gives a condition at each actual scale,
with no lower bound here on $P$.

## Two finite facts

1. On a path with vertices $0,\ldots,30$, give each of $9,\ldots,21$
   a chord of span at most nine. There is a cycle of length 4, 8 or 16,
   or a simple path from 0 to 30 of length 28 or 29. This shortens the
   required run in the [earlier flexible path test](../../boundary012/contacts/README.md)
   when only two savings matter.
2. Start with the nine-edge path $0,\ldots,9$. Attach a nonempty
   connected set $W$ of other vertices, including a specified root $v$
   adjacent to the path. Every member of $W$ has degree at least three
   within the combined graph. Suppose no simple path of three edges
   in $W$ starts at $v$. If there are no cycles of length 4, 8 or 16
   and no simple paths from 0 to 9 of length 7 or 8, then **both** of
   these alternatives for going from 0 to 9 are available. One path
   has length ten. Another has length in $[3,6]$. All paths here are
   simple. We need no disjointness of these alternatives on the same
   interval.

## Proof of the theorem

Use every interval having a return of the indicated kind for the first
alternative. In each remaining interval take a vertex $u$ among the
middle thirteen having no chord of span at most nine on $Q$. This is
possible by fact 1, since every such chord stays in the interval.
Replacing the subpath by a shorter one from the fact would keep a
simple path with the same ends, and would save one or two. There is
also no longer chord at $u$ by the first alternative.

Skip the interval if $u$ has degree below three. Otherwise choose any
neighbor $v$ of $u$ outside $Q$. If possible take four edges starting
with $uv$, staying outside $Q$ after that edge and repeating no vertex.
Two such paths in different remaining intervals cannot meet. Indeed
at a meeting minimizing the sum of the prefix lengths the two prefixes
meet only there. They give a return of length at most eight with span
at least nineteen, since the starts are in different middle thirteens.

If this departure fails, the component $W$ of $H-V(Q)$ containing $v$
has no three-edge simple path starting at $v$. Every member of $W$ is
at distance at most two from $v$ within $W$. Thus all its neighbors
on $Q$ are within nine positions of $u$, or there is a return from
$u$ of length at most four and span at least ten. These neighbors are
therefore all in the interval. Any two of them can be joined through
$W$ in at most six edges, so their span too is at most nine. In
particular the components obtained for different remaining intervals
are disjoint. Skip any interval with a vertex of degree below three in
its component. All skips so far together cost at most $b$, since a
middle vertex cannot be $x,y$ and no component contains a vertex of $Q$.

Enclose the neighbors of each remaining such component in a segment of
ten consecutive vertices within its interval. Keep just the segment
edges and the component with its attachments. This retains all degrees
in the component. A simple route across this segment of length seven
or eight could be used in $Q$ to save two or one. Thus fact 2 applies.
If there were five such intervals, in one take a shortcut saving
$s\in[3,6]$ edges. In $s-2$ of the others use the ten-edge routes,
each costing one extra edge. The net saving is two. The segments and
their components are disjoint, and each replacement meets the unchanged
path only at the two junctions. Hence this is a simple path of the
forbidden length $m-2$. At most four intervals remain unaccounted for,
as claimed.

## Replaying the finite facts

Run from the repository root

    python3 research/boundary019/turn/check.py

This is a direct exhaustive verification. The complete search trees are
small enough to reconstruct on every run. An exclusion uses a simple
path found with explicit visited vertices. For a cycle it finds length
3, 7 or 15 between the proposed ends **before** adding an edge. For
an end path or outside depth it tests **after** adding it. Each reason
persists in every extension. A surviving leaf raises an error.

For fact 1, pick a middle vertex without a chord and branch over a
single incident chord in the proposed supergraph. Spans two or three
immediately save one or two, and seven immediately gives an eight-cycle.
This leaves $4,5,6,8,9$ in either direction. Each node covers a new
required vertex. The order of choosing vertices imposes no constraint
on which graph can be realized.

For fact 2, discard extra edges between base vertices. Keep all edges
incident to $W$. Try one initial neighbor of the root on the path, up
to reversing the base. At the first outside vertex still below degree
three, some missing edge must go to an existing nonneighbor or a new
vertex. A single fresh label represents every new choice by relabeling
in order of first use. Keep all options even for already saturated
vertices as the other endpoint. The process terminates because the
tree of fresh vertices has depth at most two from the root and each
vertex generates at most two children. A completed branch would be a
subgraph of the proposed graph with the necessary degrees. To force
a shortcut we forbid end lengths 3 through 8. Separately, to force a
one-edge increase we forbid 7, 8 and 10. The assumptions already
exclude lengths 7 and 8 in each test.

| Test | Branch nodes | Excluded by depth | By cycle | By end path |
|---|---:|---:|---:|---:|
| Chords | 2885 | 0 | 23589 | 2377 |
| Shortcut | 2610 | 3338 | 24138 | 4534 |
| Increase | 1760 | 3260 | 13490 | 4554 |

## Remaining obstruction

Neither alternative ensures a return of the exact useful span.
A four-edge departure may continue to a distant part of $H$, and
different wide returns need not be compatible as simultaneous
replacements. The theorem does not rule out the triangle case.
