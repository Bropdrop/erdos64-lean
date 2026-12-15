# Independent review of matching chords and maximum-matching controls

15 December 2026. Read-only mathematical audit by the independent-math agent.
The proof, verifier source, and saved execution receipt were read. The root
had independently replayed the verifier successfully; this review does not
claim a further separate implementation or a Lean check.

**Verdict: accepted. No mathematical gap found in the stated scope.**

## Exact chord splitting

The matching signature retains both selected cycle edges and selected chords.
With a matching, no other selected edge can identify two cycle vertices.
The absence of a triangle through a selected edge, together with C4-freeness
(already implied by dyadic freeness), also prevents parallel-edge issues in
the matching quotient.

For a witness cycle and an unselected matching chord, its two chord cycles
are actual simple cycles. Their other matching-chord sets are disjoint
subsets of the original chord set: the two cycles share only the chord's
endpoints, which cannot meet any other matching edge. Thus both descendants
remain simple after the chord is added to the contraction set.

The lengths `q_i=l_i-s_i` satisfy `q_1+q_2=P` and `q_i>=3`. Both are dyadic
exactly when they are equal to `P/2`. The note correctly distinguishes this
from the weaker condition that at least one is dyadic; `4+12=16` is a valid
unbalanced example. A dyadic descendant is an exact lower-scale witness:
its selected-edge count is positive and strictly less than its new dyadic
base, because equality would make the original chord cycle dyadic.

The balanced-transition binomial formula accounts for all cycle-edge choices,
forces all matching chords to remain unselected, and leaves the other matching
coordinates free. The more general union count correctly subtracts the
balanced overlap once. No unsupported implication from one dyadic summand
to two is used.

## Maximum matching and complete compatible coverage

For the C5-chain control, the closing path is a whole path of internal
degree-two vertices. A cycle using any of its edges must use the whole
closing path and traverse the entire chain. It chooses one of the two arcs
in each gadget. Every other cycle is a single local C5. Consequently the
complete cycle spectrum is exactly

    {5} union {P+1,...,P+r+1}.

Since `r+1<P`, the graph avoids every dyadic cycle, not just a finite list.
Its minimum degree is two, so this is consistent with the conjecture.

The edges lying on no pentagon are exactly the t-edge closing path and the
`r-1` connector edges. Those components have disjoint vertex sets. The
maximum matching number is therefore

    ceil(t/2)+(r-1)=r+1.

Every outer cycle contains every edge of this subgraph F. Hence every maximum
F-matching has no chord on any outer cycle. For a nonempty selected subset
of size `k`, choosing `k-1` long gadget arcs gives an outer cycle of length
`P+k`. Contracting precisely those selected matching edges gives a simple
P-cycle. This proves all-subset coverage with exact compatibility for any
maximum F-matching, not just for the displayed certificate matching.

The order, size, and deficit identities are correct:

    N=5r+t-1,  |E|=6r+t-1,  D=3r+t-1=P+1.

The inequality `r+1>N/5>5N/26` holds because `t` is three or four. The proof
of 2-connectivity by adding the long arcs as ears is valid. The matching and
vertex-cover certificates in the verifier are equal-sized and cover the
actual C5-free edge set obtained from complete cycle enumeration.

## Executed-check scope and limits

The saved receipt gives:

| P | N | D | Maximum F-matching | Original cycles | Nonempty matching subsets |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | 13 | 9 | 3 | 6 | 7 |
| 16 | 27 | 17 | 6 | 37 | 63 |
| 32 | 53 | 33 | 11 | 1,034 | 2,047 |

There are 2,117 maximum-matching subsets in total. Every one has an explicit
simple dyadic quotient cycle checked. The P=8 and P=16 cases additionally
receive complete quotient-cycle enumeration. The two theta controls for each
P correctly distinguish false raw coverage from actual compatible coverage.

The arbitrary-P theorem is supported by the written cycle classification and
construction, not inferred from those three parameters. The examples retain
degree deficit `P+1`; they are subcubic degree-two/degree-three graphs, not
minimum-degree-three counterexamples. They do not satisfy global minimum-order
counterexample minimality. The conclusion is precisely that maximum matching,
matching density, and exact coverage of one matching's entire Boolean cube
are insufficient without additional degree saturation or global compatibility.
