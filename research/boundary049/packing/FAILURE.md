# Disjoint failures in the original graph at every fixed scale

The [rooted test](BRANCHING.md) can be localized further.
Fix **any** lower size bound $a\ge4$ on each child. Use the
same hierarchy, taking only inclusion-maximal eligible shores
of order at least $a$ at every stage.

**Theorem.** For this $a$ there exist $L,N,\eta,c>0$ such
that in the [setting of the packing theorem](README.md),
if $m\ge N$, $b\le\eta m$ and the assigned expansion has
no simple dyadic cycle, there are at least $cm$ **pairwise
disjoint actual shores** of order at most $L$ failing the
test. Each has at least four children of order at least $a$.
We may insist that the entire induced shore with its four
outlets, child sets, substitutions and a failing prescription
be the same up to isomorphism at all these occurrences.
The type may depend on the input. Each occurrence has a
dyadic-free expansion and four distinct inside attachment
sites. Their ambient exterior graphs need not be identical.

To prove this work with $b=o(m)$ and $m\to\infty$.
First, the [small-quotient argument](EXPOSURE.md) for
$o(m)$ protected sites still works with this lower bound.
Start with the unrestricted maximal shores, of which there
are $o(m)$. Simply expand back all those smaller than $a$.
This adds $o(m)$ sites and leaves exactly the new maximal
shores contracted. A larger shore cannot be contained in a
discarded one. Thus the [simultaneous refinement and routing
argument](BRANCHING.md#sparse-nodes-have-few-incident-children-in-total)
applies without change. Every contracted set retained for
that argument has order at least $a$. This gives positive
linear order many failures. The [four-mark theorem](../ports/FOUR.md)
now rules out every node with one, two or three children.
A leaf passes by 2-connectivity and Menger.

For any threshold $T_m\to\infty$ the **number of nodes whose
full shore has order at least $T_m$ is $o(m)$**. Mark a site
in each inclusion-minimal such shore. These shores are disjoint,
so there are at most $m/T_m$ new marks. Keep also the protected
sites of the formal root. Each large shore contains a mark and
misses the protected sites. Its inside and outside are connected
in $Q$, since each component costs at least three edges. In
$Q[U]$ every outside component still contains a protected site
as it either meets an outgoing edge or contains the whole
exterior. So the [tree deletion argument](README.md#a-small-set-controls-every-short-bond-meeting-it-on-both-sides)
bounds the union of all their crossing edges by $o(m)$.
The four inner boundary sites are residual and hence distinct
across all nodes. This proves the count.

It follows that linearly many failures occur at bounded full
shore order. Otherwise take $m\ge j$, $b\le m/j$ and fewer
than $m/j$ failures of order at most $j$, and let $j$ tend to
infinity. This would give only $o(m)$ failures in total.
For a fixed order bound there are only finitely many decorated
types, including the incidence labels and failing choices.
One occurs a positive linear number of times. Its occurrences
have equal order, so by nesting or disjointness they must be
disjoint. This proves the theorem.

## A smaller purely combinatorial target

Any such failure also implies a finite counterexample to the
following stronger routing assertion on terminals.

> In a loopless multigraph mark at least two vertices, each
> of degree four, with every other degree at most three.
> If every cut separating marks has size at least four, then
> for two or four specified incidences at one mark and any
> pairing there, one closed trail through all marks uses
> precisely these incidences there with these turns.

Indeed this is the test before splitting the exterior mark,
and there is no requirement to visit the ordinary vertices.
A counterexample minimal first in order, then in edges,
would have at least five marks. The [split and deletion
argument](../ports/FOUR.md#reduction-to-two-graphs) works for
arbitrary mark counts. Any four-cut separating marks with at
least two vertices per side splits into smaller instances,
each retaining the degree and cut conditions. No two unmarked
vertices are adjacent, and each unmarked vertex has three
distinct marked neighbors. Replacing these stars by triples
leaves a **4-regular hypergraph of pairs and triples**. Every
bipartition with at least two marks per side has at least
five crossing hyperedges, by placing the centers on majority
sides. In particular $2p_{ij}+a_{ij}\le3$ for every two marks,
counting direct links and incident triples as in that proof.
Thus any proof for this reduced family would eliminate the
large primitive cubic survivors. A failing abstract hypergraph
alone would give no dyadic counterexample.
