# Choosing both contacts and combining length changes

This packet starts at `d75f1df11713adf9749280a8b59625d5a498e9dd`
on `research/odd-descent`. A dyadic cycle is simple of length
$2^j$ for $j\ge2$. Erdős 64 remains open.

## From contact edges to complete paths

Suppose the conjecture fails. Take a [one-deficit minimum
and its subgraph $H$ with an actual return](../boundary034/rotations/BRIDGE.md).
Packet 038 gave many disjoint contact edges on distinct
long bridges. The second ends of complete paths might all
have been confined to a small set. This packet removes that
alternative **in a single selected region**, which may be
smaller than $H$.

1. The [subgraph argument](minimum/README.md) shows that
   every nonempty vertex-proper subgraph of $H$ has total
   degree deficit at least three. A component with just one
   private contact $x$ outside a set $T$ usually supplies a
   power-length path on $T$. In the exceptional case it has
   exactly two edges to $T$ and one or two to $x$. Its three
   deficient vertices supply [individual path spectra](minimum/SPECTRA.md)
   and the repairs force three shifts of powers. The powers
   need not be equal.
2. [Pass to a smaller region](pairs/REDUCTION.md) if a
   power-length path fails. Keep the real exterior tree
   and its three actual return costs. One minimization gives
   a dyadic-free $K=J-e$ with $J$ 3-connected, possibly
   $K=H$. In this $K$ the power path exists **for every**
   host path or cycle on at least four vertices and every
   $T$, excluding components containing an end of $e$.
3. For $\ell$ the longest simple path length in $K$, an
   [integral flow](pairs/PACKING.md) assigns **two different
   contacts per component simultaneously** with each
   position used at most $32\lfloor\log_2\ell\rfloor$ times,
   apart from the same two possible exceptions. On every
   longest even cycle of sufficiently large length $n$,
   every maximal packing of disjoint complete paths on
   different long bridges has size greater than
   $\lfloor n^{c/\log a}\rfloor/3$, uniformly for
   $5\le a\le\exp(b(\log n)^{1/3})$. Here $b,c>0$ are
   absolute and long means attachment span greater than $a$.
   The bound allows chords and arbitrary vertex degrees.

We have no bound from below on the size of the selected
region in terms of the original minimum. A power-length
path in a comparison graph need not itself lift with its
length intact.

## Putting many changes on one cycle

[One common cyclic order](pairs/RUN.md) handles $r$ separate
components of order at least two, each joined by exactly three
edges to three positions on a cycle, with two designated
positions disjoint across members. The third positions
may coincide. There is a single arrangement with
$s\ge(r/48)^{1/8}$ independently variable passages. In
particular we obtain $\lfloor(s-1)/2\rfloor+1$ consecutive
**even** simple cycle lengths, including in the original
one-deficit minimum. This uses the known
[admissible path theorem](minimum/SPACING.md) of Chiba,
Ota and Yamashita. The argument treats arbitrary nesting by
closing at a shared third contact or choosing an odd number
of equally ordered crossing pairs. A [24-cycle control](pairs/RUN.md#why-the-incidence-condition-matters)
shows why a route can spend the third contact when incidence
is unrestricted.

[Placement](pairs/PLACEMENT.md) gives a sufficient test for
hitting a power. For example, if each of $s\ge2q-1$ passage
spectra has width at most the positive integer $q$, then
every integer between the minimum and maximum cycle lengths
apart from the outer $q(2q-1)$ on each side is attained.
Both extremes refer to this same arrangement.

[Direct attachments from odd cycles](pairs/ODD.md) give a
second application. In **any** dyadic-free graph, $R$
disjoint outside cycles of a fixed odd length $k$ attached
vertex by vertex to a common cycle yield a run of consecutive
simple cycle lengths of width $\Omega_k(R^{1/(4k+6)})$ if
vertices at distance $(k-1)/2$ on each outside cycle have
distinct assigned contacts. This condition is automatic
for triangles and pentagons. The proof permits other edges
and coincidences between the different cycles' contacts.

## Further results outside the selected region

* [Cycle packing](distributed/README.md) in the settings of
  packet 038 gives $\Omega(m/\log(2+m))$ disjoint simple
  cycles, $m=\lfloor n^{c/\log a}\rfloor$, even if second
  contacts collide. See also the [expansion and cut tests](distributed/CUT.md),
  the [separator allowing repeated components](distributed/REPEATED.md)
  and the [order or close-pair alternative](distributed/BALLS.md).
* For three distinct contacts, a [four-route identity](routes/FOUR.md)
  gives the [ordered triple estimate](routes/README.md)
  $O(n\exp(-c\sqrt{\log n}))$ with arbitrary internal lengths
  under the stated attachment and order hypotheses. There
  is also a [coverage theorem for disjoint spans](routes/DISJOINT.md).
* [Close inactive positions](chords/README.md), [separate
  exits](chords/DISTINCT.md) and [chord corrections](chords/ENCLOSURE.md)
  lead to a [treewidth estimate](chords/WIDTH.md). Linear
  treewidth in the specified graph of short routes forces a
  single matching with two long edges at each of polynomially
  many close pairs at fixed cutoff.

## Proof status and next question

[`Erdos64.collapse_contacts`](../../Erdos64/CollapseContacts.lean)
is the new Lean theorem. In a dyadic-free finite simple
graph $G$ assume the one-deficit bound below its order.
Let $C,T$ be disjoint vertex sets with $|C|+2\le|G|$.
Count edges inside $C$ and from $C$ to $T$ when computing
degree on $C$. With at least three edges to $T$ and total
shortfall at most one on $C$, there is a simple path of
length $2^j$, $j\ge1$, between distinct vertices of $T$
with interior in $C$. Two incidences at one vertex can
already give length two. Otherwise a new hub preserves the
counted degrees, and a forced cycle through the hub opens
to the required path. Reattachment checks simplicity and
the endpoints cannot agree by dyadic exclusion.

See the [independent specification](../../CollapseChallenge.lean)
and [verification archive](../../verification/research039/README.md).
The structural and ordering results are written proofs,
outside this formal claim. No new computational enumeration
or historical priority claim is made.

The [continuation](../../docs/CONTINUATION.md#after-choosing-both-contacts)
asks which choices force the range to reach a power, especially
when chords, singletons or higher incidences dominate. Even
a long interval of even lengths can miss all powers of two.
