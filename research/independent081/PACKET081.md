# Packet 081 — conditional exterior metric closure and a 508-vertex bound

15 December 2026. Restricted computer-assisted result. Not a proof of
Erdős #64; no Lean formalization or independent peer review claimed.

## Provenance and scope

Heads checked through GitHub:
- research/odd-descent: 666770811c5f20e715207462d431ccf3a34af565.
- research/cycle-factor-061: 0b5b63d86bc7df568f1b9e93ec646c266eedbe46.
- research/short-arms-067: 3ff9d11db2ad718d61d22459b0fcbde7b86aae83.
- research/boundary-expansion-069: b8521979be29a966366a7d7f7aac2ab142cfb36f.
- Packet 076 joint certificate: b3584d2fe0cb2737cf91b49626bcdaa442360e99.
- Packet 080 (base): 0972e56f685e7186babeb192b212237e5057cd6e.

Earlier path-packing Lean theorems are distinct from the written structural
claims and finite certificates of 061 and 067–080. This packet does not
recheck the full Lean archive. It reads the 067, 069, 076 and 080 research
records, reconstructs the 46-vertex fragment F, and independently tests
its relevant short-path spectra and the 30 joint short-route configurations.
The local radius-four ball certificate and initial radius-five/cluster
bounds in packet 069 are dependencies, not new independently executed
certificates. The rooted target-count theorem of 080 is not needed.

## Results

Let G be a finite simple cubic graph containing the labeled fragment F of
packet 067, with no simple power-of-two cycle of length at least four.
Let H retain the 26 ports of F and the exterior vertices, and delete the
edges of F. Ignore isolated saturated vertices of F.

1. The conditional distance lower bounds below apply to any such cubic
   G. More generally they apply to any simple leaf exterior meeting F
   only at its ports, irrespective of exterior maximum degree, provided
   every selected terminal is a leaf and F union H avoids dyadic cycles.
2. If G is primitive cubic (3-connected with no nontrivial 3-edge cut),
   then |V(G)| >= 508. This improves packet 076's 446, but is not a bound
   for arbitrary counterexamples without F and the primitive hypothesis.

## 1. Exterior distance domains and exact simultaneous passages

The verifier enumerates all simple paths in F, without a length cutoff,
from every degree-two port. For a pair p,q and exterior path length l,
if l plus any internal p-q path length is dyadic, the exterior path is
impossible. The internal and external interiors are disjoint. All
additional edges between nonadjacent ports of F are excluded this way;
cubicity and saturation exclude every other possible extra internal edge.
Thus F is induced and each port has exactly one exterior incidence in
a cubic G. The leaf-exterior version assumes these properties directly.

Write d(p,q) for the exterior shortest-path distance, infinity if
disconnected. In [2,13] the only possible finite distances are:

- C0=(32,43): pair distance 2.
- C1=(42,45): pair distance 3.
- C2=(10,11): pair distance 4.
- C3=(16,17,18): distances 9,10,9 on its three lexicographic pairs.
- C4=(26,27,28): distances 9,10,9 on its three lexicographic pairs.

Call a cluster active if some pair in it has distance <=13. Each active
cluster i has at least one actual short shortest-path specification from
the above list W_i. The five clusters are pairwise disjoint. Two paths
from distinct clusters must be vertex-disjoint, since intersection
would give a sum of two cross-cluster distances at most the sum of
their lengths, which is <28, whereas each cross distance is >=14.
This is a special case of the lemma below.

For four distinct endpoints a,b,c,e, compute the set T of exact
numbers of F edges on a simple cycle that uses two selected exterior
passages. Traverse the a-b passage, mark a and b visited, and from b
follow edges in F and exactly one zero-cost jump c-e or e-c, without
revisiting any vertex, returning to a. Record the number of F edges
including the closing edge. If the selected exterior paths have
disjoint vertices and lengths l,m, every recorded n realizes an actual
simple cycle of length n+l+m, and every cycle traversing both paths
is represented. The jump is only an enumeration device; the actual
exterior paths are substituted, preserving lengths and simplicity.

Of the 30 distinct-cluster short-path pairs, 14 give dyadic cycles.
Every one of these 30 results was cross-checked by expanding the two
paths with fresh vertices and running unrestricted graph-level cycle
DFS. Consequently simultaneous activity is impossible for the cluster
index pairs (0,1),(0,2),(0,3),(0,4),(2,3),(2,4). Eleven of the 32
activity patterns remain, not claimed jointly realizable.

## 2. General two-shortest-path closure lemma

