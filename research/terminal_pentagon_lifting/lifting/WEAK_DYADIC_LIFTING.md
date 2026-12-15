# Weak dyadic lifting: complete K3,3 classification and K4,4 rigidity

15 December 2026. Independent continuation of packets 094–095.

**Status.** The K3,3 result below has an unlimited analytic proof. The K4,4
result has an analytic reduction to a completely enumerated, scale-free
512-case linear-algebra lemma, followed by an analytic conclusion. The finite
lemma is an exact rational certificate, not a bounded search over edge weights.
Neither result is Lean-formalized, externally peer reviewed, or a solution of
Erdős–Gyárfás #64. No claim of historical priority is made.

## 1. Why this is the relevant weaker condition

For a positive integer edge weighting w of a simple quotient Q, call the
weighting **dyadic-cycle preserving** if w(C) is a power of two for every simple
cycle C whose unweighted length is a power of two. Because w(e) >= 1, its
weighted length is then 2^j times its unweighted length, with j >= 0.

The definition does not constrain cycles whose unweighted length is not a
power of two. In particular, K3,3 only requires its nine four-cycles; K4,4
requires its 36 four-cycles and 72 Hamiltonian eight-cycles. The six-cycles
are deliberately unconstrained.

Packet 095 proves rigidity on K3,3 under the stronger condition imposing
dyadic multiplicative factors on **every** cycle, including the six-cycles.
It also gives a nonuniform K3,3 weighting that preserves only the squares.
This note characterizes all those weaker K3,3 weightings and proves that the
weaker condition itself becomes rigid on K4,4 and larger complete bipartite
quotients with both parts of order at least four.

If Q is represented in a host graph by paths with pairwise disjoint interiors
avoiding other branch vertices, quotient cycles lift to actual simple cycles
of exactly these weighted lengths. The weight results do not establish that
such a compatible model exists in an arbitrary hypothetical counterexample.

Primary prior input:

