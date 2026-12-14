# Dyadic links even when the outside is not a forest

Let $B$ be any finite nonempty simple graph of order $n$, with
no simple dyadic cycle, total deficit $\sum_x(3-\deg_B x)_+\le1$
and $2|E(B)|\le4n$. Assume the uniform **junction bound**.
For every nonempty $X\subseteq V(B)$ and every fixed power of
two $L\ge2$, at most $2|X|-1$ paths of length $L$ can join
distinct members of $X$ with disjoint interiors outside $X$.
The paths may share ends. There is no degree ceiling.

These hypotheses hold in particular in a hypothetical
[minimum with total deficit at most one](../../../docs/TERMINAL_SELECTION.md).
The [junction test](../../boundary013/README.md#1-a-restriction-on-every-set-of-junctions)
applies at every power of two by the same uniform lift proof.
Every proper induced subgraph is 2-degenerate by minimality.
The minimum has a vertex of degree at most three since otherwise
deleting one vertex contradicts minimality. Deleting such a vertex
and peeling the rest gives the edge bound.

**Theorem.** There exist absolute constants $M_0$, a power of two
$P_0$ and $c>0$ with the following property. For any $M\ge M_0$
choose **any inclusion-maximal** collection of disjoint cycles
shorter than $M$, with vertex set $W$. Choose any maximal disjoint
family of links of lengths $1,2,4,\ldots,P_0$. Then the family has
at least $cn$ members. In particular one of these lengths occurs
at least $cn/(1+\log_2 P_0)$ times.

A link is a simple path between distinct vertices of $W$ with its
interior outside $W$, using no edge of the chosen cycles.
Disjointness includes endpoints. The endpoints can lie on the
same block. This last allowance matters.

This extends the [forest result](../../boundary015/forest/README.md)
to a possibly cyclic exterior of sufficiently large girth.
The constants in this extension are not evaluated. The proof
uses the [local boundary bound](../../boundary015/LOCAL.md) and
a stationary version of the [nonbacktracking argument](../../boundary011/HUBS.md).
The finite tree calculation is checked by

    python3 research/boundary016/stationary/check.py

## 1. Sparse exceptions

Suppose the assertion is false. Take a sequence indexed by $j$ with
$M\to\infty$, link cap $P=2^j$, and maximal families covering
arbitrarily small fractions of all vertices. More precisely we
may ask that the initial set $S_0$ of covered vertices have size
at most $n/[j(1+4P)^j]$, since each path uses at most $P+1$
vertices. The orders tend to infinity, as bounded orders eventually
give a forest outside $W$ and contradict the previous forest result.
By [local expansion](../../boundary015/LOCAL.md), $W$ is nonempty
and every vertex set $D$ disjoint from $W$ has
$$
        |D|\le9000|N_B(D)\setminus D| .                       \tag{1}
$$
Also, $B-W$ has girth at least $M$. To justify the use of
(1) beyond a minimum, the proof of
[the local argument](../../boundary015/LOCAL.md#the-local-argument)
uses minimality only via the junction bound, and connectivity
only when the marked set is empty. In the disconnected case a
component inside a region with no external neighbors can be
handled on its own. More explicitly, a nonempty region of girth
at least $M$ with no external neighbors has minimum degree two
and at most one degree-two vertex. With no available links and
a forest exterior, the same leaf argument excludes it. The
positive-density and exchange theorems there apply to arbitrary
simple graphs. Thus (1) holds with the same absolute threshold.

Enlarge $S_i$ in $j$ stages. In $B-(W\cup S_i)$ mark vertices
touching $S_i$ by Y. Include in $Z_i$ all vertices there with two
or more neighbors in $S_i$. For each length $4,8,\ldots,P$
separately, take a maximal vertex-disjoint family of simple paths
of that length minus two with both ends Y. Include their vertices
in $Z_i$. We have $|Z_i|\le4P|S_i|$. Indeed, extending the paths
at both ends to $S_i$ either gives a forbidden dyadic cycle or a
path between distinct members of $S_i$, with disjoint interiors
for each length separately. The [junction test](../../boundary013/README.md#1-a-restriction-on-every-set-of-junctions)
bounds the count by $2|S_i|$ at each length, and likewise at
length two for the multiple neighbors. It applies at any fixed
dyadic length at least two. The empty-set case is immediate.

Put $S_{i+1}=S_i\cup Z_i$. As the $Z_i$ are disjoint, choose
a stage with $\sum_{v\in Z_i}\deg_B v\le4n/j$. Write $S=S_i$
and $Z=Z_i$, adding to $Z$ the possible degree-two vertex if
it is outside $S\cup W$. Thus
$$
          |S|+|Z|+\sum_{v\in Z}\deg_B v=o(n).
$$
This use of the degree sum prevents many new defects at high
vertices of $Z$.

In $U=B-(W\cup S\cup Z)$ give a vertex mark M if it touches
$W\setminus S$, and Y if it touches $S$. We use M for a mark
only in words, with $M$ in formulas denoting the cutoff.
Each neighbor represented by a mark is unique, by maximality
at length two for the first mark and by the definition of $Z$
for the second. No simple path in $U$ between two vertices
with the same mark has length
$$
                2^a-2,\qquad 2\le a\le j.                    \tag{2}
$$
For M, extend to $W\setminus S$ and use maximality of the
original link family, or close a dyadic cycle. For Y use the
hitting set just constructed. A vertex of $U$ not touching
$Z$ has degree in $U$ plus its number of marks at least three.

## 2. Branches of the 2-core

Let $K$ be the 2-core of $U$. The components removed from $U$
are trees with at most one edge to $K$ each. Call vertices
of degree at least three **in $K$** branches. Write $D$ for
their set. We claim $|D|$ is bounded below by a positive
fraction of $n$ along the sequence.

Indeed add $D$ to $S\cup Z$, and remove one vertex from every
component of $K$ which is a cycle, at most $n/M$ more. The
remaining exterior is a forest. There is no additional link
of lengths 1, 2, 4 or 8 avoiding this enlarged set, by the
original maximality. Thus the [localized forest bound](../../boundary015/LOCAL.md#the-local-argument)
gives
$$
           n\le8162(|S|+|Z|+|D|+n/M).
$$
Here the marked set in that bound may contain vertices of $W$.
It cannot be empty in the forest case, by the elementary
leaf argument at the start of [packet 014](../../boundary014/forest/README.md).
This proves the claim.

A vertex of $K$ is called bad if it touches $Z$ or one of the
trees hanging from it touches $Z$. There are $o(n)$ bad vertices,
by the degree sum bound. At any other vertex the degree and
mark conditions hold throughout the hanging trees including
their parent edges. We will only need to neglect **degree-two**
bad vertices when sampling edges. The sum of degrees of bad
branches need not be small.

Here are three facts about good (nonbad) vertices.

* The clean hanging trees are among the 25 shapes of the
  [tree calculation](../../boundary014/forest/README.md#the-checked-tree-calculation).
  At a good vertex there are at most four of these trees.
  Every good degree-two vertex has a mark or a hanging tree.
  An **arm** from a vertex of $K$ takes zero or more steps
  down a hanging tree to a marked vertex, then one edge to
  the corresponding contact outside $U$. Record its mark and
  length $r$, from 1 through 7. This range covers all the
  shapes (height at most five below the child). In particular
  every good degree-two vertex has an arm.
* If a good degree-two vertex has only even-length arms it
  must have a hanging leaf marked both ways. Indeed its own
  marks would give length one, and each child tree must have
  all its marks at even depths from the child. The only such
  shape is a single leaf.
* At any branch, including a bad branch, **at most two**
  directions start with three consecutive good degree-two
  vertices. Those three-vertex chains in different directions
  are disjoint for sufficiently large $M$ by girth. No three
  of their masks are compatible at a common branch, even
  leaving the branch itself unmarked.

The [finite checker](check.py) imports the exact rooted tree
recursion of packet 014 and verifies the second fact by checking
depths 1, 3 and 5. For the third, a chain vertex can have any
multiset of up to four such hanging trees and its own two
possible marks, subject to at least one mark or one tree and
the two exclusions at distances 2 and 6. Starting from empty
masks at the unknown far end, shift and join these pieces as
in packet 014. The exact mask counts at lengths 1, 2 and 3
are 43, 73 and 77. All 79,079 unordered triples with repetition
are rejected by the same distance tests across the three chains.

## 3. The stationary walk and its branch times

On $K$ use the two-sided stationary nonbacktracking walk
$(X_i)_{i\in\mathbb Z}$. Take a uniform directed edge and at
each next step choose uniformly from the edges other than
the one just used. This preserves the uniform directed-edge
measure and the law is invariant under reversing time, by
the product of the internal transition factors. Record at
each time the branch flag, bad flag, and which arms of each
mark and length from 1 through 7 occur. Arms can be recorded
at bad vertices too, restricted to these lengths.

We work first with limits as $j\to\infty$, with all time
indices fixed. The finite label process has a subsequential
limit in distribution on two-sided sequences. We include
additional bounded real coordinates below by the same diagonal
subsequence argument (compactness of probability measures on
a countable product of compact metric spaces). All stationarity
and finite-window label identities pass to this limit. It is
reversible on the labels. In the limit bad degree-two vertices
are never visited: their total degree is $o(n)$ whereas
$2|E(K)|\ge3|D|$. Branch visits have positive probability
since $2|E(K)|\le4n$.

On the event that the trajectory has any branch visit,
almost surely there are infinitely many in each direction.
This follows by stationarity since a last or first visit
cannot have a translation-invariant probability distribution
on the integers. Let $J$ be the set of visit times, and put
$$
       d=\gcd\{ |i-k|:i,k\in J,\ i\ne k\}.
$$
All visits lie in one residue class modulo $d$. Almost surely
both $d$ and the residue class are determined by future visits
alone. Indeed any finite binary word in the branch flags that
occurs anywhere recurs arbitrarily far to the right, by the
same last-occurrence argument and countability. In particular
every difference of visit times occurs again in the future.

There is a gap of length at most three almost surely on this event,
so $d\le3$. To see it, consider
successive gaps of length at least four with three good degree-two
vertices immediately before and after each intermediate branch.
At such a branch the incoming direction already uses one of the
at most two directions in the third fact of section 2. The conditional
probability, given the past in the finite graph, to depart along
another such direction is at most $1/2$. The first three steps
along it are forced once that edge is chosen. Thus starting
with a visit at zero, the probability that the next $k$ gaps
are all at least four with all intervening vertices good is
at most $2^{1-k}$. For this estimate we may require that all
$k$ visits occur before a fixed horizon, by the successive
conditional bounds. Pass first to the limit for that horizon,
then increase the horizon to infinity. Bad degree-two visits
have disappeared. Let $k\to\infty$ and use countably many
possible starting positions to obtain the claim.

## 4. A return obstruction at a prescribed time

Fix an arm length $r$ and one of the marks. At each vertex
$x$ of $K$ let $f(x)$ be the zero-one indicator for having
this arm. In the finite graph start with
$f_0(x,y)=f(x)$ on incident directed pairs. Define
$$
 f_{t+1}(x,y)=
    \frac{1}{\deg_K y-1}\sum_{z\sim_K y,\ z\ne x} f_t(y,z).
$$
Thus $f_t(X_0,X_{-1})$ is the conditional probability of the
arm at $X_{-t}$ given the edge $(X_{-1},X_0)$, also given the
entire future of the walk. Use the coordinates
$$
 L_{t,i}=f_t(X_i,X_{i-1}),\qquad R_{t,i}=f_t(X_i,X_{i+1}).
$$
Include all of them in the first subsequential limit, for all
the finitely many arm types simultaneously.

We record two properties of this first limit.

1. For every fixed $a$ with $t=2^a-r>0$,
   $L_{t,0}R_{t,0}=0$. For sufficiently large $j$, positive
   values for both would supply a nonbacktracking path of
   length $2t$ in $K$ through the two different directions
   at $X_0$. It is simple since $2t<M$. Add the two paths of
   length $r-1$ to their marks. Those lie in separate hanging
   trees or have length zero, so this gives a simple path in
   $U$ of length $2^{a+1}-2$ forbidden by (2). The exclusion
   holds eventually since $a+1\le j$.
2. As $t\to\infty$ in this first limit the following differences
   tend to zero in mean square for every $i$:
   $$
   \begin{split}
      L_{t+1,i+1}-L_{t,i},\qquad R_{t+1,i-1}-R_{t,i},\\
      1_{\{i\in J\}}(L_{t,i}-R_{t,i}).
   \end{split}                                                 \tag{3}
   $$
   Indeed with the uniform directed-edge norm, write
   $e_t=\|f_t\|^2$ and let $V_t$ be the mean square deviation
   of $f_t(x,y)$ from its mean over $y$ at each $x$, restricted
   to branch vertices $x$ and normalized by $2|E(K)|$.
   The local averaging map excluding one's own coordinate acts
   on mean-zero vectors by $-1/(\deg_K x-1)$. The remaining
   operation in the recursion is edge reversal, an isometry.
   Thus $V_t\le4(e_t-e_{t+1})/3$. At a degree-two position
   both propagation differences on the first line are zero.
   At a branch, each difference in (3) is between two inputs
   or between a local average and an input. Its expected square
   restricted to branches is at most $4V_t$, by subtracting
   the local mean and using uniformity of either incident edge.
   Thus the sums over $t$ of expected squares are bounded by
   an absolute constant even after taking the first limit,
   by bounding every finite partial sum. This proves (3).

Take $a\to\infty$ through either chosen parity and set
$t=2^a-r$. In the first limit take a **second** subsequential
limit in distribution of the labels and the coordinates
$L_{t+b,i},R_{t+b,i}$ for all fixed integers $b,i$.
Each fixed time shift is eventually defined. Denote the new
coordinates by $L'_{b,i},R'_{b,i}$. The label law is unchanged.
By (3), almost surely simultaneously,
$$
      L'_{b,i}=L'_{b-i,0},\qquad R'_{b,i}=R'_{b+i,0},\qquad
      L'_{b,i}=R'_{b,i}\quad(i\in J)
$$
where the restriction applies to the third equality only.
Thus every branch time $i$ gives
$L'_{b,0}=R'_{b+2i,0}$ for all $b$. The sequence $R'_{b,0}$
has every $2(i-k)$ as a period for $i,k\in J$, hence period
$2d$ when $J$ is nonempty. If the common residue of $J$
modulo $d$ is zero, we get $L'_{0,0}=R'_{0,0}$. Their product
is zero by property 1. Both are then zero.

## 5. Returning the obstruction to the starting vertices

For $d_0\in\{1,2,3\}$ and a residue $q$ let $H(d_0,q)$ be
the event that there are branch visits, their gcd of differences
is $d_0$, and their common residue is $q$ modulo $d_0$.
For any fixed $t$ in the first limit,
$$
 \mathbb E[L_{t,0}1_{H(d_0,0)}]
    =\mathbb E[f(X_{-t})1_{H(d_0,0)}]
    =\mathbb E[f(X_0)1_{H(d_0,t)}].                            \tag{4}
$$
Here $f(X_i)$ means the arm indicator in the labels.
The first equality holds for every finite event on future
labels by the conditional probability formula in the finite
graphs, and extends to this future-measurable event by
approximation. The second is stationarity, shifting the origin
to time $-t$.

Along the second subsequence the left side tends to zero.
Indeed this holds by convergence for tests on finitely many
labels, with the corresponding limiting expectation involving
$L'_{0,0}$. Approximate the event by such tests in probability
under the unchanged label law and use the bound by one. The
limiting expectation for the event itself vanishes by section 4.
On the right of (4) the residue of $2^a-r$ is fixed along each
parity for large $a$. We obtain the following exclusions for
**every** arm, using both parities and the finite list of types.
By stationarity they apply at every position, and by reversal
they apply with the opposite sign of the branch residue too.

* If $d=1$, no arm occurs anywhere on the trajectory.
* If $d=2$, an arm of length $r$ cannot occur when the branch
  residue relative to that position is $r$ modulo two.
* If $d=3$, an arm of length $r$ can occur only if the branch
  residue $q$ relative to that position satisfies $q+r=0$
  modulo three. Indeed both nonzero residues of $2^a$ occur.
  Reversal also gives $-q+r=0$, so $q=0$ is necessary.

In particular $d=3$ is impossible. Immediately after a branch
the position is a good degree-two vertex, so has an arm, yet
its relative branch residue is nonzero. If $d=2$, some gap
has length two by section 3. Place its branches at times 0 and
2. The vertices at times $-1$ and 3 are good degree-two
vertices and can only have even-length arms. By section 2 each
has a hanging leaf with both marks. This is an impossible
finite label pattern. In the finite graphs, the segment from
$-1$ to 3 is simple by girth, so adding those two leaves gives
a forbidden path of length six. The pattern thus has probability
zero in the limit.

We are left with $d=1$ on every trajectory with branch visits,
up to a null set. All its vertices must themselves be branches,
since any degree-two vertex would be good and have an arm.
No branch visited on such a trajectory has an arm.

## 6. The boundary contradiction

Return to the finite graphs of the first subsequence.
The probability of a branch followed by a degree-two vertex
in the core tends to zero, and so does the probability of
a branch with an arm. Multiplying by $2|E(K)|\le4n$ shows
that only $o(n)$ core edges join $D$ to nonbranches and only
$o(n)$ branches have arms. A good branch with no arm has
no marks and no hanging tree. By goodness it has no neighbor
in $Z$ either. Hence all but $o(n)$ branches have no neighbors
outside $K$. We also need control of the **number of neighbors**
of the remaining branches.

Edges from $D$ to $Z$ are $o(n)$ in number. To $W\setminus S$
and to $S$ there is at most one edge of each kind per branch.
A hanging tree touching $Z$ consumes a distinct edge to $Z$,
so there are only $o(n)$ of those trees. At every branch, even
a bad one, at most four other trees can hang by the same
mark-depth test in section 2. Indeed each such tree is clean
and two of them with the same mark at the same depth zero or
two would violate distance two or six through the branch.
This bounds the number of all edges from $D$ to its exterior by
$o(n)$. As $D$ is disjoint from $W$, (1) contradicts the
positive fraction of branches proved in section 2.

This proves the theorem. It does not force the two ends of a
link to be on different blocks, or control the lengths of arcs
on those blocks when several links are used together.
