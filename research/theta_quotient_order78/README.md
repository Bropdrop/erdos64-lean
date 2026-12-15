# Small-quotient exclusion via doubled-bundle packing and octagon chords

15 December 2026. New written restricted result with finite local certificates.
No resolution of Erdős #64, no Lean formalization, no external peer review,
and no merge. No paid model calls.

## Result

Let G be a globally minimum-order counterexample among ALL nonempty finite
simple graphs of minimum degree at least three. Assume additionally that
G is cubic and has a spanning partition into induced C5 blocks (P pentagons)
and induced theta(2,3,3) blocks (T thetas). Write b=P+T, n=5P+7T.

**Then b>=14, T>=4, and n>=78.**

This strengthens the restricted b>=10, T>=3, n>=56 result in PR #46.
The proof does not establish a spanning-partition reduction for arbitrary
counterexamples. In fact, the local neighborhood inequality below holds
for any cubic dyadic-free graph with this spanning partition, without
global minimality.

## Pinned inputs and current source status

- Parent PR #46: d35eefd1cf37673088d00debc54e62b8c2d9af19,
  research/corridor_subset_obstructions/root/SMALL_CLUSTER_QUOTIENTS.md.
- PR #42: c5c210f7c86ba3adb361657514d30c31d016a30c,
  research/theta_cluster_density/README.md, sections 1 and 4.
- PR #43: 3bc143d8a6949a85d3e84adeab33cd21517aea89,
  research/mixed_turn_spectrum/README.md, pentagon degeneracy.
- Five-port refinement: ab43ecf3a9151c041ba03f66c9d13f6bee846841,
  research/matching_theta_continuation/pairs/MIXED_RESIDUAL_PORTS.md,
  as pinned in PR #46.

