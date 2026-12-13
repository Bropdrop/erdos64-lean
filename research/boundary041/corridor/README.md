# Local connectivity along a geodesic forces placement

A geodesic is a shortest path. All lengths count edges,
and a dyadic cycle is a simple cycle of length $2^j$, $j\ge2$.
This theorem requires neither minimality nor a supplied
family of variable passages. There is **no maximum degree
bound**, expansion assumption or lower bound on treewidth.

**Theorem.** For every integer $L\ge3$ there is an $n_L$
with the following property. In a finite simple graph let
$x_0,\ldots,x_n$ be a geodesic, $n\ge n_L$. Put
$R=3L+5$. Suppose the following local condition holds.

> For distinct vertices $u,v$ at graph distance at most three,
> both within distance $10R$ of the geodesic, deleting any
> set of at most two vertices other than $u,v$ leaves a path
> of length at most $L$ between $u$ and $v$.

Then the graph contains a dyadic cycle.

In particular, consider 3-connected graphs in which every
pair at distance at most three remains at uniformly bounded
distance after any two other vertices are deleted. Sufficiently
large diameter suffices for the conclusion. For a fixed degree
ceiling this means sufficiently large order. The local condition
is a genuine restriction. Ordinary 3-connectivity only gives
finite detours in each individual graph.

## The construction

* [Three paths](TUBE.md) suffice. Along the geodesic one
  can certify all the required local connections by keeping
  boundedly many paths per level. Extract three disjoint paths,
  called rails. After restricting to a subinterval, their
  backtracking is bounded by an integer $k$, with as much
  forward distance as needed **as a function of $k$**.
* [One block](SWITCH.md) uses two of the rails, allowing the
  unused one to change. Moving the vacancy across a direct
  edge in two ways, or across a three-armed tree with one
  arm of length one, gives four linkages with a signed
  difference of exactly two. A local rerouting proves that
  one of these situations is always available.
* [Placement](PLACE.md) pairs repeated length data to realize
  an actual increment of two. The two paths may exchange ends.
  Closing both ends together gives one simple cycle regardless
  of the permutation. The choice of the two closing positions
  puts a power in the resulting interval.

The proof is quantitative in the sense that all threshold
choices depend only on $L$. It makes no claim that those
thresholds are small.

## The obstruction in the selected graph

If a connected graph has no dyadic cycle, then on **every**
geodesic segment of $n_L$ edges there are $u,v$ as above and
a deletion of at most two other vertices after which their
distance exceeds $L$, allowing infinite distance. Disjoint
segments separated along the geodesic by more than
$20R+2L$ give disjoint examples, including their deletion
sets. Indeed one may discard any deleted vertex farther than
$L$ from $u$, since it could not block a path of length at
most $L$. The geodesic measures the true distance between
its positions.

In particular take a dyadic-free $K=J-e$ of the
[private-contact selection](../../boundary039/pairs/REDUCTION.md).
For a segment whose vertices are all at distance greater than
$10R+L$ in $K$ from both ends of $e$, the distance after
the indicated deletion is still greater than $L$ **in $J$**.
A shorter path using $e$ would reach one of its ends within
$L$ steps from $u$ before using it. As $J$ is 3-connected
this forces a finite long detour there. For each fixed $L$
a sufficiently long geodesic in $K$ therefore has linearly
many disjoint such obstructions, with the constant depending
on $L$. The positions at distance at most $10R+L$ from one
specified vertex lie in an interval of length at most
$2(10R+L)$, so discarding the two exceptional neighborhoods
costs only a bounded number of positions.

This does not replace the long detours by separators of size
two in the whole graph. They are obstructions to a **bounded**
local connection. Treating them as global cuts would give
an unjustified contradiction to 3-connectivity.

## What if the detours are arbitrarily long?

A [different placement argument](GROWTH.md) allows unbounded
gaps and detour costs when a growing neighborhood of a long
geodesic has order linear in its length and the graph becomes
3-connected by adding few edges. It excludes linear diameter
for dyadic-free 3-connected graphs, with no upper degree bound.
It also applies to the selected graph with its missing edge.
