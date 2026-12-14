# A bounded failing quotient must recur linearly often

We use the [setting and assignments](README.md) and the
[sparse-set theorem](EXPOSURE.md). The following test is on
small multigraphs with a distinguished exterior vertex.
Its failure is decidable by checking edge subsets and
connectivity. It makes no reference to dyadic lengths or to
the orders of pieces contracted to form the multigraph.

## The hierarchy and the test

Start with $U$ as a formal root. Choose all inner ends of
edges leaving $U$, adding arbitrary sites to make at least
four if necessary. Take as children all inclusion-maximal
four-edge shores in $U$ avoiding the chosen sites. At each
shore $A$ in turn take all inclusion-maximal four-edge shores
in $A$ avoiding its own four inner boundary sites. They are
pairwise disjoint by the [same union argument](EXPOSURE.md#why-the-maximal-shores-fit-together).
No bound on branching or depth is assumed. At a node $A$
write $h(A)$ for the number of its children plus the number
of residual sites, those in $A$ outside its children. Each
node has at least four residual sites.

For each node $A$ other than the formal root, contract the
exterior of $A$ in $Q$ to $t$ and its children to marks,
discarding loops. This quotient has order $h(A)+1$. The
exterior and marks have degree four, and residual sites
have degree three. All four edges at $t$ join it to distinct
residual sites. Cuts separating any two vertices among
$t$ and the marks have at least four edges by lifting.
In addition, any side of a four-edge cut that contains a
mark, misses $t$ and avoids the four neighbors of $t$ must
be a **single mark**. Its preimage would otherwise be a
larger eligible shore in the definition of the children.

Choose two or four incidences at $t$ and any perfect matching
of those incidences. Remove $t$. For each matched pair add an
outside edge joining the corresponding neighbors of $t$.

> The test passes if for **every** such prescription there
> is a connected even subgraph through all marks containing
> every added outside edge.

Equivalently there is a single closed trail using these
outside edges and visiting all marks. This test always
passes for at most two children by the
[binary routing theorem](../../boundary048/four/NESTED.md)
applied to just this node and its immediate children.
With four incidences use an inside pairing different from the
outside one. Closing by the outside edges and projecting to
the quotient gives the required trail in both cases.

**Theorem.** There are absolute $K,N<\infty$ and $\eta,c>0$
such that if $m=|U|\ge N$, the boundary satisfies $b\le\eta m$
and the expansion on $U$ is dyadic-free, then at least $cm$
nodes have $h(A)\le K$ and **fail** this test. In particular
one failing rooted quotient occurs at least $c'm$ times for
some absolute $c'>0$, since there are only finitely many
marked types up to this size. These are occurrences in the
hierarchy. The shores giving them may be nested. See also the
[stronger disjoint version](FAILURE.md) for actual shores,
using the [three-child proof](../ports/FOUR.md).

## Sparse nodes have few incident children in total

Work along any sequence with $m\to\infty$, $b=o(m)$ and
dyadic-free expansions. We have
$$
                      \sum_A (h(A)-1)=m-1 .
$$
Indeed the residual sets partition $U$ and the child counts
sum to the number of nodes minus one.

For any selection $\mathcal S$ of $o(m)$ nodes,
$$
                     \sum_{A\in\mathcal S} h(A)=o(m).
$$
Include the formal root in the selection. Put in $X$ the
sites chosen at the root and all four inner boundary sites
of each selected shore. This uses $o(m)$ sites. By the
[sparse-set theorem](EXPOSURE.md) contracting the maximal
shores in $U-X$ gives a quotient $J$ of order $o(m)$.

For a selected node $A$ the partition into its children
and individual residual sites is respected by $J$. Indeed
a contracted shore meeting $A$ cannot leave it, by connectivity
and avoidance of the inner boundary sites. At the formal
root containment is automatic. It therefore lies wholly
in one child by maximality. Starting with $U$ as one part,
process the selected nodes in order from ancestors to
descendants. Each lies in a single current part. Refine it
there into its $h(A)$ parts, retaining any remainder of the
old part separately. Each operation increases the count by
at least $h(A)-1$ and the partition is still refined by
the preimages of the vertices of $J$. This proves the bound.

In particular the number of nodes is $\Omega(m)$, by the
sum identity. For every cutoff $k$ tending to infinity the
nodes with $h(A)>k$ contribute $o(m)$ in total, since their
number is $o(m)$ by the identity.

## Chopping at failing nodes

Suppose only $o(m)$ nodes fail the test. Remove them and
the formal root from the hierarchy. There are $o(m)$ remaining
tree components because the removed nodes together have
$o(m)$ children. All but $o(m)$ nodes remain.

In each component start with any two prescribed incidences
at its top node and apply its test. Take one Euler circuit.
At each child belonging to this component, cut the current
circuit at the child mark. Its visits specify two or four
incidences and a pairing by the outside segments. Apply the
child test with that matching. Replacing its temporary outside
edges by those actual segments gives one circuit. The same
argument works successively, since reversals keep earlier
unordered transitions. The crossing edge at an incidence
is kept just once. In particular an edge directly between
child marks is a single link during replacements at both
ends. Leave any child outside the component contracted.

After these replacements only the component's top outside
edge and the marks of the omitted children are artificial.
All residual sites encountered have degree two on the circuit
and occur just once. In particular **at least two distinct
residual sites of every processed node occur**, since its
used outlets have distinct inner ends, all outside its children.
These sites are disjoint across all nodes.

Delete the top outside edge and every occurrence of an omitted
child mark, keeping all surviving sites even as isolated vertices.
This produces at most one path plus two more per omitted child
in that component, since such a mark has at most two visits.
A link between two omitted marks can disappear entirely.
Every retained site, including each inner end counted above,
still belongs to one of the paths. The paths are simple
and disjoint in $Q[U]$, including across components since
they use only residual sites of their own nodes. Each omitted
child is counted at most once across the components.

We have obtained $o(m)$ disjoint paths covering $\Omega(m)$
sites, contrary to the [carrier path bound](../../boundary048/local/CORES.md#a-uniform-bound-on-passage-coverage).
Finally if uniform constants failed, choose a sequence with
$m\ge j$, $b\le m/j$ and fewer than $m/j$ failures of
$h(A)\le j$. Larger nodes number $o(m)$ too, giving exactly
the contradiction above. This proves the theorem.
