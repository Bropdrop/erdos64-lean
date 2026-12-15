# Geodesic packing and forbidden-path gaps in arbitrary-size cores

15 December 2026. Written analytic results, independently reviewed by the
adversarial-review agent. They apply at every graph order under their stated
hypotheses. They are not Lean-formalized or external peer review, and do not
solve the unrestricted Erdős–Gyárfás conjecture.

## 1. Statements

Let B be a finite connected simple graph of maximum degree at most three,
with no cycles of lengths 3,4,8. Let p and q be distinct vertices of degree
at most two in B. Define

    N=|V(B)|,      D=sum_v(3-deg_B(v)),      d=dist_B(p,q).

Then:

1. **General geodesic bound:**

       3N+4D >= 7d+15.

2. **Three-gap bound.** If B has no simple p–q paths of lengths
   d+1,d+2,d+3, then

       N+2D >= 3d+7.

3. **Five-gap bound.** If B has no simple p–q paths of lengths
   d+1,d+2,d+3,d+4,d+5, then

       2N+5D >= 7d+17.

The statements do not assume B has a cycle, a particular kernel, a small
cut, or a specified order. Every constant is attained by taking B itself
to be a path from p to q: N=d+1 and D=d+3. This establishes sharpness of
the additive constants for these formulations; it does not assert optimal
asymptotic coefficients when D is fixed.

For an intermediate block with D=6, the bounds become

    3N >= 7d-9,
     N >= 3d-5        under a three-length gap,
    2N >= 7d-13      under a five-length gap.

Its even order may strengthen the integer rounding. For a whole expanded
terminal tail, D=5 and the order is odd. The gap hypotheses concern the
entire simple-path spectrum, not just shortest distances or kernel paths.

## 2. Geodesic contacts form a matching

Fix a shortest p–q path P, and number its vertices P_0,...,P_d in order.
Every subpath is geodesic, so P is isometric. It is induced. Put

    t=d+1,       X=N_B(P) minus V(P).

Every vertex of P has at most one neighbor in X: internal path vertices
already use two incident edges, while its endpoints have degree at most two
in B. Every vertex of X has exactly one neighbor in P. Indeed two contacts
at path distance one give C3, distance two gives C4, and greater distance
is shortened by the two-edge route through that outside vertex.

Thus the edges from P to X form a matching. Write f(x) for the integer
index of x's unique neighbor on P. This map is injective on X.
For any vertex set R, write D_R=sum_{v in R}(3-deg_B(v)). Counting the
edges leaving the induced path gives

    x:=|X| = t+2-D_P.

If an outside path from contact P_i to contact P_j has length ell and
interior disjoint from P, replacing the corresponding P segment gives
a simple p–q path of length d+ell-|i-j|. This is the detour operation used
below. Isometry also always gives |i-j|<=ell.

## 3. Components of B[X] have at most three vertices

An edge xy in B[X] gives an outside P-connector of length three. Hence
|f(x)-f(y)|<=3. Difference one would give C4, and difference zero is
impossible by injectivity, so every such edge has contact difference two
or three.

Suppose four distinct X vertices form a path x_0x_1x_2x_3. Translate and
reflect their contact indices so f(x_0)=0 and f(x_1) is either two or three.
All indices below are relative indices along P; only actually existing
positions are used.

If f(x_1)=2, the possible next contacts are 0,4,-1,5. Zero repeats a
contact; five violates isometry via the four-edge connector from P_0;
four makes C8 with that connector. Thus f(x_2)=-1. Its next contact can
only be 1: the alternatives -4,-3 violate isometry relative to P_2, and
2 repeats a contact. The contact sequence is (0,2,-1,1), giving C8:

    P_-1, P_0, x_0, x_1, P_2, P_1, x_3, x_2, P_-1.

If f(x_1)=3, the next contact can only be 1: zero repeats and five or
six violates isometry relative to P_0. The fourth contact can only be
4: -2 violates isometry relative to P_3, -1 makes C8 via the four-edge
connector from P_3, and 3 repeats. The contact sequence (0,3,1,4) gives
the mixed C8

    P_4, P_3, x_1, x_0, P_0, P_1, x_2, x_3, P_4.

Both possibilities are impossible. Since B[X] has maximum degree two and
contains neither a four-vertex path nor a triangle, its components are
P1, P2, or P3. Every P3 component, up to translation, reflection, and
reversal, has contact order

    f(x_0)=0,      f(x_1)=3,      f(x_2)=1.

The four-contact calculation is exhaustive; it is a finite local argument,
not a search through graphs of bounded total order.

## 4. An endpoint of an X-triple limits the next layer's capacity

In this section put Y=V(B) minus (V(P) union X), so Y includes all farther
vertices. Suppose y in Y is adjacent to an endpoint of an X-component of
order three. We prove

    deg_X(y) <= 2.

