# The homogeneous terminal spectrum forces N+D at least 36

15 December 2026. Written analytic proof, independently reviewed in this
iteration. This result is not Lean-formalized and does not settle the
unrestricted Erdős–Gyárfás conjecture.

## 1. Statement and consequences

Let B be a finite connected simple subcubic graph with no C3, C4, or C8.
Let A, B0, C0 be three distinct vertices of degree at most two. Write

    N = |V(B)|,     D = sum_v (3-deg_B(v)),
    H = {7} union {12,13,14,...}.

Suppose **every simple path between every two of the three terminals** has
length in H. If D <= 7, then

    N + D >= 36.                                              (1)

In particular:

| Application | New necessary order |
|---|---:|
| Intermediate block with D=6 | N >= 30 |
| Entire expanded terminal tail with D=5 | N >= 31 |

The proof does not require the full local cut inequality, matching input/output
flags, a prescribed number of leaves, bipartiteness, or exclusion of C16 inside
B. It applies to a larger class than the primitive block model. The assumption
on the **entire** simple-path spectrum cannot be replaced just by distance at
least seven.

The certified homogeneous B12-10 port spectrum is
`{3,4,5,6,8,9,10}`. Adding the two crossing edges and forbidding the resulting
C8 and C16 gives exactly the necessary relaxation H above. Thus (1) improves
the previously proved intermediate/tail bounds 26/27 to 30/31. The two
complementary homogeneous interfaces of B12-10 give the conditional shore
bound

    |S| >= 31 + 12 + 31 = 74.

The homogeneous two-block bypass is already excluded by the explicit C8 in
the parent proof. No assertion is made that every counterexample contains
B12-10 or a homogeneous interface. The earlier same-part bipartite bounds
36/37 remain stronger in their narrower setting.

## 2. Reduce to two minimum Steiner-tree shapes

Let tau be the minimum number of edges of a connected subgraph containing the
three terminals. The inherited three-terminal theorem gives

    N+D >= 2 tau + 4.

Its full proof is in `../../steiner_metric/STEINER_METRIC.md`. A minimum
connecting subgraph T is a tree, and every leaf is a terminal. It is therefore
a subdivided tripod, or a path with the third terminal internal. The sum of
its three terminal-pair path lengths is 2tau.

Assume for a contradiction that N+D < 36. The number N+D=4N-2|E(B)| is even,
so N+D <= 34 and hence tau <= 15. Every terminal-pair path in T belongs to H.
Three lengths all equal to seven have odd sum, while two lengths at least
twelve already give total at least 31 and hence even sum at least 32.
Thus exactly two tree-path lengths are seven. The triangle inequality for
tree paths bounds the third by fourteen, and their even sum makes it twelve
or fourteen. In particular tau=15 is impossible. Up to labels, T has one of
the following shapes:

    tau=13: arms (1,6,6), with A on the short arm;
    tau=14: arms (0,7,7), with A the middle terminal of a path.

The bounds and this reduction use tree-path lengths, not an unjustified
identification with actual graph distances. In either shape, the two length
seven terminal paths are geodesic because H forbids all shorter lengths.

## 3. T is induced and all its outside contacts are distinct

We record the short local justification used below. A chord within one arm of
T would shorten the connecting tree. A chord between two arms can replace
either center-to-contact segment, so minimality forces both contact depths to
be one; that chord would form C3. Thus T is induced.

Every vertex of T has at most one outside neighbor: internal arm vertices
already have two tree edges; terminal leaves have degree at most two in B;
and the center is saturated, either by three tree edges or by two edges at
the internal terminal A.

Suppose an outside vertex x contacts two T vertices. If both lie on the same
arm, their separation one or two makes C3/C4, while greater separation lets
the two-edge connector through x shorten T. Contacts on different arms must
each have depth at most two: replacing either center-to-contact segment by
the two-edge connector would otherwise shorten T. The center itself cannot
be a contact, by its degree bound.

