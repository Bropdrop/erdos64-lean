# Exact powers on large blocks and the remaining short cycles

Starting revision [5314baf](https://github.com/Bropdrop/erdos64-lean/commit/5314bafa8bc1f0fee12039ccf501ec7de44afcf6).
These are written proofs, with specified finite checks. The
general Erdős–Gyárfás conjecture remains open here. No new Lean
theorem, comparison or prize claim is made.

## What forces an actual power

[Positive link density](DENSITY.md) and [closing at the small end](RETURNS.md)
prove the following theorem. Fix any $\delta>0$, any power of
two $L\ge1$ and any fixed bound on the number of links per pair.
In a finite simple graph take disjoint cycles with total length
$W>0$. If every cycle is sufficiently long and at least $\delta W$
vertex-disjoint length-$L$ paths join different cycles with their
interiors off the cycles, respecting the pair bound, there is a
simple cycle of power-of-two length at least four.

There is no upper bound on the length ratio. We orient links
toward larger cycles and use both arcs only on a single scale
of smaller cycles. A simultaneous choice of contacts keeps the
larger-side distances divisible by a fixed modulus. Two matched
returns at the end of a longest path can give a wrong residue
because the return contact lies on the long arc. Reversing the
arc choices on other turns with the same residue cancels this
error. The attainable lengths then contain an arithmetic
progression wide enough to hit a power in the required residue.

The [control](controls/README.md) shows that arbitrarily many
links **per block**, even of length one, a dyadic Hamilton ring,
and the theta relation do not suffice. A growing modulus can
still obstruct every cycle. A separate [two-turn estimate](controls/TWO_TURNS.md)
bounds the gcd on one ring under a density assumption, without
a minimum length on the blocks.

## Consequences for an actual minimum

An ordinary counterexample would give a nonempty dyadic-free
graph $B$ of smallest order $n$ with total deficit at most one.
There is no restriction on maximum degree. A block is a selected
cycle. All statements in this section refer to this minimum.

1. The [sharper forest count](forest/README.md) forces at least
   $n/155078$ disjoint links of **one** length in $\{1,2,4,8\}$
   for every inclusion-maximal packing of cycles.
2. The [local theorem](LOCAL.md) eliminates the sparse-block
   alternative of [packet 014](../boundary014/THETA.md) for a
   sufficiently large absolute cutoff. More precisely, for every
   vertex set $U$ and every maximum-cardinality cycle packing in
   $B[U]$ of minimum total length, let $Z_U$ be the vertices of
   its cycles below that cutoff. Then
   $|U|\le9000(|N_B(U)\setminus U|+|Z_U|)$.
   This replaces the earlier dichotomy with a linear supply of
   bounded cycles. It does **not** exclude the numerical range of
   every individual ring from packet 014.
3. Any maximal packing below this cutoff covers at least
   $n/9001$ vertices. One can simultaneously choose attached
   trees at its vertices with an exponential tail for subtree
   sizes. The [contact theorem](CONTACTS.md) gives an exit at
   every root except possibly one, as well as simultaneous
   matching bounds. For the optimized bounded packing
   there are at least $n/(2\cdot10^{41})$
   disjoint links of **one** length at most $2\cdot10^{11}$
   between different blocks, independently of the cutoff.
   This last length could have an odd divisor.

The [earlier attribution](../boundary011/README.md#relation-to-the-large-girth-report)
records the Nostos report on large girth and linear short-cycle
packings. The arguments here do not assume its conclusions.
No priority claim is made for the overlapping consequences.

## Cases in which short cycles suffice

* [Seven and nine](pivot/README.md) and [parallel contacts at nine](pivot/GIRTH9.md)
  prove the conjectured conclusion with total deficit at most one
  for graphs with a spanning $k$-cycle factor and girth at least
  $k$, for $k=7,9$. High degrees are allowed.
* [Mixed triangles and pentagons](mixed/README.md) suffice when
  distinct blocks are joined by a matching covering all but at
  most one corner, there is at most one link per block pair,
  and no link joins two triangles. [Alternating blocks](QUOTIENT.md#exact-boundary-case-with-shared-contacts)
  also allow shared contacts under the stated coverage condition.
* [Bounded mixtures](QUOTIENT.md) give a dyadic cycle or a bounded
  projected cycle for blocks of lengths five through any fixed
  bound with direct links at every corner. A more general version
  permits variable link lengths under a path inequality. A short
  projected cycle is only a necessary interaction in a failure.

## Continuation

It would suffice to prove that a one-deficit minimum cannot
contain **any** cycle below the absolute cutoff in the local
theorem. Equivalently for this strategy, one may contradict the
forced short-cycle structure as a whole. Excluding just the
spanning factors above would leave graphs without such factors.

A concrete sufficient target is to find, for some permitted
choice of short blocks and parents, a cyclic list of distinct
root trees with distinct connecting edges and total
$$
          \#\text{edges}+\sum_i \operatorname{dist}_{T_i}(x_i,y_i)
                         =2^k,\qquad k\ge2 .
$$
The contacts $x_i,y_i$ are the endpoints in tree $i$ of the two
incident edges. The unique tree paths then give a simple cycle.
The [exact lift](../boundary010/heptagon/ANCHORS.md#many-short-links-and-their-exact-lifting-rule)
includes two trees joined twice. Replacing each distance by the
sum of depths is invalid if the two paths to the root overlap.

One next step is to strengthen the [separator estimate](CONTACTS.md#opening-a-dyadic-path-through-a-separated-component)
to return compatible powers through many regions at once. The
proof currently gives a choice of power separately per component.
The [bounded mixture proof](QUOTIENT.md) needs control over
departure distances as well as a way past short projected cycles.
Neither criterion follows just from the count of disjoint links.

## Verification

Run from the repository root with Python 3.

    python3 evidence/replay_boundary015.py --output /tmp/boundary015.json

The four checks exhaust the stated forest shapes, mixed turn
suffixes, pivot comparisons, and additional nonagon cases. Their
coverage arguments accompany the scripts. The replay hashes the
written arguments too. It does not verify those arguments in a
proof assistant. The [packet 014 replay](../../verification/research014/README.md)
covers the earlier exchange enumeration and base recursion. The
[formal archive](../../verification/research013/README.md)
covers the earlier Lean results.
