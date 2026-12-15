# Third-terminal excess strengthens all three geodesic bounds

15 December 2026. Written analytic result. The root agent independently
reviewed the argument and deficit accounting below. It is not a Lean
formalization or external peer review.

## 1. Statement

Let B be a finite connected simple subcubic graph with no C3, C4, or C8.
Let p, q, and w be three distinct vertices, each of degree at most two.
Write

    N = |V(B)|,             D = sum_v (3-deg_B(v)),
    d = dist_B(p,q),        u = dist_B(p,w),
    v = dist_B(q,w),        e = u+v-d.

The triangle inequality gives e>=0. All distances and path lengths count
edges. Then:

1. The general geodesic bound improves to

       3N+4D >= 7d+15+c(e),

   where c(0)=0, c(1)=3, and c(e)=4 for e>=2.

2. If e>0 and there is no simple p-q path of length d+1, d+2, or d+3,
   then

       N+2D >= 3d+9.

3. If e>0 and there is no simple p-q path of any length d+1 through d+5,
   then

       2N+5D >= 7d+22.

These are three-terminal statements. The excess e is computed from the
three actual graph distances. It cannot be replaced by an arbitrary
Steiner-tree path sum, or applied to one pair without identifying the
third terminal and its degree restriction.

The strictness condition e>0 is necessary for these strengthened
constants. A graph consisting of a single p-q path, with w internal,
has e=0 and attains equality in each corresponding older two-terminal
bound. It would violate the displayed strict-excess improvements.

## 2. The retained accounting from the previous proof

Fix a shortest p-q path P=P_0,...,P_d and put t=d+1. Let X be its outside
neighbor set. Every vertex of X has exactly one P neighbor, and distinct
X vertices have distinct P contacts. Every P vertex has at most one
outside neighbor. Thus these attachments are a matching. Let f(x) be
the contact index of x in X.

Write D_R for the degree-deficit sum on a vertex set R. Then

    x = |X| = t+2-D_P.

The previous local proof shows that every component of B[X] is a path on
at most three vertices. Every X-X edge has contact difference two or
three. With Y=V(B)\(V(P) union X), let r be the number of isolated X
vertices, and D_Y the deficit on the remaining vertices. The strengthened
accounting in Section 5 of
`../../global_gap_20261215/LARGE_CORES.md` is

    6N+8D >= 14d+30+5D_X+8D_Y+2r.                 (1)

The present argument uses the positive terms that were dropped in the
earlier general statement. No change to that proof is required.

## 3. Position of the third terminal

If e>0, w cannot lie on P: every vertex of a geodesic has its two endpoint
distances summing exactly to d. Therefore w contributes at least one
unit of deficit either to X or to Y.

If w belongs to X with contact i, the routes through its contact give

    u <= i+1,               v <= d-i+1.           (2)

In particular e<=2. Hence e>=3 forces w in Y.

If e=2 and w is in X, equality holds in both parts of (2):

    u=i+1,                  v=d-i+1.

Suppose w had an X neighbor with contact j. The preceding contact lemma
gives |i-j| in {2,3}. If j<i, the path from w through that neighbor and
then along P to p has length j+2<=i, strictly less than u=i+1. If j>i,
the corresponding path to q has length d-j+2<=d-i, strictly less than
v=d-i+1. Both are impossible. Thus w is an isolated vertex of B[X].

## 4. Proof of the general excess correction

For e=0, discard the extra terms in (1) to recover the old bound.

For e=1, w lies outside P. If w is in X, D_X>=1; if w is in Y, D_Y>=1.
Consequently the additional part of (1) is at least five. Both
6N+8D and 14d+30 are even integers, so it is at least six after rounding.
Dividing by two gives

    3N+4D >= 7d+18.

For e>=3, w is in Y, so the extra part is at least eight. For e=2,
either w is in Y and the same conclusion applies, or w is in X and is
isolated by Section 3. In the latter case D_X>=1 and r>=1, giving an
extra part at least seven; even-integer rounding again raises it to
eight. Thus for every e>=2,

    3N+4D >= 7d+19.

This proves the stated correction c(e).

