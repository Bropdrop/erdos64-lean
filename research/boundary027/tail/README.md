# One contact can support a long chain

Use the [ten-cycle hypotheses](../README.md) with **at least
three** shared positions at every face. In the signed intersection
graph $H$ let $C$ be a shortest balanced cycle, of length $m\ge9$.
Write $D=\lceil m/2\rceil-2$ and $h=\lfloor m/2\rfloor$.
We prove that the host has a dyadic simple cycle.

Switch the coloring on individual faces so every edge of $C$ has
label zero. This is possible by balance and leaves all cycle sums
unchanged. Call a path negative if its label sum is odd.
Any nontrivial external path of length $r$ between vertices of
$C$, internally off $C$ and using no edges of $C$, must be negative
if $r+h<m$. Close along a shortest arc. We use the same rule
when its ends coincide and it is itself a simple cycle.

## Obtaining the first contact

There is at most one chord by the
[two-shortcut argument](../../boundary026/README.md#a-signed-circuit-in-the-intersection-graph).
It uses only balance and minimality for $m>4$. No outside vertex
has three neighbors on $C$. Three edges to $C$ would have pairwise
different labels by the negative path rule with $r=2$.

Choose a face $u$ on $C$ away from the chord ends. It has an
outside neighbor $z_1$. In the [single-arc lift](../README.md)
fix the option at $u$ containing the edge shared with $z_1$.
If $z_1$ meets another face $v$ on $C$, fix the option at $v$
avoiding their shared edge and both endpoints. Protect one chord
end other than $v$ by fixing the option avoiding its chord edge.
These requirements involve at most three distinct positions.
Pad to three with arbitrary fixed options. The resulting lift is
simple and meets $z_1$ precisely in the prescribed edge and its
endpoints. At $m=14$ we will instead protect just one chord end,
or fix one arbitrary position if there is no chord, and use no
detours.

## Extending the contact

We can take a path $z_1,\ldots,z_D$ off $C$ with no extra edges
among its vertices and no further contacts with $C$ after $z_1$.
Each initial segment of size $q$ permits $q$ successive increases
of eight. Replace the first prescribed edge by the other nine
edges on $z_1$, then replace the shared edge with $z_2$, and so
on. The edge needed for the next step lies on the new path,
since it is distinct from the one just removed. Each replacement
has fresh interior, by the intersection hypotheses and the
absence of unwanted contacts. This proves simplicity throughout.

Suppose a longest such path has size $k<D$. At $k=1$ with two
contacts to $C$, there is a neighbor off $C$ by minimum degree.
It cannot itself touch $C$. Otherwise we have three legs from
$z_1$ to $C$ of lengths $1,1,2$. Any pair together is negative,
even if two ends agree, which is impossible for three binary
sums. Thus in all remaining cases the tip $z_k$ has at least
two neighbors other than its predecessor, all outside the path
and $C$. For $k=1$ the predecessor is its unique contact on $C$.

Each of these neighbors must attach again, to $C$ or to some
$z_i$ with $1\le i<k$. We record two exclusions.

* Two different neighbors cannot reattach to $C$. Their two
  legs of length two and the return along the path of length
  $k$ to the original contact on $C$ give three pairwise
  negative sums, since $\max(4,k+2)+h<m$.
* Two different neighbors cannot reattach to earlier path
  vertices. Their two routes of length two from the tip,
  together with the path from the earlier attachment to the
  tip, give a theta on at most $k-1+4<m$ edges. If their
  targets differ, the other branch vertex is the later target.
  A theta contains a balanced cycle.

There must therefore be exactly two such neighbors. One, $w$,
meets an earlier $z_i$, and the other, $p$, meets $C$ at
$\alpha$. Neither neighbor can perform both roles. In
particular $k\ge2$. Let $r$ be the original contact on $C$.
The path from $r$ along the chain and through $p$ to $\alpha$
is negative. Replacing $z_i,\ldots,z_k$ by $z_i,w,z_k$ changes
the sign, since the resulting small circuit of length $k-i+2$
is unbalanced. Thus the new path is positive. Minimality gives
$$
 m\le i+4+\operatorname{dist}_C(r,\alpha)
    \le k+3+h\le m .
$$
In particular $i=k-1$, and $\alpha$ is at maximum distance
$h$ from $r$. The same reasoning applies to every contact of
$w$ with the earlier path, so it meets only $z_{k-1}$ there.

Now **exchange the tip with $w$**. This is another admissible
path of maximum size. The old tip reattaches to $z_{k-1}$.
Thus $w$ has another neighbor $p'$ contacting $C$ at $\beta$,
also at distance $h$ from $r$. We have $p'\ne p$, since otherwise
two triangles on the edge $wz_k$ would form a theta of five
edges. The two negative paths from $r$ through the respective
tips to $\alpha,\beta$ have a common prefix to $z_{k-1}$.
Removing it gives a positive path
$$
             \alpha,p,z_k,z_{k-1},w,p',\beta .
$$
The two farthest positions from $r$ coincide or are adjacent.
Closing this path therefore gives a balanced cycle of length
six or seven, a contradiction. This proves the extension bound.

## Finding the starting length

It suffices to find an attainable $L$ divisible by eight with
$P-L\le8D$, where $P$ is the least power of two at least $L$.
We can then take exactly $(P-L)/8$ replacements.

### Orders 9 through 34

[The finite check](check.py) permits **any** three fixed face
choices except that at order fourteen any one fixed choice gives
a direct hit. Rotate to start at a fixed position and call each
fixed choice zero, absorbing any relabeling into the two
incident junction bits. Temporarily give each fixed arc length
zero. For a prefix, two bitsets encode all lengths ending in
choices zero and one. Start at $(1,0)$, just length zero in the
first set. With join bit zero the next sets before adding arc
lengths are $A\cup(B+1)$ and $(A+1)\cup B$. With join bit one
swap the inputs. Add $d,8-d$ for $d=1,3$ at a free position,
or keep just the first set unchanged at a fixed one. Track the
number of additional fixed positions. Equal states in the same
layer have identical continuations, so deduplication loses none.
Close to the fixed start with either join bit.

Adding back the fixed lengths translates the entire closed set
by a single odd number between $f$ and $7f$ for $f=1$ or $3$.
All lengths have the same parity before translation and all
actual lifts are even. The check tests every relevant set at
every allowed translation for a suitable $L$. The method does
not require a particular spacing between the fixed positions.

### Orders at least 35

The three fixed positions leave a run of at least eight free
faces. Use the [four-switch lemma](../../../Erdos64/DecagonSwitch.lean)
on either half of that block. For a low starting length, make
every other free choice short. A short arc has length
$3-2\delta$ and a long arc $5+2\delta$, with $\delta$ equal
to one for type $d=1$ and zero otherwise. Freeze the half
having the larger sum of $\delta$ at short, and use four
switches in the other half to enforce $8\mid L$. This is
possible because the total is even, and the four chosen arcs
and their five joins can realize every residue of the required
parity. The eight arcs sum to at most $32$. Reversing the
strategy, freeze that same half at long and take all other
free arcs long outside the block. The eight arcs then sum
to at least $32$ by the same calculation, also implied by
`Erdos64.decagon_eight`. Thus we obtain two multiples of eight
$$
 L_s\le 3(m-11)+21+32+m=4m+20,\qquad
 L_\ell\ge 5(m-11)+3+32=5m-20 .
$$

Let $P$ be the next power at or above $L_s$. If $P-L_s>8D$,
then $P-L_s\ge4m-8$ since it is a multiple of eight. Therefore
$$
           4m-8<P/2\le L_s-8\le4m+12.
$$
Since $m\ge35$, the power $P/2$ is at least $256$ and $m\ge61$.
If $L_\ell\le P$, we have
$P-L_\ell\le3m+44\le4m-16\le8D$.
Otherwise pass from the low choice to the high one by changing
one free position outside the eight at a time and resetting the
block to maintain divisibility by eight. Include a final reset
to the high block if needed. A step changes at most nine arcs,
each single change altering length by at most eight including its
two joins. Just before first exceeding $P$ we are within $72$
of it from below, well within $8D$. This supplies the desired
length in every case.
