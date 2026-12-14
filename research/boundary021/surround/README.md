# The rest of the graph rules out the 17-link pendant configuration

Use the [four occupied positions](../../boundary020/four/README.md)
on every pentagon. The graph $J$ of two-edge links is simple. Use
the prescribed pairing $12,34$ at every pentagon.

**Theorem.** Suppose each prescribed circuit either visits distinct
pentagons, with no restriction on its length, or has 17 links with two
nonalternating repeated pentagons and no other repetitions.
Then there is a simple dyadic cycle in the host.

For a failure, the [pendant proof](../../boundary020/four/PENDANT.md)
forces exactly this latter shape on **any** 17-link repeated circuit
without alternating visits. There is no condition on the relative
placement of its two repetitions around the central ring. A single
such circuit by itself can [avoid the powers](../../boundary020/four/WORDS.md).
The full four-position hypothesis is used here to force other circuits
through all of its free contacts.

## The available rings

Assume failure. If all circuits visit distinct pentagons, the
[switching theorem and its extensions](../../boundary020/four/README.md)
already give the contradiction. So let $p>0$ be the number of
17-link repeated circuits. Split each at its repeated pentagons.
It has one central ring of order five with two far turns at its
attachments to its two leaves, and two leaf rings of order six
with only near turns. A leaf uses positions $23$ at its attachment,
and the center uses $14$. Call the unsplit simple circuits ordinary
rings. The resulting collection of rings partitions all links.

A pentagon is a vertex of $J$. At each pentagon the two turns are
either the attachment just described or two straight pairs from
different rings. In particular every leaf has five **free**
pentagons besides its attachment, and every center has three.
At each of them another ring must be present. All contacts of
ordinary rings are free.

