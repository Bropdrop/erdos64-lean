# Packet 075 — exact mixed-cycle gap and sharp block-density threshold

14 December 2026. New restricted all-scale written theorem with complete
finite local certificates and sharp negative controls. Not Lean-formalized
or externally peer-reviewed. No solution of Erdős #64 is asserted.

## Starting revisions and evidence levels

The following exact current heads were independently retrieved:
- research/odd-descent: 666770811c5f20e715207462d431ccf3a34af565
- research/cycle-factor-061: 0b5b63d86bc7df568f1b9e93ec646c266eedbe46
- research/short-arms-067: 3ff9d11db2ad718d61d22459b0fcbde7b86aae83
- research/unequal-boundary-068: 07b9c6d155b161e4079aee3a614175f74f1451d4
- research/boundary-expansion-069: b8521979be29a966366a7d7f7aac2ab142cfb36f
- research/mixed-block-lift-073: 6cdd7d1615f002746124d987424ab55357481b1f
- research/one-block-exact-074: 82fe3df6df6e306cfc54485baa4f5337a2c828af (base).

Packets 048–051 distinguish their Lean link-chain and path-packing
theorems from their written structural implications. Packet 061's
primitive C5/C7 quotient result is conditional and computer-assisted.
Packets 067–069 establish unequal-arm negative controls and conditional
completion bounds, not global reducibility. This iteration prioritizes
the exact mixed-block length problem of packets 072–074. It independently
recomputes the local K4-block classification and terminal spectra; the
ambient disjointness and separation results of packet 072 are dependencies
only of the structural application, not of the local lifting theorem.

## Model

Consider a simple cyclic quotient of r=2^k distinct, vertex-disjoint
pieces, k>=2. Exactly b>=1 pieces are dyadic-free 28-vertex blocks
(each consists of four disjoint C7 rings linked by a matching with one
edge per edge of a quotient K4). The other r-b pieces are ordinary
C5 or C7 rings. Fix one actual joining edge per consecutive pair of
pieces. These edges form a matching and meet the block pieces at their
degree-two ports. Ignore any other ambient edges.

A direct piece lift consists of the selected joining edges and a
simple internal path between the two selected contacts at each piece.
The pieces are disjoint, and each is visited once. Therefore every
choice of such internal paths produces a single actual simple cycle.
Conversely a direct piece lift has exactly this form. Charge one
outgoing joining edge to each piece.

For each block let S_j be its exact terminal path-length spectrum
plus one, with s_j=min S_j and t_j=max S_j. For each ordinary ring
let its short and long contributions (a_i,c_i) be one of

    (2,5), (3,4), (2,7), (3,6), (4,5).

Set A=sum a_i, C=sum c_i, D=4(r-b)-A, W=C-A, and let u,v,w
count ordinary increments c_i-a_i equal to 1,3,5 respectively.
The exact minimum and maximum direct-lift lengths are

    L = A + sum s_j,
    M = C + sum t_j.

The exact set of direct-lift lengths is A + sum S_j + U, where U
is the subset-sum set of the ordinary increments. In particular
L and M are attained, not merely bounds.

## Theorem A — endpoint-only criterion for any number of blocks

For every r=2^k>=4 and every 1<=b<=r in this model,

    a direct dyadic lift exists
        iff L <= 4r or M >= 8r.

Equivalently, failure is exactly the strict gap

    4r < L <= M < 8r.

Furthermore if u<=3, a dyadic lift always exists.

### Complete local certificate

Independently recompute the possible blocks. Label each ring's three
contacts by the increasing indices of its three other rings. Rotate
its first contact to zero and reflect its second into the nearer
half of the odd ring. This gives exactly 6 or 15 profiles on C5 or
C7: the first contact fixes the rotation, and the nonantipodal second
contact fixes the reflection. All (6+15)^4=194481 assignments are
covered. The four quotient triangles and three unoriented Hamiltonian
cycles of K4 are tested by exact short/long arc convolution, each of
whose lengths is a simple graph cycle. Only six profiles survive,
all heptagonal; independent unrestricted graph cycle DFS confirms
the absence of a dyadic cycle in each.

For every survivor enumerate all simple internal paths between its
16 degree-two ports using visited-vertex masks, without a path-length
cutoff. The 720 unordered port pairs yield 30 distinct spectra S.
Exact integer-bitset checks establish the following local facts:

    2 <= min S <= 8; 23 <= max S <= 28;
    max S - min S >= 18;
    consecutive elements of S differ by at most 5;
    S + {0,1} contains [10,24] intersect Z;
    S + {0,3} and S + {0,5} each contain [17,23] intersect Z.

There are exactly 185 distinct sums of two spectra (900 ordered
pairs), each containing [19,46] intersect Z. There are exactly
435 distinct sums of three spectra (27000 ordered triples), each
containing [24,69] intersect Z. Deduplication is by equality of
the complete bitsets; this preserves the exact length universe.

### Proof for r>=16

