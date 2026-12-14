# Connected parity joins from a cut inequality

We use finite hypergraphs $H$ with edge sizes two and three,
allowing repeated hyperedges. $G(H)$ keeps the ordinary edges and
realizes each triple by a separate new degree-three center joined
to its three members. For $U\subseteq V(H)$ let $d(U)$ count
hyperedges meeting both sides, once each. We seek a connected
subgraph of $G(H)$ containing all the original vertices, with
prescribed odd set among them. Centers used must have degree two.
A singleton with no edges is allowed in the one-vertex case.

For a partition $\mathcal P$ of the original vertices into $q$
nonempty parts, let $r(\mathcal P)$ be the maximum forest size
obtained as follows. From triples touching **three different**
parts, select at most one pair of those parts per triple. The
chosen pairs must form a forest on the parts, with no parallel
pair. In particular $r(\mathcal P)$ is at most $q-1$ and at
most the number of such triples.

**Lemma.** A connected subgraph as above exists for **every**
even-cardinality prescribed odd set if for every partition with
$q\ge2$ we have
$$
               \sum_{A\in\mathcal P}d(A)
                         \ge 4q-5+r(\mathcal P).                 \tag{1}
$$
A simpler sufficient test is that at least $2q-2$ hyperedges
cross every such partition. Indeed each crossing edge contributes
two to the sum and each triple on three parts one more.

This is a version of the counting argument of T. Kaiser and
P. Vrána, [*Hamilton cycles in 5-connected line graphs*,
Sections 2 and 8–10](https://arxiv.org/pdf/1009.3754) (European J.
Combin. **33** (2012), 924–947). We use the later proof of the
skeletal lemma, [Kaiser and Vrána, *Quasigraphs and skeletal
partitions*, Section 5, Corollary 7](https://arxiv.org/pdf/2001.00037),
[DOI](https://doi.org/10.1016/j.ejc.2022.103563). We spell out
the parity argument because we need four specified port uses as
well as two.

## Counting

As in Section 2 of the first paper, graph edges and hyperedges
are multisets. Keep multiplicities throughout projection, so
a pair of parallel edges forms a cycle of length two.

A quasigraph chooses a pair inside each of some of the hyperedges,
giving a graph on $V(H)$. Say it is anticonnected on $X$ when
each nontrivial partition of $X$ has an edge of $H$ meeting two
parts and whose chosen pair is absent or contained in one part.
The cited corollary supplies a quasigraph whose graph
is a forest, with a partition $\mathcal P$ such that

1. on each part the chosen graph is connected and the quasigraph
   is anticonnected,
2. after projecting the crossing edges onto the parts, those
   **not** represented by a crossing pair form an acyclic
   hypergraph. Projection keeps distinct copies and replaces
   a triple hitting just two parts by an ordinary edge.

Acyclic here forbids choosing pairs from distinct hyperedges to
make a cycle, including a parallel pair. Equivalently the graph
realizing the projected triples as fresh stars is a forest. A
cycle in that graph would supply precisely such pairs.

If $q=1$ we already have a connected anticonnected quasigraph.
Otherwise let $u_i$ and $v_i$ count projected size-$i$ edges
with and without a crossing pair, respectively. Then
$$
 u_2+u_3\le q-1,\qquad v_2+2v_3\le q-1 .
$$
The first follows by contracting connected parts of the chosen
forest and the second by counting the extra vertices and edges
in the other forest. If both are equalities, we again have
a connected anticonnected quasigraph. Indeed the chosen graph
is then connected. Any partition splitting a part has an
anticonnectivity witness there. For a coarsening use a crossing
edge of the second forest, which is connected at equality.
Its actual pair is absent or contained in one old part.

In all other cases
$$
 \sum_A d(A)=2(u_2+u_3+v_2+v_3)+u_3+v_3
          \le 4q-6+u_3-v_3\le4q-6+r(\mathcal P),
$$
contradicting (1).

## Realizing the specified odd set

Let $T$ be the resulting chosen tree, and let $B$ be the desired
even set. We can modify which pairs the tree uses while retaining
its hyperedge set. Write $J$ for the unused hyperedges. Our goal
is that on each component of $J$, the number of odd vertices of
the chosen tree has the same parity as the number in $B$.

Start with the partition into components of $J$, including
isolates. As long as there is more than one class, by
anticonnectivity there is a used triple with its chosen pair
in one class and its third vertex in another. Merge these
classes and record the triple. It cannot be used again. This
produces a binary tree of mergers.

Process the mergers in reverse. On the current class the
parities agree in total, initially by the handshaking lemma.
If its two children have the wrong parities, remove the
recorded pair $xy$ in one child from the current chosen tree.
Of $x,y$ join the one in the component **not containing** the
third vertex $z$ to $z$. The result is again a tree. One
endpoint in each child changes parity. No outside parity
changes. The recorded edge was still available since all
recorded triples are distinct. This finishes the parity
adjustment down to the components of $J$.

On each such component take a spanning tree of its realization
with stars. The remaining odd-set discrepancy is even there.
Choose the tree edges separating an odd number of discrepancies
from the rest. These edges have exactly the discrepancy as
odd set, as is seen by rooting the tree and summing parities
from its leaves. In particular every star center has degree
zero or two in this correction. Unite the corrections with the
chosen tree realized through its own stars, omitting unused
centers. Every correction edge has at least one old endpoint,
so connectivity holds. This proves the lemma.

## Two useful forms of the test

If every cut of $H$ has at least four edges, and at most five
triples in total occur on cuts of size four, (1) holds. In a
forest witnessing $r(\mathcal P)$ orient away from roots.
All but at most five edges have their heads in different parts
of boundary at least five. Hence
$r(\mathcal P)\le5+\sum_A(d(A)-4)$.

In particular if every cut has size at least five, then even
a loss of five in the **sum** of the boundary sizes of the
parts is affordable. More precisely if after some change we
can verify $\sum_A d(A)\ge5q-5$ for every nontrivial partition
of the new vertex set, (1) follows from $r\le q-1$.
