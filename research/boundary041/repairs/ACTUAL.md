# Keeping both passages in the original graph

There is also a choice of [the selected graph](README.md)
that keeps **both** real regions of a comparison available
for making a single cycle in $B$. Restrict the two-region
candidates to those whose underlying regions are vertex-disjoint
in $H$. Choose a smallest dyadic-free graph again, calling it
$K_0$. It may be larger than the earlier $K$, and is still
no larger than $H$. Then the following hold.

* [The three sum tests](README.md) in (1) apply to **disjoint**
  real regions of combined order below $|K_0|$, with any
  independent port choices. All conclusions for two different
  nonomitted components off the same $P$ of order at least two
  with exactly three single attachments, including (2), still apply.
* Every two such components correspond to disjoint real
  regions $F_1,F_2$ in $B$. Their ports have a matching
  by three pairwise vertex-disjoint simple paths in $B$
  with interiors outside both regions. These paths use
  no edges of either region.
* Let $t_1,t_2,t_3$ be the lengths of **any** such matching,
  indexed from one side to the other. For every $i<j$ the
  cycle lengths in $B$ include all three
  $$
                Q_s+t_i+t_j-s,\qquad s=0,1,2,                 \tag{1}
  $$
  for some powers $Q_s\ge4$ depending on the matched port
  pairs but independent of the routes of that matching.
  More precisely **every** power in the corresponding
  sum test works in (1).

The first assertion follows by repeating the proof with the
restricted candidates. Every descent to one real region with
a center or triangle is still allowed. For distinct remaining
components the real regions lie either in the same copy of
an induced part of $H$, or in different copies whose parts
were chosen disjoint in $H$. In both cases the regions are
disjoint. Hence the two-region comparisons used for (2)
are still allowed. The same argument works if the selected
graph is $H$ itself.

For the paths, apply vertex Menger in $H$ with its completion
edge added. Removing any two vertices leaves a connected
graph and a surviving vertex of each region. Thus there are
three vertex-disjoint paths from the first region to the
second. Trim to keep only the last vertex of the first and
the first subsequent vertex of the second. The ends are
ports, since every nonport keeps all its neighbors in $H$
and cannot be an end of the completion edge, whose ends
are degree two in $H$. On each side the ends exhaust the
three ports. If the completion edge occurs, it occurs on
just one path. Substitute the
[actual return](../../boundary034/rotations/BRIDGE.md)
in $B$, whose interior misses the entire $H$. This proves
the second assertion.

For a fixed matching and two selected routes, the sum test
with shift $s$ supplies a simple path in each of $F_1,F_2$
between the respective ends, with total length $Q_s-s$.
Their vertex sets are disjoint, and the actual routes meet
these paths only at the prescribed ends. Thus they close
to one simple cycle of length (1). The third exterior path
is left unused, so either internal path may visit its third
port. Any other two disjoint routes with the same prescribed
ends and the same avoidance condition work equally well.

In particular, for each matching of ports and all actual
route pairs realizing the selected two connections, their
positive sums avoid
$$
                \bigcup_{s=0}^2\ \bigcup_{Q_s}
                          \{2^k-Q_s+s:k\ge2\},
$$
where the inner union uses all the comparison powers. This
restriction is simultaneous in the exterior choices. It
does not assert that all three $Q_s$ are equal. The comparisons
also need not force any of the prohibited sums to occur.
