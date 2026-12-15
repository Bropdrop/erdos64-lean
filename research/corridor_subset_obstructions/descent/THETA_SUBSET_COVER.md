# Exact theta-subset witnesses and a two-scale obstruction

15 December 2026. New restricted written mathematics, with separate
internal mathematical reviews and a standalone exact graph checker. No new Lean
formalization, external peer review, historical priority claim, or solution
of Erdős–Gyárfás #64 is asserted.

## Sources and scope

This continues the exact partial-theta windows in
[PR45, commit 708d818](https://github.com/Bropdrop/erdos64-lean/blob/708d818c6a693c7ad7ed2598b72134890b193f1d/research/partial_theta_contraction/README.md).
The sole inherited arithmetic input in the new two-scale proof is the
exact interval-with-holes theorem in
[PR43, commit 3bc143d](https://github.com/Bropdrop/erdos64-lean/blob/3bc143d8a6949a85d3e84adeab33cd21517aea89/research/mixed_turn_spectrum/README.md),
restricted to theta turns and at least three visits. The local routing
and subset compatibility statements below are proved directly.

Let G be a finite simple subcubic graph and let T_1,...,T_t be disjoint
induced theta(2,3,3) blocks. Each block has paths

    u-a-v, u-b-c-v, u-d-e-v.

Its five ports a,b,c,d,e have at most one exterior edge each. For S contained
in {1,...,t}, let G/S contract precisely these blocks, discard loops, and
merge parallel edges. A dyadic cycle means a simple cycle of length 2^j,
j>=2. Results explicitly assuming dyadic avoidance assume G itself has
no such cycle.

The main new theorem concerns ONE FIXED ORIGINAL CYCLE. Different cycles
can have different pairs of dyadic witness scales. Changing the internal
passages is used only to produce a contradiction in the original host;
the witness family in the conclusion always belongs to the fixed cycle.

## 1. Exact compatibility of an original cycle

Let C be a simple cycle not contained wholly in any of the blocks T_i.
For each block it meets, consider the subgraph of C consisting of its
vertices and cycle edges inside that block. This is the cycle-edge
intersection, not the subgraph induced by those vertices in G.

Every nonempty intersection consists of one or two vertex-disjoint paths,
each with distinct ports as its endpoints. Indeed the cycle uses a positive
even number of the at most five exterior port edges, so it uses two or
four. An isolated vertex component is impossible: it would need two
exterior cycle edges at one port, whereas only one is available.

The **image of C** means its cyclic vertex sequence after identifying
selected blocks and deleting consecutive equal vertices, including the
closing run. It is this compressed cyclic walk that must be a simple
cycle. A different simple cycle contained in a nonsimple image is a
descendant, not the image counted in Proposition 1 or Theorem 3.

Write A_C for the one-passage blocks and B_C for the two-passage blocks.
For i in A_C let d_i be the number of edges in its path. Then

    1 <= d_i <= 6.

**Proposition 1 (exact fixed-cycle witness row).** The image of C is a
dyadic simple cycle in G/S if and only if

    S intersect B_C is empty,
    |C| - sum_{i in S intersect A_C} d_i = 2^j >= 4.       (1)

Proof. A selected one-passage block becomes one vertex and deletes d_i
cycle edges. Different blocks are disjoint. A selected two-passage block
identifies two separated portions of the cycle, so the image is not a
simple cycle. When no such identification occurs, the compressed cyclic
sequence has no repeated vertices. If its length is at least four,
simplification of parallel edges does not affect this simple cycle.
This proves both directions. QED.

A cycle contained in one block has length five or six. It either remains
unchanged or collapses, and never contributes a dyadic witness row.

**Corollary 2 (exact all-subset cover).** The quotient G/S has a dyadic
cycle if and only if at least one original simple cycle C satisfies (1).
For the reverse implication, lift a quotient cycle using any simple
internal path in each selected block that it visits. These paths lie in
disjoint blocks, and the other quotient vertices are distinct, so their
concatenation is a simple original cycle satisfying (1).

Consequently, under the global-minimality and cubic triangle-free
hypotheses of PR45, these rows cover every nonempty S. This conclusion
needs PR45's quotient minimum-degree proof and global minimality over
ALL finite simple graphs of minimum degree at least three. It is not a
consequence of cubic-only minimality.

## 2. At most two consecutive powers for one original cycle

Assume now that G is dyadic-free. Let D(C) be the set of dyadic lengths
of the simple images in Proposition 1, as S ranges over all subsets.

**Theorem 3 (two-scale obstruction).** If D(C) is nonempty, there is a
power of two P such that

    D(C) is contained in {P,2P}.                         (2)

In particular one fixed original cycle cannot explain compatible
contraction witnesses at scales P and 4P, or at any three distinct dyadic
scales. The statement permits varying and incomparable selected subsets.

### Proof

Put a=|A_C|, W=sum_{i in A_C} d_i, and

    m=|C|-W,     o=m-a.

The number o is the number of original cycle vertices outside the
one-passage blocks: each such block contributes d_i+1 vertices. Hence
o>=0 and m=o+a. In particular, every compatible contraction has length
at least m.

Suppose two dyadic image lengths P and Q satisfy Q>=4P. Then m<=P.
Also |C|>Q: an effective contraction is necessary, since the original
cycle length is not dyadic.

If a<=2, then W<=12. The contraction producing Q removes at least one
edge, while the contraction producing P removes at most W. Therefore

    Q-P <= W-1 <= 11 < 3P,

contradicting Q>=4P and P>=4. This also covers the vacuous a=0 case.

Assume a>=3. Independently replace each of C's one-passage theta paths
by any simple path between the same two ports. Every resulting cycle
is simple in G: the replacements remain in their disjoint blocks, and
all other portions of C stay fixed. The charged local spectra are

    A={3,4,6,7}, B={2,5,6}, C={3,5,6}, D={4,5,7}.

Thus the exact spectrum of these original cycles is

    o + sum of the a charged local spectra.

Call its minimum L and maximum U. Each local minimum is at most four,
so

    L <= o+4a <= 4(o+a)=4m <= 4P.

The original C is one of these cycles, giving U>=|C|>Q>=4P. Therefore
4P lies in [L,U]. By the exact theta specialization of PR43, for a>=3
the only possible holes are the following:

| Local profile | Holes after the singleton shift |
| --- | --- |
| All B | L+1, L+2, L+5 |
| B plus exactly one A or D | L+2 |
| Only B and C, with at least one C | L+1 |
| All D | U-1 |
| Every other profile | None |

None of the lower holes can equal 4P:

* All B gives L=o+2a=m+a<=2P, so L+5<=2P+5<4P.
* B plus one A or D gives L<=m+a+2<=2P+2, so L+2<=2P+4<4P.
* B/C gives L<=o+3a=m+2a<=3P, so L+1<=3P+1<4P.

If the profile is not all D, an original dyadic cycle of length 4P is
therefore present, contradicting the host assumption.

The only remaining possibility is an all-D profile with U-1=4P. It has
U=4P+1, and each original internal D passage has length at least three.
Any effective contraction of the fixed C therefore has length at most

    |C|-3 <= U-3 = 4P-2.

It cannot yield Q>=4P. This is the final contradiction. QED.

### A two-level chain and counting consequence

For a fixed C, let F_C consist of the subsets I of A_C for which
|C|-sum_{i in I} d_i is dyadic. It excludes the empty subset. Along
a strictly increasing chain of subsets, the projected length strictly
decreases. Theorem 3 therefore implies that F_C contains no chain of
three members.

More quantitatively,

    sum_{I in F_C} 1 / binomial(a,|I|) <= 2.             (3)

This needs no external extremal-set theorem: order the a elements
uniformly at random and examine the chain of initial segments. A fixed
k-element subset occurs with probability 1/binomial(a,k), and this
chain meets F_C at most twice. Taking expectations proves (3).

Define B_2(0)=0, B_2(1)=1, and for a>=2 put

    B_2(a)=binomial(a,floor(a/2))
           +binomial(a,floor(a/2)+1).

Then |F_C|<=B_2(a). To see this directly from (3), group by cardinality,
write each count as x_k binomial(a,k), 0<=x_k<=1, and use sum x_k<=2.
The maximum is attained by using the two largest available binomial
coefficients, with k>=1 because the empty set is excluded.

If b=|B_C| and there are t blocks in total, C can consequently witness
at most

    2^(t-a-b) B_2(a)                                   (4)

of the 2^t contraction subsets. Every two-passage block has to be omitted;
the t-a-b blocks missed by C may be selected arbitrarily.

Under PR45's global-minimality hypotheses, any collection of original
cycles whose rows cover every nonempty contraction subset must satisfy

    sum_C 2^(-a_C-b_C) B_2(a_C) >= 1-2^(-t).            (5)

This is a necessary coverage obstruction, not a proof that all such
covers are impossible. Overlap between rows can make (5) very weak.

The exact probability version is also available. With each block selected
independently with probability p, the probability that C witnesses is

    (1-p)^b sum_{P in D(C)} [z^(|C|-P)]
                  product_{i in A_C} ((1-p)+p z^d_i).   (6)

There are at most two consecutive dyadic P in this sum. Summing (6)
over a covering collection must give at least 1-(1-p)^t for every
0<=p<=1. This follows from the union bound and Proposition 1.

### A chain-averaged coverage obstruction

Write d=a+b. Integrating the preceding probability inequality over
0<=p<=1 gives the exact necessary condition

    sum_C 1/(d_C+1) sum_{I in F_C} 1/binomial(d_C,|I|)
        >= t/(t+1).                                    (7)

For a monomial, the elementary integral used here is
integral_0^1 p^k(1-p)^(d-k) dp = 1/((d+1)binomial(d,k));
it follows by repeated integration by parts. Equivalently, (7) counts
witnesses along a uniformly random maximal chain of the full subset cube.

There is an explicit upper bound on each summand. Set K(0,b)=0,
K(1,b)=1/(b+1), and for a>=2 define

    K(a,b)=a/(a+b) + a(a-1)/((a+b)(a+b-1)).

Then every covering collection satisfies

    sum_C K(a_C,b_C)/(a_C+b_C+1) >= t/(t+1).             (8)

Indeed, put x_k=|{I in F_C: |I|=k}|/binomial(a,k).
We have 0<=x_k<=1, sum x_k<=2, and k>=1. Moreover,

    sum_{I in F_C} 1/binomial(d,|I|)
       = sum_{k>=1} x_k binomial(a,k)/binomial(d,k).

The coefficient ratio is nonincreasing in k: the ratio of successive
coefficients is (a-k)/(d-k)<=1. Taking the two largest coefficients,
at k=1,2, gives K(a,b); for a=1 only the first is available.
This proves (8), including the exceptional a=0,1 cases.

For example, if every cycle in a proposed cover meets every one of the
t theta blocks, then a_C+b_C=t and K(a_C,b_C)<=2. Such a cover requires
at least ceil(t/2) distinct original cycles. This conditional count does
not assume that all possible witnesses meet every block. In general,
blocks missed by a cycle let it persist unchanged through extra chain
steps, which is why their contribution must be accounted for.

## 3. Exact passage pairs and one-block transitions

Two vertex-disjoint paths in one theta use four distinct ports. Their
joint charged contribution equals the total number of their vertices,
or the sum h of their internal edge lengths plus two outgoing links.
Direct tracing gives all possibilities:

| Passage types | Joint charged spectrum | Internal total h |
| --- | --- | --- |
| AB | {5,6} | {3,4} |
| AC | {6} | {4} |
| AD | {7} | {5} |
| BB | {4,7} | {2,5} |
| CC | {6} | {4} |
| DD | empty | impossible |

For example BB uses bc and de directly (h=2), or replaces exactly one
of those edges by the path through u-a-v (h=5). CC must use b-u-d
and c-v-e (h=4). If port a is included, the other passage has type
B, C, or D and the displayed lengths follow by tracing the two branches.
This lists all fifteen pairings of four of the five ports; fourteen
pairings are feasible and there are twenty actual disjoint path pairs.
The standalone checker enumerates them directly, without assuming the table.

Consider any partial quotient G/S, a dyadic cycle of length P in it,
and one additional, still uncontracted block T. The block remains induced,
with at most one exterior edge per port.

* If the cycle misses T, it survives unchanged.
* If it meets T in one path of d edges, its image has length P-d. This
  is dyadic precisely when P=8 and d=4.
* If it meets T in two paths with total h internal edges, their deletion
  leaves two exterior arcs. Write q_1,q_2 for the arc lengths. Then

      q_1+q_2=P-h,    h in {2,3,4,5}.                   (9)

  Contracting T closes these two arcs separately. An arc of length at
  least three gives a simple quotient cycle; a two-edge arc disappears
  under simplification. Thus each dyadic q_i>=4 is a genuine descendant.

Both q_i can be dyadic only in the exceptional case

    P=16, h=4, {q_1,q_2}={4,8}.                         (10)

Proof: for P<=8 their sum is less than eight. For P>=32 both are less
than P. If they are not both P/2 their sum is at most 3P/4, whereas
P-h>=P-5>3P/4. If they are both P/2 the sum is P, also impossible.
At P=16 the possible sums 11,12,13,14 admit only 12=4+8. QED.

These statements describe the image and descendants of the particular
cycle. They do not assert that the new quotient has no other dyadic cycles.

## 4. Three exact controls

### 4.1 Two consecutive scales are attainable

Take two disjoint theta blocks T_0,T_1 and two ordinary vertices x,y.
Add links

    (T_0.b,x), (x,T_1.b), (T_1.c,y), (y,T_0.c).

This is a 16-vertex, 20-edge, 2-connected subcubic graph, of total cubic
deficit eight. Its local cycles have lengths five and six. Its nonlocal
cycle spectrum is

    2+B+B = {6,9,10,12,13,14}.

It is dyadic-free. Choose the path b-u-a-v-c, of four internal edges,
in each block. The resulting ONE original cycle has length twelve.
Contracting either theta gives a cycle of length eight; contracting both
gives a cycle of length four. Thus (2) is sharp, and its row covers all
three nonempty subsets of these two blocks. The a=2 bound B_2(2)=3 is
also attained.

### 4.2 Singleton witnesses need not be compatible jointly

Start with theta block T. Add internally disjoint paths of length fifteen
from b to d and from c to e, with no other vertices in T. In the first
path, replace one internal vertex by a disjoint theta block U, joining its
two former incident edges to U.b and U.c. This has 41 vertices, 46 edges,
is 2-connected and subcubic, and has total cubic deficit 31.

The expanded b-d path has lengths

    14+B = {16,19,20},

while the c-e path has fixed length fifteen. A simple cycle either is
internal to one theta, uses one exterior route with a C passage in T,
or joins both exterior routes by the disjoint BB passages in T. Its
complete length set is therefore

    {5,6},
    {16,19,20}+{2,4,5},
    15+{2,4,5},
    {16,19,20}+15+{2,5}.

None is dyadic. There are exactly two theta clusters, since the only
pentagons are the two inside each displayed theta.

Contract T alone: the first route closes to a cycle whose spectrum is
{16,19,20}, so a C16 appears.

Contract U alone: both exterior routes now have length fifteen. The two
direct edges bc,de in T join them into a simple cycle of length
15+15+2=32. This cycle visits T in TWO passages.

Contract both: the quotient is two cycles of length fifteen sharing one
vertex. Its only simple cycles are those two C15s, so it is dyadic-free.

This rules out transferring singleton theta witnesses to a joint
contraction without the forbidden-set condition in Proposition 1.
It does not meet the minimum-degree-three hypotheses of a counterexample.

### 4.3 Singleton and full contractions do not replace all subsets

Take a ring of eight pieces: three disjoint theta blocks, each using
ports b,e (type D), and five ordinary vertices. Join consecutive pieces
with one link, including the closing link. This is a 26-vertex, 32-edge,
2-connected subcubic graph of total cubic deficit fourteen.

Its nonlocal cycle spectrum is

    5+D+D+D = [17,26] minus {25},

and its internal cycles have lengths five and six. It is dyadic-free.
If exactly k theta blocks are contracted, the nonlocal spectrum becomes

    5+k+(3-k)D.

For k=1 this is {14,15,16,17,18,20}, containing sixteen. For k=2
it is {11,12,14}, containing no power of two. For k=3 it is {8}.
Thus every singleton contraction and the full contraction have a dyadic
cycle, while every two-block contraction has none. No theta is visited
twice on these nonlocal cycles, so this is a separate failure from the
forbidden-block issue in the preceding control.

Choose the internal path b-u-a-v-e, of length four, in each theta.
The resulting fixed original C20 has projected length 20-4k. Its
effective witness family consists of the three singleton subsets and
the full three-element subset. Its chain sum in (3) equals

    3/binomial(3,1) + 1/binomial(3,3) = 2.

Hence the two-level chain bound is sharp. Effective witness cardinalities
need not form an interval, even though their dyadic lengths occupy two
consecutive scales. This control again has positive degree deficit and
does not refute the global-minimality consequence requiring ALL subsets.

## 5. Verification and limits

Run the adjacent standalone `verify_theta_subset_cover.py`. It checks the
ten local path spectra and all fifteen four-port pairings, builds all three
controls as actual graphs, enumerates every simple cycle in each control
and every quotient, checks 2-connectivity and exact deficits, and verifies
Proposition 1 against direct cycle images for every original cycle and
every contraction subset. The full-image cycle sets are also compared
with independent direct enumeration in each quotient.

Executed successfully: ten local spectra, fifteen four-port pairings
(fourteen feasible, twenty disjoint path pairs), 119 original simple
cycles, all sixteen quotients, and 768 original-cycle/subset pairs.
The controls have respectively 15, 31, and 73 simple cycles. Exact
length histograms and quotient results are saved in
`theta_subset_cover_verification.json`.

The fixed-cycle theorem, exact witness rows, chain and counting
corollaries, two-passage classification, and descendant identity received
separate internal mathematical review. The completed independent review,
including the chain-averaged extension, is preserved in
[TWO_SCALE_REVIEW.md](../audit/TWO_SCALE_REVIEW.md). The core two-scale
argument also received a separate proof check by another research agent.

The unrestricted two-scale theorem and chain bound follow from the proofs
above. The small graphs establish sharpness and a compatibility failure;
they are not evidence of a cubic dyadic-free graph. The remaining task is
to exploit degree saturation to make the exact covering constraints
inconsistent for some choice of theta blocks, or to provide a different
global reduction. This note does not establish that final step.
