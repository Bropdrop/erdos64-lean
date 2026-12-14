# A mixed separator must recur at many distinct cycles

Suppose a spanning 2-factor hitting every four-edge cut has
a 3-vertex-connected quotient $H$ as in the [five-path
test](README.md). Every nontrivial edge cut in $H$ has at
least five links. All labels and contact orders below come
from actual cycles of the factor.

**Theorem.** Fix $a\ge2$ and $k\ge1$. There are constants
$c,\eta>0$ and $N,L$ such that if $m\ge N$, $b\le\eta m$
and the assigned expansion is dyadic-free, at least $cm$
pairwise disjoint configurations of the following kind
occur in $U$.

* A four-edge shore $D\subset U$ and a factor cycle $C_u$
  wholly inside $U$ together have at most $L$ sites. The
  shore splits only this one cycle, in a single interval of
  its cyclic order. Write $S,T$ for the quotient vertices
  wholly inside and wholly outside $D$, respectively. Each
  has size at least $a$.
* In $H-u$ the two sets induce connected graphs, joined by
  **exactly two links with four distinct ends**. At $u$
  both $S,T$ have at least three contacts, in two separate
  intervals of its link order. No chord of $C_u$ crosses
  between the intervals of sites. Thus a separator ignoring
  the actual contact order is insufficient.
* For each pair of the four outlets of $D$, its simple
  passages admit $k$ independent increases of two in their
  expanded cost. In particular this applies to connecting
  either end of the interval on $C_u$ to either of the two
  links to $T$, or joining the two links to each other.

Disjointness here is on $D\cup V(C_u)$, including the
**whole** cycle at the deleted vertex. In particular
linearly many different vertices $u$ are necessary. The
statement does not require the opposite sides $T$ to be
disjoint.

## A single shore

Assume first there are at least two whole cycles on each
side. No split cycle is impossible by the cut-hitting
hypothesis. Two split cycles would consume all four exits,
so deleting those two vertices in $H$ would disconnect $S$
from $T$. Thus only $C_u$ splits. Since $H-u$ is 2-connected
it is bridgeless, so at least two links are needed from $S$
to $T$. There is room for exactly two, and $C_u$ uses the
other two exits. This proves the interval assertion and
excludes any additional exiting link, including a chord
joining sites on opposite sides.

Each component of either side in $H-u$ needs at least two
outgoing links there, proving connectivity of the sides.
If the two links shared an end, deleting that vertex in
$H-u$ would disconnect the remaining nonempty sides, again
impossible. Finally the cut of $S$ in $H$ has size at least
five, hence there are at least three links from $S$ to $u$.
Likewise for $T$. All contacts with $S$ are on the inside
interval of $C_u$, and all with $T$ on the outside one.

## Simultaneous occurrences

Work first on a sequence $m\to\infty$, $b=o(m)$.
By [packet 050's passage theorem](../../boundary050/length/README.md)
every sufficiently large four-edge shore inside $U$ has the
passage property, uniformly for the fixed $k$. Use the
[packing theorem](../../boundary049/packing/README.md)
to cover at least $3m/4$ sites by disjoint such shores
with a sufficiently large fixed lower order bound and a
fixed upper bound $M$.

The shores containing fewer than $a$ whole cycles can be
made to cover at most $m/4$ sites by taking the lower order
bound sufficiently large. Indeed each of those shores is
covered by at most $a+1$ disjoint paths, opening the whole
cycles and adding the split portions as in (1) of the
[five-path proof](README.md). The [local path bound](../../boundary048/local/CORES.md#a-uniform-bound-on-passage-coverage)
at fraction $1/4$ rules out this coverage once the total
path count and $b$ are sufficiently small fractions of $m$.
There are $\Omega(m)$ whole cycles inside $U$ as in that
proof, hence at least $a$ outside each bounded shore too.

We have at least $m/(2M)$ suitable disjoint shores. They all
have the single-shore description. A site on $C_u$ can
belong to at most one of the disjoint shores, so the number
of occurrences using any one $u$ is bounded by $|C_u\cap U|$.
Discard shores whose split cycle leaves $U$. This costs
$o(m)$ occurrences by the path bound on portions of those
cycles. Among the others, split cycles longer than a large
fixed $R$ account for at most $m/(4M)$ sites in total.
Otherwise opening each such cycle once would give at most
$m/R$ disjoint paths covering more than that fraction,
again violating the path bound for $R$ sufficiently large.

Keep just one occurrence per remaining $u$. This loses a
factor at most $R$. A split cycle cannot meet another kept
shore, since it is not wholly inside that shore and that
shore has its own unique split cycle. This gives disjoint
configurations with $L=M+R$. The constants can all be
chosen uniformly by the local bounds, or by passing to
a failing sequence with $m\to\infty$, $b/m\to0$ if uniform
constants did not exist.
