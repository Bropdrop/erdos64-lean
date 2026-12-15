# Independent review of PR44: disjoint C exceptions and corridors

15 December 2026. Read-only review of GitHub sources; no remote writes or
paid API requests. This is separate internal mathematical review, not Lean
formalization, external human peer review, or a solution of Erdős–Gyárfás.

**Verdict: accept the vertex-disjointness theorem, the improved regional
link bound, the compatible-corridor application, and the cubic 3n/8 edge
bound with their stated inherited dependencies.** The two routing arguments
produce actual simple cycles. Two scope qualifications should be added to
the general regional discussion; neither changes the cubic corollary.

## 1. Pinned sources and evidence status

Reviewed branch: `research/disjoint-c-exceptions-corridors`, PR 44.

Commit: `141c228e8e88a4e2d41860633adc46faa9d54417`.

| Source | SHA-256 | Git blob SHA-1 |
| --- | --- | --- |
| [README.md](https://github.com/Bropdrop/erdos64-lean/blob/141c228e8e88a4e2d41860633adc46faa9d54417/research/disjoint_c_exceptions/README.md) | `efb8fe44a06706e100a06209b6d963714e8db2edd95eae37b3c767618ad0fc2c` | `5102a9867c1db6a1a7bc9f61d57155f06c364cd9` |
| [verify.py](https://github.com/Bropdrop/erdos64-lean/blob/141c228e8e88a4e2d41860633adc46faa9d54417/research/disjoint_c_exceptions/verify.py) | `c0d37b011b7ef6c3e4ce539a6c12fb75402db5aae6ae95c9877ecfac960b943a` | `6c65d606c089087c0e3adc588001bb276dd57da4` |

The relevant mixed-cycle criterion was read at parent commit
`3bc143d8a6949a85d3e84adeab33cd21517aea89`,
[research/mixed_turn_spectrum/README.md](https://github.com/Bropdrop/erdos64-lean/blob/3bc143d8a6949a85d3e84adeab33cd21517aea89/research/mixed_turn_spectrum/README.md).
Its fetched UTF-8 SHA-256 is
`19df975253d1b12c4006d495e9dc7266a68c759831d6f17985aa6cf1387e72c1`.
The application of that criterion is checked below; its complete finite
transition certificate was not replayed as part of this review.

Further inherited inputs are the pentagon-cluster census at
`f05e8bc2efb4aac80919dfce88c3563d8c4fb74c` and the locally colored form
of Yeo's theorem. The direct reduction from ordinary Yeo to the needed
sparsity estimate was already independently reviewed in our theta-region
packet. Sources: <https://doi.org/10.1006/jctb.1997.1728> and
<https://doi.org/10.4230/LIPIcs.FSCD.2025.16>.

The universal conclusions rest on the written routing, arithmetic, and
counting arguments. The new computations below corroborate actual lifts
and do not replace the all-order proof.

## 2. Conventions

Use the source's labeling

    u-a-v,  u-b-c-v,  u-d-e-v.

The charged spectra, including one outgoing link, are

    A={3,4,6,7}, B={2,5,6}, C={3,5,6}, D={4,5,7}.

C pairs are bd and ce; B pairs are bc and de; D pairs are be and cd.
Pentagon turns are E={2,5} for adjacent ports and F={3,4} otherwise.
These labels differ from our original THETA_REGIONS.md: the present
A,B,C,D are respectively that note's D,A,B,C.

Distinct simple C circuits are edge-disjoint. A shared link fixes its C
continuation uniquely at each endpoint and therefore forces the entire
same circuit. At a shared block, two distinct circuits consequently use
the disjoint C pairs bd and ce. This fact is needed by both splice cases.

## 3. Exactly one common block: the actual splice is simple

Let the circuits have exceptional lengths m,n>=5, with m<=n. Remove the
common block from each circuit while retaining the four contact endpoints.
The remaining routes are a b-to-d path and a c-to-e path. Their interiors
lie in disjoint collections of blocks, so they are vertex-disjoint.

Replace the two original passages inside the common block by the actual
edges bc and de. These edges are disjoint and connect opposite routes.
The union is connected and has degree two at every used vertex: explicitly
it follows b-c, the outside c-to-e route, e-d, and the outside d-to-b route.
It is one simple cycle, not two. The unused vertices u,v,a of the common
block need not be visited. Extra ambient edges only give possible chords
and cannot invalidate this constructed simple cycle.

The two passages at the common block each have one internal edge and one
charged outgoing link, contributing four in total. The other m+n-2 blocks
are all distinct and have independent C choices. Consequently the exact
length set is

    [3(m+n)-2, 6(m+n)-8] minus {3(m+n)-1}.

The power P=2(3n+1)=6n+2 occurs. In fact

    P-(3(m+n)-2)=3(n-m)+4>=4,
    (6(m+n)-8)-P=6m-10>=20.

Thus the power lies strictly away from the one omitted value. This proves
the contradiction without assuming that independently selected passages
can coexist inside a repeatedly visited gadget: the only such gadget has
the two explicitly fixed, vertex-disjoint edges.

## 4. Multiple common blocks: no hidden repeated-block routing

Choose consecutive common blocks x,y along the first circuit, and let P
be the intervening segment. Its interior contains no block of the second
circuit. Therefore P together with either x-y arc Q of the second circuit
forms a simple quotient cycle. An arc Q may contain other blocks common
to the original circuits; those blocks are absent from P and are visited
only once in the new cycle. This resolves the multiple-intersection issue.

The circuits' edge-disjointness also ensures that when P and Q each have
one link, the result uses two distinct parallel links, a valid digon.

At x and y the new turns cross between bd and ce. They are B or D.
Switching the second-circuit arc exchanges the C-paired contact at both
ends and therefore flips both endpoint types. The two possibilities are
BB/DD or BD/DB. All interior turns are C.

In the first case choose BB. With no interior blocks B+B contains four;
with k>=1 C turns its sumset is

    [4+3k,12+6k] minus {5+3k}.

Its upper endpoint is 2L+4, so even if the first dyadic candidate is the
missing L+1, its double is present.

In the second case choose the longer second-circuit arc, which has at least
three links because that exceptional circuit has length at least five.
Together with the nonempty P this gives at least four macrovertices and
in particular at least one interior C turn. Thus it avoids the exceptional
BD digon. For k>=1,

    B+D+kC=[6+3k,13+6k],

whose upper endpoint is 2L+1. A power of two occurs. Every block of either
chosen quotient cycle is distinct, so the standard independent local-path
lifting argument supplies an actual simple host cycle. Both cases are
therefore valid at every exceptional length.

## 5. Link density and corridor application

Exceptional simple direct C circuits are now vertex-disjoint and each has
at least five vertices. Deleting one edge from each deletes at most
floor(t/5) edges. All proper cycles are destroyed, and deletion cannot
reduce the component count h. The local-color sparsity estimate gives

    q<=2(t-h)+floor(t/5).

The corridor argument correctly preserves simplicity under its disjointness
conditions. A simple effective cycle visits each theta at most once, and
different corridors have disjoint internal pentagon sets. Its expansion
therefore visits no original block twice. A corridor has at least one
internal pentagon, with e>=2f, so e>=1. An effective proper cycle using a
corridor has no D theta turn and at least two theta turns. Hence q_nonE>=2
and

    a+2b+e-2f>=0.

The parent's length-free criterion applies, and neither exception applies
because E is present. Thus every surviving proper effective cycle must be
a direct exceptional circuit. The same deletion argument proves

    q+s<=2(t-h)+floor(t/5),

where h is the component count of the effective graph including the chosen
corridors, rather than necessarily the original direct-link graph.

## 6. Cubic global deduction

The construction of one E corridor at each pentagon with at least four
theta-facing ports is sound. Three pentagon ports contain a nonadjacent
pair, and F plus any theta spectrum contains eight. Thus one theta can
use at most two of a pentagon's ports. Four or five chosen ports induce a
connected path or cycle in the pentagon. If every adjacent pair had the
same theta neighbor, connectivity would force all chosen ports to have
that neighbor, contradicting the at-most-two restriction. The selected
adjacent pair therefore connects distinct theta blocks.

Different pentagons give internally disjoint corridors, and the original
port matching makes all chosen theta contacts distinct. If x counts
theta-pentagon links and s these corridors, the contribution of a pentagon
with i such links to x-2s is

    0,1,2,3,2,3 for i=0,1,2,3,4,5.

Therefore x-2s<=3p. Also y<=3r for links to the r outside vertices. The
source's algebra is exact:

    3p+3r >= x+y-2s
           =5t-2(q+s)
           >=3t/5+4h,
    n=5p+7t+r,
    24t<=3n+12r-20h,
    |F|=n/2-t+r,
    24|F|>=9n+12r+20h.

In particular |F|>=ceil(3n/8). Here F denotes edges on no pentagon. The
source calls this edge set H; neither symbol denotes the theta quotient.
When t=0, h=0 and no corridor is selected, so the same formulas remain
valid. This is a theorem for finite simple triangle-free cubic graphs with
no dyadic cycle, without global minimum-order assumptions. It does not
improve the matching coefficient by itself.

## 7. Two scope qualifications

### Boundary plus deficit

The regional cycle/link theorem allows unused ambient edges. However,
identifying 5t-2q with the external edge boundary plus ambient cubic degree
deficit requires that each theta gadget be induced and that q count **all**
ambient edges between selected gadgets. Otherwise uncounted internal edges
consume ports too.

For an explicit qualification control, add an unused bd edge to one theta.
The graph is simple, subcubic, and has only cycle lengths 3,5,6. Thus it is
dyadic-free, but the selected theta is not induced. With t=1,q=0 its
5t-2q value is five, while its external boundary is zero and its degree
deficit is three. The asserted identity does not hold in that scope.
The independent checker verifies this small graph directly.

An induced collection also requires all inter-gadget edges to be counted;
an omitted ambient link consumes two otherwise counted ports. The global
corollary already uses induced pentagon clusters and all actual links, so
it is unaffected.

### Nonempty internal corridor

The corridor definition should explicitly require at least one internal
pentagon. A length-one theta-theta path has e=f=0 and does not supply an E
turn. Such a path belongs among the direct links. The proof clearly uses
this intended distinction, and Section 4's one-pentagon corridors satisfy
it automatically.

These qualifications do not reveal a flaw in either cycle-splicing case
or the 3n/8 corollary.

## 8. Safe arithmetic sharpenings

Retaining the integer remainder j=t mod5 in the same argument gives

    5t-2(q+s)>=3t/5+4h+2j/5,
    24t<=3n+12r-20h-2j,
    24|F|>=9n+12r+20h+2j.

For a spanning pentagon/theta partition (r=0), this becomes

    15p>=3t+20h+2j.

These are direct sharpenings of the displayed inequalities, requiring no
new structural assertion.

A further subcubic extension follows from the same corridor selection.
Let D_T,D_P,D_R be the total degree deficits on theta clusters, single
pentagon clusters, and vertices outside all pentagons. Then

    5t-D_T=2q+x+y,   y<=3r-D_R,   x-2s<=3p,
    24t<=3N+12r-20h-2j+5D_T-5D_R,
    |F|=N/2-t+r-(D_T+D_P+D_R)/2.

Consequently

    24|F|>=9N+12r+20h+2j-17D_T-12D_P-7D_R.

This calculation assumes the same finite simple subcubic triangle-free
dyadic-free host, so its actual pentagon clusters are induced. For each
single-pentagon cluster let d_P be its total deficit and put
gamma=sum max(d_P-2,0). Its theta-facing count i is at most 5-d_P, so the
six-case table above gives the stronger x-2s<=3p-gamma. This adds 5 gamma
to the right-hand side of the last inequality. These extensions are
derived here and are not statements attributed to the reviewed PR44.

## 9. Executed checks and their limits

The pinned source verifier, preserved locally as `pr44_verify.py`, replayed
successfully:

    10 local spectra; 201 arithmetic profiles; 19776 switch cases;
    3240 pentagon contact cases; all passed

Its advertised blob hash was independently recovered from the fetched
source bytes. The verifier checks local paths, sumsets, abstract endpoint
switches, and pentagon contact assignments. It does not itself construct
the complete host cycle for every intersecting pair of quotient circuits.

The independently written `verify_pr44_splices.py` supplies that additional
finite check. It constructs pairs of five-block exceptional C circuits,
enumerates all canonical second-circuit cyclic orders with one through
five common blocks, and varies every shared-port orientation. For every
case it follows the written splice and checks the resulting cycle's
actual original-graph edges, length, and absence of repeated vertices.

Observed results:

- 2,904 cases total: 120 with one common block, 1,392 using BB at multiple
  common blocks, and 1,392 using BD there.
- All constructed host cycles are simple and dyadic: 240 have length four,
  2,232 have length sixteen, and 432 have length thirty-two.
- The source's non-induced boundary-identity qualification control has
  exactly cycle lengths 3,5,6 and degree deficit three.

Reproduce with

    python3 -I pr44_verify.py
    python3 -I verify_pr44_splices.py

The detailed independent receipt is `pr44_splice_checks.json`, including
representative actual cycles. These computations concern the specified
finite control space; the universal proof is Sections 3–6 above and the
named inherited theorems. No claim of new Lean checking, improved matching
constant, unrestricted graph reduction, or full conjecture resolution is
made.
