# Two total lengths different modulo eight

In the [four-terminal setting](README.md), assume there are at
least four nonterminal vertices. We prove that two linkages have
total lengths **different modulo eight**. More precisely they
cannot all agree modulo $m$ for $m=5$ or any $m\ge7$. Thus the
gcd of all differences is one of $1,2,3,4,6$. This is a written proof.
The order of the contacts on the second path is essential.

Suppose all totals are congruent modulo such an $m$. Congruences
below are modulo $m$ throughout. Fix a linkage with paths $P,Q$
oriented left to right. We may distinguish either path as $Q$.
Let $F$ be the union of all paths that can replace $P$ keeping
its endpoints while $Q$ is fixed. Recall the
[frozen rail argument](MODULAR.md#freezing-one-rail). The graph
$F$ is induced, its blocks are in series, and every component
of $G-V(Q)-V(F)$ has at most one attachment in $F$.

Among **all** such choices maximize $|V(F)|$. Suppose $F$
has a 2-connected block $B$ of order at least three, and
orient it by a bipolar order between its two poles. Any simple
path across the block extends by fixed paths in the other
blocks. Call a vertex with at least two outgoing edges a split,
and a vertex with at least two incoming edges a merge.

## Selecting three vertices

Among directed paths of positive length from a split $u$ to a merge $v$ choose one
minimizing the difference of endpoint ranks in the bipolar
order, with ranks given by positions in the order. Such paths
exist since the first and last vertices qualify. **Every**
directed $u$–$v$ path has all internal vertices of indegree
and outdegree one, by minimality. Thus the paths form parallel
branches, with disjoint interiors of degree two in $F$. Their
lengths are congruent by using fixed directed extensions before
$u$ and after $v$.

If there is only one branch of length $t$, then $2t\equiv0$.
Indeed choose a directed prefix entering $v$ by another edge
and a directed suffix leaving $u$ by another edge. Neither uses
the interior of the branch and they are disjoint, since an
intersection would give another branch. The prefix, reversed
branch and suffix give one traversal. Add the traversal through
the forward branch, and subtract the two paths obtained by
joining the prefixes and suffixes at $u$ and at $v$. The signed
sum is $2t$. Each traversal has the same residue, proving the
claim. Hence $t\ge4$, since $m$ cannot divide $2,4$ or $6$.

If any branch has length at least four, select its first three
internal vertices. Otherwise there are multiple branches of
equal length at most three. Length one is impossible by
simplicity and length two gives a square. On two branches of
length three select the first two internal vertices on one
and the first on the other. For each of the three selected
vertices $w$ write $i(w)$ for its position from $u$ on its
branch. In particular two selected vertices with equal position
are both adjacent to $u$.

Fix the ends of $P$, the graph $F$, this order and these three
vertices. Among the choices of $Q$ preserving them maximize
the number of selected vertices touching $Q$ by an edge.

## The order identity

A selected vertex $w$ has a connection to $Q$ with interior
off $F$ and $Q$. Indeed $w$ has only two neighbors in $F$
and degree at least three in $G$. A neighbor outside both
paths and $F$ belongs to a component attached only at $w$ in
$F$. Such a component has at least two distinct contacts on
$Q$ by 3-connectivity after adding the terminal clique. One
may choose **any** such contact. Connections from different
selected vertices are internally disjoint since their attached
components are distinct.

For two selected vertices choose connections of lengths $p,p'$
ending at indices $q<q'$ of $Q$. Write $i,i'$ for the corresponding
branch positions, in that order. Then
$$
                  (q'-i')-(q-i)\equiv p+p'.                 \tag{1}
$$

* For different branches use the prefix up to $u$, follow the
  second branch to position $i'$, take its connection and
  continue on the suffix of $Q$. Take the prefix of $Q$, the
  other connection backwards and the suffix of the first
  branch from $i$ through $v$ to the end. The paths are disjoint.
  Relative to using the whole first branch and all of $Q$, the
  change is $i'-i+p+p'-(q'-q)$.
* The same switch works on one branch if $i'<i$, as the two
  used portions are disjoint.
* On one branch if $i'>i$, take a directed traversal of $B$
  passing through $u$ but leaving by another edge. This avoids
  the branch interior since the internal predecessors are
  forced. With this traversal fixed replace $Q[q,q']$ by
  the two connections and the forward branch segment of
  length $i'-i$. Again the change is the same.

All constructions use actual edges and give two disjoint
simple paths. This proves (1).

In particular three distinct ordered contacts with the middle
connection a single edge are impossible. Adding (1) for the
two adjacent pairs and subtracting it for the outer pair gives
$2\equiv0$. Also if two selected vertices have direct edges to
the **same** contact and the third has any connection to a
different contact, (1) forces the two positions to be congruent,
hence equal. They are then both adjacent to $u$, giving a square.

## Making the contacts direct

Suppose a selected $w$ has no edge to $Q$. In one of its
attached components take a neighbor $z$ of $w$. There is a
rerouting of $Q$ through $z$ within this component between
two indices $q<r$. Indeed delete $w$ from the terminal-clique
completion and use a two-fan from $z$ to $Q$, as in the
[frozen rail proof](MODULAR.md#freezing-one-rail). Before first
contact with $Q$ the arms cannot use added edges or leave the
component. The new rail avoids all of $F$, so the new union
of available paths contains $F$. By maximality it is exactly
$F$ (both unions are induced). The selected vertices and the
order may therefore be kept.

The rerouting gains a direct contact for $w$. By the second
maximality it loses one at another selected vertex $w'$.
That vertex had a direct edge to an index $s$ strictly between
$q$ and $r$ on the **old** rail. The remaining selected vertex
$w''$ cannot have any connection to an index other than $s$.
Otherwise choose the endpoint $q$ or $r$ on the opposite side
of $s$ from that index. Connect $w$ to that endpoint via $z$
and the appropriate fan arm. On the old rail this gives
three ordered contacts with a direct middle one, just excluded.

Thus $w''$ must have a direct edge to $s$, since an attached
component would offer two distinct contacts. Now $w',w''$
have the same direct contact, and $w$ can use $q$, also
excluded. So all three vertices touch $Q$ directly.

Choose one direct contact each. Three distinct contacts or
exactly two are impossible by (1) and its consequences. If
there is just one, on a single branch the first and third
vertices give a square with the second vertex and the contact.
In the two-branch case use the two first vertices and $u$.
This contradiction excludes $B$.

## Finishing

The maximizing $F$ is just a path. To infer uniqueness for
**every** frozen rail we must account for paths of different
orders. Suppose some other choice has a nontrivial block in
its union. Repeat the maximization restricted to choices
whose union has a nontrivial block. Every rerouting used
above preserves that condition, since the new union contains
the old one. The same contradiction follows. Thus each frozen
rail admits just one opposite path with the given endpoints.

Now there are no chords on either rail. A component off both
rails would have at least three contacts, two on one rail,
contradicting uniqueness on freezing the other. The linkage
spans the graph, with only edges between the rails remaining.
The
[inversion count](MODULAR.md#inversions-of-rungs) applies with
the following adjustments for $m$. Orient inversions forward in
the first list. Along each arrow the defect $i-j$ increases by
two modulo $m$. Two successive arrows would imply an arrow
between their ends by transitivity of inversions, forcing
$4\equiv2$. Thus every nontrivial connected component consists
of sources and sinks. Propagating the congruence through that
component gives a single defect for the sources and another for
the sinks. These are the two colors in the count. Consecutive
same-color rungs in one list must advance by at least $m$ in the
opposite coordinate, since advances $(0,0)$ and $(1,1)$ remain
excluded. So the same counting argument leaves at most three
nonterminals, a contradiction. This proves the theorem.
