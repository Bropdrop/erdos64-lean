# Partial trails with no prescribed root

We give an alternative target to the [four-edge terminal
problem](../../boundary049/packing/FAILURE.md). It uses only a
loopless **4-regular, 4-edge-connected multigraph**. There are
no ordinary degree-three vertices left. A positive fraction
of the vertices are flexible. Each remaining vertex has one
specified pairing of its four incident edges. We call such a
vertex locked.

Take any collection of edge-disjoint trails, open or closed.
At a locked vertex used in two passages, the two transitions
must be its specified pairing. A single passage is unrestricted.
Count a violation at a locked vertex just once. At endpoints
of open trails impose no restrictions. Count a closed trail
cyclically, including its last-to-first transition. Only trails
of positive length are needed.

**Theorem.** Suppose there is a sequence as in the
[packing theorem](../../boundary049/packing/README.md), of
orders tending to infinity, with negligible boundary and
dyadic-free expansions. Then there is a sequence of the
multigraphs above, of orders $N\to\infty$, with at least
$\alpha N$ flexible vertices for some fixed $\alpha>0$,
on which the following holds for every fixed $\epsilon>0$.
Any such collection meeting $\epsilon N$ vertices satisfies
$$
       \#\{\text{trails}\}+\#\{\text{violations}\}
                    \ \ge\ c_\epsilon N
$$
for some $c_\epsilon>0$ and all sufficiently large indices.
We may also require that splitting every locked vertex into
two adjacent degree-three vertices according to its pairing
leaves **every** cut with at least two vertices on both sides
of size at least four.

Thus a positive coverage fraction by sublinearly many trails
with sublinearly many violations in this class would suffice to
bound the surviving primitive cubic cores. No turns at a chosen
root have to be prescribed. The pairing restrictions at the
locked vertices are substantial. We derive a
[necessary obstruction to merging circuits](MERGING.md)
using actual changes of the matching that creates them.

## Working in one four-edge shore

Here $Q$ is simple, cubic and 3-connected, with every
three-edge cut isolating a vertex. Apply the disjoint covering
result of the packing theorem with lower size thresholds tending
to infinity sufficiently slowly. Choose one four-edge shore $A$
inside the region at each step, of order $m\to\infty$. Its
boundary in $Q$ is four, and its own expansion is dyadic-free
by restriction. In particular by the
[carrier path bound](../../boundary048/local/CORES.md#a-uniform-bound-on-passage-coverage)
every packing of $o(m)$ vertex-disjoint paths in $Q[A]$
covers $o(m)$ vertices. We refer to this as (P).

Apply the packing theorem a second time, **inside $A$**, with
lower size four and coverage one half. For a fixed $L$ this
gives at least $m/(2L)$ disjoint four-edge shores of order
at most $L$. Discard those meeting an inner end of the cut of
$A$, losing at most four shores. Denote the resulting family by
$\mathcal D$.

## Closing many shores under one matching

The [perfect matching argument of packet 004](../../boundary004/gadgets/interval_theorem.txt)
uses Edmonds' matching polytope theorem. Its hypotheses hold
in $Q$. The constant edge weight $1/3$ has incident weight
one at every vertex, and every odd set has odd cut size at
least three by cubicity and bridgelessness. So we may choose a
random perfect matching of $Q$ with all edge marginals $1/3$.
Each $D\in\mathcal D$ has even order by cubicity, so the
number of selected edges in its cut is even. The mean is $4/3$.
The probability of selecting none is at least $1/3$.
Fix a matching leaving at least $|\mathcal D|/3$ of those
cuts unused.

We need a perfect matching **inside** $A$. First one exists
by Tutte's perfect matching theorem. If $S\subseteq A$ and
$o$ counts the odd components of $Q[A]-S$, each has boundary
at least three in $Q$. Thus $3o\le3|S|+4$. Since $|A|$ is even,
$o$ has the parity of $|S|$, giving $o\le |S|$.

The ambient matching restricted to $A$ misses at most four
vertices. In its symmetric difference with a perfect matching
of $Q[A]$, the path components pair these missed vertices.
Flip on those paths alone. The result is a perfect matching
of $Q[A]$. There were at most two disjoint paths, covering
$o(m)$ vertices by (P). Hence only $o(m)$ disjoint shores
could lose the property that their cuts are unused.

Retain a family $\mathcal B\subseteq\mathcal D$ of
$\Omega(m)$ shores closed under the repaired matching. From
now on one may take **any** perfect matching $M$ of
$$
                   Q[A-\bigcup_{D\in\mathcal B}D].
$$
Such a matching exists by restriction. It need not arise
by the random argument.

## The quotient and the trail bound

Contract $V(Q)-A$ to a vertex $t$, each $D\in\mathcal B$
to a flexible vertex and each pair of $M$ to a locked vertex.
At the latter vertex the pairing puts together the two edges
coming from each of its two original sites. Drop loops and
keep parallel edges distinct. Treat $t$ as flexible.

The multigraph $K$ is 4-regular. Every cut has at least four
edges by lifting, since each group has at least two sites.
The same argument applies to cuts with two or more vertices
on each side after undoing the pair contractions. The order
$N$ of $K$ is between $m/L$ and $m+1$, and there are
$\Omega(N)$ flexible vertices.

Suppose along a subsequence that $o(N)$ trails with $o(N)$
violations meet at least $\epsilon N$ vertices. Set aside
$t$, the endpoints of open trails, and all vertices with
violations. There are $o(N)$ such vertices. Close each open
trail by an artificial edge. At every locked vertex outside
the set-aside vertices keep the transitions of the trails.
This is possible by using the actual matching edge for a
single passage between its two ends when necessary. A single
passage at just one end needs only that site. Two passages
use one site each, with the specified transitions.

We may first merge any two closed trails meeting at a flexible
or set-aside vertex by switching their transitions there.
This decreases the trail count and leaves all fixed transitions
unchanged. Repeat until no such meeting remains. At a flexible
vertex other than $t$ and outside the set-aside vertices,
there are either two or four used incidences when visited.
The shore has distinct inner ports and is 2-connected, by the
[four-edge cut argument](../../boundary048/four/README.md).
A pair of ports admits a path. For four ports cut the single
trail there to see the pairing made by its two outside segments.
Menger gives disjoint paths across this split, which preserve
one closed trail. Reversing a segment preserves earlier unordered
transitions. Perform the replacements successively. Even where
different trails share a locked vertex their actual passages
are disjoint.

Erase all occurrences of set-aside vertices and all artificial
edges. There are $o(N)$ erasures, counting occurrences,
since the original degree is four and only $o(N)$ edges
were added. Open any surviving closed trail by removing one
edge. Retain singletons when necessary. We now have $o(m)$
vertex-disjoint simple paths in $Q[A]$, retaining a site of
every visited vertex except those set aside. They cover
$\Omega(m)$ sites, contradicting (P). This proves the theorem
by the subsequence criterion, uniformly over choices of $M$.

All lengths relevant to the dyadic condition remain in the
original expansion. The argument transfers path **coverage**
from the multigraph, with no inference about preservation of
cycle lengths under matching contraction.
