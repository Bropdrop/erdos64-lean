# Arbitrary branching with a four-edge direct cut bound

This addresses the [reduced terminal problem](../../boundary049/packing/FAILURE.md#a-smaller-purely-combinatorial-target).
Use a finite hypergraph $H$ on $n\ge4$ marks, with ordinary edges
and triples, each having distinct members. Multiplicities are
allowed. Every mark has degree four. As usual each triple is
realized by one fresh vertex adjacent to its members. Write $D_0$
for the graph of ordinary edges, called direct edges.

**Theorem.** Suppose at least four **direct** edges cross every
cut with at least two marks on each side. For every mark $t$,
every two or four selected incidences there, and every matching
of the selected incidences, there is one closed trail visiting
every mark that uses exactly the selected incidences at $t$
with the prescribed turns.

There is no bound on the number of triples or on their rank
in the [skeletal partition test](../../boundary049/hyper/PARITY.md).
Here triples may participate in many singleton cuts of size
four. The extra direct cut bound is essential to the proof.
The general reduced problem requires only five crossing
**hyperedges** on nonsingleton cuts.

## Two different spanning requirements

We first give a sufficient test on a vertex set $V$ after
removing $t$. Suppose we have three disjoint lists of resources.

* $D$ is an ordinary graph on $V$.
* $F$ consists of ordinary edges we have committed to use.
* $R$ consists of optional ordinary edges or triples.

All edge copies are separate. For a partition $\mathcal P$ into
$q$ parts, write $e_D$ for the number of crossing $D$ edges,
$r_F$ for the forest rank of $F$ on the parts (loops have rank
zero), and $c_R$ for the number of components on the parts
using $R$ alone. A triple joins all the parts it meets.

**Test.** If for every $\mathcal P$
$$
                       e_D+r_F\ \ge\ q+c_R-2,                 \tag{1}
$$
there is a connected even subgraph spanning $V$ containing all
of $F$ and using each triple at most once as a two-edge path.

To prove the test, on $D$ take the graphic matroid after
identifying each component of $F$ to one point. Take a second
graphic matroid after instead identifying each component of $R$.
We want disjoint spanning trees in the two contracted graphs.
For $S\subseteq D$ let $k_F(S),k_R(S)$ count components
after joining by $S$ together with $F$ or $R$, respectively.
The two ranks on $S$ are $k_F(\varnothing)-k_F(S)$ and
$k_R(\varnothing)-k_R(S)$. Thus the matroid union formula gives
the desired trees if
$$
               |D\setminus S|\ \ge\ k_F(S)+k_R(S)-2
               \qquad(S\subseteq D).
$$
Here we use the same [rank formula](../../boundary049/routing/README.md#a-quota-calculation)
for two possibly different graphic matroids. Indeed the
maximum total cardinality of two disjoint independent sets is
the minimum over $S$ of $|D\setminus S|$ plus the sum of the
two ranks on $S$. Taking the components of $S$ for the parts
in (1) gives the inequality since $k_F(S)=q-r_F$ and
$k_R(S)=c_R$.

Use all of $F$ and the first tree. This connects $V$.
The second tree together with the stars and ordinary edges
of $R$ also connects $V$. Take a spanning tree of this
second realization, including its star centers. From it
add just the edges whose removal separates an odd number
of the current odd vertices from the rest. This corrects
all parities by summing from the leaves, using the fact
that the odd set is even. Every star center gets zero or
two edges. Omit unused centers. This proves the test.

## Preparing the prescription

Write $k(v)$ for the number of triples at $v$. First
$k(v)\le2$ for all $v$. If $v$ has direct degree one,
its cut together with its unique direct neighbor costs
at most three direct edges. If it has direct degree zero,
combine it with another mark of any incident triple for
the same contradiction. Both cuts have at least two marks
on the opposite side.

Put $V=V(H)\setminus\{t\}$ and $D=D_0-t$. Keep triples
not touching $t$ in a list $R_0$. Each unselected triple
at $t$ contributes its other two ends as an optional ordinary
edge to $R_0$. Ignore unselected direct edges at $t$.

For each matched pair, make one **mandatory** ordinary link
in $F$ as follows. Each selected incidence at $t$ that is
direct specifies its other endpoint. A selected triple gives
a free choice of either of its other two members. Choose
the two specified endpoints to be distinct whenever the
pair involves a triple, which is always possible. If two
direct edges specify the same endpoint allow a loop. Each
link represents a path through $t$ with the required turn,
using a separate center on every selected triple. Replacing
all mandatory links by these paths in a closed trail
preserves that trail and enforces precisely the prescription.

## Releasing one edge in dense components

In $R_0$ every degree $l(v)$ is at most two. For each
component on a vertex set $W$ with
$$
                        \sum_{v\in W}(2-l(v))<2,               \tag{2}
$$
remove one edge from $R_0$ without disconnecting $W$.
Make one pair from this edge mandatory in $F$, choosing
any two members. The pair can be used through its own
center when present. Write $R$ for the list after the removals.

Here is why this is possible. A component satisfying (2)
has at most one vertex of degree one and none of degree
zero. It has at least two edges since each edge has at
least two members. Its intersection graph on edge copies
is connected and has two vertices whose separate deletions
preserve connectivity, for example two leaves of a spanning
tree. Delete a copy among these that avoids the possible
degree-one vertex. All vertices still occur and the remaining
edges connect them. Consequently $R$ and $R_0$ always give
the same component partition, also after identifying parts.

## The count

Take any partition of $V$ into $q\ge2$ parts. For each
singleton $\{v\}$ its direct boundary in $D_0$ is $4-k(v)$.
Every nonsingleton costs at least four in $D_0$, since $t$
and another part are outside. Summing and then removing $t$
gives
$$
                 2e_D\ge4q-4+k(t)-\sum_{\{v\}\in\mathcal P} k(v).
                                                               \tag{3}
$$

Group parts into the $c_R$ components joined by $R$. For
a group of $h$ parts having a nonsingleton part, the sum
of $l(v)$ over its singleton parts is at most $2(h-1)$.
For an all-singleton group the same holds unless it is a
component satisfying (2). Let $j$ count these exceptional
groups. Each contributes at most two extra units, and
each has its own mandatory pair from the release step,
with both ends distinct singleton parts. These $j$ pairs
are independent on the parts.

It remains to account for the difference between $k(v)$
and $l(v)$ at singletons. This counts other members of
selected triples at $t$ lying in singleton parts. Write
$s\le k(t)\le2$ for the number of those triples. If every
mandatory link involving a selected triple stays within one part, each
selected triple contributes at most one unit. Indeed its
chosen endpoint is in a nonsingleton part by the distinctness
choice. The extra sum is at most $s\le k(t)$.

Otherwise a mandatory link involving a selected triple
crosses. It increases the rank beyond the $j$ pairs by at
least one. These $j$ released pairs are disjoint on the parts
and each joins two singleton parts whose vertices have
$l(v)=2$, since we avoided all degree-one vertices.
By $k(v)\le2$ neither vertex can represent a selected
triple at $t$. Thus the crossing link is independent of
the $j$ pairs. In this case the extra sum is at most
$2s\le k(t)+2$ and $r_F\ge j+1$.

In all cases
$$
               \sum_{\{v\}\in\mathcal P} k(v)
                      \le 2(q-c_R)+k(t)+2r_F .
$$
Together with (3) this proves (1). Its one-part case is
automatic. Apply the test, take an Euler circuit, and
replace mandatory links and shortened edges by their
original paths. Distinct edge copies and distinct centers
make this a closed trail in the given graph. This completes
the proof.

## Unbounded examples in the reduced family

Take a circular ladder on two cycles of length $3h$, $h\ge2$,
with rungs joining corresponding indices modulo $3h$. Use the
ladder as the direct graph. On the top add one triple on the
indices $3i,3i+1,3i+2$ for each $0\le i<h$. On the bottom use
the shifted indices $3i+1,3i+2,3i+3$. Every mark has degree
four and a triple. At a partition into singletons these $2h$
triples yield a forest of rank $2h$ by taking one pair per
triple.

A direct cut splitting both cycles costs at least four, and
equality keeps the rungs intact. Then the same split on both
cycles separates consecutive indices somewhere, crossing a
triple on at least one of the two cycles by the shift. If just
one cycle splits, the side missing the intact cycle costs at
least its order plus two direct edges. At cost four it has two
vertices, necessarily splitting a triple. Separating the
cycles intact costs $3h$. Thus every cut with at least two
marks on either side costs at least four direct edges and
at least five hyperedges altogether. All singleton cuts have
size four and involve triples.

## A second condition allowing three-edge direct cuts

Suppose instead that **every direct cut costs at least three**
and every bipartition with at least two marks on both sides
costs at least five hyperedges in $H$. Then the same conclusion
holds. In particular nonsingleton cuts of direct cost three
are allowed in this version.

Now $k(v)\le1$. Use the same $D,F,R_0$ as before and take
$R=R_0$ without any edge releases. For $q\ge2$ put
$\delta(A)=4-d_{D_0}(A)\le1$ for each part. Equation (3)
holds with $\sum_A\delta(A)$ in place of the singleton sum,
with equality. For a component of $h\ge2$ parts under $R$,
the deficit sum is at most $h\le2(h-1)$.

A component consisting of a single part $A$ has no triple
crossing from $A$ to $V\setminus A$ except possibly the one
selected at $t$. Here a triple shortened at $t$ may also
have both remaining ends in $A$. In the original hypergraph,
all triples crossing the cut of $A$ must therefore meet
$t$, so at most one does. Thus a nonsingleton such $A$ has
at least four direct edges out by the five-hyperedge condition.
If $A$ is a singleton, its deficit is zero unless its vertex
belongs to a selected triple at $t$, since any unselected
triple through it gives a crossing edge of $R$.

There are at most two of these exceptional singleton parts,
necessarily with $k(t)=1$ if any exist. When there are two,
the mandatory link using the selected triple crosses since
its chosen endpoint is in one of these singleton parts and
its other endpoint is distinct. Thus always
$$
                \sum_A\delta(A)\le2(q-c_R)+k(t)+2r_F .
$$
This gives (1) and proves the second assertion.

## Sparse triples without a direct cut bound

A different use of the two trees proves the [full assertion
with at most four triples](RED.md) in the reduced problem.
With [six triples](SIX.md) it proves all prescriptions except
possibly those omitting two direct edges, and gives a two-set
test for the remaining choice of reserved triples.
