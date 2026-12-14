# Packet 058: Pentagon lifting, minimal-counterexample exclusion, and the 30-vertex exceptional rotation

**Mathematical status (14 December 2026):** Proved elementary propositions and a finite, independently checkable classification. **This does not solve Erdős–Gyárfás #64.** In particular, the existence of a smaller dyadic-free 5-regular quotient is not ruled out. The results below concern the minimum-order counterexample and an explicitly delimited cubic family.

## Definitions

A *dyadic cycle* is a **simple** cycle of length `2^k` for some integer `k >= 2`. A *pentagon factor* in a simple cubic graph is a spanning 2-factor whose components are 5-cycles. Contracting its cycles gives a multigraph, with loops from chords and parallel links retained until ruled out. A *pentagonal truncation* of a simple 5-regular graph `H` replaces every vertex of `H` by a 5-cycle and joins the five sites to the incident edges in an arbitrary cyclic order.

## Lemma 1: Two pentagons, two links

Let `P` and `Q` be vertex-disjoint 5-cycles and let `e,f` be two edges between them. Assume that the two endpoints of `e,f` on `P` are distinct and likewise on `Q`. Then `P union Q union {e,f}` contains a simple 4-cycle or a simple 8-cycle.

**Proof.** The shorter arc between the two attachment sites on a pentagon has length 1 or 2; the complementary arc has length 4 or 3, respectively. For the two pentagons the four pairs of short lengths are `(1,1)`, `(1,2)`, `(2,1)`, `(2,2)`. In the first case use the two short arcs, producing `1+1+2=4`. In the remaining cases choose lengths `(4,2)`, `(2,4)`, or `(3,3)` respectively, producing `8` after adding the two links. Internal disjointness of the two pentagons gives a simple cycle. QED.

A chord of a 5-cycle similarly gives a 4-cycle by joining the chord with its complementary 3-edge arc. Therefore any **dyadic-free cubic graph with a pentagon factor** has no chords in these factor cycles and has **at most one link** between any pair.

## Lemma 2: Dyadic quotient cycles lift through pentagons

Let `C` be a simple cycle of length `r=2^k`, `k>=2`, in a simple 5-regular quotient `H` of a cubic pentagonal truncation `G`. Then `G` has a simple cycle of length either `2r` or `4r` entirely inside the rings of `C` and their chosen links.

**Proof.** At each of the `r` pentagons on `C` the two selected inter-ring edges end at different sites. Choose the shorter internal arc; its length `d` is 1 or 2. Let `a` be the number of rings with `d=1` and `b` the number with `d=2`, so `a+b=r`. With all short arcs the resulting simple cycle has length

    r + a + 2b = 2r + b.

Changing a `d=1` short arc to its complementary arc increases the length by 3; changing a `d=2` short arc increases it by 1. Thus all lengths

    2r + b + 3x + y,  0 <= x <= a, 0 <= y <= b,

are realized by simple cycles, using disjoint rings and exactly one traversal of each of the `r` links.

If `b=0`, using all short arcs gives length `2r`, a power of two. Suppose `b>=1`. We claim that length `4r` can be obtained; equivalently, there exist `x,y` in the indicated ranges with

    3x + y = 2a + b.

If `b>=2`, the intervals `[3x,3x+b]` for consecutive `x=0,...,a` meet or are adjacent. Their union covers every integer between 0 and `3a+b`, including `2a+b`.

If `b=1`, then `a=r-1` and the needed increment is `2r-1`. Powers of two are not divisible by 3. If `r=1 mod 3`, choose `y=1`, `x=(2r-2)/3`. If `r=2 mod 3`, choose `y=0`, `x=(2r-1)/3`. In both cases `0<=x<=r-1`. Thus `4r` is attainable. QED.

Notice that **no contraction is claimed to preserve cycle length**. Instead, the formula above constructs a new simple cycle of a specified dyadic length in the uncontracted cubic graph.

## Theorem 3: A minimal counterexample has no pentagon factor if cubic

If a minimum-order counterexample to the Erdős–Gyárfás conjecture exists, it cannot be a cubic graph with a spanning pentagon factor.

