# Matching chords, forced descendants, and exact limitations of witness coverage

15 December 2026. Written results and independently checkable standard-library
controls. No historical-priority claim, new Lean verification, or solution of
Erdős–Gyárfás #64 is asserted.

Prior inputs read in full: `docs/CONTRACTION.md` and
`research/contraction_next_20261215/contraction/GEODESIC_SUBSETS.md`.
The matching-contraction theorem and Boolean row lower bound are prior work.
This note adds an exact chord-splitting relation and sharper controls tailored
to matchings of edges lying on no pentagon, including a maximum matching.

## 1. Exact matching signatures

Let G be a finite simple graph with no dyadic cycle, and let M be a matching
whose edges lie in no triangle. For a simple cycle C put

    A(C) = M intersect E(C),
    B(C) = {e in M : both endpoints of e lie on C, but e is not in E(C)}.

Thus B records matching chords. Put L=|C|, P the largest power of two below L,
and r=L-P. We consider P>=4 and r>0.

For S subset M, the image of C is a simple dyadic cycle of length P exactly
when

    |S intersect A(C)| = r,       S intersect B(C) = empty.       (1)

Indeed selected cycle edges contract disjoint subpaths of length one. A
selected matching chord identifies separated vertices of the cycle, while
selected matching edges with at most one endpoint on C identify no two of its
vertices. Matching disjointness prevents longer identifications. At most half
the cycle edges can be selected, so eligible cycles do not collapse below
three vertices. The exact projected length is L-|S intersect A(C)|.

This is the matching specialization of the prior exact component-compatibility
condition, recorded here to specify the new arguments precisely.

If M consists of edges lying on no C5 and G has no C3,C4,C8, then every C9 has
B(C)=empty. A chord of C9 has a shorter arc of length at most four; its union
with the chord creates C3,C4 or C5, all impossible for an edge of M. The same
conclusion holds for C6 and C7 already from C3/C4-freeness.

## 2. An exact closure relation when a matching chord is selected

Assume C witnesses S in (1), and f in B(C). In particular f is not selected.
Write Q1,Q2 for the two arcs between f's endpoints, with lengths l1,l2.
Let A_i be the matching cycle edges on Q_i and s_i=|S intersect A_i|. Then

    A_1 disjoint union A_2 = A(C),
    s_1+s_2=r,
    (l1-s1)+(l2-s2)=P.

The two chord cycles C_i=Q_i union {f} are genuine simple cycles of G. Their
matching cycle-edge sets are A_i union {f}. Their matching chord sets are
disjoint subsets of B(C) minus {f}: the two chord cycles share only the
endpoints of f, which no other matching edge can meet.

Consequently, after contracting S union {f}, both C_i still project simply,
with respective lengths

    q_1=l1-s1,       q_2=l2-s2,       q_1+q_2=P.          (2)

These are simple cycles of length at least three. The usual matching quotient
is simple because selected-edge triangles and C4s are absent. In particular
P cannot be four in this chord situation, so P>=8.

The image of the original C has split into those two cycles. Both
descendants are dyadic if and only if

    q_1=q_2=P/2.                                        (3)

For if q_1=2^a and q_2=P-2^a are both positive, q_2 is dyadic exactly when
a=log2(P)-1. Because P is a power of two and q_1,q_2<P, one
dyadic summand alone does not imply the other is dyadic. Explicitly:

- **Both descendants are dyadic** if and only if (3) holds.
- **At least one descendant is dyadic** if and only if q_1 or q_2 is a power
  of two. This can occur without balance, for example 4+12=16.

The balance condition is a useful sufficient condition producing two forced
lower-scale witnesses, not a necessary condition for any descendant witness.
This distinction avoids a false power-of-two inference.

Whenever q_i is dyadic, the original C_i has length q_i+s_i+1 and selected
matching count s_i+1>0. Matching disjointness bounds that count by half the
cycle length, giving s_i+1<=q_i; equality would make the original C_i dyadic
and is impossible. Thus C_i is an exact witness for S union {f}, with
preceding power q_i<P. Every successful descendant therefore strictly lowers
the dyadic scale. In the balanced case both scales are P/2, and the two raw
rows are distinct: their cycle-edge sets share only f, while s_1+s_2=r>0.

### Exact count of balanced transitions

For a fixed C and chord f, let a_i=|A_i|, a=a_1+a_2, b=|B(C)|, and

    h=l1-P/2.

Among the selections S witnessed by C, the number with a balanced split when
f is added is exactly

    binom(a_1,h) binom(a_2,r-h) 2^(|M|-a-b),              (4)

where an out-of-range binomial coefficient is zero. The first two factors
choose the required selected edges on the two arcs; all b matching chords
must remain unselected, and every other coordinate is free. This constraint
retains actual chord positions, not merely the counts a,b,r.

More generally, replace P/2 by any dyadic q in {4,8,...,P/2} in the first
arc formula to count selections giving a dyadic first descendant. Do the
same with the second arc. Adding these counts gives all successful chord
transitions, except that the balanced count (4) must be subtracted once to
avoid counting its two descendants twice. Distinct powers on the same arc
give disjoint selection events, and the two arcs can both be dyadic only
in the balanced case. This supplies an exact local closure test for a
purported family of matching-cycle signatures.

## 3. Raw coverage can fail even when every matching edge avoids pentagons

Fix a power of two P>=8. Let G be a theta graph with three internally disjoint
u-v branches of lengths 1,P,P+1. Its only cycle lengths are

    P+1, P+2, 2P+1.

