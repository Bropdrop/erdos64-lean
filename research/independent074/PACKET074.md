# Packet 074 — exact one-block lifting and the high-degree obstruction

14 December 2026. Restricted theorem: a written all-scale argument from
a complete finite certificate. No Lean formalization, external peer review,
historical priority claim, or resolution of Erdős #64 is asserted.

## Starting revisions

The connected repository was queried for these current heads:
- odd-descent: 666770811c5f20e715207462d431ccf3a34af565
- cycle-factor-061: 0b5b63d86bc7df568f1b9e93ec646c266eedbe46
- short-arms-067: 3ff9d11db2ad718d61d22459b0fcbde7b86aae83
- mixed-block-lift-073: 6cdd7d1615f002746124d987424ab55357481b1f (base).

The earlier Lean link-chain and packing implications are distinct from the
written structural arguments and finite certificates of packets 048–061.
The present arithmetic theorem independently recomputes the local K4
classification and terminal spectra of packets 072–073. Its structural
corollary in a mixed quotient uses the block separation and multiplicity
restrictions in packets 060–061 and 072; these are not new Lean theorems.

## Model and exact criterion

Use the mixed quotient model of packet 073. Consider a simple cycle of
r distinct disjoint pieces, exactly one a dyadic-free 28-vertex K4 block
and the other r-1 ordinary C5/C7 rings. Fix one actual link per cycle
bundle, all selected links forming a matching. Each contact of the block
is a degree-two port. Charge the outgoing link to each piece. The block's
exact contribution spectrum S is its internal simple terminal-path length
set plus one. Set s=min(S), t=max(S). At ordinary ring i the two contributions
a_i,c_i are one of

    (2,5), (3,4), (2,7), (3,6), (4,5).

Write A=sum a_i, C=sum c_i, D=4(r-1)-A, W=C-A, and let u count ordinary
increments c_i-a_i equal to one. The exact spectrum of direct piece lifts
is A+S+U, where U is the subset-sum set of the ordinary increments.
Every represented length gives an actual simple cycle: the chosen
internal passages lie in disjoint pieces and the selected links join
their distinct contacts cyclically. Extra ambient edges are irrelevant.

**Theorem A.** For every dyadic r>=16 the following are equivalent:

1. There is a direct lift of dyadic length.
2. There is a direct lift of length exactly 4r.
3. s<=4+D.

For r=8 a direct lift of length 32 exists exactly when s<=4+D.
A direct lift of some dyadic length exists exactly when
s<=4+D or t+C>=64.

In particular D>=4 always suffices at every dyadic r>=8. Failure implies
D<=3; all but at most three ordinary turns are C7 turns at cyclic distance
three. The criterion is for fixed selected contacts and direct lifts;
it does not characterize all cycles in an arbitrary larger ambient graph.

## Local finite certificate and coverage

Enumerate the four ordered ring sizes in {5,7} and their three labeled
contact sites at the edges of a quotient K4. As in packet 073, label each
ring's contacts in increasing order of the other ring indices. Normalize
its first contact to zero and use reflection to put the second in the
nearer half of the odd ring. Every assignment of distinct contacts is
represented: there are 6 profiles on C5 and 15 on C7.

All (6+15)^4 = 194481 profiles are tested against the exact independent
short/long arc sums for the four triangles and three unoriented Hamiltonian
cycles of K4. Only six profiles survive. They are all C7-only, and the
unrestricted simple-cycle DFS independently verifies that every survivor
is dyadic-free. Thus no dyadic-free block is missed by the test. The
16 degree-two ports per block give 720 unordered pairs over the six
normalized profiles. Full simple-path DFS with visited masks gives
exactly 30 distinct contribution spectra S.

For every one of these 30 spectra the checker establishes:

- 2<=s<=8 and 23<=t<=28;
- consecutive members of S differ by at most five;
- S+{0,1} contains every integer in [10,24];
- S+{0,3} and S+{0,5} each contain every integer in [17,23].

The DFS enumerates actual simple paths, without a length cutoff. These
90 seed-interval tests and 30 gap tests establish finite local facts,
not a bounded experiment on the global theorem.

## Proof of Theorem A for all r>=16

Necessity for length 4r is immediate: the shortest lift has length
A+s, and 4r-A=4+D. We show that the minimum obstruction is sufficient
to characterize this target.

Each ordinary increment is 1, 3, or 5. Also c_i>=4, so W>=D and
C>=4(r-1).

If u>=4, use four unit increments first. The possible sums
S+{0,1,2,3,4} form the complete integer interval [s,t+4], since
successive members of S are separated by at most five. Adjoining
each remaining increment d<=5 translates the current integer
interval by d and takes its union with the original. These intervals
overlap or are adjacent (their width is already at least four).
Inductively the exact total spectrum is the interval [A+s,C+t].
In particular C+t>=4(r-1)+23>4r, so 4r occurs precisely when
s<=4+D.

If u<=3, every nonunit ordinary turn has a_i<=3 and contributes
at least one unit to D. Hence D>=r-1-u>=12. When u>=1, start
with a single unit increment: the local certificate gives [10,24].
Adjoining every other increment extends the interval to
[10,24+W-1]. The target residual 4+D is in that interval because
4+D>=16 and W>=D. When u=0, D>=r-1>=15. Start with any
increment d in {3,5}; the local certificate gives [17,23].
Adjoining the others extends it to [17,23+W-d].
Again 4+D is in the interval since 4+D>=19 and
23+W-d>=18+D. Thus 4r always occurs in this second case;
indeed s<=8<=4+D automatically.

Finally suppose s>4+D. Then D<=3 and every lift is strictly
longer than 4r. Inspect the five ordinary pairs: each satisfies
c_i<=5+(4-a_i). Hence the largest possible lift is at most

    C+t <= 5(r-1)+D+28 <= 5r+26 < 8r  (r>=16).

