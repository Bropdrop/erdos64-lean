# Exact placement from a small part of a Hamiltonian cycle

Use the graph and order assumption of the
[small-change theorem](SHORTEN.md) and its $T(n)$. Suppose $G$
has a Hamiltonian cycle $C$ of length $n$ with at most two
vertices of degree below three. There is no upper bound on
degrees. We work at sufficiently large $n$.

**Placement test.** Let $Q$ be an arc of $C$ of at most $n/2$
edges with distinct ends $u,v$. Suppose deleting its interior
leaves a graph $G'$ of order $n'$ in which at most $n'/200$
vertices have degree below three. Suppose simple $u$–$v$ paths
on $V(Q)$ realize all savings
$$
                   B,\ B+2,\ \ldots,\ B+2\lceil T(n)\rceil
$$
relative to the length of $Q$, where $B$ is any nonnegative
integer. Then **all** cycle lengths
$$
                 n-B-2j,\qquad 0\le 2j\le n/400               \tag{1}
$$
occur. In particular none can be dyadic.

Indeed $G'$ contains the complementary spanning path from $u$
to $v$, and the smaller-order hypothesis persists in $G'$.
Use the descending sequence of paths with these terminals
down by at least $n'/200\ge n/400$, with even losses in steps
at most $T(n')\le T(n)$. For any target $2j$, take the last
cumulative loss at most $2j$. Its difference from $2j$ is
even and at most $T(n)$. Add this difference to $B$ on $Q$.
The paths share only $u,v$, and the path in $G'$ still has
more than one edge, so the result is one simple cycle.
Only the actual paths are used. The step sizes in the
descending sequence need not coincide.

The hypothesis on $G'$ need only hold for one of 2000 arcs
with disjoint vertex sets. Indeed, at each vertex of degree
at least three choose one chord. Deleting interiors of such
arcs can lower a surviving vertex below degree three only
at an endpoint, at an original exception, or if its chosen
chord points into the deleted interior. Each chosen direction
points into at most one of the 2000 interiors. Some arc thus
costs at most $n/2000+4\le n'/200$ degree exceptions. This
argument allows a chord endpoint of arbitrarily high degree.

## The short chords cannot supply many suitable blocks

Put $a\ge5$ integral and $b=20a$. Take any collection of
pairwise vertex-disjoint blocks of $b+1$ consecutive positions
on $C$. A usable chord of a block has both endpoints there
and linear span at most $a$. Form the set of savings from
$b$ of all simple paths joining the block ends on its segment
and usable chords. The set contains zero and lies in $[0,b]$.
Call a block suitable if this set has gcd one or two.

**Theorem.** If
$$
              b^2\le T(n),\qquad
              n-B-2j=2^k\quad\text{for }0\le2j\le n/400,
              \quad B=2b^2,\quad k\ge2,                         \tag{2}
$$
for some integers $j,k$, then the number of suitable blocks is $O(T(n))$ with an
absolute constant. In particular this applies to even cycles
with $2b^2\le n-2^k\le n/400$.

To see this, put $q=\lceil10T(n)\rceil$. If at least $4000q$
suitable blocks exist, take $4000q$ in order around the cycle,
opening the order between blocks. Group them successively in
batches of $q$. Take the arc from the first position of the
first block of each batch to the last position of its last
block. These arcs are disjoint and at most one exceeds $n/2$
edges. By the preceding averaging argument some arc $Q$
satisfies the degree condition.

At least $q/2$ blocks in that arc have a common gcd $g$ of
one or two. Divide their savings by $g$. Each resulting set
contains zero, has gcd one and maximum between one and $b$.
The [sumset theorem](../../boundary035/sumset/README.md) on
the first $b$ sets gives $b+1$ consecutive sums beginning
at most at $b^2$. Each further set extends this run by at
least one, using either zero or its maximum. After restoring
the factor $g$ this includes every even saving from $2b^2$
to $2b^2+2\lceil T(n)\rceil$, since the upper endpoint is
at least $q/2$ and $b^2\le T(n)$. All these choices give
simple paths on $V(Q)$ by disjointness of the blocks and
using the unchanged gaps. Now (1) contradicts (2).

## Distributed long chords

Call a position inactive if no chord of cyclic span at most
$a$ is incident there. In any block a position in the inner
range $[a,19a]$ not incident to a usable chord is inactive.
A block without two inner inactive positions at distance
one or two is suitable, by the
[first transition and modulus-four arguments](../../boundary037/order/CLASSIFY.md#crossings-and-the-first-transition).
Specifically there is a central chord, and if the gcd is at
least three the gap in the first transition is at most two.
The crossing identity forces four, excluded in the absence
of a distance-two pair.

Consequently under (2), in a partition into blocks of $b+1$
positions all but $O(T(n))$ full blocks contain such a close
pair. At endpoints other than degree exceptions, every chord
there has span greater than $a$ and at least one exists.
For instance, uniformly for
$$
       5\le a\le \exp((c/2)\sqrt{\log n}),\qquad
       800a^2\le n-2^k\le n/400,\qquad n\ \text{even},
$$
with the constant $c$ from $T(n)$, all but a vanishing
fraction of blocks must contain the indicated pair. This
holds for every opening and requires no lower bound on
treewidth. Applying the
[disjoint-pair theorem](../../boundary039/chords/README.md#disjoint-pairs-of-long-edges)
at the smaller range $a\le\exp(b_0(\log n)^{1/3})$ for
sufficiently small $b_0>0$ therefore gives polynomially many
disjoint choices at each fixed cutoff, with the possibility
of disjoint triangles. The close-pair count here includes
adjacent pairs which might have only a single common far
vertex.

When the dyadic target does not lie in (1), or when there
are too few suitable blocks, this placement argument alone
does not give a contradiction.