**Proof.** Let `G` be such a putative cubic minimum-order counterexample, and assume it has a pentagon factor with `t` components. Because `G` is dyadic-free, Lemma 1 rules out chords and multiple links. The factor contraction `H` is therefore **simple**. Each of its vertices has five distinct neighbors, since each of the five sites on a factor pentagon has precisely one external cubic edge. Hence `H` is a simple 5-regular graph with `t=|V(G)|/5 < |V(G)|` vertices. By minimum-order choice, `H` contains a simple dyadic cycle. Lemma 2 then lifts this cycle to a simple dyadic cycle of `G`, contradiction. QED.

**Scope warning:** This does **not** prove every cubic graph with a pentagon factor has a dyadic cycle. The argument uses global minimum order among *all* minimum-degree-three counterexamples. In fact it proves the useful contrapositive that a dyadic-free cubic pentagon truncation would yield a **smaller dyadic-free 5-regular graph**, not that such a graph is known to be impossible.

## Corollary 3A: Every minimal cubic counterexample has a sparse pentagon quotient

A stronger consequence does not require **every** factor component to be a pentagon. Suppose `G` is a globally minimum-order dyadic-free simple graph with minimum degree at least three, and suppose further that `G` is cubic. Take **any** spanning 2-factor `F`. Let `P` denote its `p` pentagonal components, and let `H_P` be the (ordinary) graph whose vertices are these components and whose edges are the links between different pentagonal components. Lemma 1 makes `H_P` simple.

**Claim.** `H_P` is **2-degenerate**: every nonempty induced subgraph contains a vertex of degree at most two. In particular, for `p>=2`,

    e(H_P) <= 2p-3.

**Proof.** If some induced subgraph `H_P[S]` had minimum degree at least three, it would be a simple graph of strictly fewer vertices than `G` (there are at most `|V(G)|/5` pentagons). By global minimality, `H_P[S]` contains a simple dyadic cycle. Its vertices are pentagonal factor components with distinct inter-ring links, so Lemma 2 lifts that cycle to a dyadic cycle of `G`. Contradiction. The standard deletion induction on a vertex of degree at most two gives the edge bound `2p-3`. QED.

Each pentagon has five off-factor edges, with no internal chord. Since at most `2e(H_P)` of these end at another pentagon, at least

    5p - 2e(H_P) >= p+6

links go to **nonpentagonal** factor components, for `p>=2`. Each such link uses a different exterior vertex by cubicity. Consequently the number of vertices **outside the pentagons** is at least `p+6`, giving

    |V(G)| >= 6p+6    (p>=2).

Thus an arbitrary 2-factor of a cubic global minimum counterexample cannot have an overwhelmingly dense cluster of pentagons: even its induced quotient on the pentagons must remain 2-degenerate. This is a necessary structural restriction, **not** an elimination of all possible 2-factors or all minimal counterexamples.

## Theorem 4: Complete classification for pentagonal truncations of K6

Take the six vertices `0,...,5` of `K6`. Replace vertex `i` by a 5-cycle with one site `(i,j)` for each `j != i`. Link `(i,j)` to `(j,i)` for each unordered pair `{i,j}`. The five sites around each ring may occur in **any cyclic order**.

Then the resulting cubic graph contains a simple 8-cycle or a simple 16-cycle. More precisely: if it has no 8-cycle, its six local undirected cyclic orders are uniquely determined **up to relabeling**. The unique exceptional graph has 30 vertices, no 4- or 8-cycles, and an explicit 16-cycle.

**Proof.** For a triangle `{i,j,k}` in the quotient, write `A_i(j,k)=1` if the contacts `j,k` are consecutive around ring `i`, and `0` if they are at cyclic distance two. If the three values `A_i(j,k), A_j(i,k), A_k(i,j)` are not all equal, the links and independent ring arcs yield a simple 8-cycle: if the short arc lengths are `(1,1,2)`, choose `(1,1,3)`, and if they are `(1,2,2)`, take all three short arcs. Each gives five ring edges plus three links. Therefore **absence of 8-cycles implies that all three indicators agree for every quotient triangle**.

