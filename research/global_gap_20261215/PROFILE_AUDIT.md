# Independent audit of the B12 profile bounds

15 December 2026. Arithmetic integration review by the adversarial agent.
This audit does not enumerate graphs or recompute the certified local
path spectra. It checks the application of the new all-order inequalities
to those spectra.

## 1. Verdict and independently reproduced counts

The original `profile_bounds.py` calculation is sound under its stated
hypotheses. A separately organized calculation reproduces every baseline
and strengthened minimum order in all 363 profile/mode combinations.
The original improvement counts were 44 general, 35 bipartite, and 41
same-part profiles, each improving by two vertices.

The review identified one further valid restriction: in an actual
bipartite neighbor, every path joining a fixed terminal pair has the same
parity as the distance of that pair. Adding these automatically absent
lengths when testing the gap lemmas strengthens the result to:

| Neighbor hypothesis | Profiles improved over the identical baseline | Improvement distribution |
| --- | ---: | --- |
| General | 44 of 121 | 44 improve by 2 |
| Bipartite | 44 of 121 | 33 improve by 2; 8 by 4; 3 by 6 |
| Bipartite, all three terminals in one part | 42 of 121 | 42 improve by 2 |

Relative to the original new screen, this parity addition improves 15
bipartite profiles: eight by two vertices, six by four, and one by six.
It improves one same-part profile by two. The general mode is unchanged.

The 121 profiles are reused in each mode; these are not counts of disjoint
graph families. Every statement concerns larger intermediate neighbors,
with deficit six and even order at least fourteen.

## 2. Independent calculation

`profile_audit.py` reads the certified `family_analysis.json` directly and
does not import `profile_bounds.py`. It checks all repeated occurrences
of each profile for identical sorted pair spectra and inherited bounds.
There are exactly 121 profiles and 363 target records.

The independent checker tests a prospective neighboring path length l
by asking directly whether any integer

    l + s + 2

is a power of two, where s ranges over the certified local pair spectrum.
It uses the integer bit test for a power of two. This checks all dyadic
complements without the root script's loop over powers and length cap.

For two candidate distances a,b, it searches the third distance only in
the interval

    max(1, |a-b|) <= c <= min(a+b, N+1-a-b, N-1).

This is exactly the three triangle inequalities, the cyclic metric
inequality `a+b+c <= N+1`, and the bound on a simple path's length. It
uses binary search in the eligible third-coordinate list, rather than
the root script's Cartesian product of all three candidate lists.

The additional pairwise inequalities are evaluated in the independently
rearranged forms

    3N >= 7d-9,
    N >= 3d-5               if d+1,d+2,d+3 are absent,
    2N >= 7d-13             if d+1,...,d+5 are absent.

These are the proved bounds with D=6. A length is absent when it is a
dyadic complement, exceeds N-1, or, in the parity-strengthened bipartite
modes, has parity opposite to d.

All computed minima occur at order at most 36, below either program's
search ceiling. The audit receipt records the source, target, and audit
script hashes, every threshold, and whether the target matches the entire
original or the entire parity-strengthened screen. A target mixing the
two versions is rejected.

## 3. Scope and soundness checks

- The three coordinates are **actual shortest distances**, so the general
  mode correctly allows an odd distance sum. The even-sum requirement is
  imposed only when the neighbor itself is bipartite. The same-part mode
  requires all three distances to be even.
- The inherited Steiner-tree bound is used as an independent lower bound
  on N. The calculation does not identify shortest-path distances with
  the pair lengths of a minimum connecting tree.
- The old and new screens use identical inherited bounds, dyadic
  restrictions, order floor, triangle conditions, and cyclic metric
  bound. Their difference therefore measures the additional geodesic/gap
  inequalities, including path parity where explicitly enabled.
- Sorting the three pair spectra is harmless here: the action of terminal
  relabeling on the three pairs of a three-element set realizes every
  permutation, and the tested conditions are symmetric in the pairs.