For arms (1,6,6), if one contact is A and the other has long-arm depth one,
there is C4; depth two gives an A-to-long-terminal path of length six, outside
H. If both contacts lie on the long arms at depths i,j in {1,2}, the route
from A down one arm, across x, and out the other gives a terminal path of
length

    1+j+2+(6-i) = 9+j-i in {8,9,10},

again outside H. For arms (0,7,7), the corresponding path from the middle
terminal A has length

    j+2+(7-i) = 9+j-i in {8,9,10}.

All these paths are simple: the two arm segments are disjoint except at the
center, and the replacement interior is outside T. Hence no repeated outside
contact exists in either shape.

Put X=N(T) minus V(T), and Y=V(B) minus (V(T) union X). The T-X edges form a
matching. Write t=|V(T)|, x=|X|, y=|Y|, and D_T,D_X,D_Y for deficit sums on
these sets. Since T is induced,

    x = t+2-D_T.                                              (2)

Each X vertex has exactly one neighbor in T and at most two neighbors in X.

## 4. The (1,6,6) shape: X itself is a matching

Write b_i,c_i for the vertices at depth i=1,...,6 on the two long arms, and
write x_v for the unique outside neighbor of a T contact v, when it exists.

An X-X edge gives a length-three connector between its two T contacts.

### 4.1. Contacts on the same long arm

For depths i<j on one long arm, replacing the segment between the contacts
in the length-seven A-to-long-terminal path gives length

    7+3-(j-i) = 10-(j-i).

Here 1 <= j-i <= 5. The only value in H is seven, so j-i=3. The only possible
edges on either arm are therefore the disjoint depth pairs

    (1,4), (2,5), (3,6).                                     (3)

### 4.2. Contacts on different long arms

For contacts b_i,c_j, the two paths from A to the long terminals obtained
using this connector have lengths

    10+i-j,       10+j-i.

Both belong to H only if |i-j|=3, giving lengths seven and thirteen. But
the connector also supplies a path between the two long terminals of length

    (6-i)+3+(6-j) = 15-i-j.

With |i-j|=3 and i,j in {1,...,6}, this length is ten, eight, or six. None
belongs to H. Thus no X-X edge has contacts on different long arms.

### 4.3. A contact at the short terminal

If x_A is joined to a contact at b_i, the direct A-to-B0 route has length
`3+(6-i)=9-i`. Membership in H forces i=2. But the same connector gives an
A-to-C0 path of length `3+i+6=11`, forbidden by H. The C-arm argument is
identical. Therefore x_A, when it exists, is isolated in B[X].

It follows that every edge of B[X] is one of the disjoint pairs (3). Hence
B[X] is a matching with isolated vertices. Let r be its number of isolated
vertices.

### 4.4. Every farther vertex has at most two X neighbors

Two X neighbors of a vertex y in Y supply a length-four connector between
their distinct T contacts. If those contacts lie at depths i<j on one long
arm, the resulting A-to-end path has length `11-(j-i)`. Membership in H
forces j-i=4.

If they lie on different long arms, the corresponding two paths from A have
lengths `11+i-j` and `11+j-i`. Their sum is 22, so both can belong to H only
when one is seven and the other fifteen, forcing |i-j|=4. But the resulting
path between the long terminals has length `16-i-j`, which is ten or eight
for the only depth pairs (1,5) and (2,6). Thus a vertex y cannot meet long-arm
contacts on both arms.

If one contact is A, every other contact on a long arm must have depth three:
the A-to-end route has length `4+6-i=10-i`, whose only value in H is seven.
Two such other contacts would have to be b_3 and c_3, but their length-four
connector gives a long-terminal path of length ten, forbidden as above.

Therefore y cannot have three X neighbors. Without a contact at A, all would
have to lie on one arm and be pairwise four depths apart, impossible for
three distinct integers. With a contact at A, the preceding argument also
allows at most one other contact. Every connector used here is simple: its
two distinct X vertices have distinct T contacts and its middle vertex is
outside T and X.

