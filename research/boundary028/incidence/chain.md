# Allowing shorter unbalanced circuits

Here we relax the [incidence theorem](README.md). Keep the same
face, contact, width and label hypotheses. It suffices that
the bipartite incidence graph has girth at least **ten** and
its shortest **balanced** circuit has length at least **18**.
Only the latter bound is imposed on the circuit used for lifting.

Again choose a shortest balanced circuit $C$ with $m\ge9$
face positions. Make its labels zero. A path externally connecting
two different vertices of $C$ in $r<m$ incidences has odd sum,
since the shorter arc of $C$ has length at most $m$. Use the same
rule for a simple cycle based at one vertex of $C$.

## Reserving two positions

There is at most one connector of length at most four. The proof
in [the short connection argument](README.md#short-connections-to-a-minimum-circuit)
applies verbatim with $s=4$, since twice this is less than both
ten and $m$. Skip its at most two face ends as potential starts.
If the connector gives an unwanted meeting among circuit faces,
protect one face end against it as in the incidence theorem.
Otherwise fix any one position, taking a short option there.
Denote the fixed position by $p$. We will choose the other fixed
position $u$ outside the skipped set, distinct from $p$.

At $u$ choose an unused usable contact and a neighbor $z_1$
meeting the face along one edge at that contact. Fix the arc
at $u$ containing this edge. No other circuit face meets $z_1$
by the length-four connector exclusion at $u$. The options at
$p$ and $u$ are now fixed for the length calculation. We can
make this choice of contact and option in advance at **every**
candidate $u$, using just one of them in the final lift.

## How long a chain is available

Put $D=\lceil m/2\rceil-2$. We can take $D$ successive detours
from $u$, each through a single-edge meeting and each adding
eight. An admissible chain follows a path of $2k$ incidences
from $u$ through $k$ new faces, each step through a new contact
to a face meeting the previous one along one edge. The path
is disjoint from $C$ after $u$, and no added face meets a
circuit face or earlier added face except at the prescribed
link to its predecessor. This ensures simplicity after any
prefix of replacements as in the [detour argument](README.md#detours-and-possible-conflicts).

Suppose a longest chain stops at $k<D$. From its tip take
two candidate extensions using different usable contacts.
Both must be blocked. Each gives a route of at most four
incidences returning to $C$ or an earlier vertex of the
chain. To see this, follow the two new incidences and, if
necessary, the one or two more reaching a previously visited
contact or face via an unwanted meeting. Stop at first return.
If the new contact also belongs to a previous face, one can
go directly to that face from the contact. No return to the
tip itself is needed, by girth. The two routes have disjoint
interiors since they start differently and their lengths sum
to less than ten.

* If both reach $C$, include also the original path back to
  $u$. The three legs have pairwise sums one modulo two by
  the sign rule since $\max(8,2k+4)<m$. This is impossible.
* If both reach the earlier chain off $C$, the two routes and
  the chain back to the earlier target form a theta, on at
  most $2k+8<2m$ edges. It contains a balanced circuit.
* Otherwise the route back to the earlier chain and the
  chain itself enclose an unbalanced cycle. Its length is
  at least ten, so that target is at least six steps back.
  Follow the original chain from $u$ to the tip and the
  other route out to $C$. Using instead the shortcut to the
  tip changes parity. Both routes between points of $C$ have
  length at most $2k+4<m$, a contradiction.

Thus it suffices to find an initial length $L$ divisible by
eight for which $P-L\le8D$, with $P$ the least power of two
at least $L$.

## The calculation up to 35 positions

[segments.py](segments.py) uses length sets for consecutive
free positions with both exterior positions fixed. The length
includes **all** joins bounding or inside the free segment.
For zero positions it is the one join cost $0,1,3$ or $5$.
For more positions use the two-set recurrence in the
[six-position calculation](README.md#making-a-simple-initial-cycle)
with actual lengths instead of residues. Bit $i$ represents
length $i$, and shifts perform addition of a fixed length.

At the same step with the same outgoing width, a pair of
sets containing both sets of another pair may be discarded.
Every continuation, including closure in either direction,
preserves inclusion. The program compares some of these pairs
within buckets and again removes supersets after closure. This
tests the harder cases and covers every legal pattern, even
if the two bounding widths would restrict the adjacent arcs.
For any fixed input all lengths have the same parity, since
the arc options have equal parity and both changed joins have
odd width.

If $p,u$ leave $j$ and $m-2-j$ free positions on the two sides,
add the two closed length sets in all combinations and translate
by the sum $s$ of the two fixed **arc** lengths. They are odd
or even independently, so $2\le s\le14$. In the calculation
we must retain exactly the cases where the translated sums are
even. The following table gives the spacings and the budgets
tested. The caps and exceptional case refer to the computed
integer sets.

| $m$ | $j$ | Required count of detours |
|---|---|---|
| 9–13 and 17–35 | 0 | at most $D$ |
| 14 | 1 | at most $D$ |
| 15 | 1 to 6 | at most $D$ except possibly at $s=12,13$ |
| 16 | 2 | at most $D$ |

For any listed distance there are two choices of direction.
If the protected end is required, at most one other position
is skipped. If it is not required, take $p$ at a skipped face
end whenever there is one. So at least one choice is always
available.

At $m=15$, consider every allowed $u$ at distance two through
seven. If one gives a sum other than 12 or 13 we are done. Otherwise
all these positions have an available arc of length at least
five, since the other fixed arc has length at most seven.
Choose $u$ at distance seven. Among the thirteen remaining
positions at most three can lack this property, the two
neighbors of $p$ and at most one other skipped end. The
supplementary calculation counts such exceptions in each
free segment and tests all ten pairs of counts of total at
most three. It yields the required length at $s=12,13$.

## All larger orders

For $m\ge36$ choose $u$ next to $p$ and include their join
in their fixed contribution $f$. Then $2\le f\le15$, since
each of the two arcs is at most eight minus the width of
their common join. Reserve a block of eight consecutive free
positions at one end of the remaining segment. The same
calculation verifies that the eight arcs and their nine joins
can supply each residue of their parity at a length at most
39 and also at a length at least 22.

On the remaining $h=m-10$ consecutive free positions make all
internal joins zero, which determines the choices from either
initial option. They are complementary. The average of the two
arc totals is $5h$ minus the internal widths and half the sum
of the exterior widths, hence at most $4h$. One exterior join
belongs to the reserved block. The other, at the fixed end,
can cost up to five. Alternatively make all internal joins
full. The two complementary choices then give an average,
including those joins, of at least $5h-5$.
Reset the reserved block in each case to obtain divisibility
by eight. This yields
$$
 L_s\le 15+4h+5+39=4m+19,\qquad
 L_\ell\ge 2+5h-5+22=5m-31 .
$$
In the low bound the fixed exterior join can in fact be
accounted for by averaging its two complementary costs,
which have mean half its width. This cancels the corresponding
subtraction from the arc mean. The remaining exterior width
is at least one, so the resulting mean is at most $4h+1/2$.
The lower of the two integer lengths is at most $4h$,
improving the first bound to $L_s\le4m+14$.

If $P$ is the next power at or above $L_s$ and $P-L_s>8D$,
then $P-L_s\ge4m-8$. Since $P<2L_s$ we get
$$
                 4m-8<P/2\le L_s-8\le4m+6.
$$
Then $P/2\ge256$ and $m\ge63$. If $L_\ell\le P$,
$P-L_\ell\le3m+43\le4m-16\le8D$. Otherwise change the
$h$ choices one by one, resetting the eight-position block
at each step and making a final reset if necessary. Each
step changes at most nine arc choices and each individual
flip changes length by at most ten including its two joins.
Immediately before reaching or crossing $P$ the gap is at
most ninety, within $8D$. The chain therefore reaches a
dyadic length in every case.
