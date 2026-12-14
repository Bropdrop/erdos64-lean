# Both numerical obstructions can coexist with a Hamiltonian cycle

Here is a family of primitive cubic graphs with arbitrarily many
proper four-edge cuts and no squares. For one factor meeting all
those cuts, both the minimum [two-tree excess](EXCESS.md) and the
[turn test](TURNS.md) obstruction for **every** connected spanning
even selection grow linearly. Yet one can choose turns giving a
Hamiltonian cycle. These controls show why a proof will need more
than the two numerical inequalities for a single factor.

## Graph and cuts

Take any finite tree $T$ with at least one internal vertex and
all internal degrees odd and at least five. For example, use
a path of internal vertices with enough leaves at each to bring
its degree to five. Replace a degree-$d$ vertex by a cycle on
$5d$ sites. Label its sites by neighbors, five per neighbor.
At a leaf the labels are identical. At an internal vertex
number the neighbors $1,\ldots,d$, put $X=1,2$ and
$Z=3,\ldots,d$, and use the cyclic word
$$
                           X\,Z\,X\,Z^4\,X^3 .
$$
Here powers concatenate copies of entire lists. On every tree
edge join the five corresponding sites on the two cycles in
their order of occurrence, first to first and so on. This is
a simple cubic graph $Q$ on $10(|T|-1)$ vertices. Its displayed
2-factor meets all cuts of size four since cuts between whole
cycles have size a multiple of five.

A cut of size at most three can split only one ring, and must
split one for a nontrivial division. It crosses two ring edges
and can have at most one mismatch along links. Every branch of
$T$ away from this ring is monochromatic since changing colors
between entire neighboring rings costs five. Read the branch
colors at the sites of the mixed ring.

If a list $X$ or $Z$ contains both colors, its four consecutive
copies cyclically present in the word already have at least
seven changes. Indeed a single internal change per copy forces
three additional changes between copies, and two or more per
copy suffice alone. One mismatch cannot reduce this to two.
If $X,Z$ are constant with different colors, there are four
changes with each run of length at least two, again impossible
to reduce to two with one mismatch. Thus all neighboring
branches have the same color, also automatic at a leaf. The
only possibility is a single site of the opposite color.
So $Q$ is 3-edge-connected with every three-edge cut trivial.

For clarity this implies 3-vertex-connectivity here. A single
cut vertex cannot supply three edges to each of two components.
If deleting two vertices disconnects the graph there must be
exactly two components, each with boundary three. Each would
be a singleton by the cut property, impossible with only two
potential neighbors in a simple graph. Conversely at each internal
ring the sites in $X$ and the branches with those labels yield a
proper four-edge shore. Its cut edges are the four changes between
$X$ and $Z$ on that ring.

There are no squares. A square using links would need exactly
two, since they form a matching, and would require adjacent
equal labels on both rings of a tree edge. At least one ring
is internal, where this is impossible. There **is** an eight-cycle.
Some internal vertex has at most one internal neighbor, hence
two leaves with consecutive labels in its linear list. Use the
edges between these labels in the first and second copies of
$1,\ldots,d$, the four corresponding links, and the edge between
the first two sites on each leaf.

## The two large obstructions

Let $t$ and $l$ count internal vertices and leaves of $T$.
The factor quotient is $T$ with five copies per edge.
Every spanning tree uses exactly one link per tree edge.
Thus the minimum excess of two disjoint spanning trees is
$$
           \sum_{\text{internal }v}(2d_T(v)-5)=2l-4-t .
$$
This is linear in $|T|$ since $l\ge3t+2$. Every connected
spanning even $J$ uses at least two links per tree edge by
parity and connectivity. The internal vertices are heavy
and the leaves are not. Taking all internal vertices as $Y$
in the turn test gives
$$
                    c(J-Y)+e_J(Y)-|Y|
                 \ge l+2(t-1)-t=|T|-2 .
$$
This too is linear, for all choices of $J$.

## The Hamiltonian cycle

Use the first two links on each tree edge. At each ring the
first $2d$ sites are two full copies of the neighbor list.
Pair positions $2,3$ then $4,5$ and so on, with $2d,1$ joined
by the long remaining arc through all unused sites. This uses
every site exactly once. At a leaf it gives the single long arc.
At an internal vertex these turns join each label $i$ to its
successor modulo $d$ once, since $2,4,\ldots,2d$ run through
all residues modulo the odd $d$. If each incident pair of
links is joined outside the ring, the local result is one
circuit through all branches.

Root the tree and work from the leaves. Each completed subtree
gives one path spanning it between the two incoming ends. At
its parent substitute those paths into the ring construction,
leaving the parent's own incoming turn open. The root closes
one Hamiltonian cycle. Thus numerical failure alone cannot
imply that the needed turns are incompatible.