Normalize that component's contacts to (0,3,1), as above. The middle X
vertex already has degree three. The other endpoint cannot also meet y,
because that would make C4. Thus any further X neighbor of y has a new
contact index b outside {0,1,3}.

Two X neighbors of y give a length-four P-connector. Their contact
difference is at most four, and difference four makes C8. Thus their
contact indices differ by at most three.

**Endpoint at contact zero.** Initially an additional contact can only be
-3,-2,-1,2. Contact -3 gives a five-edge path

    P_-3, u, y, x_0, x_1, P_3

between positions at distance six, violating isometry. Contact -1 gives
the eight-cycle

    P_-1, P_0, P_1, x_2, x_1, x_0, y, u, P_-1.

The remaining possible additional contacts are -2 and 2. They cannot both
occur, because their common route through y is a four-edge connector and
their contact distance is four, producing C8.

**Endpoint at contact one.** An additional contact can only be -2,-1,2,4.
Contact -2 gives the eight-cycle

    P_-2, P_-1, P_0, x_0, x_1, x_2, y, u, P_-2.

Contact 2 gives

    P_0, P_1, P_2, u, y, x_2, x_1, x_0, P_0.

Only -1 and 4 remain. Both cannot occur: their four-edge connector through
y would shorten path distance five. This proves the capacity claim.

An independent enumeration of all seven possible normalized stars also
checks these alternatives and records their C8 or shortening witnesses.

## 5. Counting proves the general geodesic bound

Let c be the number of components of B[X], let a be the number of its
three-vertex components, and let r be the number of isolated X vertices.
Since B[X] is a union of paths,

    e(X,Y)=2c-D_X.

Let h count edges from endpoints of its three-vertex components to Y.
Each such endpoint needs one edge to Y unless it has a degree deficit,
so h>=2a-D_X. Every y incident with one of those h edges has deg_X(y)<=2.
It is incident with at most two such edges. Consequently

    3|Y|-e(X,Y) >= h/2,

and therefore

    3|Y| >= 2c+a-(3/2)D_X = x+r-(3/2)D_X.

The identity 2c+a=x+r follows by counting components of sizes one, two,
and three. As N=t+x+|Y| and x=t+2-D_P, this gives

    6N >= 14t+16-8D_P-3D_X+2r.

Adding 8D=8(D_P+D_X+D_Y) yields the stronger statement

    6N+8D >= 14d+30+5D_X+8D_Y+2r.

Dropping the nonnegative extra terms and dividing by two proves

    3N+4D >= 7d+15.

As a simpler intermediate check, merely using component order at most
three gives 9N+11D>=20d+42. The capacity argument above improves its
asymptotic coefficient from 20/9 to 7/3 at fixed D.

## 6. Three missing successor lengths force a sparser neighborhood

Assume no simple p–q path has length d+1,d+2,d+3.

An X edge with contact difference two supplies a detour of length three,
giving a p–q path of length d+1. Hence every X edge has contact difference
three. No X vertex can have two X neighbors: their distinct contacts would
lie three steps on opposite sides of its own, and their four-edge connector
would shorten a path distance of six. Thus B[X] is a matching with isolated
vertices, and c>=x/2.

A vertex of Y adjacent to two X vertices gives a length-four P-connector.
Contact difference greater than four contradicts isometry; difference four
gives C8; and differences one, two, three give simple p–q paths of lengths
d+3,d+2,d+1. All are forbidden. Therefore every Y vertex meets at most one
X vertex, and

    |Y| >= e(X,Y)=2c-D_X >= x-D_X.

It follows that

    N >= t+2x-D_X = 3t+4-2D_P-D_X.

Adding 2D gives the sharpened form

    N+2D >= 3d+7+D_X+2D_Y,

which proves the three-gap theorem.

## 7. Five missing successor lengths control one more layer

Now assume all lengths d+1,...,d+5 are absent. Retain X and redefine Y to
be precisely the vertices outside P union X having a neighbor in X. Put
Z=V(B) minus (V(P) union X union Y).

The preceding argument shows that B[X] is a matching with isolated vertices
and that every vertex of Y has exactly one neighbor in X. Its contact
index is the contact of that X parent. In particular

    |Y|=e(X,Y)=2c-D_X >= x-D_X.

An edge between two Y vertices cannot join vertices with the same X parent,
because that gives a triangle. With distinct parents it gives a simple
P-connector of length five. Isometry and the forbidden increments one
through four force its contact difference to be exactly five.

No Y vertex can have two neighbors in Y. Their contacts would either lie
five steps on opposite sides of its contact, producing a six-edge shortcut
across path distance ten, or coincide, in which case their common X parent
and the three Y vertices form C4. Thus B[Y] has maximum degree one, and

    e(Y,Z) = 2|Y|-D_Y-2e(Y) >= |Y|-D_Y.

