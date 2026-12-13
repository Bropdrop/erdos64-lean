# A full packing or many close pairs or large exterior order

Use the [packing setting and parameters](README.md). Let $W_*(a)$
count positions without any short bridge that have another such
position one or two steps away along $P$, cyclically on a cycle.
Write $N=|V(G)|$. Fix $0<\delta<1$.

**Theorem.** For absolute $C,c_0>0$ the following bound holds
whenever a maximal packing through distinct long bridges has
size $k$ with $3k\le m$. For every $h\ge1$,
$$
  M-2-\binom{2k}{2}
       \ \le\ Ca(W_*(a)+k+1)
          +C(k+1)^2 n^{1-\beta}(h+1)^\beta
          +\frac{N-n}{h},
          \qquad \beta=\frac{c_0}{\log a}.                  \tag{1}
$$
Consequently after decreasing $c,b$ in the definitions of $m$
and the cutoff range, now depending also on $\delta$, at least
one of the following holds for sufficiently large $n$.

1. There are $\lfloor m/3\rfloor$ vertex-disjoint full returns
   in different long bridges.
2. There are at least $M/(C'a)$ vertex-disjoint pairs of
   positions one or two steps apart with **neither** position
   incident with any short bridge, for an absolute $C'>0$.
3. $N>n^{2-\delta}$.

In particular for a fixed cutoff, $W_*(a)=o(n)$ and
$N\le n^{2-\delta}$ suffice for a full packing of polynomial
size without a maximum degree bound or expansion assumption.

## Keeping all the hubs outside the tested interval

Use the private positions $x_i$ and components $Z_i$ of the
[packing proof](README.md#the-private-positions). Each $Z_i$
has a contact $u_i$ among the $2k$ positions of $T$.
The $Z_i$ are disjoint. All but at most $(N-n)/h$ have
order at most $h$. For each of these smaller components there
is a neighbor of $x_i$ joined to $u_i$ through $Z_i$ by a
path of at most $h$ edges, including the edge to $u_i$.

Open a cycle at any edge and split the list at the positions
of $T$, omitting those positions. There are at most $2k+1$
intervals left. Apply the [ball theorem](../../boundary038/distributed/README.md)
on each nontrivial interval $X$. This theorem is available
in both settings of the packing result. If $x_i\in X$,
the neighbor just described lies in the ball about $u_i$
of radius $h$ in $G-V(X)$, since the whole set $T$ was
omitted and $Z_i$ lies off $P$.

On each interval the exceptions are common to all $2k$
balls. Their total cost over all intervals, including
discarded singletons, is $O(a(W_*(a)+k+1))$, since a
close inactive pair seen in an interval is still such a
pair on $P$. The rest cost $O(n^{1-\beta}(h+1)^\beta)$
per ball per interval. This proves (1).

## Comparing scales

Take $h=n^{1-\delta/2}$ and suppose $N\le n^{2-\delta}$.
Then $(N-n)/h\le n^{1-\delta/2}=o(M)$ uniformly.
Use $2c<c_0\delta/4$ and $Kb^3<c_0\delta/8$. The second
term on the right in (1) is then $o(M)$ since its ratio
to $M$ is at most a constant times
$$
          \exp\left(
             \frac{(2c-c_0\delta/2)\log n}{\log a}
                                  + K(\log a)^2
                       \right)
$$
and $(\log a)^3\le b^3\log n$. Also
$a(k+1)+k^2=o(M)$ by the original choices. Thus
$W_*(a)\ge M/(2Ca)$ for all sufficiently large $n$.
A maximal matching on the close inactive pairs covers
or neighbors every counted vertex. Each matched edge
accounts for at most eight positions by the degree bound
four in this auxiliary graph. This proves the alternatives.
