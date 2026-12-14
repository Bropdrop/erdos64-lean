# Simultaneous exterior tests for a seven-vertex core

Use the [minimal region theorem](CORE.md). Suppose the
one-deficit minimum $B$ is cubic and the order of the chosen
region $F$ is seven. It has type 2 with ports $A,B',C$.
The internal simple path lengths are $2$ through $6$ for
$A,B'$ and $B',C$, and $3$ through $6$ for $A,C$.

**Claim.** Write $T_{ij}$ for all simple returns between
ports $i,j$, with internal vertices outside $F$ and using
no edges of $F$. For every pair, $T_{ij}$ contains lengths
$$
                   P-1,\qquad Q+1,\qquad R+2 .
$$
In addition $T_{AC}$ contains lengths $S-2$ and $U$.
Here each capital letter in the lists denotes a power of
two at least four. They need not be equal. Each list
concerns the same exterior. No disjointness among different
returns is claimed.

The three edges to the outside have outer ends $t_i$,
one per port. Any two $t_i,t_j$ are distinct, nonadjacent
and have no common neighbor in $B-V(F)$, since otherwise
one obtains a forbidden return of length two, three or
four by [the internal lists](CORE.md#the-smallest-possible-patterns).
In every comparison below the graph is simple, has order
less than $|B|$ and has total deficit at most one, so it
contains a simple dyadic cycle.

## Modifications outside

In $B-V(F)$ the only deficits are one at each $t_i$.
Adding the edge $t_it_j$ leaves deficit one, so a forced
cycle opens to a path of length $Q-1$ in the exterior.
Identifying $t_i,t_j$ instead gives their image degree
four, preserves every other degree and again leaves deficit
one. A forced cycle uses the image and opens to a path
of length $R$ between the two vertices, since otherwise
it was already a cycle in $B-V(F)$. Restoring the two
original attachment edges gives $Q+1,R+2$.

## Replacing the interior

Delete $F$, and join the three exterior ends $t_i$ to
their assigned new vertices, one edge each. First take
a six-cycle on $0,1,\ldots,5$ in consecutive order with
the additional edge $04$. Assign the ports according to
the desired pair as follows.

| Desired pair | Image of $A$ | Image of $B'$ | Image of $C$ |
|---|---:|---:|---:|
| $A,B'$ | 2 | 1 | 5 |
| $B',C$ | 5 | 1 | 2 |
| $A,C$ | 1 | 5 | 2 |

Each time only vertex 3 has deficit one. The replacement
has internal cycle lengths three, five and six only. The
forced cycle uses exactly two of the three attachment
edges by parity, so it has a simple passage between
assigned vertices. Its length is at most five. A length
on the corresponding old internal list would give a
simple cycle of the same length in $B$ by replacing this
passage alone. The only missing length available in the
table is one between the desired pair. Indeed vertices
2 and 5 have distance three, 1 and 5 have distance two,
and 1 and 2 are adjacent with no common neighbor. Thus
the remaining exterior length is $P-1$, as claimed.

The forced cost $S-2$ was proved in
[the cubic comparison](CORE.md#in-the-cubic-alternative).
For $U$, replace the seven vertices by a triangle
$u,v,w$ and a fourth vertex $z$ joined to $u$. Attach
$t_A,t_C$ both to $z$, and $t_{B'}$ to $v$. Only $w$ has
deficit one. Again the cycle must cross exactly twice.
Between $z$ and $v$ all passages have lengths two and
three and lift to either corresponding old pair. Thus
the cycle uses both attachments to $z$, with no further
internal edges by simplicity. Replacing $z$ by the
two original port ends opens the cycle to an exterior
return of exactly the forced power length $U$.
