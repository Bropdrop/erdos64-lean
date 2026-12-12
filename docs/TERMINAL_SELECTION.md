# An exact terminal formulation with a matching test

This is a written reduction of Erdős 64. It uses the one-exception
argument of [Ducoffe and Dumitru, Theorem 4.2](https://arxiv.org/abs/2609.28594),
as in [packet 006](../research/boundary006/rooted/README.md).
It keeps the irregular branch. The [prescribed-edge problem](../research/boundary007/rooted/README.md)
uses a different minimum and would be sufficient on its own.

Let $P$ denote a power of two at least four, allowed to vary. All paths
and cycles in this note are simple. Let $D$ be the sum of the positive
deficits from degree three.

## Two cases exactly equivalent together to the conjecture

Take a finite connected simple graph $K$ with no dyadic cycle, of one
of the following types. Its degree-two vertices are called terminals.

| Type | Number $t$ of terminals | All other degrees |
|---|---:|---|
| R | 2 | At least three |
| C | 3 | Exactly three |

**Target.** Some two distinct terminals are joined by a path of length
$P-2$. For C, only one of the three pairs has to work.

A failure of this target in either type gives an ordinary counterexample.
Add one new vertex $r$ adjacent exactly to the terminals. A dyadic
cycle through $r$ would open to the missing path. For C the new graph
is cubic. For R take two disjoint copies of this graph and identify
their vertices $r$. The resulting graph is simple, its identified
vertex has degree four, and every simple cycle stays in a single copy.
Thus the original conjecture implies both targets.

Conversely suppose the conjecture fails. Choose a nonempty dyadic-free
graph $B$ of least order and then least size subject to $D(B)\le1$.
There is at most one degree-two vertex and all other degrees are at
least three. Passing to a component preserves eligibility. There is
no cut vertex. Indeed retain a component of its deletion avoiding the
possible degree-two vertex, and the cut vertex itself. At least two
edges from the cut vertex into the component leave deficit at most one.
With only one such edge, omit the cut vertex too. Only the attachment
can lose a degree and it originally had degree at least three.

If there is a degree-two vertex $r$, both its neighbors are cubic.
Otherwise deleting it leaves deficit at most one. Thus $K=B-r$ has
type R. If there is no such vertex then $B$ is cubic, since deleting
an edge at any higher-degree vertex would leave deficit at most one.
Delete any vertex $r$ to get type C. In both cases $K$ is connected,
and every $P-2$ terminal path would close through $r$. This proves
the equivalence. No assertion that R can be discarded is needed.

## What a minimum failure must do for every matching

From now on use $K$ selected by the preceding minimum. In particular
every nonempty graph of order at most $|K|$ with deficit at most one
has a dyadic cycle. There are no common neighbors of distinct
terminals in $K$, since $2=4-2$. In type C this also implies at
most one edge between terminals.

Let $M$ be **any one nonempty matching of edges outside triangles of
$K$**. Write $d$ for the number of its edges incident to at least one
terminal. Count an edge between two terminals just once. Contract $M$
simultaneously to get $Q$. The precise accounting is
$$
  D(Q)=t-d.
$$
Indeed, two neighbors of a singleton cannot merge, by triangle
exclusion on $M$. Between two matched pairs, two adjacencies either
give a triangle on one matched edge or a four-cycle. Thus no external
adjacency is lost in simplification. A merged vertex has degree
$d_K(u)+d_K(v)-2$. Merging two terminals changes their combined
deficit from two to one, merging just one changes one to zero, and
merging none saves nothing.

Consider two kinds of witnesses in $K$, always with the **same** $M$.

* A cycle of length $P+s$ using exactly $s>0$ matching edges, $s<P$,
  with no selected chord.
* A path between distinct terminals of length $P-2+s$ using exactly
  $s>0$ matching edges, $s\le P-3$, with no selected chord and no
  matching edge on its first or last step. Its endpoints must project
  to distinct degree-two vertices of $Q$.

Here a selected chord is an edge of $M$ between two vertices of the
path or cycle that is not used by it.

**Selection rule.** If $d\ge t-1$, a cycle witness is compulsory.
If $d\le t-2$, either a cycle witness or a path witness is compulsory.
This covers **every** nonempty admissible matching in both types.

To prove it, a dyadic cycle in $Q$ lifts exactly as in
[simultaneous contraction](CONTRACTION.md). A merged class uses its
internal edge just when the two incidences use different representatives.
Disjoint classes guarantee simplicity and exclude selected chords.
Inserting zero or $P$ edges would give a dyadic cycle in $K$.
This proves the first case and also handles the second if $Q$ has a
dyadic cycle.

Otherwise $d\le t-2$ and $Q$ has two or three degree-two vertices.
Add a fresh vertex joined to all of them. This graph has deficit
at most one and order $|K|-|M|+1\le |K|$, so it has a dyadic cycle.
Opening at the new vertex gives a $P-2$ path in $Q$ between two
of these vertices. Each endpoint class is either a
single original terminal or two matched terminals. At either end use
only the representative supplying the incident path edge. Expand
the internal classes as above. At most $P-3$ internal classes can
expand, and zero expansions would give the very path missing in $K$.
The result is the required simple path witness. Conversely contracting
either kind of witness gives the indicated simple cycle or terminal
path in $Q$, since the chord and endpoint conditions prevent repeated
classes.

For a matching cut, every cycle witness has even $s$. A path witness
has odd $s$ exactly when its chosen ends lie on opposite sides.
Thus if the terminals lie on the same side, the test has to handle
**two families of even witnesses**. If $d\ge t-1$, it only has to
handle cycles. The count $d$ therefore matters independently of parity.
These conclusions are for the selected minimum. They have no upper
degree assumption in R.

## Additional constraints on that same minimum

For either type and each nonadjacent terminal pair $a,b$, a $P-1$
path and a power-length path of length at least four both exist.
Adding the missing edge or identifying the two terminals gives
deficit at most one. There is no common neighbor, so identification
creates no duplicated edge. The forced cycle opens as claimed.

In R the power-length path exists even for adjacent terminals, since
their identification leaves just one degree-two vertex. Moreover for
nonadjacent terminals **either first edge can be prescribed**, and
likewise either last edge separately. Given a neighbor $u$ of $a$,
delete $a$ from $K$ and add $ub$, which is absent by the common
neighbor restriction. The result has deficit at most one. The addition
restores $b$ and restores $u$ to its degree in $K$, and only the other
neighbor of $a$ might now be deficient. Opening a forced cycle at
$ub$ and prepending $au$ gives the prescribed power-length path.
The first and last choices need not be independently realizable on
one path.

The matching test gives a sufficient strategy for the exact problem.
Find a single $M$ in each hypothetical minimum for which **all**
required witness types fail at **every** scale, or contradict one of
the other conditions. Existence of such a selection is open.

## Preselecting edges to eliminate every path witness

Here is a joint bound for the remaining cycle witnesses. It also
works directly in any ordinary minimum counterexample, where no
terminal condition on the preselection is needed.

Fix a nonempty admissible matching $R$ in $K$ containing at least
$t-1$ edges incident to terminals. Choose nonempty auxiliary blocks
$M_1,\ldots,M_q$ so that all these edge sets and $R$ are disjoint
and their union is an admissible matching. Consider only selections
$$
 R\cup\bigcup_{i\in X}M_i,\qquad X\subseteq\{1,\ldots,q\}.
$$
All selections need **cycle** witnesses. For a simple cycle $C$ let
$g(C)$ be its length minus its lower power of two. Use cycles of length
at least four and write
$$
 b(C)=g(C)-|E(C)\cap R|,\qquad m_i(C)=|E(C)\cap M_i|.
$$
Discard cycles with a chord in $R$ or with negative $b(C)$.

For every witness $C$ for $R$ alone, mark all blocks containing
an edge of $C$ or a chord of $C$. Let $h$ be the minimum number of
marked blocks over these witnesses. Such witnesses exist by the
selection rule. Each of them is destroyed by choosing **any** of
its marked blocks. A chord disqualifies it and an additional cycle
edge makes the count too large irrespective of later choices.

**Bound.** At least $h$ different vectors
$$
 (m_i(C)/b(C))_{i=1}^q,\qquad b(C)>0,
$$
are required on the top $h$ layers of auxiliary selections. They can
be represented by distinct cycles, one for each size $q-h+1$ through
$q$. More generally for any subset $L$ of these sizes, at least $|L|$
distinct vectors must be realized there. If $R$ and every block are
cuts, every realizable witness cycle and its residual $b(C)$ are
even. An odd residual may occur on a cycle that can never be active. This conclusion admits $h=0$, in which case it gives no gain.

Indeed every selection on those layers hits a marked block of every
original witness. No other cycle with zero residual can contribute,
since it would already witness $R$. Each remaining witness gives
$\sum_{i\in X}m_i(C)/b(C)=1$. The [layer polynomial](../research/boundary006/global/README.md)
now applies to the **residual** vectors. The product of one minus each
distinct linear form is one at the origin and vanishes on every binary
vector of the chosen weights. Multilinearizing and averaging at a fixed
weight gives a polynomial of degree at most the number of vectors with
a root at every weight in $L$. This proves the bound, and Hall's theorem
gives the simultaneous representatives. Parity follows by crossing each
cut evenly and using an even lower power.

Thus a shortage after preselection gives **one** matching defeating
all witnesses. The remaining difficulty is to make $h$ large while
bounding the number of different positive residual vectors. [Packet 008](../research/boundary008/README.md) now supplies a
preselection in each minimum case, passing to one further deletion
when necessary. It proves a joint condition even for switches that
are not cuts. Existence of enough disjoint cuts remains open.
