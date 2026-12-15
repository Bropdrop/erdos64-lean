# Exact mixed-turn spectra at arbitrary quotient lengths

15 December 2026. Restricted written mathematics with a small exhaustive
arithmetic certificate; not Lean-formalized, not externally reviewed, not
a solution of Erdős #64.

## Provenance

Base: [theta-cluster-density](https://github.com/Bropdrop/erdos64-lean/commit/c5c210f7c86ba3adb361657514d30c31d016a30c)
(PR #42). Freshly resolved research/odd-descent =
666770811c5f20e715207462d431ccf3a34af565 and research/cycle-factor-061 =
0b5b63d86bc7df568f1b9e93ec646c266eedbe46. Read packets 067, 068, 074 and 092
and the parent mixed theta/pentagon analysis. The 048–061 Lean and written
results are contextual dependencies, not rebuilt or independently certified
in this iteration. The new result concerns arbitrary quotient-cycle
lengths rather than only dyadic lengths or theta-only assemblies.

Use the parent's disjoint theta(2,3,3) and pentagon blocks. A theta has
paths u-a-v, u-b-c-v, u-d-e-v; its five ports are a,b,c,d,e.
Selected links form a matching on the ports of distinct blocks. In a
simple quotient cycle (including a digon with distinct parallel links),
charge the outgoing link to each block. The exact charged path spectra,
with names as in the parent, are:

    A {3,4,6,7}    B {2,5,6}    C {3,5,6}
    D {4,5,7}      E {2,5}      F {3,4}

A is the pair involving theta port a, B is bc or de, C is bd or ce,
D is be or cd; E and F are adjacent and nonadjacent pentagon turns.
These local spectra are independently re-enumerated by full simple-path
DFS in the verifier. For every selected quotient cycle, these independent
choices of internal paths lift to one actual simple host cycle, because
the quotient pieces are distinct, disjoint, and their two selected
contacts are distinct. No claim about repeated-piece quotient walks.

Write a,b,c,d,e,f for the respective turn counts (not the port labels),
m for their sum, q=m-e, and L,U for the sum of the minima and maxima:

    L = 3a+2b+3c+4d+2e+3f
    U = 7a+6b+6c+7d+5e+4f
    U-2L = a+2b+e-d-2f.

## 1. Exact sumsets for every scale

**Theorem.** For m>=3 and q>=2 the exact lift-length spectrum equals
the integer interval [L,U] with only the following indicated holes:

    non-E turn profile                       omitted lengths
    all B                                    L+1,L+2,L+5
    B plus exactly one A, D, or F            L+2
    only B/C with at least one C             L+1
    all D                                    U-1
    every other profile                      none

Here "B plus exactly one" requires at least one B and no other
non-E types. E counts are unrestricted in this table (including zero).
For m=2 and q=2 one uses the direct 15 pair convolutions instead.
If q=0 the exact spectrum is {2m+3k: 0<=k<=m}.
If q=1 with lone non-E spectrum S, it is
{2(m-1)+s+3k: s in S, 0<=k<=m-1}.
Thus no approximation of lengths is required for any simple mixed
quotient cycle, regardless of its length.

**Proof for q>=2,m>=3.** Normalize each turn by subtracting its minimum.
The six sets in A,...,F order are

    {0,1,3,4}, {0,3,4}, {0,2,3}, {0,1,3}, {0,3}, {0,1}.

Let H=U-L. Represent a normalized spectrum by its shape:
I=[0,H], L2=I minus {2}, L1=I minus {1},
L125=I minus {1,2,5}, R1=I minus {H-1}.
The minimum H in the domain for these five shapes is bounded below by
3,8,9,11,9 respectively: inspect the 50 bases below and note the
transition checks preserve these lower bounds.

There are precisely 15 unordered two-non-E bases with one E, and
35 unordered three-non-E bases. Direct addition verifies all have
the shape claimed by the table. All profiles with q>=2,m>=3 arise
by adjoining more turns to one of these bases.

The exact transitions upon adjoining one turn are as follows, with
the interval endpoint increased by the maximum normalized contribution:

    old       A     B     C     D     E     F
    I         I     I     I     I     I     I
    L2        I     L2    I     I     L2    I
    L1        I     L1    L1    I     L1    I
    L125      L2    L125  L1    L2    L125  L2
    R1        I     I     I     R1    R1    I

They agree with the table's count conditions. For example, the
B-only profile remains B-only on adding B or E, and becomes
the one-exception profile on adding A,D,F. Every full shape remains
full, and the other cases are read directly from the table.

For a complete finite verification of this transition table at
unbounded H, it suffices to check H from the indicated minima
through 15. Indeed at H>=15 every t in [10,H-2] belongs to the
new spectrum by the zero shift. For 0<=t<=9, membership of t in
the shifted union depends only on the lower endpoint and lower
holes, because all shifts are in [0,4] and no upper hole can be
reached. For H-1<=t<=H+max(shift), membership depends only on
t-H and the upper endpoint/hole, since t-shift>=H-5>=10.
The expected output holes are likewise either fixed lower positions
or at distance one from the upper endpoint. These ranges cover
the output and the two endpoint tests are independent of H>=15.
The verifier checks all 240 finite transition instances (including
preservation of the minimum H), establishing the displayed transitions
for every H by this argument, not by extrapolation from a bound on m.
Induction proves the theorem. The q<=1 and digon formulas are direct
convolutions. QED.

## 2. A length-free sufficient criterion

**Theorem.** A simple mixed quotient cycle with q>=2 and

    a+2b+e >= d+2f

has a dyadic simple lift, with exactly two types of exceptions:
the digon B+D, and the pure-C cycles of length m=(4^j-1)/3, j>=2.
In particular if e>=1 there are no exceptions to this criterion.

**Proof.** The hypothesis is U>=2L, and L>=4. The digon case
is the direct exhaustive 15-pair check (B+D has lengths
{6,7,9,10,11,12,13}). For m>=3 the full-interval case follows
by selecting the first power of two at least L.

If only U-1 is missing and the first power equals U-1,
then U-1>=2L because 2L-1 is odd. Its half is a different power
at least L, present in the spectrum.

For the B-only non-E profile, L=2m, U=5m+b. The holes L+1,L+5
are odd. If the first power equals L+2, its double is at most
5m for m>=4. At m=3 the double 16 is also present because b>=2.
Thus the hole never obstructs.

For B plus one A or F the hole L+2 is odd. For B plus one D,
L=2m+2, U=5m+b+2. At m=3 the minimum 8 is a power; at m=4
the hole 12 is not a power. For m>=5, 2(L+2)<=U since
m+b>=6. Hence the hole cannot obstruct there either.

For B/C-only non-E profiles with c>=1, L=2m+c and U=6m-e.
If the first power is the missing L+1 and e+2b>=2, its double
is present since U-2(L+1)=e+2b-2>=0.
The only remaining possibilities are b=0,e=1 or b=e=0.
In the former L+1=3m, never a power of two. In the latter
the cycle is pure C, L=3m,U=6m. Since L is not a power,
the unique power in this interval is absent exactly when
3m+1 is a power of two. Modulo three its exponent is even,
so m=(4^j-1)/3; m>=2 gives j>=2. QED.

Consequences for actual dyadic-free hosts:

* Every simple mixed cycle with e>=1 and q>=2 must satisfy
  d+2f >= a+2b+e+1. This is an arbitrary-length obstruction,
  not merely a restriction on dyadic quotient cycles.
* A cycle containing exactly one theta and f>=1 nonadjacent
  pentagon turns is impossible if m>=3f+2, irrespective of
  that theta's port pair. Indeed e=m-1-f>=2f+1, which implies
  the sufficient inequality even for a D theta. This forces
  a positive density of nonadjacent pentagon turns on longer
  one-theta routes unless all pentagon turns are adjacent.
* Every cycle with at least one E, at least two non-E turns,
  and no D or F lifts. In particular, two theta visits with
  A/B/C turns and adjacent pentagon turns suffice at ANY
  quotient length. This is stronger than requiring a dyadic
  quotient length and gives a separate routing target.

The exact formula also tests cases U<2L without asserting
that the sufficient criterion is necessary for a lift.

## 3. A global-minimality count for a spanning cluster factor

Suppose a globally minimum-order counterexample has a spanning
partition into these induced pentagon and theta blocks. Let P
be the number of pentagons and T the number of theta blocks.
All five ports of each block are saturated, since we assume
the ambient graph is cubic. The parent PR #42 proves at most
one link per pentagon-pentagon pair, at most two per mixed pair,
and eliminates the all-theta case using the theta density theorem
and the local form of Yeo's theorem. Those are explicit dependencies.

The simple quotient induced on the pentagon vertices is 2-degenerate.
Otherwise it contains a nonempty subgraph of minimum degree at least
three, which is smaller than the ambient graph. Global minimality
supplies a dyadic simple cycle of m>=4 pieces there. Every such
pentagon-only cycle lifts: with zero F use 2m; with one F the
choice s in {3,4} congruent to 2m+2 modulo three yields 4m via
2(m-1)+s+3k (0<=k<=m-1 since m>=4); with at least two F the exact
interval above is full and contains 4m. Contradiction.

For P>=2, a 2-degenerate simple graph has at most 2P-3 edges:
remove vertices of degree <=2 successively, charging at most
two per removal except the last two, which charge at most one
and zero. Hence at least 5P-2(2P-3)=P+6 actual links must leave
the pentagon set. Theta port capacity is 5T, giving

    P <= 5T-6, and n=5P+7T <=32T-30.

If P=1, its five links require at least three theta neighbors
by the at-most-two multiplicity restriction, which also implies
n<=32T-30. The P=0 case is eliminated by the parent's all-theta
theorem. Thus under these hypotheses

    T >= ceil((n+30)/32), and T>=2.

A counterexample with such a spanning partition cannot contain
just one theta cluster. More generally if the theta-induced
link multigraph has h connected components, its at least T-h
internal edges give at most 3T+2h outgoing links, yielding
P<=3T+2h-6 when P>=2. This is a necessary count only; it neither
constructs a counterexample nor proves the unrestricted conjecture.

## 4. Reproduction and limitations

    python3 -I research/mixed_turn_spectrum/verify.py

Local output:
- 50 exhaustive bases, 240 exhaustive transition checks,
  20 exact local port-pair path enumerations.
- 376607 unordered profiles with q>=2 for m=2..22,
  241019 satisfying U>=2L, 3 exceptions (the B+D digon
  and pure-C m=5,21). This bounded regression is separate
  from the all-order proof.
- Local verifier Git blob 1b37c1bad655a64dc9b29a2faff6899314c920f4,
  independently matched to the uploaded file.
  SHA256 ecd5f636b3c4197660eb1308758188834d1b879e52c7bff4c0a46df101f4f766.

The new results are written proofs with finite checks; no new Lean
compilation, complete independent enumeration of the old packets,
external review, or historical priority claim. The remaining issue
is to force a compatible simple cycle with nonnegative turn balance
(or an exact dyadic length in the negative-balance regime), and to
remove the spanning cluster and cubic assumptions. The new criterion
does not guarantee such a quotient cycle exists.

Astra run 49378627091 freshly checked: all three jobs completed with
failure; all three artifacts remain unexpired. The previously confirmed
credit_balance_exhausted status is inherited, not reread from artifact
contents. No paid submissions, Codex Cloud calls, secret access,
workflow changes or merges were performed.
