# Exact powers from positive link density, at arbitrary scales

**Theorem.** Fix $\delta>0$ and a power of two $L\ge1$. There is
an integer $m_0=m_0(\delta,L)$ with the following property in
every finite simple graph.

Take a nonempty family of vertex-disjoint simple cycles, called
blocks. Let $W$ be the sum of their lengths. Suppose every length
is at least $m_0$. Between distinct blocks take at least $\delta W$
pairwise vertex-disjoint paths of length $L$, called links. Their
interiors must avoid all blocks. Use at most one link per unordered
pair of blocks. Then there is a **simple cycle of length a power
of two at least four**.

A fixed multiplicity bound $T$ works too, with $\delta/T$ in
place of $\delta$, by keeping one link per pair. There is no bound
on the ratio of the longest block to the shortest. There is no
degree or minimality assumption. The threshold is very large.

This is a written proof. It develops the
[earlier interval argument](../boundary011/scales/RANGES.md).
The key points are to use long arcs only on one scale, to keep
enough choices on that scale even after imposing congruences on
the opposite side, and to correct the length of a pair of returns
by changing **other** turns on the same path.

## 1. Finding one useful scale

We can take $0<\delta\le1$. Orient each link from its shorter
block to its longer block, breaking ties arbitrarily. For
$i=0,1,\ldots$, put $m=2^i$, let $W_i$ count the vertices of
blocks of lengths in $[m,2m)$ and let $e_i$ count links starting
there. Some occupied band satisfies both
$$
 e_i\ge \delta W_i/4,\qquad
 e_i\ge \delta W/(8(i+1)^2).
$$
Indeed the failures of the first inequality cost at most
$\delta W/4$ links, and the failures of the second at most
$\delta W/4$, using $\sum_{j\ge1}j^{-2}\le2$.

Keep only edges in this band. By independently placing each
block on one of two sides, some partition keeps at least $e_i/4$
edges directed from the left to the right. Further restrict
the left blocks to a single circumference residue modulo $4L$,
keeping at least $e_i/(16L)$ edges. Thus with
$\beta=\delta/(128L)$ there are at least
$$
               \max(\beta W_i,\ \beta W/(i+1)^2)
$$
links. Left blocks have lengths in $[m,2m)$, right blocks have
lengths at least $m$ with no upper bound. In what follows all
estimates hold for sufficiently large $m$ depending only on the
two fixed parameters. Taking $m_0$ twice the requisite lower
bound suffices since $m>m_0/2$.

## 2. Choosing the constants without circular dependence

Put
$$
 \alpha=\beta/(64L),\quad K=\lceil 32/\alpha\rceil,\quad
 D=(4L)\operatorname{lcm}(1,2,\ldots,K),\quad
 \eta=1/(100D).
$$
The modulus $D$ is fixed **before** the sector width. Set
$\varepsilon=2^{-D-12}$ and $h=\lfloor\varepsilon m\rfloor$.
All implicit constants below can depend on $\delta,L$, including
those involving $D,\varepsilon$. Number each block consecutively
from zero, splitting its vertices into consecutive sectors of
$h$ vertices with a possibly shorter last sector. Each block of
length $M$ uses at most $2M/h$ sectors. Divide contact vertices
in each left sector by their coordinate modulo $4L$, and in each
right sector by their coordinate modulo $D$. Call each resulting
class a group.

Repeatedly delete a left group with fewer than $\alpha h$
remaining incidences, or a right group with fewer than
$$
                   \rho=\frac{\beta h}{16D(i+1)^2}
$$
remaining incidences, together with those links. On the left this
costs at most $(8LW_i/h)\alpha h=\beta W_i/8$, and on the right
at most $(2DW/h)\rho=\beta W/(8(i+1)^2)$. Edges remain. In
particular every surviving group meets the stated lower bound.
Notice that $\rho/\sqrt m$ tends to infinity.

We next retain just **one group per occupied right sector**.
Simply thinning first and redefining $D$ from the smaller density
would be circular. The following simultaneous choice avoids this.

## 3. A simultaneous choice of right groups

Put $w=\lfloor\alpha h/16\rfloor$. For any left group, any
arrival contact $x$ in that group and each $1\le j<w$, we want
many disjoint pairs of other surviving contacts $y,z$ such that
$$
   |q(y)-q(z)|=rj,\qquad 1\le r\le K,\qquad
   q(y)=M-2|x-y| .
