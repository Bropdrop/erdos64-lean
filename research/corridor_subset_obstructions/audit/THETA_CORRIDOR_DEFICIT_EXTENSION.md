# Integer and degree-deficit refinements of the corridor bound

15 December 2026. Written algebraic corollaries of the audited PR44
corridor theorem. The algebra received a separate internal check. These
are not new Lean proofs, external peer review, or an unrestricted
Erdős–Gyárfás solution.

## Scope and notation

Let G be a finite simple subcubic triangle-free graph with no simple cycle
of length 2^k for k>=2. Use its actual pentagon clusters, which are disjoint
induced single pentagons or theta(2,3,3) gadgets by the inherited census.
Let

    p = number of single-pentagon clusters,
    t = number of theta clusters,
    r = number of vertices in no pentagon,
    N = 5p+7t+r,
    j = t mod 5.

Let F contain all edges lying on no pentagon. Define D_T,D_P,D_R as the
sums of 3-deg_G(v) on theta-cluster vertices, single-pentagon vertices,
and outside vertices, respectively. All deficits refer to G itself and
D=D_T+D_P+D_R. Isolated outside vertices contribute three to D_R.

Count all direct theta-theta links by q, theta-pentagon links by x, and
theta-outside links by y. Choose one adjacent-port pentagon corridor
between distinct theta neighbors from each single pentagon with at least
four theta-facing ports, exactly as in PR44. Let s be their number and h
the component count of the resulting effective theta multigraph, including
isolated theta vertices. Set h=0 if t=0.

The input from
[PR44 at 141c228](https://github.com/Bropdrop/erdos64-lean/blob/141c228e8e88a4e2d41860633adc46faa9d54417/research/disjoint_c_exceptions/README.md)
is

    q+s <= 2(t-h)+floor(t/5).

The corridor selection still works in a subcubic graph. Missing port edges
do not affect the existing pentagon or theta paths, and every pentagon
with at least four actual theta-facing ports still supplies the required
adjacent pair.

## 1. Exact remainder in the cubic bound

Retaining the remainder rather than replacing the floor gives

    5t-2(q+s) >= 3t/5+4h+2j/5.

In a cubic graph, 5t=2q+x+y, while x-2s<=3p and y<=3r. Therefore

    3p+3r >= 3t/5+4h+2j/5,
    24t <= 3N+12r-20h-2j.

Since |F|=N/2-t+r, this yields

    24|F| >= 9N+12r+20h+2j,
    |F| >= ceil((9N+12r+20h+2j)/24).

For a spanning pentagon/theta partition, r=0 and the equivalent count is

    15p >= 3t+20h+2j.

The weaker coefficient-only bound remains |F|>=ceil(3N/8).

## 2. General degree-deficit form

Theta ports satisfy the exact equation

    5t-D_T=2q+x+y.

Each outside vertex contributes at most its actual degree to y, so
y<=3r-D_R. The same six-case pentagon table used in PR44 gives x-2s<=3p.
Consequently

    3p+3r-D_R
      >= x+y-2s
       = 5t-D_T-2(q+s)
      >= 3t/5+4h+2j/5-D_T.

Substituting N=5p+7t+r and multiplying by five gives

    24t <= 3N+12r-20h-2j+5D_T-5D_R.                    (1)

The exact edge count outside pentagons is

    |F|=(3N-D)/2-5p-8t
       =N/2-t+r-D/2.

Combining it with (1) yields

    24|F| >= 9N+12r+20h+2j-17D_T-12D_P-7D_R.           (2)

Nonnegativity and integer rounding can be applied to the right-hand side:

    |F| >= max(0,ceil((9N+12r+20h+2j
                      -17D_T-12D_P-7D_R)/24)).

The inequality handles t=0, disconnected graphs, and isolated vertices.
It should be compared with the older deficit bounds on each application;
it is not claimed to dominate all of them for every deficit distribution.

## 3. Additional information from pentagon deficits

For each single-pentagon cluster P, write d(P) for its total degree
deficit, and let

    gamma = sum_P max(d(P)-2,0).

If i of its ports face theta clusters, its contribution to x-2s is

    g(i)=i for i<=3, and g(i)=i-2 for i>=4.

It has at most 5-d(P) actual exterior edges. Since

    g(i)<=min(3,5-d(P)),

summing over pentagons gives x-2s<=3p-gamma. Repeating the previous
calculation adds 5 gamma to the right-hand side of (2):

    24|F| >= 9N+12r+20h+2j+5 gamma
              -17D_T-12D_P-7D_R.                       (3)

The uncompleted theta itself has N=7,t=1,h=1,j=1,D_T=5 and F empty;
it attains equality in (2). The uncompleted pentagon has N=5,D_P=5,
gamma=3 and F empty; it attains equality in (3). These are subcubic
boundary controls, not minimum-degree-three counterexamples.

The refinements use the established cluster classification and the
all-scale corridor theorem. They make no claim that the matching constant
has improved, nor that the remaining simultaneous contraction conditions
are inconsistent.
