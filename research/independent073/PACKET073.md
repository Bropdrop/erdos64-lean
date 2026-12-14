# Packet 073 — mixed-block interval lifting and sharp short-cycle exclusion

14 December 2026. Written mathematical argument with a complete finite local
certificate. Not Lean-formalized or independently peer-reviewed. No claim
that the unrestricted Erdős–Gyárfás conjecture is solved.

## Source and scope

The starting revisions retrieved this iteration were:
- odd-descent: 666770811c5f20e715207462d431ccf3a34af565
- cycle-factor-061: 0b5b63d86bc7df568f1b9e93ec646c266eedbe46
- short-arms-067: 3ff9d11db2ad718d61d22459b0fcbde7b86aae83
- k4-block-descent-072: fbf6b70cb4d44a071e8626d619649e6ec0a8ae83 (base).

The older Lean path/packing implications are separate from the written
structural statements. Packet 072's block classification and separation
properties are finite-certificate results, not Lean theorems. Here we
independently recompute the selected K4 profiles and their port spectra;
the ambient block separation and single-link conclusions still depend on
packet 072. No assumption is made that a general counterexample admits a
C5/C7 factor.

## Mixed cycle model

Consider a simple cycle of r distinct, pairwise vertex-disjoint pieces.
Each piece is either an ordinary C5 or C7 ring or a 28-vertex K4 block
from packet 072 (four C7 rings connected by one matching edge for each
pair of rings, with no dyadic cycle in the block). Fix one actual link
between each pair of consecutive pieces. All selected links form a
matching, and at a K4 block their endpoints are degree-two ports in
the block. Additional ambient edges may be ignored.

Let b be the number of blocks on this cycle. A direct piece lift uses
the selected links and one simple path within each piece between its
two selected contacts. All choices are independent: the pieces are
vertex-disjoint, the contacts in each are distinct, and the cycle
visits each piece once. The union is one actual simple cycle, not a
walk with possible repeated vertices. Charge the outgoing link to
each piece.

For an ordinary ring the short and long contributions (a_i,c_i)
are one of

    (2,5), (3,4), (2,7), (3,6), (4,5).

For a block, the contribution spectrum is its exact port-pair path
length set plus one. Denote such a spectrum by S. We use the full
set for each individual pair, not just the intersection of all
port-pair spectra.

## Theorem A — an all-scale contiguous interval

If b>=3, every integer in the following interval is the length of
an actual simple cycle in the selected union:

    [8b + sum_i a_i, 23b + sum_i c_i].

In particular:

1. For any r, the condition
   7b + sum_i(c_i - 2a_i) >= 0
   implies a dyadic cycle. A simpler sufficient condition is
   b>=3 and 10b>=3r.
2. If r=2^k, k>=2, and b>=3 and 19b>=4r, the selected union contains
   a simple cycle of length exactly 8r.

### Local certificate

Use a different contact labeling from packet 072: each ring labels
its three contacts by its three other ring indices in increasing
order. Rotating the first contact to zero and reflecting the
second into the nearer half of the odd ring gives all 6 profiles
for C5 and all 15 for C7, exactly once per local dihedral orbit.
Every combination of the four sizes and profiles is therefore
covered by (6+15)^4 = 194481 assignments. Test the four quotient
triangles and three unoriented quotient Hamiltonian cycles by
exact bitset convolution of their ordinary-ring contributions.
Precisely six profiles survive, all C7. A separate graph-level
DFS confirms that each is genuinely dyadic-free.

For every survivor, enumerate all simple internal paths from
each of the 16 ports, using a visited-vertex mask and no length
cutoff. For the 720 unordered port pairs this gives exactly 30
distinct contribution spectra S, including the outgoing link.
Each S has minimum <=8 and maximum >=23, and S is contained in
[2,28] (the latter follows also from the block having 28 sites).
The checker enumerates every ordered triple of these 30 spectra,
and verifies the exact set inclusion

    [24,69] intersect Z is a subset of S_1 + S_2 + S_3.

All 27000 triples satisfy it. This is a complete finite universe:
any three chosen block passages have these spectra, regardless
of the size or placement of the surrounding graph. Choices of
port pairs in different disjoint blocks are independent.

### Proof at every length

The base b=3 is the preceding finite certificate. Suppose the
first b blocks can realize every integer from 8b to 23b, with
b>=3. Adding another block spectrum S produces the union of
the integer intervals

    [8b+s,23b+s], s in S.

Their width is 15b>=45, whereas any two consecutive members of
S differ by at most 26 since S is contained in [2,28]. Hence
these translated intervals overlap or are adjacent, so their
union contains every integer between 8b+min(S) and 23b+max(S).
Since min(S)<=8 and max(S)>=23, the union contains the desired
interval [8(b+1),23(b+1)]. Induction proves the block assertion
for all b>=3, not just a bounded range of b.

Adjoin each ordinary ring in turn. Its two contributions differ
by 1,3 or 5, less than the existing interval width. The same
overlap argument extends the lower endpoint by a_i and the
upper endpoint by c_i, preserving a complete integer interval.
The graph realization argument above converts each represented
sum to a simple cycle. QED.

For the first consequence, write A and M for the lower and
upper endpoints. The displayed condition is exactly M>=2A.
Since A>=2, the smallest power of two at least A lies in
[A,2A], so it occurs. Every ordinary contribution pair
satisfies c_i-2a_i>=-3. Thus M-2A>=7b-3(r-b)=10b-3r.

For the second consequence, a_i<=4 and c_i>=4 give

    A <= 8b + 4(r-b) = 4r+4b <= 8r,
    M >= 23b + 4(r-b) = 4r+19b >= 8r.

