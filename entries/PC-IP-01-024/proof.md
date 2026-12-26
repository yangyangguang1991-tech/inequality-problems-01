# Supporting arguments

PC-IP-01-024 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

<a name="s113"></a>

## 113. Thirteen preparations for a three-dimensional separation

<a name="s113-00"></a>

A binary-output promise at a preparation and setting can require zero, require one or leave the output free. Join two preparations when a setting forces opposite outputs. A deterministic strategy with three messages gives a proper three-coloring. Conversely every color class has compatible requirements at every setting and therefore defines one decoder message. For a perfect quantum strategy the supports of states forced to give opposite outputs lie in the zero and one eigenspaces of a common effect. Choosing one ray from each support gives an orthogonal representation. Conversely the two sets of forced rays at a setting span orthogonal subspaces, so a projection realizes the required binary test. See [Cruzeiro's conflict-graph reduction](references.md#r182).

Identify vertices with coincident rays and retain the images of the conflict edges. There are no loops since adjacent rays are orthogonal. A coloring of the quotient would pull back to the original graph, so a non-three-colorable graph stays non-three-colorable. Distinct rays in $\mathbb C^3$ have a one-dimensional common orthogonal complement. Thus the quotient has no cycle of length four, even as a noninduced subgraph. Choose a vertex-minimal non-three-colorable subgraph. It is connected, deletion of any vertex leaves a three-colorable graph and its minimum degree is at least three. If its maximum degree were three, Brooks' theorem would force $K_4$, which contains a four-cycle.

<a name="s113-01"></a>

### Twelve-Point Obstacle

Every graph on at most eleven vertices without a four-cycle is three-colorable. On twelve vertices the unique connected candidate $H$ has the following description. The vertices $X_0,\ldots,X_5$ form a six-cycle. Add $Y_i$ adjacent to $X_i,X_{i+1}$ and add the edges $Y_iY_{i+3}$, with indices modulo 6. This enumeration has precedents in Proposition 12 of Arends and Theorem 5 of Cabello, Kleinmann and Budroni. Appendix P1 repeats the enumeration for the relevant graphs of minimum degree at least three. Arends [R183](references.md#r183) · Cabello et al. Figure 1 [R184](references.md#r184)

Below, a $3\times3$ Gram determinant eliminates the $H$ complex ray embedding. Take $a=X_0,b=X_2,c=X_4$ as the unit representatives, which are pairwise distinct. The ray $X_1$ is the common orthogonal complement of $a,b$, and the other two odd rays are obtained in the same way. Therefore, $Y_0$ and $Y_3$ are the rays obtained by orthogonal projection of $b$ from $a$ and $c$. The other two pairs with three different indices provide the same conditions for $a,c$. Write

$$
x=|a^*b|^2,\quad y=|b^*c|^2,\quad z=|c^*a|^2,\quad T=(a^*b)(b^*c)(c^*a).
$$

For example $[(I-aa^*)b]^*[(I-cc^*)b]=0$. Taking the real part and rotating, we obtain

$$
1-x-y+\Re T=1-y-z+\Re T=1-z-x+\Re T=0.
$$

So

$$
\det\operatorname{Gram}(a,b,c)=1-x-y-z+2\Re T=(\Re T-1)/2<0.
$$

The last inequality follows from $|T|<1$. This contradicts positive semidefiniteness without assuming linear independence of the three even-indexed vertices. A noninjective realization would identify vertices, reducing the order and invoking the preceding graph bound. The thirteen rays of Yu and Oh attain $13$. See their original construction [R185](references.md#r185).

<a name="s113-02"></a>

### The prior literature also provides an independent proof

The catalog of graphs without a complex embedding by Li, Bright and Ganesh already contains the ten-vertex graph in its 2023 revision. Its graph6 code is IgMW@VACg, on the second line of the file. Write $0,\ldots,5$ for $X_0,\ldots,X_5$ and $6,\ldots,11$ for $Y_0,\ldots,Y_5$. In order, vertices $0,\ldots,9$ of the catalog graph map to $8,2,1,5,0,11,9,6,3,4$. This is a one-to-one mapping, with each edge mapping to an edge in $H$. Appendix P4 directly verifies each edge after decoding graph6. The twelve-point graph K_CcSL_SHTAi, marked as non-embeddable in the Uijlen–Westerbaan small graph catalog, can also be verified edge by edge and is isomorphic to $H$. Therefore, the lower bound of thirteen points can be derived from existing combinatorial enumerations and complex forbidden graph libraries. The above negative Gram determinant provides an independent analytic proof. The complex forbidden graph library with submission numbers [R186](references.md#r186) · The sub-graph catalog of Uijlen–Westerbaan [R187](references.md#r187)

<a name="s114"></a>

## 114. Minimum conflict graphs and a setting bound

<a name="s114-00"></a>

Identify opposite nonzero vectors in $\{-1,0,1\}^3$ and choose representatives with first nonzero coordinate positive. Let $G_{13}$ contain all orthogonal pairs as edges and obtain $G^{-}$ by removing the edge joining $(0,1,-1)$ and $(0,1,1)$. Up to isomorphism the only graphs on thirteen vertices of complex orthogonal rank at most three that are not three-colorable are $G_{13}$ and $G^{-}$. By [Section 113](proof.md#s113) every realization on thirteen vertices must be injective. If a vertex had degree at most two, a three-coloring of the other twelve vertices would extend to that vertex, a contradiction. Appendix P1 leaves three candidates of minimum degree at least three. The third contains $H$ as an induced subgraph. The first two have 24 and 23 edges, respectively, and both are realized by the given coordinates. Cabello and coauthors drew the first two graphs and identified $H$ as common to the remaining candidates on thirteen vertices. See the earlier classification [R184](references.md#r184).

<a name="s114-01"></a>

### Rigidity of the ray configuration

The missing orthogonality is forced. Fix the triangle of axis rays by a unitary transformation. Six more rays lie in the coordinate planes, two in each. Each has exactly two nonzero coordinates by injectivity. Each of the remaining four rays is orthogonal to one ray in each coordinate plane. If any of its three coordinates vanished, these three orthogonality conditions would force all coordinates to vanish.

Normalize the first coordinate of each remaining ray to one. The neighbors in the first two planes give representatives $(1,u_i,v_j)$, one for each pair $(i,j)\in\{1,2\}^2$ by the given graph. The two neighbors in the last plane correspond to the two diagonals of this array. Hence $v_1/u_1=v_2/u_2$ and $v_1/u_2=v_2/u_1$. All four parameters are nonzero and the two choices for each parameter differ, so $u_2=-u_1$ and $v_2=-v_1$. Orthogonality of the two rays in each of the first two planes gives $|u_1|=|v_1|=1$. A diagonal unitary removes the phases, giving the original thirteen rays up to scaling and relabeling. The last two plane neighbors are also orthogonal. This extra orthogonality is allowed because edges prescribe necessary orthogonality and impose no conditions on nonedges.

<a name="s114-02"></a>

### Number of settings

Each setting requiring two opposite outputs determines a complete bipartite subgraph in the quotient graph. Absence of four-cycles forces one side to be a singleton, so this subgraph is a star. Choosing one center per setting gives a vertex cover. Conversely, assign each edge to a center in a given vertex cover and implement all edges assigned to a center with one setting. Thus the biclique cover number equals the vertex cover number for an injective three-dimensional realization. For coincident rays the same argument on the quotient gives a lower bound by the vertex cover number of the quotient.

Take a vertex-minimal subgraph that is not three-colorable. Suppose it has a vertex cover $C$ of size $k\le7$ with $\ell$ vertices outside the cover. Those outside form an independent set and have degree at least three, so each is a common neighbor for at least three pairs of centers. The subgraph on $C$ contains an odd cycle, since otherwise two colors on the cover and a third outside would suffice. At least three centers thus have at least two neighbors in the cover. Any pair of centers has at most one common neighbor by exclusion of four-cycles. Hence

$$
\binom{k}{2}\ \ge\ 3\ell+\sum_{c\in C}\binom{\deg_C(c)}2\ \ge\ 3\ell+3.
$$

This yields $k+\ell\le13$. According to [Section 113](proof.md#s113), it must have exactly thirteen vertices. The maximum independent set for both feasible graphs is five, and Appendix P1 exhausts all $2^{13}$ subsets, thus the vertex cover sizes are both $13-5=8$. This is a contradiction. For any preparation number, the required number of settings is at least eight, and eight is achievable. This extends the original conclusion for a fixed graph to all three-dimensional perfect separations with binary outputs. The cited paper discusses the optimality of fixed graphs and open problems [R188](references.md#r188)

<a name="s115"></a>

## 115. A sharp communication inequality with 31 input pairs

<a name="s115-00"></a>

A promise specifies a preparation and a setting with a required binary output. An unrestricted pair can be deleted. A setting with only one required output can be answered constantly and contributes no conflict. Each remaining setting gives a star in the quotient by coincident rays. A star with $s$ distinct edges costs at least $s+1$ promises before identification. Together the stars cover the quotient graph. Its vertex-minimal non-three-colorable subgraph on $n$ vertices has at least 23 edges. For $n=13$ this follows from the classification, for $n=14$ from enumeration P1, and for $n\ge15$ from the minimum degree bound $\lceil3n/2\rceil\ge23$. Smaller values of $n$ have already been excluded. Adding one promise for each of at least eight stars proves the lower bound of 31.

The following construction simultaneously minimizes the numbers of preparations, settings and promises. Index the thirteen rays from 0 to 12 in the following order.

$$
(0,0,1),(0,1,-1),(0,1,0),(0,1,1),(1,-1,-1),(1,-1,0),(1,-1,1),(1,0,-1),(1,0,0),(1,0,1),(1,1,-1),(1,1,0),(1,1,1).
$$

Each measurement setting is defined by a center $c$ and a leaf set $L_c$. The output is required to be 0 at the center input, 1 at each leaf input, and no other commitments are made. The eight pairs $(c,L_c)$ are

$$
(1,\{4,8,12\}),\ (2,\{0,7,8,9\}),\ (3,\{6,8,10\}),\ (5,\{0,10,11,12\}),
$$

$$
(7,\{6,9,12\}),\ (8,\{0\}),\ (9,\{4,10\}),\ (11,\{0,4,6\}).
$$

Prepare the normalized vector $v_x$ and measure $\{v_cv_c^*,I-v_cv_c^*\}$. Orthogonality on the prescribed edges gives success on all 31 promises. The conflict graph is $G^-$ and has no three-coloring. Deleting any one edge allows three colors by the per-edge check in Appendix P1. At each setting return zero for the center color and one for the other colors. Only the leaf of the deleted edge can fail. For $S=\sum_{(x,y)\in P}\Pr[\mathrm{win}\mid x,y]$, linearity extends the classical upper bound to shared randomness. Thus

$$
C_3=30< Q_3=31.
$$

Under uniform sampling, the optimal classical winning probability is $30/31$ and the quantum value is one. Appendix P4 checks all 265,721 encodings up to relabeling the colors and recomputes the classical score. Compare the earlier score $39<40$ in the [original construction](references.md#r189).

<a name="s115-01"></a>

### Equality at 23 edges and 31 promises

Any non-three-colorable graph of complex orthogonal rank at most three with exactly 23 edges is isomorphic to $G^-$ after isolated vertices are removed. Identify coincident rays. The quotient still needs at least 23 distinct edges by the preceding lower bound, so the edge map is injective. A four-cycle in the original graph would map to a closed trail of four distinct edges. In a loopless simple graph such a trail is a four-cycle, impossible in the quotient. Choose a non-three-colorable subgraph $K$ minimal under edge and vertex deletion. It is four-critical, since after removing a vertex one can use three colors and then give the removed vertex a fourth color. The [Kostochka-Yancey bound](references.md#r190) gives $|E(K)|\ge (5|V(K)|-2)/3$, hence $|V(K)|\le14$. The four-cycle exclusion just proved allows P1 to rule out fourteen vertices. At most twelve are excluded by [Section 113](proof.md#s113). The classification at thirteen vertices leaves $G^-$, which exhausts all 23 edges.

For a minimal separation with 31 promises all counting inequalities are equalities. There are eight active settings. No star can waste a promise on a duplicate ray, and no quotient edge can be counted in two settings. The original conflict graph therefore also consists of 23 distinct edges and is $G^-$ up to isolated vertices. Its eight star centers must be distinct by the vertex cover bound. Equivalently take an eight-vertex cover, assign each edge to an incident center and prescribe opposite outputs on the two sides of each star. Conversely every such assignment gives a minimal separation. For the specified labeling the three possible vertex covers are

$\{0,1,2,3,5,7,9,11\},\quad\{0,1,3,5,7,8,9,11\},\quad\{1,2,3,5,7,8,9,11\}.$

In each cover exactly seven edges have both endpoints among the centers. All remaining edges have forced assignments, giving $3\cdot2^7=384$ labeled assignments with the prescribed centers. Every center has a neighbor outside the cover, since otherwise the center could be dropped. This count keeps the labels and centers fixed. It takes no quotient by graph automorphisms, by interchanging the center of a one-edge star or by swapping the outputs of a setting. Appendix P4 recomputes the covers and assignments.

<a name="s115-02"></a>

### Perfect quantum strategies for the minimal game

Choose one ray from each preparation support. These form a realization of $G^-$. By Sections 113 and 114 all thirteen rays are distinct and the configuration is unitarily equivalent to the stated one up to relabeling. Each vertex has at least two distinct neighbors whose rays span its orthogonal plane. The entire preparation support is orthogonal to that plane, so the preparation must be pure. With at least two leaves the effect for the central output is the rank-one projector onto the center ray, because it vanishes on the two independent leaf rays. With a single leaf the effect has eigenvalues one and zero on the center and leaf, and its eigenvalue on their orthogonal complement is arbitrary in $[0,1]$. Conversely these choices are sufficient.

<a name="s115-03"></a>

### Completeness of finite enumeration

P1 chooses a root of maximum degree $D\ge4$. Its neighbors induce a matching, since a path of length two there would form a four-cycle with the root. Each outside vertex meets at most one root neighbor for the same reason. Group the outside vertices by that neighbor, allowing a separate group with none. If root neighbor $i$ has matching degree $t_i\in\{0,1\}$ its group has size between $2-t_i$ and $D-1-t_i$. Only interchangeable matched pairs and singletons are ordered. Branch on all possible edges among outside vertices. Prune when a degree exceeds $D$, the minimum degree of three is unreachable or a proposed edge closes a simple path of length three. At fourteen vertices also impose $\sum_v\max(3,\deg v)\le46$. These conditions are necessary for an admissible completion. Test completed graphs for three colors by exact backtracking. For the failures use neighbor counts to refine cells, individualize vertices and minimize the adjacency encoding to give a canonical key. Through thirteen vertices there are 46,840 completed rooted cases in this count. At twelve vertices four of 1,120 cases fail, in one isomorphism class. At thirteen vertices 152 of 45,656 cases fail, including the classes distinguished in Section 114. At fourteen vertices with at most 23 edges all 896,160 completed cases are three-colorable. The totals refer to this grouping convention.

Orthogonality and coloring lead to thirteen preparations and a construction with 31 promised pairs. The finite obstruction list is part of the proof.