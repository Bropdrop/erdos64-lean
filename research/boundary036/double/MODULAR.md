# A connection of length two when totals agree modulo four

Use the [four-terminal setting](README.md). In particular no
4-cycle or 8-cycle is allowed in the original graph $G$, and
adding the terminal clique makes it 3-connected. A connection
is a simple path from one rail of a linkage to the other with
its interior off the rails.

**Theorem.** If $G$ has at least four nonterminals and all
linkage totals agree modulo four, some linkage has a connection
of length **exactly two**.

Write $a$ for the least linkage total, $g$ for the gcd of all
differences. The theorem provides caps of lengths $l,r$ with
$l+r-a\equiv 4\pmod g$, by joining the two prefixes or the two
suffixes of that linkage via this connection. The caps are
used in different copies of the piece, as in the
[chain argument](../path/README.md). This works in its residue
test for every $g$ divisible by four but not by eight. In fact
for $g=4h$ with $h$ odd, arbitrarily large powers of two are
congruent to four modulo $g$.

## Freezing one rail

Suppose no linkage has a connection of length two. Fix a
linkage $P,Q$. In $G-V(Q)$ take $F$ to be the union of all
simple paths between the ends of $P$. All other components of
$G-V(Q)$ after deleting $F$ have at most one attachment in $F$.
Also $F$ contains every edge induced by its vertices. To see
both facts, for $|V(F)|\ge3$ complete $F$ by the edge between
its two terminals. This gives a 2-connected graph since after
any deletion every remaining vertex on a terminal path can
still reach at least one surviving terminal. Adding an ear
preserves 2-connectivity, and in a 2-connected graph any two
edges lie on a common simple cycle. Thus a missing edge or ear
would give a path in the union by taking the cycle with the
terminal edge. The two-vertex case is immediate.

Suppose $F$ contains a nontrivial 2-connected block $B$ of
order at least three. Since $F$ is a union of simple terminal
paths its blocks form a chain, each traversed between fixed
poles. Indeed a block off the route between the terminal nodes
in the block-cut tree would require repeating an articulation.
Inside $B$ we may choose any simple path between its poles
and extend by fixed paths in the other blocks. All such paths
therefore agree in length modulo four.

Take a bipolar order from one pole to the other, with every
edge directed forward. A cover is a directed edge having
no alternative directed path between its ends. No cover
can go from a split (outdegree at least two) to a merge
(indegree at least two), allowing the poles. Otherwise the
[four-path identity](../../boundary032/terminal.md) for
that edge gives two as a signed sum of differences of path
lengths, impossible. Explicitly a directed prefix arriving
at the merge by a different edge and a directed suffix
leaving the split by a different edge are disjoint, since
a meeting supplies the alternative. Join them by the
reversed cover. This path and a directed terminal path via
the cover, minus the two directed paths formed by exchanging
their prefixes or suffixes at the cover ends, count just
the cover twice.

Choose a directed path of covers between the poles, available
by refining any step that is not a cover. Before the first
merge on this path, take the last split. They exist since
the source is a split and the sink a merge in $B$. At
least one internal vertex lies between them, and each such
vertex has degree two. Write $v$ for the split and $w$ for
its immediate successor there. Since $w$ is internal to the
block it also has degree two in $F$. Taking another outgoing
edge at $v$ and continuing forward gives a new path through
$v$ avoiding $w$, since $w$ has unique predecessor $v$.
Extend to a replacement $P'$ in $F$.

The vertex $w$ has a further neighbor $z$ in $G$ since it is
not a terminal. If $z$ lies on $Q$, then $v,w,z$ is already
a forbidden connection. Otherwise $z$ is in a component of
$G-V(Q)-V(F)$ attached only at $w$ in $F$. After deleting
$w$ from the terminal-clique completion the graph remains
2-connected. Take a two-fan from $z$ to distinct vertices
of $Q$, stopping each arm at its first visit. Both arms
stay in that component until meeting $Q$, as the attachment
is gone and all four terminals belong to $F$ or $Q$.
In particular no added edge occurs. Replace the interval
of $Q$ between these contacts by the two arms. This gives
a new rail disjoint from $P'$ and $v,w,z$ is again a
connection of length two.

Thus $F$ is just a path, for either choice of frozen rail.
There are no chords. Every component outside both rails
has at least three distinct contacts by 3-connectivity after
completion. Two contacts on one rail give an alternative
path with the other rail frozen, also impossible. So the
two rails span $G$, with only direct rungs as additional
edges.

## Inversions of rungs

Index the two rails from left to right. Place the rungs
$(i,j)$ in two lists, first lexicographically by $(i,j)$
and second by $(j,i)$. Join two rungs in an auxiliary
graph if they are inverted between these lists. An inversion
has strict inequalities $i<u$, $j>v$ for the two rungs
$(i,j),(u,v)$. Exchanging tails gives another linkage,
so that
$$
          (u-v)-(i-j)=(u-i)+(j-v)\equiv2\pmod4.
$$
In a connected component of the auxiliary graph there are
at most two colors according to the value $i-j$ modulo
four. Rungs of each color have the same relative order in
both lists.

Every connected component is consecutive in both lists.
Indeed a rung between an inverted pair in either list must
be inverted with at least one member. Apply this along a
connecting path. Also, consecutive rungs in the first list
advance by at most one in $i$, since every interior rail
vertex needs a rung by degree. Dually consecutive rungs in
the second list advance by at most one in $j$.

Fix one component. Suppose two rungs of the same color
are consecutive in the first list there. Their advance
in $i$ is zero or one. In the second list they occur in
the same order. Their advance in $j$ is congruent to that
in $i$ modulo four, and is at least four. Indeed when
$i$ is unchanged the advance in $j$ is positive. When
$i$ advances by one, simultaneous unit advance gives a
4-cycle. Hence at least three rungs intervene in the
second list, all of the opposite color. They supply at
least two consecutive same-color pairs in that list.
These contributions do not overlap for different original
pairs of the same color, by preservation of their order.
Contributions for different original colors use different
colors as well.

Writing $A,B$ for the counts of consecutive same-color
pairs in the respective lists on this component, we have
$B\ge2A$ and by symmetry $A\ge2B$. They both vanish.
Thus colors alternate in both lists. Since the orders
within colors agree, the second list is identical to
the first or obtained by interchanging each successive
disjoint pair (when the size is even and the first colors
differ). Any such interchange would invert rungs consecutive
in both lists, giving unit gaps in both coordinates and
a 4-cycle. Hence there are no inversions.

Finally the rungs are nondecreasing in both coordinates.
As in the [rigidity count](README.md#counting-the-remaining-edges),
three successive rungs are impossible, and two rungs would
have to share a vertex. This can supply degree three to at
most three nonterminals, a contradiction.
