# Three residues even in one layer

Let $J$ be finite, simple and 3-vertex-connected, let $xy$ be
an edge with both ends cubic, and put $H=J-xy$. Suppose $H$
contains an odd cycle and has **no cycle of length four or eight**.

**Theorem.** The lengths of simple $x$–$y$ paths in $H$ meet at
least three residue classes modulo four. In particular two of them
differ by two modulo four. This needs no nontrivial two-edge cut,
no upper bound on degrees elsewhere and no minimality.

For the graph in the [return reduction](../../boundary034/rotations/BRIDGE.md)
this gives at least three residues of actual simple cycle lengths
after adding **any one fixed return**. In the spanning cubic case
these cycles all contain the deleted edge. The theorem does not
force all four classes or specify a power of two.

## A global consequence of a local switch

Suppose at most two residues occur. Both parities occur by the
[integer path lattice](../../boundary034/rotations/README.md)
applied to an odd cycle. Hence the residues are consecutive
cyclically. Orient $H$ by any bipolar ordering from $x$ to $y$.
We use the same reference for 2-connectivity, extension of
an ordered path by ears and the flip lemma.

Call a vertex a split if it has at least two outgoing edges,
a merge if it has at least two incoming edges. At every directed
edge $u\to v$ from a split to a merge with no alternate directed
$u$–$v$ path, we may reverse this edge alone. Neither endpoint is
a terminal, since every vertex is reachable from $x$ and reaches
$y$. Acyclicity and the existence of an incoming and outgoing
edge at every interior vertex persist.

The four paths at this flip are
$$
        A=PuvQ,\qquad D=TvuS,\qquad B=TQ,\qquad C=PS,
$$
where $P,Q$ are directed from $x$ to $u$ and $v$ to $y$, and
$T,S$ are directed from $x$ to $v$ and $u$ to $y$ avoiding
$uv$. The last two auxiliary paths are disjoint by the lack of
an alternate route, so all four terminal paths are simple.
Their lengths satisfy $A+D-B-C=2$, writing paths for lengths.
For two consecutive residues, this forces $A,D$ in the same
class and $B,C$ in the other. In particular $u$ has directed
suffixes to $y$ of both parities, and $v$ has directed prefixes
from $x$ of both parities.

Let $L$ consist of vertices with both suffix parities and $R$ of
vertices with both prefix parities. They are disjoint. At an
intersection we could freely combine the two prefixes with
the two suffixes by acyclicity, obtaining at least three residues
since both differences are odd. Also $L$ is closed under directed
predecessors and $R$ under successors.

Take a longest directed terminal path through any given vertex.
Its edges have no alternate directed route between their endpoints,
as such a route would lengthen it. Along this path the first merge
is preceded by a split, since $x$ is a split and every interior
vertex has degree at least three. The edge between them is a
flip as above. All vertices up to the split therefore belong to
$L$, and all starting at the merge to $R$. In particular $L,R$
partition the vertices. No merge belongs to $L$ by the same
first-merge argument, and no split belongs to $R$ by the reversed
argument using the last split.

Two consequences hold for the underlying undirected graph.

