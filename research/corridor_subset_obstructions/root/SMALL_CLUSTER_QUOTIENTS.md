# Small cluster quotients cannot support a minimum counterexample

15 December 2026. Written restricted theorem with a finite corroborating
check. No new Lean formalization, external peer review, historical-priority
claim, or solution of the unrestricted conjecture.

## 1. Scope and explicit dependencies

Let G be a globally minimum-order actual counterexample to Erdős–Gyárfás,
where comparison is against ALL nonempty finite simple graphs of minimum
degree at least three. Assume additionally that G is cubic and its vertices
are partitioned into induced pentagons and induced theta(2,3,3) blocks.
Let P,T count these blocks, b=P+T, and n=5P+7T.

The simple quotient Q identifies each block and merges parallel links.
The following established inputs are used:

1. Every block has five saturated ports. A pentagon–pentagon bundle has
   multiplicity at most one; any bundle involving a theta has multiplicity
   at most two. Consequently Q has minimum degree at least three.
2. Every simple dyadic quotient cycle has a dyadic simple host lift except
   the two exact one-theta passage profiles. In particular a quotient C4
   in a dyadic-free host contains exactly one theta, uses its C passage
   (charged spectrum {3,5,6}), and has adjacent pentagon turns elsewhere.
3. The theta on such a C4 has degree five in Q. Its two cycle bundles are
   singletons. The residual C pair is bd or ce in the labeling
   u-a-v, u-b-c-v, u-d-e-v. The remaining three ports contain no B or D
   pair, whereas every doubled theta bundle must use B or D. Thus all
   five bundles are singletons.