## 5. The three-length gap retains an isolated-vertex term

Assume lengths d+1,d+2,d+3 are absent. The previous proof gives:

- B[X] is a matching together with isolated vertices;
- every X-X edge has contact difference exactly three;
- every vertex of Y has at most one neighbor in X.

Let r again count isolated X vertices, and let c count X components.
Since 2c=x+r,

    e(X,Y)=x+r-D_X,
    |Y| >= x+r-D_X.

Using x=t+2-D_P gives

    N >= t+2x+r-D_X = 3t+4-2D_P-D_X+r,

and therefore

    N+2D >= 3d+7+D_X+2D_Y+r.                    (3)

Now assume e>0. If w is in Y, D_Y>=1 and the extra part of (3) is at
least two. If w is in X and has an X neighbor with contact j, then
|i-j|=3. For j=i+3 the two available routes give

    u <= i+1,         v <= d-j+2 = d-i-1,

so u+v<=d, contrary to e>0. The other direction is symmetric. Thus w
is isolated in X, and D_X+r>=2. In both cases (3) yields

    N+2D >= 3d+9.

## 6. The five-length gap retains two isolated-vertex terms

Assume lengths d+1 through d+5 are absent. Now let Y consist precisely
of vertices outside P and X having a neighbor in X, and put
Z=V(B)\(V(P) union X union Y).

The earlier five-gap proof gives:

- B[X] is a matching together with isolated vertices;
- every Y vertex has exactly one X parent;
- B[Y] has maximum degree one;
- every Y-Y edge joins parent contacts on P at distance exactly five;
- every Z vertex has at most two Y neighbors.

Let r be the number of isolated X vertices and s the number of isolated
Y vertices. Then, exactly,

    y=|Y|=x+r-D_X,
    e(Y,Z)=y+s-D_Y,
    2|Z| >= y+s-D_Y.

Consequently

    2N >= 2t+2x+3y+s-D_Y
        = 2t+5x+3r-3D_X+s-D_Y.

Adding 5D and substituting x=t+2-D_P gives

    2N+5D >= 7d+17+2D_X+4D_Y+5D_Z+3r+s.        (4)

For e>0, the third terminal w lies outside P. If w is in X, the proof
in Section 5 makes it isolated, so 2D_X+3r>=5. If w is in Z, then
5D_Z>=5.

Finally suppose w is in Y. Let i be its X parent's contact index. The
routes through that parent give endpoint-distance upper bounds i+2 and
d-i+2. If w had a Y neighbor whose parent contact is j=i+5, the route
through that neighbor gives v<=d-j+3=d-i-2, while u<=i+2. Again u+v<=d,
a contradiction. The direction j=i-5 is symmetric. Thus w is isolated
in Y, and 4D_Y+s>=5.

In every case the extra part of (4) is at least five. This proves

    2N+5D >= 7d+22.

All routes used here are simple: their internal vertices occupy distinct
outside layers, and each of their final P segments meets no outside
vertex. Shared-parent exceptions to the earlier layer claims are already
excluded by C3 or C4 in the previous proof.

## 7. Immediate near-minimum consequence

For actual terminal distances (7,7,12), choose the pair at distance d=12.
Its third-terminal excess is e=7+7-12=2, so

    3N+4D >= 103.

At D=6, N is even and this forces N>=28. At D=5, N is odd and it forces
N>=29. Thus this distance triple is excluded at the formerly surviving
orders 26 and 27 without a local-cut hypothesis or an enumeration.

The parallel minimal-neighbor argument subsequently excludes the remaining
(7,7,7) case as well using the full H path-spectrum hypothesis. That is
a separate, stronger homogeneous-interface conclusion; the present
three-terminal inequalities apply much more broadly.

## 8. Review and finite support

The root agent independently accepted all three refinements, including the
singleton terms, contact-distance contradictions, and integer rounding.
The accompanying `excess_checks.py` supports the proof on the ten certified
twelve-vertex representatives and explicit tree/cycle controls. It records
which hypotheses actually occur. It also records the path controls showing
why strict excess cannot be omitted. These tests supplement the arbitrary-
order proof; they are not its source of completeness.
