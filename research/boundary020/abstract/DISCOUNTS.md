# Variable link lengths

The [three-turn theorem](README.md) still holds with the following
change to the total. Give each edge $e$ a real number $b_e$,
$-3/2<b_e<3/2$. Require for every simple cycle $Z$ that
$$
                       b(Z)=\sum_{e\in Z} b_e\in3\mathbb N,
$$
including zero. Also require $b(Z\cap Z')\in3\mathbb Z$ whenever
two simple cycles have a simple cycle as their symmetric difference.
The intersection sum is over common edges. This second condition
is automatic for integer $b_e$, since twice the common sum is
the sum of the two cycle values minus the value on their symmetric
difference. Subtract $b(Z)$ from the sum of the turn choices.
Some simple cycle has such an adjusted sum a power of two at
least four.

For the graph application write $w=2$ for a five-position block
and $w=1$ for a seven-position block. For a link of length $l_e$
between $u,v$ set
$$
                   b_e=\tfrac12(w_u+w_v)-l_e/a .
$$
Then $a$ times the adjusted sum is exactly the length of the
simple lifted cycle. In particular for $a=1$ all link lengths
one and two satisfy the individual bounds. The condition on each
ring reduces to
$$
    \#\{\text{direct links}\}-\#\{\text{seven-position blocks}\}
                  \in3\mathbb N.
$$
For this application the common-edge condition holds if each common
path in such a comparison has endpoints of the same block type. Then
the path value is integral, and the same doubling argument applies.
In the all-pentagon case this recovers the mixed-length version
of [packet 019](../../boundary019/plain/README.md).

## Weighted arithmetic

Keep the proof and notation of the [unadjusted result](README.md).
For each ring of order $m\ge3$ put $n=m-b(Z)/3$, an integer
with $m/2<n\le m$. Compute offsets as before, now from $3n$.
For the first power $P$ strictly above $3n$, the desired offset
$d=P-3n$ is positive, at most $3n-2\le3m-2$, and not divisible
by three. Consequently the previous necessary failure conditions
hold **with $n$ in place of $m$**, with one possible exception.

Indeed $F$ always succeeds, while $W$ or $FF$ failure still needs
$P=3n+1$ and hence $n\equiv5\pmod{16}$, since $n\ge2$.
For $FW$, missing offset $3m-2$ requires $m=n$, already covered.
Missing offset 2 gives $P=3n+2$, forcing $n\equiv10\pmod{16}$
unless $P=8$ and $n=2$. This last case is the exception. The
$FFW$ calculation works for $m\ge4$, and the $FWW$ calculation
for $m\ge4$ and even $n$ since $d$ is then even. At $m=3$ we
have $n=3$ as before or $n=2$. When $n=2$, use offset 2 for
$FFW$ and offset 10 for $FWW$, giving 8 and 16 respectively.

## Cancellation and ordering

For two cycles whose symmetric difference is a simple cycle their
weighted orders $n$ sum to the weighted order of their symmetric
difference plus twice the weight of the common edges. The latter
weight is an integer by hypothesis, since we weight an edge by
$1-b_e/3$. In particular the three weighted orders have even sum.
An intersection consisting of one edge has weight one by the
strict bounds on $b_e$.

Use the three separate closures and three comparisons from the
original proof. The exceptional $FW$ possibility $n=2$ requires
$m=3$ and $b(Z)=3$. This is impossible on a comparison triangle.
Indeed the intersections of that triangle with the two other
comparisons partition its three edges into two nonempty parts,
since the three comparisons cancel modulo two, are distinct
and each is a simple cycle. Both intersection sums are multiples
of three, and each is strictly between $-3$ and $3$.

The same parity reasoning as before leaves one $W$ status at
a latest target. In particular two $W$ statuses with different
targets would have a comparison of even weighted order, since
the two separate closures have that comparison as their
symmetric difference. Use $n_{AB},n_{AC},n_{BC}$ for the
weighted comparison orders and retain the **original** target
ordering on the prefix.

* If $C$ has status $W$, relabel $A,B$ so $A$ has the later
  target of the two. The comparisons $AB,AC$ share only the
  edge from $x$ to the target of $A$. Hence
  $n_{BC}-n_{AC}=n_{AB}-2\equiv3\pmod{16}$, impossible for
  the two residues from $S=\{3,5,10,11\}$.
* If $A$ has status $W$ and $d_C\ge d_B$, the comparisons
  $AB,BC$ share only the edge from $x$ to the target of $B$.
  Thus $n_{AC}-n_{AB}=n_{BC}-2\equiv3\pmod{16}$, impossible.
* If $A$ has status $W$ and $d_C=d_A$, the $AC$ cycle has
  three or four edges. Hence $2\le n_{AC}\le4$, which forces
  $n_{AC}=3$ by $S$. The comparisons $AB,AC$ share only
  the edge from $x$ to the target of $A$. Thus
  $n_{AB}=n_{BC}-n_{AC}+2\equiv4\pmod{16}$, impossible.

The sole remaining ordering permits the same seventh cycle with
turns $FFW$, which succeeds under the weighted arithmetic too.
This proves the extension.