The length 8r is a power of two. This proves the asserted
dyadic-density criterion (a sufficient density of 4/19,
approximately 21.05%, once there are at least three blocks).
No optimality of the density threshold is claimed.

## Theorem B — short cycles containing a block

Every mixed quotient cycle of length 3<=r<=7 containing at
least one block lifts to a dyadic cycle. The same is true for
r=8 if at least two of its pieces are blocks.

Proof: For b>=3 and r<=7, 10b>=3r, so Theorem A applies.
For r=8 and b>=3, 19b>=4r and r is dyadic. For the remaining
cases b=1 or b=2, use the exact local spectra S and all pair
sums S+S', which give 185 distinct two-block sum spectra.
Enumerate all weak five-part compositions of r-b for the
five ordinary turn types; order is immaterial to the sum.
For each block spectrum and turn composition, convolve the
complete spectra and check that at least one power of two
is present. All 60115 short-cycle tests (3<=r<=7, b=1 or 2)
and all 38850 tests for r=8,b=2 pass. This covers every local
piece choice, including those not arising in a cubic ambient
graph. The disjoint piece realization argument proves the
assertion. All cycles checked in this finite domain have at
most 8*28 vertices, so testing powers 4 through 512 suffices.

## Theorem C — the length-eight unrestricted mixed extension fails

Take the following 28-vertex block, with contact triples in the
increasing neighbor order of this packet:

    ((0,1,3),(0,3,1),(0,2,3),(0,2,6)).

Number each C7 consecutively, with offsets 0,7,14,21. Its ports
4 and 11 have exact internal path lengths

    {7,8,9,11,12,13,14,15,16,17,18,19,20,22,27}.

In particular every such path has length between 7 and 27.
Add seven disjoint C7 rings of offsets 28,35,42,49,56,63,70,
with contacts 0 and 3 on each. Join port 4 to the first
entry contact, each exit contact to the following entry
contact, and the final exit contact to port 11. The piece
quotient is a simple 8-cycle with exactly one block.

The exact length range of direct piece lifts is [36,63]:
the block contributes 8 to 28 and each of the seven ordinary
rings contributes 4 or 5. No power of two lies there.
Any simple cycle meeting multiple pieces must use all eight
joining links: its projection is a nonempty even subgraph
of the simple quotient cycle, since every piece cut is
crossed evenly and only two links leave each piece. Its
internal visits are single simple passages, so its length
is one of the direct sums. Every cycle confined to one piece
also avoids powers of two (the verified block and odd rings).
Thus the whole graph is dyadic-free. The verifier separately
enumerates all actual simple cycles in the 77-vertex graph
with no cutoff and confirms the absence of dyadic cycles.

This is a genuine counterexample to an unrestricted mixed
dyadic quotient-cycle lifting claim, NOT to Erdős #64:
the graph has degree-two vertices and maximum degree three.
It is the sharp first possible quotient length for a
one-block obstruction following Theorem B.

## Structural consequence in a primitive cubic minimum

Under packet 061's primitive cubic C5/C7 factor hypotheses,
contract all K4 blocks of packet 072 into single vertices in
the underlying simple factor quotient. Leave ordinary rings
as individual vertices. The resulting graph J is simple
and has minimum degree at least three if the original factor
quotient has minimum degree at least three:

- Blocks are pairwise disjoint by packet 072.
- Any two blocks have at most one link between them; any
  outside ordinary ring has at most one link to each block.
  Thus each ordinary ring has the same number of distinct
  quotient neighbors as before contraction.
- Each block has 16 ports in a cubic ambient graph; the 16
  exterior links lead to distinct remaining pieces, giving
  degree exactly 16 in J.

A dyadic-free ambient graph forces every cycle of J meeting
a block to have length at least eight. Equivalently, the
distance in J-v between distinct neighbors of a block vertex
v is at least six whenever the neighbors are connected there.
A dyadic cycle of length eight in J may meet at most one block.
Every dyadic cycle with r vertices and b>=3 blocks must have
19b<4r; and every arbitrary cycle with b>=3 must have
7b+sum_i(c_i-2a_i)<0 for every selection of ordinary links.

If G is a global minimum-order counterexample, J has strictly
fewer vertices and minimum degree at least three, and hence
contains some dyadic cycle. The new results constrain such
a cycle, but do not force it to meet a block, or meet enough
blocks to contradict the density criterion. In particular
the 77-vertex control shows why simply contracting all
blocks and asserting universal dyadic lifting is invalid.
No general minimum-counterexample contradiction is claimed.

## Replay and limitations

Run from repository root:

    python3 -I research/independent073/verify_mixed.py

Actual local run passed:
- 194481 normalized K4 profiles; six survivors.
- 720 port pairs; 30 distinct spectra.
- 185 distinct two-block sum spectra.
- 27000 ordered triples; all contain [24,69].
- 60115 short-cycle tests; 38850 additional two-block length-eight tests.
- Independent unrestricted DFS of the 77-vertex negative control.

Locally executed verifier:
Git blob 447db1389bc662eb2cb87f408dd26d79f8aa7515
SHA256 c441ca77375aa7dd7c5f1bebef6d948a34f3f096a9c6722e7df492e4894a8920.

The local finite certificate proves the base case; the induction
is a separate written proof, not an extrapolation from tested r.
The next useful structural target is a smaller graph reduction or
cycle selection argument forcing enough blocks, or a compatible
exterior routing theorem for the explicit one-block obstruction.
Larger original degrees and arbitrary factor lengths remain open.
No Codex, paid API calls, merges, or external peer review.
