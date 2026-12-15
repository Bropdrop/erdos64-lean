# Vertex-disjoint exceptional C circuits and compatible pentagon corridors

15 December 2026. New restricted written proofs with independent local
Python checks; not Lean-formalized, externally reviewed, or a resolution
of Erdős #64. No historical priority claim.

## Sources and scope

Base: PR #43 at 3bc143d8a6949a85d3e84adeab33cd21517aea89 (mixed-turn
spectra). Freshly resolved research/odd-descent =
666770811c5f20e715207462d431ccf3a34af565 and research/cycle-factor-061 =
0b5b63d86bc7df568f1b9e93ec646c266eedbe46. Read packets 067 and 068 at
3ff9d11db2ad718d61d22459b0fcbde7b86aae83 and
07b9c6d155b161e4079aee3a614175f74f1451d4, the current status on main
2467962dc743c834931cdc79edc302e236722802, and the parallel matching
continuation's MIXED_RESIDUAL_PORTS.md at ab43ecf3a9151c041ba03f66c9d13f6bee846841.
The 048–061 Lean and written results and 067–068 finite certificates retain
their original status; they are not rebuilt here. This iteration chooses a
different structural obstruction than the unequal-arm exterior paths.

Use disjoint theta(2,3,3) blocks with paths u-a-v, u-b-c-v, u-d-e-v,
and possibly pentagons. Links form a matching on distinct ports, and
join different blocks. Charge one outgoing link to each visit.
The charged theta spectra are A={3,4,6,7} (a with any other port),
B={2,5,6} (bc,de), C={3,5,6} (bd,ce), D={4,5,7} (be,cd).
For pentagons E={2,5} (adjacent ports), F={3,4} (nonadjacent).
We assume the host contains no simple cycle of length 2^k, k>=2.
Extra unused edges cause no difficulty.

## 1. Exceptional direct C circuits are vertex-disjoint

