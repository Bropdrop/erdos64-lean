# Routing through arbitrarily many four- and five-edge pieces

Work in a finite simple cubic graph $Q$ that is 3-connected with
every three-edge cut trivial. A shore is a connected vertex set
with four or five outgoing edges, with at least four vertices on
each side and with distinct inner ends of the outgoing edges.
These inner ends are its ports. We use the stronger convention
of at least five vertices on each side for a five-edge shore.

Every such shore is 2-connected. Internal degrees are at least
two. An internal bridge would give two nonsingleton sides whose
outgoing edge counts in $Q$ sum to at most seven. Each requires
at least four, impossible. In a subcubic connected graph with
minimum degree two a cut vertex would give a bridge.

For four outgoing edges the port and connectivity requirements
are automatic by [the earlier cut argument](../../boundary048/four/README.md).
For five they are automatic if $Q$ is cyclically 5-edge-connected,
meaning every cut with a cycle on each side has at least five
edges. A disconnection would cost at least six outgoing edges.
Deleting a vertex sending two or more edges out would leave
at least four vertices with at most four outgoing edges, with
the opposite side also of order at least four. Both sides then
contain cycles since a forest on $m$ sites has at least $m+2$
outgoing edges.

## Unrestricted five-edge branching

**Theorem.** In cyclically 5-edge-connected $Q$, take a rooted tree
of five-edge shores, with children strictly inside the parent and
pairwise disjoint. Allow arbitrary depth, branching and uncovered
vertices. In the root shore

* every two specified ports can be joined by a simple path
  visiting every leaf shore,
* for every four specified ports at least two of the three
  pairings are realizable by two disjoint simple paths together
  visiting every leaf shore.

For one shore alone this follows from connectivity and Menger,
as detailed below. Otherwise contract just the leaves and the
exterior of the root to marks. Each cut separating marks costs
at least five since each side contains a whole contracted set
with a cycle. All unmarked vertices have degree three. Apply the
[five-edge terminal theorem](FIVE.md) at the exterior mark,
with the specified incidences and any outside matching.
In the resulting Euler circuit process one leaf mark at a time.
Cut the circuit there, use connectivity or Menger to join the
visits by disjoint simple paths preserving one circuit, then
continue. A reversal of a segment preserves every unordered
turn, in particular the prescribed turns at the exterior.
Each unmarked vertex is visited at most once. Opening the
circuit at the exterior gives the requested paths. For four
ports this excludes the outside matching as the inside pairing,
since identical pairings would give two circuits. Being able to
exclude any one pairing proves the assertion.

Consequently a positive density of such nested cuts forces
an actual dyadic cycle in a sufficiently large root by
[the counting argument](COUNT.md). The [more general result](DEFECT.md)
for disjoint pieces also handles many six- and seven-edge
pieces and allows four-edge cut exceptions. In particular,
pentagons have vanishing density in large dyadic-free
cyclically 5-edge-connected cubic graphs.

## Mixed four- and five-edge branching under a local condition

Take a rooted tree of shores with children strictly inside the
parent and pairwise disjoint. The following test is made
**independently at each nonleaf node**. There is no bound on the
number of children or depth.

Contract the children to marks and the exterior of the parent
to one mark $t$. Keep parallel edges and delete loops. First
consider the case when all remaining vertices are independent
and each has three distinct marked neighbors. Replace each by a
triple on its neighbors and keep the direct edges between marks.
This gives a hypergraph $H$. Marks have degrees four or five.
Every cut of $H$ has size at least four. Indeed place each
degree-three vertex on the side of a majority of its neighbors.
Each crossing triple then costs just one edge in $Q$, and both
sides of the cut contain a contracted set. For cyclically
5-edge-connected $Q$ and all shores of size five in the cut
sense, the same argument gives at least five, since each
contracted set contains a cycle.

Use **either** of these conditions at the node.

1. At least four direct edges cross every bipartition with at
   least two marks per side. Each triple can be assigned to one
   of its incident degree-five marks other than $t$, using each
   such mark at most once.
2. No triple belongs to a cut of size four and $t$ meets only
   direct edges.

Then in the root shore both of the following hold.

* For **any two prescribed ports** there is a simple path
  between them that visits every leaf shore.
* For **any four prescribed ports**, at least two of their
  three pairings can be realized by two disjoint simple paths
  which together visit every leaf shore.

The methods below give a more general partition test, allowing
other internal vertices and edges. These are sufficient conditions,
not consequences of primitivity. The conclusion also permits
nodes satisfying the [binary routing rule](../../boundary048/four/NESTED.md)
in place of either test when the parent and its one or two
children are all four-edge shores.

### Applying the tests

Choose two or four parent ports. They correspond to edges at $t$.
Remove $t$. For each selected direct edge retain an artificial
end attached to its other mark. Discard the unselected direct
edges at $t$. For a triple containing $t$ do the following.

* If its edge at $t$ was selected, continue from an artificial
  end through its center to **either** other mark and reserve
  the center solely for this path.
* Otherwise use the center as an available two-edge connection
  between the other two marks.

Let $H'$ on the children consist of all remaining resources.
The first case removes the triple entirely from $H'$, the
second replaces it by an ordinary edge. The required odd set on
the children consists of those receiving an odd number of
artificial ends, an even set in total.

Apply the [connected parity lemma](PARITY.md) to $H'$. Its
inequality (1) is in itself a sufficient test. We verify it
under each simpler condition. Consider any partition $\mathcal P$
of the children into $q\ge2$ parts and denote cut sizes in
$H,H'$ by $d,d'$.

