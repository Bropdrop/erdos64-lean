# Exact corridor packing through obstructed three-contact pentagons

15 December 2026. Restricted written result with a small standard-library
checker. This note is not a proof of Erdős–Gyárfás, is not Lean-formalized,
and has not received external review.

## Dependencies and conventions

The exact charged turn spectra and mixed lifting criterion are inherited
from PR #43, commit `3bc143d8a6949a85d3e84adeab33cd21517aea89`,
`research/mixed_turn_spectrum/README.md`. The compatible-corridor density
theorem and vertex-disjointness of exceptional C circuits are inherited
from PR #44, commit `141c228e8e88a4e2d41860633adc46faa9d54417`,
`research/disjoint_c_exceptions/README.md`, Sections 1–3. Their written
and finite-computation evidence status is unchanged; the checker here
does not re-prove their all-order arithmetic or the local Yeo theorem.

Use disjoint induced pentagons and theta(2,3,3) blocks in a finite simple
cubic graph with no simple cycle of length a power of two. A theta has
paths `u-a-v`, `u-b-c-v`, `u-d-e-v`. Every degree-two block port has
one external link. The host may also have `r` vertices outside the
selected blocks. Let `p` and `t` be the numbers of pentagons and thetas,
and let `q` count direct theta–theta links. At most two links join any
pentagon to one theta, and at most one link joins two pentagons: these
are the inherited local digon exclusions.

A pentagon has `i` theta-facing ports when exactly `i` of its external
links go to theta blocks. Write `p_i` for their counts. Call a pentagon
**admissible** if two adjacent ports face distinct theta blocks; it then
provides a one-pentagon E corridor. Let `g_2` and `g_3` count admissible
pentagons with two and three theta-facing ports. All pentagons with four
or five theta-facing ports are admissible, as proved in PR #44.

A **bad-three pentagon** has three theta-facing ports and is not
admissible. Let `b=p_3-g_3`. Let `B` be the simple graph whose vertices
are these bad-three pentagons and whose edges are the actual links
between them. Each vertex of `B` has degree at most two. Let `o(B)`
count its components of odd order, including isolated vertices. Empty
graphs have zero components and zero matching number.

## 1. The exact local obstruction and its repair

**Lemma.** Up to a dihedral relabeling of a bad-three pentagon, its
theta-facing ports are `0,1,3` in cyclic order `0,1,2,3,4`. Ports `0,1`
face one theta `X`, and port `3` faces a different theta `Y`. Each
remaining port, `2` or `4`, has an adjacent theta-facing port for each
of `X,Y`.

**Proof.** Three selected vertices on a pentagon induce either a
three-vertex path or one edge and an isolated vertex. In the first
case, failure of an adjacent pair with distinct theta neighbors forces
all three ports to face the same theta, contradicting the at-most-two
link restriction. In the second case the adjacent pair must face the
same theta `X`, and the isolated port must face a different theta `Y`.
Normalize the selected set to `0,1,3`. Port `2` is adjacent to `1,3`,
and port `4` is adjacent to `0,3`, proving the final assertion. QED.

**Corollary.** A link between two bad-three pentagons supplies a
two-pentagon corridor with distinct theta endpoints and two E turns.

At each end of the link the preceding lemma gives two distinct possible
theta endpoints. Choose an endpoint on one side and a different endpoint
on the other. Use the adjacent internal pentagon edge at both ends.
The resulting block path is theta–pentagon–pentagon–theta, with distinct
theta endpoints and `e=2,f=0`.

Choose one E corridor through each admissible pentagon, and one of these
two-E corridors for each edge in a maximum matching of `B`. Their
internal pentagon sets are pairwise disjoint, and their theta contact
ports are distinct because external links form a matching on block
ports. Consequently they satisfy precisely the compatibility hypotheses
of PR #44, Section 3. There are

    s = g_2+g_3+p_4+p_5 + nu(B)

such corridors. Since every component of a graph of maximum degree two
is a path or a cycle,

    nu(B) = (b-o(B))/2.

This is an exact matching formula, not an asymptotic estimate.

## 2. A count-sensitive global inequality

Suppress the selected corridors and include all direct theta links.
Let `h` be the number of components of this effective theta multigraph,
including isolated theta vertices (`h=0` when `t=0`). The inherited
corridor theorem gives

    q+s <= 2(t-h)+floor(t/5).

Let `x=sum_i i*p_i` count theta–pentagon links, and let `y` count links
from theta blocks to the `r` other vertices. Cubicity gives
`5t=2q+x+y`. Substitution yields

    t+4h-2 floor(t/5) <= x+y-2s.

The packing formula gives the exact identity

    x-2s = 2p+p_5-g_3-2p_0-p_1-2g_2+o(B).

Therefore

    t+4h-2 floor(t/5)
      <= 2p+p_5-g_3-2p_0-p_1-2g_2+o(B)+y
      <= 2p+p_5-g_3-2p_0-p_1-2g_2+o(B)+3r.             (1)

The identity can also be read by contributions: a zero-contact pentagon
contributes 0; a one-contact pentagon 1; an inadmissible two-contact
pentagon 2; an admissible two-contact pentagon 0; an admissible
three-contact pentagon 1; a four-contact pentagon 2; and a five-contact
pentagon 3. The bad-three components contribute `2b+o(B)` together.

Since `o(B)<=b`, this never weakens PR #44's upper estimate `3p+3r`.
It gives strict savings whenever the actual contact distribution or
bad-three component structure does so. It does not improve the uniform
coefficient in the regime consisting entirely of five-contact pentagons.

## 3. The all-bad-three spanning case

Assume now that the selected blocks span the host (`r=0`) and every
pentagon is bad-three. Each pentagon has exactly two links to other
pentagons, so `B` is a disjoint union of simple cycles, each of order at
least three. Thus `nu(B)>=p/3`. With `s=nu(B)`, the preceding argument
gives the exact floor inequality

    7p >= 3t+12h-6 floor(t/5),                          (2)

and, in particular,

    35p >= 9t+60h.

If these blocks are the complete pentagon-edge components, write `H`
for the edges on no pentagon. The inherited cluster decomposition gives
`n=5p+7t` and `|H|=n/2-t`. Equivalently, in this special spanning case
the only eligible edges are the external links, and there are
`|H|=5(p+t)/2` of them. Multiplying (2) by five and simplifying gives

    29|H| >= 11n+30h+3(t mod 5),

hence

    |H| >= ceil((11n+30h+3(t mod 5))/29)
        >= ceil(11n/29).

The coefficient `11/29` is larger than `3/8`, but the additional
all-bad-three and spanning hypotheses are essential to this conclusion.
No sharpness claim or improved matching-size theorem is asserted.

## 4. Reproduction and limits

Run the adjacent `verify_bad_three_and_balance_control.py`. It checks
all three-port neighbor assignments with at most two links to a theta,
the exact obstructed pattern and its endpoint options, and the component
matching formula on paths and cycles through order 12. It also verifies
the separate K6 control in `SATURATED_BALANCE_CONTROL.md`. Its JSON
receipt records the exact counts and a verifier SHA256.

The proofs of the local classification, matching formula, and algebra
above establish the unbounded statements. The finite tests are a small
independent arithmetic/local-combinatorics check. The result does not
force a compatible balanced quotient cycle in every spanning mixed
assembly, does not remove the all-scale dyadic-free hypothesis from the
corridor theorem, and does not solve the unrestricted conjecture.
