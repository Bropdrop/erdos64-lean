# Variable dyadic factors already occur on a primitive cubic quotient

15 December 2026. Explicit all-scale construction and exact finite controls.
Independently checked by the next-review agent. No existence assertion for a
model inside a hypothetical counterexample is made.

## The construction

Let Q be K4, with vertices in cyclic order 0,1,2,3. Fix an integer power of two
r >= 1. Give the four edges of the square 0-1-2-3-0 weight r, and give its
diagonals the weights

\[
 w(02)=4r,\qquad w(13)=10r.
\]

The complete simple-cycle calculation is:

| Quotient cycles | Unweighted length | Expanded length | Multiplicative factor |
|---|---:|---:|---:|
| 0120 and 0230 | 3 | 6r | 2r |
| 0130 and 1231 | 3 | 12r | 4r |
| 01230 | 4 | 4r | r |
| The other two Hamilton cycles | 4 | 16r | 4r |

These are all seven simple cycles of K4. Every factor in the last column is
a power of two. Thus **every simple quotient cycle individually lifts by a
dyadic multiplicative factor**, although the factor varies across cycles and
the edge weights are unequal.

The quotient is cubic and 3-edge-connected. In particular its nonbridge series
classes are all singletons: no two edges have identical membership in every
simple cycle. It has one cyclic component. A fixed component factor would
force equal weights on all six edges, which the displayed construction violates.

Therefore variable per-cycle dyadic scaling does not imply fixed-component
scaling, even for a 3-edge-connected cubic quotient. This strengthens the
earlier theta-based warning in
[packet 094](https://github.com/Bropdrop/erdos64-lean/blob/47f7836dd39d43b32930b29c8e504561e4eb59b4/research/independent094/PACKET094.md):
the phenomenon does not depend on degree-two vertices or nonsingleton series
classes in the quotient. Packet 094's fixed-factor characterization remains
valid; the construction concerns the wider variable-factor condition.

## Exact expansion and limitations

Replace each edge by a path of its assigned positive integer length, with all
interiors mutually disjoint. The host is a simple subdivision with

\[
 |V|=4+\sum_e(w(e)-1)=18r-2,\qquad |E|=18r.
\]

Its complete cycle-length multiset is

\[
 \{4r,6r,6r,12r,12r,16r,16r\}.
\]

In particular it contains dyadic cycles of lengths 4r and 16r. It is not an
Erdős–Gyárfás counterexample. An actual topological model of this form in a
graph would directly certify a forbidden dyadic cycle. The construction does
not show that an arbitrary minimum counterexample must contain such a model.

The useful conclusion is about proof strategy: fixed-component balancing is
not the whole class of exact dyadic-preserving expansions, including within
primitive cubic quotients. Rejecting a model because its edge lengths fail
the fixed-factor test does not reject every possible exact lifting scheme.

## Reproducible checks

`variable_k4.py` independently enumerates all seven quotient cycles and the
actual cycles of the subdivided hosts at r=1,2,4,8. Their orders are 16,34,70,
and142. The actual cycle multisets agree with the exact weighted multisets.
The checker also confirms that deleting any two quotient edges leaves it
connected and that all six cycle-membership signatures are distinct.

As a bounded additional check, all 1,000,000 labelled edge-weight assignments
in {1,...,10}^6 were tested. Exactly ten satisfy the variable-factor condition:
four uniform assignments and six labelled versions of the nonuniform r=1
example. This is not an unbounded classification of all possible weights.

Run from the repository root:

```sh
python3 -I research/contraction_next_20261215/scaling/variable_k4.py
```

The complete receipt is `variable_k4.json`. The infinite-family statement is
proved by the seven-cycle table; it does not rely on the bounded search.
