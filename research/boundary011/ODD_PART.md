# Minimizing under uniform subdivisions

**Theorem.** For every sufficiently large $n$, every finite simple
graph $G$ of minimum degree at least three and order $n$ has a
**simple** cycle whose length has odd part $O((\ln\ln\ln n)^2/\ln\ln\ln\ln n)$.
In particular it is at most $(\ln\ln n)^\epsilon$ for each fixed
$\epsilon>0$ and all sufficiently large $n$ depending on $\epsilon$. The odd part of a
positive integer is its quotient by its largest power-of-two
divisor. There is no supplied partition or degree ceiling.

We give an internal written proof. A stronger large-girth claim in
the literature would already imply a constant bound on the odd
part, by using a shortest cycle in a failure. See the
[scope comparison](README.md#relation-to-the-large-girth-report).
The interest here is a reduction usable for further work on the
minimum, and the constraints at each length scale.

## Which minimum is legitimate?

Call a finite nonempty simple graph $B$ eligible if its minimum
degree is at least three and, for a single integer $s\ge0$, it
occurs in $G$ with every edge replaced by a path of length $2^s$.
The branch vertices are distinct, the interior of each replacement
avoids all branch vertices and distinct edges have disjoint
interiors. Extra edges of $G$ are ignored.

Suppose $G$ has no dyadic cycle, since otherwise the odd part is
one. Choose an eligible $B$ of least order $N$ and then least size,
and retain the representation. Such a $B$ exists since $G$ works
with $s=0$. Every simple cycle of length $l$ in $B$ expands into a
simple cycle of length $2^s l$ in $G$. Each branch vertex is
visited just once before the return, and each internal vertex
belongs to just one of the selected paths. In particular $B$ is
dyadic-free.

Here are the three facts needed in the [concentration proof](HUBS.md).

* Vertices of degree at least four are independent in $B$, since
  deleting an edge between them gives a smaller size at the same
  order. There is no degree-two exception.
* Any subgraph of $B$ on fewer than $N$ vertices has no nonempty
  subgraph of minimum degree three. Otherwise the specified
  paths for those edges witness eligibility on fewer vertices.
  Since some vertex of $B$ has degree three, deleting it and
  peeling vertices of degree at most two gives
  $|E(B)|\le3+2(N-2)\le2N$.
* For a set $H$ of high vertices, a family of equal length
  $L\in\{2,4,8,16,\ldots\}$ paths as in the
  [short connections test](HUBS.md#removing-short-connections)
  gives a simple graph on $H$. Parallel paths would give a
  dyadic cycle in $B$. Any minimum-degree-three subgraph of that
  graph would be eligible, by concatenating the $L$ paths of
  length $2^s$ for the edges of each representing path. Its
  common replacement length is $L2^s$, still a power of two.
  The old interiors avoid **all** vertices of $B$, and the new
  interior branch vertices lie outside $H$ and occur on only
  one representing path. This verifies all disjointness
  requirements, including for pairs of paths sharing an end.
  Since $|H|<N$ this is impossible, giving the bound $2|H|$
  on the number of paths.

Thus the [concentration and positive packing fraction](HUBS.md#what-this-forces-in-the-packing)
apply with $N$ in place of $n$. Those steps use no other minimality.
Apply the [short-contact estimate](bands/CHUNKS.md#consequences-for-both-minima)
to the forced packing. It gives
$$
                 g(B)=O((\ln\ln\ln N)^2/\ln\ln\ln\ln N).
$$
The argument is independent of the existence of a single globally
least counterexample. The minimum is taken afresh **inside each
given graph**.

## Lifting the conclusion

Expand a shortest cycle of $B$. Its length in $G$ is $2^s g(B)$,
whose odd part is at most $g(B)$. When $N$ exceeds the threshold
in the short-contact estimate, use $N\le n$ and monotonicity. Below it,
$g(B)\le N$ is absolutely bounded. This proves the assertion.

The earlier [iteration over bands](bands/ITERATED.md) gives an
alternative, weaker bound using only the wide-band argument.
It is included to distinguish what was gained by charging an entire
forbidden list at once.

No contraction of a variable-length path is justified here. The
uniformity ensures the odd part is preserved exactly. The estimate
allows odd parts greater than one. For instance a shortest cycle
of length six in the selected graph would lift to $3\cdot2^{s+1}$,
which never solves the dyadic target.
