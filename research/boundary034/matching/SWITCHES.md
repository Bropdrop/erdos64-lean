# A joint inequality over all pairings of separated vertices

Use the [one-deficit order minimum](../../../docs/TERMINAL_SELECTION.md)
$B$ of either type. The following is a written restriction in
arbitrary degree. It tests actual systems of disjoint paths with
a **single choice of pairing and all its edge or identification
decisions made simultaneously**. In particular two paths with
common vertices do not supply a two-path system.

Let $H$ be a proper smaller-order subgraph of $B$. Choose a set
$T$ of $2k\ge2$ vertices at pairwise distance at least three in
$H$, allowing infinite distances. Assume
$$
 \sum_{x\notin T}(3-d_H(x))_+
    +\sum_{x\in T}(2-d_H(x))_+\le1 .
$$

For $1\le t\le k$ count distinct records $(S,\pi,j)$, where

* $S\subseteq T$ has size $2t$, and $\pi$ is a pairing of $S$,
* $0\le j\le t$, and
* $H$ has $t$ pairwise vertex-disjoint simple paths realizing
  $\pi$ whose **total** length is $P-j$ for some power of two
  $P\ge4$.

Other vertices of $T$ may be internal to a path. Call the count
$R_t$. Different witnessing powers and path choices for the same
record do not increase it. In particular $R_1$ counts pairs at
each of the two shifts $0,1$, with a pair counted twice if both
occur.

**Theorem.** Put $(-1)!!=1$ and
$$
 \rho_{k,t}=\frac{2^{t-1}(t-1)!\,(2k-2t-1)!!}{(2k-1)!!}.
$$
Then
$$
     \sum_{t=1}^k \frac{\rho_{k,t}}{t+1}R_t\ \ge\ 1.       \tag{1}
$$
More generally one may test any subfamily of pairings. For each
record use any list containing all tested pairings in which it
could actually be used. Replace its factor $\rho_{k,t}$ by the
fraction of **all** pairings on that list, and the right side by
the fraction of pairings being tested. For instance to exclude a prescribed pair, discard its two
single-path records if present, leave the other coefficients
unchanged and use $1-1/(2k-1)$ on the right.

Consequently, for $k\ge2$,
$$
 \sum_{t\ge2}R_t\ \ge\ (k+1)\sqrt{k}
       \left(1-\frac{R_1}{2(2k-1)}\right).
$$
If no multi-path record exists, the pairs supporting **both**
shifts must meet every perfect matching of $T$. In particular
there must be at least $2k-1$ of them.

## Instances in both terminal cases

In case C start with $H=K=B-r$ and any two nonadjacent terminals.
Such a pair exists since distinct terminals have no common neighbor
in $K$. In case R with nonadjacent terminals use the same choice.
These pairs are at distance at least three. For adjacent terminals
$a,b$ in R take $H=K-a$ and start with $b,u$ where $u$ is the
other neighbor of $a$ in $K$. They cannot be adjacent since
otherwise $u$ would be a common neighbor of the terminals. They
have no common neighbor in $H$ by four-cycle exclusion. Here $b$
has degree one, $u$ at least two, and the other vertices degree
at least three. In every case the initial pair can be extended by
**any** even number of additional vertices satisfying separation.
For $k>1$ the initial pair may be forbidden in the test as above.

A further instance uses any shortest cycle of girth $g\ge9$.
Delete its vertices to obtain $H$ and use as $T$ all vertices
formerly adjacent to the cycle, when their number is positive
and even. Each has lost just one edge. Two vertices in $T$ have
distance at least $g-2-\lfloor g/2\rfloor\ge3$ by closing along
the shorter arc, or directly through the common attachment.
With an odd count one can omit a vertex whenever the displayed
deficit bound permits it, for instance when $H$ avoids the
exception of $B$.

## Repairing one pairing

