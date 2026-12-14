# Four triples with no direct cut bound

Work in the [reduced family](../../boundary049/packing/FAILURE.md#a-smaller-purely-combinatorial-target).
Every mark has degree four in a hypergraph $H$ of ordinary edges
and triples. Each cut with at least two marks on each side has
at least five crossing hyperedges. Each edge has distinct members,
allowing repeated copies. A triple is realized as a star through
its own fresh center.

**Theorem.** With at most four triples, the prescribed terminal
assertion holds for any number of marks. At any mark $t$, choose
any two or four incidences and match them. One closed trail
through all marks uses exactly these incidences at $t$ with
the specified turns.

The [small cases](../../boundary049/ports/FOUR.md) allow us to
assume at least five marks. In particular $t$ has no repeated
direct neighbor, since two parallel ordinary edges would leave
at most four hyperedges across the cut of their two ends.

## Assigning a resource to either tree

Here is a stronger version of [the two-tree criterion](README.md#two-different-spanning-requirements).
On a vertex set $V$ take disjoint lists of resources as follows.

* Each red resource is a pair or a triple. It can supply any
  one pair of its members or be omitted.
* Each blue resource is a pair or a triple reserved for
  correcting parity.
* Each mandatory resource offers a nonempty list of ordinary
  links, possibly including loops. Exactly one offered link
  must be used.

Given a partition $\mathcal P$ of $V$ into $q$ parts, let $e_R$
count crossing red resources and $c_B$ count components on the
parts joined by blue resources, each blue resource joining
all parts it meets. Write $r_F$ for the largest size of a
forest on these parts obtained by selecting at most one link
per mandatory resource. We may choose the links differently
when testing different partitions.

**Criterion.** A connected even subgraph spanning $V$ can be
built with the indicated uses if
$$
                         e_R+r_F\ge q+c_B-2                    \tag{1}
$$
for every partition. Each triple used contributes one pair
through its center.

To prove this let $n=|V|$ and let $c$ be the number of blue
components on $V$, including isolates. Seek a spanning tree
on $V$ and one on the blue components, using distinct resources.
Each red resource can supply one oriented incidence column
of a pair in either tree, with endpoints projected in the
second. Each mandatory resource offers columns for its links
only in the first. Use the direct sum of the two coordinate
spaces, and zero columns for loops. We want $L=n+c-2$
independent representatives from distinct resources. Since
ordinary incidence columns are independent exactly on forests,
this is the required pair of trees.

If $m$ is the number of red and mandatory resources together,
then $m\ge L$ by (1) on singletons. For every subfamily $S$
it suffices that the dimension of its combined offers plus
$m-|S|$ be at least $L$. Indeed give each resource also
the same $m-L$ new coordinate unit vectors in a separate
summand. Now every subfamily spans at least its cardinality.
Apply the [linear independent representatives argument](../../boundary049/hyper/FIVE.md#resolving-equality)
and discard the representatives in this extra summand.

For $S$ use as parts the components joined by its red resources.
In the second space its columns have rank $c-c_B$. In the
first space the red columns have rank $n-q$. The mandatory
resources in $S$ provide at least $r_F-f$ additional rank,
where $f$ counts the mandatory resources outside $S$. Indeed
from a forest witnessing $r_F$ discard the links from those
$f$ resources. Also $m-|S|\ge e_R+f$ since every crossing
red resource lies outside $S$. The required bound follows
from (1).

To the first tree add one choice for each unused mandatory
resource. The second tree and all blue resources, using the
stars of blue triples, are connected together on $V$. Correct
the current odd set using a spanning tree of this second graph
as in the [parity construction](README.md#two-different-spanning-requirements).
Every used blue center has degree two. All other used triples
represent one pair by construction. This proves the criterion.

## Translating the root choice

Set $V=V(H)\setminus\{t\}$. Discard unselected direct edges at
$t$. Shorten an unselected triple at $t$ to the pair of its
remaining members. Each selected incidence offers the endpoint
of its direct edge or either of the other two members of its
triple. For each matched pair of incidences use one mandatory
resource offering **all** links between the two endpoint sets.
Every such link represents a prescribed passage through $t$,
using each required center only in this passage.

Of the triples not at $t$ reserve one as blue if there is any,
and color all remaining resources apart from the mandatory ones
red, including shortened pairs. We specify the blue choice
below. All chosen links and represented pairs lift together to
a closed trail by taking an Euler circuit and substituting
their original paths, including the turns through $t$.

## The only potentially bad partition

Consider any $\mathcal P$ with $q\ge2$. Let

* $b$ be the number of nonsingleton parts,
* $g=\sum_{A\in\mathcal P}(d_H(A)-4)$, so $g\ge b$,
* $h$ be the number of triples away from $t$ meeting three parts,
* $s,u$ be the numbers of selected and unselected triples at
  $t$ whose two other members are in different parts,
* $z$ be one if a blue triple meets three parts and zero otherwise.

Let $e_B$ count crossing blue resources. The sum of boundaries
of the parts in $H$ counts a crossing triple away from $t$
once per part it meets. Each of the four incidences at $t$
contributes one to the sum plus one if it is a split triple.
An unselected split triple becomes a red pair. Therefore
$$
           2(e_R+e_B)+h=4q+g-4-s+u .
$$
Since $q-c_B=e_B+z$, criterion (1) becomes
$$
                     h+s-u\le g+2r_F+2z.                     \tag{2}
$$
Both sides have the same parity. In particular an excess of
at most one on the left suffices. The one-part case of (1)
is automatic.

Suppose first there is a blue triple. If $r_F\ge1$ and $z=1$,
the right side is at least four. If $r_F\ge1$ and $z=0$,
the blue triple is absent from the left side, so the left
side is at most three, enough by parity.

If $r_F=0$, each mandatory resource has all its endpoints
in one part, giving $s=0$. Moreover $b\ge1$ since even a
pair of direct incidences has distinct endpoints. For $z=1$
the right side is at least three, enough. For $z=0$ the only
possible failure is
$$
                    h=3,\quad u=0,\quad g=b=1.              \tag{3}
$$
In particular all four triples are away from $t$.

If there is no blue triple, $h=0$. For $s\le3$ we are done,
since $s>0$ implies $r_F\ge1$. For $s=4$ both mandatory
resources can cross. If $b\ge1$ or $r_F=2$, (2) again holds
by parity. Otherwise all parts are singletons and the two
resources must each offer only the same one nonloop pair,
apart from possible loops, or a forest of size two exists.
Then all four triples have the same two other members.
This violates the five-edge cut lower bound on their pair.

## Choosing the reserved triple

It remains to handle exactly four triples, all away from $t$.
For (3) let $A$ be the unique nonsingleton part. It has cut
size five and contains all selected neighbors of $t$. Indeed
each matched pair must project within a part and all four
direct neighbors are distinct. Also $q\ge3$ because $h=3$.
Thus
$$
                     5\le d_H(A\cup\{t\})
                      =5+4-2|N(t)\cap A| .
$$
Consequently only two incidences were selected and $A$
contains precisely their two endpoints among the neighbors.
The blue triple has at least two members in $A$ and each of
the other three triples has at most one.

At most one triple can give rise to such a failure. Otherwise
take $A,A'$ for two different choices. Their intersection
contains the two selected neighbors and their union excludes
the other two as well as $t$. Both cuts have size at least
five. Submodularity of hyperedge cut size, obtained by
counting one edge at a time, forces both sizes to be five.
But no triple has more than one member in the intersection.
Its boundary is therefore even, since summing degrees four
there and subtracting twice the number of internal direct
edges gives the boundary. This contradiction allows us to
choose a blue triple avoiding every failure. It proves (2)
simultaneously on all partitions and finishes the theorem.