### 4.5. Count the two outside layers

Exact degree counting and the new capacity bound give

    e(X,Y) = x+r-D_X,       2y >= e(X,Y).

With t=14 and (2), this yields

    2N+3D >= 76 + 2D_X + 3D_Y + r.                           (4)

Indeed `2N=2t+2x+2y >= 2t+3x+r-D_X`, and substitute
`x=t+2-D_T` and `D=D_T+D_X+D_Y`.

Under the assumed N+D <= 34 and D <= 7, however,

    2N+3D = 2(N+D)+D <= 68+7 = 75,

contradicting (4). This excludes the first tree shape.

### 4.6. A stronger bound for this particular tree shape

The last surviving two-contact possibilities in Section 4.4 are also
impossible. A same-arm contact difference four gives a length-four T segment
and a length-four outside connector, hence C8. A contact at A together with
long-arm depth three has the same total length eight. Cross-arm contacts were
already excluded. Thus every Y vertex actually has at most one X neighbor.
The stronger count is

    y >= x+r-D_X,
    N+2D >= 46+D_X+2D_Y+r.

Consequently a minimum tree of shape (1,6,6) requires N>=34 when D=6, and
odd N>=37 when D=5. These numbers do not replace the general bounds 30/31:
once N+D reaches 36, a different minimum-tree shape with tau=16 can occur in
the arithmetic reduction. No exclusion of that next shape is claimed here.

## 5. The (0,7,7) shape: all contact components have order at most three

Here t=15. Write b_i,c_i, i=1,...,7, for the two arms. An edge within X whose
contacts are on one arm at depths i<j gives an A-to-end path of length
`10-(j-i)`; the only permissible value is seven, hence j-i=3. If the two
contacts lie on different arms, the corresponding two paths from A have
lengths `10+i-j` and `10+j-i`; membership in H again forces |i-j|=3.

For a cross-arm edge with |i-j|=3, the path between the two long terminals
has length `17-i-j`. Its possible values are twelve, ten, eight, and six.
Only twelve belongs to H, so the two depths must be one and four. But their
length-three outside connector and their length-five T path form C8.
Consequently no cross-arm X-X edge is possible.

The permitted edges on each arm are therefore exactly the possible subgraph
of the path on depths (1,4,7) and the two isolated pairs (2,5) and (3,6).
Thus every component of B[X] is a path on at most three vertices. If c is
the number of these components, then

    c >= x/3,       e(X,Y)=2c-D_X,
    3y-D_Y >= e(X,Y) >= 2x/3-D_X.

Using x=17-D_T and t=15 gives

    9N+11D >= 322 + 8D_X + 14D_Y.                            (5)

For the assumed N+D <=34 and D<=7, however,

    9N+11D = 9(N+D)+2D <= 306+14 = 320,

contradicting (5). This excludes the second tree shape.

Both possible tree shapes are excluded. Hence N+D >=36, proving (1).

The same proof also gives the weaker extension `N+D>=34` whenever D<=11:
if N+D<=32, the left side of (4) is at most 64+11=75 and that of (5) is
at most 288+22=310. The main block applications use D=5 or D=6.

## 6. Verification scope

`check_homogeneous_gap.py` independently constructs the two labeled trees,
enumerates all potential repeated contacts and all single X-X edges, and
checks them using actual simple terminal paths, actual C3/C4/C8 cycles, and
the exact minimum Steiner value. It also checks the possible tree-path length
triples and the integer deficit counts used in the contradiction.

The finite local checks do not enumerate all large blocks. Their role is to
verify the complete local cases in the written arbitrary-order argument.
The root and independent-review agent inspected the mathematical proof;
this is internal review, not external peer review or Lean verification.

The proof excludes all blocks of the specified orders and spectra. It does
not assert existence at the new bounds, or eliminate every block of larger
order. The global reduction and unrestricted conjecture remain unresolved.