Fix any perfect matching $M$ on the set $T$. For every edge
$e\in M$ independently choose $x_e=0$ to identify its ends,
or $x_e=1$ to add the edge. No two selected vertices were
adjacent or had a common neighbor. Thus there are no loops,
no duplications, and no changes of degree outside $T$.
An identification sums the degrees, costing no more deficit
than the allowance on the two original ends. In fact the ends
both have degree at least two except possibly one of degree
one. An addition increases both degrees by one. The result is
a nonempty smaller graph of total deficit at most one, so has
a simple dyadic cycle.

Open its added edges and also its visits to identified vertices
using different representatives. Visits using only one
representative lift unchanged. At least one pair opens since
$H$ has no dyadic cycle. The opened cycle has $t$ disjoint
path components in $H$. Distinct pairs have disjoint ends, and
each visited quotient class is used only once. In particular
no two paths use a common vertex even at an opened
identification. No unused identified pair has both ends in
the paths. The $t$ opened pairs form a submatching $I\subseteq M$
on $S$ and the path pairing $\pi$ has connected union with $I$,
counting a double edge when $t=1$. The paths have total length
$P-\sum_{e\in I}x_e$.

Accordingly all binary assignments are covered by the equations
$$
                      \sum_{e\in I}x_e=j                     \tag{2}
$$
from records compatible with $M$, meaning $I=M|_S$ covers $S$
and $I\cup\pi$ is connected. Relaxing the unused-identification
restriction only enlarges this cover. Without that relaxation a
record and assignment also require a realizing path system
avoiding double use of every unused identified pair. This
condition suffices for a simple quotient cycle, by reversing
the opening.

## Why the factor is $1/(t+1)$

Keep an inclusion-minimal cover by (2), removing duplicates.
Write $D$ for the variables used anywhere in it. Every nonempty
$A\subseteq D$ meets **strictly more** than $|A|$ equations.

Indeed take a smallest violating $A$. The equations meeting it
can be matched injectively to variables of $A$. For a singleton
this follows from its occurrence. Otherwise every nonempty proper
subset meets more equations than its size, forcing equality on
$A$ and giving Hall's condition on the variable side. Fix the
outside variables to miss all equations not meeting $A$. This
is possible by minimality of the cover. On $A$ take the product
of the left sides of the remaining equations minus their
respective right sides, after substitution. With $b$ factors,
the product's multilinearization has a positive coefficient on
the degree-$b$ monomial from the matched variables. Each
contribution of this degree picks different variables with
coefficient one, and a matching gives at least one contribution.
A nonzero multilinear polynomial over the reals cannot vanish
on the full binary cube, contradicting coverage.

Thus at least $|D|+1$ equations are needed and each involves at
most $|D|$ variables. Weight each equation on $t$ variables by
$1/(t+1)$. Their total weight is at least one. Distinct equations
for this matching require distinct records.

For a fixed record, exactly $2^{t-1}(t-1)!$ pairings on $S$
give a connected union with $\pi$. Contract the pairs of $\pi$
and list them in cyclic order with one distinguished first pair
and its direction fixed. Permute the others freely and choose
either direction for each. Joining successive pairs yields the
desired matching uniquely, also for one or two pairs. Pair the
remaining $2k-2t$ vertices arbitrarily. Averaging the weight over
all $(2k-1)!!$ matchings proves (1).

For $t\ge2$ the largest coefficient in (1) is at an endpoint
of that range since consecutive ratios
$2t(t+1)/((2k-2t-1)(t+2))$ increase. The first coefficient
there is $2/(3(2k-1)(2k-3))\le1/((k+1)\sqrt{k})$ for $k\ge2$.
At the other endpoint $\rho_{k,k}\le1/\sqrt{k}$ by induction
using $\rho_{k+1,k+1}/\rho_{k,k}=2k/(2k+1)$.
This proves the quantitative alternative. With no multi-path
record, a matching containing no doubly supported pair could
avoid every equation by choosing its bits independently.
A given pair occurs in fraction $1/(2k-1)$ of matchings,
giving the last count.

An upper bound on the actual records in a minimum remains open.
