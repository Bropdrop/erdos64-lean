# An explicit theorem using only short exclusions

Here is an unconditional version of the
[uncapped exchange argument](EXCHANGES.md). It uses no
large-girth theorem, stationary limit, minimality or assumption
about cycles of length 32 or more.

Let $B$ be a finite simple graph. Choose a nonempty set $\Omega$
of $n$ vertices with total deficit from degree three at most one
on these vertices, measuring degrees in $B$. Its external vertex
boundary is $\partial\Omega$. Set
$$
 h=2\cdot10^{10},\quad T=16+8h,\quad
 C=2(16+T)+9,\quad c=1/(4Ch).
$$
Suppose $|\partial\Omega|\le n/h$. Assume the following two
conditions in $B[\Omega\cup\partial\Omega]$.

1. There is no simple cycle of length 4, 8 or 16.
2. For every vertex set $A$ and each fixed length $L$ among
   2, 4, 8 and 16, at most $2|A|$ simple length-$L$ paths
   can join distinct members of $A$ with disjoint interiors
   outside $A$. Their ends may repeat.

Choose any maximum packing of vertex-disjoint cycles in
$B[\Omega]$, minimizing total length among ties. **One can
replace some blocks of length at most 16 by cycles of length
at most $T$, each meeting its own old block, and get at least
$cn$ vertex-disjoint links of one common length in $1,2,4,8$
between different resulting blocks.** All new cycles and paths
are inside $\Omega$. The new packing is still maximum in number,
and every link has its interior outside the entire new packing.

In particular this holds on the whole graph whenever the total
deficit is at most one, the maximum degree is at most four and
the three cycle lengths are absent. Indeed every path in condition
2 uses two incidences at $A$ unavailable to all other paths of the
family, so there can be at most $4|A|/2$. There is no maximum
degree hypothesis in the general assertion.

Even without condition 2, its failure has a concrete consequence.
Either there is a dyadic cycle of length at most 32 (two paths
with the same end pair), or there is a **strictly smaller simple
graph of average degree greater than four** represented by a
uniform length-$L$ subdivision. Take the graph of end pairs on
$A$. At least one internal vertex lies outside $A$. Every simple
dyadic cycle in this smaller graph lifts to one in $B$ by
concatenation, since the consecutive junctions are distinct up
to final return and the path interiors are disjoint. This is a
reduction, with no claim that the smaller graph always has the
required cycle.

## Proof with constants

Use [sections 1 and 2](EXCHANGES.md#1-a-way-to-make-all-choices-at-once)
with $M=\infty$, $P=8$ and the parameters here. Work throughout
in $B[\Omega\cup\partial\Omega]$. The full degrees on $\Omega$
are retained. Under failure, a maximal family has fewer than
$n/(Ch)$ moves. Hence $|X|\le2n/h$. All clusters still have
no two disjoint cycles by maximality in number, regardless of
their sizes.

For the smaller replacement cap here, a cluster starting short
has diameter at most $8+8i$ after $i$ stages. Each new ear
vertex is within four edges of an old vertex, and the initial
cycle has length at most 16. At the stage of its addition the
ear and a shortest old path between its distinct ends therefore
give a simple cycle through it of length at most
$8+8+8(h-1)\le T$. This cycle must meet the original block,
since the cluster has no two disjoint cycles. It stays available
for every subsequent stage. Original vertices can use their
own block. Thus every proposed move used in the proof respects
the reservation cost $C$, even when the cluster is much larger.

Freezing before a batch of at most $n/h$ new vertices gives
$s=|S_0|\le3n/h$, $|R|\le2n/h$. Use $S=S_0$. The exterior
$U$ is a forest immediately. If $s=0$ then $R$ is empty too.
The leaves and shortest-cycle argument at the start of
[section 3](EXCHANGES.md#3-reducing-the-exterior-to-a-forest)
applies at every order because the packing was uncapped. Thus
$s\ge1$.

Apply [sections 4 and 5](EXCHANGES.md#4-getting-independent-arms-in-one-cluster).
The forest exceptional set there has size at most $1+22s$ with
the non-strict junction bound in condition 2. The discarded forest
vertices and one possible degree exception cost at most
$1+2326(1+22s)+48s\le53547s$. The two rounds of interior
sets give
$$
 |I|\le50s,\quad |H|\le51s,\quad |S\cup H|\le51s,
 \qquad |J|\le22\cdot51s=1122s.
$$
Consequently
$$
 |H|+|H'|\le |R|+(51+1122+53547+6\cdot1172)s
             =|R|+61752s .
$$
The [cluster exclusion](cores/README.md) and
[size bound](size/README.md) give $|W|\le3385(|R|+61752s)$.

For clarity, the [forest deletion count](../boundary013/README.md#2-deleting-down-to-a-pseudoforest-costs-a-linear-number-of-vertices)
applies with $A=W\cup S$, $m=|A|\ge1$. Only vertices in the
remaining forest need the degree hypothesis. In that argument
the number $a$ of isolates and leaves is now at most $2m+1$
by condition 2, and the number $z$ of disjoint eligible triples
at most $2m$. The same ordered-pair count gives
$|V(U)|\le3a+2+5z\le16m+5$. It follows that
$$
 n\le22m\le22(3385(|R|+61752s)+s)
   \le\frac{22(3385(2+3\cdot61752)+3)}{h}n <0.70n.
$$
This contradiction proves the stated bound. The constants are
loose. The relevance for a minimum counterexample is that the
four junction bounds hold there by uniform lifting at smaller order.
