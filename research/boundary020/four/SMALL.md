# No repeated pentagon within a straight circuit, small maximum length

In the [four-position setting](README.md), suppose every straight
circuit visits distinct pentagons and has length at most eight.
Allow any number of meetings between different circuits. Then the
host has a simple dyadic cycle. Here is a computer-assisted proof.

Suppose the conclusion fails. The multigraph $K$ on circuits has
no loops, and the [two-contact theorem](DOUBLE.md) shows that
every repeated pair consists of a circuit $C$ of length four and
a circuit $D$ of length six, sharing two pentagons $a_0,a_1$
opposite each other in both orders.

## Excluding triangles

Consider the underlying simple graph of $K$. A triangle without
doubled pairs is impossible by the [original check](check.py).
Additional intersections with unchosen circuits have no effect.

For a triangle containing the doubled pair $C,D$, let $Z$ be the third
circuit, of length $z$ from three through eight. Take any common
pentagon $x$ of $C,Z$ and any common pentagon $y$ of $D,Z$.
They are distinct and different from $a_0,a_1$ since a pentagon
belongs to just two circuits.

For either $i=0,1$ take the arc from $x$ to $a_i$ inside the
half of $C$ containing $x$ and the arc from $y$ to $a_i$ inside
the half of $D$ containing $y$. The first has length one,
and the second has length one for one $i$ and two for the other.
Close with either arc of $Z$ between $x$ and $y$. These are
simple rings. The two chosen halves meet only at their selected
endpoint on the used arcs. No second meeting of $Z$ with $C$
can occur on the length-one arc, and a second meeting with $D$
would be opposite $y$, beyond the arc of length at most two.

Here is the coverage for [small.py](small.py). List the lengths
$j,z-j$ of the two arcs on $Z$, with $1\le j<z$. Try all seven
binary parameters independently.

* On each of $C,D$ the half containing $x,y$ respectively is
  either preferred at both ends or preferred at neither end,
  by the two-contact theorem. This gives two bits.
* At $x$ one choice of $i$ takes the preferred position of $C$.
  At $y$ one takes the preferred position of $D$. Use two bits.
* One bit gives the endpoint index at distance one from $y$ on $D$.
* On $Z$ each endpoint has a preferred arc, giving two more bits.

For each of the four rings the only possible far turns are at
$a_i,x,y$. A turn at each is near exactly when both involved
positions are preferred. The checker adds all possible contributions
3 or 6 at each near turn and 4 or 5 at each far turn, and requires
a dyadic total on some ring in each of 3,456 cases. Thus triangles
are impossible even with repeated pairs.

## The maximum length

At a maximum-degree vertex with no doubled incidence the neighbors
are distinct and independent. The [star calculation](README.md#small-degrees)
therefore applies without any assumption elsewhere. By
[check.py](check.py) the only surviving maximum in this case is
five. Then there are no doubles anywhere, and the original
small-degree proof applies in full.

The remaining possibility is a maximum-degree vertex $D$ with a
doubled incidence. Its degree must be six, since the shorter end
of a double cannot have maximum degree. Let $C$ be one of its
length-four doubled neighbors. There is a neighbor $E$ of $D$
other than $C$ of length three or four. Indeed, a second doubled
neighbor suffices. Otherwise there are four more neighbors. If
their lengths are all at least five then the center and its five
neighbors have degree sum $30\le N\le34$ and precisely six
internal edges counting multiplicity by triangle exclusion.
The [switching formula](REPEATS.md#counting-internal-pentagons)
gives 128 since
$$
                        3N+5\le128\le6(N-6)+5.
$$

Choose the half of $D$ between $a_0,a_1$ containing a meeting with
$E$. It contains exactly one such meeting since any second one
is opposite the first. Join that half to the nonpreferred half
of $C$. This gives a ring of five pentagons with two far turns at
$a_0,a_1$ and three near turns. It shares exactly one pentagon
with $E$ since $E$ cannot meet $C$ by triangle exclusion. At that
shared pentagon both circuits use their original straight pairs.
Take the short routes there and perform the switch merging the
two cycles, adding one edge. All other visited pentagons occur
just once, so the two far turns and the two remaining near turns
of the five-block ring still admit their full choices.

For $|E|=4$ the shortest total is $17+12+1=30$. Increase both
far turns by one. For $|E|=3$ the shortest total is $17+9+1=27$.
Increase both far turns by one and one unused near turn by three.
Both cases give a simple 32-cycle. This proves the theorem.