First, if u>=4, use any one block and four unit increments. Its
spectrum S plus the integer interval [0,4] is the complete interval
[min S,max S+4], because every consecutive gap of S is at most five.
Adjoining another block spectrum extends the interval to the sum
of the respective endpoints, since its consecutive gaps are at most
five, less than or equal to the existing interval width plus one.
Adjoining any remaining increment of size 1,3 or 5 likewise extends
the interval. Inductively the full direct-lift spectrum is exactly
[L,M] intersect Z. We always have

    2r <= L <= 8r,      M >= 4r+19b > 4r.

Thus either 4r lies in the interval (if L<=4r), or 8r lies in it
(if M>=8r). If neither inequality holds, every direct length is
strictly between consecutive powers 4r and 8r.

Now suppose u<=3. Every nonunit ordinary turn has a_i<=3 and
c_i>=5. Always D>=r-b-u and W>=D, the latter because every c_i>=4.

Case b=1. The target residual 4r-A equals 4+D. If u>=1, seed
the interval [10,24] using one unit increment and the single
block. Every other increment is at most five, so the interval
extends to [10,24+W-1]. As D>=r-1-u>=12 and W>=D, the target
lies in that interval. If u=0, seed [17,23] with any one
ordinary increment d in {3,5}. The extended interval
[17,23+W-d] contains 4+D because D>=r-1>=15 and W>=D.
Thus 4r occurs in both cases.

Case b=2. The sum of the two block spectra contains [19,46].
Adjoining every ordinary increment extends this interval to
[19,46+W]. The residual 4r-A=8+D is at least 19, because
D>=r-2-u>=11, and is at most 46+W. Thus 4r occurs.

Case b>=3. Start with the certified three-block interval
[24,69]. Inductively each additional block preserves an
interval and expands it to contain [8b,23b]: its minimum is
at most eight and maximum at least 23, and its gaps are at
most five. Then add the ordinary increments. The direct
length spectrum contains the full interval

    [8b+A,23b+C].

The lower endpoint is at most 8r, and the upper endpoint
is at least 4r+19b. Also

    A <= 3(r-b)+u,
    C >= 5(r-b)-u.

If 5b+u<=r then 8b+A<=4r, so 4r is in the interval.
Otherwise it suffices to show 18b>=3r+u, which gives
23b+C>=8r. For r=16 this follows from b>=3,u<=3:
18b>=54>=48+3. For dyadic r>=32, the assumed
5b+u>r implies 18b>18(r-u)/5>=3r+u, because
3r>=23u (r>=32 and u<=3). Thus 8r is in the interval.

These cases show that u<=3 always gives an actual dyadic
lift, and the endpoint condition necessarily holds because
a lift has length in [L,M] and the strict gap has no power
of two. Together with the u>=4 argument this proves the
theorem at every dyadic scale r>=16.

### Complete short-scale certificate

For r=4 and r=8, compute the exact set of b-block sum
spectra for every b=1..r by repeated exact Minkowski sum.
Deduplicate only by bitset equality. For each spectrum and
each weak five-part composition of r-b (ordinary turn
types), compute the exact sum. This covers every selected
piece configuration, since the order of disjoint passages
cannot change the sum. All 6773 r=4 and 239926 r=8 cases
agree with the endpoint criterion (zero failures at r=4,
87 at r=8, all with b=1). The greatest possible simple
cycle length is 28r<=224, so the checked powers are exhaustive.

The additional u<=3 assertion for r=4 follows from zero
failures. For r=8, a failure has b=1 (as checked), and
L>32 implies D<s_1-4<=4, i.e. D<=3. Since r-b=7, the
number of nonunit increments is at most D<=3, giving
u>=4. This proves the assertion at both short scales. QED.

## Theorem B — sharp universal density threshold

Every mixed dyadic quotient cycle in this model is guaranteed
to lift if and only if its block count is at least

    b_min(r) = ceil((3r-1)/17).

Here "guaranteed" means for ALL allowed block terminal pairs
and ordinary turns, not for every individual instance below
the threshold.

### Sufficiency

Each block has spectrum width at least 18 by the exact
local certificate; every ordinary turn has width at least one.
Therefore

    M-L >= 18b+(r-b) = r+17b.

If the endpoint criterion were to fail, the integer endpoints
would satisfy L>=4r+1 and M<=8r-1. Thus M-L<=4r-2,
which implies 17b<=3r-2. This is incompatible with
17b>=3r-1. Theorem A completes the proof.

More precisely, every failure necessarily satisfies

    D < sum_j(s_j-4) <= 4b,
    17b+2v+4w <= 3r-2,

where v,w count the nonunit ordinary increments 3,5.
The second inequality follows from the exact width
M-L=sum_j(t_j-s_j)+u+3v+5w >= r+17b+2v+4w.
These restrictions are stronger than the older sufficient
density 4/19 from packet 073. The asymptotic sharp density
is 3/17 (about 17.647%).

### Sharpness, with actual graph controls

For every dyadic r>=8 and every integer 1<=b<=floor((3r-2)/17),
construct b disjoint copies of the block with the increasing
neighbor-order contact profile

    ((0,1,3),(0,3,1),(0,2,3),(0,2,6)).

Number its four heptagons consecutively from zero. Ports 5
and 18 have exact contribution spectrum [7,25] intersect Z,
as verified by exhaustive path DFS. Thus their width is exactly
18, achieving the certificate's lower bound.

