# A nonalternating circuit has only two repetitions

Assume the [four occupied positions](../../boundary020/four/README.md)
with simple graph of links and no simple dyadic cycle in the host.
There is **no bound** on any circuit length. Other straight circuits
may have arbitrary repetitions.

**Theorem.** If a straight circuit has repetitions but no two repeated
pentagons alternate, it splits into exactly three simple rings.
One has order $m=(4^a-1)/3$, with $a\ge2$, and two far turns. Each
of its far turns is a joint with an all-near leaf. For each leaf
of order $s$ there is a power of two $B\ge 2(3m+1)$ and
$\delta\in\{1,2\}$ with
$$
                    3(m+s)=B+\delta.
$$
In particular the circuit has exactly two repeated pentagons.

## The tree and its length intervals

Use the [splitting argument](../../boundary020/four/PENDANT.md).
The simple rings form a tree, with each joint realizing one tree
edge. Every far turn occurs at a joint and each joint has at least
one far turn. A ring cannot have one far turn. Two far turns force
order $(4^a-1)/3$ for $a\ge2$.

Take any connected subtree. Write $N$ for its total order, $e$ for
its number of tree edges and $F$ for its remaining far turns after
rejoining at those edges. At every joint used for rejoining the
short edges $12,34$ splice the two rings. Both initial turns crossed
between those two pairs, so this splice works also when **both**
initial turns were far. The induced subgraph on the selected rings
is a tree, so the splices yield one simple cycle. More explicitly,
open the two pieces of circuit at the joint and join their four
distinct ends with the short edges. No other pentagon is shared by
these pieces. All used link interiors are disjoint, outside the
pentagons. Choosing either pentagon arc at each single visit gives
all lengths
$$
              3N+F+3x+y,\quad
              0\le x\le N-2e-F,\quad 0\le y\le F .
$$
For $F\ge1$ this includes every power of two in
$[3N+F,6N-6e-F]$, since even when $F=1$ both nonzero residues
modulo three are present. Thus the largest power of two $S$
strictly below $3N+F$ must satisfy
$$
                 3N-3e-F/2<S\le3N+F-1.                  \tag{1}
$$

## Excluding a ring with three or more far turns

Root the tree arbitrarily. Suppose there is a ring $P$ of order $m$
with $f\ge3$ far turns and choose such a ring of greatest depth.
Choose $f-1$ children at joints that are far on $P$. There is at
most one parent. Each child $i$ of order $n_i$ has either zero
or two far turns. On including that child, the change $g_i$ in the
remaining far count is $-1$ for an all-near child. For a child with
two far turns it is 0 if the child is far at the joint, 1 otherwise.
In the former all-near case $n_i\ge3$, in the two-far case $n_i\ge5$.

Put
$$
   w_i=3n_i-3-g_i/2,\qquad u_i=3n_i+g_i,\qquad
   d_i=u_i-w_i=3+3g_i/2.
$$
For a set $A$ of chosen children write $W_A,U_A,D_A$ for the sums.
With $P$ and these children selected, $F=f+\sum_{i\in A}g_i\ge1$.
By (1) there is a power $S_A$ with
$$
               3m-f/2+W_A<S_A\le3m+f+U_A-1.               \tag{2}
$$
If two disjoint sets $A,C$ satisfy
$$
  W_C\ge 3f/2+D_A-1,\qquad W_A\ge 3f/2+D_C-1,\qquad
  3m\ge2f+D_A+D_C-1,                                       \tag{3}
$$
we obtain a contradiction. Indeed the first two inequalities and
(2) give $S_{A\cup C}>\max(S_A,S_C)$, forcing
$S_{A\cup C}\ge S_A+S_C$. But the third inequality and (2) give
$S_{A\cup C}<S_A+S_C$.

### Enough large children

Write $Q=S_\varnothing$,
$h=Q-3m+f/2$ and $H=2Q-3m-f=2h+3m-2f$. Thus
$0<h\le3f/2-1$. No set can have both $W_A\ge h$ and $U_A\le H$,
since then the strict interval in (2) lies between consecutive
powers $Q,2Q$.

Call a child small if $w_i<h$, large otherwise. We have
$$
        w_i\ge13/2,\qquad d_i\le9/2,\qquad
        u_i\le(32/23)w_i
$$
by the three possible values of $g_i$ and their order bounds.
The sum of the small weights is less than $h$. Otherwise take small
children up to the first partial sum reaching $h$. Their total
$U_A$ is less than
$$
                (32/23)h+h+9/2\le2h+m\le H.
