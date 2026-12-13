# A stationary graph and two rails from a first moment

Suppose finite simple dyadic-free graphs have geodesics
$x_0,\ldots,x_n$ with $n\to\infty$. Use the two
[detour tests](README.md) in the ambient graphs. Write $a_i$
for the maximum distance from $x_{i-1}$ to $x_{i+1}$ after
deleting $x_i$ and optionally one more vertex other than
the endpoints. Write $b_i$ for the distance from $x_{i-1}$
to $x_{i+2}$ after deleting $x_i,x_{i+1}$, taking
$b_{n-1}=0$. Allow a set $E_n$ of $o(n)$ exceptional
interior indices. Assume
$$
                  \sum_{1\le i<n,\ i\notin E_n}(a_i+b_i)\le Cn
$$
with $C$ fixed. In particular a bounded mean of
$D_i=\max(a_i,b_i)$ after dropping $o(n)$ indices suffices.
At exceptional indices the tests may fail altogether.

**Reduction.** There is a stationary law of connected,
locally finite dyadic-free graphs $H$ with nonempty finite
levels indexed by $\mathbb Z$, edges changing level by at
most one, and a distinguished geodesic axis with one vertex
$x_i$ per level. After any two or fewer vertex deletions all
surviving axis vertices are connected to each other. The law
also marks two vertex-disjoint oriented double rays going
from negative to positive infinity in level, with a finite
expected number of their vertices per level. We call these
the two cheap rails. Three further rails, disjoint among
themselves, can be marked jointly as in [the rail construction](RAILS.md).
The two families may intersect each other.

The full level sizes need not have a first moment in this
argument. The distinction matters because all the bypasses
chosen for a single index can have total length of order
$a_i^2+b_i$.

## Record paths at their source indices

For each nonexceptional interior $i$ choose a shortest simple bypass $P_i$
from $x_{i-1}$ to $x_{i+1}$ avoiding $x_i$. For each internal
vertex of $P_i$, in order, record a simple alternative
between the same ends avoiding both $x_i$ and that vertex.
Each of these paths has length at most $a_i$. Also record
one path of length $b_i$ for the second test when applicable.
All choices can be made before sampling.

Use the following description at source index $i$.

* Record the axis vertex $x_i$ in its own slot. Record the
  integers $a_i,b_i$ and all the chosen paths as ordered
  lists of vertex slots, using a fresh slot per occurrence.
  At the two endpoint indices and at every exceptional
  index use only the axis slot and set both recorded costs
  to zero. Outside $[0,n]$ use an empty record with zero costs.
* Give each slot for vertex $v$ the integer offset
  $\operatorname{dist}(x_0,v)-i$ in the original graph.
  Its absolute value is at most $a_i+b_i+1$, since the
  paths start at $x_{i-1}$. Axis slots have offset zero.
* For **every** pair of source indices, including equal
  indices, store a table saying which pairs of slots
  represent the same vertex. Thus all intersections of
  paths are retained, including intersections with paths
  recorded at distant indices.

Shift the source indices by $-I$ with $I$ uniform in
$\{0,\ldots,n\}$, keeping offsets unchanged. For a finite
window of sources record their full lists and all tables
between them. The expected sum of the two costs at each
fixed shifted index is at most $C$. The window data are
tight on a countable set. Indeed by Markov's inequality
we can bound all its costs except with arbitrarily small
probability uniformly in $n$, and bounded costs leave only
finitely many records, including tables and offsets.

