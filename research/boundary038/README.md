# Disjoint contact edges on different long bridges

This packet continues from `29c0664ed5cba84aa533fee9826fba882f214e1f`
on `research/odd-descent`. A dyadic cycle is a simple cycle of
length $2^k$ with $k\ge2$. The general conjecture remains open.

## Main result

Let $G$ be a finite simple 3-connected graph or one with an
edge deleted. Suppose $G$ has no simple dyadic cycle. Take
**any longest even cycle** $P$, with $n$ vertices. A bridge
is a chord or a component off $P$ together with its attachment
edges. Its span is the length of a shortest arc containing all
attachments. At cutoff $a$ call a bridge long if its span is
greater than $a$.

There are absolute $b,c>0$ such that for sufficiently large $n$
and every integer $5\le a\le\exp(b(\log n)^{1/3})$ there is a
matching of size at least
$$
                          \left\lfloor
                        \frac{n^{c/\log a}}{2}
                          \right\rfloor
$$
consisting of long chords or attachment edges of long components,
**all from distinct bridges**. No upper bound on degree is
needed. The matching may depend on $a$. At a fixed cutoff
this gives a positive power of $n$, improving the earlier
[bounded-degree count](../boundary037/metric/MANY.md).

The [quantitative theorem](metric/CONSEQUENCES.md) includes
a version for longest terminal paths with an actual short return
under explicit parity conditions. Local versions need only the
stated lower bound on long contacts. The
[order estimate](../boundary037/metric/ORDER.md) explains the
even-cycle application to the one-deficit reduction without
assuming any short exterior return.

## Why close contacts matter

For $t$ disjoint connected sets outside $P$, consider disjoint
arcs of one or two edges whose first and last vertices have
neighbors in **different** sets. Two occurrences of the same
ordered pair with the same parity bit would allow a switch.
Connect the two starts in their common set and do the same
for the ends. Reverse the segment between the two arcs.
The result is one even simple cycle, with at least four edges
added and at most four removed. A strict gain is impossible.
In equality the two removed arcs and the two new paths form
an eight-cycle.

Thus at most $2t(t-1)$ such intervals occur without an
eight-cycle. This [Lean theorem](../../Erdos64/MixedIntervals.lean)
uses no minimum degree or four-cycle exclusion. The
[written extension](hubs/CLASSIFY.md) gives a common marking
for all local changes. The [four-interval proof](local/GRID.md)
uses exclusion through length 16 to give $16t^{5/3}$.
[Eight intervals](hubs/DENSITY.md) and exclusion through 32
give $88t^{3/2}$ on longest even cycles and $44t^{3/2}$ on
longest terminal paths. The [arm version](minimum/README.md)
handles longer intervals with disjoint arms and explains the
additional role of minimality when the lengths tie.

## From local changes to a matching

* [Simultaneous concentration](metric/UNION.md) lets the
  closing path use any one of many connected exterior sets.
  A single set of exceptional positions is discarded. The
  remaining local changes avoid every reserved set.
* [Vertex coverage](metric/MATCHING.md) also treats chords
  to specified vertices of $P$. It gives the path result
  and a preliminary bound on even cycles.
* [The run argument](local/RUN.md) shows that after marking
  few exceptions, at most 16 consecutive positions can
  rely on just the specified vertices and components.
  It uses the forced common vertex for short interfering
  paths and four-edge paths from that vertex to the cycle.
* [Endpoint corrections](metric/ENDPOINTS.md) remove the
  exceptional term in the even-cycle matching argument.
  The key is to use a shortest eligible chord in a block
  to change the residue at **either end** of a closing
  segment. This gives the right residue for a power of two.
  Independent intervening blocks then supply the exact saving.
* [The final count](metric/CONSEQUENCES.md) shows that
  the endpoints and used components of a small maximal
  matching cannot cover all the long contacts. It also
  gives [a full-path alternative](metric/CONSEQUENCES.md#extending-to-full-paths).

Independently, [balls outside a segment](distributed/README.md)
can use other parts of the original cycle and arbitrary chords.
Bounds on their contacts imply [sparse cuts](distributed/CUT.md)
and [a treewidth bound](distributed/WIDTH.md) when few positions
without short bridges occur close together.

## Verification and limit

[Five checked statements](../../CrossingChallenge.lean) concern
the two complementary simple cycles, paths in connected sets,
a parity-preserving switch and the quadratic packing bound.
The independent statement placeholders are excluded from
solution dependencies. The asymptotic bounds and the matching
theorem are written proofs. There is no new computer enumeration.
See the [verification record](../../verification/research038/README.md).

A matching selects one edge per bridge. An exterior path
needs a second contact. The common-pair alternative can still
interfere with this choice. Even vertex-disjoint returns do
not yet force their attainable lengths to include a power
of two. See the [continuation record](../../docs/CONTINUATION.md#after-the-distinct-bridge-matching).
