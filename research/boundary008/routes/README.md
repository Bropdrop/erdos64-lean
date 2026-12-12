# Simultaneous shortcuts after deleting the terminals

Use the [one-exception minimum](../../../docs/TERMINAL_SELECTION.md).
The hypotheses here include **global** order minimality for that
problem. In particular every nonempty finite simple graph on at most
$|V(K)|$ vertices with deficit $D=\sum_v(3-d(v))_+\le1$ has a simple
cycle whose length is a power of two at least four. The ambient graph
$B$ and its subgraph $K=B-r$ both avoid all such cycles. The neighbors
of $r$ are the degree-two terminals of $K$. Their number is two in
case R and three in case C. All other vertices of $K$ have degree at
least three in R and exactly three in C. Distinct terminals have no
common neighbor since that would give a C4 through $r$.

We derive additional necessary conditions. A power $P$ denotes $2^k$,
$k\ge2$. In the positive shift $Q+1$ we allow $Q=2$ as well as
$Q=2^k$ for $k\ge2$. Powers can vary between witnesses. Every path and
cycle below is simple. The arguments are written proofs, outside Lean.

A separate [block theorem](BLOCKS.md) uses the
[ring and bridge tests](RINGS.md). In R, writing $m$ for the largest
2-connected block order, it yields $|V(K)|<8m^4\cdot 2^{\lfloor m/2\rfloor}$ without a
path-spectrum interval hypothesis. The [joining barrier](JOINS.md)
explains a limitation on improving the repeated-copy threshold.

## Two tables of prescribed turns in R

Let $x,y$ be the two terminals in R and first assume they are
nonadjacent. Write $A=N_K(x)$ and $C=N_K(y)$. These are disjoint
two-element sets. For each length family put a mark in cell $(a,c)$
of the two-by-two table if some $x,y$ path in that family starts with
$xa$ and ends with $cy$.

**Theorem.** Both the $P$ table and the $Q+1$ table cover **every
row and every column**. In particular there are two paths of each
family that start and finish differently. The powers are not required
to coincide. If $h\in A$ has degree at least four, then its mate
$a\in A$ is cubic and the entire $a$ row in the $Q+1$ table is
marked. There is also a $P-1$ path starting with $xa$.
The last assertions hold with the two ends interchanged as well.

For the power table we recall the argument in the terminal formulation.
Delete $x$ and add $ay$. This is a new edge as $x,y$ have no common
neighbor. Only the other neighbor of $x$ can be deficient. A dyadic
cycle has to traverse $ay$, and replacing this edge with the new
initial step $xa$ opens it to a path of the same length.

For the positive shift delete **both** $x,y$, giving $U$. Choose
$a\in A$ and add edges from $a$ to **both** members of $C$. If one
edge is already present, it gives the path of length three. Otherwise
only the unused member of $A$ can remain deficient. A forced dyadic
cycle must use at least one new edge. It cannot use both. They would
be consecutive, and replacing their common endpoint $a$ by $y$ would
produce a simple cycle of unchanged length in $K$. Indeed $y$ was
absent from $U$ and the rest of the cycle avoids $a$. So exactly one
new edge $ac$ is used. Its removal gives an $a,c$ path of length $P-1$
in $U$. Prepending $xa$ and appending $cy$ gives the required
$P+1$ path. The same proof gives each column. In any two-by-two
table with no empty row or column two marks occur in distinct rows
and columns. If a given mark lacks its diagonally opposite mark, both
other cells have to be marked.

For the high-neighbor claim, both neighbors of $x$ cannot have degree
above three, since deleting $x$ would leave only $y$ deficient. If
$h$ is high, adding just $ac$ in $U$ for **either** $c\in C$ leaves
at most the other member of $C$ deficient. This proves both marks.
Finally delete $xh$ in $K$ and add $xy$. This leaves only $x$ of
degree two. The forced dyadic cycle uses $xy$ and at $x$ it must use
$xa$. Opening gives a $P-1$ path with that first edge. In particular
when both terminals have a high neighbor, at least three of the four
positive-shift cells are compulsory.

## A long power path despite only two choices

Let $g$ be the girth of $B$. In case R there is a terminal path of
power length **strictly greater than $g$**. In particular $B$ has a
cycle through its exception of length $P+2$ with $P>g$.

Indeed for nonadjacent terminals every $x,y$ path has length at least
$g-2$ by closing it through $r$. There is at most one power at least
four in the integer interval $[g-2,g]$. If no longer power works,
the two distinct-turn paths in the power table have the same length
$P\le g$. They must meet in the interior or their union is a simple
cycle of length $2P$. At a shared interior vertex the two prefixes
are distinct because the first steps differ, and the two suffixes are
distinct because the last steps differ. Each union contains a cycle.
Consequently $2P\ge 2g$ by adding their lengths. Equality makes $g=P$,
impossible in $B$. This is the [two-girth argument](../../../Erdos64/PathFan.lean)
with the additional lower bound coming from $r$.

For adjacent $x,y$ the triangle through $r$ gives $g=3$. Identify
$x,y$ and drop their edge. There is no common neighbor and the merged
vertex has degree two. Thus a dyadic cycle is forced and opens to a
power-length path from $x$ to $y$, necessarily longer than three.

## The cost of missing two opposite marks

Again use nonadjacent terminals in R. Suppose two diagonally opposite
cells $(a,c),(b,d)$ of the $Q+1$ table are both absent. Then all four
neighbors are cubic by the high-neighbor result. In $U$ add **both**
$ac$ and $bd$, each absent by the length-three test. All contact degrees
are restored. A dyadic cycle is forced, and it must traverse both new
edges. Using just one would open to the corresponding missing mark.
The two edges are disjoint. Deleting them yields two vertex-disjoint
paths in $U$ of total length $P-2$. Their pairing forces one of the
following outcomes.

* There are two vertex-disjoint cycles of $K$, one through $x$ and one
  through $y$, of total length $P+2$. This is the pairing $ab,cd$,
  closed separately via $x$ and $y$.
* A simple cycle in $K$ passes through both $x,y$ and has length
  $P+2$. This is the pairing $ad,bc$, joined via $x,y$.

Thus the two-mark case in the positive-shift table carries extra
disjointness information. The second outcome does not assert that the
two paths have the same length.

## A simultaneous alternative in C

Suppose the three terminals $x,y,z$ are independent. For any
$a\in N_K(x)$, at least one of the following exists.

1. A $Q+1$ path from $x$ through $a$ to one of $y,z$, avoiding the
   remaining terminal.
2. A $P$ path between $y,z$ avoiding **both** $x$ and $a$.

Delete all three terminals. The six distinct neighbors lose one
incidence each. Join $a$ to all four members of $N_K(y)\cup N_K(z)$.
An existing edge gives the first conclusion with $Q=2$. Otherwise
at most the unused neighbor of $x$ is deficient. A forced dyadic cycle
uses one or two new edges, since all are incident to $a$. One gives
the first outcome as in R. With two, their other ends cannot come
from a single terminal, since replacing $a$ by that terminal would
give a dyadic cycle in $K$. They come from different terminals.
Delete $a$ from the cycle and append the two original terminal edges
to obtain the second path, of unchanged length.

## What these tests leave open

The shifted paths arise **simultaneously as existence requirements** in
the same graph. In particular these tests use the ability to choose a
star of several new incidences at one vertex. They do not choose the
power common to two different paths. A path of length $P-1$ and one
of length $P+1$ at the same scale must meet in the interior, but they
may use the same terminal arm. Likewise the long power path need not
carry a shortening by two that preserves simplicity. No contradiction
for arbitrary orders is claimed.
