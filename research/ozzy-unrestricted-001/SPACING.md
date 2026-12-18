# A sharp local spacing bound at degree-two ports

The short written argument below gives nine. The
[extension check](#a-computer-assisted-bound-of-twelve) raises
the gap to **twelve**, forcing circumference at least **37** for
three attachments in the application. The bound twelve is sharp
under the local hypotheses.

Use the same conditional minimum as [packet 048](../boundary048/shift/README.md).
Let $H$ have least order among nonempty finite simple graphs with no
dyadic cycle and $D(H)\le2$, where $D$ sums $(3-\deg v)_+$ over all
vertices. A dyadic cycle is a simple cycle with length a power of two
at least four. The argument allows arbitrary degrees. Every smaller
nonempty simple graph with deficit at most two has a dyadic cycle.
In particular every nonempty vertex-proper subgraph of $H$ has deficit
at least three.

**Claim.** Let $C$ be a longest cycle in $H$. Let $K$ be a subgraph
off $C$ with more than three vertices and $D(K)=3$. It has exactly
three degree-two vertices, called ports. For any two ports $u,v$ and
any attachment edges $xu,yv$ to $C$, the contacts $x,y$ are distinct
and both arcs between them on $C$ have length at least nine.
Each such pair supports two distinct even detour lengths $P,Q+2$
through $K$, where $P,Q$ are powers of two at least four.

In particular a component of $H-V(C)$ of order greater than three,
containing neither degree-two terminal of $H$ and having exactly three
edges to $C$, forces $|C|\ge27$. Indeed its deficit is at most three,
hence exactly three. Each port needs an attachment since its degree in
$H$ is at least three. Apply the claim to the three consecutive pairs.
With more attachment edges the claim still applies to pairs of distinct
ports whenever $D(K)=3$. Extra edges can be ignored in that case.

There is a version for **any prescribed pair of endpoints**. Take a
longest simple path between them and a subgraph $K$ off that path
with the same hypotheses. The part of the path between the contacts
has length at least nine by the same replacement argument. For a
longest path between the two terminals every exterior component
is terminal-free. A component of order greater than three with
three attaching edges therefore gives three contact positions
spanning at least 18 edges of the path.

## Two independent repairs

A leaf or isolate could be peeled at a strict decrease in deficit,
so the only deficient vertices are the three ports $u,v,w$. The
graph $K$ is connected by the deficit lower bound on each component.
It has no cut vertex $z$. Otherwise choose a component $Y$ of $K-z$
containing at most one port. If $z$ has one neighbor in $Y$, then $Y$
has deficit at most two. If it has at least two neighbors there, then
$Y$ together with $z$ has deficit at most two. Both are impossible.

Add one vertex joined to $u,v$ only. This is the two-edge attachment
used by the [boundary deletion lemma](DEVINE.md), here applied to
$K$ in isolation. The added vertex and $w$ each have deficit one.
There is room because $C$ was omitted. A forced dyadic cycle must
use the new vertex. It opens to a simple $u,v$ path of length $P-2$.
If $x=y$, the two actual attachments close this path into a dyadic
cycle. Hence $x\ne y$, and the detour has length $P$.

Instead identify $u,v$ in $K$, dropping loops and duplicate edges.
If they are nonadjacent they have at most one common neighbor, by
square exclusion. The merged degree is at least three and a duplicate
can increase the deficit elsewhere by at most one. If adjacent they
cannot share a neighbor since deleting that common neighbor would
disconnect the pair from the rest of $K$. The merged degree is then
two, and no other degree changes outside the pair. In either case
the total deficit is at most two including the old deficit at $w$.
A forced dyadic cycle must use the merged vertex. Choose preimages
of its two incident edges. They must use different original ports,
since otherwise the cycle already existed in $K$. Opening gives a
simple $u,v$ path of length $Q$, hence a detour of length $Q+2$.
This strengthens the common-neighbor case of the
[packet 040 comparison](../boundary040/minimum/COLLAR.md).
The extra unit in the two-deficit minimum ensures $Q\ge4$ even
when simplifying a duplicate edge. The even detour lengths differ
modulo four.

## A path of at least six edges between the ports

Suppose every $u,v$ path in $K$ has length at most five. Then
$P=Q=4$, giving paths of lengths two and four. Write $u,t,v$ for
the shorter one. If $t$ is the first or last interior vertex of the
longer path, the other three edges of that path close a square with
one edge of the shorter one. If instead the longer path is
$u,a,t,b,v$, the graph $K-t$ connects $a,b$ by a simple path
avoiding $u,v$, which are leaves there. This path has length at
least three. An edge $ab$ gives the square $u,a,b,t,u$ and a
two-edge path closes a square through $t$. Prepend $u,t,a$ and
append $b,v$ to obtain a simple $u,v$ path of length at least six,
a contradiction. The two paths therefore form a hexagon, labelled
$0,1,2,3,4,5$ in order with $u=0$ and $v=2$.

Start with this hexagon. At each step the current subgraph is
2-connected. An ear is a path with distinct ends on the current
subgraph, new internal vertices and new edges, possibly just a missing
edge. Adding an ear preserves 2-connectivity, as is seen by deleting
any one vertex. Any current vertex with another incidence in $K$
starts an ear. For an incidence leaving the current vertex set,
use connectivity of $K$ minus the starting vertex to return to the
subgraph and stop at first contact.

No ear end is $0$ or $2$, since those two vertices already have
their full degrees. Every ear has at most three edges. Indeed by
vertex Menger there are two vertex-disjoint paths in the current
subgraph from $\{0,2\}$ to the two distinct ear ends, in some
order. Each has positive length and concatenating with the ear
gives a $0,2$ path of length at most five.

Here is the full short check. A triple lists the two ends and the
number of edges of an ear. Fresh vertices have labels $6,7$ in order
from the smaller end when both are needed. Keep only choices that
avoid squares, octagons and $0,2$ paths longer than five.

| First ear | Possible second ears |
|---|---|
| $(1,3,1)$ | none |
| $(1,4,2)$ | none |
| $(1,5,1)$ | none |
| $(3,4,2)$ | $(3,5,3)$ |
| $(3,5,1)$ | none |
| $(3,5,3)$ | $(3,4,2),(3,5,3),(4,5,2)$ |
| $(4,5,2)$ | $(3,5,3)$ |

For each candidate ear of length $e$, the new cycles have lengths
$e$ plus the simple path lengths between its ends before insertion.
Enumerate simple paths from $0$ to $2$ after insertion for the other
test. Run `python3 -I check_spacing.py` in this directory to reproduce
the table and the four-port check below.

The hexagon cannot have an ear $(3,5,3)$ in $K$. At least one
of its two new vertices would need another edge, since only one
vertex other than $0,2$ can have degree two in $K$. Yet no legal
second ear starts at either of these vertices. For each other
first ear, any possible second ear is precisely such a forbidden
ear of the original hexagon. Before and after any one ear the
subgraph has at least four degree-two vertices, so another ear
is required. This contradiction proves there is a simple $u,v$
path of length at least six.

Its detour length $L$ is at least eight. Replacing either rim arc
by the detour shows both arcs have length at least $L$ by maximality.
An arc of length eight would force $L=8$ and form a sixteen-cycle.
This proves the claim.

## A computer-assisted bound of twelve

**Local claim.** Let $K$ be any finite simple 2-connected graph
of order above three without dyadic cycles. Let $u,v$ be degree-two
vertices and allow at most one other vertex of degree two. Write $M$
for the maximum length of a simple $u,v$ path. Then for each
$d\in\{3,4,5,6\}$,
$$
          M\ge13-d\quad\text{or there is a path of length }d
          \text{ between }u,v.
$$
This form requires no conjectural minimum, certificate input or
upper bound on the order of $K$. Its proof uses finite exhaustion.

In particular $M\ge6$. In the longest-cycle setting above, let $g$
be the length of either arc between $x,y$. We have $M+2\le g$.
If $8\le g\le11$, take $d=14-g$. Now $M\le12-d$ so the path of
length $d$ is forced. With the attachment edges and the chosen arc
it forms a 16-cycle. Thus both arcs have length at least 12.
The same works for the segment in the longest-path version.
Three attachments now force circumference at least 36. At equality
every gap is 12. The forced power return at each pair has length
4 or 8 by maximality. Four closes with the gap to 16, and eight
closes with the complementary arc of length 24 to 32. This rules
out equality, giving 37. On a longest path the span is at least 24.

### Exhaustion proof

Fix $g=14-d$. A counterexample to the local claim has every
$u,v$ path of length at most $g-2$, with no path of length $d$.
Equivalently in this range a path of length $k$ must satisfy
$k\le g-2$ and $k+g+2$ must avoid powers of two. These conditions
persist on taking subgraphs containing the ports.

1. By 2-connectivity there is a cycle containing $u,v$. Its two
   arcs have lengths $1\le p\le q\le g-2$. A triangle would isolate
   the pair upon removing its third vertex. The initial graph
   is the cycle on $0,\ldots,p+q-1$ with ports $0,p$. Test all
   choices obeying the two path restrictions with $p+q>3$ and
   $p+q$ non-dyadic.
2. Maintain this 2-connected graph under ear insertions as in the
   written proof. Both ports already have degree two and cannot be
   ear ends. Every ear has length at most $g-4$ by the disjoint
   links argument, because the links to the two ports together use
   at least two edges. Test all distinct nonport ends and all lengths
   from one to this bound. A one-edge ear needs a missing edge.
   A path of fresh interior vertices is unique up to new labels.
3. Reject an ear if its length plus any old path length between
   its ends is dyadic. After insertion reject if any port path
   violates the restrictions. Both tests are direct DFS through
   unused vertices, stopping upon reaching the target.
4. Among degree-two vertices other than $u,v$, select the two
   with fewest surviving options, breaking ties by label. At
   least one of these two must gain an edge in the purported
   completion, so some legal ear starts at one of them. Branch
   on the union of their options, counting a common option once.
   Fewer than two such vertices would be an unresolved case and
   cause the program to fail. An empty union of options rules
   out this branch.

Thus a true completion supplies a surviving branch until the
program reports an unresolved case. There are no such branches.
The order and depth guards also fail the run if reached. The
largest order observed was 31. No pruning by a guessed order or by
isomorphism is used.

| Gap | Initial cycles | Nodes including roots | Maximum depth | Largest order |
|---|---:|---:|---:|---:|
| 8 | 9 | 36 | 2 | 10 |
| 9 | 14 | 838 | 5 | 20 |
| 10 | 20 | 6,928 | 6 | 26 |
| 11 | 28 | 79,823 | 8 | 31 |

    g++ -O3 -Wall -Wextra -std=c++17 check_gaps.cpp -o /tmp/check_gaps
    /tmp/check_gaps
    python3 -I check_spacing.py

### A sharp local example

On a 46-cycle join positions $0,12,29$ to $v,w,u$ respectively
in a disjoint copy of the [seven-vertex bead](../boundary007/controls/README.md).
Its edges form triangles $vac$ and $wbd$ plus the edge $ab$ and the
path $c,u,d$. The exterior is 2-connected with deficit three.
The simple cycle lengths, checked by adding edges one by one and
enumerating paths before each addition, are
$$
 \{3,5,6,7\}\ \cup\ [17,25]\ \cup\ [33,37]\ \cup\ [39,42]\ \cup\ \{46\}.
$$
There is a gap of twelve and no longer cycle. The 43 degree-two
vertices on the rim preclude the global minimum hypothesis.

## Four ports can break the local conclusion

Take a 28-cycle labelled from 0 to 27 in order. On six fresh
vertices use the three paths
$$
             a,b \qquad a,p_0,b \qquad a,p_1,p_2,p_3,b .
$$
Add $p_i$ to $7i$ as an edge for each $0\le i\le3$. The exterior
component is 2-connected, all its vertices have total degree three,
and its internal deficit is four. Its contacts are spaced seven
edges apart. The complete simple-cycle spectrum of this graph is
$$
  \{3,5,6,10,11,12,13,14,18,19,20,21,22,24,25,26,27,28\}.
$$
Thus the rim is longest and there is no dyadic cycle. This tests only
the local extension of the argument. The rest of the rim has 24
degree-two vertices, violating the global minimum hypotheses.

For four single attachments in general, adding a vertex to two
chosen ports leaves two unused deficits plus the new vertex's
deficit, three in total. The boundary deletion lemma cannot force
a prescribed pair in this calculation. Even avoiding unused ports
as internal vertices would not create a longer path in the six-vertex
example. The proof leaves open whether the global hypotheses impose
additional restrictions in the four-port case.
