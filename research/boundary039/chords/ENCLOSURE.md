# Adjusting at every central position

Take the segment of positions $0,\ldots,20a$, $a\ge5$, with
a collection of chords of span at most $a$. Assume this graph
is simple and contains no four- or eight-cycle. An active
position is incident with a chord, the others inactive. Suppose
that in $[a,19a]$ there are **no two inactive positions at
distance two**. Write $g$ for the gcd of savings from $20a$
over all simple traversals between the ends of the segment.

**Lemma.** We have $g\in\{1,2,3,6\}$. If $3\mid g$, then

1. every position in $[4a,16a]$ lies strictly inside the span
   of a chord, and
2. at any $y\in[6a,14a]$, consider the length changes from
   the original routes for two types of simple paths, from
   $y$ to $20a$ and from $0$ to $y$. Use one choice of each
   type in **separate copies** of the block. The sums of the
   two changes attain $0,2,4$ modulo $g$.

In the second conclusion, only a bounded list of patterns
of available residues in the two roles matters. Hence two
different blocks, each with a possibly different central
position, suffice whenever these patterns agree.

No three consecutive inner positions are inactive. The
[first-transition and modulus-four arguments](../../boundary037/order/CLASSIFY.md#crossings-and-the-first-transition)
give $g\in\{1,2,3,6\}$. Indeed, a central chord exists, so
$g>0$. If $g\ge3$, the transition gap is at most three,
strictly less than every chord span. Crossing shows that $g$
divides twice this gap, and four is excluded by the distance-two
assumption.

Assume henceforth $3\mid g$. Each chord span is $1\bmod3$,
thus at least four. Span seven is excluded by an eight-cycle.
For any crossing pair of chords $i,k$ and $j,l$ with
$i<j<k<l$ we have
$$
                              k-j\equiv0\pmod3.                 \tag{1}
$$
This is the same crossing identity as above.

## Starting from an unenclosed position

Call a chord's left endpoint a start and its right endpoint an
end. Suppose $u\in[4a,16a]$ is not strictly enclosed by any
chord. Take the first end $y>u$. Such an end exists within
$a+3$ steps, since one of $u+1,u+2,u+3$ is active. Every chord
ending at $y$ starts at or after $u$, so $y\ge u+4$.
All positions considered below between $u$ and $y+a$ are in
$[a,19a]$.

We show that $y$ and all subsequent ends up through $y+a$
have the following local structure. For each such end $v$,

* $v-2,v-1$ are inactive;
* there is a chord $v-4,v$;
* $v-3$ starts a chord reaching at least $v+7$.

For $v=y$, neither $v-1$ nor $v-2$ can start a chord, by (1)
and the minimum span. Neither is an end. Thus $v-3,v-4$
are active by distance two, and must be starts except possibly
at $u$. A chord from $v-4$ must end at $v$ or beyond. In the
latter case if there were no chord $v-4,v$, the chord ending
at $v$ from earlier than $v-4$ would violate (1) at gap four.
If $v-4=u$ the required chord is already forced since the
chord ending at $v$ cannot start earlier. From $v-3$ a chord
of span four would give a four-cycle together with $v-4,v$
and the two unit gaps. The next possible span is ten.

Now suppose $v$ has the structure and $v'$ is the next end
in the tested range. Position $v+1$ cannot be an end. An
incoming chord from $v-3$ has just been excluded. An earlier
start gives a forbidden crossing at gap four with the long
chord from $v-3$. Hence $v+1$ is a start, by distance two
from $v-1$. No end at $v+2$ or $v+3$ is possible by (1)
with this start. Thus $v'\ge v+4$.

As before, $v'-1,v'-2$ are inactive, and $v'-3$ is a start.
If $v'>v+4$, $v'-4$ is a start too, so the proof of the chord
$v'-4,v'$ is the same as for the first end. If $v'=v+4$,
an incoming chord other than $v,v'$ has span at least ten.
It would cross the chord from $v-3$ at forbidden gap seven.
Thus $v'-4,v'$ again exists. This excludes span four from
$v'-3$ as before, proving the induction.

## An eight-cycle at the first long arrival used

Take an end $z$ of a chord from $x=y-3$. It satisfies
$y+7\le z\le y+a$. Let $w$ be the last end before $z$.
We have $w\ge y$ and $z-w\ge4$. If $z-w$ is four or five,
the long chord from $w-3$ starts strictly after $x$ and
ends beyond $z$. It crosses $x,z$ at gap seven or eight,
impossible. Thus $w\le z-6$.

Position $z-5$ is not an end. It cannot start a chord,
as a shorter chord would end strictly between $w$ and $z$,
span five is impossible and a longer chord would violate
(1) with $x,z$. Thus $z-7$ is active. It cannot be a start
if $w<z-7$, since then span four would put an end between
$w$ and $z$, span seven is excluded, and larger spans would
give a forbidden crossing at gap seven. So $w\ge z-7$.
Also $w\ne z-6$ since $w+1$ was shown active at every step
to the next end. We have proved $w=z-7$.

There is a chord $w-3,z$. This is immediate if $x=w-3$.
Otherwise $x<w-3$, and a long chord from $w-3$ must reach
$z$ but cannot pass it, by (1) at gap ten.

Both $w+1$ and $w+4=z-3$ have chords going beyond $z$.
For $w+1$ this uses the absence of an intervening end and
the impossibility of span six. These chords have the same
end $t$. To verify this, write $i=w+1$, $j=w+4$ and let
their ends be $p,q>z$. By (1), $i\equiv j\equiv z\bmod3$.
If $p<q$ the two chords cross at gap $p-j\equiv1\bmod3$.
If $p>q$, use the simple route
$$
                   x\to z\leadsto q\to j\leadsto i\to p
$$
where arrows use chords and the two runs follow the segment.
Its length is $3+(q-z)+(j-i)\equiv1\bmod3$, whereas
$p-x\equiv2\bmod3$. It extends by the original prefix and
suffix, contrary to $3\mid g$. This is the
[common-end argument](../../boundary037/order/SIX.md#the-only-possible-order-of-chord-ends).

The following is now a simple eight-cycle:
$$
           w,\ w+1,\ t,\ w+4,\ w+3,\ z,\ w-3,\ w-4,\ w .
$$
Here $w+3=z-4$, and both $z-4,z$ and $w-4,w$ are the
forced span-four chords. All eight vertices are distinct
since $t>z=w+7$. This contradiction proves enclosure.

## Correcting either residue at the endpoints

For $y\in[6a,14a]$ choose an inclusion-maximal chord span
$[x,z]$ strictly enclosing $y$. Put $s=y-x$. By going back
to $x$ and crossing to $z$, the first role changes by
$2s+1-(z-x)$. The second role can cross from $x$ to $z$
and go back to $y$, changing by $1+z-x-2s$.
For $g=6$ these are $2s$ and $2(1-s)$ modulo six. For $g=3$
the same formulas are valid modulo three. Thus for $g=3$
we need only the three residues modulo three.

If $s\equiv2\bmod3$, both changes are $4$ modulo six when
$g=6$, so taking either, both, or neither suffices. If
$s\equiv1\bmod3$ the first change gives two. Since $x$
lies in $[4a,16a]$, there is a chord $p,q$ strictly enclosing
$x$. Its end $q$ is strictly before $z$ by maximality. Thus
$q\equiv x\bmod3$ by (1), so $q\ne y$. If $y<q$, the
span $[p,q]$ gives the preceding case as $y-p\equiv2\bmod3$.
If $q<y$, start at $y$, go back to $q$, cross to $p$,
go forward to $x$ and cross to $z$. Continue forward.
This is simple since $p<x<q<y<z$. The change is
$$
                  2y-q+x-p+2-z\equiv 2s+2
$$
modulo six for $g=6$, using $3\mid q-x$ and both chord
spans $1\bmod6$. It gives the missing four. For
$s\equiv0\bmod3$ reverse the block, reducing to the
case $s\equiv1\bmod3$. All calculations work modulo three
for $g=3$.