For a selected connected collection of rings we use the
[switching formula](../../boundary020/four/REPEATS.md#counting-internal-pentagons)
with the following explicit conventions. Let $N$ be the sum of
their orders, $e$ the number of pentagons visited twice, and $f$
the number of far turns at singly visited pentagons. At a double
visit involving two straight pairs initially take the short edges
$12,34$. To join two separate components there replace these edges
by $23$ and the path from 4 to 1 through the missing position.
Let $j$ count such switches. If selecting both a center and its
own leaf, **first** join them using $12,34$ at their attachment.
This is possible because the leaf and the center meet only there.
It gives two separate short edges there and adds no unit to $j$.

When the indicated joins form a spanning tree, the result is one
simple cycle. Each join splices two disjoint cycles along disjoint
paths. At every other double visit both straight short edges stay
disjoint. At each single visit choose the short arc or its complement
independently, since no other selected ring uses that pentagon. All
link interiors are disjoint from the pentagons and one another.
Thus every total
$$
        3N+j+f+3x+y,\qquad
        0\le x\le N-2e-f,\quad 0\le y\le f                  \tag{1}
$$
occurs. All parameters here are integers. A center's far turn at
an unjoined attachment remains a single visit, with costs 4 or 5.

## Contacts of near rings

We can apply the [two-contact proof](../../boundary020/four/DOUBLE.md)
to any two ordinary or leaf rings. At every common pentagon their
visits are disjoint straight pairs. At every other pentagon on either
ring its turn is near, including a leaf's turn $23$. These are all
the proof needs. Thus any two meet at most twice. Two meetings
require even orders whose sum is 10 modulo 16.

## Ordinary rings of arbitrary length

**No ordinary ring of order $s\ge9$ meets a center.** Suppose
$U$ is such a ring meeting a center $P$ at $m$ of its three
free contacts. Switch the two rings at one of these contacts.
In (1) we have $N=s+5$, $e=m$, $j=1$, $f=2$. The three
successive choices of $y$ bridge the gaps between multiples
of three. Thus every integer in
$$
                    [3s+18,\ 6s+29-6m]
$$
is attained. For the largest power of two $Q$ strictly below
$3s+18$, its double must exceed this interval. Since $m\le3$,
$$
                      3s+6\le Q\le3s+17.                     \tag{2}
$$
For $9\le s\le11$ this forces a power strictly between 32 and
64. Take $s\ge12$.

* If $Q\equiv2\pmod3$, select $U,P$ and both leaves of $P$.
  Rejoin both leaves and switch once at a free contact of
  $P$ with $U$. Here $N=s+17$, $j=1$, $f=0$ and
  $e\le2+3+2+2=9$, counting the two attachments, the meetings
  with the center and at most two meetings with each leaf.
  Thus (1) attains every number congruent to one modulo three
  in $[3s+52,6s+49]$. In particular it attains $2Q$, since
  $Q\ge3s+8$ by (2) and its residue, and $6s+16\ge3s+52$.
* If $Q\equiv1\pmod3$, take $U,P$ and just one of those
  leaves. Again rejoin that leaf and switch at a free contact
  of $P$ with $U$. Here $N=s+11$, $j=1$, $f=1$ and
  $e\le1+3+2=6$. Taking $y=0$ in (1) gives every number
  congruent to two modulo three from $3s+35$ through
  $6s+65-6e$. As $3s+7\le Q\le3s+16$, this includes $2Q$
  unless $Q=3s+16$ and $e=6$. But this equality implies
  $s\equiv0\pmod{16}$, while $e=6$ requires two meetings
  of $U$ with the selected leaf, forcing $s+6\equiv10$
  modulo 16.

This proves the assertion.

**Every ordinary ring has order at most eight.** Otherwise take
a longest ordinary ring $U$ of order $s\ge9$. All its $s$ contacts
are with other ordinary rings or leaves. Use just the family of
these near rings and $U$. The [large-order argument](../../boundary020/four/LARGE.md)
now gives a contradiction. Here are the details ensuring the
application when some of these neighbors are leaves.

Use ring **orders** for the numbers $s,u_i$ there. All $u_i$
lie between 3 and $s$, and the numbers of contacts $m_i$ with
$U$ sum to $s$. For each subfamily containing $U$ the switching
formula there is (1) here with $f=0$ and $j$ the number of
selected neighbors, switching each to $U$. Indeed no leaf has
its center selected. Pair multiplicities, order parity and the
sum restriction for double contacts apply to all these rings.
In the averaging bound (4) there, the total number of contacts
of neighbor $i$ with other neighbors is at most $u_i-m_i$.
Even though a leaf has an attachment outside the family, this
upper bound remains valid. The count $n\ge\lceil s/2\rceil$
and the expected sum of the selected multiplicities use only
$\sum_i m_i=s$ at $U$. These are all the incidence hypotheses
in that proof. In particular (2) and (3) of the large-order
argument apply and the four- and five-neighbor selections give
the same contradiction.

## A leaf surrounded by ordinary rings

Two leaves cannot meet. Two meetings are excluded since $6+6=12$.
A single meeting gives $N=12,e=j=1,f=0$ and (1) gives 64 by
$x=9$.

A center cannot meet two **other** leaves outside its own pendant
circuit. Otherwise switch that center to each of those leaves
at one of its free contacts. They cannot meet each other, so
$N=17,e\le3,j=f=2$. In (1) use $x=3,y=0$ to get 64.

At most $p$ of the $2p$ leaves can therefore meet a center other
than their own. Choose a leaf $L$ meeting no such center. Every
one of its five free pentagons meets an ordinary ring. As each
neighbor meets $L$ at most twice, there are at least three
distinct ordinary neighbors.

## Orders at this leaf

Let $D$ be one of the ordinary neighbors, of order $d$. If
$6\le d\le8$, two meetings are impossible by the residue
condition. Switch the pair $L,D$ at its unique meeting. In (1)
take $N=6+d$, $e=j=1,f=0$, $x=21-N$ to get 64.

This leaves only orders 3, 4 and 5.

The ordinary neighbors of $L$ are now pairwise disjoint. Indeed
a meeting between two would give a triangle with $L$ in the
intersection graph. The triangle checks for
[single contacts](../../boundary020/four/README.md#small-cycles-in-the-intersection-graph)
and [double contacts](../../boundary020/four/SMALL.md#excluding-triangles)
exclude this. They apply to the three selected rings alone, since
the incidence pairs are straight at their common pentagons and
all remaining turns are near. In particular the leaf attachment
is not a common pentagon of these three rings.

## The last switch

Suppose some neighbor $D$ has $d\le4$. Take a distinct neighbor
$E$ and include $L$ and its own center $P$. Join $P,L$ as above,
then switch $D,E$ to $L$. The other attachment of $P$ is unused
by all of $L,D,E$, so $j=2$ and $f=1$. Indeed $L$ touches $P$
only at its own attachment, and $D,E$ cannot use any attachment.
Put $N=11+d+d'\le20$.

For the double visits write $m_D,m_E$ for the numbers of meetings
with $L$. Each is at most two and is at most one for a neighbor
of order three. Thus $m_D\le d-2$ and $m_E\le d'-2$. All other
meetings are either the selected attachment or on the three free
pentagons of $P$, since $D,E$ are disjoint. Consequently
$$
           e\le 1+m_D+m_E+3\le d+d'=N-11.
$$
There are at least $N-2e-1\ge21-N$ flexible near turns. In (1)
take $x=20-N,y=1$. The total is $3N+3+3(20-N)+1=64$.

Finally if all neighbors have order five, each meets $L$ only once,
so there are five distinct neighbors. Select $L$ and all five and
switch at all five contacts. Now $N=31,e=j=5,f=0$ and $x=10$
gives 128 in (1). This finishes the proof.
