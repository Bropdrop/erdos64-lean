# Disjoint spans with no uniform length cutoff

Use a terminal path or cycle $P$ as in the
[ordered theorem](README.md), longest **of its parity**, and
write $n=|V(P)|$. For this attainment result assume only
four-cycle exclusion. Use a family of pairwise disjoint
closed intervals in its linear order. In each interval take
a separate connected set off $P$ with three designated
contacts in the interval. The sets must be pairwise
disjoint. For a nonsingleton use the hypotheses of the
[four-detour theorem](FOUR.md) on that set and its three
contacts. For a singleton require the three contact edges.
Thus the contacts may for instance be all attachments of
a component in a 3-connected graph. The interval lengths
may be arbitrarily unequal.

In each interval allow the unchanged segment and all choices
bypassing the segment between any two of the three contacts by
a simple path through the designated set. Count savings in
edges, relative to the unchanged segment. Discard at most one
interval to leave all savings nonnegative, as justified below.
Let $m$ be the remaining count, and $s_i$ the largest saving
in interval $i$.

**Theorem.** Suppose $m\ge20\sqrt n$ and put
$b=\lceil 2n/m\rceil$. Separate off just the indices with
$s_i>m/8$. This leaves fewer than $8n/m$ exceptional indices.
For some $g\in\{1,2\}$ let $M$ be the largest attainable
multiple of $g$ in total savings from the nonexceptional
indices. There is an entire run of attainable multiples of
$g$ from $L$ to $U$ with
$$
           0\le L\le b^2,\qquad
           U\ge M-b^2,\qquad U-L\ge m/4.                    \tag{1}
$$
Moreover **the same run** can be shifted by every attainable
sum of savings of the exceptional indices, including every
subset sum of their maxima. All choices give simple paths
or cycles.

For the cycle put $D=|E(P)|$. For a terminal path one may
add any fixed simple return meeting all used supports only
at the two terminals and using no edge of $P$ or of the
detours, and include its length in $D$. In either case a
simple dyadic cycle is forced whenever for some $k\ge2$
and some available exceptional sum $q$,
$$
                    L\le D-q-2^k\le U,\qquad g\mid D-q.      \tag{2}
$$
If all $s_i\le m/8$ there is no exceptional list. In
particular, at positive density $m=\Omega(n)$ the loss
at both ends in (1) is bounded, with only boundedly many
exceptional intervals even for unbounded lengths and
degrees. Condition (2) still tests the location of a run,
since its width alone need not force a hit.

## Local options and parity

The interior of each detour is outside $P$, and the designated
sets and intervals are disjoint. Replacing any chosen segments
therefore preserves simplicity with the same ends or with
closure by the unchanged opening edge. A strictly lengthening
choice must change parity by maximality. Hence at most one
interval admits such a choice, since two would lengthen
$P$ preserving parity. Discard that interval if present.

In a nonsingleton the local savings have gcd dividing two.
Indeed (1) of the four-detour theorem holds with signs
reversed for savings since the replaced spacings cancel
by endpoint balance. For a singleton, write the ordered
contacts $x<y<z$ in position coordinates. The saving on
$[x,z]$ minus the two savings on $[x,y],[y,z]$ is two,
since each detour costs two. These signed identities test
the gcd and do not require using intersecting detours
simultaneously. Each remaining local spectrum thus has
positive maximum $s_i$ and gcd one or two.

## Building the run

The maxima sum to at most $n$ by disjoint spans. This bounds
the exceptional count and ensures that at least $m/2$ spectra
have maximum at most $b$. We have
$$
                   b\le m/200+1\le m/16
$$
since $m\ge20\sqrt n$ and $m\ge20$. Select $b$ of these
small spectra with a common gcd $g$. Divide them by $g$.
They contain zero, have gcd one and have maximum at most
$b$. The [sumset theorem](../../boundary035/sumset/README.md)
gives $b+1$ consecutive sums. Restoring units gives a run
of step $g$ with endpoints $L,U_0$ between zero and the sum
of the selected maxima, which is at most $b^2$. Its width
is $gb$.

From the other nonexceptional spectra choose values with
largest possible sum divisible by $g$. Together with the
selected maxima this gives exactly $M$, since those maxima
are multiples of $g$. At least $m/2-b$ small spectra remain,
each having positive maximum. For $g=1$ use all maxima.
For $g=2$ at most one maximum needs reducing. Indeed, if
their sum is odd, any feasible solution reduces at least one
by an odd amount. The smallest odd reduction available at
any one spectrum suffices and is optimal. One exists since
an odd maximum can be replaced by zero.

Use the chosen values as optional increments. For $g=2$
pair odd values to keep increments even. Do so first among
the remaining small spectra, pairing a leftover odd value
with a larger-spectrum one if necessary. Skip initially
this last mixed pair. All increments consisting solely of
small-spectrum values are at most $gb$ and extend the run
by their full size. Indeed a run and its translate by a
multiple of $g$ no larger than its width touch or overlap.
The total already added is at least $m/2-b-2$, allowing
one reduced value and one leftover. The width is now at
least $gb+m/2-b-2\ge m/4$. Each remaining increment is at
most $2(m/8)$ and hence extends the run in full. Thus the
upper endpoint is
$$
          U=U_0+M-\sum_{\text{selected }i}s_i\ \ge\ M-b^2.
$$
No exceptional spectrum was used. Independence gives
all the shifts and hence (2).
