# Packet 062 — exact modular classification and rigidity of long C5/C7 quotient cycles

**14 December 2026. Status: partial written theorems, independently replayable finite tests. The general Erdős–Gyárfás conjecture remains open.** No external novelty or priority claim is made.

## Starting point

This extends [packet 060](https://github.com/Bropdrop/erdos64-lean/blob/0b5b63d86bc7df568f1b9e93ec646c266eedbe46/research/independent060/PACKET060.md) and [packet 061](https://github.com/Bropdrop/erdos64-lean/blob/0b5b63d86bc7df568f1b9e93ec646c266eedbe46/research/independent061/PACKET061.md), whose unit-increment criterion is sufficient but not necessary. The branch begins at packet 061 revision `0b5b63d86bc7df568f1b9e93ec646c266eedbe46`. The parallel [packet 051 continuation](https://github.com/Bropdrop/erdos64-lean/blob/666770811c5f20e715207462d431ccf3a34af565/docs/CONTINUATION.md) still requires globally compatible routing, not merely a bound in a contracted graph.

## Theorem A (exact arithmetic criterion, all powers r >= 16)

Take a simple cycle of r = 2^k >= 16 distinct disjoint factor rings, each a pentagon or heptagon, linked by matching edges between consecutive rings. Select one actual edge from each bundle around the quotient cycle. The two selected contacts at each ring must be distinct. A direct lift takes precisely those links and one of the two ring arcs at each ring. Internal chords and unused edges are ignored.

Write the counts of the five ring/contact types as follows. The shorter cyclic distance is d.

| Type | Count | Short arc plus link | Increment | Long arc plus link |
|---|---:|---:|---:|---:|
| C5, d=1 | p | 2 | 3 | 5 |
| C5, d=2 | q | 3 | 1 | 4 |
| C7, d=1 | s | 2 | 5 | 7 |
| C7, d=2 | t | 3 | 3 | 6 |
| C7, d=3 | h | 4 | 1 | 5 |

Set r=p+q+s+t+h; u=q+h, v=p+t, w=s; and D=2p+q+2s+t. Let T=u+3v+5w. The exact set of direct simple-cycle lengths is

    L = {4r-D + i + 3j + 5l : 0<=i<=u, 0<=j<=v, 0<=l<=w}.

The following decision procedure is necessary and sufficient for a dyadic direct lift:

1. If q=t=h=0, YES (length 2r).
2. Otherwise if u>=4, or if v>=4 and w>=2, YES (length 4r).
3. Otherwise if w<=1, YES exactly when D mod 3 belongs to { (i+5l) mod 3 : 0<=i<=u, 0<=l<=w }.
4. Otherwise v<=3 and w>=2. YES exactly when D mod 5 belongs to { (i+3j) mod 5 : 0<=i<=u, 0<=j<=v }.

These tests are exact, not merely sufficient. In particular all decisions beyond the input counts require at most 16 small residue tests.

### Proof

Each independent choice of a long arc contributes its listed increment. Every resulting closed route is a simple cycle because the factor rings are disjoint and the quotient cycle visits each once. Conversely a direct lift uses these choices, giving the stated spectrum. All lengths lie in [2r,7r], so the only possible dyadic lengths are 2r and 4r. The former occurs exactly when all short arc contributions equal 2, i.e. q=t=h=0. The latter requires i+3j+5l=D. Always 0<=D<=T, since every long arc contribution is at least 4 and every short contribution at most 4.

For u>=4, the units span [0,u]. Successively inserting any increment at most five extends the covered integer interval without gaps. This realizes D.

Now assume u<=3. The nonunit types contribute at least one each to both D and T-D, as the table shows. Thus

    D >= r-u >= 13,   T-D >= r-u >= 13.

If v>=4 and w>=2, temporarily ignore the u units. For each residue class of D mod 3, choose l in [0,w] satisfying 5l=D mod 3. The smallest such l is at most 2, and the largest is at least w-2. The arithmetic progressions

    5l, 5l+3, ..., 5l+3v

for successive allowed l (spaced by 3) have starting points spaced by 15. Since 3v>=12, they have no gaps within their common residue class. They cover every integer of that residue between their first and last points. The first is at most 10 and the last at least 5w+3v-10. But D>=13 and (T-u)-D>=r-2u>=10. Therefore D is covered without using even one unit.

If w<=1, the auxiliary adjustment a=i+5l is between 0 and u+5w<=8. For every such a, the bounds above give 0<=D-a<=3v (use T=3v+u+5w and T-D>=13). Consequently a solution exists precisely when some a has residue D mod 3. This proves test 3.

In the remaining case v<=3, the auxiliary adjustment a=i+3j lies between 0 and u+3v<=12. The same bounds give 0<=D-a<=5w. Thus a solution exists precisely when some a has residue D mod 5. This proves test 4. QED.

## Corollary B — two almost uniform regimes are necessary for failure

If a selected direct lift has no dyadic length, then either

* **3-dominant:** at least r-1 rings have increment 3 (v>=r-1); or
* **5-dominant:** at least r-3 rings have increment 5 (w>=r-3).

Indeed the only failures have u<=3. In test 3, if u>=2, units alone cover all residues mod 3; and if u=w=1, the residues of 0,1,5,6 cover all residues mod 3. Hence failure requires u+w<=1. In test 4, if u>=2 and v>=1, the shifts 0 and 3 of {0,1,2} cover every residue mod 5. If u>=1 and v>=2, the shifts 0,3,6 of {0,1} cover every residue mod 5. Thus failure requires u=0,v<=3; or u=1,v<=1; or v=0,u<=3. In all cases u+v<=3. These two regimes are mutually exclusive for r>=16. QED.

These are necessary conditions only; arithmetic can still produce a dyadic cycle in either regime. The exact tests of Theorem A must be used.

## Theorem C — rigidity across ALL parallel-link choices

Keep one fixed simple quotient cycle of r=2^k>=16 factor rings, and now allow arbitrary independent selection of an edge from each of its nonempty bundles. Assume every choice of one edge per bundle fails to produce a direct dyadic lift. This assumption necessarily holds in a dyadic-free ambient cubic graph. Then exactly one of the following regimes holds uniformly across all choices:

* **Regime 3:** all choices are 3-dominant, and all but at most TWO of the rings have increment 3 for EVERY choice. If two exceptions occur, they are adjacent in the quotient cycle.
* **Regime 5:** all choices are 5-dominant, and all but at most SIX rings have increment 5 for EVERY choice. In particular at most THREE of the quotient-cycle rings are pentagons.

Call a ring exceptional if at least one choice gives a nondominant increment at that ring. The counts two/six refer to the union of all possible exceptional rings, not to each choice separately.

### Proof

The Cartesian product of bundle choices is connected under single-bundle changes. Changing one selected link changes the contact pair on at most its two endpoint rings. Starting from a 3-dominant choice, w<=1, so after one change w<=3, which cannot meet the 5-dominant bound w>=r-3>=13. Since every choice fails, Corollary B says a regime change is impossible. Hence the same regime holds throughout the product.

In regime 3, two nonadjacent exceptional rings would admit simultaneous nondominant choices, since their incident cycle bundles are disjoint and can be chosen independently. That contradicts the at-most-one nondominant ring per choice. Every pair of exceptional rings must therefore be adjacent. A cycle of length at least four has no triangle, giving at most two exceptional rings.

In regime 5, four exceptional rings with the same parity of quotient-cycle index would have pairwise disjoint incident bundles, since r is even. Choose their nondominant turns simultaneously to contradict the at-most-three nondominant rings per choice. Each parity class contains at most three exceptional rings, giving at most six in total. Also every pentagon has increment 1 or 3, never 5. Any fixed choice thus shows that there are at most three pentagons, not just six. QED.

### Corollary D — actual restrictions on multiple bundles

Assume the cubic matching-contact hypothesis of packets 060–061. At every nonexceptional ring, the two incident bundles along the chosen quotient cycle have at least one singleton, and neither can contain three or more edges.

Proof: At such a ring every possible pair of contacts has the same required cyclic distance: d=1 in C5 for increment 3, d=2 in C7 for increment 3, or d=1 in C7 for increment 5. The graph on sites at this fixed cyclic distance is a single C5 or C7. Every vertex has degree two, and it contains no K2,2. The incoming and outgoing contact sets are disjoint (cubic matching hypothesis). Their Cartesian product must be edges in that site graph. Therefore each set has size at most two, and at least one has size one. QED.

In particular a quotient-cycle vertex incident along the cycle to two nonsingleton bundles must be exceptional. A bundle of multiplicity at least three can occur only between two exceptional rings. Regime 3 permits at most one such bundle. Under packet 060's additional triple-bundle matching restriction, regime 5 permits at most three.

**Concrete sufficient certificate.** A dyadic quotient cycle on at least 16 rings having at least four pentagons AND three distinct quotient-cycle vertices at which both cycle bundles have multiplicity >=2 must lift to an actual dyadic cycle for some link choice. Regime 5 is excluded by the pentagons; regime 3 by the three exceptional vertices. Another sufficient condition is seven such vertices, irrespective of ring types. No primitive/minimality assumption is needed for these conditional criteria.

## Executable verification and negative controls

Run from this directory:

    python3 -I verify_rigidity.py

The script independently convolves the actual two arc-plus-link lengths, rather than using residue classification as its oracle. Every unordered type-count composition is included, as the order does not affect the independent arithmetic.

| r | compositions | fail to lift directly |
|---:|---:|---:|
| 4 | 70 | 12 |
| 8 | 495 | 17 |
| 16 | 4,845 | 30 |
| 32 | 58,905 | 60 |
| 64 | 814,385 | 113 |
| total | 878,700 | 232 |

All 878,135 compositions for r=16,32,64 agree with Theorem A. The dominance bound also holds on the finite r=4,8 cases checked here; no claim that the displayed modular decision procedure applies at those smaller lengths is made. The contact-set verifier checks 4,044 ordered pairs of nonempty disjoint sets across the three distance-graph cases, including 76 universal pairs.

Four explicit quotient C16 ring networks use a single link per bundle. The script verifies adjacency, cyclic closure and vertex distinctness of every one of the 65,536 direct routes for each network (262,144 total). Types use the (p,q,s,t,h) notation above.

* (15,0,0,1,0): 3-dominant negative control, D=31, all increments 3, no dyadic lift.
* (0,0,15,1,0): 5-dominant negative control, D=31, increments fifteen 5s and one 3, no dyadic lift.
* (7,0,8,1,0): positive mixed nonunit control, D=31, eight 3s and eight 5s; 7*3+2*5=31 yields length 64 even without units.
* (16,0,0,0,0): all-short control, gives length 32 but not 64, illustrating why test 1 cannot be dropped.

The two negative networks have no additional dyadic cycles: a simple cycle using inter-ring links crosses each ring cut evenly, and, with just one link per neighboring pair, must use all quotient links if it uses any. Otherwise it is contained in one odd ring. These networks are **subcubic with degree-two sites**, not counterexamples to Erdős #64. They also show both modular regimes genuinely survive the single-cycle lift test.

## Remaining gap and next experiment

Theorem C applies to a fixed long dyadic quotient cycle and all its link choices. It does not assert existence of a quotient dyadic cycle of length >=16, or a cycle satisfying the sufficient certificates. The primitive C5/C7 quotient from packet 061 has minimum degree three, but under global minimality its guaranteed dyadic cycle may have length 4 or 8. In the long case, the next precise task is to show the dominant distance constraints cannot persist across **different** intersecting dyadic quotient cycles, or exploit compatible multi-visit routes around the exceptional rings. All-singleton bundles can satisfy the local constraints, so merely counting multiple bundles will not suffice. No new Lean formalization, hosted CI result, or independent external peer review is claimed. The arbitrary minimum-degree-three case remains open.
