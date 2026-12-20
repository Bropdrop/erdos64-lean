# Restrictions at eight sheets

The [ring obstruction](RINGS.md) eliminates all covers of degree
at most seven of the 106-vertex graph. Suppose an eight-sheet
cover contains no cycle of power-of-two length. It has to be
connected. Each component of a disconnected cover would be a
cover of smaller degree.

For any simple dyadic cycle of length L in the base, transporting
the eight sheets once around it induces a permutation. Each orbit
of length m gives a simple lifted cycle of length mL. Consequently
no orbit length can be a power of two. The only partition of eight
with that property is **3 + 5**. Every such permutation is even.
In particular every base 32-cycle must lift to a 96-cycle and
a 160-cycle.

## The permutation group

Fix any root and let G be the group of permutations of the eight
sheets induced by closed walks at the root. Then G is **A₈ or S₈**.

Indeed connectedness makes G transitive. It contains a permutation
of type (3,5), by going to a base 32-cycle, traversing it and returning
by the same path. Its third power contains just one 5-cycle and its
fifth power just one 3-cycle. No nontrivial block system is possible.
There would be two blocks of size four or four of size two. An
element of order five acts trivially on that set of blocks and
then trivially inside each block, a contradiction.

Here is an elementary argument for the last group step. Make a
hyperedge from the support of each conjugate in G of the 3-cycle.
The connected components of this hypergraph form a G-invariant
partition. Transitivity and the absence of nontrivial block systems
give a single component. The 3-cycles on those triples generate A₈.
To see this, start with one triple, giving its alternating group.
If the subgroup already contains the alternating group on a set X
of at least three points, a triple meeting X in two points adds
its third point. Conjugation inside X and inversion give all triples
with that third point and any two points of X, because the alternating
group on X is transitive on unordered pairs. Together these generate
the alternating group on the enlarged set. If a triple meets X only
in one point, conjugate to get two triples (a b c), (d b c) with
a,d distinct in X and b,c new. Multiplying the first by the inverse
of the second gives a triple on a,d,b. Add b first, then c. Connectedness
permits iteration to all eight points.

## Parity around every closed walk

There are 159 edges and 106 vertices, so the binary cycle space has
dimension 54. Edge-count parity of the walk length is a nonzero
linear functional on this space since the base contains triangles.
Its kernel has dimension 53. [check_eight.py](check_eight.py)
constructs **53 independent simple 32-cycles** by varying paths on
seven particular quotient words. It checks simplicity, length and
all closing edges in the physical graph, then takes rank by binary
row reduction. Thus the 32-cycles span the entire even-length subspace.

Give each base edge the sign bit of its permutation in some sheet
labeling. Reverse traversal has the same bit. The sign bit around
a closed walk is the sum of these labels on its binary edge vector.
That vector lies in the cycle space. All 32-cycle vectors have sign
bit zero by the orbit test. Hence the sign functional on closed walks
is identically zero or equals length modulo two. In the first case
G is A₈. In the second it is S₈, and **every odd closed walk has odd
transport**. These conditions are necessary only.

For an explicit search, identify the sheets along any spanning tree.
Every tree edge then acts trivially. In the first case each remaining
permutation must be even. In the second its sign bit must equal the
parity of the length of the corresponding fundamental cycle. Each
of the 54 unconstrained edge permutations now has just half of S₈
available, before testing any cycle types. The local degree bound
also requires at least one of pieces 1, 2, 3 to have a connected
eight-sheet restriction with noncommuting transports.

Run `python3 -I check_eight.py` from this directory. The script verifies
the rank and partition calculations. No enumeration of eight-sheet
covers or proof of their nonexistence is claimed.
