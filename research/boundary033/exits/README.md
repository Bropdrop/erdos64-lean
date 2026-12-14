# Four exits from each free mark on a wide path

Assume the [contact hypotheses](../../boundary032/README.md).
Thus all ten-cycles are faces of a finite simple cubic graph of
girth ten with no dyadic cycle. Every edge lies on one to three
faces and every vertex has a missing turn. In $H$ consecutive
faces meet in a three-edge path at which both are wide.

Use an entire path component of $H$ as a piece, including all its
internal contacts. At a face count its singleton runs, and at each
wide partnership count the central edge of the shared path once.
These are the potential marks. An internal link pairs two
singletons or a singleton and a center. Remove both from the list
for each such link. The remaining marks are **free**. Their ends
have degree two in the piece, and different marks have disjoint
ends, by the contact description.

**Exit theorem.** For every free entering mark there are at least
four distinct other free marks each lying with it on a simple cycle
of length 10, 14 or 18 in the piece. The cycles may differ.
A ten-cycle through the entering mark is always available.

In particular, for any two scheduled free marks at least three
distinct spare free marks can each be included on a simple route
between them avoiding their unused endpoints. The extra cost above
a shortest route is at most 15 edges before the two boundary joins.
These assertions are local. Different exit marks might lead to
the same exterior piece.

## A restriction at one end

Use indices $0,\ldots,n-1$ for the path faces $P_i$. For $n\ge5$
the end faces have one wide run and three singletons, the interior
faces two wide runs and one singleton. Write $B_i$ for the wide
contact between $P_{i-1}$ and $P_i$. Consider the full interior
spine
$$
B_1,P_1,B_2,P_2,\ldots,P_{n-2},B_{n-1}.
$$
Call a link with both endpoints here an interior link. Its face
hull consists of the faces traversed between its endpoints, including
face endpoints. By [nonoverlap](../../boundary032/spans/README.md)
and [separation](../../boundary032/returns/README.md), the hulls are
disjoint, contain at least five faces each, and have at least five
intervening faces between successive hulls. Every such return is
clean and unbalanced.

**End lemma.** If any of
$B_1,P_1,B_2,P_2,B_3$ ends an interior link, then no singleton of
$P_0$ links to any node of the interior spine.

Suppose otherwise. Let $C$ be the indicated interior link, whose
left endpoint is one of those five nodes by the size bound.
It is the first interior link. Let $A$ be the first link from a
singleton of $P_0$ to the spine, ordered by the rightmost face in
its hull. There are no ties by uniqueness of meetings. Write $a,c$
for the rightmost face indices of $A,C$. We have $a\ge4$ by
[the four-face result](../../boundary031/chains/four.md).
Use prefixes through $P_i$ including the contact $B_{i+1}$.
The links $A,C$ overlap along at least three incidence edges,
since the latest possible start is $B_3$ and the earliest possible
end is $P_4$.