Let D(p,q) be any proven lower bounds on exterior distances; D may be
finite even for disconnected pairs. Suppose d(a,b)=l and d(c,e)=m
are finite, and choose actual shortest paths P,Q.

If the four endpoints are distinct and P,Q intersect at x, following
their subpaths to x yields exterior walks that give
    d(a,c)+d(b,e) <= l+m,
    d(a,e)+d(b,c) <= l+m.
Deleting repetitions can only shorten a walk. Both inequalities hold
because each pair of walks uses the four path segments once in total.
Thus if either corresponding sum of D bounds exceeds l+m, the two
paths are necessarily vertex-disjoint. No assumption of consistent
tie-breaking, cubicity, or a shared tree is needed. Under this
condition a dyadic value of n+l+m for n in T contradicts dyadic-freeness.

If the two distance specifications concern the same unordered pair,
they must agree. If they share exactly one terminal, the distance
between the two other terminals must be finite and belong to
[|l-m|,l+m]. If this interval has no length permitted by its internal
path spectrum and at least its known lower bound D, the two
specifications are incompatible by the triangle inequalities.

For each fixed activity pattern, start with the smallest individually
allowed distance for each pair, excluding <=13 for all pairs not
contained in an active cluster. Given the current D, reject a candidate
d(a,b)=l if there exists an active cluster i such that EVERY short
candidate in W_i is incompatible by the preceding lemma. This is
sound even though we do not know which short witness occurs: the
actual witness must be one of W_i. Use the least remaining candidate
as the new lower bound and repeat synchronously. Induction shows
each update is valid for every ambient graph satisfying the pattern.
Infinity satisfies every finite lower bound.

The verifier uses candidates through 128 inclusive. This is not an
ambient distance cutoff. Every pair admits 128 to the individual
length test, since internal paths have positive length <=45, and
128 < 128+n < 256. With a short witness m<=10 and T internal
edge count <=46, the sum 128+m+n is likewise strictly between
128 and 256. The same-pair test cannot require 128 to match a short
witness if it is the only witness; the least accepted candidate for
that active pair is its short distance, and the verifier checks a
candidate exists for every pair and every update. For a triangle
support interval that extends above 128, its lower end is <=128,
and 128 itself is allowed in the third pair and meets every D
used here. Hence truncation never falsely excludes triangle support.
The finite updates are monotone and terminate. Failure to reject
a length is not a realization theorem.

Actual execution, summed over the eleven patterns:
- 3,752 additional individual pair-length candidates excluded
  while raising the lower bounds (counts include repeated pairs in
  distinct conditional patterns, not 3,752 globally distinct facts).
- 1,351 raised pair-pattern bounds.
- 136 exclusions after the first propagation round.
- Example: for pattern 01100 (only clusters C1,C2 active),
  D(8,44) increases from 20 to 59. Thus d(8,44)>=59 or the two
  ports are disconnected.

This closure is valid at unrestricted exterior maximum degree under
the leaf hypotheses. It uses exact compatible path lengths rather
than an assumed disjointness of independently chosen routes.

## 3. General thin-layer obstructions in primitive cubic graphs

Partition the ports into active clusters and all remaining singleton
ports. For a part C of size c in {1,2,3}, let B_r(C) be the set of
exterior vertices reachable from C in at most r edges, with all
vertices after the start outside F.

Assume no edge of B_r(C) to a port outside C exists. This condition
holds whenever every cross-part port distance exceeds r+1. It then
holds also for all smaller radii. For each radius j=4,...,r, let
t_j count edges from B_j(C) to the rest of the exterior. The c
edges from B_j(C) into F are its only incidences to F. Both sides
of its cut in G contain at least two vertices. Primitive cubicity
gives t_j+c >= 4. This follows from 3-edge-connectivity and the
absence of nontrivial 3-edge cuts. Primitive cubicity also excludes
triangles, since a triangle is a nontrivial three-edge cut here.

Let m_j=|B_j(C)-B_(j-1)(C)| for j>=5. All neighbors in the
exterior are in the same layer or adjacent layers, by BFS.
All degree-three incidences of the new layer are accounted for:
    3m_j=t_(j-1)+t_j+2e_j,
where e_j is the number of edges within this layer. In particular,
m_j >= ceil(2(4-c)/3). Thus m_j>=2 for c=1,2 and m_j>=1 for c=3.

The new observation is that consecutive minimum-width layers are
limited by exact cycle exclusions:

* c=1: no three consecutive layers of size two. Each size-two
  layer forces both adjacent cuts to have size three by the
  displayed equality. Between two layers of size two with three
  crossing edges, one vertex on either side has both neighbors on
  the other side. In a run of three such layers the middle two
  vertices therefore have a common predecessor and a common
  successor, forming an actual C4. Contradiction.
