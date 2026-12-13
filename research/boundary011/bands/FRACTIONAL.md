# All regular degrees via fractional matchings

**Theorem.** Let $G$ be any finite nonempty simple graph of order
$n$ with no simple cycle of length $2^k$, $k\ge2$. Suppose there are
real edge weights satisfying
$$
               0\le x_e\le1,\qquad \sum_{e\ni v}x_e=3
                      \quad(v\in V(G)).
$$
Then its girth satisfies
$$
       g=O\!\left(\left(\frac{\log\log\log n}
                                {\log\log\log\log n}\right)^2\right).
$$
In particular this holds **uniformly over all regular degrees**
$d\ge3$ by putting $x_e=3/d$. The constant does not depend on $d$.

Here is a finite version also allowing fractional degree loss.
Use the [cutoff and threshold](EXCESS.md) with order bound $n\ge4$
and integer $r\ge e^{160}$. Take any nonempty subgraph $F$ on
$N\le n$ vertices having no cycle shorter than $r$. For *any*
weights $0\le x_e\le1$ on $F$ with $\sum_{e\ni v}x_e\le3$
at each vertex, we claim
$$
           \frac{3N-2\sum_e x_e}{N}+\frac{6001}{r}>\tau,
\qquad \tau=\frac{2^{-18}}{20}
        \min\!\left\{1,\left(\frac{\ln r}{\ln L_0(n)}\right)^2\right\}.
                                                                    \tag{1}
$$
For example if the maximum degree in $F$ is $D\ge3$ and the mean
degree is $\bar d$, the constant weights $3/D$ give
$$
                3(1-\bar d/D)+6001/r>\tau .
$$
This can be useful when the absolute excess above degree three
is large. A minimum degree bound alone does not supply the required
fractional matching. For instance, in a bipartite graph with parts
of different cardinalities, the two sums over parts are equal for
every choice of edge weights, so they cannot both be three times
the respective part sizes.

## Rounding with a girth bound

For completeness, maximize the sum of weights under the displayed
inequalities and choose an extreme maximizer of this compact polytope.
One way to do this is to fix the maximum sum and then successively
maximize each coordinate in a fixed order on the remaining maximizers.
The resulting point is extreme, since both endpoints of any segment
having it as midpoint would also attain all successive maxima.

In the graph of strictly fractional edges call a vertex tight if
its weighted degree is three. In each nonempty component the number
of edges is at most the number of tight vertices. Otherwise there is
a nonzero vector supported on the component's edges with sum zero at
each tight vertex, by linear algebra. Perturbing by a sufficiently
small multiple of this vector in both directions preserves all
inequalities, contradicting extremality.

Each tight vertex in this graph has at least two fractional edges
because its integral edges contribute an integer. Summing degrees
shows that equality must hold, every vertex is tight and each has
exactly two fractional edges. The component is therefore a cycle.
An even cycle allows an alternating perturbation, again impossible.
On each odd cycle consecutive fractional weights sum to one by
integrality, so they are all $1/2$.

Keep the edges of weight one, and on each fractional cycle keep a
matching missing just one vertex. The resulting spanning subgraph
has maximum degree at most three. Its deficit is at most
$$
               3N-2\sum_e x_e + N/r
$$
in terms of the **original** weights. Indeed maximization only
decreases fractional deficit, and rounding costs one incidence per
cycle. These cycles are disjoint and each has at least $r$ vertices.
Applying [the subcubic inequality](EXCESS.md#proof-for-subcubic-graphs)
proves (1).

For a fractional perfect $3$-matching, take $F=G$ and $r=g$ if
$g\ge e^{160}$. The first term in (1) is zero, and
$6001/g<2^{-18}/20$ so $g<L_0(n)$. Thus
$\sqrt g\ln g=O(\ln L_0(n))=O(\ln\ln\ln n)$.
The [same inversion](WEIGHTED.md#substitution-of-the-forced-packing)
gives the claimed bound. Smaller girths are absorbed by the constant.
This is a written proof.
