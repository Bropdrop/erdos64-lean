# At most five successive overlapping returns on a clean segment

Use the [four occupied positions](../../boundary020/four/README.md)
and simple graph of links, and suppose the host has no simple
dyadic cycle. Here is a local restriction on alternating repetitions.
All lengths below are numbers of links.

Take a segment of a prescribed straight circuit, with $k\ge2$
distinct labels $x_1,\ldots,x_k$ each occurring twice. The required
order can be specified as follows.

1. Start at $x_1$, go to $x_2$, then back to $x_1$.
2. For each $i=1,\ldots,k-2$ in turn, go from $x_i$ to $x_{i+2}$
   and then to $x_{i+1}$.
3. From $x_{k-1}$ go to $x_k$.

Require that the indicated sections between consecutive labels are
simple paths with mutually disjoint interiors, none containing any
of these labels internally. We call this a clean segment. There are
no restrictions on the circuit outside this segment. For instance
the list of labels at $k=4$ is $1,2,1,3,2,4,3,4$.

**Theorem.** A clean segment has $k\le5$. The bound here counts
labels, with no bound on the lengths of the sections. We do not
assert that five is sharp or that every alternating family of
repetitions must have this form.

## Perimeters

Write $b_i$ for the path from $x_{i+1}$ back to $x_i$ for
$1\le i<k$ and $c_i$ for the path from $x_i$ to $x_{i+2}$
for $1\le i\le k-2$. Call the first path $c_0$ and the final
path $c_{k-1}$. Use the same symbols for their lengths.

At each label the interval between its two visits closes to a
simple near ring. Indeed no other label repeats inside it and
the only possibly far turn is at the label itself. One far
turn is [impossible](../../boundary020/chains/README.md).
Thus the first outgoing and second incoming positions are 2
and 3 in some order. At each internal label $x_i$ these are
$b_{i-1},b_i$. The two straight pairs there are
$(c_{i-2},b_{i-1})$ and $(b_i,c_i)$.
At $x_1$ the preferred positions are $c_0,b_1$, with $b_1,c_1$
straight. At $x_k$ the preferred positions are $b_{k-1},c_{k-1}$,
with $c_{k-2},b_{k-1}$ straight.

For counting only, add virtual endpoints $x_0=x_1$ and
$x_{k+1}=x_k$, with zero lengths $b_0=b_k=0$. Then $c_0$
and $c_{k-1}$ are also paths of the form $x_i$ to $x_{i+2}$.
For $0\le i<j\le k+1$, $j-i\ge3$, put
$$
                 T_{i,j}=b_i+b_{j-1}+\sum_{r=i}^{j-2}c_r .
$$
This is the order of a simple ring. Take the two paths of skip
edges $c_r$ on the even and odd indices of $[i,j]$ and join their
ends by the paths $b_i,b_{j-1}$, omitting a length-zero path
when the two ends already coincide. The disjoint-interior
hypothesis guarantees simplicity.

There are precisely $f=j-i-1$ far turns. A nonvirtual endpoint
$x_i$ or $x_j$ of the index interval uses a straight turn. Each
strictly interior index contributes one far turn. At the two
indices next to the ends the pairs are $(b_i,c_{i+1})$ and
$(c_{j-3},b_{j-1})$ when those $b$ paths have positive length.
At intermediate indices $h$ the pair is $(c_{h-2},c_h)$.
All these pairs are far by the incidences above. A virtual end
just replaces the corresponding next-to-end pair by $(c_0,c_1)$
at $x_1$ or $(c_{k-2},c_{k-1})$ at $x_k$, still far.

## Congruences

A ring of order $T$ with $f\ge2$ far turns realizes every length
from $3T+f$ through $6T-f$. This follows by independent arc
choices as in [TREE.md](TREE.md#the-tree-and-its-length-intervals)
with $e=0$. Failure forces a power of two $S$ in
$$
                        3T-f/2<S<3T+f.
$$
Assume $k\ge6$ for a contradiction. Each perimeter above with
$2\le f\le5$ has $T\ge f+1$ since an interval of at most
seven indices cannot contain both virtual ends. Hence
$S>3(f+1)-f/2\ge8$, so $S$ is divisible by 16. Reduction
modulo 16 gives
$$
 \begin{array}{c|c}
 f & T\pmod{16} \\ \hline
 2 &5\\
 3,4 &5,10,11\\
 5 &4,5,6,10,11
 \end{array}
$$
Indeed $S-3T$ is an integer strictly between $-f/2$ and $f$,
and cannot be divisible by three.

Put $z_i=T_{i,i+4}-5\pmod{16}$ for $0\le i\le k-3$.
Then $z_i\in\{0,5,6\}$. Subtracting $T_{i,i+3}\equiv5$ gives
$$
                z_i\equiv b_{i+3}-b_{i+2}+c_{i+2}.
$$
For any two consecutive terms this yields
$$
 \begin{aligned}
  z_i+z_{i+1} &\equiv T_{i+2,i+5}-2b_{i+2},\\
  5+z_i+z_{i+1}&\equiv T_{i,i+5}.
 \end{aligned}
$$
The first sum is odd by the two-far row. The second congruence
and the four-far row imply that the first sum is 0, 5 or 6
modulo 16. Thus its two summands are 0 and 5 in some order.
At $k\ge6$ there are at least four terms, so some successive
three are $5,0,5$. But then
$$
               T_{i,i+6}\equiv5+z_i+z_{i+1}+z_{i+2}
                       \equiv15\pmod{16},
$$
contrary to the five-far row. This proves the theorem.

## A restriction at the last two returns

Take any two overlapping minimal return intervals with labels
$x,y,x,y$. Their successive paths $A,B,C$ form a clean segment
by the [path theorem](../../boundary020/four/PATH.md#interlaced-returns).
Follow the circuit out of the last $y$, up to its first contact
with these paths or its first repeated vertex since leaving them,
whichever comes first. If it makes a contact first, that contact
must be internal to $C$.

Indeed, call the new path $D$. A return to $x$ gives a one-far
ring $A+D$, straight at $x$ and far at $y$. The two visits to
$y$ are already used. For a return to the interior of $A$ or
$B$, consider the near ring $A+B$. At $y$ the incidence of $D$
is inactive, meaning adjacent to neither ring incidence. Thus
the other end of $D$ is inactive too, since otherwise closing
by one of the ring arcs gives a one-far ring. A return inside
$B$ is impossible because for the near ring $B+C$ the incidence
at $y$ is active, while the incidence at the other end is still
inactive.

For a return inside $A$ let the two lengths on $A$ from the contact
to $x,y$ respectively be $a,b$, and write $d,h,c$ for the lengths
of $D,B,C$. The following are all orders of two-far rings:
$$
                      d+b,\quad d+h+a,\quad d+c+a,\quad a+b+c.
$$
The first two use the inactive ends. In the third, $D,C$ turn
straight at $y$ and $C,A$ turn far at $x$. The fourth is $A+C$.
Each order is 5 modulo 16 by the ordinary two-far restriction.
Hence $h\equiv c$ and $b\equiv h+a$, forcing $a+b+c$ even,
a contradiction.

For a longer clean segment, a first new contact in the interior
of the last path $C$ before any other contact with the segment
or new repetition extends it by one label. Thus at five labels
even this extension is forbidden. A new repetition away from the
segment or a first contact in its older part is not covered by
this argument.
