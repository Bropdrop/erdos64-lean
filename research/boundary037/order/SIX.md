# Excluding modulus six

Under the assumptions of the [local classification](CLASSIFY.md)
the gcd belongs to $\{1,2,3,4\}$. Here is a proof excluding
its last case, with no degree bound. We use both the available
chords and the required attachments to the excluded component
$Z$. Tree paths through $Z$ will only be used to contradict
maximality of the even cycle or produce a forbidden cycle.
They are never counted in the local spectrum.

## The only possible order of chord ends

Suppose the gcd is six and take the
[least-span chord](CLASSIFY.md#modulus-six) $h,j$ there.
Recall $j-h\ge13$ and $j-h\equiv1\pmod6$. Strictly inside
this chord, all R positions precede all L positions. They
are respectively congruent to $h,j$ modulo three, and
their available chords come from before $h$ or extend
beyond $j$, respectively.

Take any two inner R positions $r<s$ with incoming available
chords $p,r$ and $q,s$. Thus $p,q<h$ and
$p\equiv q\equiv h-1\pmod3$. If $p<q$, the two chords cross
and the crossing test forces $3\mid r-q$, impossible.
If $q<p$, take the replacement
$$
             q\longrightarrow s\leadsto r
                 \longrightarrow p\leadsto h
                 \longrightarrow j ,
$$
where single arrows are chords and the two runs are
backward and forward along the segment. This is simple
since $q<p<h<r<s<j$. With the original prefix and suffix
of the segment it is among the paths tested by the gcd.
Its length between $q,j$ is
$3+(s-r)+(h-p)\equiv1\pmod3$, but
$j-q\equiv2\pmod3$, again impossible. Hence $p=q$.

Thus if there are at least three inner R positions, the
first three share an origin. They are at $h+3,h+6,h+9$,
since they precede all inner L positions, have the specified
residue and no three consecutive positions are inactive.
The first and third, their common origin and the intervening
six-edge segment give an eight-cycle. So there are at most
two inner R positions, and by reversal at most two inner L.

There are at least twelve inner positions, at least one in
each consecutive triple active. Hence there are exactly
twelve, using also $j-h\equiv1\pmod6$. There are two of
each label. Subtract $h$ from all indices. The R positions
are $3,6$ and the L positions $7,10$. The four consecutive
pairs
$$
                    (1,2),\ (4,5),\ (8,9),\ (11,12)
$$
are all inactive and therefore attach to $Z$.

## The four pairs cannot coexist

In the augmented tree of $Z$ use the
[close-contact argument](EVEN.md#separating-close-contacts).
The four pair paths pass through a common vertex $v$.
The first leaves of the pairs are in distinct branches at
$v$, and the second leaves are in distinct branches as well.
Call the positive distances from $v$ to these leaves their
arm lengths.

The two arms of each pair have the same parity, since the
tree path between its consecutive contacts has even length.
For two pairs with starts three apart, the arm parities of
the pairs are opposite. Indeed the second contact of the
first and the first contact of the second are two apart.
Their tree distance cannot be even, since distance two gives
a four-cycle and greater even distance lengthens the longest
even cycle. Tree distance has the parity of the sum of the
two arms, even if they share a branch.

The two starts thus have odd tree distance. It is at most
three by maximality and equals the sum of their arm lengths
because their branches differ. The same holds for the two
ends. Hence one pair has both arms of length one and the
other both of length two. This applies to the first two
pairs and to the last two. Write the common length in each
pair in the displayed order.

* In $(1,2,1,2)$ or $(2,1,2,1)$ the pairs with arms of length
  one start seven apart. The earlier end and later start
  are six apart and both adjacent to $v$, giving an eight-cycle.
* In $(1,2,2,1)$ the starts $4,8$ have tree distance four,
  giving an eight-cycle with the four-edge segment.
* In $(2,1,1,2)$ the starts $1,11$ have tree distance four.
  The other path $1,0,13,12,11$ uses the selected chord
  and also has length four, giving an eight-cycle.

All the tree paths used here have interiors outside the
cycle. The contradictions exclude modulus six.