If a vertex z in Z has two Y neighbors sharing an X parent, it gives C4.
Otherwise the two Y neighbors give a simple P-connector of length six.
The five-gap condition forces their contact difference to be exactly six.
Three distinct integer indices cannot be pairwise at distance six. Thus
every Z vertex has at most two Y neighbors, and

    2|Z| >= e(Y,Z) >= |Y|-D_Y.

Combining these estimates gives

    2N >= 2t+2x+3|Y|-D_Y
        >= 2t+5x-3D_X-D_Y
         = 7t+10-5D_P-3D_X-D_Y.

Adding 5D yields

    2N+5D >= 7d+17+2D_X+4D_Y+5D_Z,

proving the five-gap theorem. No assumption about the size or connectivity
of B[Z] is made.

## 8. Consequences at every dyadic scale

### Strong B12-10 pairs

The exact twelve-block spectrum supplies shifted contributions
S={5,6,7,8,10,11,12}. For q=2^k, all positive lengths in q-S are forbidden
in its corresponding neighboring terminal pair.

If the actual shortest distance is d=q-13, its next three lengths lie in
[q-12,q-10] and are forbidden. If d=q-9, its next three lengths lie in
[q-8,q-6] and are also forbidden. The three-gap theorem therefore gives
these necessary intermediate-block orders:

    d=q-13  =>  N>=3q-44,
    d=q-9   =>  N>=3q-32.

The first condition is relevant for q>=32; the second already applies at
q=16, although earlier homogeneous-profile bounds are stronger there.
The distance d must also pass every other forbidden-length test. Examples:

| q | Actual shortest distance d | Necessary intermediate order |
|---:|---:|---:|
| 32 | 19 | 52 |
| 32 | 23 | 64 |
| 64 | 51 | 148 |
| 64 | 55 | 160 |

These statements exclude whole families at arbitrarily large scales.
They are not a contradiction: graphs of the larger required orders are
not ruled out by the inequalities alone.

### Twelve-block profiles with a consecutive old spectrum

Some independently certified pair profiles have complete old contribution
set {5,6,7,8,9,10,11,12,13}; for example the relevant pairs of profile T005.
The neighboring pair must avoid all of [q-13,q-5]. If its actual shortest
distance is d=q-14, the next nine lengths are missing. In particular the
five-gap theorem applies. With D=6 and even N it gives

    N >= (7/2)q-54       for q>=32.

Thus d=18 at q=32 requires N>=58, and d=50 at q=64 requires N>=170.
For a D=5 tail with odd order the corresponding bound is (7/2)q-53.

### What happens at the previous homogeneous lower bounds

At N=26,D=6, or at N=27,D=5, the general geodesic theorem makes every
terminal distance at most twelve. Combining H={7} union [12,infinity)
with the previously proved distance-sum bound s<=27 leaves only actual
distance triples (7,7,7) and (7,7,12), up to relabeling. The formerly
possible (7,7,13) is excluded. This does not exclude either remaining
triple or raise the full 26/27 order bounds by itself.

## 9. Diameter corollary for cubic graphs

Every connected simple cubic graph G with no C3,C4,C8 satisfies

    7 diam(G) <= 3|V(G)|+1.

Choose a diametral shortest path P. Delete one edge outside P at each
endpoint, and retain the connected component H containing P. At most two
edges were deleted, so H has total cubic deficit at most four; deficits
in discarded components are nonnegative. Its endpoints have degree at
most two. The path survives and remains shortest, since deleting edges
cannot create a shorter route. The geodesic theorem gives

    7 diam(G)+15 <= 3|V(H)|+4D_H <= 3|V(G)|+16.

This proves the corollary. It is not an order bound for G and does not
exclude high-girth graphs of large order and relatively small diameter.

## 10. Reproduction, review, and remaining limitation

`geodesic_packing.py` verifies the local contact classifications and explicit
cycle/shortcut witnesses, the three sharp path controls, and the inequalities
on the independently classified twelve-vertex representatives. Its receipt
is `geodesic_packing.json`. These finite tests support the written proof;
the proof itself establishes arbitrary order. The separate adversarial
review and its independently authored contact enumeration are recorded in
the sibling review files.

The new results provide stronger pairwise arithmetic filters and genuine
all-scale exclusions for sparse terminal spectra. They do not prove that
every larger block must have a forbidden path. Fixed-size terminal profiles
can be escaped by sufficiently separated ports in high-girth cores; the
adversarial review gives an explicit construction theorem for every fixed
cap. A global contradiction still needs control across unbounded cycle
length scales or a separate upper bound on the surviving cores.