Call a simple cycle of the direct theta-link multigraph exceptional if
all its turns are C and its length is (4^j-1)/3, j>=2. A proper cycle
for the local color classes {a},{b,e},{c,d} avoids D. The parent
all-order arithmetic (PR #42, section 2; PR #43, section 2) implies
that every proper direct theta cycle in a dyadic-free host is exceptional.
At every port a C continuation is unique (bd or ce); distinct simple
C cycles are therefore edge-disjoint, because a shared link forces
the same continuation in both directions. The previous density proof
allowed two exceptional cycles through the same block. We eliminate
that possibility.

**Theorem.** Any two distinct exceptional direct cycles have disjoint
sets of theta blocks.

**Case I: exactly one shared block.** The cycles have lengths m,n>=5;
assume n>=m. They use both C pairs bd and ce at the shared block.
Replace the two original C passages there by the two edges bc and de.
These are vertex-disjoint paths, and each connects one port of each
original cycle. The result is one simple host cycle traversing both
quotient circuits, not two cycles: every other block is visited once,
and the shared block uses two disjoint edges. All other passages have
C spectra. Charging the two outgoing links at the shared block gives
a fixed contribution 4. Hence the exact attainable lengths are

    4 + (m+n-2) copies of C
    = [3(m+n)-2, 6(m+n)-8] minus {3(m+n)-1}.

For r>=2 the sum of r copies of C'={0,2,3} is [0,3r] minus {1}.
The base r=2 is direct and addition of C' preserves the shape:
the intervals [2,3r] and [4,3r+2] and [5,3r+3] fill the upper
interval, with 0 isolated. This proves the displayed formula.
Since 3n+1 is a power of two, so is 6n+2. It is at least the
lower endpoint plus 2 (m<=n), and at most the upper endpoint
(m>=5). Thus this actual two-passage lift contains a dyadic cycle,
contradiction.

**Case II: two or more shared blocks.** On the first simple circuit,
take the segment between any two consecutive shared blocks x,y; no
internal block of this segment belongs to the second circuit. Each
of the two complementary x-y arcs on the second circuit can be
combined with that segment to make a simple quotient cycle (allowing
a digon with two distinct links). At x and y, the crossed turns are
B or D, since the original two C passages use disjoint pairs bd,ce.
Choosing the alternative arc flips both B/D types. All other turns
are C. If the two choices are BB versus DD, use BB. Otherwise both
choices have one B and one D; use the longer arc of the second
circuit, which has at least three links since its length is >=5.

For completeness the exact elementary sums needed here are:
BB alone contains 4. For k>=1,

    B+B+k C = [4+3k,12+6k] minus {5+3k}
    B+D+k C = [6+3k,13+6k].

For k=1 both follow by direct addition; adding C'={0,2,3} preserves
the normalized shapes (interval minus 1 and full interval).
For the BB formula U>=2L+4; the first power at least L works
unless it is the missing L+1, in which case its double works.
For the BD formula U>=2L; the full interval has a power.
Our choice never uses the exceptional BD digon. Each simple
quotient cycle lifts with independent internal paths, as in the
parent. This is a contradiction in all cases. QED.

## 2. Stronger all-order theta density

Let t count selected theta blocks, q direct links, and h components
(including isolated blocks). Delete one link from each exceptional
direct cycle. By the theorem these cycles are vertex-disjoint and
have at least five vertices each, so at most floor(t/5) links are
deleted. No proper cycle survives. The local Yeo splitting-vertex
theorem (Di Guardia et al., FSCD 2025, Theorem 16,
https://doi.org/10.4230/LIPIcs.FSCD.2025.16) applies to the remaining
loopless locally colored multigraph. As in PR #42, a graph with no
proper cycle and local color classes of size at most two has at most
2(t-h) edges: induct on connected components using a splitting vertex;
each component after its removal attaches with at most two edges of
one color, and the induced smaller graphs with the vertex have disjoint
edge sets. The one-component deletion case removes at most two edges.
The bound also holds for isolated vertices. Deletion cannot decrease h.

Restoring the removed links gives the improved bound

    q <= 2(t-h) + floor(t/5)
    5t - 2q >= t + 4h - 2 floor(t/5) >= 3t/5 + 4h.

The previous coefficient was floor(2t/5) and boundary slope 1/5.
This improvement applies to any selected disjoint theta region.
In the finite simple subcubic setting the quantity 5t-2q equals
external edge boundary plus cubic degree deficit.

## 3. Compatible pentagon corridors

A corridor is a simple block-quotient path between distinct theta
blocks whose internal blocks are pentagons. Choose a collection
whose internal pentagon sets are pairwise disjoint, with distinct
theta contact ports for all corridors and direct links. Require each
corridor's internal E and F turn counts e,f to satisfy e>=2f.
Include the direct theta links as length-one effective edges and
suppress the internal pentagons of the selected corridors to get
a loopless theta multigraph R. Let s be the number of corridors,
and now h count components of R.

Every proper simple cycle of R involving a corridor expands to
a simple original block-quotient cycle: each theta is visited once
and no pentagon is repeated. The expanded cycle has no D theta
turns, at least two theta turns, and at least one E turn (a nonempty
corridor with e>=2f necessarily has e>=1). Its turn balance is
a+2b+e-2f>=0, summing the corridor inequalities. PR #43's exact
mixed theorem supplies a dyadic simple lift; its two exceptions do
not apply with an E turn. Thus any proper cycle in R is a direct
exceptional circuit. They are vertex-disjoint by section 1. The
same splitting argument gives

    q+s <= 2(t-h)+floor(t/5).

No assertion about intersecting corridors or repeated pentagon
visits is made. The corridor theorem depends on the parent
mixed-turn theorem; the verifier here does not re-prove that
parent's full mixed arithmetic.

## 4. Improved eligible-edge density in cubic hosts

Assume additionally a finite simple triangle-free cubic dyadic-free
host. Use the parent pentagon-cluster classification (at
f05e8bc2efb4aac80919dfce88c3563d8c4fb74c,
research/terminal_pentagon_lifting/pentagons/PENTAGON_CLUSTERS.md):
all pentagon-edge components are disjoint induced pentagons or
theta(2,3,3) blocks. Let p,t,r count pentagon blocks, theta blocks,
and vertices on no pentagon respectively; n=5p+7t+r. Let H be the
set of edges on no pentagon. This classification is an explicit
inherited written dependency, not proved anew here.

Let x be the number of theta-pentagon links and y the number from
theta blocks to the r ordinary vertices. All theta ports are
saturated, so 5t=2q+x+y. We choose a one-pentagon E corridor for
each pentagon having at least four theta-facing ports. To see why
this is possible, any three ports on a pentagon contain a
nonadjacent pair. Such a pair and any theta turn lift a quotient
digon to a C8, because 8 belongs to F+S for S=A,B,C,D. Thus at
most two links join any one pentagon to any one theta. Among four
or five selected pentagon ports, the adjacency graph on the
selected ports is connected (a path or cycle). If all its adjacent
pairs faced the same theta, all selected ports would face the
same theta, contradicting the at-most-two bound. So there is an
adjacent pair facing distinct thetas, giving the desired corridor.

Different pentagons use distinct theta ports, and all these
corridors are compatible. Let s be their count and h the number
of effective theta components including isolated blocks (h=0 if
t=0). Each pentagon with i theta links contributes i-2 to x-2s if
i>=4 and i otherwise; either is at most 3. Hence x-2s<=3p, and
y<=3r. Section 3 implies

    3p+3r >= x+y-2s
            = 5t-2(q+s)
            >= t+4h-2 floor(t/5)
            >= 3t/5+4h.

Substitute n=5p+7t+r to obtain

    24t <= 3n+12r-20h.

Every pentagon block has five pentagon edges and every theta
has eight, so |H|=3n/2-5p-8t=n/2-t+r. Consequently

    24|H| >= 9n+12r+20h,
    |H| >= ceil(3n/8).

The previously indexed coefficient was 13/36; this gives 3/8,
using the all-scale assumption, not just a fixed cycle cap.
For a spanning pentagon/theta partition (r=0), the same inequality
gives 3t+20h<=15p, or p>=t/5+4h/3. In particular, in this class
the ratio constraint from theta ports is strictly stronger than
the parent direct-link bound.

Neither this density result nor the corridor theorem supplies a
minimum-degree-three reduction for arbitrary graphs. The value
3/8 is not claimed sharp; no improved matching-size bound is
claimed without a separate matching proof.

## 5. Reproduction and evidence

    python3 -I research/disjoint_c_exceptions/verify.py

Locally executed independent standard-library Python:
10 actual local path spectra; 201 arithmetic profiles (k=0..200);
19,776 switch cases; 3,240 pentagon contact cases; all passed.
The all-order arguments above, rather than bounded checks,
establish the new claims. The file also checks explicit increments
for shared-block splices at exceptional lengths 5,21,85,341.
Local Git blob: 6c65d606c089087c0e3adc588001bb276dd57da4.
No Lean compilation, full re-verification of inherited packets,
or external review in this iteration.

Astra's run 49378627091 remains subject to the previously
confirmed credit_balance_exhausted stop; no new paid call,
Codex Cloud invocation, secret access, workflow changes, or merge.
The remaining target is to force additional compatible corridors
or a dyadic lift from the remaining nonexceptional negative-balance
cycles, and to remove the cubic/pentagon hypotheses.
