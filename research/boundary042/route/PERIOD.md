# Choosing a cap in the required residue class

Use the [three rails and positive generator](RAILS.md).
Suppose $g>2$. By [the two-rail case](RAILS.md#two-rails-meet-the-axis)
and [gap descent](GAP.md), rail 1 is the axis $X$, and
**every** $x_i$ has a connection to rail 2 or 3. The
base state 3 uses rails 1 and 2. All congruences in this
proof are modulo $g$.

## Accounting for a change of state

Give each oriented rail integer coordinates increasing by
one per edge. On $X$ use $i$ for $x_i$. The other two
origins may be arbitrary. For a gate $E$ let $s_u(E)$
be the sum of the coordinates of its two occupied vertices
in state $u$. For a linkage from state $u$ at gate $E$
to state $v$ at gate $F$, with total length $c$, define
its adjusted cost by
$$
                    c+s_u(E)-s_v(F).
$$
Adjusted costs add on concatenation, and travel on unchanged
rails contributes zero.

Modulo $g$ the adjusted cost depends only on $u,v$.
Indeed take any two such operations, possibly in different
places. Use two ordinary operations before both to reach
$u$ from the base, and two after both to leave $v$ for
the base. Use the same prefixes and suffixes in the two
comparisons, extending to the individual gates by straight
travel. These are alternatives, so the original windows
may overlap. By definition the final total costs differ
by a multiple of $g$. The common outer coordinates and
the common adjusted prefix and suffix costs cancel.

Let $\gamma_v$ be this residue for going from the base to
$v$, so $\gamma_3=0$. All state pairs are reachable in
arbitrarily distant ordinary windows. Additivity shows
that the residue from $u$ to $v$ is $\gamma_v-\gamma_u$.
The computation is within one realization and does not
require a stationary choice of coordinate origins.

## Left and right closures

Take a connection of length $d$ between $x_i$ and a
vertex of coordinate $y$ on rail $a\in\{2,3\}$. Let $b$
be the other side rail. Changing from using rail 1 to
using rail $a$, keeping $b$ straight, changes the vacancy
from $a$ to 1. The reverse change is also possible.
Consequently
$$
         i+d-y\equiv\gamma_1-\gamma_a,\qquad
         y+d-i\equiv\gamma_a-\gamma_1.                       \tag{1}
$$
The cost to close the pair of rails $1,a$ at the connection
is $d$. This pair has vacancy $b$, not $a$.

For a gate $E$ sufficiently far to the right, make a
**left cap** between its two base vertices. From the
connection ends go forward separately along $1,a$,
then use two ordinary operations to return from state $b$
to state 3, extending to the gate along the base rails.
This gives a simple path, since the two disjoint paths
from the connection are joined only at their starting
end by its interior. For its length $\ell$, (1) gives
$$
   \ell-s_3(E)\equiv d-i-y-\gamma_b
        \equiv \gamma_1-\gamma_2-\gamma_3-2i .                \tag{2}
$$
Similarly a **right cap** from the two base vertices of
a gate $E$ sufficiently far to the left uses a transition
from state 3 to $b$, then the connection. Its length $r$
satisfies
$$
   r+s_3(E)\equiv d+i+y+\gamma_b
        \equiv 2i-\gamma_1+\gamma_2+\gamma_3 .                \tag{3}
$$
The two side labels have dropped out in each formula.
The caps can use either permutation of the two paths.

## A finite collection of alternatives

At one gate take a left cap from position $i$ and allow
a right cap from each position
$$
                            j,j+1,\ldots,j+g-1 .
$$
For precise ordering, fix a gate and take the connection
for the left cap and two transition windows sufficiently
far before it. Take two further ordinary windows beyond
the gate and the $g$ consecutive positions beyond those
windows. The $g$ connections and all their rail visits
must be later too. To see that this is possible, at each
index choose finite witnesses for connections at that
index and the next $g-1$. Some finite window about that
index contains them, with the rail sections protected as
in [the operation argument](RAILS.md#finite-operations-and-recurrence).
The events for each integer radius are stationary, including
when conditioned on the fixed value of $g$. Thus a suitable
fixed radius works arbitrarily far to both sides almost
surely. The infinitely many ordinary windows can be chosen
in the desired order by the same argument. The right caps
are alternatives and need no disjointness from one another.

By (3) the possible $r$ at this gate fill a full coset of
$2\mathbb Z$ modulo $g$. When a left cap is used at an
earlier gate $E$ and one of these right caps at a later
gate $F$, any concatenation of base-to-base linkages
between them has total $c\equiv s_3(F)-s_3(E)$. By (2)
and (3) the resulting cycle lengths modulo $g$ range over
**all** residues $2t\bmod g$. In particular the residue
of every power of two at least two occurs. No claim about
the absolute sizes follows from residues alone. That step
is [the placement argument](PLACE.md).
