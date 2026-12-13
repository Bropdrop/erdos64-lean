# Mixed triangles and pentagons

**Theorem.** Let a finite nonempty collection of vertex-disjoint simple
cycles in a simple graph consist of triangles and pentagons. Call them
blocks. Suppose a set of links (edges joining different blocks)
satisfies these conditions.

* Links form a matching, and every block vertex is incident to a link
  except possibly one vertex in the whole collection.
* At most one link joins each pair of blocks.
* No link joins two triangles.

Then the graph has a simple cycle of length $2^k$ for some $k\ge2$.
In particular, this works for a cubic graph with a spanning mixed
factor when its remaining edges meet these conditions. The graph can
also have arbitrary extra edges and vertices, and the graph on blocks
can have triangles. Neither order minimality nor a girth hypothesis
is required.

The condition on triangle blocks matters for this proof. The
[earlier pentagon argument](../../boundary010/periodic/BUNDLES.md)
allows more general pentagon links, but its fixed schedule does not
address an arbitrary number of triangle blocks among them.

For a concrete mixed example, take one triangle and six pentagons.
In the graph of blocks join the six pentagons as a complete graph
minus two disjoint edges. Join the triangle block to three of the four deficient blocks.
The resulting degrees are three at the triangle, five at five
pentagons and four at one pentagon. Assign the incidences at every
block to distinct vertices of its cycle.

## Scheduling the two exits

In a ring of distinct blocks connected by links, the incoming and
outgoing contacts on each block are distinct. The following table
lists the two possible contributions to the lifted length, including
one outgoing link per block.

| Turn | Contacts | Contributions |
|---|---|---|
| T | Triangle | 2, 3 |
| N | Adjacent in a pentagon | 2, 5 |
| F | Nonadjacent in a pentagon | 3, 4 |

Every choice gives a simple cycle. Each chosen arc is simple and
uses only its block, links join the prescribed distinct endpoints,
and the only repetition is the final return.

In the simple graph on blocks start at the block with the possible
unmatched vertex, or anywhere if there is none. Take a longest path
of distinct blocks subject to the following rule at each internal
block. At triangles use T. At pentagons require F if the preceding
five turns exist and were all N. Otherwise require N.

The start has a link, so a first step is possible. At the last block
apply the rule for one more turn. Both eligible departure corners
have links. They lead to distinct earlier blocks by maximality and
simplicity of the graph on blocks, and neither leads to the immediate
predecessor. Call these two returns. Together with the path, they give
three rings to test, one for each return and one comparing the two.

## A long failed return must alternate

Consider one return, of length $n$ in blocks. Let $w$ be the $n-1$
consecutive prescribed turns after the target, ending with the
departure turn at the final block. The target turn $x$ is unrestricted
within its block. Let $t,f$ count T and F in $w$ and put
$$
                      r=n-1-2t-3f .
$$
Let $A,U$ be the smallest and largest sums of contributions on
the ring. Then
$$
             A=2n+f+[x=\mathrm F],\qquad U-2A=r+\eta(x),
$$
where $\eta(\mathrm T)=-1,\eta(\mathrm N)=1,\eta(\mathrm F)=-2$.
Each T or F allows an increase of one, and each N an increase of
three. If $t+f\ge2$, the sums fill the whole interval $[A,U]$
because consecutive translates by three of an integer interval
of width at least two leave no gap. For $n\ge13$ this holds,
since every run of N has length at most five.

For $f=0$, no two T are consecutive, so $r\ge-1$. For $f\ge1$,
split $w$ at its occurrences of F. Count the number of N minus
the number of T within each piece.

* The first piece contributes at least zero. If it contains a T
  it ends in at least five N and contributes at least four.
  If $x=\mathrm T$ it contributes at least four in all cases,
  since an F cannot occur within the first five turns after a
  triangle. This also holds if the target was the starting block.
* Each piece between two F contributes at least four, since it
  ends in five N and the preceding part has no consecutive T.
* The last piece contributes at least $-1$.

Subtracting two per F gives $r\ge2f-5$, improved by four if
$x=\mathrm T$.

Suppose $n\ge13$ and no sum is dyadic. With $P$ the largest
power of two strictly below $A$ and $d=A-P\ge1$, we have
$U<2P$, hence
$$
                         r+\eta(x)<-2d.
$$
The bounds just proved exclude T and N for $x$, and exclude
$f\ge3$. Thus $x=\mathrm F$ and $r<0$.

* For $f=2$ we need $r=-1,d=1$. Then $n$ is even and
  $P=2n+2$ cannot be a power of two.
* For $f=1$ we have $d\le2$. Since $A=2n+2$ is even,
  $d=2$, forcing $r=-3$. Then $n$ is odd and $P=2n$ is
  impossible.
* For $f=0$ we need $r=-1,d=1$. Thus $n$ is a power of two,
  $w$ starts and ends in T and alternates T and N, and the
  closing pentagon turn is F.

## Comparing returns when the longer has at least 13 blocks

Assume the longer failed return has length $n\ge13$. The endpoint
is a triangle and the shorter return must close at a pentagon.
The alternating pattern therefore gives even length $m\ge4$ in
blocks for this return, with $m/2$ triangle turns and no prescribed
F. If it closes with N its full interval $[2m,4m]$ gives a dyadic
cycle. If it closes with F the full interval is $[2m+1,4m-1]$,
which gives a dyadic cycle unless $m$ is a power of two.

Thus $4\le m\le n/2$. The third ring uses the path between the two
targets and both returns, including the triangle at the endpoint.
It alternates triangle and pentagon blocks, with $k=n-m+2$ blocks.
Only the two target turns may be F. The attainable lengths include
$[2k+2,4k-2]$ because there are at least two triangles. This interval
contains $2n$, a contradiction.

## Short returns and coverage of the check

Run from the repository root with Python 3.

    python3 research/boundary015/mixed/check.py

When both returns have at most twelve blocks, the [checker](check.py)
enumerates all possible suffixes $w$ of lengths two through eleven
for the longer return. It forbids consecutive T, six consecutive N,
and an F if any of the up to five previous visible turns was not N.
At a truncated left boundary an F is allowed even without seeing five
turns, so this includes all actual suffixes. It tries all closing
turns $x$, excluding a triangle adjacent to another triangle, or a
triangle followed by an F within the next five turns.

Index $w$ from zero. The second target is some position $i$ with
at least two turns remaining after it. Its return turn $y$ uses the
new contact and the forward path contact. The shorter ring therefore
has word $y$ followed by the part of $w$ strictly after $i$. The
checker tries all $y$ consistent with the block type, also excluding
a link from a triangle to a triangle.

The third ring starts with $x$, continues with the part of $w$
strictly before $i$, and uses a new turn $z$ at position $i$ and
one turn at the endpoint joining its two exits. To find every $z$
in a pentagon fix the forward contact at 0 and try all distinct
backward and new contacts in $\{1,2,3,4\}$ satisfying the original
turn and $y$. In a triangle use T. The endpoint gives T in a triangle.
In a pentagon the two N exits are at distance two from each other,
and the two F exits are adjacent. Thus the endpoint exchanges N
and F. This exhausts every arrangement, including either choice
of which exit goes to which target.

For each word the checker builds the exact length set by adding
both possible contributions at each turn. It tests 3,215 longer
return words, 133 shorter ones after failures and 28 third rings
after double failures. No combination survives. This finishes the
computer-assisted proof. These are counts of arithmetic cases,
without any claim to have classified the underlying graphs.