Relabel the quotient so that the cyclic order at ring zero is `(1,2,3,4,5)`. The equal-indicator conditions for each triangle `{0,i,j}` force the two neighbors of contact `0` on ring `i` to be exactly the two neighbors of `i` on ring zero. Thus at every ring `i=1,...,5` there are only two possible undirected cyclic orders, differing by swapping the middle two unforced labels. Write `b_i=0` for the order displayed in the first column below, and `1` for the swapped alternative:

| Ring | Order for bit 0 | Bit forced by remaining triangles |
|:--:|:--|:--:|
| 1 | `(0,5,3,4,2)` | 0 |
| 2 | `(0,1,4,5,3)` | 0 |
| 3 | `(0,2,1,5,4)` | 1 |
| 4 | `(0,3,1,2,5)` | 0 |
| 5 | `(0,4,2,3,1)` | 0 |

For completeness, five indicator equalities from the triangles not containing zero give, in the order written,

    b1 = 0,          triangle (1,2,3), first equality;
    b1 XOR b3 = 1,   triangle (1,2,3), second equality;
    b1 XOR b2 = 0,   triangle (1,2,4), first equality;
    b5 = 0,          triangle (1,2,5), second equality;
    b4 = 0,          triangle (1,3,4), second equality.

These equations uniquely give `(b1,b2,b3,b4,b5)=(0,0,1,0,0)`. Direct substitution into the remaining triangle conditions confirms consistency. The actual canonical ring orders are therefore

    R0 = (1,2,3,4,5)
    R1 = (0,5,3,4,2)
    R2 = (0,1,4,5,3)
    R3 = (0,2,5,1,4)
    R4 = (0,3,1,2,5)
    R5 = (0,4,2,3,1).

Now the quotient 4-cycle `0-1-2-3-0` lifts using internal ring arc lengths `(2,4,2,4)` and four links. This gives `2+4+2+4+4=16` edges. One exact witness, listing its 16 distinct vertices in order, is

    (0,3),(0,2),(0,1),(1,0),(1,5),(1,3),(1,4),(1,2),
    (2,1),(2,0),(2,3),(3,2),(3,5),(3,1),(3,4),(3,0)

with the last vertex joined back to the first. Every consecutive edge is a ring edge or a link as defined. Thus the exceptional case also has a dyadic cycle. QED.

**Computational cross-checks, not needed for the proof:** There are twelve undirected cyclic orders of five labels at ring zero. At each fixed one, exactly one of the 32 forced completions satisfies all triangle-indicator equalities, giving twelve labeled survivors, one orbit under relabeling. A direct exhaustive simple-cycle enumeration for the canonical survivor yields zero 4-cycles, zero 8-cycles and **825 simple 16-cycles**. It is a 30-vertex, 45-edge primitive cubic graph: it is 3-vertex-connected and has exactly thirty three-edge cuts, each isolating one vertex. See `verify_pentagon_k6.py` for a standalone certificate.

## Related literature and priority

A December 10, 2026 working paper, *Power-of-two cycles in Petersen covers and sparse graphs* (MathLab / Chengyi Fang, research sponsor), section 9, also analyzes pentagon components; its section headed **Pentagon truncation** proves a dyadic-cycle result for 5-regular rotation systems under an additional two-face hypothesis. That result should be credited and its assumptions not silently removed. Our Lemma 2 is a different, conditional **cycle-lifting** statement and Theorem 3 concerns **global minimality**, not an unconditional result for every truncation. This note makes no claim of priority over unpublished or unindexed work.

The unrestricted conjecture remains open, as recorded by Bloom's Erdős Problems #64 and Ducoffe–Dumitru (2026). All statements above are **partial**. Neither a counterexample nor a proof for arbitrary minimum degree at least three is claimed.

## Reproduction

Run, using only the Python standard library:

```sh
python3 verify_pentagon_lift.py
python3 verify_pentagon_k6.py
```

The first tests every short-arc count for power-of-two quotient lengths through 1024. The second checks all normalized K6 local rotation assignments, independently enumerates C4/C8/C16 in the exceptional graph, verifies the explicit C16, and exhaustively audits vertex connectivity and three-edge cuts. The written proofs do not rely on these finite checks except for additional validation.