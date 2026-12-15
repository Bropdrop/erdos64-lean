# Independent review: K4,4 square-and-octagon rigidity

15 December 2026. Reviewed by the independent-math agent. This is an internal
mathematical and computational audit, not external peer review or a Lean proof.

## Accepted statement

If every edge of K4,4 has a positive integer weight, and the weight sum on
every simple four-cycle and every simple eight-cycle is a power of two,
then all sixteen weights are equal to the same nonnegative integral power
of two.

This is an unlimited-weight statement. The finite sign calculation below is
a complete classification after normalization, not a search up to a weight
cap. It does not prove that an arbitrary graph contains a topological model
with the stipulated lifting property, and therefore does not solve the
Erdős–Gyárfás conjecture. A topological K4,4 has degree-four branch vertices
and cannot occur in a subcubic graph; this matters when applying the result
to the primitive cubic obstruction.

## 1. Complementary Hamilton cycles give at most two values

There are 72 undirected Hamilton cycles in K4,4. The complement of each
Hamilton cycle within the sixteen edges is another Hamilton cycle. The
audit independently verified both statements by considering every eight-edge
subset, checking degree two at all eight vertices, and checking connectivity.

Let `E` be the sum of all edge weights. For every Hamilton cycle, its weight
and its complement's weight are positive powers of two summing to `E`.
A fixed number has at most one unordered expression as a sum of two powers
of two: distinct summands are its two nonzero binary digits; equal summands
give a single binary digit. Hence all Hamilton weights are either equal or
take exactly two values `m<M`, with `m+M=E`.

No asserted ratio bound between `m` and `M` is needed.

## 2. Gauge reduction and the exact finite lemma

For a weight matrix `W`, define its 3-by-3 gauge

    Z_ij = W_ij - W_i3 - W_3j + W_33,  0<=i,j<3.

For a Hamilton incidence matrix `H`, every row and column of `2H-J` sums
to zero. Eliminating the last row and column therefore gives the exact identity

    <(2H-J)_(3 by 3), Z> = 2 weight(H)-E.

The 72 coefficient rows on the left span all nine gauge coordinates.
Thus if all Hamilton weights are equal, the gauge is zero and
`W_ij=u_i+v_j` for suitable real row and column potentials.

In the two-value case, dividing `Z` by `M-m` makes all 72 inner products
equal to plus or minus one. Choose nine independent coefficient rows.
Every solution is uniquely determined by its nine signs on these rows.
Consequently checking all 512 sign choices is exhaustive over real weights.
Exact rational arithmetic is sufficient because the coefficient matrix and
right-hand sides are integral.

The complete set of solutions is the plus/minus gauge of a single edge
indicator. Explicitly, the nine gauge coordinates form one of the following:
a signed unit coordinate, a signed row indicator, a signed column indicator,
or a signed all-ones matrix. There are `2*(9+3+3+1)=32` distinct gauges.
It follows that, after permuting rows and columns,

    W_ij = u_i+v_j+delta*1_(i=j=0).

Here `delta` may have either sign. Positivity is required only for the actual
weights, not separately for the row or column potentials.

## 3. Independent implementation and result

The audit script `audit_k44_two_levels.py` imports none of the construction
agent's verifier. It uses all `binomial(16,8)=12,870` edge subsets, rather than
the construction agent's permutation description of cycles. It selects and
inverts its coefficient basis with separate exact rational elimination code.

Results:

| Check | Result |
| --- | ---: |
| Eight-edge subsets inspected | 12,870 |
| Connected 2-factors | 72 |
| Hamilton cycles with Hamilton complements | 72 |
| Gauge rank | 9 |
| Exact determinant of chosen basis | 256 |
| Normalized basis sign choices | 512 |
| Accepted gauges | 32 |
| Agreement with all signed single-edge gauges | exact |
| Agreement with construction agent's saved gauge set | exact |

The choice of basis happens to be the negative of the construction agent's
basis because the cycle orders run oppositely. This does not affect the
independence of the cycle-generation and verification implementations.
The full receipt, basis, and script hash are in `k44_independent_audit.json`.

## 4. The positive-weight finishing argument

Write `h=2(sum_i u_i+sum_j v_j)`. The Hamilton weights in the spike form are
`h` and `h+delta`; both are positive powers of two, because Hamilton cycles
exist both using and avoiding the distinguished edge.

Partition rows into `{0,i}` and its two-row complement, and columns into
`{0,j}` and its two-column complement. Let `A,B,C,D` be the four resulting
rectangle sums, with `A` containing the distinguished edge. Each is the
positive weight of a four-cycle. Direct summation in the spike form gives

    A+D = h+delta,    B+C = h.

A sum of two positive powers of two is a power of two only when the two
summands are equal. Therefore

    A=D=(h+delta)/2,    B=C=h/2.

Varying the ordinary indices `i,j` shows that all ordinary row potentials
are equal and all ordinary column potentials are equal. Write `x>0` for an
ordinary-row/ordinary-column weight, `y>0` for a distinguished-row/ordinary-
column weight, and `z>0` for an ordinary-row/distinguished-column weight.
The equation `B=C` gives `y=z`. The other equations give

    h+delta=8x,    h=4(x+y),    delta=4(x-y).

The corner weight is `2y-x+delta=3x-2y`, which is strictly positive. Thus

    1/2 < h/(h+delta) = (x+y)/(2x) < 5/4.

This ratio is itself an integral power of two (possibly with negative
exponent), so it equals one. Hence `y=x` and `delta=0`; all weights are equal.
The equal-Hamilton-weight case is covered by the same argument with
`delta=0` from the outset. Finally, a four-cycle has weight `4x`, so integral
positivity forces `x=2^j` for an integer `j>=0`.

The normalized finite lemma, the gauge reconstruction, and this finishing
argument are all accepted. No unsupported extrapolation from a finite weight
grid is used in this theorem.
