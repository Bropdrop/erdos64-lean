# Packet 070 — Degree-three quotient-cycle lifting via an exterior detour

14 December 2026. A restricted theorem, with an explicit written argument
and small independently replayed finite checks. Not Lean-formalized or
externally peer-reviewed. The unrestricted Erdős–Gyárfás conjecture is open.

## Starting revisions

- odd-descent: 666770811c5f20e715207462d431ccf3a34af565.
- cycle-factor-061: 0b5b63d86bc7df568f1b9e93ec646c266eedbe46.
- lift-rigidity-062: 40e7ac0b61a4abafe15d0f63e61573103dc494c8.
- boundary-expansion-069: b8521979be29a966366a7d7f7aac2ab142cfb36f (branch base).

Packets 060–062 supply the earlier matching-bundle restrictions and modular
classification. Below the necessary multiplicity facts are independently
checked; the long-scale arithmetic argument is reproduced, and scale eight
is checked exhaustively. The claims here do not rely on packet 069's
neighborhood counting or on its particular 46-vertex fragment.

## Theorem

Let G be a finite simple cubic graph with a spanning 2-factor consisting
of pentagons and heptagons. Let H be the simple quotient obtained by
contracting the factor rings and deleting loops and duplicate edges.
Suppose H has a simple cycle Q of length r=2^k >= 8 such that each vertex
of Q has degree exactly three in H and each corresponding factor ring
is chordless in G. Then G contains a simple cycle of length a power of two.

More precisely, G has a C4 or C8, or the construction below produces a
simple cycle of length 2r or 4r. Only rings on Q need be chordless.
A primitive cubic counterexample containing such a factor automatically
has chordless rings: a pentagon chord produces C4; a heptagon chord
produces C4 or a triangle, and a triangle has a nontrivial 3-edge cut
when the remaining graph contains at least two vertices.

## 1. Bundle restrictions

Assume G has neither C4 nor C8. The off-factor links incident to a
factor ring have distinct endpoints because G is cubic. Two rings
of sizes n,m with two links whose contact distances are d,e yield
the four simple cycle lengths 2+x+y, where x is d or n-d and y is e
or m-e.

For two pentagons, every choice d,e in {1,2} yields 4 or 8, so every
pentagon-pentagon bundle has at most one link. For a pentagon and
heptagon the only permitted distance pairs are (1,3), (2,1), (2,2).
In particular adjacent pentagon contacts must correspond to heptagon
contacts at distance three.

No bundle can have four links. The independent checker enumerates
all choices of four sites on the first ring and ordered choices of
four sites on the second. It rejects configurations having a pair
of links which gives C4 or C8, then searches actual simple cycles
for every remaining configuration. The complete counts (n,m,total,
pair-survivors) are (5,5,600,0), (5,7,4200,70), (7,7,29400,0).
All 70 pair-survivors contain an actual C4 or C8. Since every larger
bundle contains a four-link subbundle, the upper bound three follows.
This reproduces the earlier necessary bound by a separate certificate.

## 2. Direct lifts and arithmetic rigidity

Choose one link independently in every bundle along Q. Each ring is
visited once between distinct contacts, with a choice of either arc.
Charge one inter-ring link to each ring. The five possible short/long
contribution pairs are (2,5),(3,4),(2,7),(3,6),(4,5), for a pentagon
at distance one or two, or a heptagon at distance one, two or three.
Write p,q,s,t,h for their counts. Set
A=2p+3q+2s+3t+4h, D=4r-A,
u=q+h, v=p+t, w=s, T=u+3v+5w.
The attainable increments above A are subset sums of u ones, v
threes and w fives. The only possible dyadic lengths in [2r,7r]
are 2r and 4r.

A selection for which both targets fail necessarily satisfies one
of two disjoint alternatives:
- 3-dominant: v >= r-1;
- 5-dominant: w >= r-3.

For r=8 this is the complete enumeration of the 495 weak
five-part compositions of 8, using the exact convolution of
short/long contributions; 17 fail, 13 in regime 3 and 4 in regime 5.
No assumption about the order of the rings is needed because the
independent sum is commutative.

For r>=16, the following reproduces the arithmetic reasoning of
packet 062. If u>=4, four units cover the first integer interval,
and adjoining any remaining increment at most five preserves a
full interval. Since A<=4r<=A+T, there is a lift. Otherwise u<=3,
and both D and T-D are at least r-u>=13.
If v>=4,w>=2, the values 3j+5l alone cover every integer of a fixed
residue mod 3 between its smallest and largest representatives:
choose l of the required residue mod 3, then its smallest value
is <=2 and its largest is >=w-2; successive choices differ by 3,
so their progressions of multiples of 3 touch because v>=4.
The covered range in that residue starts at <=10 and ends at
>=3v+5w-10. D lies in this range since D>=13 and
3v+5w-D=T-u-D>=r-2u>=10. Therefore a failure requires w<=1
or v<=3.
If w<=1 and u+w>=2, the auxiliary sums i+5l (0<=i<=u,0<=l<=w)
cover all residues mod 3 and are at most 8. The remaining multiple
of 3 is nonnegative and <=3v by the bounds on D,T-D. Hence failure
in this case gives u+w<=1, equivalently v>=r-1.
If w>=2 and v<=3, the auxiliary sums i+3j are at most 12 and all
give residuals D-i-3j between 0 and 5w. If u+v>=4, then either
u>=2,v>=1 or u>=1,v>=2; in each case those auxiliary sums cover
all residues mod 5. Thus failure requires u+v<=3, or w>=r-3.
The regimes are disjoint since r>=8.

