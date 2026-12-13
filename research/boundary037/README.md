# Long bridges with many attachments

This packet starts at `ae54ace3cb2851d29f87edb9d45b67b071c6032f`
on `research/odd-descent`. A dyadic cycle is a simple cycle of
length $2^j$ with $j\ge2$. The results below give sufficient
conditions and restrictions on a hypothetical counterexample.
Erdős 64 remains open.

## What forces compatible routes

Let $G$ be a finite simple 3-vertex-connected graph or such a
graph with one edge deleted. Take a longest **even** cycle $C$
of length $D$. A bridge is a chord or a component off $C$ with
its attachment edges. Its span is the minimum length of a
covering arc for the attachments. For an integer $a\ge5$, call
bridges of span at most $a$ short, and all others long.

Choose any exterior component $Z$, write $R_Z$ for its contacts,
and $W$ for the vertices of $C$ touching neither $Z$ nor a short
bridge. Count vertices once. If $G$ is dyadic-free then for
absolute constants $A,c>0$,
$$
           |R_Z|\le Aa |W|+Aa^2D^{1-c/\log a}.
$$
The [proof without a degree bound](metric/UNBOUNDED.md)
allows arbitrary attachment order and arbitrary paths inside
other components. In particular, at fixed cutoff and positive
contact density, having only $o(D)$ exceptions forces a simple
dyadic cycle. In the [terminal version](metric/GAPS.md)
take $G=J-xy$ and a longest simple $x$–$y$ path, count only
internal exceptions, and use linear spans. The sharper bound
there needs no exterior return.

Here is why compatibility matters. Fix a tree joining the contacts
and select two contacts for closure. Between them change the
length on many disjoint intervals using **other** bridges.
The changes are simultaneous and leave the closing route intact.
On an even cycle, several lengthening detours may pass through
one vertex. In this case the proof uses that vertex to close
a cycle with the required residue. If all powers are missed,
group the starts by the gap where their lengths first cross a
given power. Projection onto one path in the tree makes a second
such concentration impossible at nearly uniform density.

The steps are given separately.

* [Tree distances](metric/README.md), [exact compatibility](metric/BRIDGES.md),
  [initial concentration bound](metric/CONCENTRATION.md) and
  [relative density increment](metric/GAPS.md). The compatibility
  test also works with changes **inside** the closing component
  when the stated subtrees survive the chosen closing route.
* [Local exchanges](order/LOCAL.md), [even-cycle exceptions](order/EVEN.md)
  and [classification](order/CLASSIFY.md). A [further argument](order/SIX.md)
  excludes modulus six. The unrestricted proof can also treat
  that residue directly.
* [Repeated components](order/REPEAT.md) and
  [simultaneous exclusion](metric/MANY.md). At fixed $a$,
  for $k\le c'\log D/\log\log D$ long components with contact
  trees of bounded maximum degree, at least $\Omega(D/(k+1))$
  long positions remain outside their combined contacts for
  large $D$. In particular bounded degree forces
  $\Omega(\log D/\log\log D)$ distinct long bridges, counting
  chords too. The path version of this last conclusion needs
  a short exterior return with the specified parity conditions.
* [Size of the longest even cycle](metric/ORDER.md).
  In the [one-deficit reduction](../boundary034/rotations/BRIDGE.md)
  the internal graph $H$ has an even cycle of length
  $\Omega((\log |V(H)|)^{1/4})$. This application has no
  restriction on the exterior return.

## What the contact count alone misses

The [caterpillar family](tree/EXAMPLE.md) has a linear number
of contacts with one component, cubic degrees throughout that
component, and no dyadic cycle. Many other vertices have degree
two. This refutes a proposed inference from contact count and
longestness alone. It is outside the minimum-degree-three problem.

* [Independent shortenings](tree/README.md) give equal steps
  at positive density and bounded contact-tree degree.
  [A separator and a fan](order/README.md) describe the alternative
  when independent shortenings are scarce without that bound.
* [Cyclic blocks](blocks/README.md) give a logarithmic count
  of supporting groups under the stated arm, degree and parity
  conditions. [Port spectra](blocks/SPECTRA.md) test the gcd
  and [port repairs](repair/README.md) use minimality.
* For an ordinary minimum-order counterexample, a
  [single matching](hubs/README.md) works for disjoint intervals.
  The [overlap version](hubs/OVERLAP.md) hits every interval
  of 20 positions on a path or cycle with a designated endpoint.
  This does not determine where its other ends occur.

## Formal scope

[BridgeReturns.lean](../../Erdos64/BridgeReturns.lean) and
[the independent challenge](../../BridgeChallenge.lean) cover
the return path, simple cycle and three-cycle length identity
for two disjoint paths joined by arms. Landing positions may
coincide or occur in any order. The concentration and counting
arguments above are written proofs. There is no new exhaustive
computation. See the [verification archive](../../verification/research037/README.md)
and [continuation record](../../docs/CONTINUATION.md#after-the-shared-component-bounds).
