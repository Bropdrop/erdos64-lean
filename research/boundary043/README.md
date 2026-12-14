# Forcing actual independent increases of two

This continues [packet 042](../boundary042/README.md) from
[`0b5a44b`](https://github.com/Bropdrop/erdos64-lean/commit/0b5a44ba162089f3c683211669856fab18ad2d7d).
It resolves the repetition issue in the bounded-degree
3-connected setting. It leaves the length of the connecting
paths uncontrolled. A dyadic cycle is simple of length
$2^j$ for $j\ge2$.

## Finite theorem

Fix a degree ceiling $\Delta$ and $\epsilon>0$. There is
a bound $b=b(\Delta,\epsilon)$ with the following property.
For every fixed $k\ge1$ there is a bound $M=M(\Delta,\epsilon,k)$.
Consider a sequence of dyadic-free finite simple 2-connected
graphs of order $n\to\infty$, minimum degree at least three
and maximum degree at most $\Delta$, made 3-connected by
adding $o(n)$ edges. In particular this includes 3-connected
graphs with these degree bounds. Delete any $o(n)$ vertices.

For all sufficiently large orders in the sequence, all but
at most $\epsilon n$ remaining edges and all but at most
$\epsilon n$ remaining paths of length two have the following
property **individually**. The prescribed edge or path $P$
is on a family of simple cycles in a connected subgraph of
order at most $M$, of lengths
$$
                        a,a+2,\ldots,a+2k                    \tag{1}
$$
for an **even** $a$. Each of $k$ independent binary choices
adds two edges in length and changes only the passages
within two connected subgraphs of order at most $b$ each.
All $2k$ subgraphs are pairwise vertex-disjoint and avoid
$P$. The passages have fixed endpoints. The same joining
paths are used for every selection. In particular changing
one bit affects at most $4(b-1)$ edges in symmetric
difference, independently of $k$.

There are also $\Omega_{\Delta,k}(n)$ vertex-disjoint such
families with a common bound on their individual orders.
Here one can take a fixed small $\epsilon$, so $b$ depends
only on $\Delta$. To see this, start with linearly many
eligible edges by the degree bounds. Having kept a family,
discard all candidates whose chosen subgraphs meet it.
Each then has its edge in a bounded-radius neighborhood
of that family, of bounded order by the degree ceiling.

Every fixed modulus $m\ge2$ therefore allows every even
residue, taking $k\ge m-1$, including a multiple of any
prescribed power of two. For odd $m$ all residues occur.
These statements concern actual simple cycles through the
specified part of the graph.

## Simultaneous closing positions

The [stronger form](CAPS.md) supplies $k+1$ ordered
closing paths starting with $P$, positive lengths $r_i$
and strictly increasing integer positions $z_i$ starting
at zero. **Every** interval $i<j$ gives all the even
simple cycle lengths
$$
                  z_j-z_i+r_i+r_j+2t,\qquad 0\le t\le j-i .
$$
Thus the entire cycle hypothesis of the
[Lean placement theorem](../../Erdos64/CapPlacement.lean)
is forced here. Its quantitative cost hypotheses remain.
In fact on every long run of $h$ sections in a dyadic-free
graph, either mean travel costs at least
$\exp(c\sqrt{\log h})$ or all but a fraction
$\exp(-c\sqrt{\log h})$ of the closing paths have
length greater than $\sqrt h$, with an absolute $c>0$.

[Two explicit controls](CONTROL.md) satisfy the interval
conditions and avoid *every* power of two. With unit closing
costs the first has mean travel $\exp(O(\sqrt{\log m}))$,
matching the lower bound up to constants in the exponent.
The other has constant travel cost and long closing paths.
Both have degree-two vertices. The [piece check](check_piece.py)
independently enumerates the fixed wheel subdivision used
in these examples.

## Why the increase is real

* [A finite piece with every pair allowed](PIECE.md).
  In an infinite 3-connected graph protect three stars,
  shrink along small separators and use the reversible-edge
  theorem of packet 034. The resulting finite subdivision
  has four simple paths of lengths $p,q,r,s$ satisfying
  $p+q-r-s=2$ **for every pair of distinct landings**.
  Even landings inside the same edge path are covered.
* [Routing with a spare path](ROUTING.md). In a recurrent
  one-ended graph in the sense specified there, take
  disjoint rays from the prescribed part. Distant copies
  of the piece can be chosen to miss one of the rays.
  When only finitely many disjoint rays are possible,
  repeat a finite region whose boundary is too small
  for all those rays to enter and leave.
* Two paths pass the successive pieces. Only one path
  needs to use a given piece. Once two copies have the
  same landing type, choose $p,q$ instead of $r,s$.
  The two copies can have completely different approach
  costs. This removes the need to repeat an entire
  four-tuple of costs including its connecting paths
  in the [earlier construction](../boundary042/ordered/CYCLES.md).

## Transfer from a typical vertex

Use a uniform root after the allowed deletions. By the
[limit lemma](../boundary042/ordered/LIMIT.md) and the
[one-end proof](../boundary042/ordered/CYCLES.md#eliminating-small-cuts-in-the-limit)
every subsequential local limit is almost surely infinite,
locally finite, 3-connected and one-ended. Those arguments
permit passing to a further subsequence and deleting another
$o(n)$ vertices. At bounded degree this leaves all limiting
ball probabilities unchanged. The limits satisfy the mass
transport identity of the same proof.

Almost surely **every** rooted ball type occurring in the
realization occurs infinitely often. Otherwise condition
on a fixed type occurring finitely often and at least once,
an invariant event. The root then has a positive chance
of being such a center. Indeed some fixed neighborhood of
the root contains a center with positive probability.
Count all vertex-center pairs within that radius in the
two directions by mass transport. Now let every vertex
send one unit equally to all the finitely many centers.
Expected output is one, while the expected input is infinite,
a contradiction. Take the countable union of the null events.

We give the uniformity details because the bound on the
size of a changed piece is independent of $k$. In the
space of laws of rooted graphs of degree at most $\Delta$,
let $\mathcal L$ be all subsequential limit laws from the
stated sequences. This is compact. At each radius the list
of possible balls is finite, and diagonal subsequences
give consistent limits. The set of obtainable limit laws
is closed by a second diagonal choice. From a sequence
approaching the $i$th law take order at least $i$, added
edges and deleted vertices each at most $n/i$, and ball
probabilities through radius $i$ within $1/i$ in total
variation of that law. The resulting sequence realizes
the limiting law. If the class is empty the asymptotic
assertion is vacuous.

Let $E_b$ be the event that the radius-$b$ ball at the
root contains a connected piece of order between two and $b$
with [the four-path property](PIECE.md). Its probability
is continuous in the law. The events increase and have
union of probability one under every law in $\mathcal L$.
Thus for any fixed $\delta>0$ some common $b$ gives
probability greater than $1-\delta$ throughout $\mathcal L$,
by a finite subcover.

Now fix $k$. On $E_b$, almost surely the [routing theorem](ROUTING.md)
applies using this piece and its recurring copies. Any
extra piece needed for the parity choice is used in a
fixed way throughout the final family. Its size need
not be bounded by $b$. Every incident edge and every
length-two path centered at the root has a witness for
(1) of some finite size. Take their maximum, since there
are finitely many requests. The event that all these
witnesses exist with order bound $M$ and piece bound $b$
is a ball event, by connectedness. Increasing $M$ and
applying compactness again gives probability greater
than $1-2\delta$ for a common $M$. Hence in all sufficiently
large finite graphs of the sequence fewer than $3\delta n$
roots fail, by taking subsequential limits otherwise.
Choose $3\delta(\Delta+\Delta^2)<\epsilon$ to obtain both
exception bounds.

## Allowing some unbounded degrees

The same argument applies along any **uniformly hyperfinite**
sequence of finite simple dyadic-free graphs with uniformly
integrable degrees becoming 3-connected on adding $o(n)$
edges. This includes the [selected graphs](../boundary041/powers/SELECTION.md)
when their degrees are uniformly integrable, by the
[splitting theorem](../boundary041/recursive/README.md).
The constants may now depend on the sequence. The conclusion
holds outside $\epsilon n$ exceptional **vertices**, for
every incident edge and every two-edge path centered at
a remaining good vertex. It still holds outside $\epsilon n$
exceptional **edges**, with adjusted constants. We do not
claim the bound on the number of exceptional two-edge paths
without a second moment condition.

Here uniform hyperfiniteness means that for every $\alpha>0$
deleting at most $\alpha n$ vertices leaves components of
order bounded in terms of $\alpha$. Uniform integrability
means that the sum of degrees exceeding $D$, divided by $n$,
goes to zero uniformly as $D\to\infty$. Consequently every
$o(n)$ vertices have $o(n)$ incident edges and every
fixed-radius neighborhood of $o(n)$ vertices has size $o(n)$.
The [limit proof](../boundary042/ordered/LIMIT.md) gives
tight ball sizes and at most two ends. A finite side with
at most two outside neighbors could occur only within a
bounded distance of deleted vertices or endpoints of added
edges, so almost surely there are no such sides.

For clarity, in the [argument excluding cuts and two ends](../boundary042/ordered/CYCLES.md#eliminating-small-cuts-in-the-limit)
use mass transport first for pairs within distance $r$
whose two radius-$r$ balls have order at most $L$. This
symmetric restriction bounds both sums by $L$ for indicator
tests. Pass to the limit for finite ball tests and extend
to Borel tests by finite-measure uniqueness, then increase
$L$ and subsequently $r$ by monotone convergence. For the filled balls in
the two-end argument, impose also an order bound on the
filled ball, possible on an event of positive probability
by countability. The conflict sets for representative
selection are finite by local finiteness. These changes
give the same finite mean of intervening levels and the
same contradiction. Thus the one-ended 3-connected
conclusion and recurrence still hold.

The limit laws of this one sequence form a compact set by
tightness, with probabilities of arbitrary fixed-radius
events continuous because the ball types are countable
and no mass escapes. The same two compactness arguments
now give the vertex assertion. For edges, bound the
number incident to the exceptional set by $D$ times its
order plus the entire degree tail. For disjoint families,
if a maximal packing had size $o(n)$ on a subsequence,
the fixed-radius neighborhood of its union would also
have order $o(n)$, contradicting positive frequency.

## Remaining gap

If $P_2$ is the next power of two above $a$, then a
dyadic-free graph must have $P_2-a>2k$. There is no
uniform upper bound here on $a$ relative to $k$. The
supports of the changes are bounded, while their locations
and the connecting paths can be far apart. The assertion
is asymptotic for fixed $k$. No conclusion for small
orders follows from this limit proof. Uniform integrability
is also not known for the general selected family.

This is a written proof. The Lean and external evidence
[archived for packet 042](../../verification/research042/README.md)
retain their original scope. No finite enumeration or
classification is used for the new routing argument.
