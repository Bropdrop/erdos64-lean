# The radius-six spoke tests can hold on both single blocks

These controls use the notation of [SPOKES.md](SPOKES.md). They show
a limit of local tests, without the global deficit bound. Take the
following two base graphs and add the edges of the words on the right.

| Base | Extra words |
|---|---|
| xambyd54321cx | ab, m1, cE4, dF5, 2G3 |
| cxambyd, c12345d, c67890d | ab, 13, 2E7, 47, 80, mGHIJMG, HIKH, JMLJ |

For any prescribed integer R at least six the following construction
makes each graph 2-connected and ensures minimum degree three
everywhere within R of **either** terminal except at x,y. There are
no dyadic cycles and the power paths between the terminals are
precisely the original ones. Within six of **both** terminals, every
nonterminal noncontact v has links to both a,b or to both c,d.
Moreover **every** link from v to any contact has length two or six.
The controls have pairs of triangles and do not satisfy the global
deficit condition.

Call the nonterminal degree-two vertices of the base plus its extra
words roots. For each root add one child and then branch into two
children per vertex down to depth R+1 from the root. From each leaf
add one fresh path of length 3Q to a single common new hub, where Q
is a power of two exceeding $2(R+1)+30$. The graph is connected after
deleting the hub. After deleting a vertex in a tree or long path,
each separated branch can reach the hub, and the original core
can reach it via another root. After deleting a core vertex, each
remaining core component still has a root, checked directly below.
This proves 2-connectivity. Degree deficits other than x,y occur
only beyond radius R. The high vertices are independent.

A simple cycle using the hub or a path between core or tree vertices
via the hub traverses two full long paths. Its length lies between
6Q and $6Q+2(R+1)+24$, as it can use at most two tree branches
and the core has at most 25 vertices. Neither the length nor the
length plus two can be a power of two. A path leaving the core
and returning must use the hub, as must any cycle outside the core.
No length-six neighborhood is shortened by this addition.

The remaining checks are finite. For a root u and any descendant
at depth h, the distances to x and y are their distances to u plus h.
All contact paths to that descendant avoiding x,y and the hub have
the lengths of the corresponding root paths plus h. Thus the test
only needs the eligible core vertices and depths through
$6-\max(d(x,u),d(y,u))$. Run `python3 -I check_local.py`. It checks
all simple cycles and terminal paths of the cores, as well as the
stated degree, connectivity and link conditions. There are respectively
14 and 25 eligible vertices in the two full graphs. The existence
of many remote degree-two vertices prevents applying minimality or
the global reductions to either example.
