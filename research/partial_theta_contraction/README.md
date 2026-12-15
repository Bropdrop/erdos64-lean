# Exact partial-theta contraction windows

15 December 2026. Restricted all-order written theorem, finite local
cross-checks; not Lean-formalized or externally reviewed. No claim of
historical priority or a resolution of Erdős #64.

## Scope and sources

Fresh heads: main 2467962dc743c834931cdc79edc302e236722802,
research/odd-descent 666770811c5f20e715207462d431ccf3a34af565,
research/cycle-factor-061 0b5b63d86bc7df568f1b9e93ec646c266eedbe46.
Read packet 067 (PR #17, 3ff9d11db2ad718d61d22459b0fcbde7b86aae83)
and 068 (07b9c6d155b161e4079aee3a614175f74f1451d4), the status index,
PR #42, #43 and #44. Base: #44 at
141c228e8e88a4e2d41860633adc46faa9d54417. The old 048–061 Lean
implications, written results and 067–068 finite certificates retain
their respective evidence statuses; not rebuilt. This iteration
addresses ordinary vertices and arbitrary subsets of cluster contractions
rather than extending the unequal-arm completion search.

Theta blocks have paths u-a-v, u-b-c-v, u-d-e-v. Their five ports
a,b,c,d,e are degree two internally. Selected exterior edges meet a
port at most once. Other vertices in a quotient need not lie in any
cluster. For a simple quotient cycle of length m>=4, call each
contracted theta vertex a theta visit and each uncontracted vertex a
singleton visit. Fix an actual representative of every quotient edge.
If there are s theta visits and m-s singleton visits, its exact
single-pass lift spectrum is

    (m-s) + a A + b B + c C + d D,  a+b+c+d=s,

where plus denotes Minkowski sum and counts here are not port labels.
The charged local spectra are A={3,4,6,7} (port a with another port),
B={2,5,6} (bc,de), C={3,5,6} (bd,ce), D={4,5,7} (be,cd).
A singleton charges exactly one outgoing edge. Distinct blocks/vertices
and distinct contacts guarantee an actual simple cycle for every sum.

## 1. Exact universal coverage windows

**Theorem.** Let m be a power of two, m>=8. Every turn profile on a
simple quotient m-cycle with s theta visits has a dyadic lift if and
only if

    s=0, or m <= 5s and 3s <= m, or 3m <= 5s.

For m=4 the universally safe counts are exactly 0,3,4. In particular,
for m>=8, universal coverage holds for the two closed fractional
windows [1/5,1/3] and [3/5,1], plus the all-singleton case.
Necessity means there are actual deficient ring controls at every
excluded count; it does not assert the existence of saturated
counterexamples.

**Proof (sufficiency).** For s>0 the minimum and maximum attainable
lengths are

    L = m+s*2-b+d
    U = m+5s+a+d.

In particular m+s<=L<=m+3s and m+5s<=U<=m+6s.
For s>=3 use the exact interval-with-holes theorem of PR #43
(only A,B,C,D here); shifting by m-s leaves its hole offsets unchanged:

    B only: L+1,L+2,L+5
    B plus exactly one A or D: L+2
    B/C only, c>=1: L+1
    D only: U-1
    all other profiles: no holes.

These are written inherited interval identities with a finite
induction-base/transition proof, not assumed from bounded testing.

If m<=5s and 3s<=m, then L<=2m<=U. For m>=16, the target
2m is not a lower hole: in the B-only case its offset m-s
is >5; in the B plus one A/D case it is at least m-s-2>2;
in the B/C case it is at least m-2s>1. In the D-only case
U-1=m+6s-1 is odd, so cannot equal 2m. For m=8 the low
window has exactly s=2. Each of the ten unordered two-turn
sums contains 10, so its singleton shift by six contains 16
(direct finite calculation, independently checked).

If 3m<=5s, then L<=4m<=U. Here s>=3 even at m=4.
For B-only the target's offset is 3m-s>=2m>5; for B plus
one A/D it is at least 3m-s-2>=2m-2>2; for B/C it
is at least 3m-2s>=m>1. The D-only upper hole is again odd.
Thus 4m is attained. The s=0 case uses the original m-cycle.

**Proof (necessity and actual controls).** For m>=8 and
0<s<m/5 choose all C: every length is strictly between m
and 2m. For m/3<s<3m/5 choose a=b=0,

    d=max(0,m-2s+1), c=s-d.

The strict lower inequality gives d<=s, and L=m+2s+d>2m.
If d=0, U=m+5s<4m. Otherwise s<=m/2 and
U=2m+3s+1<=7m/2+1<4m (m>=8).
Hence no power of two is attained. For m=4,s=1 choose A,
and for s=2 choose BB; both miss 8 and 16.

For each such profile, start with a simple abstract ring of m vertices;
replace s of them by disjoint theta blocks with the prescribed pair
of ports, leaving the other m-s as singletons, and join consecutive
pieces by one edge each. The graph is simple and subcubic. Any cycle
using a link projects to a nonempty closed trail in the simple ring,
with no repeated links, and therefore traverses the entire ring
exactly once. Its exact spectrum is the specified sum. Internal theta
cycles have lengths 5,5,6 only. Thus these graphs are genuinely
dyadic-free, but have positive cubic deficit. This proves the sharp
universal-count statement for the specified model at every scale. QED.

## 2. Arbitrary-subset contraction consequence

Let G be a hypothetical globally minimum-order counterexample among
ALL finite simple graphs of minimum degree at least three. Assume
additionally G is cubic and triangle-free and choose any nonempty
collection of vertex-disjoint induced theta(2,3,3) blocks in G.
No spanning partition or assumption on the rest of G is required.
Contract exactly the chosen blocks, delete internal loops, and merge
parallel edges to obtain a simple quotient Q.

**Lemma.** Q has minimum degree at least three.

Every vertex not contracted retains its degree three. Indeed if it
were adjacent to two ports of one contracted block, those two edges
and an internal path between the ports would create a triangle for
B, a C4 for A or C, or a C8 for D (use the charged spectra plus one).
All are forbidden in G. Every contracted theta has exactly five
external links. Between two distinct contracted theta blocks at most
two links are possible by the local digon calculation in PR #42:
the only dyadic-free theta-theta pair of turns is B+D, and a triple
of links would require all three unordered port pairs at either
endpoint to be B or D. The B/D pairs form a four-cycle on b,c,d,e
and contain no triangle. Thus the five links reach at least three
distinct quotient neighbors. This proves the lemma.

By strict global order minimality Q has a dyadic simple cycle of
length m. It cannot have s=0, for that would already be a cycle in
G. By section 1 every such cycle must satisfy

    m>=8: 1<=s<m/5 or m/3<s<3m/5;
    m=4: s=1 or 2.

This holds for EVERY nonempty selected subset, not just contraction
of all theta blocks at once. Each simple quotient cycle can be tested
using every compatible choice of representative links, because no
block is revisited. In particular an argument forcing a dyadic
quotient cycle within one of the two coverage windows would close
this reduction. The lemma uses global minimality over mixed-degree
graphs; a cubic-only minimality argument is insufficient.

## 3. Complete residual square profiles

The m=4,s=1 residual is exactly A, since the singleton shift is 3
and a local charged cost of 5 is necessary and sufficient for 8.
In particular the quotient square uses the short-branch port a.

For m=4,s=2 the only failing unordered profiles are BB, BC, CD
(the ten unordered pair sums give this finite exact list).
If the two theta vertices of such a square are adjacent by a
doubled bundle, the bundle is B at one end and D at the other.
At the B end, any other cycle contact is either a (both choices A)
or gives turns C,D. At the D end the other contact is either a
(both A) or gives turns B,C. If either endpoint uses a, both
representatives lift dyadically. Otherwise there are exactly two
correlations: (C,B)/(D,C) or (C,C)/(D,B). Only the former can
survive, by the pair list. Thus the two residual profiles must
be BC and CD, with the fixed B/D orientation, and both
singleton-side contacts avoid a. This is an exact restriction
on the actual choice of parallel representative, not a claim that
the residual square is impossible.

## 4. Evidence and limitations

Run python3 -I research/partial_theta_contraction/verify.py.
The locally authored standalone checker uses actual local simple-path
DFS and bitset Minkowski sums, independently cross-checks the parent
interval formula, verifies the sharp windows through m=64, checks
explicit bad profiles and exhausts the doubled-bundle contact choices.
Results: 10 local path spectra; 814370 formula profiles; 878695
dyadic quotient profiles; 56 unsafe count controls; 72 doubled-bundle
cases, 16 survive. These are profile counts, not graph-isomorphism
counts. The theorem at unbounded m follows from the written proof.
The ring controls have a proof of their exact actual cycle spectrum;
they were not subjected to separate full graph DFS here.

No new Lean compilation, full historical replay or external review.
Astra run 49378627091 remains blocked by the previously verified
credit_balance_exhausted outcome (three unexpired artifacts checked);
no paid request, Codex Cloud invocation, key access, workflow change,
or merge was performed. The remaining obstacle is a structural
argument forcing a covered quotient cycle for some selected subset,
or handling the unsafe windows and the unrestricted noncubic case.
