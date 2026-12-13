# A linear supply of disjoint paths for every maximal cycle collection

**Written theorem, 13 December 2026.** Work in the hypothetical
[one-deficit minimum](../../docs/TERMINAL_SELECTION.md). Thus $B$ is
a finite nonempty simple graph with no simple cycle of length $2^k$
for $k\ge2$, of least order $n$ subject to
$\sum_v(3-\deg_B v)_+\le1$. Any counterexample to Erdős 64 would
ensure existence of such a graph. No degree ceiling is imposed.

Take **any** inclusion-maximal collection of vertex-disjoint simple
cycles. Write $F$ for their union and $A=V(F)$. A link is a simple
path between distinct vertices of $A$ with interior outside $A$,
using no edge of $F$. A chord counts. Ends on different cycles
are allowed. Write $\nu$ for the largest number of pairwise
vertex-disjoint links, including disjoint endpoints. Then
$$
                n+20\ \le\ 170\nu.                              \tag{1}
$$
Moreover, there is **one** integer $1\le L\le337$ for which more
than $n/57290$ pairwise vertex-disjoint links all have length $L$.
These guarantees hold for every choice of $F$, including a single
cycle with acyclic complement. Maximality does not mean maximum
size. No path lengths, cyclic orders of contacts or parent trees
have been prescribed.

The proof uses just order minimality, the degree bound with one
possible exception, and a classical matching theorem. The constants
are explicit and are not claimed optimal.

## 1. A restriction on every set of junctions

For any set $X$ of $h\ge1$ vertices and either fixed length 2 or
fixed length 4, take paths of that length joining distinct members
of $X$, with mutually disjoint interiors outside $X$. Their ends
may repeat. There are at most $2h-1$ paths.

Indeed two paths with the same pair of ends give a simple 4- or
8-cycle. Thus the represented graph on $X$ is simple. If it has a
nonempty subgraph of minimum degree three, that subgraph has fewer
than $n$ vertices because at least one internal vertex lies outside
$X$. By minimality it has a simple dyadic cycle. Replacing the edges
of this cycle by the specified paths preserves simplicity and
multiplies its length by 2 or 4. This is impossible. Peeling vertices
of degree at most two therefore bounds the number of edges by
$2h-1$, allowing zero for the final vertex. We will use this test
separately at the two lengths.

## 2. Deleting down to a pseudoforest costs a linear number of vertices

Suppose $B-X$ is a pseudoforest, meaning each component contains
at most one cycle. Then
$$
                         n\le17h-3.                             \tag{2}
$$

Write $U=B-X$, $u=|U|$, and count its isolates $i$, leaves $\ell$
and vertices of degree at least three $b$. Set $a=i+\ell$ and
$E=\sum_{\deg_U v\ge3}(\deg_U v-2)$. Summing degrees in each tree
and each unicyclic component gives $b\le E\le\ell$.
Call the possible degree-two vertex of **$B$** exceptional.
All but at most one of the $a$ vertices have at least two neighbors
in $X$. Using each as the middle of one length-two path gives
$a\le2h$ by section 1.

Call a vertex eligible if it is nonexceptional and has degree at
most two in $U$. Each has a neighbor in $X$. A triple is a
two-edge path in $U$ with both ends eligible. A collection of
vertex-disjoint triples has size at most $2h-1$. Extend each
end to a neighbor in $X$. Coincident ends in $X$ would give a
simple four-cycle. Otherwise use the length-four test.

For counting, use ordered pairs of adjacent vertices in $U$
whose **first** vertex is eligible. Their number is at least
$$
                      2u-\ell-2i-2b-2 .                         \tag{3}
$$
Eligibility will stay fixed through all deletions.

Break each cycle by deleting one edge. If possible use an edge
with both ends ineligible, losing no counted pairs. Otherwise
there is a triple along the cycle. Indeed the two neighbors of
an ineligible cycle vertex are eligible, or all vertices are
eligible. Break an edge preserving that triple, possible even
on a triangle. If $z$ is the maximum number of disjoint triples
in the resulting forest, at most $2z$ counted pairs were lost.
The preserved triples in different components are disjoint.

In a forest all triples can be hit by $z$ vertices. Root each tree
and choose a remaining triple whose vertex nearest the root has
greatest depth. Mark that vertex and discard every triple containing
it. Any remaining candidate that met the chosen triple would have
contained the mark, since both nearest vertices lie on the root
path to the intersection and the candidate's is no deeper. Thus
the choices are disjoint. This gives a hitting set of size at most
$z$, and disjointness requires at least $z$.

Remove these $z$ vertices. Removing a vertex of original degree
at most two loses at most four ordered pairs. A vertex of original
degree $d\ge3$ is ineligible and loses at most $d$ pairs, at most
$4+(d-3)$. Hence at most $4z+E-b$ pairs disappear in this step.
Each remaining vertex has at most one eligible neighbor, since a
triple would otherwise survive. Counting by the second vertex
leaves at most $u-z$ pairs. From (3),
$$
  u\le\ell+2i+b+E+2+5z\le3a+2+5z\le16h-3.
$$
Adding $h$ proves (2).

## 3. A small set hitting all links

Apply Gallai's disjoint $A$-paths theorem to $H=B-E(F)$.
There is a set $S$ meeting every link with $s=|S|\le2\nu$.

