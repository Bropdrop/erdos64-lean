# Localizing the gap and pricing individual edges

Consider either the [rooted or full cubic construction](README.md)
or the [arbitrary-degree construction with its uniform gap
hypotheses](IRREGULAR.md#parity-correction-with-arbitrary-degrees).
For this note require **every three-edge cut of $Q$ to isolate
a vertex**, also in the full cubic case. Write $H$ for the core
with the root removed if present. Suppose the expansion of $H$
is dyadic-free. Write $n=|V(H)|$.

Fix $0<\alpha\le1$. There are $\epsilon>0$ and $n_0$ such that
the following holds for $n\ge n_0$. For the bounded-degree
alternative these constants can also depend on the degree bound.
Take **any** vertex set $S$ with
$$
           |S|\ge\alpha n,\qquad
           |\{z\in S:N_H(z)\not\subseteq S\}|\le\epsilon n.
$$
There is no bound on the number of edges leaving these boundary
vertices. Let $E_S=E(H[S])$, $m_S=|E_S|$, $P_S=\sum_{e\in E_S}p_e$,
$N_S=N\cap E_S$ in the [original penalty notation](README.md#an-exact-count-with-no-asymptotics).

Let $T$ be the odd-degree vertices of $N_S$. Consider a fractional
edge cover $z_e\in[0,1]$ on $E_S$ required to cover only the
vertices of $T$ having degree three in $Q$ and **all their
neighbors in $Q$ within $S$**. That is, $\sum_{e\ni u}z_e\ge1$
at each such vertex. Minimize
$$
                        L_S=\sum_{e\in E_S}|c_e|z_e .
$$
Then necessarily
$$
                      6P_S-2|N_S|\le m_S+L_S-\epsilon n.        \tag{1}
$$
In particular $z_e=1/3$ on edges touching a required vertex and
zero elsewhere is feasible. If $U_S$ denotes the total $|c_e|$
of the edges touching no required vertex, we obtain
$$
                 4P_S-|N_S|+U_S/4\le m_S-3\epsilon n/4.        \tag{2}
$$
This strengthens the incidence test even on the whole graph
when many edges miss the required set. Localizing also precludes
compensation by arbitrarily many cheap sites elsewhere. In the
cubic case, reducing the common constant if necessary, every
such set satisfies
$$
                 3r_S+17w_S\le(3/2-\epsilon)|S|,
$$
where $r_S,w_S$ count the two large piece types in $S$. Indeed
sites away from the internal boundary and the at most three
neighbors of the missing root contribute their full weights by
(2) of the cubic calculation. The absolute loss per exceptional
site is at most seventeen. Apply (2) with its original constant
and then require the boundary to be correspondingly smaller.

## Proof

Otherwise choose a sequence with $n\to\infty$, $o(n)$ boundary
vertices and $m_S+L_S-6P_S+2|N_S|=o(n)$ or smaller. We have
$m_S\ge 3(|S|-o(n))/2$ by counting incidences away from the
boundary and the missing root. Hence $|N_S|=\Omega(n)$, since
$p_e\le6$. Mark the boundary vertices, the neighbors in $S$
of the missing root, and two distinct vertices of $S$ if necessary
to have at least two marks.

There is a tree $K$ in $H$ joining these marks with $o(n)$ edges.
Take an inclusion-minimal one, allowing travel outside $S$.
Its leaves are marked, hence there are $o(n)$ of them. By the
degree sum the vertices of degree at least three in $K$ have
total degree $o(n)$. Deleting them leaves $o(n)$ disjoint paths
plus the lost $o(n)$ edges. The path-packing conclusion for $H$
in the [arbitrary-degree proof](IRREGULAR.md#the-two-sequence-properties-used)
shows that the paths cover $o(n)$ vertices as well. In the full
cubic case the same conclusion follows by lifting paths through
the sites and applying [bounded-degree path packing](../../boundary044/speed/PATHS.md)
to the 3-connected cubic expansion.

On all edges of $K$ put $x_e=1$. On other edges of $E_S$ put
$x_e=(1+z_e)/4$ for an optimal cover, and elsewhere zero.
Every cut of $H$ odd on $T$ has $x$-sum at least one.
This is immediate if it splits the marks. Otherwise intersect
the shore without marks with $S$, calling the result $A$.
It contains an odd number of $T$, and every edge of
$\partial_Q A$ belongs to $E_S$ and crosses the original cut.
At least four such edges suffice. The only smaller possibility
is a three-edge cut isolating one vertex of $A$, since the
complement contains both marks. Then $A$ is precisely a single
required vertex and the cover gives the bound.

Apply the [parity lemma](README.md#the-parity-lemma) to obtain
a random $T$-join $J$ dominated in edge probabilities by $x$.
Set $C=N_S\mathbin{\triangle}J$. In an auxiliary cost $c'$ set
all edges outside $E_S$ to one, leaving the others unchanged.
Its negative set is exactly $N_S$, and $c\le c'$. Therefore
$$
\begin{aligned}
 0\le\mathbb E c(C)&\le\mathbb E c'(C)\\
 &\le \tfrac14\sum_{e\in E_S}|c_e|+\tfrac14L_S
              -\sum_{e\in N_S}|c_e|+o(n)\\
 &=\tfrac14(m_S+L_S-6P_S+2|N_S|)+o(n).
\end{aligned}
$$
The error uses only the $o(n)$ tree edges, each of weight at
most eleven. Every negative edge off that tree in $E_S$ occurs
in $C$ with probability at least one half. As $|E(H)|=O(n)$
by the expansion's average degree bound, we obtain an even
subgraph of $\Omega(n)$ edges and cost $o(n)$, by discarding
outcomes of cost above $\sqrt{n(1+\mathbb E c(C))}$.

This is exactly the contradiction proved by
[the low-rank and short-path arguments](IRREGULAR.md#losing-little-rank-despite-potential-hubs).
They only use the size and cost of that even subgraph, with the
actual costs $c$. For a full cubic graph one can simply open its
$o(n)$ cycle components and apply path packing as before.
This proves (1). Substitution of
$L_S\le (m_S+2P_S-2|N_S|-U_S)/3$ gives (2).