- [Packet 094](https://github.com/Bropdrop/erdos64-lean/blob/47f7836dd39d43b32930b29c8e504561e4eb59b4/research/independent094/PACKET094.md),
  fixed-factor series-class characterization.
- [Packet 095](https://github.com/Bropdrop/erdos64-lean/blob/dd79b204e603f8a3fa81b15d5c46cb3663b9bb22/research/independent095/PACKET095.md),
  strong all-cycle K4/K3,3 classification and the weaker-condition distinction.

The proofs below do not use the twelve-block classifications, their order
bounds, or the older Lean archive.

## 2. Complete classification for the weaker K3,3 condition

Index the two parts by 0,1,2. Write W for the positive integer 3 by 3 edge
matrix. Let R_ij be the weight of the rectangle omitting row i and column j.
Then

    R = (J-I) W (J-I),
    W = (J/2-I) R (J/2-I).

Here J is the 3 by 3 all-ones matrix. Equivalently, with S the total of R,
r_i its row sums and c_j its column sums,

    4 W_ij = S - 2 r_i - 2 c_j + 4 R_ij.                (1)

### Theorem A

The weighting W preserves every dyadic quotient cycle if and only if, after
row and column permutations and possibly transposition, its rectangle matrix
R has one of the following two forms. Every displayed parameter is an integer
power of two at least four.

**Form A:**

    R = [ a b b ]           a <= b,c <= M.
        [ c M M ]
        [ c M M ]

The corresponding weights are

    4W = [ 4M+a-2b-2c   2c-a   2c-a ]
         [ 2b-a          a      a    ]
         [ 2b-a          a      a    ].

**Form B:**

    R = [ a a r ]           r < a <= t < M.
        [ t M M ]
        [ t M M ]

The corresponding weights are

    4W = [ 4M-r-2t   2t-r   2t-2a+r ]
         [ r          r      2a-r    ]
         [ r          r      2a-r    ].

The strict inequalities in Form B remove its degeneracies already covered by
Form A. Transposition is necessary for Form B. All these matrices are positive
and integral; no additional inequality on their parameters is needed.

### Proof: the possible positions of the largest rectangle

For three positive numbers x,y,z, their pair sums x+y,x+z,y+z satisfy strict
triangle inequalities. If all three pair sums are powers of two, their largest
two must be equal: otherwise the largest is at least twice the second and
cannot be strictly smaller than the sum of the other two.

Each row of R consists of the pair sums of the three column sums in two rows
of W. Each column has the analogous description. Consequently, in every row
and every column of R, the largest entry appears at least twice.

Put M=max R. A row or column containing M contains it at least twice. The
positions of M are therefore either:

1. a complete 2 by 2, 2 by 3, or 3 by 2 rectangle;
2. all nine positions except for a matching of size zero, one, two, or three.

This list is exhaustive: if exactly two rows contain M, every column
containing M must contain it in both rows. If all three rows and columns
contain M, each has at most one missing position, so the missing positions
form a matching.

In the second case relabel the missing positions onto distinct diagonal
positions, with values a_i<M. Set d_i=M-a_i and D=sum d_i. Formula (1) at any
missing diagonal position gives

    4 W_ii = M-D.

Every d_i is at least M/2 because a_i and M are powers of two. Two or more
missing positions therefore contradict positivity. Zero missing positions
give the uniform Form A; one missing position gives Form A with b=c=M.

If the maximum positions form a 2 by 3 rectangle, the remaining row has the
form (a,b,b), up to permutation, with a<=b<M. This is Form A with c=M. The
3 by 2 case is its transpose.

### Proof: the remaining 2 by 2 maximum block

It remains to consider

    R = [ a b c ]
        [ d M M ]
        [ e M M ],

where a,b,c,d,e<M. Formula (1) for the lower-right 2 by 2 entries makes their
positivity equivalent to

    a > |b-c| + |d-e|.                                  (2)

If b!=c, the repeated-maximum rule in the first row forces
a=max(b,c), so |b-c|>=a/2. If d!=e, the analogous first-column rule forces
|d-e|>=a/2. They cannot both differ, by (2).

If b=c and d=e, the row and column rules give a<=b,d, yielding Form A.
Otherwise transpose if needed to make b!=c, and interchange the last two
columns to obtain b=a and c=r<a. The other pair must be equal, d=e=t, and
the first-column rule gives a<=t. This is precisely Form B.

Conversely every rectangle entry in either normal form is a power of two.
The displayed inverse formulas give positive weights: in Form A the corner
is at least a, and the other potentially small entries are at least a; in
Form B, 2t-2a+r>=r>0 and the other entries are positive. All parameters are
divisible by four, making W integral. Inversion returns the specified
rectangle matrix, completing the proof. QED.

### Consequences and exact controls

Every such 3 by 3 W has two equal rows or two equal columns. This consequence
is specific to the 3 by 3 matrix: it must not be silently extended to K3,n.

For example, Form B with (r,a,t,M)=(4,8,8,16) gives

    W = [ 11 3 1 ]
        [  1 1 3 ]
        [  1 1 3 ].

Its nine square weights are 4 once, 8 four times and 16 four times. Its six
six-cycle weights are 10,10,18,18,22,22. It satisfies precisely the weaker
condition while failing the strong all-cycle multiplicative condition.

Two controls prevent tempting overgeneralizations:

    [ 1 1 1  3 ]             [ 3 1 1 1 ]
    [ 1 1 1 11 ]             [ 3 1 1 1 ]
    [ 3 3 3  1 ]             [ 5 23 7 7 ].

Every square sum is dyadic in both matrices. The first has no equal pair of
rows. The second has three distinct columns. Thus neither "K3,n always has
repeated rows" nor "only one exceptional column" is a valid intermediate
lemma for the next theorem.

## 3. A scale-free linear lemma for Hamiltonian cycles of K4,4

### Lemma B

Let W be any real 4 by 4 edge-weight matrix. If its Hamiltonian cycle sums
take at most two distinct values, then

    W_ij = u_i + v_j + delta * [i=i0 and j=j0]             (3)

for real row potentials u_i, column potentials v_j, and delta. The additive
case is delta=0. This assertion concerns the fixed 4 by 4 quotient; it is
independent of the size or arithmetic scale of W's entries.

The following proof reduces the lemma to an explicit, exhaustive 512-case
exact rational certificate. This is the finite component of Theorem C.

### Why the certificate is exhaustive

There are 72 Hamiltonian cycles, represented by their 16-entry binary edge
incidence vectors h. They are generated without omission by ordering the four
row vertices and the four column vertices, joining the alternating cyclic
order, and deduplicating identical edge sets. Every complement 1-h is again
a Hamiltonian cycle: this is directly checked on all 72, and also follows by
relabeling one alternating eight-cycle and inspecting its complement.

Let E be the total edge weight. If Hamiltonian sums are all equal, each is
E/2. If they are two values m<M, complementary pairs force E=m+M.

Define the nine gauge coordinates, for a,b in {0,1,2},

    Z_ab = W_ab - W_a3 - W_3b + W_33.

A matrix has zero gauge exactly when it is additive, W_ij=u_i+v_j. For a
Hamiltonian cycle h, define the nine-vector B_h by restricting 2h-J to its
first three rows and columns. Since 2h-J has zero row and column sums,

    dot(B_h,Z) = 2 w(h) - E.                             (4)

The 72 B_h have rank nine. Thus if all cycle sums agree, (4) implies Z=0,
proving the additive case.

In the two-value case put z=Z/(M-m). Then

    dot(B_h,z) belongs to {-1,+1} for every h.            (5)

Choose nine independent B_h rows. Their signs give exactly 2^9=512 possible
vectors z; there are no continuously varying candidates left. For each sign
vector, invert the 9 by 9 basis over the rational numbers and test all 72
equations (5). The complete accepted set is precisely

    { +g_ij, -g_ij : 0<=i,j<4 },

where g_ij is the gauge of the single-edge unit matrix E_ij. The 32 vectors
are distinct. Consequently Z=delta*g_i0j0 with delta=+(M-m) or -(M-m),
which is equivalent to (3).

### Explicit finite data and reproduction

Sort the 72 binary incidence vectors lexicographically. The zero-based basis
indices are (0,1,2,3,4,5,8,12,24). In row-major order on the nine coordinates,
the basis is

    -1 -1  1 -1  1 -1  1 -1  1
    -1 -1  1 -1  1 -1  1  1 -1
    -1 -1  1 -1  1  1  1 -1 -1
    -1 -1  1 -1  1  1  1  1 -1
    -1 -1  1  1 -1 -1 -1  1  1
    -1 -1  1  1 -1 -1  1  1 -1
    -1 -1  1  1  1 -1 -1  1 -1
    -1  1 -1 -1 -1  1  1 -1  1
    -1  1  1 -1 -1  1  1 -1 -1.

The standalone verifier computes the rank, exact inverse, all 512 solutions,
all 72 equations for each, and set equality with the 32 signed edge gauges.
It records every accepted sign vector and every accepted gauge. This tests
all possible real weight matrices after normalization, rather than integer
weights below a chosen numerical cap. QED, with the stated finite certificate.

## 4. Exact weak-condition rigidity on K4,4

### Theorem C

Let W be a positive integer weighting on K4,4. If every four-cycle and every
eight-cycle has power-of-two weighted length, then every edge has the same
weight t, where t is an integer power of two.

Conversely every uniform dyadic weighting has this property.

### Step 1: the Hamiltonian sums have at most two values

Every Hamiltonian cycle has a Hamiltonian complement. Their weights are two
positive powers of two summing to the same total E. The unordered pair of
powers in a representation E=2^a+2^b is unique: if a=b, E has one binary bit;
if a!=b, its two binary bits determine both powers. Therefore all Hamiltonian
sums take at most two values. Lemma B applies.

Relabel the possible exceptional edge to (0,0), giving

    W_ij = u_i+v_j+delta*[i=j=0].

Put S=sum_i u_i+sum_j v_j and h=2S. The two possible Hamiltonian weights are
h and h+delta (the same value when delta=0), and both occur: Hamiltonian
cycles containing and avoiding (0,0) both exist. Both are positive powers of
two, regardless of the signs of the individual potentials or of delta.

### Step 2: complementary rectangle pairs have equal halves

Choose any i,j in {1,2,3}. Partition rows as {0,i} and its complement, and
columns as {0,j} and its complement. Let A,B,C,D be the four rectangle sums,
with A the one containing (0,0), D its opposite, and B,C the other opposite
pair. Additivity outside the exceptional edge gives

    A+D = h+delta,             B+C = h.

Each of A,B,C,D is a positive power of two. Two positive powers of two sum
to another power of two only when they are equal. Consequently

    A=D=(h+delta)/2,           B=C=h/2.                  (6)

As i and j vary, D ranges over all 2 by 2 rectangles among the three
ordinary rows and three ordinary columns. Its constant value forces all
ordinary u_i to agree, and all ordinary v_j to agree: fixing a column pair
shows that all three pair sums of the ordinary u_i agree, and likewise for
v_j. This inference uses ordinary real linear equations, not positivity of
the potentials.

Write x for an ordinary entry W_ij with i,j!=0, y for W_0j with j!=0, and
z for W_i0 with i!=0. These are positive because they are actual edge weights.
The equality B=C gives y=z. The remaining equations (6) give

    h+delta = 8x,
    h       = 4(x+y),
    delta   = 4(x-y),
    W_00    = 2y-x+delta = 3x-2y.

Thus positivity of the corner yields 0<y<3x/2.

### Step 3: the two dyadic scales must agree

The ratio of the two Hamiltonian weights is

    h/(h+delta) = (x+y)/(2x).

It lies strictly between 1/2 and 5/4. A ratio of two powers of two is an
integral power of two, possibly with negative exponent. The only such value
in this open interval is one. Hence y=x and delta=0; all 16 edges have
weight x. Since x is a positive integer and 8x is a power of two, x itself
is an integer power of two. The converse is immediate. QED.

### Corollary D: complete bipartite quotients with both parts at least four

For every m,n>=4, a positive integer weighting on K_m,n that preserves all
dyadic quotient cycles must be uniform dyadic. Apply Theorem C to each K4,4
subgraph. Any two edges lie in one such subgraph, so all edge weights agree.
Only the four- and eight-cycles were needed; larger dyadic cycles add no
further freedom.

This is a rigidity result about an available quotient, not an existence
theorem for a compatible quotient. It shows that the variable-cycle-factor
method cannot gain nonuniform freedom on these higher-degree complete
bipartite models. It does not exclude other quotients or discharge the
unrestricted descent obligation.

## 5. Verification, controls, and precise evidence boundary

Run:

    python3 -I verify_square_lifting.py

The verifier uses only Python's standard library, including exact rational
arithmetic via fractions.Fraction. It writes square_lifting_verification.json.

The executed result was PASS:

| Check | Exact result |
|---|---:|
| K3,3 rectangle powers tested | 4 through 256 |
| Normalized row/column admissible rectangle profiles | 6,364 |
| Positive integer inverse profiles | 2,440 |
| Form A profiles | 1,180 |
| Form B and transpose profiles | 1,260 |
| K4,4 Hamiltonian cycles | 72 |
| Rank of the Hamiltonian gauge equations | 9 |
| All possible basis sign assignments | 512 |
| Accepted normalized gauges | 32, exactly the signed edge gauges |

The K3,3 enumeration is a bounded cross-check of the unlimited analytic
classification. The K4,4 512-case enumeration is itself the complete finite
lemma used in the theorem; it has no maximum edge length or exponent.

The nonuniform K3,3 example, both failed K3,n intermediate claims, and a
square-only K4,4 example are recomputed directly. The K4,4 control

    [ 1 1 1  3 ]
    [ 1 1 1 11 ]
    [ 1 1 1  3 ]
    [ 3 3 3  1 ]

has all square weights dyadic, while its Hamiltonian weights are
{12,16,20,24}. This confirms that the eight-cycle hypothesis is material.

The JSON receipt includes the executed verifier's SHA-256, basis, accepted
sign vectors, and accepted normalized gauges. No main merge, remote write,
paid execution, or new Lean compile was performed by this investigation.
