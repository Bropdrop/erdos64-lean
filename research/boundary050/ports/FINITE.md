# Finite control for the four-edge rooted assertion

This check is for the [four-edge assertion](../../boundary049/packing/FAILURE.md#a-smaller-purely-combinatorial-target)
in full. There are at least two marks, each of degree four.
Every other vertex has degree at most three, and every cut
separating marks has size at least four. At a chosen mark prescribe any two or four incidences and
any matching there. We seek one closed trail through all the
marks, using exactly those incidences and those turns at the
chosen mark. Graphs are finite loopless multigraphs.

## Reduction

The [four-mark argument](../../boundary049/ports/FOUR.md)
gives the assertion through four marks. To test a larger fixed
bound, consider a counterexample within that bound minimizing
first vertex count, then edge count. The same reduction applies.
Suppress unmarked vertices of degree two, delete those of lower
degree and discard any loops formed. The cut bound persists
by majority placement, so no mark can lose an incidence.
A cut of size four separating marks with at least two vertices
per side splits the problem into smaller ones. Contract each
opposite side to a new mark, never increasing the mark count.
First solve the side of the prescription. Cut its tour at the new
mark. The outside segments prescribe incidences and turns on the
other side. Substitution joins one trail, preserving all earlier
turns. Consequently no such cut occurs. An edge between
unmarked vertices could now be deleted, since a tight cut using
it would permit this split.

So the unmarked vertices are independent and cubic. Each sees
three different marks, since a repeated neighbor gives a cut
of size at most three around those two vertices. Record them
as triples with multiplicity. Direct edges between marks
are pairs. For every partition with at least two marks on each
side the number of crossing pairs and triples is at least five
by placing each triple center with its majority. In particular
a pair of marks $i,j$ in $p$ common direct edges and $h$ common
triples satisfies $8-2p-h\ge5$. Direct edges are simple.
No stronger reduction is used in this finite check.

## Certificate format and coverage

For each $n$ tested the file `trails-N.txt` has one row per
representative on marks $0,\ldots,n-1$. Each row gives the
sorted direct pairs, the sorted triples, then one field for
each root in numerical order. A list of hyperedges concatenates
their digits with increasing digits within each edge. A dash
stands for the empty list. Triple copies have separate centers,
numbered consecutively from $n$ in list order.

Number graph edges from zero. First take direct pairs in list
order. Then for each triple in list order take its three spokes
in digit order. A root field contains nine hexadecimal edge
masks separated by dots, with edge zero at the least significant
bit. Number the root's four incident edges in induced order.
First take all six pairs in lexicographic order. Then take all
four incidences with prescribed matched pairs
$01|23,02|13,03|12$ respectively.

The checker verifies precisely those incidences, positive
degree at every mark, even degrees throughout, and connectivity
on the support after splitting the prescribed turns into
separate degree-two vertices at the root. Euler's theorem then
gives one trail with the prescribed turns. This is a check of
the routing problem only. No length or simplicity of a dyadic
cycle is inferred from an Euler tour.

Coverage is established by generating the entire labeled
universe, allowing some labels to be checked by transport.
Use all simple direct graphs up to permutation of the marks.
The direct degrees determine exactly how many further incidences
each mark needs. Fill these by triples of distinct marks, allowing
repetition, and check all required cuts. For each completion
the checker requires a certified row after a permutation of the
marks. Sorting the ends of each triple and matching repeated
copies in order extends the permutation to an isomorphism of
the graph with centers. All roots and all prescriptions were
checked on each representative, including choices distinguishing
repeated triples.

The generator can use any successful witness. It enumerates
even supports by symmetric differences of fundamental cycles
of a spanning tree. This exhausts the cycle space since each
non-tree edge belongs to just one basis cycle and an even
subgraph of a tree is empty. Only the independently verified
witness masks and coverage are needed. Each size is a separate
checkpoint and the generator writes a completed file atomically.

## Checked range

Run from this directory with Python 3.10 or newer.

```sh
python3 generate.py 5
python3 generate.py 6
python3 verify.py
```

The independent verifier can be run alone. It imports no
generator code. Its direct subsets run in lexicographic order
at each size. After checking all relabelings it considers only
the first subset in each orbit. The numbers of direct edges
$p$ and triples $h$ range over every nonnegative solution
of $2p+3h=4n$, so $h$ is even. For that representative, all
multisets of additional triples on vertices of positive residual
degree are tested for the required degree equation and every
nonsingleton cut bound. The sets of completions reached and
certified agree exactly.

| Marks | Labeled hypergraphs | Representatives | Masks verified |
| ---: | ---: | ---: | ---: |
| 5 | 1,196 | 22 | 990 |
| 6 | 151,660 | 289 | 15,606 |

Thus the original assertion holds through six marks, including
the root, with no upper bound on unmarked vertices. This is a
finite computer-assisted argument using the preceding reduction.