$$
Here $M$ is the circumference of the left block. The absolute
coordinate difference inside a sector is the shorter circular
distance. Each contact represents a distinct link.

Before choosing right groups, omit $x$ and take one representative
per distinct increment $q$. There are at least $\alpha h/3$,
since each increment has multiplicity at most two. The increments
lie in an interval of width $2h$. Greedily pair as requested
until no more pairs are possible. Within each residue modulo $j$
the unpaired values are spaced more than $Kj$ apart, so there
are at most $j+2h/K\le\alpha h/8$ unpaired values. There were
at least $\alpha h/12$ pairs. Fix such a list for each test.

Choose a uniformly random surviving group in each occupied
right sector, independently, retaining only its incident links.
For each fixed left group all its links go to distinct right
blocks, by the one-link condition. In any one list the pair
survival events are independent with probability at least $D^{-2}$
each. By the elementary lower-tail Chernoff bound, the probability
that fewer than
$$
                          \gamma h,\qquad
                 \gamma=\alpha/(24D^2)
$$
pairs survive is at most $\exp(-\alpha h/(96D^2))$.
For a left group the union of its bad events has probability
at most $p=h^2\exp(-\alpha h/(96D^2))$. It uses at most $h$
independent sector variables, each seen by at most $h$ left
groups. Thus the dependency degree is at most $h^2$,
even if the entire graph has arbitrarily many vertices.

For completeness, let $d=h^2$ and $a=1/(d+1)$. For large $h$,
$p\le a(1-a)^d$. Conditional on avoiding any other set of bad
events, the probability of one specified bad event is at most
$a$. Induct on the size of the conditioning set. First condition
on its nonneighbors, which together are independent of the
specified event. If there are neighbors, conditioning further on
their avoidance costs at most $(1-a)^{-d}$ by the chain rule
and the smaller conditioning sets in the induction. The empty
case follows from the same bound on $p$. These estimates give
positive probabilities to the conditioning events inductively,
and finally positive probability of avoiding every bad event.

Fix a successful choice. All retained right sectors still have
at least $\rho$ links, and every left group has the stated pair
property even for every possible surviving arrival. All contacts
in a retained right sector agree modulo $D$. Travel between
two of them will use only their interval within that sector.

## 4. A rule for turns on the left

At an arrival $x$ on the left require departure from its own group
at another contact. The two available arcs have lengths
$d_x=|x-y|$ and $M-d_x$, with positive increment $q(y)$.
In particular $d_x$ is divisible by $4L$. We prescribe some of
these possible turns using only the history. Break the sequence
of internal left turns into consecutive groups of
$$
            J=\lceil 4\log m/\log(1+\eta)\rceil
$$
turns, independently of the contact groups. At the beginning
of each such run reset $S=\{0\}$. After each turn replace $S$
by $S\cup(S+q(y))$. This is exactly the set of attainable
subset sums of the increments so far within the run.

A window is $w$ consecutive terms of an arithmetic progression
of step $D$. Once some window has more than $0.8w$ positions in
$S$, allow all departures in the contact group except $x$.
Until then, require
$$
                |S\cup(S+q(y))|\ge (1+\eta)|S|.
$$
At least $\gamma h$ departures are always available. Indeed,
otherwise each test $j$ has a surviving pair both of whose ends
fail the growth requirement. For $f(t)=|S\setminus(S+t)|$ one has
$f(-t)=f(t)$ and $f(t+u)\le f(t)+f(u)$ by symmetric difference.
The pair gives $f(rj)<2\eta |S|$ and $r\mid D$. Hence
$f(Dj)<2D\eta|S|$. In the absence of a dense window we get
$$
 0.98\binom w2 |S|
 <\sum_{j=1}^{w-1}(w-j)|S\cap(S+Dj)|
 =\sum_V\binom{|V\cap S|}{2}
 \le \tfrac12(0.8w-1)w|S|,
$$
a contradiction. The sum runs over all integer translates of
a window. The identity counts pairs in one window, and each
element of $S$ lies in exactly $w$ windows.

Every complete run of $J$ turns therefore supplies a dense
window, since otherwise $|S|\ge m^4$ although $S\subseteq[0,2mJ]$.
The rule leaves enough freedom to close a simple cycle with
the correct residue, proved in [the second half](RETURNS.md).
