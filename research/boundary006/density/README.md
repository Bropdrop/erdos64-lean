# Excluding the residual budget-nine cases

**Computer-assisted theorem.** Suppose a counterexample to the
Erdős–Gyárfás conjecture is minimal first by vertex count and then by
edge count. If it has $h\ge11$ vertices of degree at least four, then
its order $n$ satisfies
$$
    n\ge 3h+10.
$$
This implication uses no published order bound. **With external input**,
using the general through-40 result of
[Ducoffe and Dumitru, Theorem 5.1(1)](https://arxiv.org/abs/2609.28594),
one obtains $n-3h\ge10$ for every such minimal counterexample, since
for $h\le10$ that result gives $n-3h\ge41-30=11$.

The new part is $11\le h\le13$ and $n-3h\in\{8,9\}$, the six residual
possibilities at orders 41, 42, 44, 45, 47 and 48. Only the indicated
degrees are excluded at those orders. The argument does not settle
the full conjecture, or even all graphs at those six orders. It is
independent of the matching-contraction approach and is outside Lean.

## Reusing the insertion certificate

We use the unchanged [packet 005 argument](../../boundary005/general/README.md)
and [verifier](../../boundary005/general/verify.py). Here are the precise
inputs and the new steps. Write $G$ for the assumed counterexample, $H$
for the $h$ high vertices, $L$ for the remaining vertices of degree three
and $L_i$ for the low vertices having $i$ high neighbors. Denote the
sizes of these sets by $l_i$. The high vertices are independent, since
an edge between them could be deleted. Each vertex has a low neighbor,
since otherwise deleting that vertex preserves minimum degree three.
Thus only $L_0,L_1,L_2$ occur.

On $H$ form the graph $M$ with an edge for each $L_2$ vertex joining its
two high neighbors. A repeated edge gives a C4 in $G$. Every simple cycle
of $M$ lifts by subdivision to a simple cycle of twice its length in $G$.
Thus $M$ has no dyadic cycle and is 2-degenerate, since otherwise a
nonempty subgraph of it of minimum degree at least three would be a
smaller counterexample. Set
$$
 f=n-3h,\qquad D=2h-|E(M)|,\qquad
 \varepsilon=\sum_{x\in H}(d_G(x)-4).
$$
Counting high-low incidences and taking parity of the total degree give
$$
 f=D+l_0+\varepsilon,\qquad f\equiv\varepsilon\pmod2.
$$
The earlier insertion certificate, covering all such $M$ for $f\le9$,
already excludes $h\ge14$ and implies $f\ge8$ for $h\ge11$. At levels
11, 12 and 13 the stored representatives all have $D=7$ or $8$.
The identity and parity above force precisely these cases.

| $f$ | $D$ | $\varepsilon$ | $l_0$ |
|---:|---:|---:|---:|
| 8 | 7 | 0 | 1 |
| 8 | 8 | 0 | 0 |
| 9 | 7 | 1 | 1 |
| 9 | 8 | 1 | 0 |

For each representative take all high degrees four, or set exactly one
high degree to five, with all possible choices of that vertex. Skip a
degree assignment only if it is smaller somewhere than the corresponding
degree in $M$. Build a bipartite graph $B$ containing all high-low edges.
For every edge of $M$ create one low vertex adjacent to both ends.
Then for each $x\in H$ create $d_G(x)-d_M(x)$ distinct low vertices
adjacent only to $x$ in $B$. Finally add $8-D$ isolated vertices. This
determines $B$ up to relabeling low vertices. In particular the
degree-five case with $D=7$ includes a low vertex with no high neighbor.

## Necessary conditions on the missing low edges

Each $u\in L$ needs $r_u=3-d_B(u)$ low neighbors.

1. Two vertices in $L_2$ can be joined only when their high neighbor
   sets intersect. Otherwise deleting both endpoints leaves a nonempty
   graph in which each high vertex loses at most one neighbor and no
   other vertex loses any, contradicting minimality.
2. If low edges $ab,cd$ are chosen, suppose there are vertex-disjoint
   simple paths in $B$ from $a$ to $c$ and from $b$ to $d$ with combined
   length 2, 6 or 14. Together with the chosen edges these paths form a
   simple cycle of length 4, 8 or 16. Such a pair is forbidden. The two
   low edges need not be disjoint. A zero-length path represents a
   shared endpoint. The paths are disjoint *from each other* and the
   chosen edges lie outside $B$, which guarantees simplicity in this case
   as well. The edges are undirected, so both possible pairings are covered.
3. In particular two distinct low vertices $i,k$ can share a low neighbor
   only if there is no simple $i$–$k$ path in $B$ of length 2, 6 or 14.
   Indeed a vertex already having two low neighbors is in $L_0$ or
   $L_1$ and cannot lie internally on a path in $B$. Call $i,k$
   compatible when this necessary test passes. A vertex is never
   compatible with itself.

The third condition permits a cheap propagation step even before an edge
is chosen. For each $j$ keep the set of current low-neighbor options
$O_j$, including its forced neighbors $F_j$. An unforced option $ij$ can
be removed if some member of $F_j$ is incompatible with $i$, or if
fewer than $r_j-1$ members of $O_j$ are compatible with $i$. The first
case would violate compatibility at once. In the second case there would
be too few other neighbors of $j$ after choosing $i$.
Test both orientations, deleting symmetrically until stable or some
$|O_j|<r_j$. Every deletion is necessary relative to the current choices.
No sufficiency assumption about the remaining options is needed.

## Branches, leaf proofs and independent replay

Start with all distinct low pairs except those excluded by rule 1.
After propagation a leaf is accepted only for a degree shortage. At a
branch read a low vertex $a$ with fewer than $r_a$ forced neighbors.
For **every** $b\in O_a\setminus F_a$ visit a child forcing $ab$.
Delete options excluded by rule 2 against this new edge. If an endpoint
has its required degree, remove all remaining unforced options there.
Then propagate in the child. Every possible completion is represented
by some child, since $a$ still needs a neighbor. Each step forces another
edge. A full completion cannot be an accepted node. Induction on the
number of still needed edges proves the exclusion at each root.

There are no symmetry reductions of the low vertices. Repeated branches
are allowed. In particular all copies having the same high neighbor are
kept distinct. The checker rejects a conflict with a previously forced
edge, an invalid pivot, a false leaf, a premature end or trailing bytes.

The files `level11.gz`, `level12.gz`, `level13.gz` are independent
checkpoints. After decompression each node occupies one byte in preorder,
255 for a leaf or the pivot index for a branch. Children occur by increasing
index of the new neighbor. The high vertices come first, starting at zero.
The low vertices follow in lexicographic edge order of $M$, then increasing
high-neighbor order for the singletons, then the possible isolated vertex.
The stream follows the representative order in the old files, with all-four
degrees first and then the exceptional high vertex in increasing order.
Byte hashes of those input archives and the raw streams are pinned in the
[driver](replay.py).

| $h$ | Representatives | Degree assignments | Of which $l_0=1$ | Branches | Leaves |
|---:|---:|---:|---:|---:|---:|
| 11 | 1,720 | 11,722 | 983 | 361,630 | 529,346 |
| 12 | 1,692 | 10,128 | 218 | 64,749 | 105,786 |
| 13 | 980 | 5,293 | 46 | 10,026 | 24,635 |

The [generator](generate.cpp) joins stored short paths by disjointness
of vertex sets. The [checker](verify.cpp) instead grows the second path
while barring the first path's vertices. It rebuilds the neighbor options
from the earlier representatives, uses the supplied pivot only after
checking its eligibility and consults no generator data other than the
pivot stream. The trust assumptions are the coverage proof, the two
packet checkers and the Python and C++ runtimes.

Run from this directory with Python 3 and a C++17 compiler.

~~~sh
python3 replay.py
python3 replay.py --rebuild
~~~

The first command independently checks the earlier insertion levels and
then all three extension levels. The second also regenerates the raw
streams and compares them byte for byte. Option `--extension-only` skips
the earlier verification when it has already been run separately.
