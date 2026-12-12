# A high-girth obstruction to selecting a matching

The matching contraction condition, even with simplicity of the contracted
cycle required, can hold at arbitrarily large girth. The examples here have
actual dyadic cycles. This is a limitation of arguments using a bounded list
of forbidden lengths and local necessary conditions. It leaves open the
selection problem under the full minimal-counterexample hypotheses.

**Theorem.** Fix an integer $P\ge4$ and any constant $D\ge3$. For all
sufficiently large orders there is a finite simple graph with minimum
degree at least $D$ and girth $P+1$ satisfying all the following.

* For **every nonempty matching** $M$, some induced $(P+1)$-cycle contains
  exactly one edge of $M$.
* For every vertex $v$ and any two distinct neighbors $x,y$, there is a
  simple $(P+2)$-cycle using the turn $x,v,y$ and no further neighbors of $v$.
* Every pair of distinct vertices lies on a simple $2P$-cycle.

Take $P=2^k$. Then the graphs have no dyadic cycle through length $P$.
Every nonempty matching has a witness with the *smallest positive* gap,
one. Its image after contracting the matching is a genuine simple
$P$-cycle, since inducedness excludes matched chords. Such a graph
has **no nonempty matching cut**, since a cycle crosses a cut evenly.
The second condition also gives the neighborhood-contraction witnesses.
The third exhibits dyadic cycles at the next scale.

## A conditional avoidance estimate

Use the model with each possible unordered edge independently present
with probability $p$. A pattern is the event that all edges in a fixed
edge set appear. Let $A$ be a pattern of $a$ edges. Let $\mathcal B$
be a finite list of patterns to avoid, all having nonempty edge sets.
Then

$$
 \Pr(A\mid \text{no pattern in }\mathcal B)
 \ \ge\ p^a\left(1-
 \sum_{B\in\mathcal B:\ E(B)\cap E(A)\ne\varnothing}
   p^{|E(B)\setminus E(A)|}\right).
$$

Indeed, let $F$ be avoidance of patterns disjoint in edges from $A$, and
$J$ avoidance of the others. In the ratio
$\Pr(A\cap F\cap J)/\Pr(F\cap J)$ upper-bound the denominator by
$\Pr(F)$, and use independence of $A,F$. This leaves the lower bound
$p^a\Pr(J\mid A,F)$. Given $A$, the remaining variables are still
independent. For each intersecting $B$, its occurrence is increasing on
these variables while $F$ is decreasing. Thus
$\Pr(B\mid A,F)\le\Pr(B\mid A)$. The union bound proves the estimate.
The correlation inequality used here follows by induction on the number
of variables. Condition on the last bit, apply the inequality on each
slice, and note that the two conditional means vary in opposite directions
as the last bit changes, so their covariance is nonpositive.

## Simultaneous path property

Choose $1/P<\alpha<1/(P-1)$, set $d=n^\alpha$ and $p=d/n$. Work
throughout under the condition $H$ that there is no cycle of length
$3,\ldots,P$. It has positive probability, since the empty graph is
allowed. All estimates below are uniform for fixed $P,D$ as $n$ grows.

Prescribe an arbitrary nonempty matching $T$ of $t$ unordered pairs in the
complete graph, **without conditioning on the presence of the pairs**.
Also prescribe a set $Z$ of at most $P+D$ vertices. Consider the simple
paths of length $P$ joining the endpoints of one of the pairs, avoiding
all edges of $T$, with interior disjoint from $Z$. Orient each pair
once, so no path is duplicated. There are at least
$t n^{P-1}/2$ such paths for all sufficiently large $n$. Indeed, per
pair the internal positions give $n^{P-1}$ choices before restrictions.
Repetitions, prescribed vertices, and use of any edge of $T$ each
discard $O(n^{P-2})$ choices. For two consecutive internal positions,
at most $2t\le n$ ordered pairs are forbidden. At an endpoint at most
one next vertex is forbidden.

List these path patterns in any order. Given $H$ and failure of all
predecessors we claim that the next path $A$ occurs with probability at
least $p^P/2$. Apply the estimate above, taking the forbidden list to
consist of all short cycles and all earlier paths. To bound its sum, fix
the exact shared edges. There are only boundedly many choices of their
positions and orientations in both patterns, since $P$ is fixed. Write
$j\ge1$ for the number of shared edges and $r\ge1$ for their number of
connected runs. These edges specify $j+r$ vertices. No cycle lies
entirely in a path, and distinct length-$P$ paths here have different
edge sets, so at least one edge always remains to be chosen.

* A cycle of length $s\le P$ has at most $n^{s-j-r}$ completions
  for each placement. Its total contribution at this placement is bounded
  by $n^{s-j-r}p^{s-j}\le d^{P-1}/n$.
* An earlier path has at most $n^{P-1-j}$ completions per placement.
  If neither endpoint is specified by the shared edges, choose a pair
  in at most $n$ ways and fill at most $P-1-j-r$ internal positions.
  If one endpoint is specified then its mate is determined by $T$,
  leaving at most $P-j-r$ positions. If both are specified then $r\ge2$,
  since one run from endpoint to endpoint would be the whole path.
  This leaves $P+1-j-r$ positions. In every case the contribution is
  at most $n^{P-1-j}p^{P-j}\le d^{P-1}/n$.

The sum is $O(d^{P-1}/n)=o(1)$. This proves the claim. Multiplying
successive conditional failure probabilities, the probability given
$H$ of no suitable path for $T,Z$ is at most
$\exp(-t d^P/(4n))$. There are at most $n^{2t}$ choices of the
matching and $O(n^{P+D})$ choices of $Z$. Since $d^P/n$ grows as a
positive power of $n$, summing over $1\le t\le n/2$ gives $o(1)$.
Thus some graph satisfying $H$ has the path property simultaneously for
all these prescriptions.

## From paths to the claims

For any vertex $v$, take a singleton pair $v,w$ with $w\ne v$.
If $v$ had fewer than $D$ neighbors, forbidding its entire neighborhood
as $Z$ would make the first internal step impossible. Hence minimum
degree is at least $D$.

Now apply the path property with $T=M$ an actual nonempty matching.
The path closes along its designated edge to a simple $(P+1)$-cycle
with just that one edge of $M$. Any chord would produce a cycle of
length at most $P$, excluded by $H$. This also gives the exact girth.

For a turn $x,v,y$ choose $T=\{xy\}$ and $Z=\{v\}$. Add the two
edges of the turn to the resulting path. A further neighbor of $v$ on the
path would create a cycle of length at most
$\lfloor P/2\rfloor+2\le P$, again impossible. Finally for any two
vertices use their singleton pair twice, on the second occasion forbidding
all interior vertices of the first path. The two paths form a simple
$2P$-cycle. This completes the proof.

This existence argument uses elementary probability and has no Lean
formalization or priority claim here. The parameter $D$ is a lower
bound. The construction does not establish the same result in the cubic
case. It also does not impose edge-minimality.
