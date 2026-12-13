# How much boundary can concentrate on very few high vertices?

Use the [minimum with total deficit at most one](../../docs/TERMINAL_SELECTION.md).
Write $B$ for this hypothetical dyadic-free minimum, $n$ for its
order and $g$ for its girth. The order is minimized first, then
the number of edges. The high vertices (degree at least four)
are independent, by deleting an edge if necessary. A degree-two
vertex, if present, has only cubic neighbors. Also $2|E(B)|\le4n$
by [peeling](forest/DEGREES.md).

Here is a restriction on **every** choice of high vertices. In a
sequence of such minima with girth tending to infinity, a set of
$o(n)$ vertices can meet only $o(n)$ edges, even at unbounded
maximum degree. We give a finite form below. This controls a
concentration of incidences which is invisible in a bound on the
number of earlier corners alone.

The proof uses equal-length paths between high vertices, then
nonbacktracking walks in a different graph from the one used for
[transport between cycles](forest/WIDE.md). At a vertex of degree
two, the walk has no choice. We control this loss of averaging by
a second path restriction at distance two.

## Removing short connections

Let $H$ be a nonempty set of high vertices, $h=|H|$, and let
$b=\sum_{x\in H}d_B(x)$. Fix a power $P\ge 8$ of two with $P\le g$.
For each $L\in\{2,4,P\}$ take a maximal collection of simple paths
of length $L$ between distinct members of $H$, with interiors
outside $H$ and pairwise disjoint within the collection. The
paths can share endpoints. Two paths cannot have the same pair
of endpoints, since that would give a simple cycle of length $2L$.
In the simple graph on $H$ represented by these paths, no nonempty
subgraph has minimum degree three. Otherwise by order minimality
it has a dyadic simple cycle, and expanding **every** edge by
exactly $L$ gives a dyadic simple cycle of $B$. The paths have
disjoint interiors avoiding the endpoint set, so this expansion is
simple. Peeling vertices of degree at most two bounds each collection
by $2h$.

Let $S$ be the union of the interiors from all three collections.
Set $e=\sum_{v\in S}d_B(v)$. We have $|S|\le4Ph$.
We will prove the following estimate with absolute, deliberately
loose constants:
$$
                b^2/n\le 10^8(b/P+e+1).                        \tag{1}
$$

Every vertex outside $H\cup S$ has at most one neighbor in $H$ by
the length-two test. Its degree in $B-H$ is at least two.
Write $F=B-H-S$ and mark its vertices adjacent in $B$ to $H$.
There is **no simple path in $F$ between distinct marks of length
$2$ or $P-2$**. Extend its ends to $H$. If both go to one vertex,
this gives a forbidden cycle. Otherwise it would enlarge the
corresponding collection, by avoidance of $S$. In particular each
vertex of $F$ has at most one marked neighbor.

Peel vertices of current degree at most one from $F$ to obtain
its 2-core $C$. We need a bound on **lost marks**. A leaf deletion
can move a deficit along a degree-two chain without reducing it.
Use the following count instead. The deleted vertices induce a
forest, each component having at most one edge to $C$. Otherwise
a cycle or a path between attachments could not have been peeled.
Each such tree contains a vertex of degree at most one in $F$.
There are at most $e$ trees, since $\sum_v(2-d_F(v))_+\le e$.

On the deleted vertices the degree sum in $F$ is at most twice
their count, by the forest and attachment bounds. Thus at most
$e$ of them have degree at least three in $F$, and at most $e$
have degree at most one there. At most $e+1$ **unmarked** vertices
in all of $F$ have degree two, since each except possibly one
lost a neighbor in $S$. In particular at most $3e+1$ unmarked
vertices were deleted. A deleted degree-two mark has at least
one unmarked neighbor in $F$, by the forbidden two-step path.
Choose one. These choices are all distinct, and at most $e$ are
in $C$ by the attachment bound. A mark has degree at most two
in $F$, since its original degree is three. Therefore at most
$3e+1+e+e=5e+1$ marks were deleted.

Let $X$ be the surviving marks in $C$. They have degree two in
$C$. As at most $3|S|$ incidences from $H$ go to $S$, we have
$x=|X|\ge b-8e-1$. The other degree-two vertices $Y$ of $C$
number at most $1+2e$, counting the initially unmarked degree-two
vertices and the edges to peeled trees. The length exclusions
in $F$ still hold for $X$ in $C$.

## A return estimate

Assume $x>0$. Work on directed edges of $C$ with the ordinary sum
inner product. At coordinate $(v,u)$ a vector records mass at $v$
arriving from $u$. Let $J$ reverse edges and let
$$
 (Af)(v,u)=\frac1{d_C(v)-1}\sum_{w\sim_C v,\ w\ne u} f(v,w),
                   \qquad T=JA.