$$
Here $9h/23+9/2\le m$ follows from $h\le3m/2-1$ for $m\ge10$.
For $m\le9$ either $h\le13/2$ (no small child) or the same
inequality holds, as also checked below. This proves the sum bound.

We therefore have at least
$$
           t=f-1-\left\lfloor(2h-1)/13\right\rfloor
$$
large children since $2h$ is an integer. Each has $u_i>H$ by
the singleton test, hence $w_i\ge w_*:=\max(13/2,H-9/2)$.
For $1\le k\le t/2$ we can use two disjoint sets of $k$ large
children in (3) whenever
$$
               k w_*\ge 3f/2+9k/2-1,\qquad
               3m\ge2f+9k-1.                                \tag{4}
$$
For $m\ge34$ this holds with $k=2$ if $f\ge6$ and with $k=1$
otherwise. Indeed $w_*\ge m-9/2$ and $f\le m$.
Also $t\ge f-1-\lfloor(3f-3)/13\rfloor$ supplies the children.

### The small orders

The finite arithmetic in [tree.py](tree.py) uses only the ranges
here. For $3\le m\le33$, $3\le f\le m$, compute $Q$ as the largest
power of two strictly below $3m+f$, discard $h\le0$, check the
small-child inequality when needed and try every $k$ in (4).
The only pairs left are
$$
 (3,3),(5,4),(5,5),(6,5),(6,6),(11,10),(11,11),
 (12,10),(12,11),(12,12).
$$
Any child with two far turns now has order five. Otherwise
$T=3n_i+1\ge64$. Selecting just that child with $P$ gives
$3N+F=T-1+3m+f+g_i\le2T$ and
$6N-6-F=2T+6m-8-f-g_i\ge2T$, a contradiction.

Let $q=\lfloor(f+1)/3\rfloor$. There cannot be $2q$ all-near
children. Taking two sets of $q$ such children in (3) works, since
$5q\ge3f/2-1$ and $3q\le f+1$. Hence at least $f-2q$ chosen children
have two far turns. Write $a,b$ for the numbers with $g_i=0,1$.
For each $f-2q\le a+b\le f-1$ test all $0\le i\le a$, $0\le j\le b$
by taking
$$
            N=m+5(i+j),\qquad e=i+j,\qquad F=f+j
$$
in the length interval preceding (1). Only $m\in\{5,6\}$, $f=5$,
$a+b=1$ survive. There are three all-near children. Each has order
at least four, since adding a single one of order three reaches 32.
Now (3) holds for two all-near children taken separately,
since $w_i\ge19/2$, $d_i=3/2$. This is the final contradiction.

To reproduce all small integer checks run
`python3 research/boundary021/surround/tree.py`.
No unbounded child orders are truncated.

## Reconstructing the tree

All rings thus have either zero or two far turns. Call the latter
centers and write $Q=3m+1$ for the power of four at a center of
order $m$.

An all-near ring of order $s$ adjacent to a center has
$3(m+s)=B+\delta$ as in the theorem. Indeed (1) has $e=F=1$,
so the only possible powers are $3(m+s)-1$ and $3(m+s)-2$, and
both exceed $Q$. The order $s$ determines $Q$ uniquely.
We have $B-Q=3s-\delta-1$, so $\delta$ is determined modulo
16, hence uniquely. The exact power of two dividing $B-Q$ is $Q$.

Two adjacent centers have the same order. Otherwise write
$Q<T$ for their powers. Then $T\ge4Q$. Taking the two rings
gives $e=1$, $2\le F\le3$ and $3N=Q+T-2$, so the interval
contains $2T$. For equal orders $F=2$ also gives $2Q$ at once,
so each such joint uses exactly one far turn. Three successive
centers are impossible since then $3N=3Q-3$, $e=2$, $F=4$
and the interval contains $4Q$.

A connected triple of two centers and an all-near ring is
impossible too. The centers have the same order whether they
are adjacent or share an all-near neighbor. Here
$3N=B+\delta+Q-1$, $e=2$, $F=2$. Since $B\ge2Q$ and $Q\ge16$
the interval contains $2B$.

Every joint has at least one far turn, so there are no adjacent
all-near rings. A pair of adjacent centers needs a third ring
to account for its remaining far turns. The triple exclusions
forbid that, and they also forbid an all-near ring between
two centers. Thus just one center occurs, and its two far
turns are its only joints. This proves the theorem.