Use d=3b-1 ordinary pentagons at distance-two contacts (0,2),
and r-b-d ordinary heptagons at distance-three contacts (0,3).
These counts are nonnegative, because b<=floor((3r-2)/17)
implies 4b<=r+1. Join all pieces in one simple quotient cycle
using their designated contacts. No other edges are added.
The exact extremes of crossing cycle lengths are

    L = 7b+3d+4(r-b-d) = 4r+1,
    M = 25b+4d+5(r-b-d) = 5r+17b+1 <= 8r-1.

Consequently no crossing cycle is dyadic. Any simple cycle
meeting multiple pieces must traverse all the joining links:
every piece cut has even crossing count and there are precisely
two exterior links per piece. Hence its internal visits are
single simple passages and it is a direct lift. Cycles confined
to one piece are also dyadic-free (the block classification
and the odd ring lengths). This constructs a dyadic-free
subcubic graph for every such r,b, not merely a failing length
formula. The graphs have degree-two vertices and are NOT
counterexamples to Erdős #64.

For r=4 the threshold is one and there is no positive b below
it. Thus the sharp threshold holds at all dyadic scales r>=4.

The checker independently constructs the r=8,b=1 example
on 73 vertices and enumerates its complete simple-cycle
spectrum, with no dyadic cycle. It also replays the exact
convolutions at the maximal failing b for r=8,16,32,64,128,256:

    r      b      L       M
    8      1      33      58
    16     2      65      115
    32     5      129     246
    64     11     257     508
    128    22     513     1015
    256    45     1025    2046

These tests validate the family at selected scales; its
all-scale absence of dyadic cycles follows from the written
proof, not extrapolation.

## Structural application and precise remaining gap

Assume the primitive cubic C5/C7 factor hypotheses of packet 061
and the mixed quotient construction of packets 072–073. In a
dyadic-free ambient graph every dyadic mixed quotient cycle
meeting at least one block must have at most floor((3r-2)/17)
blocks and, for EVERY selection of actual ordinary links,
must satisfy the two failure inequalities above and u>=4.
This improves the previously known density bound and applies
even if some ordinary quotient vertices have degree greater
than three.

Additionally, if p ordinary pentagons and h chordless ordinary
degree-three heptagons occur on such a cycle, then

    2p+h <= 8b-2.

Indeed each pentagon contributes at least one unit to D,
regardless of contact selection. At each such heptagon the
seven matching sites are partitioned into three neighbor
bundles of size at most three, by the earlier multiplicity
and block separation results. If every pair of contacts
from the two cycle bundles had shorter distance three,
they would form a complete bipartite subgraph of the
distance-three graph on seven sites (a 7-cycle). Such a
bipartite subgraph uses at most three sites, contradicting
the seven contacts after adding the third bundle of size
at most three. Thus some choice contributes at least one
unit to D. Among the h heptagons, take an independent set
along the selected cycle of size at least ceil(h/2):
removing at least one block leaves disjoint paths. Their
incident cycle bundles are disjoint and the choices can
be realized simultaneously. Hence some selection has
D>=p+ceil(h/2). For failure D<=4b-1 must hold for this
selection as well, giving the inequality. This generalizes
packet 074's one-block restriction without assuming every
ring has quotient degree three.

For a global minimum counterexample the smaller simple
mixed quotient has minimum degree at least three under
the earlier hypotheses, so it contains a dyadic cycle.
The missing step is a choice or transformation of that
cycle forcing sufficient block density or endpoint/width
conditions, OR a separate exact reduction when its cycle
has no blocks. The explicit sharp families explain why
unrestricted direct lifting cannot be the missing step:
extra cubic edges or a different cycle must be exploited.
No existence of suitable C5/C7 factors in arbitrary graphs
is claimed, and higher-degree original graphs remain open.

## Reproduction

Run from repository root with Python 3 standard library:

    python3 -I research/independent075/verify_density.py

Actual local run passed:
- 194481 normalized K4 profiles; six survivors;
  720 port pairs; 30 distinct spectra.
- 185 two-block sum spectra; 435 three-block sum spectra.
- 6773 and 239926 complete short-scale sum cases.
- 682380 additional r=16 one-/two-block regression cases
  (2063 genuine failing instances, no criterion mismatch).
- Six sharp negative family scales and unrestricted graph
  cycle DFS of the 73-vertex control.

Locally executed verifier Git blob:
68b606a367334a828ecfaaa96a8fa8ab8541b092
SHA256:
02d391adf57987ac190ccc34eeb10cb09846818b4dd8d9d4610050daa38d77bf.
The connected repository fetch confirmed the identical blob.

This is a written proof supported by exhaustive finite
certificates, not a Lean kernel theorem. I selected exact
mixed-block classification over continuing numerical
boundary expansion for the 46-vertex packet 067 control.
No merges, Codex delegation, or paid API calls performed.
Run 49378627091 was rechecked: all three jobs completed
with failure, and all three artifacts still exist; the
previously established credit_balance_exhausted diagnosis
remains unresolved. No paid model output was used.