Under condition 1 charge a part $A$ one unit for every triple
assigned to a member of $A$ with exactly one member in $A$.
Then $d(A)$ is at least four plus its charge. Indeed on a
singleton the assignment uses at most the excess over four.
On a larger part at least four direct edges already cross
since $t$ and another part are outside.

The total loss from $\sum_A d(A)$ to $\sum_A d'(A)$ is at
most $d(\{t\})$ plus the number of selected triples at $t$
whose two other members lie in different parts. A direct edge
costs one. An unselected triple costs at most one, and a
selected triple costs two only in the stated split case.
Every such extra unit has its own charge since the assignment
avoids $t$. In addition every triple meeting three parts of
$\mathcal P$ in $H'$ has its own charge. Thus
$$
       \sum_A d'(A)\ge4q-5+
        \#\{\text{triples meeting three parts in }H'\},
$$
as needed.

Under condition 2 orient a forest realizing $r(\mathcal P)$
for $H'$ away from its roots. Each edge comes from a triple
in $H$ crossing the cut of its head part. Hence that part
has boundary at least five in $H$. The heads are distinct.
Therefore $\sum_A d(A)\ge4q+r(\mathcal P)$. Only direct edges
at $t$ have been lost, at most five. This proves (1) again.

If there is just one child, the parity lemma uses its single
vertex with no edges. In every case restore the reserved
arms to the artificial ends. We now have a connected graph
spanning the children in which every child has degree two
or four, every intermediate center has degree two, and the
only leaves are the artificial ends. This uses the degree
bound five on each child.

### Expanding the trails

At a leaf of the hierarchy the assertion for two ports holds
by connectivity. For four ports, any division into two pairs
admits two disjoint paths from one pair to the other by Menger
and 2-connectivity. Thus at least two different pairings occur,
since no pairing crosses the division that it defines.

Inductively, each degree-two child can be traversed by one path
with the required visits. At a degree-four child at least two
pairings are available with the required visits. Make one such
choice at every child. Following the pairs gives trails between
artificial ends and possibly closed trails. Choose to minimize
the number of closed trails. Any closed trail would share a
child with another trail by connectivity. Switching at the
shared child to either other pairing joins the trails, and
at least one alternative is available. Thus no closed trail
remains.

With two artificial ends we are done. With four, the two open
trails share some child, again by connectivity. Switching there
to an available alternative joins one half of each trail to one
half of the other. This yields two open trails with a different
end pairing. For each outcome expand the chosen paths inside
the children and remove the artificial ends and their incident
edges. Port positions before contraction are distinct. The
chosen paths are disjoint within each child and different
children and centers are disjoint. This ensures simplicity
even when an open trail visited the same mark twice. All
leaf shores are visited. The induction is complete.

### Example with many triples on four-edge cuts

Use a primitive cubic direct graph on $2h$ marks, denoted
$a_i,b_i$ for $i$ modulo $h$, $h\ge3$. Add the $h$ triples
$\{a_i,b_i,b_{i+1}\}$ and use $t=a_0$. Every triple is on a
cut of size four at $a_i$. Condition 1 holds with assignment
to $b_i$. Half the marks have degree four. This example is
unbounded, for instance using the circular ladder with two
$h$-cycles and corresponding rungs, $h\ge4$. Its nontrivial
cuts have at least four edges. If both cycles are split each
costs two edges, if just one is split a cut of at most three
isolates one vertex, and separating the intact cycles costs
$h$ rungs. The example concerns the routing test on quotients.
It makes no claim of dyadic avoidance.

### More general resources

Instead of independent centers one may choose disjoint connected
sets of unused vertices, each with one link to each of two or
three distinct marks. Keep also any chosen direct edges.
Every required pair at such a set is routable by a simple path,
and any one outcome uses at most one pair there. Extra vertices
and edges can be ignored. For the prescribed tests keep every
parent port, one edge per incidence at $t$. The proof works
provided (1) holds for the resulting $H'$ for every required
selection. For condition 1 it suffices that the resulting marks
have degrees four or five, with the stated direct cuts and
assignments. Condition 2 additionally needs the four-edge
lower bound on cuts of the retained $H$. These cut hypotheses
must be verified after any discards.

## When the port prescription is unnecessary

For the [dyadic consequence](COUNT.md), one can instead test
**all leaves together**, ignoring all intermediate nodes.
Contract every leaf and the exterior of the root, with no
other contractions. Use independent centers as above and
suppose at most five triples in the whole hypergraph belong
to cuts of size four. There is no restriction on which
centers touch $t$. In particular the test covers arbitrary
hierarchies of five-edge shores in cyclically 5-edge-connected
cubic graphs whenever the uncovered vertices in the root are
independent. In that setting a center seeing the same mark twice
is impossible. Adding it to the contracted set of that mark
would give at most four outgoing edges while the other side
still contains a whole other mark. Both sides contain cycles.

Indeed the [parity lemma](PARITY.md) now applies to $H$ itself,
with empty odd set. Take a nontrivial family, so there are at
least two marks. We obtain a connected even subgraph through
all marks with degree two or four at each. At every leaf use
the two available pairings as above, allowing every pairing
at the exterior mark. Minimize the number of closed trails.
Two different trails meeting at a mark could be joined by a
switch, leaving just one closed trail by connectivity. Delete
the exterior mark and expand the leaf paths. At most two
disjoint simple paths remain in the root, together visiting
every leaf. As above one can use disjoint connected resources
instead, provided the retained hypergraph satisfies the
parity test and all marks have degree at most five.

For arbitrary uncovered edges one may instead apply the
[robust version](DEFECT.md), accounting for every auxiliary
use before applying the path bound.