* **Every interior vertex is cubic.** Indeed each such vertex
  has a reversible incident edge by the
  [two-neighbor argument](../../boundary034/rotations/README.md#the-four-paths-at-a-prescribed-edge).
  This edge flips in some bipolar orientation by the flip lemma.
  Its tail has indegree one before the flip and outdegree one
  afterwards, since it changes from a split to a merge. Its head
  has the dual property.
* **No two disjoint detours in sequence.** On any simple
  terminal path $P$, take two subintervals of positive length,
  the first ending at or before the start of the second. They
  cannot both admit replacements off $P$ with disjoint interiors,
  using no edges of $P$. Otherwise direct $P$ and each replacement
  forward. This extends to a bipolar order by placing each detour's
  interior between its ends and inserting ears for the remaining
  vertices. The first return is a merge and the second departure
  is a split, contradicting closure of $R$ under successors.

## Attachments on a longest path

For **any** simple terminal path $P$, each component off $P$ has
at least three distinct attachments on $P$ by 3-connectivity of
$J$ (the edge $xy$ lies entirely on the vertex set of $P$).
There is at most one such component. Indeed two triples of
attachments would give serial detours by taking the first pair
of the triple with earlier middle vertex and the last pair of
the other. Each chord must likewise start strictly before the
second attachment of a component and end strictly after its
penultimate attachment. Consequently, if a component exists,
its attachments from the second to the penultimate occur
consecutively on $P$. A skipped vertex would have to carry
a chord by the degrees in $H$.

Now choose $P$ of maximum length. Write $c\in\{1,-1\}$ for the
nonzero possible residue of a saving $|P|-|P'|$ modulo four.
For two detours with disjoint interiors off $P$ and interlaced
ends $a<b<d<e$ along $P$, put $g=d-b$, with positions measured
in edges. If their individual savings are $s,t$, there is a
simple path of saving
$$
                         s+t-2g.                       \tag{1}
$$
Use the $a$–$d$ detour, go backwards to $b$, and use the
$b$–$e$ detour. For odd $g$, both savings must be $c$ modulo
four. For even $g$, they cannot both be $c$. Both facts follow
by requiring (1) to be $0$ or $c$.

Suppose first that some component lies off $P$. No two consecutive
vertices of $P$ attach to it, since replacing the intervening edge
would lengthen $P$. Thus there are exactly three attachments
$r<m<s$. Every detour from $r$ to $m$ through the component must
use its entire vertex set. Otherwise the resulting terminal path
would leave the skipped interior of $P[r,m]$ and some vertices
of the component in separate components, since all three
attachments stay on the path. Hence the component itself is a path
with no extra edges, as any chord of such a spanning detour gives
a shorter detour omitting vertices. With just three external edges
and cubic vertices this component is a singleton.

Every vertex $i$ strictly between $r$ and $m$ starts a chord to
some $j>m$. Its span interlaces the $r$–$m$ detour of length two.
Taking $i=m-1$ in (1), that detour saves $c$ modulo four. In
particular $m-r$ is odd. Applying (1) to every $i$, the chord
saving $j-i-1$ is odd exactly when $m-i$ is odd. Thus **all**
the right ends $j$ have the same parity, opposite to $m$.

Replace $P[r,m]$ by the two-edge detour. The omitted interval
is now the unique component off the new path. Its attachments
are $r,m$ and those right ends $j$, in that order with the
right ends sorted. All but the last right end are among the
consecutive central attachments. As no two right ends are
consecutive, there are at most two of them. Therefore $m-r$
is odd, at least two and at most three, hence three. Likewise
$s-m=3$. Closing $P[r,s]$ through the singleton gives an
eight-cycle, a contradiction.

## The permutation forced by a spanning path

It remains that $P$ spans. Every vertex has exactly one incident
chord, including the terminals. The chords form a perfect matching.
Their intervals overlap pairwise in positive length by the ban
on serial detours, so all left ends precede all right ends.
Number the vertices $0,\ldots,2k-1$ along $P$ with the chords
$$
                i\ \longleftrightarrow\ k+\sigma(i),
                   \qquad 0\le i<k,
$$
for a permutation $\sigma$. Write $s_i=k+\sigma(i)-i-1$ for
the chord saving, taken modulo four.

For an increasing pair $i<i'$ with $\sigma(i)<\sigma(i')$ write
$d=i'-i$, $e=\sigma(i')-\sigma(i)$. Besides $s_i,s_{i'}$
the double detour realizes saving $d+e-2$. Hence
$$
 \begin{array}{ll}
  d\text{ is odd} &\text{if } s_i=0\text{ or }s_{i'}=c,\\
  e\text{ is odd} &\text{if } s_i=c\text{ or }s_{i'}=0.
 \end{array}                                                   \tag{2}
$$
Indeed $s_{i'}-s_i=e-d$. For equal residues $d\equiv e\pmod4$
and $d+e-2$ must be zero modulo four. For $0,c$ the odd
saving $d+e-2$ must be $c$, giving $2d=2$ modulo four,
and for $c,0$ we similarly obtain $2e=2$.

Put $r=k-1-\sigma(0)$ and $h=\sigma^{-1}(k-1)$. Both are
positive since $xy$ is absent. If $r\ge2$, comparison with
the two images just above $\sigma(0)$ forces $s_0=0$ by (2).
If $h\ge2$, comparison with the two indices just before $h$
forces $s_h=0$. These two inequalities cannot hold together,
since then (2) forces $h$ odd while $s_h=2k-2-h$ is even.
Reversing $P$ interchanges $r,h$. We can therefore assume
$r=1$. If $h=1$ the first two chords and the two unit gaps
give a four-cycle. Thus $h\ge2$ and $s_h=0$.

It follows by (2) that $\sigma(1)$ has parity opposite to
$k-1$, so $\sigma(1)\le k-4$ since $\sigma(0)=k-2$.
Also $s_1=0$ since it is even.
We claim inductively that the images at odd indices are
strictly decreasing, of parity $k-2$, and have saving zero.
Suppose this holds through index $2t-1$, where
$\sigma(2t-1)\le k-2-2t$. If $2t+1<k$, (2) forces its image
to be smaller still. There are at least $t+1$ images above
$\sigma(2t-1)$ of parity $k-1$. None can occur at an earlier
odd index or at zero, and only $t$ even indices $2,4,\ldots,2t$
are available before $2t+1$. In fact **none** of these larger
images can occur at $2t+1$ either. Some such image therefore
occurs at a later index $j$. By (2) applied at $2t-1,j$,
$j$ is even, so $s_j=0$ by the parity of that image.
Applying (2) at $2t+1,j$ now forces $\sigma(2t+1)$ to have
parity $k-2$, hence $s_{2t+1}=0$, as claimed.

At $t=\lfloor k/2\rfloor$ this gives a negative upper bound
on the last odd-indexed image, a contradiction. This completes
the proof.
