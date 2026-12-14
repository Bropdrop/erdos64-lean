# What long chains and rings force globally

**Erdős 64 remains open.** The graph results here are written proofs
with finite checks. A separate Lean result below applies to terminal
paths beyond this family.

Let $G$ be a nonempty finite simple cubic graph of girth ten.
Count **all** simple ten-cycles as faces. Require that every edge
lie on one to three faces and at every vertex some pair of incident
edges occur together on no face. Let $H$ join two faces when their
intersection is exactly a three-edge path. Suppose $G$ has no
simple cycle of power-of-two length.

We use the [contact theorem](../boundary028/triple/README.md).
Each vertex belongs to exactly one contact. A contact is either an
edge shared by two faces, or a three-edge path shared by two wide
faces, with a third, narrow face at its middle edge. Two meeting
faces share exactly one contact. Each component of $H$ is a path
(possibly one face) or a ring. Its potential marks are the shared
edges of its singleton runs and the centers of the wide runs, one
per wide partnership. A further meeting within that component is
an internal link. Call the component clean when it has none.
A contact between components pairs two marks. These links can be
parallel even though $G$ is simple.

A block is a whole component or a connected group of whole
components, using all their faces. Keep one edge between blocks
for each contact across blocks. All bounds below count **blocks
on a circuit** in this link graph, not edges of a cycle in $G$.

## Three restrictions

* **Girth at most 40.** Use one block per component of $H$.
  One may also group clean components together when each supplies
  at most two marks to links inside its group. This allows pairs
  with two links and arbitrarily long chains or rings of groups
  joined by single links. If the resulting link graph is simple,
  its [girth is at most 40](high/README.md). Individual components
  left ungrouped may have arbitrary internal links. If also
  allowing other connected groups of at most $B\ge7$ faces and
  requiring minimum link degree three, the bound is $4B+21$,
  improved to 45 for $B=7$.
* **An eligible circuit of at most six blocks.** Suppose all
  components are clean. Keep them as blocks, optionally grouping
  disjoint balanced triangles of isolated wide pairs of the five
  specified types. Assume the resulting graph is simple. An
  eligible circuit contains a ring or has consistent alternating
  colors round the circuit. [Every connected component has such
  a circuit of order at most six](clean/README.md). If the
  initial graph is also simple and all balanced triangles are
  grouped, the order can be taken between four and six.
  At order four there is only the chorded configuration Q,
  by the [square test](square/README.md). At five and six
  the [selected incidence circuit](lengths/SEVEN.md) has at
  most thirteen faces, with no bound on unvisited faces.
  On clean components before grouping, every eligible triangle
  or square uses only isolated faces and isolated pairs, with
  [the six old types](short/README.md) and
  [no ring exception](short/ring.md).
* **Interactions of parallel links.** Let a clean path $X$ have
  doubled links to two other clean paths $Y,Z$ which do not
  meet each other. Require opposite link signs in each double.
  If the two spans share an incidence edge in $X$, their two
  incidence circuits have [combined order at most 13](doubles/README.md)
  and one of the three components must be an isolated pair.
  For disjoint face spans with $h$ intervening faces the combined
  order is less than $4h+20$. These statements leave other
  arrangements of multiple links open.

## How the length is forced

For the first result take a [theta with fewest edges](general/README.md)
in the graph of blocks. Route the three arms before choosing a
pair, using a tree at each branch. Two arms have compatible
parities. Short passages can be made to visit spare edges using
[local cycles of length at most 18](exits/README.md). Long
passages have many spare edges even after accounting for internal
links. Large girth then makes enough detours **simultaneously**
possible. Reserving ten consecutive faces fills gaps between
attainable lengths, forcing an actual power of two.

For clean components the [shortest eligible circuit](clean/README.md)
permits a different argument even when there are short unbalanced
cycles. Protect one position and choose a fresh detour start.
An [induced path of blocks](clean/chain.md) gives increments of
four or eight between successive attainable gains. The
[length calculation](lengths/README.md) and its
[eight-block](lengths/EIGHT.md) and [seven-block](lengths/SEVEN.md)
cases handle all orders from seven upwards, including the shifted costs for a detour start
on an omitted wide partner. Each lift and each replacement
preserves simplicity. Thus the [fixed-cutoff construction](../boundary032/control/README.md)
would require a dyadic cycle even without the specified long
witness, provided its grouped graph still has large girth.

Run `python3 evidence/replay_boundary033.py` from the repository
root with Python 3 and g++ supporting C++17. The ten programs
and their helper sources are listed in the [driver](../../evidence/replay_boundary033.py).
The linked notes describe the enumeration spaces, pruning and
the bounds beyond the finite calculations. The
[verification record](../../verification/research033/README.md)
also covers the earlier checks.

## Four paths chosen before the weights

[TerminalIdentity.lean](../../Erdos64/TerminalIdentity.lean)
proves `Erdos64.terminal_identity`. Let a finite simple graph
on at least three vertices have a linear ordering with first
vertex $s$ and last vertex $t$. Every interior vertex must have
degree at least three and an earlier and a later neighbor.
There are an edge $uv$ with $u<v$ and four simple $s$–$t$
paths $A,B,C,D$ such that
$$
       |A|+|D|=|B|+|C|+2,\qquad
       w(A)+w(D)=w(B)+w(C)+w(uv)+w(uv)
$$
for **every** weighting of unordered edges in **every**
additive commutative monoid in the indicated Lean universe.
Here $w(P)$ sums the edge weights on $P$. The paths are chosen
before the weights. The statement does not require them to
be pairwise disjoint.

The proof takes the first vertex $v$ with two earlier neighbors
and its greatest predecessor $u$. A different predecessor $w$
of $v$ lies below $u$. The degree and first-merge conditions give
a successor of $u$ other than $v$. Its increasing continuation
cannot reach $v$, since no predecessor of $v$ is above $u$.
This separates the routes needed to traverse $uv$ backwards
on the fourth path. The remaining identity follows by counting
each constituent edge in both sums. See the
[earlier written proof](../boundary032/terminal.md) for the
construction of an ordering from two-terminal connectivity.
The ordering is an explicit Lean hypothesis. No conclusion
about a particular power of two follows from this identity alone.
