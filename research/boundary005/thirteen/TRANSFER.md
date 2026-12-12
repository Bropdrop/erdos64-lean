# A simple cycle in a K₄ lift need not descend

There is a natural way to use K₄ covers for arbitrary properly
three-edge-coloured simple cubic graphs. Identify the colours with the
three nonzero elements 1, 2, 3 of the Klein group, with bitwise XOR as
addition. For a graph X form the graph Y on pairs (v,s) for v in X and
s in the Klein group. Each edge uv of colour c gives the four edges
(u,s)(v,s+c).

Projection to X is a four-sheet cover. Projection to s is a K₄ cover of
sheet count |V(X)|, since each vertex has exactly one incident edge of
each nonzero colour. Thus a short-cycle theorem for K₄ covers gives
cycles in Y. The implication that *the projected edge support of any
such simple dyadic cycle contains a simple dyadic cycle in X* is false.

## A 14-vertex example

Use distinct vertices a,b,1,2,3,4,A,B,C,D,E,F,G,H. In the next table each
row gives a path by listing vertices in order, and the successive edge
colours in the same order. Digits in the first column are vertex names.

| Path | Colours |
| --- | --- |
| ab | 1 |
| a1234b | 2 1 2 3 2 |
| aABCDEFGHb | 3 1 2 1 2 1 3 2 3 |
| 1C | 3 |
| 2D | 3 |
| BE | 3 |
| 3G | 1 |
| 4H | 1 |
| AF | 2 |

The first three paths are internally disjoint. Each of the remaining six
edges joins two different, previously nonadjacent vertices and supplies
the unique missing colour at both endpoints. Thus X is simple, cubic
and properly three-edge-coloured. The two long paths both have XOR sum
zero. Travel from a to b on the single edge, return by the five-edge
path, then take the same single edge and return by the nine-edge path.
Starting on sheet zero in Y gives the following cycle, with the last
return suppressed.

    (a,0) (b,1) (4,3) (3,0) (2,2) (1,3)
    (a,1) (b,0) (H,3) (G,1) (F,2) (E,3) (D,1) (C,0) (B,2) (A,3)

Every step adds the displayed edge colour, including the last edge
from (A,3) back to (a,0). The 16 vertices are distinct. Only a and b
occur twice in projection, in both cases on different sheets. The
projected **edges** form exactly the theta consisting of the first
three paths. Each interior has degree two in that support, so a simple
cycle uses two entire paths. Its only possible lengths are 6, 10 and
14. None is a power of two.

The full graph X has, for example, the simple four-cycle 1,2,D,C,1.
Thus the example rules out descent based on a single cycle's projected
edges. It does not rule out arguments that use other edges, choose
another cycle in the lift, or impose stronger conditions on the base.