Pass to a diagonal subsequence with convergence of all
finite window probabilities. As in the
[layer sampling argument](../../boundary041/corridor/LIMIT.md#sampling-the-layers),
tightness ensures mass one and consistency under restriction.
The resulting nested records have stationary law, since
translating any window by a fixed integer $j$ changes the
sampling probabilities by at most $2|j|/(n+1)$. Almost
surely all indices are interior records with both tests.
Indeed for each fixed shifted index the chance of an
exceptional record is at most $|E_n|/(n+1)$ and the chance
of an endpoint or missing record tends to zero. Apply this
to all countably many indices. Truncating the recorded costs
before passing to the limit gives
$$
                    \mathbb E(a_0+b_0)\le C .
$$
This construction takes the limit of the source lists
before collecting all vertices at a given height. A bound
on the average costs alone need not control the contribution
of distant sources to a finite sample's central layer.

## Identify slots, then collect levels

Identify equivalent slots using the tables. The equivalence
laws and agreement of the height $i+\text{offset}$ for any
identified slots hold almost surely, since any failure
would appear in finitely many source records. Use these
heights as the levels. Include the edges of the axis and
the consecutive edges of all recorded paths, keeping just
one copy of each edge. The paths are simple with their
specified endpoints and avoidances, edges change level by
at most one, and there are no loops. These too are checks
on finite records. A dyadic simple cycle would have a finite
witness consisting of one source for each edge and the tables
certifying equality at joins and distinctness elsewhere.
Hence almost surely there is no such cycle. All vertices
belong to the axis or to paths attached to it, so $H$ is
connected. The axis remains a geodesic by the level bound.

For any level $\ell$ a source $i$ can contribute only if
$|i-\ell|\le a_i+b_i+1$. The expected number of indices
passing this test is
$$
 \sum_{i\in\mathbb Z}\Pr(|i-\ell|\le a_i+b_i+1)
           = \mathbb E\big[2(a_0+b_0+1)+1\big]<\infty
$$
by stationarity. Thus only finitely many sources can
contribute, almost surely, simultaneously for every level.
Each has a finite list, so all levels are finite and
$H$ is locally finite. Number the vertices within each
level starting with its axis vertex, then in order of
least representing slot, using source index followed by
local slot order. The construction is measurable by the
countable slot and equality tests and commutes with shifts.
In particular the resulting labelled graph is stationary.

After any two deletions, consecutive surviving axis positions
are joined either by their axis edge, by $P_i$ or one of its
alternatives across a single missing $x_i$, or by the second
test path across a missing $x_i,x_{i+1}$. In the single
missing case, if the additional deleted vertex hits $P_i$
it is internal and the corresponding alternative avoids it.
This proves the surviving-axis property in $H$.

## The smaller subgraph and stationary rails

Mark the subgraph $H_0$ consisting of the axis and just the
first bypasses $P_i$. After at most one deletion the surviving
axis is still connected in $H_0$. Let $N_i(\ell)$ count the
slots of $P_i$ at level $\ell$, with endpoints included.
Summing nonnegative terms and using stationarity,
$$
 \mathbb E |V(H_0)\text{ at level }0|
 \ \le\ 1+\sum_i \mathbb E N_i(0)
 \ =\ 1+\sum_i \mathbb E N_0(-i)
 \ =\ 1+\mathbb E(|E(P_0)|+1)\ \le\ C+2 .
$$

Use the [stationary marking proof](../../boundary041/corridor/FLOW.md)
with two colors on $H_0$ and three separate colors on $H$.
For the two colors, after one deletion join axis vertices
strictly below and strictly above the slab in $H_0$ and
trim at the last lower-level visit before the first upper
one. Finite vertex Menger gives two disjoint slab crossings.
The same argument in $H$ allows two deletions and gives
three crossings. The closed marking constraints for the two
families can be imposed simultaneously, requiring edges of
the first family to be marked as belonging to $H_0$. Use
the labelled graph with that subgraph as the fixed marginal
in the measurable choice and stationary averaging, then
choose a positive double ray per color as in that proof.
No disjointness between families is imposed. Both cheap
rails lie in $H_0$, so their combined number of vertices at
level zero has finite expectation, as claimed.

## Uniform truncation

Combining the reduction with [the contradiction for the
two travel paths](TRANSFER.md), for every fixed $C$ there
are finite integers $K,n_0$ such that every geodesic of
length $n\ge n_0$ in a finite dyadic-free graph satisfies
$$
                    \sum_{i=1}^{n-1}\min(D_i,K)>Cn .
$$
Here $\min(\infty,K)=K$. Otherwise take a sequence with
$n,K\to\infty$ and truncated sum at most $Cn$. Drop the
indices with $D_i>K$. There are at most $Cn/K=o(n)$ of
them, and the remaining sum of $a_i+b_i$ is at most
$2Cn$. The reduction gives exactly the stationary law
excluded by the transfer argument.

For a fixed $K$, dropping $o(n)$ arbitrary indices from
the truncated sum loses only $o(n)$, so the same conclusion
along any such sequence follows by first using $C+1$.
Thus a vanishing fraction of arbitrarily costly detours
cannot by itself account for the divergence.