Suppose no choice gives a direct dyadic lift. Changing one selected
bundle link affects at most two turns, and hence changes w by at
most two. In regime 3, w<=1; in regime 5, w>=r-3>=5.
Since the product of independent link choices is connected under
single-coordinate changes, all choices must be in the same regime.

Call a ring exceptional in that regime if some choice of its two
incident cycle links produces an increment different from the
dominant increment. Nonadjacent exceptional rings have disjoint
incident cycle bundles, so any collection of pairwise nonadjacent
exceptional rings can be made simultaneously exceptional.
In regime 3 any two exceptional rings must therefore be adjacent;
on a cycle of length at least eight there are at most two.
In regime 5 four pairwise nonadjacent exceptional rings are impossible.

## 3. Exclude regime 5 and force an exterior heptagon in regime 3

At each cycle ring the sets of contact sites A0,B0,C0 belonging to its
two cycle-neighbor bundles and its third-neighbor bundle partition
the ring, by chordlessness and cubicity. Each is nonempty and has
size at most three.

A universally dominant turn means that every pair in A0 x B0 is
at the fixed cyclic distance for the given increment. The graph of
pairs at that distance on C5 or C7 is itself a cycle; it has maximum
degree two and no K2,2. Thus either both sets are singletons or one
is a singleton and the other has size two: |A0|+|B0|<=3.
A heptagon cannot satisfy this because |C0|<=3 and its seven
contacts must be covered. A pentagon cannot have increment five.
Consequently in regime 5 every ring is exceptional. The alternating
set of r/2>=4 rings contradicts simultaneous exceptional capacity.

In regime 3 there are at most two exceptional rings, and every
heptagon on Q is exceptional. All remaining rings are pentagons
whose two cycle contacts are universally adjacent. At each such
pentagon |C0|>=2, so its third-neighbor bundle must lead to a
heptagon (two pentagons cannot have two links). At most two
heptagons belong to Q, and each has only one quotient neighbor
not used as its two consecutive Q-neighbors. Therefore at most
two nonexceptional pentagons have their third neighbor on Q.
There are at least r-2 nonexceptional pentagons, so at least r-4
have a third neighbor outside Q. Fix one such pentagon P and
its exterior heptagon R.

For any selected consecutive cycle contacts a,b at P, the long
arc between them has four edges and three interior sites. At least
two consecutive interior sites belong to C0. Indeed if both
cycle bundles are singletons all three belong to C0; otherwise
one singleton has exactly its two adjacent sites as the other
bundle, so its unchosen neighbor is at an end of the three-site
interior sequence. The other two interior sites are consecutive
members of C0. The checker also verifies this for all 1,200
ordered three-bundle contact partitions of C5 or C7 satisfying
the stated size bounds.

## 4. Exact simple-cycle lift

Take the edge between these consecutive interior sites of the
long P arc. The two corresponding links to R have endpoints at
distance three on R, by section 1. Replace that P edge by the
two links and either the length-three or length-four R arc.
This changes the long P passage from length four to length
eight or nine. All sites on the modified passage are distinct,
and R is outside Q, so the passage meets no other selected
factor ring. With the charged outgoing link, its contribution
is nine or ten instead of the original short contribution two.
The two increments above the all-short route are therefore 7,8.

For the fixed selection in regime 3, v>=r-1, D>=r-1 and D<=2r.
If D is divisible by 3, the v increments of three suffice to
give 4r, contradicting direct failure. Otherwise choose a=7 for
D mod 3=1 or a=8 for D mod 3=2. Then D-a is a multiple of
three and nonnegative (D>=7 and matching residue), and
D-a<=2r-7<=3(r-2)<=3(v-1).
Use (D-a)/3 of the other v-1 ordinary increment-three turns;
all remaining turns use their short arcs. This constructs a
simple cycle of length A+a+(D-a)=4r. Its simplicity follows
from pairwise disjoint factor rings, one passage per Q ring,
distinct selected link endpoints, and the one unused exterior
ring R. This is not a length-preserving assertion about arbitrary
quotient cycles; the exterior detour is essential. QED.

## Reproduction and negative control

Run from the repository root:

    python3 -I research/independent070/verify_degree3.py

The local replay checked 34,200 four-link configurations,
64,245 arithmetic compositions (r=8,16,32), and 1,200 contact
partitions. The latter two larger arithmetic scales are
regression tests, not the proof at all scales. The explicit
subcubic negative control is a ring quotient C16 with 15
adjacent pentagon turns and one distance-two heptagon turn,
using single links. Its direct lengths are precisely 33+3j,
0<=j<=16, and neither 32 nor 64 occurs. With only the cycle
links, any cycle meeting more than one ring uses all 16
links, and each individual ring is odd: the control has no
dyadic cycle but has degree-two vertices. Adding the specified
two-link exterior heptagon detour yields an actual C64;
the checker validates every edge and all 64 distinct vertices.
This example is a mechanism check, not a cubic counterexample.

Executed local verifier Git blob: e0999a6d3648c51a528a966aecb960c0492c52c5.

## Scope and next blocker

In a dyadic-free primitive cubic graph with a C5/C7 2-factor,
the simple quotient cannot contain any dyadic cycle of length
at least eight entirely among quotient-degree-three vertices.
The theorem does not guarantee the existence of such a cycle.
In particular global minimality gives some dyadic quotient cycle
under packet 061's hypotheses, but it might be a square or pass
through vertices of quotient degree at least four. Longer
factor rings, arbitrary higher-degree original graphs, and the
unrestricted theorem remain open. No claim about the square
case is made in this packet. No historical priority claim.
No paid API calls, model delegation, or merges were performed.