For completeness this consequence follows from the classical
Tutte–Berge matching formula. In $H$ double every vertex outside
$A$ into two adjacent twins, joining all copies across each old
edge. Let $p$ count the doubled vertices before doubling. The
matching number is $p+\nu$. Start with the $p$ twin edges. A
link lifts to an augmenting path by traversing each twin pair in
order, and disjoint links lift disjointly. Conversely the symmetric
difference with a maximum matching supplies at least the increase
in cardinality many disjoint augmenting paths. They project to
disjoint links because every internal twin is paired with its mate
and all vertices of $A$ were unmatched.

Take a vertex set maximizing odd components after deletion minus
number deleted in the doubled graph. If just one twin was deleted,
restore it. It joins only the component of its mate, changing the
odd count by at most one, so the maximum is maintained. Thus the
deletion removes a set $D$ of terminals in $A$ and both copies of
a set $T$ outside $A$. Each remaining component is odd exactly
when its number $a_j$ of terminals is odd. The matching formula
$2(p+\nu)=2p+|A|+|D|+2|T|-\#\{j:a_j\text{ odd}\}$ gives
$$
             \nu=|D|+|T|+\sum_j\lfloor a_j/2\rfloor .
$$
In $H$ delete $D,T$ and all but one terminal per nonempty
terminal set in each remaining component. This costs at most
$2\nu$ vertices and meets every link.

## 4. From a link obstruction to a pseudoforest

Maximality means $B-A$ is a forest. Each tree component of
$B-(A\cup S)$ touches at most one surviving vertex $x$ of $A$.
Otherwise a path in that tree, with its attachment edges, gives
a link missing $S$. No edge outside $F$ joins two surviving
vertices of $A$, for the same reason.

We have $s\ge1$. If there were no links, each tree of $B-A$
could touch only one cycle vertex. A singleton would have degree
at most one, and a nontrivial tree would have at least two leaves
of degree at most two in $B$. Both are impossible. With no tree
there would be only the cycle edges, also impossible. In particular
$F$ is nonempty, since minimum degree at least two forces a cycle.

Call $x$ a root to remove if some such tree has at least two
distinct neighbors of $x$. Choose one witnessing tree per root.
These trees are nontrivial and distinct. Ignore at most one tree
containing the exceptional vertex.

* If a leaf misses its root, that leaf has at least two neighbors
  in $S$. Choose a two-edge path through the leaf between them.
* Otherwise take two leaves. Each touches the root and has at
  least one neighbor in $S$. Connect those neighbors via the two
  leaves and their common root. Coincident neighbors would give
  a four-cycle. This gives a length-four path.

Within each class all the interiors are disjoint and avoid $S$.
Section 1 bounds the number of roots by
$1+2(2s-1)=4s-1$. Add the roots to $S$ to give $X$ with
$h\le5s-1$. After deletion, each remaining outside tree attaches
by at most one edge to the surviving part of $F$. Consequently
$B-X$ is a pseudoforest, including when whole cycles of $F$
survive. Now
$$
                n\le17h-3\le85s-20\le170\nu-20 .
$$

## 5. One common length

Take $\nu$ disjoint links of lengths $l_j$. They consume
$\sum_j(l_j+1)\le n$ vertices, so $\sum_j l_j\le169\nu-20$.
If $f$ is the largest multiplicity of a length from 1 through 337,
$$
  169\nu+20\le\sum_j(338-l_j)_+
              \le f\sum_{k=1}^{337}(338-k)=337\cdot169 f.
$$
Thus $f>\nu/337>n/57290$. All paths are selected in the original
graph. The argument does not contract a path of arbitrary length.

## A control with enough individual weight

The simultaneous disjointness of the links does not imply simultaneous
disjointness of the arcs they shorten. Here is a family where this
distinction blocks descent even at the exact weight threshold.

Let $M=2^s$ with $s\ge3$. Take the cycle on residues modulo $M$
and match each even $i$ to $i+M/2+1$. This bijects the even
residues onto the odd ones, and all matched pairs are nonconsecutive.
Replace **every** edge by a three-edge path, with separate fresh
interiors. Let $C$ be the expanded cycle of length $3M$. It is a
maximal collection by itself, since deleting it leaves disjoint
edges. The $M/2$ expanded matching edges are vertex-disjoint links
of common length three in a graph of order $4M$.

Each shorter arc has length $3(M/2-1)$, giving a positive saving
$3(M/2-2)$ with largest power-of-two divisor exactly two. Thus the
individual weights sum to **$M$**. Yet each arc uses more than
one third of the edges of $C$ and at most two can be edge-disjoint.
Their combined weight is at most four, below $M$.
Indeed every simple cycle has length divisible by three, since one
must traverse a whole replacement path on entering its interior.
The least odd part is exactly three, attained by $C$.

This graph has degree-two vertices in the subdivided paths. It is
a counterexample to using the path count and the individual weights
alone, and satisfies neither the minimum-degree nor the minimality
hypothesis. The third incidences at interior vertices must still
be exploited.

## Remaining step

This forces many disjoint paths **simultaneously** even in the
irregular case, independently of the supplied cycles' lengths.
For one cycle the arcs between the two ends of different paths
can still cross or nest. For several cycles the paths can run
between different cycles and the distances along each cycle still
matter. A common length is not necessarily a power of two.
Even a power-of-two link length says nothing by itself about the
sum of the intervening arcs. The missing step is to force enough
compatible length changes for [descent](../../DescentChallenge.lean)
or another contradiction. Erdős 64 remains open here.

This is a written proof using the standard matching formula.
The earlier [kernel checks](../../verification/research013/README.md)
apply to the unchanged formal inputs. They do not certify this
argument.
