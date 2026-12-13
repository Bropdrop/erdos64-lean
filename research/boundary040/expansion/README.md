# Dyadic cycles from vertex expansion in the graph itself

For the stronger separator results see [the treewidth
theorem](WIDTH.md) and [the arbitrary-degree alternative](ALTERNATIVE.md).
These use [placement with a periodic order](PERIOD.md) and
[the unbounded-degree construction](UNBOUNDED.md).
The proof below treats expansion directly under local
hypotheses on the original graph.

All cycles and paths here are simple. For a finite simple graph
$G$ of order $n$ let $N(S)$ be the set of **outside** neighbors
of $S$. Write
$$
       \xi(G)=\min_{0<|S|\le n/2}|N(S)|/|S|.
$$

**Theorem.** For every fixed $0<\gamma\le1$ there is
$c_\gamma>0$ with the following property for sufficiently large
$n$. Let $G$ be a 3-vertex-connected graph with at most one
edge deleted. If
$$
         \Delta(G)\le n^{1-\gamma},\qquad
         \xi(G)\ge\exp(-c_\gamma\sqrt{\log n}),
$$
then $G$ contains a cycle of length $2^j$ for some $j\ge2$.
Expansion, degrees and the cycle are in the graph **after**
any edge deletion. In particular this applies to every
sufficiently large 3-connected cubic vertex expander with
a fixed positive expansion constant. There is no girth
condition, given layout or assumed supply of adjustable paths.

The same conclusion holds replacing the degree bound by
the weaker condition
$$
        |N(Z)|\le n^{1-\gamma/2}
                 \quad\text{for every } |Z|\le n^{\gamma/2}.   \tag{1}
$$
Indeed the degree bound implies (1). The proof uses only the
following local consequence of the connectivity hypothesis.
Except for at most two specified vertices, every nonempty
vertex set avoiding them of size at most $n/2$ has at least
three outside neighbors. For the edge deletion specify its
ends. We may even allow at most $n^{1-\gamma/2}$ exceptional
vertices under this same condition on sets avoiding them.

## Proof outline and parameters

Use natural logs. Set
$$
     m=\lfloor n^{\gamma/10}\rfloor,\qquad
     D=\exp(c_\gamma\sqrt{\log n}),\qquad
     t=\lceil mD^{60}\rceil .
$$
All assertions are for sufficiently large $n$ at fixed
$\gamma,c_\gamma$. In particular $\log n\le D$ and
$D^k=n^{o(1)}$ for every fixed $k$. We may take
$c_\gamma=\sqrt\gamma/1000$.

* [Production](PRODUCTION.md) builds $m$ vertex-disjoint
  configurations. In each there is a cycle with two specified
  vertices, its two arcs differing by one or two edges, and
  disjoint arms from those vertices out to disjoint trees
  of order $t$ and diameter at most $D^5$. Each configuration
  apart from its trees has at most $D^{30}$ vertices. The
  trees allow for a large number of previous choices. The
  length actually paid to cross a tree is small.
* [Joining and placement](CHAIN.md) orders these configurations
  and connects them without reusing any vertices. Their
  short and long choices form one sequence. A common exterior
  tree supplies many returns with bounded cost. Selecting
  two return positions simultaneously puts a power of two
  within reach of the changes **between those very positions**.
  We do not require twice as much length in any one arrangement.

Here are elementary bounds used in both arguments.

## Deletion and regrowth

Suppose $F$ has $n/2\le N\le n$ vertices and vertex expansion at
least $\beta$, $0<\beta\le1$, $\beta^{-1}\le D^2$. The number
$r$ of vertices removed in our uses satisfies $r=o(\beta N)$.
After deletion of a set $Z$ of $r$ vertices there is a unique
component on more than $N/2$ vertices, and at most $r/\beta$
surviving vertices outside it. Indeed otherwise a union of
components has order between $N/4$ and $N/2$ (take one in
that range or accumulate smaller ones). Its neighborhood
would be too small. Apply expansion to all remaining smaller
components together for the second claim.

All components of $F-Z$ have diameter at most
$$
                     20(r+\log n+1)/\beta.                    \tag{2}
$$
For the large one, from each vertex grow a ball. Up to size
$2r/\beta$ it gains at least one vertex per step until it
passes that size. From there up to $N/2$ it grows by a factor
at least $1+\beta/2$, even allowing for $Z$. Two balls larger
than half intersect. For the small components use their size.
We also use (2) at $r=0$.

## Pruning while retaining contacts

After deleting $Z$ we may instead take a large induced
subgraph $R$ with expansion at least $\beta/8$. It omits
at most $4r/\beta$ vertices of $F$ altogether. At least
$\beta r/(1+\beta)$ vertices of $Z$ have neighbors in $R$.

For completeness, repeatedly remove from the remaining graph
a nonempty set of at most half its current order violating
that expansion bound, together with its outside neighbors
there. Let $U$ be the union of those sets and $S$ the union
of the removed neighbors. Then $|S|\le\beta |U|/8$ and
$U$ has no edges to the remainder. While $|U|\le N/2$,
expansion in $F$ gives $|U|\le8r/(7\beta)=o(N)$. At the
first crossing of $N/2$, $|U|\le N/2+o(N)$ by the half-size
rule. The remainder would have size between $N/3$ and $N/2$
and at most $r+|S|<\beta N/3$ outside neighbors, impossible.
Hence the size bound persists and the procedure ends with
the claimed $R$. If $A\subseteq Z$ consists of vertices
touching $R$, the outside neighbors of $(Z\setminus A)\cup U$
are all in $A\cup S$. Its size is below $N/2$. Thus
$$
       \beta(r-|A|+|U|)\le |A|+|S|,
$$
proving the claimed contact count. This is also the pruning
step in the [marked graph proof](../distributed/README.md).
