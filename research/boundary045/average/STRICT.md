# A strict average, including the small distances

Under the [averaging theorem's hypotheses](README.md), excluding
the bare triangle, the three surpluses satisfy
$$
                    \sum e_{pq}\ge4 .
$$
Consequently the average excess, charging one edge per passage,
is at least $1/3$. This sharpening uses a small exhaustive
[check](check_strict.py) for the last bounded parameters.
The non-strict inequality in the companion note is independent
of it.

The bound is sharp. In the order-seven example of the companion
note the three distances are $2,2,3$ and all three maxima are
six. In addition to its displayed $A$–$C$ path, take
$A,2,1,4,C,3,B$ and its reflected path for the other pairs.
Thus the sum of the surpluses is $18-2\cdot7=4$.

In the [cubic circuit application](README.md#selecting-a-circuit-with-sufficient-total-range)
one obtains a circuit on $h$ vertices on which the maximum
lift length is at least twice the minimum **plus $h/3$**.
Indeed subtract $1/3$ from each turn weight before taking the
same expectation.

## Two arms

It remains to exclude $\sum e_{pq}=3$. Take ports $x,y$,
write $d=d_{xy},a=d_{zx},b=d_{zy}$, and take a longest
simple $x$–$y$ path **through** the third port $z$. Label
its arms from $z$ by $X_0,\ldots,X_A$ and $Y_0,\ldots,Y_B$,
where $X_A=x,Y_B=y$. We will use such paths when $A=a$
and $B=b+\delta$ with $\delta\in\{0,1\}$. Write
$f=e_{zx}$ and $g=e_{zy}$.

Recall these facts from the [second-edge argument](../../boundary040/minimum/README.md#the-two-branches-of-a-longest-passage).
A path with both ends on an arm and interior off the two arms
has length at most the spacing and at least the spacing minus
the excess of that arm (zero or one). Any component off the
two arms has three or four contacts, at most two per arm,
none at $z$. Indeed three on one arm would be leaves in a
tree whose middle leaf has positive arm length, giving a
discrepancy of at least two. Two on one arm have spacing
at least three, since a detour of length two and spacing
two closes a 4-cycle.

A cross link from $X_i$ to $Y_j$ of length $c$ with
$i,j>0$ has interior off both arms. Use it in either
direction from $z$ to the opposite end to get
$$
 c+i-j\le a-b+d+g-\delta,\qquad
 c+j-i\le b-a+d+f .                                          \tag{1}
$$
In particular two links to one common contact from two on
the opposite arm at spacing $l$ have combined length at
most $2d+f+g-\delta-l$. If obtained from a tree with those
three leaves through one component, their combined length
is at least $l+2-\delta$, by adding twice the positive arm
at the common contact to the distance between the other two.
So a component requires
$$
                        2d+f+g\ge 2l+2\ge8 .                 \tag{2}
$$

When $f=1$ and $a+b-d\ge6$, a simple $y$–$x$ suffix
avoiding a **geodesic** $z$–$y$ arm except at $y$ must
have length exactly $d$, by the [exact suffix observation](README.md#a-zero-surplus-pair).
The same holds for $x$–$y$ when $g=1$. This uses only the
indicated surplus, since a longer suffix would produce a
maximizing path via that port and violate the second-edge
bound. With an arm of excess one and the corresponding
surplus one, an avoiding suffix has length $d$ immediately
by concatenation.

## Both arms geodesic

Suppose some pair has $A=a,B=b$, with $f+g\le3$.
Take $a\ge b$. If $d\le2$ there are no outside components
by (2). Every vertex other than $z$ needs an extra incidence
and all are cross chords, with $|i-j|\le1$ by geodesicity.
The chord $X_1Y_1$ is forced since indices $1,2$ would
close a 4-cycle at $z$. Unless both arms end at one,
one of them reaches index two, say $X$. Now $X_2Y_2$
would close a square, so $X_2Y_3$ is forced, requiring
$Y_2$ and then $Y_2X_3$. These last two chords also give
a square. Both arms ending at one would require the bare
triangle.

Thus $d\ge3$. By the [forced configuration](README.md#when-the-second-edge-is-forced)
we have $d+a-b\le4$, $a\ge4$ and a two-vertex component
$r,s$ with
$$
              x-r-s-X_{a-3},\qquad rY_j,sY_j,\qquad
                       a-2\le j\le b+2-d .
$$
The argument there excluding $a=4$ applies verbatim, since
it uses just the two geodesic arms, degree bounds and the
4- and 8-cycle exclusions. Hence $a\ge5$ and
$a+b-d\ge2a-4\ge6$. Neither $f$ nor $g$ can be zero, by
the zero-surplus inequality (2) of the companion note.
The two $x$–$y$ suffixes through $r$ or through $r,s$
have different lengths, so $g\ge2$. Thus $f=1,g=2$.
At $y$ the forced configuration is impossible by the exact
suffix observation, so $d+b-a\le2$. Together these bounds
force $d=3,a=b+1,j=b-1$.

Take any cross link from $X_{a-1}$ to $Y_h$ of length $c$.
It must exist since there are no chords within one arm and
any outside component meets both. Its interior misses $r,s$
since their component has no contact at $X_{a-1}$.
Continue to $Y_{b-1}$, giving length $p=c+|h-(b-1)|\le5$
by (1). The existing routes from $X_{a-1}$ to $Y_{b-1}$
via $x,r$, via $x,r,s$, or via $X_{a-3},s,r$ have
lengths three, four and five. Each avoids the new route
internally. Thus $p$ cannot be one, three, four or five.
If $p=2$ and $c=1$, then $h=b$ gives $d\le2$ or
$h=b-2$ contradicts geodesicity of $X$.

In the remaining case $c=2,h=b-1$. The component supplying
this link contacts $Y$ only at $Y_{b-1}$, since every link
through it must have $p=2$. Every link from $X_{a-1}$
through it to $Y_{b-1}$ has length two. These contacts
must have the same unique neighbor in the component,
since different neighbors can be joined within it.
There is precisely one further contact, on $X$.
Deleting that contact and the unique neighbor disconnects
any remaining part of the component from the added center.
Hence the component is a singleton, giving a two-edge
detour between its two $X$ contacts, also impossible.

## All three surpluses equal one

If any surplus were zero, both arms for that pair would
be geodesic. Consequently all surpluses equal one, and
**every** longest passage through the third port has one
geodesic arm and one of excess one. Name them so $A=a$,
$B=b+1$. In particular $f=g=1$.

Write the sorted three port distances as $u\le v\le w$.
We claim that either
$$
            u\le3,\quad u+w-v\le3 ,
      \qquad\text{or}\qquad u=v=w\in\{4,5\}.
$$
First take $d=w$. If $a+d-b\le3$ the first bound holds
since $a\ge u$ and $b\le v$. Otherwise the forced
configuration at $x$ applies with $a\ge4$. The two
$x$–$y$ suffixes via $r$ and $r,s$ must have lengths
$d,d+1$ since the $X$ arm is geodesic. Thus their contact
on $Y$ is at $j=b+3-d\le3$. We have $j\ge a-2$.
The two cycles via $z$ have lengths $a+j+2,a+j+3$,
excluding $a+j=5,6$. Hence $j=3$, $a\in\{4,5\}$ and
$b=d$, giving $v=w$. Now take $d=u$ with $a=b=w$.
Again the forced configuration at $x$ supplies different
suffixes, so $2w-u\le5$ by the exact suffix observation.
This gives precisely the second case.

## The large-arm reduction

Use $d=u\le3$, so $|a-b|\le\min(d,3-d)$. Suppose
$\min(a,b)\ge6$. We show a contradiction. For $d=1$,
(2) excludes outside components and $xy$ is an edge.
Any interior cross chord at $X_1$ can be used in either
direction, ending by $xy$ on reaching the opposite port.
The bounds $D_{zx}=b+2,D_{zy}=a+2$ would require
$i+1-j\le0$ and $j+1-i\le1$, impossible.

Take $d=2$ or $3$. By (2) any outside component requires
$d=3$, $a=b$, and equality in (2). It has two contacts
on $Y$ and just one on $X$ since the geodesic arm
would give the stronger lower bound $l+2$ for the
two-link sum. Their spacing on $Y$ is three. From (1)
the two links from $X_i$ through this component each
have length two in a tree on the three contacts, with
$Y$ indices precisely $i-1,i+2$. Indeed the sum is
at most four, and applying (1) with $c=2$ bounds the
indices between $i-1$ and $i+2$. In particular $x$
has no such component.

The extra edge of $x$ is a cross chord. The suffix
along $Y$ from that chord to $y$ gives total length
$d$ starting at $x$, by $a+b-d\ge6$. Thus this chord
goes to $Y_{b+2-d}$. If $y$ has an extra cross link
to $X$, use it followed by $X$ to $x$. This suffix
also has length $d$, as its preceding arm has excess
one. Its $X$ contact is at index at least $a+1-d$.

Otherwise $y$ has a chord to $Y_{b-1}$, giving a
geodesic $Y'$ by skipping $Y_b$. The latter vertex
requires an extra edge. It cannot go to $Y_{b-2}$,
which would give a 4-cycle with the first chord.
It must therefore supply a cross link to $X$.
The suffix from $y$ via $Y_b$ and this link to $X$
and then to $x$ avoids $Y'$ except at $y$, hence
has length $d$. Its $X$ contact is at index at least
$a+2-d$.

Now take $i=1,2$. Each $X_i$ has a cross link to
some $Y_j$. For $c\ge2$, (1) gives $j\le i+2\le4$,
since $b-a+d\le3$. For a chord the same bound follows
from $j-1\le d_F(z,Y_j)\le i+1$ because $Y$ has excess one.
Use this link
in either direction after the prefix on the starting
arm, go on to the opposite port, and append the above
suffix to the other port. Use the original $Y$ in the
first case and $Y'$ in the second. These are simple
paths. Indeed both suffix contacts are strictly past
the relevant prefix, since $b+2-d\ge5$ and
$a+1-d\ge4$. A component used by the early link
cannot also supply the late one, since it has just
one $X$ contact. When using $Y'$ the suffix back from
$y$ goes through the omitted $Y_b$.

Let $b+\lambda$ denote the length of the arm used
on the $Y$ side. The two upper bounds now give
$$
                  i+c-j\le1-\lambda,\qquad j+c-i\le1 .
$$
Thus $\lambda=0,c=1,i=j$. This forces the two
aligned chords at $i=1,2$, a 4-cycle.

## The finite check

It remains to check $d=u\le3$ with $\min(a,b)\le5$
and $|a-b|\le\min(d,3-d)$, and the two all-equal
cases. If $d=1$ both other distances are at least two,
since otherwise the centered completion is separated
by deleting two ports unless $F$ is the bare triangle.

The checker starts with just $X,Y$, identifying their
common start $z$. At each still unsatisfied arm vertex
other than $z$ it requires one additional incidence.
Every such incidence in the graph is witnessed by one
of the following.

* A cross chord, or a chord of span two on $Y$.
* A component with two contacts on one arm and one or two
  on the other. Keep only a minimal subtree in the component
  with its incident edges joining **all** its contacts as
  leaves, choosing one incident edge at each contact.

For three leaves this is a subdivided star. For four
leaves it has one branching vertex, or two joined by
a positive path with two leaves at each. All three
partitions into pairs are tested. Each arm and any
central path has length at most $d$, since it lies
on a cross link and (1) gives $2c\le2d+1$. Same-arm
tree lengths must be between the spacing minus the
arm excess and the spacing. All cross-link lengths
must obey (1). The checker permits degree-two vertices
inside the witness trees and imposes no degree ceiling
on internal arm vertices. It does enforce degree at
most two at $x,y$.

Every graph tested is a partial union of these witnesses,
using fresh interiors. As soon as a 4- or 8-cycle occurs
or a simple port path lies outside its allowed range the
partial union is rejected. All these failures persist
when taking a larger union. The cycle check may start
at the least numbered arm vertex on the cycle, since
all added vertices have higher numbers and a cycle
cannot lie wholly in the added forest. The path check
uses all three ports as starts. It continues through
an intermediate port as well.

If a real graph existed, first fix one tree per component.
Whenever the checker chooses a still unsatisfied vertex,
one of the fixed witnesses there can be added. It has
not been used earlier because it would already have
provided that vertex's extra incidence. Its addition
therefore uses fresh interiors and passes every test.
This would continue until every arm vertex was satisfied.
There is no need to bound the order of the unused parts
of the components or to assert that an accepting partial
union would itself be a valid graph.

Run this command from the repository root.

```
python3 -I research/boundary045/average/check_strict.py
```

The [replay output](strict.txt) gives the number of
individually retained witnesses and the number of recursive
calls for each of 29 parameter triples. None reaches the
state with all required incidences. Thus equality in the
averaging theorem is impossible.
