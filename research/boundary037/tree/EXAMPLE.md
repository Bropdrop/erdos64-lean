# Sharpness of the girth dependence with degree-two positions

For every $s=4a-1$, $a\ge1$, there are arbitrarily large
dyadic-free graphs of girth $g=s+2$ in which one cubic tree
component has more than $D/(3s)$ contacts on a longest even
cycle of length $D$. The construction also gives the terminal
path version. Thus the order $O(D/g)$ in the
[spacing estimate](README.md#the-elementary-exchange) is sharp.
The graphs have many degree-two vertices on the chosen path or
cycle. This example does not settle what minimum degree three
adds.

Fix $m=3\cdot 2^j$ with $j\ge1$. On a path $A$ take positions
$p_0,\dots,p_m$ in order, beginning and ending at its endpoints
and spaced $s$ edges apart. Add a disjoint path on vertices
$z_1,\dots,z_{m-1}$ in that order. Write $z_0=z_1$ and
$z_m=z_{m-1}$ as aliases. Add one rung $p_i z_i$ for every
$i$ from zero to $m$. The component outside $A$ is a path,
and all its vertices have degree three in the graph. Including
the contact leaves gives a cubic caterpillar.

Every simple cycle here uses exactly two rungs. Indeed
deleting the rungs of the cycle leaves paths on the two
rails, allowing an isolated vertex between two rungs with
the same $z_i$. On $A$ the chosen rung endpoints are paired
consecutively in their sorted order since the joining segments
are vertex-disjoint. The same pairing is forced on the other
rail, whose ordering agrees, with a repeated endpoint paired
to itself. More than two rungs would therefore give separate
cycles. With two rungs at $i<l$, let $\epsilon$ count how
many of their indices belong to $\{0,m\}$. The cycle length is
$$
                   (s+1)(l-i)+2-\epsilon .
$$
For $\epsilon=0$ this is two modulo four and exceeds four.
For $\epsilon=1$ it is odd. For $\epsilon=2$ the length
is $4am$, divisible by three. Thus no dyadic cycle occurs.
The shortest length is $s+2$, attained at $0,1$.

The path $A$ is a longest simple path from $p_0$ to $p_m$.
Indeed for each $1\le i\le m-2$ there is a two-edge cut
between columns $i,i+1$, consisting of $z_i z_{i+1}$ and the
first edge on the segment of $A$ from $p_i$ to $p_{i+1}$.
Every such terminal path uses exactly one of the two cut edges,
in the forward direction. Therefore successive visited $p_i$
occur in increasing order, since the only two pairs unresolved
by these cuts involve the prescribed first or last vertex.
Each part between successive visits either follows $A$ or uses
two rungs and the other rail. The latter has length
$l-i+2-\epsilon\le s(l-i)$, so no path is longer than $sm$.

Finally join the terminals by a fresh path of length $R$,
where $R$ is the least power of two strictly greater than
$sm$. Every cycle using this path has length strictly greater
than $R$ and at most $R+sm<2R$. The cycle using $A$ has even
length $D=R+sm$ and is longest, since the old cycles had length
at most $(s+1)m+2<D$. Its $m+1$ contacts with the remaining
component give the asserted bound by $R\le2sm$.
