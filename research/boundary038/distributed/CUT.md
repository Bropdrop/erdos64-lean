# A sparse cut from any interval with few inactive pairs

Use the [exterior ball theorem](README.md) with the same $G,P,a$
and an interval $X$ of $L$ edges. Write $W$ for the number of
inactive positions of $X$ with another inactive position within
two steps of the list, and $\beta=c/\log a$, decreasing $c$
if necessary so $0<\beta\le1/2$.

For an integer $w\ge1$ let $B_w$ have vertex set $V(P)$,
with two different positions adjacent if joined in $G$ by
a path of length at most $w$ with interior off $P$. Thus
$B_1$ includes **all chords**, however long their spans and
in any order. A component off $P$ can contribute many edges
to $B_w$. Their realizing paths can overlap arbitrarily.

For a graph $B$ let $\sigma(B)$ be the minimum of
$$
                         |S|/\min(|U|,|V|)
$$
over partitions into $U,S,V$ with $U,V$ nonempty and no
edge between $U,V$. Use $+\infty$ when no such partition
exists.

**Theorem.** Take $B=B_w$ and $N=|V(P)|$, or take $B=G$,
$N=|V(G)|$ and $w=1$. For $10\le L\le N/10$ and any
integer $r\ge\log N$ put
$$
              E=Ca(W+1)+C(L+1)^{1-\beta}(wr+1)^\beta .
$$
With $C$ as in the ball theorem, suppose $E\le L/2$.
Then
$$
 \sigma(B)\ \le\ C'\left(\frac{L}{N}+\frac{E}{L}
                             +\frac{N\log N}{rL}\right)          \tag{1}
$$
for an absolute $C'$, provided $2N\log N/r\le N/10$.
The same cut works for any spanning subgraph of $B$.
This yields a quantitative restriction on distributed
crossing chords independently of any ordering theorem.

## Decomposing the complementary graph

There is a set $T$ of at most $2N\log N/r$ vertices of
$B-V(X)$ whose removal leaves components of radius less
than $r$ in their own induced graphs. To see this, take
any center in the remaining graph and grow successive
closed balls. For some $0\le i<r$ the next ball has size
at most $N^{1/r}$ times the present size, by multiplication.
Keep the ball of radius $i$ as one component, delete its
next shell into $T$, and repeat on the vertices left over.
All shortest paths to the center stay in the retained ball,
and the removed shells cost in total at most
$(N^{1/r}-1)N\le 2N\log N/r$.

For each such component $U$, at most $E$ vertices of $X$
have a neighbor in $U$ in the graph $B$. For $B=G$ this
is precisely the ball bound. For $B=B_w$ the center reaches
each vertex of $U$ by a walk in $K=G-V(X)$ of length at
most $w(r-1)$, by expanding the edges inside the component.
An edge from $U$ to a vertex of $X$ reaches a neighbor
of that vertex in $K$ at an extra cost at most $w-1$.
Thus the ball theorem again applies, with radius $wr$.
Here the walks are used only to bound distances. The simple
cycles in the ball proof use a tree, so expanding all the
auxiliary edges simultaneously is unnecessary.

## Two sizes of cluster

If one retained component $U$ has size at least $L$, take
$S$ to consist of $T$ and the at most $E$ positions of $X$
adjacent to $U$. Put all other vertices outside $U,S$ into
$V$. Then $|V|\ge L/2$ and there is no $U,V$ edge.
This proves (1) in this case.

Otherwise take $S=T\cup V(X)$. There remain at least
$N-N/10-(L+1)$ vertices. Take components until first
reaching $N/4$ vertices in total. Their union $U$ has size
below $N/4+L$, so $V$ still has size at least $N/4$.
This proves (1) as well.

## Averaging and a power loss

Let $W_*$ count inactive positions with another at distance
one or two on the entire path or cycle, and let $n=|V(P)|$.
For any $L<n-1$ some interval $X$ of $L$ edges satisfies
$$
                   W\le 2(L+1) W_*/n.
$$
Use disjoint consecutive groups of $L+1$ vertices in a
linear listing. At least $\lfloor n/(L+1)\rfloor$ fit.
Each position counted in a group is counted by $W_*$.

Fix $a\ge5$, and take
$$
       \delta=\beta/8,\qquad L=\lfloor N^{1-\delta}\rfloor,
                         \qquad r=\lceil\sqrt N\rceil .
$$
For $B=B_w$ let $1\le w\le N^{1/8}$. For $B=G$ suppose
$L<n-1$, in particular true for $|V(G)|=O(n)$ when
$n$ is large. For each setting at all sufficiently large
orders the next inequality holds for absolute
constants $c_1,C_1>0$.
$$
 \boxed{\quad W_*\ge c_1 n/a\qquad\text{or}\qquad
        \sigma(B)\le C_1\big(aW_*/n+N^{-\delta}\big).\quad}       \tag{2}
$$
Indeed $L/N\le N^{-\delta}$ and
$N\log N/(rL)=O(N^{-\delta})$. Moreover
$(wr+1)/L=O(N^{-1/4})$. Thus $E/L\le C_2(aW_*/n+N^{-\delta})$
for an absolute $C_2$, taking $N$ sufficiently large in terms
of $a$. Choose $c_1$ small enough to use (1) whenever
the first alternative fails. Exactly the same proof uses
$W/(L+1)$ instead of $W_*/n$ if **one** interval of the
indicated length is known, with no averaging assumption.

Consequently for fixed $a$ and $W_*=o(n)$ these graphs
admit cuts of vanishing ratio. If inactive positions are
three-separated, the bound is $O(N^{-\delta})$. Conversely
a uniform positive lower bound on vertex expansion forces
a positive density of close inactive pairs. Here the
ordinary vertex expansion bound on sets of size at most
$N/2$ implies the same lower bound on $\sigma$ by testing
the smaller of $U,V$.

The argument does not require degree bounds. It leaves
graphs with many close inactive pairs and graphs admitting
sparse vertex cuts.
