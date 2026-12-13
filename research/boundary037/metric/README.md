# Closing a variable segment through an unordered tree

Here is a way to dispense with the order of attachments in the
closing component. The closing distances may come from an arbitrary tree.
All bounds are uniform in the maximum degree.

Let $0\le x_1<\cdots<x_m\le D$ be integers. Let $t_{ij}$ be the distance
between the corresponding vertices of a tree (ties allowed), with
$$
                   t_{ij}\le |x_j-x_i| .
$$
For $i<j$ write $L_{ij}=x_j-x_i+t_{ij}$ and $h=j-i$. Fix
$B\ge1$. Suppose a graph realizes **every even integer** in
$$
                   [L_{ij}-h/4,\ L_{ij}-B]                  \tag{1}
$$
as a simple cycle length for each $i<j$. If the graph is
dyadic-free, then
$$
                 m=O(D\exp(-c\sqrt{\log D}))                \tag{2}
$$
for an absolute $c>0$ when $B\le D^{2/3}$ and $D\ge2$.

For instance $t_{ij}$ can be the distance between leaf copies
of the attachments in a tree through a single off-path component.
On a longest path this is bounded by the separation on the path.
For a longest path or cycle of its parity, take a class with
the same parity of $x_i$ plus leaf depth. The corresponding
replacements preserve parity, giving the same bound. In the
[graph application](BRIDGES.md) the savings that realize (1)
can be chosen **after** the two closing contacts are known.

## Where density must increase

Use half-open intervals of real length. Suppose an interval of
length $U\ge1$ has $n$ marks with $\rho=U/n$, and
$$
                  n\ge10^{18}(B+1)\max(1,\rho).
$$
We prove that some subinterval of length at least
$u=n/(10^{14}\max(1,\rho))$ has density at least
$(1+10^{-6})/\rho$. Assume the contrary. In particular a
subinterval of any length $s$, extended inside the original one
if necessary, has at most
$$
                   (1+10^{-6})(s+u)/\rho                    \tag{3}
$$
marks. For $s\ge u$ omit $+u$.

### Crossing a power

The following construction is used twice, first on the whole
interval and then on a subinterval. Let the working interval
have length $V\ge n/10^6$, count $N$ and density
$N/V\ge0.99/\rho$. Thus $N\ge0.99n/(10^6\rho)$ and
$u<N/9000$. Every subinterval of length $s\ge u$ has at most
$1.011 Ns/V$ marks. At least $0.49N$ marks lie in the
first half. Take $R$ the largest power of two no larger than
$V/4$, so $R>V/8$. All the lengths in this argument are large
enough that $R\ge4$, since marks are distinct integers and
$V\ge n/10^6$.

From each mark $x_i$ in the first half find the first $x_j$
to its right in the working interval with $L_{ij}\ge R+B$.
There is one since the last tenth contains a mark and
$B<V/1000$. This crossing has $x_j-x_i>V/16$, since
$L_{ij}\le2(x_j-x_i)$. The interval $[x_i,x_j)$ contains
at least $N/25$ marks. Indeed its complement in the working
interval has length at most $15V/16$ and at most two parts,
so (3) gives this bound even extending short parts to $u$.
All marks in the working interval are consecutive in the
original order, so $h=j-i\ge N/25$.

If $L_{ij}-R\le h/4$, (1) would give a cycle of length $R$.
Consequently $L_{ij}>R+N/100$. For fixed $i$ the values as
$j$ increases are nondecreasing with jump at most twice the
coordinate gap, by the triangle inequality and the bound on
$t$. Thus the crossing gap $g_j=x_j-x_{j-1}$ satisfies
$$
                   g_j>N/1000 .
$$
Here $L_{i,j-1}<R+B$ and $B<N/1000$. In particular there are
at most $1000V/N$ distinct crossing gaps. Let $W$ be their
total length. They have no marks in their interiors. Removing
the open gaps leaves at most $1+1000V/N$ intervals, counting
isolated endpoints as needed. By (3) and taking limits at
closed endpoints,
$$
               N\le(1+10^{-6})\frac{V-W+(1+1000V/N)u}{\rho}.
                                                               \tag{4}