$$
Both $J$ and $A$ are symmetric contractions and preserve sums
and the interval $[0,1]$. Denote by $V(f)$ the sum of squared
deviations from the local mean over the coordinates at each
vertex, and by $V_3(f)$ its part at degrees at least three.
On the mean-zero space at a vertex of degree $d$ the eigenvalue
of $A$ is $-1/(d-1)$. Thus
$$
 V_3(f)\le\tfrac43(\|f\|^2-\|Tf\|^2),\qquad
 \|(I-A)f\|^2\le4 V(f).
$$

We first verify that for $0\le f\le1$, $f_i=T^if$, $i\ge1$,
$$
 V(f_i)\le 20\sum_{k=i-1}^{i+1} V_3(f_k)+5|Y|.                \tag{2}
$$
Each degree-two vertex contributes at most one. Exclude $Y$ and
the at most $2|Y|$ vertices of $X$ adjacent to $Y$. Each remaining
$v\in X$ has a neighbor $a$ of degree at least three, since it has
at most one neighbor in $X$. Choose one. These $a$ are distinct.
Exclude also the at most $2|Y|$ cases where $a$ is adjacent to
$Y$. Now $a$ has another neighbor $c$ of degree at least three.
For the two neighbors $a,b'$ of $v$ compare in sequence
$$
 f_i(v,a),\quad f_i(c,a),\quad f_{i+1}(a,c),\quad
 f_{i+1}(a,v)=f_i(v,b').
$$
The first difference is between two outputs of $A$ at $a$ at
time $i-1$, the second is a coordinate of $(I-A)f_i$ at $c$,
and the third compares two inputs at $a$ at time $i+1$.
Summing their squares over $v$ costs at most
$2V_3(f_{i-1}),4V_3(f_i),2V_3(f_{i+1})$ respectively, using the
distinctness of $a$ even when several choices of $c$ coincide.
The squared total difference is at most three times the sum of
the three squares. This proves (2).

For $R(f)=V(f)+V(Jf)$ and any $N\ge0$ it follows that
$$
       \sum_{i=0}^N R(T^i f)
        \le 2000\big(\|f\|^2+(N+1)|Y|\big).                    \tag{3}
$$
Indeed the sum of $V(f_i)$ through time $N+1$ is at most
$81\|f\|^2+5(N+1)|Y|$ by telescoping (2) and including time
zero. Also $V(J f_i)\le2V(f_{i+1})+8V(f_i)$ by writing
$Jf_i=f_{i+1}+J(I-A)f_i$. The same bound (3) holds for $T^*$
because $T^*=JTJ$ and $R$ is invariant under $J$.

To use (3) at a **specified** time rather than an average time,
put $D=I-A$, $D'=JDJ$. Then $I-T^2=D'+D-D'D$, and
$$
       |\langle u,(I-T^2)v\rangle|
                 \le8\sqrt{R(u)R(v)}.                          \tag{4}
$$
The first two terms each cost at most twice the square root,
by projecting away local means, with reversal for $D'$.
The product term costs at most four times the square root by the
norm bound on $D$ and $D'$.

Take $f(v,u)=1_{v\in X}$, so $\|f\|^2=2x$. For $k\ge0$ write
$\langle f_k,(I-T^2) f_k\rangle$ in $k+1$ ways by putting
$u=(T^*)^{k-i}f_k$, $v=T^if$, $0\le i\le k$, into (4).
The commutation of $T$ with $I-T^2$ makes all left sides equal.
Average and apply Cauchy–Schwarz and (3) to both orbits. Since
$0\le f_k\le1$ and the norm does not increase,
$$
 V_3(f_k)\le\tfrac43(\|f_k\|^2-\|f_{k+2}\|^2)
 \le\tfrac83\langle f_k,(I-T^2)f_k\rangle
 \le 43000\left(\frac{2x}{k+1}+|Y|\right).
$$
In particular for $t=P/2-1$,
$$
 V(f_t)\le 3\cdot10^6(2x/t+|Y|)                               \tag{5}
$$
by (2).

The mass of nonbacktracking walks of length $2t$ from $X$ to $X$,
starting with one unit per outgoing incidence, is
$\langle f_t,A f_t\rangle$. To see this, split at the midpoint.
The two halves carry the products of the transition probabilities
at their internal vertices. The middle transition is exactly the
off-diagonal factor of $A$, and reversal preserves each internal
factor. The initialization $Af=f$ gives the stated first step.
Since $2t=P-2<g$, every such walk would be a simple path between
distinct endpoints. The earlier exclusion gives
$$
 0=\langle f_t,A f_t\rangle
   \ge \frac{(2x)^2}{2|E(C)|}-V(f_t)\ge x^2/n-V(f_t).
$$
Here the local mean squares dominate the global mean square, and
the eigenvalues on deviations are at least $-1$.

To finish (1), if $b>32(e+1)$ then $x\ge3b/4$, and (5), $t\ge P/3$ and
$|Y|\le1+2e$ prove (1). Otherwise $b\le4n$ gives
$b^2/n\le128(e+1)$. This latter case includes $x=0$.

## Enlarge the set of high vertices

The term $e$ in (1) might be large if the interiors of the paths
themselves contain high vertices. Include those vertices in the next
choice of $H$. Here is an explicit bound obtained this way.

Fix $0<\alpha\le1$ and put $K=10^8$. Suppose $b\ge\alpha n$
and $g\ge 8K/\alpha$. Choose the least power of two $P\ge4K/\alpha$,
so $P\le g\le n$. Let $s=\lceil 8K/\alpha\rceil$. Then
$$
          h>\frac{\alpha^2 n}{48KP}\,(1+4P)^{-s}.               \tag{6}
$$
Otherwise perform up to $s$ successive enlargements as above. The
size grows by a factor at most $1+4P$ each time. At every step
write $H,h,b,S,e$ for their current values. Then
$12Ph\le\alpha^2 n/(4K)$, and in particular
$1\le b^2/(4Kn)$ since $h\ge1$. Also $b/P\le b^2/(4Kn)$.
By (1), $e\ge b^2/(2Kn)$. The vertices of $S$ of degree at most
three account for at most $3|S|\le12Ph\le b^2/(4Kn)$.
The others are new high vertices. Adding them increases $b$ by
at least $b^2/(4Kn)$, with no edges internal to the enlarged set.
Thus $y=b/n$ increases to at least $y+y^2/(4K)$.
At each step $1/y$ decreases by at least $1/(4K+y)\ge1/(4K+4)$.
It cannot remain positive for $s$ steps starting at $1/y\le1/\alpha$.
This proves (6).

In particular any vertex set $U$ has
$\sum_{v\in U}d_B(v)\le3|U|+b$ with $H$ its high vertices.
Taking any fixed $\alpha>0$ proves the stated $o(n)$ conclusion.
More quantitatively, with $z=\ln(n/|U|)$ tending to infinity,
$$
       \frac{1}{n}\sum_{v\in U}d_B(v)
                    =O\!\left(\frac1g+\frac{\ln z}{z}\right).
$$
Indeed take $\alpha=b/n$ when $0<b\le n$ and $\alpha=1$ if
$b>n$. Either $\alpha<8K/g$ or (6) gives
$z=O(\alpha^{-1}\ln(2/\alpha))$, implying
$\alpha=O(\ln z/z)$ by considering whether $1/\alpha\ge z$.
The case $b>n$ is also covered since $b/n\le4$.

## What this forces in the packing

In any sequence of such minima with $g\to\infty$, every choice of
the [short anchors](DENSITY.md#uniform-consequences-for-every-choice-of-anchors)
covers a positive fraction of the order, with an absolute lower
bound eventually. Indeed their union $W$ has at least
$2^{-16}(n-|W|)-1$ edges to its complement by (3) there when the
complement is nonempty. If $|W|/n$ could tend to zero this would
contradict (6). The same argument gives an absolute positive lower
bound by taking, for instance, $\alpha=2^{-19}$ for $g$ sufficiently
large and first separating the case $|W|\ge2^{-22}n$.

For every **fixed** $1\le q<2$ the proportion covered by *any*
disjoint cycles of lengths in $[g,g^q]$ tends to zero by
[the wide-band theorem](forest/WIDE.md) with no earlier set and
$p=\lfloor g/(10^4\log_2\lfloor g^q\rfloor)\rfloor$.
For every fixed $a>0$ the same vanishing conclusion holds for
the initial segment through $g^a$ of **every shortest-first**
packing. To see this, start at $m=g$ and take successive bands
$[m,\lfloor m^{3/2}\rfloor]$, beginning each new band one above
the last. After any fixed number of steps the earlier vertices are
$o(n)$ by induction, so (6) bounds the earlier cut by $o(n)$.
The remainder has girth at least $m$, and the wide-band theorem
with the same choice of $p$ at this scale gives $o(n)$ more vertices.
The number of steps needed for fixed $a$ is bounded in terms of $a$.

Combining these conclusions gives an **unbounded-degree** corollary
for the minimum. Along any sequence with $n\to\infty$,
$$
                    g=(\log\log n)^{o(1)}.                      \tag{7}
$$
Otherwise along a subsequence $g\ge(\log\log n)^\epsilon$ for
some fixed $\epsilon>0$. The cutoff $L_0=O((\log\log n)^2)$ is then
at most $g^{3/\epsilon}$, contradicting the positive fraction and
the vanishing fraction for that same shortest-first packing.

The use of order minimality in the uniform length path test matters.
The conclusion (7) concerns the selected minimum. See the
[uniform subdivision reduction](ODD_PART.md) for a consequence in
the original graph, and the [direct estimate](bands/DIRECT.md) for
a sharper bound on the girth of that minimum. The estimates allow growth
across an unbounded number of bands, and give no contradiction at
fixed girth.
