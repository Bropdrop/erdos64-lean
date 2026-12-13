# Forcing placement by three disjoint paths

This packet continues from `b8fc7471999c1940a7aed244c4b2b25f96f7afeb`
on `research/odd-descent`. All graphs are simple. A dyadic
cycle is a **simple** cycle of length $2^j$ for an integer
$j\ge2$. The general conjecture is open here.

## Main consequences

* [All sufficiently large finite connected vertex-transitive
  graphs of degree at least three](transitive/README.md)
  have a dyadic cycle. This includes Cayley graphs of
  arbitrary finite groups under the same conditions.
  The size threshold is absolute. A [local version](transitive/QUASI.md)
  for 3-connected graphs of bounded maximum degree allows
  a bounded list of rooted neighborhoods covering almost
  all vertices and requires no exact symmetry.
* In **any** dyadic-free graph on $n>0$ vertices with at
  most $\eta n$ vertices of degree below three, every set
  meeting all even cycles of length at most $s$ has size
  greater than $\eta n$, for absolute $\eta>0,s\ge4$.
  Thus there are more than $\eta n/s$ vertex-disjoint
  [bounded even cycles](recursive/UNIVERSAL.md).
  In particular sufficiently large **even girth** forces
  a dyadic cycle at minimum degree three, regardless of
  odd cycles or maximum degree.
* [The diameter is $o(n)$](corridor/GROWTH.md) for dyadic-free
  connected $n$-vertex graphs that become 3-connected on
  adding at most one edge. At every center balls reaching
  a large radius $r$ have order superlinear in $r$.
  No degree bound is needed. At bounded degree every such
  large ball also has large pathwidth. See [the deletion
  version](corridor/PATHWIDTH.md) for weaker degree conditions.

These are written proofs. They give neither practical
numerical cutoffs nor a license to omit smaller orders.
The high average degree theorem of [Liu and Montgomery](https://arxiv.org/abs/2010.15802v2)
is used for the first two results. See [the transitive
discussion](transitive/README.md) for Burkhart's Cayley
graph theorems and [the even-cycle discussion](recursive/UNIVERSAL.md#relation-to-earlier-results)
for the relation to Nostos's large-girth argument. No
historical priority claim is made.

## How a power is reached

The [local theorem](corridor/README.md) starts with a
long geodesic. If nearby vertices at distance at most three
stay at uniformly bounded distance after two other vertices
are deleted, one can [choose three disjoint paths](corridor/TUBE.md)
and bound how far they double back on a suitable interval.
Use **two** paths at a time. Changing which one is unused
gives [four choices](corridor/SWITCH.md) of two-path
linkages whose total lengths obey
$$
                        c_1+c_2-c_3-c_4=2 .
$$
This identity alone would give no physical change. In two
separate blocks with the same four costs, choose options
3 and 4 or instead 1 and 2. The difference is exactly two.
Close the two paths at both ends so that their permutation
does not matter. Choosing [two of three closing positions](corridor/PLACE.md)
gets the parity right at either of two successive powers.

The [growth theorem](corridor/GROWTH.md) removes the uniform
distance hypothesis when the neighborhood of the geodesic
is small. A [stationary limit](corridor/LIMIT.md) has two
ends. Repeated small cuts would contradict the
[earlier chain theorem](../boundary036/path/README.md).
Otherwise [stationary paths](corridor/FLOW.md) allow the
same four costs at positive density. [Placement with
unbounded gaps](corridor/STATIONARY.md) requires only a
bound on total cost in a long interval.

For transitive graphs the key additional step is
[uniform splitting](recursive/README.md). In each of its
three settings deleting at most
$n\exp(-10^{-7}\sqrt{\log s})$ vertices leaves components
of order at most $s$, for sufficiently large $s$ independently
of $n$. A [joint count](recursive/BATCH.md) over expanding
pieces of comparable order pays for the full recursion.
This gives amenability in a transitive limit. [Counting
ends](transitive/ENDS.md) and [an order argument on two
paths](transitive/TWO.md) leave a 3-connected limit with
uniform detours. The even-cycle theorem separately combines
the [odd-cycle incidence forest](recursive/CYCLES.md)
and [a small connected set containing designated vertices](recursive/STEINER.md)
with the earlier [expansion construction](../boundary040/expansion/README.md).

## What minimality adds

These results use a hypothetical failure of Erdős 64.
Keep the [one-deficit minimum and its region with an actual
return](../boundary034/rotations/BRIDGE.md).

* A [single choice of comparison graph](powers/SELECTION.md)
  supports arbitrary deleted sets, the width estimate
  and [three simultaneous two-region tests](repairs/README.md).
  At any three components with two common contacts, the
  [other two ends](powers/PAIRS.md) acquire new path lengths.
  A [variant with disjoint actual regions](repairs/ACTUAL.md)
  translates comparison lengths using real exterior paths.
  [Adjacent ports](repairs/ADJACENT.md) can be eliminated
  in at most eight steps. A [minimal region](repairs/CORE.md)
  has at least seven vertices, with [additional return
  constraints](repairs/CUBIC.md) in the cubic equality case.
* On $n$ positions with disjoint passages at $L$ power
  levels, under the stated smaller-order assumption,
  [a joint parity count](levels/README.md) improves the
  $(2n-3)L$ bound when $(59L/30+13/40)n$ is smaller.
  [Flexible edges](levels/ADJACENT.md) at a level induce
  trees. [An explicit family](levels/PRIVATE.md) realizes
  $(1-o(1))nL$ private positions while satisfying even
  the pairwise numerical tests. Its degree-two subdivisions
  are essential to the scope of this negative control.

## Checked part

[Lean](../../Erdos64/BoundaryLift.lean) proves common-power
lifting and the smaller-order deficit and edge bounds for
the boundary graph. See the [independent specification](../../BoundaryChallenge.lean)
and [verification record](../../verification/research041/README.md).
These are formalizations of ingredients of previous written
arguments. The other results above are separate written
mathematics. No new computational enumeration is needed.
The [continuation record](../../docs/CONTINUATION.md#after-the-three-path-construction)
states the unresolved compatibility problem.