All are nondyadic; G is simple, subcubic and 2-connected, and it contains no
pentagon. Thus every edge belongs to F, the set of edges lying on no C5.

Let f=uv be the one-edge branch, and choose e strictly internal to the
P-edge branch. The pair M={e,f} is a matching. The cycle of length P+1 has
signature

    r=1, A={e,f}, B=empty,

and the cycle of length 2P+1 has signature

    r=1, A={e}, B={f}.

Their raw count equations cover all three nonempty subsets of M. But the
second signature is incompatible with selecting both edges. Contracting
{e,f} actually leaves two cycles of lengths P-1 and P+1 sharing a vertex,
neither dyadic. The raw cover is a false positive.

The first example has 17 vertices, cycle lengths 9,10,17, and a matching of
two edges lying on no pentagon. This differs materially from the older
theta(1,4,5) control, whose chosen edges were adjacent geodesic edges and
whose unit branch lay on a pentagon.

For a positive comparison, choose e inside the P+1 branch instead. The outer
cycle still witnesses S={e}; adding f now splits it into two P-cycles after
contraction. The two original chord cycles provide exactly the distinct
descendant witnesses described in Section 2. All three nonempty subsets
have actual dyadic quotient cycles in this version.

Neither version is a minimum-degree-three graph. Both have order 2P+1 and
degree deficit 2P-1.

## 4. A maximum F-matching can be dense and satisfy the entire compatible cube

The earlier geodesic control uses a chain of pentagons. The following choice
of its closing-path parameters makes the relevant matching **maximum in F**
and makes its density exceed the new cubic 5/26 bound. It therefore removes
maximum-matching and density alone as possible explanations for an immediate
contradiction. Its explicit escape remains positive degree deficit.

Fix a power of two P>=8. Let

    t=3 if P=1 mod 3, and t=4 if P=2 mod 3,
    r=(P-t+2)/3,       d=r+1.

Then r>=2. Take r vertex-disjoint C5 gadgets. In each gadget choose junctions
a_j,b_j whose two arcs have lengths two and three. Join b_j to a_(j+1) by one
edge for j=1,...,r-1. Close the chain by a separate a_1-b_r path of length t,
whose internal vertices are new.

This is simple and subcubic. It is 2-connected: the closing path and all short
gadget arcs first form one cycle, and each remaining long arc is an ear with
new internal vertices between distinct existing vertices.

Every cycle avoiding the closing path is one local C5, because the rest is a
chain of cycle blocks connected by bridges. A cycle using the closing path
must cross the whole chain, choosing independently one arc in every gadget.
Its length is

    t+(r-1)+2r+j=P+1+j,       0<=j<=r.

Thus the complete cycle spectrum is {5} union {P+1,...,P+d}. Since d<P, none
is dyadic. All pentagons are exactly the local gadgets.

Therefore F is exactly the t-edge closing path plus r-1 isolated connector
edges, with isolated vertices omitted from this description. Its maximum
matching has size

    nu(F)=ceil(t/2)+(r-1)=r+1=d.

Choose any maximum matching M. Every outer cycle contains **all edges of F**,
and hence every edge of M. For any nonempty S subset M, choose an outer cycle
of length P+|S| by taking |S|-1 long gadget arcs. After contracting S, its
image is a simple P-cycle: the contracted matching edges are cycle edges,
and no edge of M is a chord of that cycle. Every nonempty Boolean selection
is therefore witnessed with exact compatibility retained.

The counts are

    N=5r+t-1,
    |E(G)|=6r+t-1,
    D=3N-2|E(G)|=3r+t-1=P+1.

Moreover

    |M|=r+1 > N/5 > 5N/26.

Thus simplicity, subcubic degree, 2-connectivity, all dyadic exclusions, a
maximum matching in F, density above 5/26, and complete exact matching-cube
coverage can coexist. The construction has D=P+1, not D=0. It is not an
Erdős–Gyárfás counterexample and does not satisfy the global minimum-order
comparison hypothesis. A successful contradiction must use additional
degree saturation or compatibility beyond one such matching.

The raw/signature lower bound is attained exactly: the outer cycles supply
the d distinct signatures (j,M,empty), j=1,...,d. Duplicate cycles with the
same number of long arcs give the same signature. Local pentagons use no
matching edges and cannot witness a nonempty selection.

## 5. Exact executed checks

Run the adjacent standard-library verifier:

    python3 -I verify_matching_controls.py

It checks both theta choices for P=8,16,32. In every case it enumerates all
original and quotient cycles, computes raw and exact matching signatures,
and confirms the stated false-positive and positive outcomes.

For the maximum-matching controls it independently enumerates all original
cycles, obtains the actual C5-free edge set F, checks a matching and vertex
cover of equal cardinality, checks 2-connectivity by every vertex deletion,
and constructs an explicit simple dyadic quotient cycle for every nonempty
matching subset. For P=8 and16 it also independently enumerates quotient
cycles for every selection.

| P | r | t | N | D | nu(F) | Original simple cycles | Nonempty selections checked |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | 2 | 4 | 13 | 9 | 3 | 6 | 7 |
| 16 | 5 | 3 | 27 | 17 | 6 | 37 | 63 |
| 32 | 10 | 4 | 53 | 33 | 11 | 1,034 | 2,047 |

All checks passed. The receipt `matching_control_verification.json` includes
the verifier SHA-256, exact edge lists, maximum matchings, covers and counts.
The arbitrary-P statements rest on the written construction and cycle
classification; these finite checks validate their implementation.
