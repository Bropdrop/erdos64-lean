# Forcing the location of a power of two

This packet starts at `e186a13dd93c72463a554f07465b3265c9566fe9`
on `research/odd-descent`. A dyadic cycle is simple of length
$2^k$ for some $k\ge2$. Logs are natural unless specified.
The full conjecture remains open here.

## From treewidth to a dyadic simple cycle

**[Main written theorem](expansion/WIDTH.md).** Set
$D_N=\exp(10^{-6}\sqrt{\log N})$. For sufficiently large
$N$, if a simple graph $R$ on $N$ vertices has no dyadic
cycle, then
$$
             \operatorname{tw}(R)\le N/D_N^{1/20}
$$
in each of the following settings.

* $R$ is the [selected graph $K$ of packet 039](../boundary039/pairs/REDUCTION.md)
  or an induced subgraph with at most $N/D_N^{9/10}$ external
  neighbors in $K$. Degrees are unrestricted.
* $\Delta(R)\le D_N^{1/20}$ and at most $N/D_N^{9/10}$ vertices
  are cut vertices or have degree below three. This gives a
  theorem for **2-connected bounded-degree graphs of minimum
  degree at least three and linear treewidth**, without any
  minimality assumption.
* $R$ is of minimum order for the stronger problem allowing
  total deficit at most two, again with unrestricted degrees.

In each case some set of at most $N/D_N^{1/20}+1$ vertices
separates the graph into components of order at most $N/2$.
This assertion concerns the graph itself, including when
there is no specified arrangement of variable passages.

**[General alternative](expansion/ALTERNATIVE.md).** For
arbitrary degrees and minimum degree at least three, a
dyadic-free graph exceeding this width bound must contain
at least $N/D_N^{3/4}$ disjoint sets of size at most $64D_N+1$.
Each induces a graph that, possibly after adjoining one
vertex with specified incidences, is dyadic-free with total
degree deficit at most two. In a one-deficit minimum this
last shortfall has to be exactly two. Such a comparison
graph alone does not answer Erdős 64.

## Why placement is forced in the stated families

The fixed cost includes the return and changes as the two
closing contacts change. The argument selects both contacts
so that the adjustments available **between those contacts**
suffice. It never requires the same choice to hit a power
on every span.

1. [The basic expansion theorem](expansion/README.md) first
   gives the construction in a graph that expands on its
   own. For any fixed $0<\gamma\le1$, a sufficiently large
   $n$-vertex 3-connected graph with at most one edge deleted,
   $\Delta\le n^{1-\gamma}$ and vertex expansion at least
   $\exp(-\sqrt{\gamma\log n}/1000)$ has a dyadic cycle.
   All measurements are after the deletion. [Two large trees](expansion/PRODUCTION.md)
   at each short cycle allow for many previously used vertices
   while keeping the cost of a connection small. The [chain](expansion/CHAIN.md)
   has many contacts with one exterior tree. Pairing bins at
   successively smaller scales precludes missing every power.
2. [At unbounded degrees in the selected graph](expansion/UNBOUNDED.md),
   deleting a small set may affect many neighbors. The
   [arbitrary-set version of private contacts](expansion/PENDANT.md)
   controls the resulting cut vertices and pairs of losses.
   A [3-connected torso](expansion/TORSO.md) keeps real
   paths for each edge. A [two-terminal congruence lemma](minimum/MARKED.md)
   handles parallel choices and internally deficient vertices.
   Three disjoint exits now force a change nonzero modulo
   each specified odd prime or four.
3. [Prescribe a periodic order](expansion/PERIOD.md) for
   these different changes. Whole periods in every long
   span give a common gcd dividing two. After discarding
   bounded end ranges, every even adjustment needed by the
   paired bins is attainable. All links and both return
   contacts are protected.
4. [When treewidth is large](expansion/WIDTH.md), recursively
   cut to a region retaining both expansion and width.
   The key saving is to charge disjoint outermost cuts and
   [outermost short cycles](expansion/CYCLES.md) once each.
   This finds a short induced cycle with connected complement
   despite a much larger set of exceptional vertices.

## The checked placement criterion

[`Erdos64.placement`](../../Erdos64/Placement.lean) uses
ports $x_0,\ldots,x_m$ and regions $S_i$. For $i<j<m$,
$S_i\cap S_j\subseteq\{x_j\}$. Each region gives two
simple paths from $x_i$ to $x_{i+1}$ of lengths $a_i$ and
$a_i+w_i$. A fixed simple return $q$ from $x_m$ to $x_0$
has its interior outside all the regions. For nonnegative
integer costs put $B=\sum a_i+|E(q)|$, $W=\sum w_i$.
If
$$
     w_i\le1+\sum_{j<i}w_j,\qquad 3\le B\le W+2,
$$
then there are $k\ge2$ and a simple path $p$ such that
`p.append q` is a Mathlib `IsCycle` of length $2^k$.

The first inequality lets the next translated interval start
at most one past the old interval, so all subset sums from
zero to $W$ occur (`placement_sums`). For each selected
subset the regions give a simple concatenation. The return
then gives the exact cycle length when the total is at least
three (`placement_subset`). The first power strictly above
$B-1$ is at most $2B-2\le B+W$, which finishes `placement`.
See the [independent statement](../../PlacementChallenge.lean)
and [verification archive](../../verification/research040/README.md).
The expansion and separator results use other placement
arguments and are written proofs outside these kernel checks.

## Additional routes to placement

* [Charged doubling](minimum/README.md) and its
  [short cases](minimum/SHORT.md) show that for a closest
  pair of three degree-two ports, adjoining a common neighbor
  giving a 3-connected completion, the maximum passage length
  including both attachment edges is at least twice the
  minimum, assuming no 4- or 8-cycle in the region and
  excluding a bare triangle. A [second completion](minimum/COLLAR.md)
  forces passage lengths on both sides of possibly different
  powers, simultaneously for all three pairs under its
  stated selection.
* [Small even shortenings](chords/SHORTEN.md) for near-spanning
  cycles and paths yield a [protected-segment version](chords/PROTECTED.md)
  and [exact placement using a Hamiltonian arc](chords/PLACEMENT.md)
  under the stated smaller-order and degree hypotheses.
* For a [graph of variable passages](distributed/README.md)
  there is a separate [treewidth bound](distributed/WIDTH.md).
  [Length scales](distributed/HEAVY.md), the [sparse case](distributed/UPGRADE.md)
  and [matching averages](distributed/SPARSE.md) give
  $\operatorname{tw}(Q)\le n\exp(-10^{-8}\sqrt{\log n})$
  in the specified model even without a bound on individual
  costs. This applies to all eligible three-edge components
  on a longest even cycle. For an [arbitrary ordering of
  matched pairs](routes/README.md) with both parities and
  two close lengths, the [long-route estimate](routes/HEAVY.md)
  allows unbounded route lengths too.

These are research results in this repository. No new
finite classification or historical priority claim is made.
The [continuation](../../docs/CONTINUATION.md#after-forcing-placement-at-large-treewidth)
records the unclosed small-separator and small-region cases.
