# A simple cycle through a sparse network of cycles

Let $Q$ be finite, simple, cubic and 3-connected, with every
three-edge cut isolating a vertex. Choose **any** spanning
2-factor. Contract its cycles and drop loops, keeping all
parallel edges, to get $H$. We call an edge of $H$ a link.
Each is an actual edge at a distinct site on each of its endpoint
cycles, by cubicity. Chords are allowed. Every nontrivial cut
of $H$ costs at least four since both sides contain cycles.

Use the usual blocks of $H$. Equivalently take the blocks of
its underlying simple graph, including its bridges as two-site
blocks, and restore all parallel edges. Each link belongs to
one block. The block and cut-vertex incidence graph is a tree.
A junction is a cut vertex $v$ of $H$. Write $d_B(v)$ for
its degree counting just the links in block $B$, and $h_v$
for the number of incident blocks. Every block has all cuts
of size at least four. To lift one, put every attached branch
on the same side as its junction. No additional edge crosses.

**Theorem.** Suppose $H$ has at least two vertices and

* in each block $B$, every junction has $d_B(v)\le5$,
  and every nonjunction has degree at most six,
* at each junction the number $h_v$ is at most the
  [certified mark bound](../cert/README.md), or the local
  five-edge condition below holds.

Then there is **one simple cycle of $Q$ meeting every factor
cycle**. There is no bound on the number, order or height of
the blocks. There is **no lower bound on parallel multiplicity**
between any two adjacent cycles beyond what follows from the
assumptions. All links can be single. If $H$ is a singleton the
conclusion is immediate.

At $v$, the local graph $K_v$ retains its whole original ring
and all its chords. For each incident block it has one mark
representing the corresponding component of $H-v$, with
all links of the component to the ring, at their actual sites.
The local five-edge condition is that **every cut separating
marks in $K_v$ costs at least five**. It need only be checked
at junctions exceeding the certified bound. This permits
arbitrarily many blocks at a single ring.

## A junction with a prescription

Every mark-separating cut in $K_v$ lifts to one in $Q$ with
at least one whole factor cycle on each side, so costs at
least four. Its unmarked vertices are cubic. Each mark has
degree four or five. We verify the pair condition of the
[corrected rooted theorem](ROOT.md) for **any** of the marks
as root. The verification matters at degree five.

Take two links from that mark to two distinct sites of the
ring. There are at least four sites with links to other marks.
On a cycle there are two vertex-disjoint paths from the two
given sites to distinct such other sites. Indeed after deleting
any one vertex a surviving start can reach a surviving target,
so apply Menger. Continue each path by the corresponding link.
Thus every pair is accessible, with no use of the chords.

Consequently for a parent block at the junction, **any** two
or four selected links to that block with **any** outside
pairing admit a single closed trail in $K_v$ with those turns
at the parent mark visiting every other mark. Use the corrected
theorem when the mark count allows. Under the local five-edge
condition use [049's prescribed five-edge theorem](../../boundary049/hyper/FIVE.md)
directly. The parent then has degree five. At every other mark
the trail uses two or four incidences. Every used ring site
has degree two in the trail and occurs only once.

## A block with a prescription

For a noninitial block $B$, let $v$ be its junction towards
the root of the incidence tree. Prescribe any two or four
links at $v$ and pair them outside. There is a connected
even support spanning $B$, of degree at most four at every
vertex, with an Euler tour respecting those turns. For the
initial block we can omit the prescription.

Here is the calculation. Delete $v$ in the prescribed case.
Use the [two-tree quota lemma](../../boundary049/routing/README.md#a-quota-calculation)
on the block, reserving one edge at each remaining vertex
of degree six in $B$ and zero elsewhere. The parent degree
is at most five. Choose the two edge-disjoint spanning trees
avoiding the reserved edges. Keep the first tree. Correct
its degree parities, counting the prescribed links to $v$,
by adding a subset of the second. The number of errors is
even, so use exactly those tree edges separating off an odd
number of errors. The resulting degree counting all used
links is even and at most five, hence at most four. The
first tree connects the remaining vertices even after
splitting $v$ according to the prescribed turns. For a
one-vertex remainder the two trees are empty, and the
prescribed links alone suffice. With no parent use the same
argument without deleting a vertex.

## Sewing the tours

Root the incidence tree at any block. Take its tour. When
a junction has been reached in a block, cut the tour at all
its visits to that vertex. The outside segments prescribe
two or four link ends and a pairing for the junction graph.
Use its trail as above, replacing the turns at the parent
mark by the actual outside segments. This gives one tour,
possibly reversing some segments. Each other mark in the
junction graph is now ready for the corresponding child
block by the same procedure. The previously represented
incidences are identified, **never duplicated**. An
earlier unordered transition remains valid after reversal.
Formally one may keep already prescribed transitions split
into separate degree-two sites throughout.

At a nonjunction, replace the visits by disjoint arcs on
its original cycle. For two ends use either arc. For four
ends use one of the two alternate matchings of consecutive
ends different from the pairing given by the outside segments.
The two distinct pairings form a single circuit on the
four ends. Every junction ring has already been expanded
in its junction graph. Different rings are disjoint, and
each expanded site has degree two when used. Thus the final
circuit in the original simple graph is simple. Every ring
is met since its vertex was visited in some block by an
actual link. Its length is the number of selected links
plus the lengths of all internal passages, counting any
chosen chords as edges. The proof makes no inference from
the length of a quotient circuit.

## The local Erdős consequence

As in [the tree consequence](../../boundary050/joins/CHORDS.md#consequence-for-dyadic-cycles),
under these hypotheses there is an absolute non-effective
$C$ such that for every set $U$ of $m$ sites with $b$ outgoing
edges, if $m>C(1+b)$ the graph expanded on $U$ has a simple
dyadic cycle. Use any of the [seven assignments](../../boundary046/obstruction/README.md#seven-exact-regions),
including all singletons.

Otherwise take $m\to\infty$, $b=o(m)$ along dyadic-free
instances. The parts in $U$ of factor cycles leaving $U$
form at most $b$ disjoint paths, so cover $o(m)$ sites by
[the path bound](../../boundary048/local/CORES.md#a-uniform-bound-on-passage-coverage).
Hence the whole factor cycles inside $U$ cover $m-o(m)$
sites and there are linearly many of them, again by opening
each at one edge. The new simple cycle, restricted to $U$
and opened once if necessary, gives at most $1+b$ disjoint
paths meeting those linearly many cycles. This contradicts
the same path bound. Counting paths here avoids assigning
a false length to a contraction.