Inputs 1–2 are in [PR42, Section4](https://github.com/Bropdrop/erdos64-lean/blob/c5c210f7c86ba3adb361657514d30c31d016a30c/research/theta_cluster_density/README.md).
Input 3 is in the independently reviewed
[five-port refinement](https://github.com/Bropdrop/erdos64-lean/blob/ab43ecf3a9151c041ba03f66c9d13f6bee846841/research/matching_theta_continuation/pairs/MIXED_RESIDUAL_PORTS.md).
The mixed lifting theorem includes a finite computer-assisted induction;
this note preserves that dependency rather than relabeling it as Lean.

## 2. A square through a prescribed high-degree vertex and any other vertex

**Lemma.** In a finite simple graph H with minimum degree at least three
and order b, if d(u)>=b-3, then for every v!=u there is a C4 containing
both u and v.

**Proof.** If u,v are nonadjacent, their neighborhoods are contained in
V(H) minus {u,v}, and

    |N(u) intersect N(v)| >= d(u)+d(v)-(b-2) >= 2.

Two distinct common neighbors give the square.

If u,v are adjacent, put A=N(u) minus {v}, B=N(v) minus {u}.
Both have size at least two. If their intersection has two vertices,
again use two common neighbors. Otherwise choose x in B minus A,
which is nonempty because |B|>=2. The vertex x is not adjacent to u.
If it had no neighbor in A, its possible neighbors would be confined
to V(H) minus (A union {u,x}), a set of size b-1-d(u)<=2.
This contradicts its degree. Choose y in A adjacent to x; then
u-y-x-v-u is the required simple square. QED.

In particular every graph of minimum degree at least three on at most
six vertices has a C4 through every prescribed pair, because every
vertex has degree at least b-3.

If T>=2 in our quotient, input 2 prohibits any C4 containing two theta
vertices. Applying the lemma to any theta and another theta gives

    d_Q(theta) <= b-4.                                      (1)

There is also the exact neighborhood constraint

    sum_{v in V(Q)} binomial(|N_Q(v) intersect Theta|,2)
       <= binomial(T,2),                                   (2)

since each pair of theta vertices has at most one common neighbor.
For two adjacent theta vertices u,v, no edge may join distinct vertices
of N(u) minus {v} and N(v) minus {u}; such an edge would give a C4
containing both thetas. These are necessary local restrictions, not
a proof that any remaining quotient can be realized.

## 3. Every minimum-degree-three graph of order at most eight has a square

**Lemma.** Every nonempty finite simple graph of minimum degree at least
three and order at most eight contains a C4.

**Proof.** Suppose H is C4-free. For any vertex u write S=N(u), R=V(H)
minus (S union {u}). The graph induced on S has maximum degree at most
one: a vertex of S with two neighbors in S would make a square with u.
Every s in S therefore needs at least one neighbor in R to reach degree
three. Every vertex of R has at most one neighbor in S, since two would
form a square with u. Thus |R|>=|S| and

    b >= 2d(u)+1.                                          (3)

For b<=8 this forces every vertex to have degree three and b>=7.
The handshaking identity excludes b=7, so b=8.

If H is triangle-free, a vertex, its three neighbors, and their six
other neighbors are all distinct: triangles or squares would be needed
for any collision. This gives at least 1+3+6=10 vertices.

Otherwise let a,b,c be a triangle. Each has one neighbor outside the
triangle, called x,y,z respectively. These are distinct: a shared
neighbor of two triangle vertices creates a C4 using the third vertex.
No edge joins x,y,z, because an edge such as xy makes a-x-y-b-a.
The triangle vertices already have degree three. There are only two
other vertices p,q, so each of x,y,z must be adjacent to both p and q.
This makes x-p-y-q-x a C4, contradiction. QED.

## 4. A spanning minimum counterexample needs at least ten blocks

For completeness, T cannot be zero. Global minimality gives a dyadic
cycle in the strictly smaller Q. With only pentagons every such cycle
lifts, contradicting the choice of G.

The quotient induced on its P pentagon vertices is 2-degenerate: if it
had a nonempty subgraph of minimum degree at least three, global
minimality would supply a dyadic cycle there, again lifting through
pentagons. For P>=2 it has at most 2P-3 edges, so at least
5P-2(2P-3)=P+6 actual links leave the pentagon set. Theta port capacity
is 5T. Hence

    P <= 5T-6, whenever P>=2.                              (4)

This is the previously proved count from
[PR43, Section3](https://github.com/Bropdrop/erdos64-lean/blob/3bc143d8a6949a85d3e84adeab33cd21517aea89/research/mixed_turn_spectrum/README.md).
For T=1, (4) is impossible when P>=2; when P<=1 the quotient has at
most two vertices and cannot have minimum degree three. Thus T>=2.

Suppose b<=8. By Section3, Q has a C4. By input 2 it contains one theta,
and by input 3 that theta has degree five. But (1) gives its degree at
most b-4<=4, contradiction. Hence b>=9.

The five-port link multigraph is 5-regular on b vertices, so 5b is even.
Equivalently n=5P+7T is even because G is cubic. Therefore b is even and

    b=P+T >= 10.                                          (5)

If T=2, (4) gives P<=4 for P>=2, contradicting (5). For P<=1 the
quotient again has fewer than four vertices. Consequently T>=3.

**Theorem.** Under the stated spanning, cubic, global-minimality
hypotheses,

    T>=3,   P+T>=10,   n=5(P+T)+2T>=56.

This is a restricted structural exclusion, not an unconditional bound
for arbitrary minimum-degree-three graphs and not a historical-priority
claim. It eliminates all quotients on fewer than ten blocks and all
spanning-factor candidates with at most two theta clusters.

## 5. Verification and review

Run `python3 -I verify_small_quotients.py` from this directory.
The verifier exhausts all labeled graphs of orders four through six
with minimum degree at least three and checks every prescribed pair
against actual square edge sets. It also enumerates all labeled cubic
graphs on eight vertices and confirms that each contains a square.
The two general graph lemmas and the unbounded structural implication
are proved above; they are not inferred from a size-limited search.

The high-degree pair lemma, small-order square lemma, and restricted
56-vertex consequence were independently checked by the audit agent.
The earlier six-vertex pair argument and T>=3 consequence were also
independently checked by the contraction investigator.
