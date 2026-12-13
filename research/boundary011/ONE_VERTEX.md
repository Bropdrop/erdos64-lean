# A vertex meeting every odd cycle

Use the [minimum $B$ with total degree deficit at most one](../../docs/TERMINAL_SELECTION.md).
If deleting a vertex $v$ makes $B$ bipartite, then $v$ has degree
**at least seven**. In fact for every bipartition $A,C$ of $B-v$
the parts have equal size. Label them so the unique degree-two
vertex is in $A$. Then $v$ has at least three neighbors in $A$
and at least four in $C$.

Let the two neighbor counts be $a,b$. If either is at most one,
put $v$ into the corresponding part and delete at most one edge.
This contradicts the [bipartite deficit-three exclusion](POLYNOMIAL.md).
Hence $a,b\ge2$ and $v$ has degree at least four. There must
therefore be a degree-two vertex $r$, since in its absence one
could delete an edge incident to $v$ and retain deficit at most
one. All neighbors of $v$ are cubic. A higher neighbor would allow
the deletion of that edge, and $r$ has only cubic neighbors by order
minimality. Put $r\in A$ and $t=|A|-|C|$.

For a bipartite subgraph with nonempty parts $X,Y$, write $T_Y$
for its sum of degree deficits on $Y$. By the row test in
[the incidence proof](POLYNOMIAL.md#both-orientations-in-an-arbitrary-bipartite-graph),
$$
                   2(|Y|-|X|)\le T_Y-2
$$
must hold for **either** choice of the rows $Y$.

* Put $v$ in $A$, dropping its links to $A$. The deficits on
  $A+v,C$ are $1+a+(3-b)_+,0$. Thus $t\ge0$ and
  $2(t+1)\le a+(3-b)_+-1$.
* Put $v$ in $C$, dropping its links to $C$. The deficits on
  $A,C+v$ are $1,b+(3-a)_+$. Thus $2(t-1)\le-1$, giving
  $t\le0$, and $2(1-t)\le b+(3-a)_+-2$.

It follows that $t=0$, $a+(3-b)_+\ge3$ and $b+(3-a)_+\ge4$.
Since $a\ge2$, first $b\ge3$, then $a\ge3$ and finally $b\ge4$.

Splitting $v$ into two vertices, one for each neighbor class, gives
a bipartite graph of deficit one. This alone does not finish the
argument. A simple even cycle through **both** copies projects to
two odd cycles sharing $v$. Their sum being a power of two gives
no simple cycle of that length.
