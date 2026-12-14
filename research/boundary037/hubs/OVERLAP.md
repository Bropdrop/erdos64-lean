# A single matching for all intervals, including overlaps

Use the [same hypotheses](README.md) on $G$ and $P$. Set $d=9$,
or set $d=6$ and require at every position a neighbor outside
$P$, keeping only such extra edges. In the cycle case consider
all circular intervals.

**Theorem.** One can select a matching of extra edges and
designate one end on $P$ per edge, so that **every** interval
of $n$ positions contains at least
$$
                   \left\lfloor\frac{n-2}{d}\right\rfloor-1
$$
designated ends. In particular every 20 consecutive positions
have a designated end, improved to 14 with the outside-neighbor
hypothesis. The same selected edge can be witnessed by many
overlapping intervals, but counts only once in each.

## A bound for every subset

Assign to each position its matched edge as in the
[matching proof](README.md#assigning-all-intervals-simultaneously),
using the entire path or cycle. Call this assignment a labeling.
For any subset $X$ of the positions let $c(X)$ be the number
of distinct labels in $X$. Let $b(X)$ be the number of runs of
positions of $X$, counting on a cycle from a position outside
$X$. Set $b(X)=0$ for the entire cycle and for the empty set.

We have
$$
                          d c(X)\ge |X|-2b(X).                 \tag{1}
$$
For a nonempty family of runs this is precisely the window
bound with the marked ends of those labels as $H$. For the
entire cycle, open at any edge. With at least two labels the
single-interval bound gives $|X|\le d c(X)-7$. With one label
the three-position windows give $|X|\le5$.

## Fractional weights at every scale

There exist nonnegative weights $x_i$ on positions of $P$
with at most one unit in each label and
$$
                \sum_{i\in I}x_i\ \ge\ \frac{|I|-2}{d}         \tag{2}
$$
for every interval $I$. By finite linear programming duality
it suffices, for arbitrary nonnegative numbers $w_I$, to show
$$
       \sum_I w_I\frac{|I|-2}{d}
                \ \le\ \sum_a\ \max_{i:\,\text{label}(i)=a} z_i ,
                 \qquad z_i=\sum_{I\ni i}w_I,                 \tag{3}
$$
summing over labels in use. Indeed, in Farkas' lemma the dual
coefficients on the upper bounds for labels must be at least
$z_i$ for every position in the label. Their smallest choices
are exactly these maxima.

Put $X_t=\{i:z_i\ge t\}$ for $t>0$. The right side of (3)
equals $\int_0^\infty c(X_t)\,dt$, and
$\int_0^\infty |X_t|\,dt=\sum_I w_I |I|$. Also
$$
        \int_0^\infty b(X_t)\,dt
            =\sum_i (z_i-z_{i-1})_+\ \le\ \sum_I w_I.
$$
Here the predecessor is cyclic on a cycle and the initial
predecessor has weight zero on a path. Each run starts at
a jump above the level, explaining the equality and the
convention for the full cycle. Each weighted indicator of an
interval contributes at most one positive jump of size $w_I$.
Integrating (1) proves (3). All integrals are finite sums of
rectangle areas.

## Returning to disjoint edges

Increase the weights in each label if needed to give it
exactly one unit. In path order concatenate pieces of lengths
$x_i$, one per position. In cyclic order do this around a
circle. The total is an integer $m$ equal to the number of
labels. Cut the resulting segment or circle into $m$ unit
cells. Join a cell to each label having positive mass there.
Any $k$ cells meet at least $k$ labels, because their mass
is $k$ and a label supplies only one unit in total. By Hall
choose a distinct label per cell, and within the cell a
position of that label with positive mass.

Every interval has mass $s\ge (n-2)/d$ and therefore contains
at least $\lfloor s\rfloor-1$ full cells. Indeed the two
end fragments each have length less than one. The assertion
also holds when the interval lies within a cell or is the
entire circle. Each full cell selects a position of this
interval. We obtain a set of positions with distinct labels.
As in the matching proof, each selected matched position
uses its own matched edge and each selected unmatched one
uses its chosen edge to a matched endpoint. The resulting
edges are pairwise vertex-disjoint, giving the stated
matching.

This simultaneous bound controls the spacing of designated
ends. It does not prescribe the order of the other ends or
make overlapping detours independent.
