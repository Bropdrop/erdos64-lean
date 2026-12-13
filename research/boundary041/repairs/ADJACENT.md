# Removing adjacent ports stops within eight steps

Use a [real region](README.md) $F$ in $H$. The arguments here
also work for the larger class of
[vertex-proper regions](../powers/SELECTION.md), using its
automatic 3-connectivity of the centered completion. Assume
$F$ is not a triangle. Its ports are its three degree-two
vertices, and it has no dyadic cycle.

**Theorem.** If two ports are adjacent, delete those two
vertices. The remaining graph is again a nontriangle real
region. After at most **eight** such deletions the three
ports are independent, so this costs at most sixteen
vertices. No degree bound or size hypothesis is needed.

In addition, suppose $F$ has adjacent ports $p,q$ and that
$|F|+1<|K|$ for the corresponding selected graph of the
[comparison](README.md) or the
[larger selection](../powers/SELECTION.md). Its simple
$p$–$q$ path lengths **other than one** then include
$$
                         P,\quad Q+1,\quad R+2,\quad S-2       \tag{1}
$$
for some powers of two, each at least four except that $R$
may be two. These are real internal path lengths in $F$.
No common choice of the powers is asserted.

## One deletion and its forced costs

Write $r$ for the unused port, and $x,y$ for the other
neighbors of $p,q$ respectively. No port can be adjacent to
both others. Deleting those others from the centered completion
would separate the remaining port and center from any further
vertices. Thus $x,y$ are not ports. They are distinct, since
otherwise deleting the common neighbor and center isolates
$p,q$ from $r$. Also $x,y$ cannot be adjacent by four-cycle
exclusion.

Deleting $p,q$ leaves a graph $F'$ of deficit at most three.
By [subgraph minimality](../../boundary039/minimum/README.md#subgraph-minimality-while-keeping-the-return)
it has deficit exactly three. Thus $x,y,r$ have degree two,
and all other vertices retain every incidence in $F$. The
old exterior tree with $xp,yq$ appended has exactly the new
ports as leaves and all other vertices outside $F'$.
In the induced setting the neighborhood condition persists.
The centered completion is 3-connected by the
[completion argument](../powers/SELECTION.md#the-completion-is-automatic).
As $x,y$ are nonadjacent this is not a triangle. This proves
the validity of each step.

Let $L'$ be the simple $x$–$y$ path lengths in $F'$.
The path $x,p,q,y$ of length three gives an actual return,
so $L'+3$ has no dyadic length. The single-vertex and
triangle comparisons with $F'$ are available since
$|F'|+3=|F|+1<|K|$. They give powers in $L'+2$ and
$L'+\{3,4\}$, hence in $L'+4$ itself. Adding $xy$
to $F'$ gives a power in $L'+1$ by the smaller-order
one-deficit comparison. Also $L'$ contains a power at
least two. A common neighbor suffices, and otherwise
identifying $x,y$ preserves every other degree and leaves
at most one deficit. A forced dyadic cycle in the smaller
graph opens to the required path as in the
[identification test](../../boundary040/minimum/COLLAR.md#pricing-the-triangle).
Since the lengths other than one in $F$ are exactly $L'+2$,
this proves (1).

## Keeping track of the actual edges

Label the three initial ports $0,1,2$. In each step record
the label of the port left in place. Pass the other two
labels to their respective new neighbors. This gives a word
on three letters. At step $i$ with letter $c_i$ denote the
two deleted vertices by $(i,a)$ where $a\ne c_i$ is the
label. They are joined by an edge. For each label $a$,
consecutive occurrences of vertices with that label in this
list are also joined by an edge, even if some steps intervene.
Indeed the later vertex was the other neighbor at the earlier
deletion and kept the label until the later deletion. All
these vertices are distinct in $F$.

Here is a small manual check of the possible words. For
indices $i<j$ with the same letter one has a simple cycle
of length
$$
               4+(j-i-1)+\#\{i<t<j:c_t=c_i\}.                \tag{2}
$$
Use the two edges between labels at the chosen steps and
the two single-label paths in between. Each intermediate
step contributes one vertex unless its letter is the same,
in which case it contributes two. In particular equal
consecutive letters are impossible.

For indices $i<j<k$ with three different letters use the
three edges between labels at these steps. Complete them
by the paths with labels $c_k,c_j,c_i$ between the pairs
$(i,j),(i,k),(j,k)$ respectively. These three paths lie
on different labels, so this is a simple cycle of length
$$
             3+d(i,j;c_k)+d(i,k;c_j)+d(j,k;c_i),             \tag{3}
$$
where $d(u,v;a)=v-u-\#\{u<t<v:c_t=a\}$.

In any five consecutive steps rename the first two letters
as 0 and 1, the remaining one as 2. Besides adjacent
repetitions there are only eight words to check. Each row
with indices gives an eight-cycle by (2) or (3), counting
steps locally from one.

| Word | Indices |
|---|---|
| 01010 | 1,5 |
| 01012 | 1,2,5 |
| 01020 | 1,5 |
| 01021 | survives this test |
| 01201 | 1,3,5 |
| 01202 | survives this test |
| 01210 | survives this test |
| 01212 | 1,4,5 |

The three surviving prefixes of length four are distinct.
Consequently any four consecutive letters admit at most
one following letter. Reapplying the table with the letters
renamed at each shift, the only possible words of length
nine are
$$
                         010212010,\quad 012021012,\quad 012102012 .
$$
For each, the following display gives a simple sixteen-cycle
in the same order as the words above. Here $ia$ means
$(i,a)$, and each line returns to its first vertex.

```text
11 12 22 20 40 41 61 71 72 82 80 60 50 52 32 31
11 12 22 20 30 50 51 71 72 82 80 60 62 42 41 31
11 12 22 42 52 72 82 80 90 91 71 61 60 40 30 31
```

In each line consecutive vertices have either the same
step and the two deleted labels, or the same label and
consecutive steps of deletion **for that label**. Thus all
edges occur in the original region. The sixteen distinct
vertices contradict dyadic exclusion and complete the proof.