$$
In the first use $V=U$, $N=n$, and $\rho\ge1/2$ by integrality
of the marks. Thus $W\le 0.000002 U$. In the second use, $u/N<2\cdot10^{-8}$,
so (4) gives $W\le0.012V$.

### When many crossings use the same gap

The crossing index is nondecreasing with $i$, because $L_{ij}$
is nonincreasing with $i$ for fixed $j$ by the same triangle
inequality. Thus the starting marks fall into consecutive groups
for the different crossing gaps. In a group let $a,b$ be the
first and last indices, $s=x_b-x_a$ its span, and define
$$
                         e=s-t_{ab}\ge0.
$$
For its crossing index $j$,
$$
  e\le L_{aj}-L_{bj}<2g_j .
$$
The first inequality uses $t_{bj}\le t_{ab}+t_{aj}$. The second
uses $L_{a,j-1}<R+B\le L_{bj}$ and the jump bound. This is the
reason an arbitrary closing metric is tractable. Many starting
points sharing one crossing force their extreme points to be
nearly as far apart in the metric as on the line.

In the first application, $\sum e\le2W\le0.000004 U$.
Discard groups with $e>s/100$, of combined span at most
$0.0004 U$, and groups with $s<n/10^6$, of combined span at
most $0.001 U$. By (3) their combined count is at most
$0.0015 n$, allowing $u$ extra per group. The first half
actually contains at least $(1-10^{-6})n/2$ marks by (3).
The retained groups have disjoint spans contained in that
half, so one has density at least $0.99/\rho$. Take its
half-open interval $[x_a,x_b)$, omitting its last mark.
This still works since discarding one mark per group costs
at most $1000U/n\le10^{-12}n$ by the size assumption.
Equivalently average densities after these omissions.
The new interval has length $V=s\ge n/10^6$ and
$V-t_{ab}\le V/100$.

Apply the crossing construction there. This time project
each vertex of index $i$ from $a$ through $b$ to its closest
point on the tree path from $a$ to $b$. Write $y_i$ for the
distance along this path from $a$ to that point and $H_i$
for the distance to the projection. For $i<j$,
$$
        (y_j-y_i)+|H_j-H_i|\le t_{ij}\le x_j-x_i.
$$
Indeed for different projections the tree route uses both
heights and the segment between projections, and for equal
ones use the triangle inequality. Consequently
$z_i=x_i-y_i$ is nondecreasing with total increase at most
$V/100$, and $|H_j-H_i|\le z_j-z_i$.

For any crossing $j$ from $i$ we have $x_j-x_i>V/16$,
so $y_j>y_i$ and
$$
                  L_{ij}=x_j+y_j+H_j-x_i-y_i+H_i .
$$
For a new group with first and last indices $p,q$ and common
crossing $j$, subtraction gives
$$
       2(x_q-x_p)-2(z_q-z_p)\le L_{pj}-L_{qj}<2g_j.
$$
Summing over the groups, their spans total at most
$W+V/100\le0.022V$. They contain at least $0.49N$ marks
from the first half. But (3) bounds their total count by
$$
                  1.011 N(0.022+1000u/N)<0.03N .
$$
This contradiction proves the density increment.

## Iteration

Start with length $D+1$ and $m$ marks, and write
$\rho_0=\max(1,(D+1)/m)$. The empty case is immediate.
At every step satisfying the size condition we can increase
density by a factor $1+10^{-6}$. Lengths stay above one,
and density cannot exceed two. Thus there are
$O(1+\log\rho_0)$ steps, each reducing the count by a factor
at most $10^{14}\rho_0^2$. On stopping,
$$
               m\le 10^{18}(B+1)\rho_0
                     (10^{14}\rho_0^2)^{O(1+\log\rho_0)} .
$$
If $m<D^{9/10}$ the asserted estimate holds already.
Otherwise $B\le D^{2/3}$ forces
$\log D=O((1+\log\rho_0)^2)$, which proves (2).

This argument uses the triangle inequality in the first
crossing and a genuine tree projection in the second.
It imposes no monotonicity on the visits to that tree.