Rechecked exact branch heads: odd-descent
666770811c5f20e715207462d431ccf3a34af565; cycle-factor-061
0b5b63d86bc7df568f1b9e93ec646c266eedbe46; short-arms-067
3ff9d11db2ad718d61d22459b0fcbde7b86aae83 (PR #17);
unequal-boundary-068 07b9c6d155b161e4079aee3a614175f74f1451d4
(PR #18); compatible-corridors-theta-subsets
d35eefd1cf37673088d00debc54e62b8c2d9af19 (PR #46).
The odd-descent branch contains reported Lean-checked matching and packing
results, not rebuilt in this run; the ring and cluster-lifting packets
include written arguments and finite certificates, not unrestricted Lean
proofs. The latest PR #46 was inspected to avoid duplicating its result.
Earlier large certificate sweeps were not replayed.

Let M be the loopless link multigraph and Q its simple quotient. Each block
has five saturated ports, so M is 5-regular and b is even. By the pinned
exact digon result, each bundle has multiplicity at most two, no doubled
bundle joins two pentagons, and a doubled theta-pentagon bundle uses a D
pair at its theta. A doubled theta-theta bundle uses B at one end and D
at the other. Hence Q has minimum degree three. Write d(v)=deg_Q(v),
r(v)=5-d(v), the number of doubled bundles incident to v.

By the pinned mixed dyadic lift theorem, every dyadic quotient cycle
must use exactly one theta, with the other turns E (adjacent pentagon
ports); the theta turn is C for a power-of-four quotient length and
D for twice a power of four. Both cycle bundles at the theta must be
singletons, and its quotient degree is at least four. For a quotient
square, the unique theta must have degree five (five-port refinement).
The degree-five conclusion for squares and the all-scale dyadic-cycle
classification are inherited dependencies, not reproved in this packet.

## 1. Triangles and squares containing theta vertices

Use theta labels u-a-v, u-b-c-v, u-d-e-v. The charged length sets
(internal simple path plus one outgoing link) are

    A={3,4,6,7}, B={2,5,6}, C={3,5,6}, D={4,5,7},
    E={2,5}, F={3,4}.

A uses a with any other port; B uses bc/de; C uses bd/ce; D uses be/cd.
E and F are adjacent and nonadjacent pentagon contacts. Distinct blocks
give independent simple internal routes.

**Lemma 1.** No triangle in Q contains two or more theta vertices.
Proof: choose one link for each of its three bundles. The 40 unordered
three-turn type profiles with at least two theta turns all have a sum
equal to 8 or 16 (verify.py exhausts these profiles). Their routes use
three distinct blocks and concatenate into a simple host cycle. QED.

Every square in Q contains exactly one theta, by the inherited theorem;
that theta has degree five. Moreover any fixed theta u belongs to at
most two squares. Indeed, its square turn must be one of the two C
pairs bd or ce, with singleton links. Each pair fixes two neighboring
pentagons x,y. If two squares used that same pair, there would be
distinct opposite pentagon vertices w,w' adjacent to x and y. Then
x-w-y-w'-x is an all-pentagon square, forbidden. Thus each C pair
supports at most one square. Write q(u) for the number of quotient
squares containing theta u; q(u)=0 if d(u)<5 and q(u)<=2 otherwise.

## 2. New local doubled-bundle packing inequality

**Lemma 2.** For every theta u,

    6 d(u) <= 2b + 3 + q(u).

Proof. Put N=N_Q(u) and R=V(Q) minus (N union {u}). Every doubled
bundle has a theta endpoint. No doubled bundle joins two vertices
of N, since such an edge together with u would be a triangle with
at least two theta vertices, contrary to Lemma 1.

A vertex w in R can receive at most one doubled bundle from N.
If it received two, from distinct x,y in N, u-x-w-y-u would be a
square containing another theta: at least one endpoint of any such
doubled bundle is a theta distinct from u. This is forbidden. The
same reasoning actually forbids a second N-neighbor (even by a
singleton) of any w receiving a doubled bundle.

Consequently the doubled incidences at vertices in N satisfy

    sum_{v in N} r(v) <= r(u)+|R|
                       = b+4-2d(u).

The left side counts each doubled edge meeting N exactly once because
there is no doubled edge inside N; r(u) counts those ending at u.
It follows that

    sum_{v in N} (d(v)-1)
       = 4d(u) - sum_{v in N} r(v)
       >= 6d(u)-b-4.

For w!=u write c(u,w)=|N_Q(u) intersect N_Q(w)|. The same sum is
sum_{w!=u} c(u,w). For an integer c>=0 we have
c <= 1 + binomial(c,2); the binomial counts unordered choices of two
distinct common neighbors, each giving a square through u with opposite
vertex w. Summing counts each square through u once. Thus

    sum_{v in N}(d(v)-1) <= b-1+q(u).

Combine the bounds. QED.

For d=3,4,5 this gives respectively b>=8,11,13 (before evenness),
since q=0,0,<=2. In particular:

- On b<=10, no theta can have degree four or five.
- On b=12, no theta can have degree five, so Q is C4-free.
- Every theta of degree five needs b>=14.

Global minimality forces a dyadic cycle in Q because Q has minimum
degree three and b<n. The residual theta on that cycle must have
degree at least four. Therefore b<=10 is impossible.

## 3. A residual quotient C8 admits no chord from its theta

**Lemma 3.** Suppose a simple quotient C8 has one D theta u and seven
pentagons P1,...,P7 with E turns. In a dyadic-free host there is no
additional link from u to an interior pentagon Pi, 2<=i<=6.

Proof by exhaustive finite local certificate. Orient the ring
u,P1,...,P7,u. Let (p,q) be its ordered D contacts at u. There are
four possibilities (b,e),(e,b),(c,d),(d,c). Any extra link uses
one of the three other theta ports r. At Pi, rotate and if necessary
reflect the pentagon so its incoming and outgoing contacts are sites
0 and 1; the extra contact j is in {2,3,4}. For every one of the
4*3*5*3=180 configurations, the chord splits the quotient cycle into
two simple cycles. Their turn spectra are exactly

    type(p,r) + type(0,j) + (i-1) copies of E,
    type(q,r) + type(1,j) + (7-i) copies of E.

Here plus denotes independent sumsets, not a quotient-length assertion.
The verifier independently enumerates the actual 20 local port-pair
path spectra, forms the two sumsets, and checks that one contains a
dyadic length. It also constructs each of the 180 actual 42-vertex
host subgraphs with the chord and performs a separate unweighted
simple-cycle DFS for the certified length. All pass (64 witnesses
of length 8 and 116 of length 16, choosing the least certified
target). Therefore no such chord can occur. This applies separately
to either link of a doubled chord. QED.

## 4. Excluding the twelve-block quotient

Suppose b=12. By Lemma 2 Q is C4-free. Its only possible dyadic cycle
length is therefore 8, and global minimality forces such a cycle.
By the inherited classification it uses one D theta u of degree four
and seven pentagons. In particular P>=7, T<=5.

Let D0 count doubled bundles in M and z count vertices of degree three
in Q. Since sum r(v)=2D0, the number of unordered length-two wedges is

    W = sum_v binomial(d(v),2) = 120-8D0+z.

A C4-free simple graph has at most one common neighbor per unordered
pair, so W<=binomial(12,2)=66. Also z>=2D0-12, since each non-degree-three
vertex contributes at most one to sum r. If D0<=6, then W>=72, impossible.
If D0=7, W=64+z forces z=2, W=66. Then every unordered pair of
vertices has exactly one common neighbor. In particular every edge
is in exactly one triangle. At each vertex its neighbors are paired
by these triangles, so every degree is even, contradicting z=2.
Thus D0>=8.

Every doubled bundle has a theta endpoint, and at least one theta has
degree four. Therefore

    8 <= D0 <= sum_{theta v} r(v) <= 2T-1 <= 9.

It follows that T=5, P=7. All pentagons occur on the residual C8.

The residual theta u has exactly one doubled bundle because d(u)=4.
Both of its C8 bundles are singletons by the pinned exact cycle
classification. Lemma 3 prohibits every chord from u to the other
five pentagons, so the doubled bundle joins u to another theta w.
At u the C8 turn is D (be or cd). Among the remaining three ports
the only possible doubled pair is the complementary D pair (cd
or be): there is no B pair on those remaining ports. Consequently
the doubled bundle uses B at w.

Let h count theta-theta doubled bundles. Then h>=1 and

    D0+h = sum_{theta v} r(v) <= 9.

Together with D0>=8 this forces D0=8, h=1, and sum r over theta
vertices equal to nine. Since r(u)=1 and every other theta has r<=2,
each other theta, including w, has r=2. At w the first doubled pair
is B; its second doubled pair must also be B, since no D pair is
disjoint from a B pair on the same five-port theta and no other
pair type is allowed for a double. A B doubled pair cannot face a
pentagon; its other endpoint must be a theta with a D doubled pair.
This gives a second theta-theta doubled bundle, contradicting h=1.
Thus b=12 is impossible.

## 5. Final order bound and limitations

We have proved b>=14 by evenness. The inherited global-minimality
pentagon degeneracy argument gives P<=5T-6 whenever P>=2: the
pentagon-only simple quotient is 2-degenerate, because a smaller
minimum-degree-three subgraph there would have a dyadic cycle,
which lifts through pentagons. Its at most 2P-3 internal edges
leave at least P+6 ports facing thetas, which have capacity 5T.
If T<=3 then P=b-T>=11, contradicting P<=5T-6<=9.
Hence T>=4 and n=5b+2T>=78. QED.

The chosen attack was a local degree/double-bundle packing count,
then an exact residual octagon chord test and a twelve-block
degree-count contradiction. This is stronger than treating the
quotient as an unweighted graph with only a square restriction:
the orientation of its doubled bundles is essential. The order
78 bound is not claimed sharp. Larger quotients, quotient cycles
with many possible residual scales, vertices outside the partition,
and mixed-degree graphs remain open. No universal reduction to
these clusters or solution of the unrestricted conjecture is claimed.

## Replay

    python3 -I research/theta_quotient_order78/verify.py

Locally executed successfully with Python standard library only:
20 exact local port pairs, all 40 triangle type profiles containing
at least two theta turns, all 180 chord hosts with direct DFS,
16 order-12 C4-free degree-count arithmetic profiles (not graph
isomorphism classes), and the three numerical local thresholds.

SHA-256 of the executed script:
db6a03d434bc4f78b67f785298b8b2f0e3c2a546f3e48cbdb460045e49846753.
Git blob e71655dbb80c2a143ece40252206b5e0a9774cf1 was confirmed after
upload; it matches the locally executed script byte-for-byte.

Astra run 49378627091 was rechecked. All three jobs failed with
terminal failed / credit_balance_exhausted / zero visible output
parts (sanitized logs, 14 Dec 2026); three unexpired artifacts
were listed. No retry or paid submission, no Codex Cloud use, no
permissions/secrets changes. The mathematical argument is independent
of any Astra output.