* c=2: no four consecutive layers of size two. The three internal
  cuts of this run have sizes two or three: four edges between
  two pairs would form a C4. For each of the two middle layers the
  adjacent cut sizes have even sum, so all three internal cuts
  have the same size. If three, the preceding common-neighbor
  argument gives C4. If two, both middle layers have an internal
  edge. The two edges between them either share an endpoint,
  making a triangle, or are disjoint, making C4 with the internal
  edges. Both impossible.
* c=3: no three consecutive layers of size one. The middle
  singleton can have only its predecessor and successor as
  neighbors and has no F edge. This contradicts degree three.

These written deductions apply at every radius, not just up to
16, whenever the cut assumptions continue to hold. Every complete
group of 3, 4, or 3 layers, respectively, therefore contributes
at least one extra vertex above the respective minimum-width sum.

Use the previously established packet 069 initial bounds:
- A singleton or a member of a triple cluster has no other
  terminal within exterior distance eight. Its individual
  radius-four exterior ball has at least 11 vertices.
- A singleton has at least 14 vertices in its radius-five ball
  under the primitive hypothesis. For radius-four size 11 the
  local certificate gives t_4>=4; t_5>=3 forces m_5>=3.
  For radius-four size >=12 use m_5>=2.
- A short pair cluster has |B_4|>=8 (the length 2,3,4 case
  arguments in packet 069).
- The three radius-four balls in a triple cluster are disjoint,
  since every port distance inside it is >=9. Hence |B_4|>=33.

Combining these with the new layer obstructions gives lower bounds
f_c(r) on |B_r(C)|:
    f_1(4)=11,
    f_1(r)=14+2(r-5)+floor((r-5)/3) for r>=5,
    f_2(r)=8+2(r-4)+floor((r-4)/4) for r>=4,
    f_3(r)=33+(r-4)+floor((r-4)/3) for r>=4.

## 4. Unequal-radius packing and order theorem

For different parts C,E put
    D(C,E)=min {D(a,b): a in C, b in E}.
Choose integer radii r_C>=4 satisfying
    r_C+r_E < D(C,E)
for all distinct parts. This implies r_C+1 < D(C,E) since
r_E>=4. Hence the needed absence of other port incidences holds
out to each selected radius, and the balls of distinct parts
are disjoint: intersection would produce an exterior walk between
their ports of length at most the sum of radii. Its simple path
would contradict the proven lower bound. All balls are outside F.

It follows that |V(G)| >= 46+sum_C f_|C|(r_C).
Integer optimization was used only to discover suitable radius
assignments; optimality is not needed or asserted. The standalone
certificate stores and checks one explicit assignment for each
of the eleven activity patterns, using the independently recomputed
D matrix, and evaluates the displayed lower bound with integer
arithmetic. All assumptions of the packing theorem are checked
by these inequalities, not by trusting an optimizer.

Pattern    Certified order lower bound
00000      543
00001      537
00010      536
00011      564
00100      528
01000      521
01001      517
01010      516
01011      544
01100      507
10000      532

The least lower bound is 507. A finite cubic graph has even order,
since 3|V|=2|E|, so |V(G)|>=508. QED conditional on the stated
packet 069 base bounds and primitive cubic hypotheses.

## Replay and limitations

    python3 -I research/independent081/verify_metric_packing.py

Actual local run passed, with 30 expanded short-route tests, 14
exclusions, 3,752 additional conditional candidate exclusions and
all eleven radius assignments checked. Standard library only.
Git blob: b658ee90e671499fbcd8c58166e521d7c5a6801f
SHA256: 66c664435dd41fbba1a867f57ecf845bb887361e15251e2bb8691ff280483eab
The connector confirmed the committed blob matches the locally
executed file exactly.

The metric closure is a necessary-condition filter, not a complete
description of the ambient metric. The order lower bound is a
restricted result, not a universal lower bound for the conjecture.
This iteration chose variable-radius packing and simultaneous
metric implications instead of extending the rooted counts of 080.
The main open bottleneck is forcing either short compatible exterior
routes or a length-preserving reduction in an arbitrary minimum
counterexample. Long-distance exteriors and arbitrary original
degrees without the leaf hypothesis remain unresolved. No historical
priority claim or new Lean proof.

Astra workflow 49378627091 was rechecked: three jobs completed
with failure; three unexpired artifacts listed. The previously
recorded credit_balance_exhausted diagnosis has not been resolved.
No additional paid requests, Codex use, or merges.