First suppose $a\le c$. Until $P_c$ there is no complete interior
link, so there cannot be a second link from $P_0$ ending strictly
before $P_c$. Indeed the prefix at the second end would have
exactly two links with overlapping spans, contradicting
[the two-link theorem](../../boundary030/chains/README.md#internal-links-in-a-path).
If $a=c$, the same contradiction applies at $P_c$ since no other
link from $P_0$ can end there. If $a<c$, the fundamental circuit
of $A$ is clean and unbalanced. Cancel it with that of $C$.
This gives a balanced circuit with two one-edge joins. The two
remaining arms are clean, with no wide partnership between them
because the omitted common path has at least three edges.
There is at most one extra link, from $P_0$ ending at $P_c$ or
$B_{c+1}$. If visible it goes between the arms. The
[two-arm theorem](../../boundary032/parallel/README.md#a-balanced-circuit-with-two-one-edge-joins)
excludes this circuit. Both arms belong to the same component,
so the isolated-pair exception cannot occur.

It remains that $a>c$. The prefix through $P_a$ has outer link
$A$ and $r$ disjoint interior links, with $r\ge2$ by the two-link
theorem. The following argument extends the
[simultaneous cancellation proof](../../boundary032/spans/README.md)
to this one end face.

Use the outer circuit unchanged if balanced, or cancel the first
inner circuit if unbalanced. Write $j=0,1$ accordingly. This gives
a balanced circuit on $s$ faces with $k=j+1$ width-one joins and
$t=r-j$ unused links. Each cancellation removes between three
and $n_i-1$ faces for hull size $n_i$, since the common spine
subpath retains one or two face ends. The end face $P_0$ stays.
All unused links are internal to the degree-two portion and can
be protected by fixing a shorter arc at a singleton end there.
The only extra meetings are thereby avoided. In particular
$$
 s\ge1+5t+j+5(r-1)=10t+6j-4.
$$

For $t=1$, necessarily $k=2$ and $s\ge12$. The
[protected mask result](../../boundary032/parallel/README.md#finite-calculation)
and its large-order estimate apply. They need only one protection
and do not use the location of the extra contact relative to the
arms at these orders.

For $t\ge2$ a gap between two consecutive unused hulls gives five
free positions between full wide joins. Therefore we have all even
lengths between
$$
 L=2s+2r+7,\qquad U=5s-4t-5
$$
by the [five-position proof](../../boundary032/spans/README.md#five-free-positions).
The gap pattern on $P_0$ may differ, but this position is neither
in the reserved block nor protected. Its mean arc cost between widths
$u,v$ is still $(10-u-v)/2$, and a flip still costs at most eight.

For $t=2,3$ the interval contains 128 for $30\le s\le47$ and
spans a factor two for $s\ge47$. For $16\le s\le29$ use the
finite check below. For $t\ge4$ cancel also the cheaper pair
between the first two and last two remaining hulls. At least two
consecutive unused hulls remain and the new circuit is balanced.
The loss sum $D$ satisfies
$$
 6\le D\le (s-5t-j+16-5(r-1))/2
$$
by adding the losses of all four candidates and accounting for
the other hulls, gaps and retained faces. The new interval has
endpoints $L'=L-2D$ and $U'=U-5D+8$. Substitution gives
$U'-L=3s-5D-6t-2j-4>0$ and
$U-2L'=s-4t-4r-19+4D>0$. The two intervals therefore force a
dyadic cycle. This proves the end lemma.

## Counting free marks

A window of $q\le3$ consecutive faces has a simple boundary cycle
of length $4q+6$. Start with a face and replace the full common
three-edge path by the other seven edges of the next face at
each step. The first and third faces are disjoint. This boundary
uses all singletons of the window and the centers on its two outer
sides when present. Consequently any two free marks in a window
of at most three faces, including its outer centers, can be joined
on a common such cycle. Take the subinterval between their spine
positions, including any face endpoints. Two singletons on the
same face use that face.

For order one there are five marks. At orders two and three there
are seven and nine, respectively. None is consumed internally by
the intersection restrictions. At order four take a three-face
window containing the entering mark. At least seven of its eight
potential marks are free since only the two end faces can have
an extra meeting, on a singleton each.

At order five only the end faces can have an extra meeting, so
any three-face window with the entering mark has at least five
free marks. Suppose now $n\ge6$. Use the following facts.

* Any four consecutive faces are clean by the four-face result.
  Among the potential marks on three or four interior faces
  (including the two outer centers), at most one can end an
  interior link. Two endpoints of the same link would require
  at least five faces. Two distinct links would violate separation.
  On five interior faces at most two positions can be used by
  interior links, since three endpoints would require at least
  eight incidence steps on one hull as well as the intervening
  five faces to the next hull.
* On any clean window of interior faces, each end face uses its
  singletons on at most two of the window's marks by the
  [parallel link theorem](../../boundary032/parallel/README.md).
  If necessary trim off the face adjacent to the end face first.
  No such singleton can contact that adjacent face, which already
  meets its wide partner. This also excludes the two centers
  touching that adjacent face. On a nonclean five-face window
  there is a size-five return on the full interval. The
  [five-face exterior bound](../../boundary032/returns/README.md)
  gives at most one meeting per exterior face there.
* Two different singletons of an end face cannot link to two
  consecutive interior faces, one on each. This is the first
  triangle exclusion below. In applying it the two links must
  be distinct. One link to a center is allowed to meet both
  owners there.

We give the counts at the left end. Reverse the order for
the right end.

1. **Entering singleton of $P_0$.** The end window $P_0,P_1,P_2$
   has eight potential marks. Besides the three singletons of
   $P_0$ they are $B_1,P_1,B_2,P_2,B_3$, naming a face by its
   singleton. At most one of those five can be used by a singleton
   of the far end, by the triangle exclusion and uniqueness of
   meetings. None can be used by a singleton of $P_0$.
   At most two $P_0$ singletons are used since the entering
   mark is free. If two are used at least one links into the
   interior, so the end lemma makes the five positions unavailable
   to interior links. If at most one is used, allow one interior
   link endpoint. In either case at most three marks are lost.
2. **Entering $B_1$ or the singleton of $P_1$.** The window
   $P_1,P_2,P_3$ has seven positions, none used by a singleton
   of $P_0$. It can lose one endpoint of an interior link and
   at most two far-end contacts by singletons. If fewer than
   three positions are lost we are done. Otherwise the far end
   meets $P_1$ and $P_3$ separately, since it cannot meet
   successive interior faces at separate contacts. Its own
   center $B_{n-1}$ is free. Indeed the reversed end lemma
   rules out an interior link there. A singleton of $P_0$
   could not take this center if the far end also met $P_1$
   at $B_1$, since the end faces would meet twice. Nor can it
   if the meeting is at the singleton of $P_1$, by the second
   triangle exclusion below. The meeting cannot be at $B_2$,
   since then the far end would also meet $P_2$. Hence the
   far center gives an extra exit outside the seven positions.
   The union of $P_1$ and the far-end face has an 18-cycle
   through it and the entering mark, by removing their one
   common edge.
3. **Entering $B_2$, $B_3$ or the singleton of $P_2$.** All nine
   positions on $P_1,\ldots,P_4$ are in reach by windows of
   at most three faces. At most one is lost to an interior link,
   at most two to the far end, and at most one to $P_0$.
   The last assertion holds since only positions involving
   $P_4$ but none of $P_1,P_2,P_3$ can be used by $P_0$.
4. **Remaining positions.** For an entering singleton of $P_i$
   take $P_{i-2},\ldots,P_{i+2}$. For a center $B_i$ use the
   same five faces, or reflect the indexing so that all five
   are interior. Such a choice is possible once the two end
   cases on each side have been covered. Each position is
   reachable with the entering mark in a subwindow on at most
   three faces. Of the eleven positions at most two are lost
   to interior links and at most four to the end faces.

In each case there are at least five free marks including the
entrance. This proves the exit theorem.

## Routes and other pieces

Let $e,f$ be distinct scheduled free marks and start with any
shortest route from an endpoint of $e$ to one of $f$, avoiding
the unused endpoints. For any of the four local exits $h\ne f$
take a cycle $D$ of length at most 18 through $e,h$. If $f$ is
on $D$, use the component of $D-e-f$ containing $h$. It costs
at most 15 since each of the two components uses at least one
edge. Otherwise $D$ avoids both ends of $f$, since they have
degree two. Let $v$ be the last vertex of the route on $D$.
It is internal to the path $D-e$ because the route must start
along this path and avoids the other end. Follow the side of
$D-e$ from an end to $v$ that contains $h$, then use the old
suffix. The two parts meet only at $v$. This replaces at least
one edge by at most 16, giving the stated bound. The argument
does not require the same endpoint choices for different exits.

In a [link-free ring](../../boundary032/rings/README.md) any three
consecutive faces have seven free marks counting outer centers,
so the same boundaries work. In any of the
[triangle groups R, S, V, W, X](../../boundary030/short/README.md)
each constituent wide pair has five of its seven marks free
after the two triangle links. Any two of these five are on
one of the two ten-cycles or on the 14-cycle of the two long
rails. Thus every entrance has at least four such exits there
as well. The route argument applies unchanged.

## Finite checks

Run `python3 -B research/boundary033/exits/check.py`.
The two triangle tests concern three faces in cyclic order with
join widths $1,3,1$. No other identification is possible by
uniqueness of meetings. The [core checker](../../boundary029/small/README.md)
tests the union by tracing simple cycles from their least vertex.
Any cycle shorter than ten, of length 16 or 32, or an additional
ten-cycle, is impossible. Indeed every ten-cycle has a private
edge, so every ten-cycle in a union of faces belongs to that list.

* For two singleton links from an end face to consecutive
  interior faces, the end face has gaps $1,7$ or $3,5$ and
  the two other faces each have gaps $1,5$ or $2,4$ depending
  on whether a singleton or a center is used. Test all eight
  gap combinations and all eight twists.
* If the far-end face meets the first interior singleton at
  one of its own singletons and $P_0$ at its own wide center,
  its gaps are $2,6$ or $4,4$. The gaps on $P_0$ are $1,5$
  or $3,3$, and those on $P_1$ are $1,5$. Test all four gap
  combinations and all eight twists.

The routine `masks` uses the [protected recursion](../../boundary032/spans/README.md#independent-proof-without-separation)
with **every** positive split between widths $a,b$ of $10-a-b$,
except $2,2$ at two full wide runs. This allows the end face.
Rotate to one fixed shorter arc. Two masks indexed by the last
arc represent lengths by their set bits. Across width $a$ to
arcs $d,e$ send $x,y$ to
$((x\cup(y+a))+d,(y\cup(x+a))+e)$, also trying the order
$y,x$, with addition shifting lengths. For another protection
keep only the shorter option. Test both closing twists.
Componentwise supersets at equal initial and next widths and
equal counts of one-edge joins and protections can be dropped
because each continuation preserves inclusion. Every closed mask
is nonempty and of constant parity. With one or two width-one
joins and two or three protections, all even masks for 16 through
29 positions hit a forbidden length. A length ten is impossible
since the route uses private edges of different faces.
