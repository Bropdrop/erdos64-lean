# The order of all cuts beyond a fixed shore

In the [local limit](LIMIT.md) there is a precise description
of the choices of layers. Fix one shore $A$ containing all
starts of four vertex-disjoint
rays. Use the four ray tails in the exterior of $A$. Each
tail vertex has exactly one incident edge outside the rays.
No such edge can cross the cut of $A$.

Every component off the rays is finite. An infinite component
would have a ray by local finiteness, giving a fifth disjoint
one. In the exterior, take the following connected subgraphs.

* Each component off the tails together with all its incident
  edges to the tails and their tail endpoints.
* Each nonray edge between tail vertices, with its endpoints.

Call their tail vertices contacts. The subgraphs partition all
exterior sites, since each contact has exactly one nonray edge
and every component touches a tail. Give one subgraph precedence
over another if a contact of the former occurs strictly before
a contact of the latter on the same tail. Take transitive
closure, identifying mutually reachable subgraphs into classes,
ordered by this reachability.

**Description.** Shores containing $A$ correspond exactly to the
finite downward-closed sets of classes. Every class is finite
with finitely many predecessors. Its sites form a connected
induced graph meeting each tail it uses in an interval. It
uses two, three or four tails and has respectively four,
six or eight outgoing edges. The partial order has width at
most two. Incomparable classes necessarily use complementary
pairs of tails.

Indeed every shore through $A$ takes a prefix of each tail.
Its four outgoing edges belong to the rays, so it takes
each of the indicated subgraphs wholly or not at all, and
the set taken is closed under precedence. Since the exhausting
shores eventually contain any site, every class and all its
predecessors together have finite order. Conversely any finite
downward-closed selection takes prefixes, hence adding its
sites to $A$ gives a set with just four outgoing edges. This
is a shore.

If two contacts in a class bracket another contact along a
tail then that contact is in the same class by reachability.
The intervals therefore have no gaps. Every direct precedence
within a class connects the corresponding subgraphs by a
tail segment inside the class, proving connectivity. The only
outgoing edges are the two ends of each occupied interval,
so occupation of only one tail would contradict the lower
bound of three on finite cuts. Classes sharing a tail are
comparable. As each needs at least two tails, this proves
the width and complement assertions. The elementary steps in
any order respecting precedence thus have bounded boundary
even though their **orders** need not be bounded.