There is no power of two strictly between 4r and 8r. This
establishes the claimed equivalence, with a written proof at
every dyadic scale, not extrapolation from the r=16 test. QED.

## The scale r=8

Enumerate all weak five-part compositions of seven (the ordinary
turn types), and convolve their exact contribution sets with each
of the 30 block spectra. The order of these types cannot affect
the sum, since the selected pieces are disjoint. There are
30*C(11,4)=9900 cases. The exact bitsets confirm in every case:

    bit 32 is present iff s<=4+D;
    some dyadic bit is present iff s<=4+D or C+t>=64.

Exactly 9799 cases hit 32, another 14 hit a dyadic length but
not 32, and 87 miss all dyadic lengths. One block and seven
rings have at most 77 vertices, so 64 is the only dyadic length
greater than 32 that can occur. This is a complete finite proof
at this scale. The r=16 replay is a separate regression test
(116280 cases, 116179 hit 64, 101 fail), not needed to infer
the statement for larger scales.

## Theorem B — the surviving degree profile

Assume now a cubic graph G with the C5/C7 spanning factor and
the mixed quotient J of packet 073 (using the separation facts
of packet 072). Assume G has no dyadic cycle. Consider a dyadic
cycle of J of length r>=8 with exactly one block. Let p be the
number of ordinary pentagons on it, and h the number of ordinary
chordless heptagons of degree exactly three in J on it. Then

    2p+h <= 6.

Proof: Every pentagon turn contributes at least one unit to D.
At a chordless degree-three heptagon the seven contacts are
partitioned among three nonempty bundles A0,B0,C0, each of size
at most three by the earlier multiplicity bounds and block
separation (a bundle to a block is a singleton).
The two cycle bundles are A0,B0. If every pair of their
contacts had shorter cyclic distance three, then they would
form a complete bipartite subgraph of the distance-three graph
on seven sites, itself a 7-cycle. This graph has maximum degree
two and no K2,2; hence |A0|+|B0|<=3. Together with
|C0|<=3 this contradicts the seven distinct contact sites.
Consequently some choice of the two links gives shorter
distance one or two and contributes at least one unit to D.

The h designated heptagons lie on the path of ordinary quotient
vertices obtained by deleting the sole block vertex. Their
induced graph along that path has an independent set of size
at least ceil(h/2). At these nonadjacent heptagons the incident
cycle bundles are disjoint, so the desired contact choices
can be made simultaneously. Every pentagon contributes at
least one regardless of link choices. Therefore some global
selection has D>=p+ceil(h/2). If 2p+h>=7 then this is at least
four, contradicting Theorem A. QED.

This uses only independence along the selected cycle, not
independence in the entire quotient. It therefore allows chords
and any unused edges. In particular every one-block dyadic
cycle with seven or more ordinary vertices all of degree three
and chordless is eliminated, and a failing one-block cycle must
meet higher-degree ordinary vertices. For primitive cubic
counterexamples the rings are chordless (as in packet 071).
The local contact argument is also independently tested on
all 1050 three-bundle heptagon labelings.

## Sharp all-scale negative family

The deficit-four sufficient threshold cannot be lowered to
three in this model. Use the surviving block with increasing
neighbor-order contact profiles

    ((0,1,3),(0,3,1),(0,2,3),(0,2,6)).

Use ports 4 and 11, whose contribution spectrum has s=8,t=28.
Link them around a simple cycle of pieces with three C5 rings
having contacts 0 and 2, and r-4 C7 rings having contacts 0 and
3. Every piece is disjoint, and the joining edges form a matching.
There are r pieces. The ordinary contributions are three (3,4)
and r-4 (4,5), so D=3 and the exact minimum and maximum of all
crossing cycles are

    8+9+4(r-4) = 4r+1,
    28+12+5(r-4) = 5r+20.

For every dyadic r>=8 these are strictly between 4r and 8r.
Any cycle meeting multiple pieces must use all joining links,
by even crossing of each piece cut in the simple cyclic quotient.
Cycles confined to a single piece are dyadic-free, because the
block has been checked and the remaining pieces are odd rings.
Thus the entire subcubic graph is dyadic-free at every scale.
It contains degree-two vertices and is NOT a counterexample
to Erdős #64. The verifier constructs and exhaustively checks
the actual 71-vertex example at r=8 and checks the exact
convolution for r=8,16,32,64,128 as regression tests.

## Reproduction and next blocker

Run from repository root:

    python3 -I research/independent074/verify_one_block.py

Local run succeeded:
- 194481 profiles; 6 survivors; 720 port pairs; 30 spectra.
- 90 seed-interval checks and 30 maximum-gap checks.
- r=8: 9900 cases, 9799 length-32 hits, 14 other dyadic-only,
  87 failures.
- r=16: 116280 cases, 116179 length-64 hits, 101 failures.
- 1050 heptagon contact partitions.
- 5 negative-control arithmetic scales; exact 71-vertex DFS.

Locally executed verifier Git blob:
c77311c2293e427e9cff613f435c6aad725579f6
SHA256:
5834bcbb2602a68341294c5e68142f306c845fcdd0df19f3bf3bb4da8c379a8f

The result is an exact characterization for one block, not
a claim that all mixed cycles lift. The next structural
target is to force a one-block cycle with at least four
units of deficit by a compatible alternate route, or to
derive an analogous all-scale criterion with two or more
blocks. In particular global minimality supplies a dyadic
quotient cycle under the earlier conditional hypotheses,
but does not supply a one-block cycle or control its contacts.
The existence of suitable decompositions and the unrestricted
higher-degree problem remain open. No paid model requests,
Codex delegation or merges were performed.
