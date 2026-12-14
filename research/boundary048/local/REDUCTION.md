# What happens at vertices of unbounded degree

Let $D(F)=\sum_{x\in V(F)}(3-d_F(x))_+$. Throughout $G$ is a finite
simple graph on $n$ vertices, with a 3-connected completion $J$
by adding edges on that vertex set. Here is a precise alternative
that makes no assumption on the maximum degree, planarity,
treewidth, or the presence of three-edge cuts.

**Theorem.** For every $\epsilon>0$ there are $\delta,\eta>0$ and
finite $B,N$ such that if $n\ge N$, at most $\delta n$ edges are
added, and at most $\delta n$ vertex-disjoint simple paths cover
at least $\epsilon n$ vertices, then at least one holds.

1. $G$ contains a simple dyadic cycle.
2. There are at least $\eta n$ pairwise disjoint connected vertex
   sets of order at most $B$ in $G$. On each there is a subgraph
   that becomes a nonempty simple **dyadic-free** graph of total
   deficit at most two upon adding a single new vertex with a
   specified neighborhood. The resulting order is at most $B+1<n$.

The paths in the hypothesis are one packing with the indicated
size and coverage. In particular a single linear-length path
suffices. The second conclusion is an actual smaller obstruction
to the **two-deficit strengthening**. It need not have minimum
degree three. The statement holds also if failure of splitting
replaces the path hypothesis, in the following sense. For each
$\epsilon>0$ one can choose $\delta,\eta,B,N$ so that the
alternative holds if deleting at most $\epsilon n$ vertices can
never leave all component orders at most $B$.

## Bounded reductions when condition 2 fails

Consider a sequence of dyadic-free $G$ with $n\to\infty$ and
$o(n)$ added edges. Pass to a subsequence and remove sets $Y$
of $o(n)$ vertices such that $R=G-Y$ has uniformly integrable
degrees. This is always possible by the
[degree truncation lemma](../../boundary042/ordered/LIMIT.md#degree-truncation-and-local-limits)
using the average degree bound.

Suppose that for some fixed $b$ a positive fraction of the
vertices of $R$ are in connected sets $C$ of order at most $b$
with at most one external neighbor in $R$. Pass to a subsequence
on which that lower bound holds. Greedily take a maximal family
with pairwise disjoint closed neighborhoods in $R$. There are
$\Omega(n)$ members. Otherwise along a further subsequence the
radius-$(b+2)$ neighborhood of all chosen sets would have
order $o(n)$ by uniform integrability, but would cover the
original positive fraction. Discard members meeting endpoints
of added edges. Only $o(n)$ are lost.

Each remaining $C$ sees at least three distinct external neighbors
in $G$, since all its incidences in $J$ were retained and $n>b+2$.
Thus at least two different vertices of $Y$ touch $C$.
If a member of $C$ sees two of them, there is a length-two path
joining distinct members of $Y$. We can discard all such sets
at cost $O(|Y|)$ by the [fixed-length bound](../../boundary041/recursive/UNIVERSAL.md#two-counting-facts).
From now on each vertex of $C$ has at most one neighbor in $Y$.

Let $v$ be the unique outside neighbor in $R$ if present and let
$m$ count the edges from $C$ to it, using $m=0$ when absent.
Keep the induced graph on $C$, adjoining $v$ and its edges to
$C$ only when $m\ge2$. Add one **new** vertex $z$ adjacent to
exactly those vertices of $C$ that saw $Y$. Its degree is at
least two. Every vertex of $C$ recovers its full degree in $G$
except for one possible unit lost when $m=1$. With $m\ge2$
the retained $v$ has deficit at most one instead. Thus the
total deficit is at most two. The old sets used are connected,
have order at most $b+1$, and are disjoint.

If a resulting graph has a dyadic cycle of length $P$ it must
use $z$. Open there and restore the two edges to $Y$. If they
reach the same vertex there is already a simple dyadic cycle
in $G$, impossible. Otherwise there is a simple path of length
$P$ between distinct members of $Y$, with all interior vertices
in the chosen closed neighborhood. For each power $P\le b+2$,
the interiors from different sets are disjoint. Repeated end
pairs give a simple $2P$-cycle. A dyadic cycle on distinct
pairs would lift by multiplying its length by $P$. Hence again
only $O(|Y|)$ members can have this outcome for each $P$.
All but $o(n)$ of the retained graphs are dyadic-free, as claimed.
One can replace the last discard by keeping a reduction with
the explicit cycle-opening test whenever using minimality.

## Uniformity and applications

For the first version of the theorem, failure would give a
sequence with $B\to\infty$, $n>2B+2$, $\delta,\eta\to0$
and neither conclusion. On each subsequence use the truncation
above. Failure of condition 2 in the [splitting theorem](README.md)
at any fixed size would give the second conclusion by the proof
just given. Thus the hypotheses of that theorem hold. Its (P)
contradicts the path packing. The same diagonal argument using
uniform hyperfiniteness instead proves the deletion version.
Neither argument requires any estimate relating $B$ to $\eta$.

In particular, consider an induced region $G=H[U]$ of a globally
least-order nonempty dyadic-free graph $H$ with $D(H)\le2$.
Suppose $H+xy$ is its [3-connected completion](../../boundary007/rooted/README.md).
For $|U|\ge4$ we can make $G$ 3-connected by adding at most
$2b(U)+1$ edges, where $b(U)$ counts edges of $H+xy$ leaving
$U$. Restore $xy$ if internal and use the [boundary square
construction](../../boundary047/primitive/PATCHES.md#what-a-sequence-violating-the-local-theorem-would-give)
on the inner ends of outgoing edges. The second conclusion
is impossible by the order minimum over **all** simple graphs.
Thus for every $\epsilon>0$ there is an absolute $C_\epsilon$
such that any $p$ vertex-disjoint paths in $H[U]$ covering at
least $\epsilon|U|$ satisfy
$$
                       |U|\le C_\epsilon(1+b(U)+p).
$$
In this application the boundary can occur anywhere, and degrees
can be arbitrarily large. The same estimate holds without the
minimum assumption for dyadic-free regions of any 3-connected
graph of prescribed bounded maximum degree, allowing a constant
depending on that degree. For this use the bounded-degree case
of the splitting theorem and the same diagonal argument, or
take $Y=\varnothing$ directly.

The proof gives no uniform numerical bound on a power in the
first conclusion. Large-girth graphs are an obstruction to
such a bound in general.
