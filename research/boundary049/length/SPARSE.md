# A single kind of sparse flexibility suffices

Here is a second proof of [the theorem on rays](ALL.md)
that also handles unbounded lengths. Again take a simple
cubic graph staying connected after any two vertex deletions
and three rays with ordered tripods, all lengths finite.
Fix one pair of rails, omitting rail $v$. Use the notation
of [the cost formula](COSTS.md#a-cycle-for-every-sequence-of-states).

Suppose there is an infinite sequence of disjoint intervals
of interior columns, each admitting a [replacement](ALL.md#replacements)
for $v$ whose signed change $h$ satisfies $1\le |h|\le H$
for a fixed $H$. Require their external vertices to be
pairwise disjoint. Write $N_j$ for the number of these
intervals ending strictly before $j$. If
$$
                    D_{j-1}^v+A_j^v=o(N_j),                  \tag{1}
$$
then **every sufficiently large even cycle length occurs**.
Here $D$ sums the two used rail segments and $A$ the two
corresponding arms. Only those two rails enter (1).

For instance it suffices that the two used rails and their
arms have bounded lengths, and that infinitely many disjoint
three-column intervals have all lengths bounded by a common
constant, however sparse these intervals. The third rail
and its arms may have arbitrary lengths elsewhere. To see
the required change, choose a state $w\ne v$. Change the
state from $v$ to $w$ in just the first gap, just the second,
or both. The sum of the first two changes minus the third
is twice the positive switching cost $f(v,w)$ at the middle
column. Thus at least one change is nonzero, and these
changes are uniformly bounded in absolute value.

## Proof

The straight pair from column $i$ to $j$ gives an even
cycle exactly when $A_i^v+\sum_{u<i}D_u^v$ and
$A_j^v+\sum_{u<j}D_u^v$ have equal parity. Keep one fixed
starting index for each parity that occurs. Use the finite
prefix construction of [the fan proof](ALL.md#a-finite-prefix-which-covers-all-even-residues)
after these indices with $Q=2H!$. The replacement claim
there needs no bound on lengths. Thus the prefix can add a
bounded change of any desired even residue modulo $Q$.

Discard intervals not wholly beyond this prefix, or meeting
its finitely many external vertices. We lose only finitely
many by disjointness. Let $n_h(j)$ count the remaining
intervals of change $h$ ending strictly before $j$, so
$\sum_h n_h(j)=N_j-O(1)$. With the parity-matching start
and endpoint $j$, use the straight pair except that for each
$h$ we make exactly
$$
                        2\lfloor n_h(j)/4\rfloor
$$
of the indicated replacements. Write $M_j$ for the resulting
even cost. It tends to infinity, since an increasing number
of disjoint through intervals must be traversed. Moreover
$$
                     M_j-M_{j-1}\le D_{j-1}^v+A_j^v+O(1)
                                   =o(N_j)\ \text{as an upper bound}.
$$
The start change is bounded, and at most one $n_h$ increases
at each step.

Given a large even target $P$, take the first sufficiently
late $j$ with $M_j\ge P$. Then $M_j-P=o(N_j)$ as $P$ grows.
Choose $h$ maximizing $n_h(j)$, hence
$n_h(j)\ge (N_j-O(1))/(2H)$. Use the prefix to adjust
$M_j$ to $P$ modulo $Q$. The outstanding difference is
$o(N_j)$ and divisible by $2h$. Increase or decrease the
number of replacements of this one kind by an even integer
to reach $P$ exactly. The original count was within two
of $n_h(j)/2$, so there is sufficient room in either
direction. The two disjoint through paths, in whichever
pairing, joined by the two end caps give a single simple
cycle of the required length.
