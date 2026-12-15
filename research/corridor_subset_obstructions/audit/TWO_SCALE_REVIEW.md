# Independent review of the fixed-cycle two-scale theorem

15 December 2026. Separate internal mathematical review of
[THETA_SUBSET_COVER.md](../descent/THETA_SUBSET_COVER.md), as supplied in
this continuation. The reviewed core is Sections 1–3 and the two written
controls in Section 4. The source's standalone graph checker is a separate
verification record; this note does not claim to have replayed it.

**Verdict: accept the exact compatibility statement, the two-scale
obstruction, and its effective-subset chain/counting consequences.** The
proof permits arbitrary compatible subsets, including incomparable ones.
Its conclusion is about one fixed original cycle, not a common pair of
scales governing every cycle of the graph.

The inherited arithmetic input is the exact interval-with-holes theorem
in [PR43 at 3bc143d](https://github.com/Bropdrop/erdos64-lean/blob/3bc143d8a6949a85d3e84adeab33cd21517aea89/research/mixed_turn_spectrum/README.md),
specialized to at least three theta turns. That dependency retains its
written/computer-assisted evidence status. No new Lean proof or external
review is asserted here.

## 1. Compatibility and the correct intersection definition

The hypotheses are finite simple subcubic G and pairwise vertex-disjoint
induced theta(2,3,3) blocks. The source correctly defines a passage using
the cycle-edge intersection, rather than connectivity in the subgraph
induced by the common vertices. The latter definition would be too weak.

A cycle not wholly inside a block uses a positive even number of its
exterior edges. There are at most five such edges and at most one at each
port. Hence a nonempty intersection comprises one or two paths with
distinct port endpoints. An isolated cycle-vertex component would require
two exterior cycle edges at the same port and is impossible.

Contracting a one-passage block deletes exactly its d_i internal cycle
edges, with 1<=d_i<=6. Contracting a two-passage block identifies separated
positions of the cyclic order, and exterior edges between different blocks
are not themselves contracted. Thus this repeated occurrence cannot be
removed merely by selecting more disjoint blocks. It prevents a simple
image of that fixed cycle.

When no two-passage block is selected, the compressed cyclic sequence has
distinct vertices. Requiring a dyadic length at least four also avoids
degenerate loops or parallel-edge digons. The exact row is therefore

    S intersect B_C is empty,
    |C|-sum_{i in S intersect A_C} d_i = 2^k>=4.

A wholly internal theta cycle has length five or six and either remains
unchanged or collapses, so it contributes no dyadic row.

Conversely, a simple quotient cycle lifts to a simple original cycle.
The two exterior edges incident to a visited contracted theta have
different ports, because each port has at most one exterior edge. Choose
a simple connecting path within each visited selected block. Distinct
quotient vertices give disjoint blocks/singletons, so the concatenation is
simple and satisfies the same row. This proves the exact quotient-cover
equivalence independently of any minimum-order assumption.

## 2. The two-scale proof

Write a=|A_C|, W=sum d_i, m=|C|-W, and o=m-a. A simple cycle has as many
vertices as edges, and its one-passage intersections contribute precisely
sum(d_i+1) vertices. Thus o counts its vertices outside those blocks:

    o>=0,  m=o+a,  a<=m.

If P is a dyadic image length then m<=P. Since G is dyadic-free, every
dyadic image requires a nonzero effective contraction, and |C| exceeds
every dyadic image length.

Suppose P and Q>=4P are both attained. For a<=2, W<=12 and the contraction
giving Q removes at least one edge. Hence Q-P<=W-1<=11, whereas Q-P>=3P
and P>=4. This rules out the small-a case.

For a>=3, replacing each one-passage path independently remains an actual
simple cycle: the replacements stay in their disjoint blocks, and no
other fixed portion of C visits those blocks. The complete replacement
spectrum is o plus the sum of the charged theta spectra. If L,U are its
extremes, then

    L<=o+4a<=4m<=4P,   U>=|C|>Q>=4P.

The parent arithmetic theorem's possible holes are unchanged except for
the common shift o. Their estimates check exactly:

- All B: L+5<=2P+5<4P.
- B plus one A or D: L+2<=2P+4<4P.
- Only B/C, with C present: L+1<=3P+1<4P.

The only remaining possible hole at 4P is an all-D upper hole U-1=4P.
Then U=4P+1, and every effective contraction deletes at least three
internal edges, because every D passage has internal length 3,4,or 6.
Its image is at most |C|-3<=4P-2, contradicting the assumed Q>=4P.

This exhausts the parent theorem's profiles. No connectedness or nestedness
assumption on the selected subsets is hidden in the proof. It follows that
the fixed cycle's dyadic image lengths lie in at most two consecutive
powers.

## 3. Chain, cardinality, and probability consequences

For effective subsets I contained in A_C, all d_i are positive. Along a
strictly increasing chain, projected lengths strictly decrease. Thus three
witness subsets in a chain would give three different dyadic scales,
contrary to the theorem.

The effective-subset qualification is necessary. Adding a block missed by
C changes the full selected subset without changing the projected length.
The source correctly keeps these inert coordinates outside its chain bound.

The random-maximal-chain argument gives

    sum_{I in F_C} 1/binomial(a,|I|)<=2.

Grouping by set size then bounds |F_C| by the sum of the two largest
available binomial coefficients. The displayed B_2(a) formula is correct;
its special values B_2(0)=0 and B_2(1)=1 correctly use exclusion of the
empty effective subset in a dyadic-free graph.

If b=|B_C|, the forbidden coordinates must be omitted and the remaining
t-a-b inert coordinates are arbitrary. Hence the bound

    2^(t-a-b) B_2(a)

on the number of full subsets witnessed by C is valid. Summing over a
cover gives the stated necessary inequality by the union bound; it does
not assert that witness rows are disjoint.

For independent block selection with probability p, the polynomial

    product_i ((1-p)+p z^d_i)

correctly records the total deleted length on effective coordinates.
Multiplication by (1-p)^b enforces omission of two-passage blocks, and
inert coordinates integrate to one. The coefficient events for different
dyadic image lengths are disjoint for a fixed subset, so the sum over the
at most two image powers is an exact probability. Summing over cycles
again gives the stated necessary bound for every 0<=p<=1.

These bounds constrain one cycle's coverage and any proposed family of
such rows. They do not supply an upper bound on the total number or total
coverage of available original cycles.

### Integrated chain bound

The subsequently added chain-averaged bound also passes. Put d=a+b.
Integrating the exact probability of one cycle's row gives

    1/(d+1) sum_{I in F_C} 1/binomial(d,|I|),

because the integral of p^k(1-p)^(d-k) is
1/((d+1)binomial(d,k)). The covering right-hand side integrates to
t/(t+1), proving the stated necessary sum inequality.

Set x_k=|{I in F_C:|I|=k}|/binomial(a,k). The ratio

    r_k=binomial(a,k)/binomial(a+b,k)

is nonincreasing, since r_(k+1)/r_k=(a-k)/(a+b-k)<=1. With x_k<=1,
sum x_k<=2 and k>=1, the weighted sum is maximized by the first two
available coefficients. Thus for a>=2 its bound is exactly

    K(a,b)=a/(a+b)+a(a-1)/((a+b)(a+b-1)).

For a=1 only the first coefficient is available, giving K(1,b)=1/(b+1);
for a=0 the witness family is empty and K(0,b)=0. Hence

    sum_C K(a_C,b_C)/(a_C+b_C+1)>=t/(t+1).

If every cycle of a proposed covering collection meets every block, then
a_C+b_C=t and each K is at most two. At least ceil(t/2) distinct cycles
are necessary. Repeated cycles can be removed from a covering collection,
so the word "distinct" is justified. The full-block-contact hypothesis is
essential; inert coordinates can otherwise let a row remain valid across
extra steps of a maximal chain.

## 4. One-block descendants and controls

The disjoint passage-pair table in Section 3 checks by direct tracing:
AB has internal totals 3,4; AC has 4; AD has 5; BB has 2,5; CC has 4;
DD is impossible. Among fifteen pairings, fourteen are feasible, with
twenty distinct actual path pairs. In particular the possible internal
totals for two passages are exactly {2,3,4,5}.

For a single-passage image of a dyadic P cycle, P-d is dyadic only for
P=8,d=4, because 1<=d<=6. For two passages, contraction closes the two
exterior arcs separately. Each arc has at least two edges: a one-edge arc
would be an internal block edge and would join the passages. An arc of
length at least three is a simple quotient cycle; a two-edge arc is
eliminated by parallel-edge simplification.

If both exterior arc lengths are dyadic, their sum is P-h with
h in {2,3,4,5}. For P<=8 it is too small. For P>=32, two powers below P
either sum to P or to at most 3P/4, while P-h>=P-5>3P/4. At P=16 the only
possibility is h=4 and lengths 4,8. The stated descendant classification
is therefore valid. It concerns descendants of this cycle, not all cycles
that might be present after contraction.

The 16-vertex two-theta control in Section 4.1 has local cycles of lengths
5,6 and external lengths

    2+B+B={6,9,10,12,13,14}.

Its fixed C12 projects to C8 after either singleton contraction and C4
after both. This attains two consecutive scales and all three nonempty
effective subsets at a=2, so both asserted sharpness claims are valid.

The written 41-vertex control also has the claimed complete cycle families.
Replacing one vertex of the fifteen-edge exterior path by a theta changes
its possible lengths to 16,19,20. Joining both exterior routes through
the first theta requires the disjoint BB pair, whose internal total is
2 or 5. The displayed families contain no dyadic length. Contracting the
two blocks singly produces C16 and C32 respectively, while contracting
both leaves two C15s sharing one vertex. This correctly demonstrates the
need for the forbidden two-passage coordinates.

No minimum-degree-three or cubic conclusion is inferred from either
subcubic control. The quoted global covering conclusion still requires
the separate PR45 quotient minimum-degree argument and global minimality
against all minimum-degree-three graphs.
