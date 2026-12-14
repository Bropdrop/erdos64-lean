# Exact tests for visiting a piece up to three times

Suppose a simple cycle is being built from a trail through
contracted regions, allowing repeated visits. On deleting one
contracted region's visits, the outside segments give a **perfect
matching** on its used incidences. Inside, we may choose any
pairing realized by disjoint simple paths, provided the two
matchings together constitute one circuit. The order of the
outside segments can change. If a segment reverses, its unordered
transitions stay the same.

Here we give necessary and sufficient local tests with **two,
four or six** used incidences. The piece need not have bounded
order, bounded height in a decomposition, or any prescribed
number of unused incidences. See the [primitive specialization
and global application](ASSEMBLY.md) for the consequences in
packet 048's setting.

## Definitions and results

Take any finite connected simple graph $F$ and attach a new
leaf for each used incidence to its inside endpoint. Require
only that the augmented graph $L$ is subcubic. Distinct leaves
can be attached to the same vertex. Let $T$ be the set of new
leaves, $|T|\in\{2,4,6\}$. Take any perfect matching $M$ on
$T$. A solution consists of vertex-disjoint simple paths
of $L$ pairing $T$, with the resulting pairing and $M$ together
forming **one** cycle, allowing a doubled edge on two points.
After dropping the leaf edges a singleton in $F$ can be a
passage. This does not allow an actual vertex to be visited
twice in distinct passages.

A bridge splits the terminals according to the components
after deleting it. Delete at once every bridge giving an
**even** split, including zero on one side. Ignore all
resulting components with no terminal.

* Two incidences always admit a solution.
* If there is more than one remaining component, failure
  occurs exactly when a component with two terminals has
  them matched to each other by $M$.
* If all four terminals stay together there is a solution.
* If all six stay together and a bridge splits them $3+3$,
  there is a solution. Otherwise trim to the central block
  as below. Failure occurs exactly in the following case in
  that block, using the six projected terminals and matching.

> There are disjoint connected nonempty parts $A,B,S_1,\ldots,S_h$
> partitioning the block, $1\le h\le3$. Each $S_i$ has **one**
> edge to $A$ and **one** to $B$. There are no other interpart
> edges. Each $S_i$ holds exactly two terminals, paired by the
> outside matching. All remaining matched pairs cross between
> $A$ and $B$.

In particular when the piece is bridgeless the six-incidence
test is directly on $F$, with the terminals at the six inside
endpoints. The [classification proof](CENTRAL.md) uses a
[self-contained three-edge lemma](THREE.md).

## Reducing the bridges

Two incidences can be joined by connectivity. In any routing
the parity of the number of paths crossing a cut of size one
is fixed by the number of terminals on a side. In particular
a bridge with an even split is unused. All remaining components
contain even numbers of terminals. Indeed successive deletions
of the even bridges do not change either side's parity for
any remaining bridge. Every edge on a cycle remains on that
cycle, so no additional bridges arise.

Suppose four terminals remain in one component and all
bridges in it split them oddly. Each such bridge gives a
$1+3$ split. By the trimming procedure below the projected
terminals are distinct in a 2-connected block. Use two
vertex-disjoint paths from the endpoints of the first outside
pair to those of the second. These exist by Menger's theorem
and give the required circuit on restoring the terminal branches.
In particular at least two of the three inside pairings can
be realized, since any one can be forbidden by taking it for
the outside pairing.

If more than one component remains, a two-terminal component
must pair its terminals together inside. If they are matched
outside too, their common pair forms its own circuit and
prevents a solution. Conversely, suppose none is matched
internally by $M$. For splits $2+2$ and $2+2+2$, join each
component's two terminals by a path. The two matchings have
no common pair. Every alternating circuit thus uses at least
four terminals, so there can be only one. For a $2+4$ split,
join the two on the small side and replace their two outside
edges and this path by a single new outside pair on their
mates. Use the four-terminal result on the other side with
this induced matching, then undo the replacement.

In the remaining six-terminal problem all bridges give odd
splits. If a bridge gives $3+3$, cut it and attach a new leaf
at each end in its place. Both pieces now have four terminals,
with no $2+2$ split. Indeed any such split would cut off
two of the original terminals away from the new leaf, giving
an even bridge before the operation. If just one pair of $M$
crosses the bridge cut, match the new leaf on each side to
that side's crossing terminal and use the four-terminal result
on both sides with the induced matchings. Each local circuit
opens at the new pair to a single path from the new leaf to
the crossing terminal. The bridge and crossing outside pair
now join these paths into one circuit. If all three pairs
cross, choose any realizing pairing on one side. With the
three outside links and the bridge it gives a perfect matching
on the four ends at the opposite side. Use the four-terminal
result there and undo the replacements. The only remaining
case has all splits $1+5$.

## Trimming the one-terminal sides

In the connected component under consideration there are four
or six terminals and every bridge cuts off a single terminal
on one side. Contract the components obtained by deleting all
bridges to get a tree. Orient each bridge toward the side
with more terminals. There is a unique sink, since every node
has at most one outgoing edge and the sum of outdegrees is the
number of nodes minus one. All terminals are leaves of the
original graph and are outside the sink. The branches at it
contain one terminal each. The sink component is nontrivial,
since a singleton cannot receive four edges in a subcubic
graph. It is connected and bridgeless, hence 2-connected.
Each incoming bridge uses a distinct vertex of internal
degree two, since the block has minimum degree two and the
graph is subcubic. These are the projected terminals. Every
linkage must use each such bridge. Conversely simple paths
in the separate branches restore the original terminals in
any projected linkage without changing its matching.
For six projected terminals the [central theorem](CENTRAL.md)
now applies.
