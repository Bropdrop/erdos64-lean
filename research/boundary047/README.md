# Primitive cores, their local structure and the exterior test

Starting point [99ba600](https://github.com/Bropdrop/erdos64-lean/commit/99ba600653b16c19eb277d085039e8b78fb948c8)
on `research/odd-descent`. A dyadic cycle is a simple cycle of
length $2^k$ with $k\ge2$. A primitive cubic graph here is finite,
simple, 3-connected, cubic and has no three-edge cut except one
isolating a vertex. The full conjecture remains open.

## Direct results on primitive graphs

* **Local theorem.** For an induced region $Q[U]$ in a primitive
  cubic graph, let $b$ count edges leaving $U$. If the region is
  planar or of treewidth at most five, $|U|>Cb$ forces a dyadic
  cycle in the region of length at most $W$ for absolute $C,W$.
  The [proof](primitive/PATCHES.md) decomposes a region along
  separators, then removes paths crossing many separators at once.
  The constants are non-effective. The whole graph can have
  arbitrary genus and treewidth.
* **All singletons.** In a sufficiently large surviving $Q$ or
  $Q-v$, disjoint bounded connected induced regions cover any
  prescribed fraction below one. Every one is **both nonplanar
  and of treewidth at least six**. They have arbitrarily small
  prescribed upper bounds on the ratio of outgoing edges to
  order, and can be required to [nest and branch](primitive/PATCHES.md#branching-at-arbitrarily-many-fixed-scales)
  to any fixed depth. These conclusions concern graphs avoiding
  every dyadic length.
* **All seven regions.** Use the actual [seven substitutions](../boundary046/obstruction/README.md#seven-exact-regions),
  optionally omitting one site. There are absolute $N,W$ and
  $\delta,\eta>0$ such that at primitive cubic core order
  $n\ge N$ and Euler genus at most $\delta n$, the expansion
  contains at least $\eta n$ vertex-disjoint dyadic cycles
  of length at most $W$. This includes nonplanar substitutions.
  See the [surface argument](surface/README.md), [strict charge
  inequality](surface/STRICT.md) and [extension](surface/SEVEN.md).
  There is also a [local planar version](primitive/PATCHES.md#allowing-substitutions-in-the-planar-assertion).
  In applying these statements to packet 046 it is the size and
  genus of the selected cubic core that matter.
* **Full two-deficit minimum.** Minimize order among all nonempty
  dyadic-free graphs of total degree deficit at most two, then
  minimize edges. In this stronger minimum $H$, every vertex is on
  a $(P+2)$-cycle. If $H$ is triangle-free, the cycles of lengths
  $P+2,R+4$ together cover at least $(6n-4)/5$ edges, even at
  [unbounded degree](primitive/GENERAL.md). Here $n=|H|$ and $P,R$
  are powers of two at least four. If the completion is primitive
  and $H$ has $t$ triangles the lower bound is $(6n-4-t)/5$.
  [Two-end surgery](primitive/README.md) also forces disjoint
  linkages and gives turn counts. These arguments apply at every
  order, including in high genus. Minimality over all smaller
  graphs is essential.

## Other completed cases and tests

1. A [finite induction](tree/README.md) proves **4, 8, 16 or 32**
   at treewidth at most four and **4, 8 or 16** at treewidth at
   most five without triangles. Both results apply to all nonempty
   simple graphs of minimum degree at least three, at every order.
   The earlier [width-four control](../boundary042/tree/README.md#sharpness-at-the-next-width-and-at-two-units-of-deficit)
   shows why 32 matters.
2. The [marked reduction](plane/README.md) handles mixed triangles
   in the irregular case. Its core has no triangles, and marked
   edges represent incidences lost at hubs. There are [exact
   adjacent-face tests](plane/ADJACENT.md), [special angles](angles/README.md)
   and [pentagon restrictions](plane/PENTAGON.md). In the plane
   case [small faces](angles/SMALL.md) satisfy a [distance bound](angles/DISTANCE.md)
   of seven in the dual from the root faces or vertices of degree
   at least seven. The case of general marked patches remains open.
3. For an [eight-vertex shore](shore/README.md), simultaneous
   exterior returns constrain one another. Preserving all three
   minimum passage lengths in a replacement requires at least
   eight internal vertices, with a unique equality case. The
   17-vertex control has five degree-two vertices.
4. [Lean](../../Erdos64/ExteriorTest.lean) proves the simultaneous
   tests, the equivalence with a crossing simple cycle given an
   exact inside spectrum, the shortening exclusions, and the exact
   spectrum and safety result for the concrete eight-vertex graph.
   See the [independent statement](../../ExteriorTestChallenge.lean).
   The structural arguments above are written mathematics, with
   finite computations checked outside Lean.

## Verification and scope

Run `python3 evidence/replay_boundary047.py` with Python 3.10+
and a C++20 compiler. It regenerates both inductive closures,
the surface and marked-face calculations, the pentagon check,
the shore control and the three short local checks in the proofs.
No solver output is trusted. See the [revision record](../../verification/research047/README.md)
and the [remaining proposition](../../docs/CONTINUATION.md#after-the-width-four-result).

The proofs continue [packet 046](../boundary046/README.md) and
its attribution record. They rely as indicated on the results cited
there and in the [path arguments](../boundary044/README.md),
including Sanders's Tutte path theorem for the planar layers.
No mathematical priority claim is made. No claim about the
cutoff in the local theorem is inferred from a finite search.