- The input inherited bounds are even. Thus the root script's step-two
  order loop starts in the correct parity class. The independent checker
  additionally rounds the starting point to an even integer.
- In the original implementation, computing forbidden lengths through
  N+4 covers every gap test: d <= N-1 and the largest increment is five.
  The positive dyadic complements omitted by its power-loop endpoint
  cannot fall within that range.
- Automatic opposite-parity absences require an **actual bipartite
  neighbor**. An even sum for a triple in a general graph would not
  justify them.

A retained triple is an arithmetic witness that these necessary tests do
not exclude the stated order. It does not realize a graph, certify any
path spectrum, or show that an all-power-free neighbor exists. Likewise,
returning the first unexcluded order establishes a lower bound and does
not assert that every larger even order passes the tests.

## 4. Hand checks of representative improvements

### 4.1. T023, general: 24 to 26

One pair spectrum is `{3,4,5,6,7,8,9,10,11}`. Its dyadic complements
exclude all positive distances below twelve. Thus d>=12, and

    3N >= 7d-9 >= 75.

Even N is therefore at least 26. The old arithmetic triple `(12,1,11)`
passes at N=24 and also passes the new screen at N=26.

### 4.2. T064, general: 14 to 16

The strong B12-10 pair has allowed distances `{7} union [12,infinity)`
after the short dyadic restrictions. If d=7, the next three lengths
8,9,10 are forbidden, so `N >= 3d-5 = 16`. If d>=12, the geodesic bound
already gives N>=26. The triple `(2,7,5)` is arithmetically retained at 16.

### 4.3. T021, bipartite: 16 to 22

The relevant pair spectrum is `{2,4,5,7,8,9,11}`. Its first allowed
distance is eight; nine and ten are forbidden, so any alternative is at
least eleven.

At d=8, lengths 9,10,12 are explicit dyadic complements, while 11 and 13
have the opposite parity from d. The five-length gap therefore gives

    2N >= 7*8-13 = 43,

so even N>=22. If d>=11, the geodesic inequality gives N>=24, which cannot
evade this lower bound. The baseline had retained `(3,8,5)` at N=16;
the parity-strengthened screen first retains `(2,8,10)` at N=22.

### 4.4. T025, same-part: 14 to 16

The relevant pair spectrum is `{2,4,6,7,9,10}`. Its first allowed even
distance is six; the next possible even distance is at least fourteen.
At d=6, lengths 8 and 10 are dyadic complements, and 7,9,11 are absent
by bipartite parity. The five-length gap gives

    2N >= 7*6-13 = 29,

so even N>=16. The triple `(2,6,4)` passes the old screen at N=14 and the
new screen at N=16.

## 5. Direct-neighbor B12-10 corollary

The accompanying root deduction also checks. Every complete three-edge
matching interface from B12-10 contains a strong pair. For a connected
neighbor with deficit D=6, that pair forces N>=16 in general and N>=18
when the neighbor is bipartite. For an entire terminal tail with D=5
and odd order, it forces N>=19 in general and N>=21 in the bipartite case.

At distance seven, use the three-length gap in general and the
five-length gap in the bipartite case. At distance at least twelve, the
geodesic bound gives the stronger alternatives N>=26 for D=6 and N>=27
for D=5. The smaller thresholds are therefore the correct uniform ones.

This corollary requires the complete matching interface and distinct
neighbor terminals. It does not cover the exceptional two-block bypass.
The previously proved stronger bounds for homogeneous interfaces remain
in force.

## Audit artifacts

- `profile_audit.py`: independent arithmetic implementation.
- `profile_audit.json`: reproducible threshold and hash receipt.
- `profile_bounds.py` and `profile_bounds.json`: root implementation and
  target result, reviewed without silent edits by this agent.
- `LARGE_CORES.md` and `ADVERSARIAL.md`: theorem proofs and their earlier
  independent local audits.
