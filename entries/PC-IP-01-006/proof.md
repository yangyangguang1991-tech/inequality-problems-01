# Supporting arguments

Section numbers serve as locators within the volume. The following result and its proof appear in the [article](article.md) and [typeset paper](article.pdf).

Three and four extra copies give sharp cross-polytope scales. Nearly equal weights still encode partition. A cost approximation allows nested quotas and overlapping groups of bounded incidence treewidth.

PC-IP-01-006 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

<a name="s022"></a>

## 22. Covering a cross-polytope and the second conjecture of Joós

<a name="s022-01"></a>

### Theorem 16

Let $O_d=\{x\in\mathbb R^d:\sum_i |x_i|\le1\}$ and write $\Gamma_m(O_d)$ for the smallest common scale at which $m$ translates cover $O_d$. For every $d\ge3$ we have $\Gamma_{2d+3}(O_d)=(d-1)/d$. In particular, this proves Conjecture 2 on page 308 of the published paper of Antal Joós [R42](references.md#r42) in the case $d\ge6$. The original paper treats $d=4,5$. See also the published paper [R43](references.md#r43) and the research on cross-polytope coverings by Lyu, Chen, and Wu [R44](references.md#r44).

<a name="s022-02"></a>

### Why this copy count is critical

Let $\lambda_0=1-1/d$. The translation center is taken as $\pm e_i/d$, and it can be covered by $2d$ copies of $\lambda_0O_d$. Each boundary point has an absolute value of its coordinate at least $1/d$. The norm after subtracting the symmetric center is exactly $\lambda_0$. These copies all include the origin, thus they also cover the interior. Conversely, if $\lambda<\lambda_0$, the $\ell_1$ diameter of any copy is less than $2-2/d$. The $2d$ vertices of the organism have pairwise distances of 2, and each requires a separate copy. The distance from each vertex to the centroid $s/d,\ s\in\{\pm1\}^d$ is at least $2-2/d$, so the copies occupied do not cover the centroid. Now only three copies remain.

The distance between the two centroids equals the Hamming distance of their symbol string multiplied by $2/d$. Connect points that are $d-1$ or $d$ apart on the symbol cube, and each remaining copy covers at most one independent set. If three copies are sufficient, any numbering of the copies that covers each centroid can be chosen, yielding a valid three-coloring $c$. Below is a contradiction that does not rely on geometric numerical optimization.

<a name="s022-03"></a>

### The sign graph is not three-colorable

For each symbol string $s$, let $v(s)=(c(s),c(-s))$. The two items must be different. If $s,t$ is adjacent on a regular cube, then $c(s)\ne c(-t)$ and $c(t)\ne c(-s)$. Six ordered non-identical color pairs composed of three colors, connected by edges either in the first or second position, form a six-cycle. Therefore, $v(s),v(t)$ is identical or adjacent on this cycle. When the cycle is oriented, the image of each directed edge of a cube has an increment of $0,+1$ or $-1$. The sum of the increments for each quadrilateral is a multiple of 6 and its absolute value is at most 4. Thus, it must be zero. Any closed step in a cube graph can be transformed into an empty step by swapping adjacent coordinates and performing two back-and-forth steps, so these increments can be accumulated along a path to form an integer function $H(s)$.

The two elements of the ordered pair exchange, resulting in a rotation of exactly three steps around the six-cycle, while maintaining directed increments. Therefore, $H(-s)-H(s)$ has no relation with $s$, and modulo 6 equals 3. Replacing $s$ with $-s$ changes its sign, so the constant must be zero—a contradiction. The lower bound is established. In graph theory, Payan’s theorem on cubic graphs [R45](references.md#r45) can also be directly applied. This diagram is the Cayley diagram on $\mathbb F_2^d$, with generating elements being all-1 vectors $g$ and $g+e_i$. In even dimensions, the sum of all $d+1$ generating elements is zero. In odd dimensions, the sum of $d$ $g+e_i$ elements is zero, both resulting in odd closed steps. It is not a bipartite graph, and a cubic graph cannot be exactly three-colored. Using the first two as four colors provides an upper bound.

<a name="s022-04"></a>

### The right endpoint of the plateau

For $d\ge3$, the exact equation $\Gamma_m(O_d)=(d-1)/d$ holds if and only if $2d\le m\le2d+3$. When $m<2d$, the vertices force $\Gamma_m=1$. When $m=2d+4$, Joós' theorem 5 provides an upper bound on high dimensions $(2d-3)/(2d-1)<(d-1)/d$. Here, $b=1/(2d-1)$ can also be directly adopted; $\pm2b e_i$ applies to the axial center, and $\pm b e_1\pm b e_2$ applies to the other four centers. For points with a norm of 1, if the absolute value of any coordinate is at least $2b$, the center is taken along the corresponding axis. Otherwise, if the absolute value of each coordinate is at least $1-2b(d-1)=b$, the center is chosen based on the signs of the first two coordinates. The distance is at most $1-2b$, and all copies include the origin. This value is known to be equal in three dimensions. For $d\ge5$, this proof does not elevate this upper bound into an equality. That is another issue in the cited paper (Hypothesis 3).

<a name="s028"></a>

## 28. The third conjecture of Joós in all dimensions

<a name="s028-01"></a>

### Theorem 21

For each $d\ge3$, if $O_d=\{x\in\mathbb R^d:\sum |x_i|\le1\}$, then $\Gamma_{2d+4}(O_d)=(2d-3)/(2d-1)$. Here, $\Gamma_m$ is the minimum ratio required to cover the original figure with $m$ copies of translations of the same scale. Combining with [Section 22](proof.md#s022), $m=2d,\ldots,2d+3$ equals $(d-1)/d$, and adding one more copy results in a decrease of $1/[d(2d-1)]$. This section proves all $d\ge5$ cases [R51](references.md#r51) of Antal Joós' conjecture 3. The upper bound is a result already established by the author. The lower bound uses a local test applicable to any dimension.

<a name="s028-02"></a>

### Convert geometry into coloring

Enlarge by $2d-1$ times. If the sphere radius is less than $2d-3$, the $2d$ vertices of the original figure cannot have two points on the same sphere. For each symbol string $s\in\{-1,1\}^d$ and coordinate $i$, select a boundary point $u_{s,i}$, with the coordinate indexed by $i$ being $s_i$, and the rest being $2s_j$. Any original vertex is at least $2(2d-1)-4=2(2d-3)$ away from these points, so no marker point on the occupied vertex sphere can cover them. If the other four spheres can cover the marker points, then select a number corresponding to the covering sphere to assign four colors to the marker points, such that any two points with a distance of at least $2(2d-3)$ are of different colors.

The marker $(s,i)$ is regarded as a directed edge of the symbol cube $a=(s,s^i)$, while $s^i$ indicates flipping only the $i$ th symbol. $-a$ reverses both endpoints simultaneously. The symmetry relation $D(a,b)$ refers to cases where the starting points of two directed edges are the same or adjacent, or the ending points are the same. The geometric distance gives the figure $G_d$, which connects $a$ and $-b$ precisely when $D(a,b)$ occurs. In fact, the overlapping mass of two marked points with the same sign coordinates is the sum of the smaller absolute values of these coordinates, and the distance equals $2(2d-1)$ minus twice the overlapping mass. Overlap of at most 2 is equivalent to at most one or exactly two positions with the same sign, which are the different coordinates of the two marks. Reverse the second symbol string, where the starting point is different but the ending point is the same. This graph has no self-loops. It suffices to prove that $G_d$ cannot be colored with four colors when $d\ge4$. The three-dimensional case is handled by a small direct enumeration in the next section.

<a name="s028-03"></a>

### Meanwhile, keep both sets of colors

The space $H$ is constructed, where each point is composed of two vertex probability distributions $(\mu,\nu)$, each with non-empty support, and all pairs of points between the two supports form edges of $G_d$. The support constraints yield a finite number of simplex products as closed cells, and swapping the two distributions is an isomorphism. This is a concrete model of the graph homomorphism complex $\operatorname{Hom}(K_2,G_d)$. See Babson–Kozlov [R52](references.md#r52). If the graph is colored with four colors, the probability of merging into two groups based on the colors yields a four-dimensional probability vector $p,q$. Since there are always edges between the groups, the colors used by the two groups do not intersect. $(p-q)/\|p-q\|_2$ lies on the three-dimensional hyperplane $\sum x_i=0$ and the unit sphere $S^2$, giving a continuous mapping $H\to S^2$. Swapping the two groups changes the sign.

Put $Q=[-1,1]^d$. For each closed face of $Q$ of dimension at most three, denoted by $F$, let $E_F$ be the set of all oriented edges starting at its vertices. An edge may leave the face. Consider a cell of $H_F\subset H$ of the form $(A,-B)$, where $\varnothing\ne A,B\subset E_F$ and $D(a,b)$ holds for every $a\in A,b\in B$. If $F'\subset F$, then $H_{F'}\subset H_F$. Exchange the two groups and send $H_F$ to $H_{-F}$. Below, we prove that the connectivity of the local space is sufficient for sequential expansion according to the surface dimension.

Let $N_F$ be a simplex complex with vertices at $E_F$, where the non-empty set $A$ is a simplex if and only if all its arrows have a common $D$ neighbor. $H_F$ is homotopy equivalent to $N_F$. A direct proof is that the negative sign is removed first on the local second shore, and $H_F$ is written as a distribution over the space of $(u,v)$. For each arrow $a$, take a subcomplex $U_a$, provided that the supports of $v$ are related to $a$ $D$. These subcomplexes cover $H_F$, since $a\in\operatorname{supp}(u)$ can be chosen. For any non-empty $S$, $\bigcap_{a\in S}U_a$ is a non-empty proper $S$ with common neighbors $b$. Within the intersection, first contract $u$ linearly to a point mass at any $a_0\in S$. Then contract $v$ to the point mass at $b$. Both homotopies stay in the intersection. Thus all nonempty intersections are contractible and the nerve is precisely $N_F$. Apply the nerve lemma for finite covers by subcomplexes, taking a common barycentric subdivision if necessary. Another test is the projection cell partial order $(A,B)\mapsto A$: on the image of $A\subset S$, $(A,B)\le(A,B\cup\{b\})\ge(A,\{b\})\le(S,\{b\})$ provides a contraction, hence the finite partial order fiber lemma also applies.

When the $F$ dimension is non-zero, a surface arrow $a$ can be replaced by any in-plane arrow $r(a)$ starting from the same origin, while the in-plane arrow remains unchanged. If another starting point is also at $F$ and the endpoint is the same as $a$, it can only be the same arrow starting from the same origin. Therefore, when $D(a,b)$ applies to the surface arrow, it still holds after replacing $a$. For each $N_F$ simplex $S$, $S\cup r(S)$ still has its original common neighbor. If a neighbor appears, the neighbor can also be replaced by an in-plane arrow. This yields an homotopy equivalence to the complex of pure in-plane arrows. The replacement of each face is used only for computing connectivity. During expansion, the nested original space $H_F$ is always used.

<a name="s028-04"></a>

### Key three-dimensional tests

The zero-dimensional faces contain non-empty $H_F$ regions. In the one-dimensional faces, the starting points of two arrows are adjacent, $N_F$ and thus form a single polygon, making it connected. Among the eight arrows in the two-dimensional square, each arrow lacks exactly one $D$ neighbor (the two arrows with diagonal starting points have only one common endpoint). This missing relationship is a one-to-one correspondence, so the reduced $N_F$ is the boundary $S^6$ of a seven-dimensional single polygon, and is particularly single-connected. On the three-dimensional cube, there are 24 arrows, each having 14 neighbors. Any three arrows share a common neighbor, and $\binom{24}{3}=2024$ triangles are all within the complex. Among $\binom{24}{4}=10626$ tetrahedra, 9168 have a common neighbor, and their tetrahedral boundaries can certainly be filled.

The remaining boundaries can also be filled with continuous three spheres in the same complex, while each boundary triangle is fixed. For the quadruple $T$, choose $z\notin T$. If the boundary of each $(T\setminus\{q\})\cup\{z\}$ already has such a filling, then map a point inside $T$ to $z$, and use the previous four fillings to map the four subtetrahedra. Their mappings on the common triangle are affine mappings given by the original labeling, so they can be glued together. Appendix D checks the quadruples and witnesses $z$ individually. Initially 1,458 boundaries are undetermined. One pass leaves 306. The remaining cases are then eliminated. This gives a continuous map from the 3-skeleton of the full 23-simplex to $N_F$ restricting to the identity on the 2-skeleton. Any map from $S^2$ to $N_F$ can be approximated by a cellular approximation to this complete two-skeleton, then homotopy zeroed out in the complete three-skeleton, and finally combined with the map constructed from the stiffness structure. Thus $\pi_2(N_F)=0$. Its single connectivity is guaranteed by the complete two-skeleton. Here, the disappearance of the homotopy group is required and achieved.

<a name="s028-05"></a>

### Apply local inspection to any dimension

On the vertices of $Q$ choose images of antipodal pairs interchanged by the involution of $H$. For $k=1,2,3$, process the $k$-faces in antipodal pairs. Extend the boundary map over one face with values in $H_F$, and define it over the opposite face by the involution. The required properties are path connectedness, simple connectedness and $\pi_2=0$. Because $d\ge4$, each such face fixes at least one coordinate, and does not intersect with its antipodal face. Thus, there exists an equivariant map $Q^{(3)}\to H$.

To reach this three-skeleton from $S^3$, use the four coordinates of $x\in S^3$ as the coefficients of the non-zero real polynomial $P_x$ of degree at most three, in increasing order of powers. Select $d$ distinct real numbers $t_i$, and let $\tau(x)$ be the fourth smallest value of $|P_x(t_i)|$. A non-zero polynomial has at most three distinct real roots, hence $\tau>0$. This order statistic is continuous and even in $x$. By truncating $P_x(t_i)/\tau(x)$ at each coordinate to $[-1,1]$, an odd continuous map $S^3\to Q$ is obtained, with at most three unsaturated coordinates, hence the image lies in $Q^{(3)}$. If there are four colors, the composition yields an odd continuous map $S^3\to S^2$, which contradicts the Borsuk–Ulam theorem. Hence four residual balls cannot suffice. The upper bound uses a known construction: at the original scale, take $b=1/(2d-1)$, with the center at $\pm2b e_i$ and $\pm b e_1\pm b e_2$. At a boundary point, either some coordinate has absolute value at least $2b$ or every coordinate has absolute value at least $b$ by the unit sum of absolute values. In the first case choose the corresponding axial center and in the second case match the signs of the first two coordinates. The distance is at most $1-2b$. All spheres contain the origin, thus covering the interior. The proof is complete.

The same expansion method also provides another proof for conjecture 2. Using the symbol strings of the face centers as vertices, the proximity relation is replaced by a Hamming distance of at most 1. Each vertex on a square face lacks its opposite point, and the local neighborhood complex is a tetrahedron boundary $S^2$. Similarly, an isometric expansion is performed on the two frameworks, and an odd mapping is constructed using a quadratic polynomial and third-order statistics $S^2\to Q^{(2)}$. The three-color scheme will force the odd mapping $S^2\to S^1$, which is contradictory. [Section 22](proof.md#s022) provides an independent elementary proof as well.

<a name="s029"></a>

## 29. Capacity in dimension five and low-dimensional certificates

<a name="s029-01"></a>

### Direct Proof of Five Dimensions

Let $O_d$ denote the unit ball of $\ell_1^d$. Then $\Gamma_{14}(O_5)=7/9$. This treats the case in Conjecture 3 on page 309 of the published article of Joós [R51](references.md#r51) specified by $d=5$. We give two separately reproducible lower-bound certificates and also derive $\Gamma_{12}(O_4)=5/7$ independently. The four points at the end of the original four-dimensional proof have pairwise distance $10/7$. This distance argument alone excludes only three smaller copies. This paper uses the entire marking points to complete the exclusion step of four copies.

<a name="s029-02"></a>

### Points to be covered

With $2d-1$ as the magnification factor, the vertex of the original figure becomes $\pm(2d-1)e_i$, and the radius to be excluded is $r=2d-3$. For each symbol string $s$ and each label $i$, a witness point $u_{s,i}$ is placed, whose coordinate indexed by $i$ is $s_i$, and the rest are $2s_j$. They are all located on the boundary of the original figure. Any two distinct original vertices are $2(2d-1)$ apart, and each original vertex is at least $2(2d-1)-4=2r$ away from each witness. Therefore, if the radius is strictly less than $r$, at least $2d$ copies are located at the original vertices, and these copies cannot cover even a single witness. Only four copies remain.

<a name="s029-03"></a>

### Capacity of a single copy

The center is shifted to $[-2,2]^d$, which only reduces its distance to each witness. Let $c$ be half of the shifted center, $f(s)=s\cdot c$, and $s^i$ represent flipping the $i$ th bit. By calculating the distance for each coordinate, $\|u_{s,i}-2c\|_1=(2d-1)-2f(s)+2(2s_ic_i-1)_+$. The distance is strictly less than $r$ if and only if $f(s)>1$ and $f(s^i)>0$. The actual radius is smaller, thus this provides a capacity upper bound. The non-zero $c$ can be multiplied by $\|c\|_\infty=1$, and the two established strict inequalities remain valid. The coordinate permutation and sign change preservation witness sets: for five dimensions, only $c=(1,t_1,t_2,t_3,t_4)$ is considered, where $1\ge t_1\ge t_2\ge t_3\ge t_4\ge0$ applies. The zero center does not cover the witness.

Both sides of these two criteria are presented in $\epsilon\cdot t=k$, where $\epsilon=(1,\pm1,\pm1,\pm1)$ and $k=-2,-1,0,1,2$ also appear. In the first paragraph of Appendix D, the fourth-order determinant is used to compute the fourfold intersection points between these 40 faces and the 5 boundary faces of the sorted simplex, resulting in 22 distinct permutation vertices within the simplex. The full-dimensional region is divided into two sides for each face, and the vertices on the shared faces belong to both sides. Every vertex of a closed polyhedron obtained this way is the intersection of four independent hyperplanes of the original arrangement. Thus the signs at the candidate vertices decide whether a cut occurs. All tests are fixed inside a full-dimensional cell. A positively weighted barycenter of all its vertices is an interior point. For a boundary center, a sufficiently small perturbation into the interior preserves every strict inequality in the finite list.

The counts of the 31 full-dimensional regions are as follows. Arranged according to the number of witness points for single-ball coverage $32,33,34,35,36,37,38$, the corresponding number of regions is $10,6,1,2,6,1,5$. All values are computed as small integers. The maximum value can be achieved at $c=(13,12,10,9,4)/13$. Therefore, the four copies can cover at most $152$ regions, which is less than $5\cdot2^5=160$. The upper bound is directly given by the positive-signed centers constructed in [Section 22](proof.md#s022). That is, take ten $\pm2e_j/9$ and four $(\pm e_1\pm e_2)/9$. Each boundary point either has an absolute value of at least $2/9$, or all coordinate absolute values are within $[1/9,2/9]$. They are covered by these two sets respectively. All copies include the origin. Thus, equality holds.

<a name="s029-04"></a>

### Independent Graph Theory Certificate

The two witnesses are connected by a single edge if and only if the distance between them is at least $2r$. The maximum overlap of masses at the same sign is 2, which satisfies this condition. Equivalently, the coordinates of the sign string with the same sign have at most one point, or exactly two points, and the distinct labels of the two points correspond precisely to these two coordinates. The four copies covering this graph allows a valid four-color coloring. Appendix D, paragraph 2, performs a complete backtracking based on the symmetry of four existing colors. For each step, the point that has the most used adjacent colors is selected, and all valid choices are explored. The new colors are taken only from the first unused number. In three, four, and five dimensions, 5, 30, and 137135 recursive nodes are used respectively to eliminate the four-color scheme. This independently yields lower bounds for four and five dimensions, without involving the hyperplane enumeration of the single-ball capacity formula.

<a name="s029-05"></a>

### Why the five-dimensional certificate cannot be directly promoted

The six-dimensional space has 384 witnesses. The two strict criteria for the normalization center $c=(6,5,5,5,5,5)/6$ hold simultaneously for 102 witnesses, exceeding 96. Therefore, uniform counting of the same set of witnesses with each ball being less than one quarter is no longer feasible in six-dimensional space. This example does not construct a four-ball covering. There is another valid dimensionality reduction condition: if some coordinates can be chosen with fixed signs such that the contribution of each residual ball in the linear form comes from these coordinates as non-positive, then any full witness coverage can be restricted to the remaining coordinates, and the two strict criteria remain valid. In particular, if only five columns remain, this contradicts the five-dimensional certificate.

<a name="s032"></a>

## 32. Independent bounds and an invalid extension

<a name="s032-01"></a>

### The finite witness itself reaches the optimal value

In [Section 28](proof.md#s028), the union of $2d$ axis vertices and $d2^d$ marked points requires a $2d+4$ sphere covering radius equal to the optimal value for the entire cross-polytope. This provides a family of explicit examples of the finite attainability property [R53](references.md#r53) studied by Liu–He–Wu. Their three-dimensional fourteen copies differ from the $2d+4$ copy family here. The third paragraph of Appendix D also reviews the six-dimensional case using dynamic selection and backtracking of vertices. After exhausting 386455 branch nodes, no fourth color remains. In the seven-dimensional case, without additional computational assumptions, the full-dimensional proof already includes it.

<a name="s032-02"></a>

### Two additional lower bound paths

A separate argument gives the unconditional bound $\Gamma_{2d+4}(O_d)\ge1-2/(2d-3)$ ($d\ge5$) independently of the sharper result. We include it for comparison with other copy counts. For even $d$, each three-dimensional face of the cube’s skeleton is subdivided compatibly into an inscribed tetrahedron composed of four even vertices and four corner tetrahedra. The square faces on the same plane are all connected by the same diagonal of the even vertices. The antipodal map preserves parity. Let $t=1/(d-3/2)$ be defined. For each simplex $\sigma$, select a representative vertex and use the opposite vertex for the antipodal simplex. The Hamming distance between vertices is at most 2. If there are $h\le3$ varying coordinates, assign a vector $w_\sigma$ with the same sign as the representative vertex a total absolute mass of 1: first distribute the maximum possible mass among $d-h$ fixed coordinates, with each component not exceeding $t$, and distribute the rest among the varying coordinates. For $h>0$ the value at each variable coordinate is at most $\max(0,1-(d-h)t)/h\le t/2$. Therefore $\|w_\sigma\|_\infty\le t$. If $\tau\subset\sigma$, the overlapping regions of $w_\tau$ and $-w_\sigma$ are at most $t$. If the radius is less than $1-t$, a ball containing a vertex cannot cover a marker. The remaining four balls assign disjoint color sets to antipodal face chains. Extend linearly over the barycentric subdivision and normalize the difference of the antipodal color probability vectors. This contradicts $S^3\not\to_{\rm odd} S^2$. For odd dimension, start with the same finite complex in $d+1$ dimension, by removing one coordinate and dividing by the remaining mass (at least $1-t_{d+1}$), with overlap and the maximum coordinate being at most $t_{d+1}/(1-t_{d+1})=t_d$. Here, we retain the original domain with its antipodal action, and the removed coordinate is one of the witness vectors. The weaker bound $1-1/(d-3)$ can also be obtained directly from the normalization of the truncated cubic polynomial vector in [Section 28](proof.md#s028). It has at least $d-3$ saturated coordinates, and some member of any closed cover of $S^3$ by four sets contains an antipodal pair.

<a name="s032-03"></a>

### Can a single ball cover the marks on one sign facet?

If so, any Hamming distance of at least $d-2$ requires the symbol strings to be different colors: select these two places as distinct markers when they are the only two places with the same color. In the three-skeleton segmentation of even-dimensional sections, each corner of a simplex and its opposite corner satisfy this separation condition, and the difference of the color probability vectors yields a forbidden odd mapping. In odd-dimensional spaces, the graph homomorphism is obtained by removing one element from the previous even-dimensional space. Therefore, four colors cannot use a single color on each symbol plane. This restriction alone is not sufficient to prove the conclusion of [Section 28](proof.md#s028), which allows free allocation of covering spheres within each face.

<a name="s032-04"></a>

### Counterexample · A counterexample to off-center rounding in dimension three

Some rounding is applied to the coordinates of the four centers, and $x\in[-1,1]^d$ is chosen such that the inner products over four rows are non-positive and at most three coordinates are not saturated. Starting from the origin, when the remaining columns reach the four-rank limit, it reaches the boundary along the direction where all four inner products decrease simultaneously. Otherwise, if there are more unknown variables than columns, it reaches the boundary along the kernel. However, the final three-dimensional rounding cannot ignore the offset. Take the four-row $r=(-1,-1,-1/2),(1/2,1,-1),(1,-1/2,1/2),(-1/2,1,1)$ and $x=(1/8,7/16,1/16)$. On all three-dimensional symbols $s$ and coordinates $i$, $\min_{s,i}\max_r\{r\cdot(s-x)-(2r_i s_i-1)_+\}=17/16>1$. The signs start from $---$ with the first sign changing fastest, and eight $\min_i\max_r$ correspond to $67/32,17/16,17/16,17/16,35/32,17/16,17/16,17/16$ in sequence. Thus, four rows are sufficient to cover all the markings of this shifted local model. It does not violate the global lower bound of cross-polytope.

<a name="s032-05"></a>

### Consistency of the large exponent range

[Section 30](proof.md#s030) states that the main conclusions $p$ are sufficient to determine the earliest starting integer. In fact, the zero-free estimate for the two outer circles $s\in[1/2,1)$ can have a sufficient order independent of $s$. In the $y\ge1$ segment of scale $v=\ell y$, the main term $y^{s-2}e^{-1/y}$ is isolated: due to the logarithmic expansion of each factor, the normalization error is at most $C(\ell^{-1}+|Z|^{-1})y^{s-3}$ (the first outer circle may only retain $C/\ell$). This difference is uniformly integrable over the entire parameter range. The small $y$ segment is governed by an exponential function, and the boundary for the small segment in [Section 30](proof.md#s030) applies. For another outer circle, $W=-Z$ is bounded. The Beta comparison applies in $y\ge1$, where both integrand functions are $y^{s-2}(1+O(1/y))$. The difference is uniformly controlled by $C y^{-2}$, and in $0<y\le1$ it can take on the value $Cy^{-1/2-\epsilon}$. The Beta principal term diverges toward the positive real direction at $s\to1$, and is non-zero on the remaining compact sets. Therefore, no sequence zeros are produced due to parameter changes. The short interval $\ell^{1-2s}(\log\ell)^{-s}=O((\log\ell)^{-1/2})$ at the right end of the principal circle converges uniformly to zero. Hence, the higher-order real coefficient expansion can be uniformly guaranteed for $p\ge2$. No unified time condition is given for when each Taylor coefficient becomes strictly positive.

<a name="s033"></a>

## 33. References on convergence and covering constants

<a name="s033-00"></a>

Joós' journal version [R47](references.md#r47) lists $2d+3$'s conjecture 2 and $2d+4$'s conjecture 3. The latter is on page 309 of the main text. The three-dimensional fourteen copies involved in the search, the limited evidence papers [R48](references.md#r48) cited in the references, and the existing topological tools related to Hom complexes [R54](references.md#r54) have been examined separately. We were unable to find a full-dimensional solution to conjecture 3. This statement has a search scope limitation. The enumeration of finite sets can operate independently, but it does not mean that the entire paper has been formally verified.

For the Birman weight, Section 5 of the paper by Štampach and Waclawek [R26](references.md#r26) and the public counterexample by TrureTuring [R2](references.md#r2) were examined. The latter disproves 5.6(iii) using a second-order $p=11/10$ proof, and the corresponding Lean statements are listed. This paper does not attribute the first refutation of general propositions to itself. The quantities studied in [Sections 30](proof.md#s030) and 31 are the complete convergence radius of higher-order expansions, the earliest integers, and their coefficient distributions. The argument does not establish parts (i) and (ii) of Conjecture 5.6 at all orders for every noninteger $p\ge2$.

<a name="s033-01"></a>

### Scale and cardinality

For a fixed number of translates, a construction with more translates is a comparison only. In particular it gives no upper bound at the smaller cardinality without a further reduction.

<a name="s033-02"></a>

### Attribution and scope

The proposed result concerns Joós's covering conjectures for cross-polytopes. The general Hadwiger covering problem is separate.

<a name="s038"></a>

## 38. One or two additional copies of a cross-polytope

<a name="s038-01"></a>

### Theorem 28

Let $B_1^d$ be the $\ell^1$ unit ball and let $\Gamma_m$ denote the smallest common scale for a covering by $m$ positive homothets. For $d=4,5$ the value $\Gamma_{2d+4}=(2d-3)/(2d-1)$ in [Section 28](proof.md#s028) persists through $2d+5$ copies, that is, $\Gamma_{13}(B_1^4)=5/7,\ \Gamma_{15}(B_1^5)=7/9$. For each $d\ge4$ we also have

$$
\Gamma_{2d+7}(B_1^d)\le\Gamma_{2d+6}(B_1^d)\le\frac{3d-5}{3d-2}<\frac{2d-3}{2d-1}.
$$

The existing covering constructions are described in Joós journal [R47](references.md#r47). Whether the fifth additional copy of $d\ge6$ can improve the ratio, and the optimal ratio for six additional copies, remain to be resolved.

<a name="s038-02"></a>

### The function of the first extra ball

Referring to [Sections 28](proof.md#s028) and 29, at scale $L=2d-1,\ R=L-2$, the $j$ coordinate of node $v=(s,i)$ is $s_j(2-\mathbf1_{j=i})$, $s\in\{\pm1\}^d$. The axis vertex occupies an exclusive $2d$ sphere and cannot share the radius $<R$ with these nodes. Figure $G_d$ has two nodes $(s,i),(t,j)$ adjacent if and only if the two ends have at most one common symbol, or exactly two common symbols with different symbols $i,j$. This is the criterion for $\ell^1$ distance at least $2R$. A small ball can only cover independent sets. For the 64 nodes of $d=4$, the legal coloring is extended one by one in Appendix F. No five-coloring is possible throughout the whole figure, and a total of 4404 search nodes are visited.

The five-dimensional model also utilizes geometric constraints at the center of the sphere. The center can be scaled to $[-2,2]^5$, resulting in $f(s)=s\cdot c$, and the distance to the nodes is $L-f(s)+2(s_i c_i-1)_+$. A distance strictly less than $R$ is equivalent to $f(s)>2,\ f(s^i)>0$, where $s^i$ flips the $i$ bit. A non-zero center can be proportionally enlarged to a maximum coordinate modulus of 2, while maintaining two strict conditions. A zero center does not satisfy these conditions. After symbol symmetry, permutation, and division by 2, the centers are denoted as $C=(1,b_1,\ldots,b_4)$ and $1\ge b_1\ge\cdots\ge b_4\ge0$. The corresponding condition becomes $s\cdot C>1,\ s^i\cdot C>0$. The strict conditions for keeping the centers at the splitting boundaries are also maintained by an interior point sufficiently close to them. Thus, [Section 29](proof.md#s029) shows that the 31 open regions are sufficient to exhaust the first ball. After each region removes all the nodes it can hit, the four-coloring is exhausted on the remaining induced graph. All regions cannot be colored with four colors. A total of 3,745,413 search nodes are visited, with a maximum of 457,328 for a single region. This excludes the coverage of the five additional spheres using radii strictly less than the critical radius. The upper bound on equality is directly adopted from the known construction of the four additional spheres.

<a name="s038-03"></a>

### What can this set of witness points prove?

Extract the first three trailing coordinates, and shift the markers outside the first three positions to the first position, giving the homomorphic $G_d\to G_3$. Initially, at most one identical edge maintains this property. When both occurrences are retained, both markers are also retained. For $G_3$, the trailing points are masked in order according to $0,\ldots,7$, and each trailing point follows the marker order $0,1,2$. The six colors can be written as 003, 222, 001, 525, 333, 444, 111, 545. Combining with [Section 28](proof.md#s028) gives $5\le\chi(G_d)\le6,\ \chi(G_4)=6$. The five-dimensional exact covering utilizes linear inequalities at the center, and the separate proof does not determine $\chi(G_5)$. Adding all boundary points at least $2R$ from each axis vertex on scale $L$ does not increase the chromatic number. Each point can be written as $s_j(2-u_j)$, $u_j\ge0,\sum u_j=1$. If two points have exactly two identical symbols and the distance is at least $2R$, the sum of the $\max(u_j,u'_j)$ values at those two points must be at least 2. This can only be two distinct unit vectors. Therefore, the neighborhood of non-node points is contained in the neighborhood of any node with the same tail.

<a name="s038-04"></a>

### Constraints of isothermal topology

Use the two probability distributions in the complex $H_d$ from [Section 28](proof.md#s028). Take the mean of the first four tail coordinates on each shore, reversing signs on the second shore, and call the two means $X,Y$. If $X+Y=0$, the positive probabilities for each position are $p_j,1-p_j$. Draw the two tails independently from the two shores. The expected Hamming distance is $\sum_{j=1}^4[p_j^2+(1-p_j)^2]\ge2$. Adjacency forces every pair to differ in at most two positions. Hence $p_j=1/2$ for every bit, and every pair differs in exactly two positions. Fix the arrow on the second shore, whose marking must be among these four. All tail points on the first shore at this position are opposite to it, creating a contradiction. Normalizing $X+Y$ therefore defines an equivariant map $H_d\to S^3$. Together with the equivariant map in the opposite direction from [Section 28](proof.md#s028), this shows that the index and coindex are both three. The four-dimensional local structure also shows obstacles. For the common neighboring point $(0000,j)$, there can be at most two 1s. When there are two, they must include $j$. Its convex hull cannot contain the center of the cube. Otherwise, the uniform average weight requirement would require the total weight to be 2, and thus position $j$ would always be 1. The tail projection can be radially reduced to the boundary. The surface-by-surface carrier mapping is homotopic to the identity at the boundary, so this surface-by-surface extension cannot fill the entire four-dimensional cavity.

<a name="s038-05"></a>

### Explicit construction of six additional balls

Take $L'=d-2/3$, with a coverage radius of $R'=L'-1$. First, use $2d$ axial spheres centered at $\pm e_i$. The uncovered boundary points satisfy $|x_j|=1-u_j$, $u_j\ge0$, and $\sum_j u_j=2/3$, because any coordinate with an absolute value of at least 1 is covered by one of the axial spheres. The remaining six centers have six combinations of three distinct signs in the first three coordinates, and zero otherwise. The absolute values of the few symbol coordinates are taken as $1/3$, while the other two coordinates are taken as $2/3$. If the first three symbols are not all identical, a center matching the symbols is selected, and the distance to this center is reduced by at least $5/3-2\sum_{\rm  majority bit }(u_j-1/3)_+\ge1$ compared to $L'$. If all symbols are identical, the largest digit among the first three symbols is flipped as $u_j$, and the remaining two are set to $u_i\le1/3$, with the distance reduced by exactly $2(2/3)-1/3=1$. For $d\ge4$, each face contains the origin, so all line segments between the boundary and the origin are covered. Early weaker parameter choices can be improved uniformly using this upper bound, and the obtained upper bound is not claimed to be optimal. The three-dimensional case requires further consideration. See the coverage values of three-dimensional cross-polytope in [R44](references.md#r44).

<a name="s039"></a>

## 39. Related results on discrete weights and coverings

<a name="s039-01"></a>

### Discrete Inequalities

Theorem 5.1 of Štampach and Waclawek [R26](references.md#r26) specifies the allowed orders and exponents. Conjecture 5.6 then makes three assertions for arbitrary $\ell$ and real $p>1$. The formal counterexample of TrureTuring [R2](references.md#r2) at $\ell=2,p=11/10$ concerns part (iii). [Study 004, Section 34](https://github.com/yangyangguang1991-tech/inequality-problems-01/blob/v1.0.0/entries/PC-IP-01-004/proof.md#s034) examines the signs of the lattice values separately, and thus determines both (i) and (ii) as universal propositions. The cited coefficient counterexample does not settle those lattice inequalities. The least order of failure as a function of the real exponent remains to be classified.

<a name="s039-02"></a>

### Geometric problems

Yu, Gao, He, Wu [R62](references.md#r62) provide estimates for seven copies of the tetrahedron and an upper bound for eight copies. Liu, He, Wu’s reference [R48](references.md#r48) establishes a logical and finite attainment result for the covering radius of polyhedra. "The existence of a finite witness" does not determine the exact value for a given number of copies. The simplex arguments in [Study 007, Section 35](https://github.com/yangyangguang1991-tech/inequality-problems-01/blob/v1.0.0/entries/PC-IP-01-007/proof.md#s035) and [Section 36](https://github.com/yangyangguang1991-tech/inequality-problems-01/blob/v1.0.0/entries/PC-IP-01-007/proof.md#s036) give constructions with matching lower bounds. They concern a different polytope from the cross-polytope treated here. The conclusion for seven copies of a ten-vertex polyhedron only makes a worst-case assertion for this vertex count. That assertion does not imply the seven-copy statement for every three-dimensional polytope other than a parallelepiped.

<a name="s039-03"></a>

### Splitting a coordinate

In the split construction both the sign choices and the coverage of the intermediate region must be checked. A count of the retained axis vertices alone gives only a necessary condition.

<a name="s039-04"></a>

### Scope of the repair problem

The complexity statements apply to the specified rounding family. An optimal repair within that family need not minimize the scale over all configurations of translates.

<a name="s039-05"></a>

### Further covering questions

The remaining case of five additional copies is stated with the dimension restrictions in the [article](article.md).

<a name="s044"></a>

## 44. A finite reduction for five extra balls

> The six carrier obstructions are finite tests. The count of successful extensions for other representatives is exploratory. Extension orders for all of them are not included and are not used as a proved lower bound.

<a name="s044-00"></a>

For $d\ge6$ the optimal scale for $2d+5$ copies of the cross-polytope remains undetermined here. Following [Section 38](proof.md#s038), the centers of the five additional spheres are normalized to the $5\times d$ matrix $A$, $|A_{ji}|\le1$. The marked point $(s,i)$ lies strictly inside the $j$th ball at the critical radius exactly when $(As)_j>1$ and $(As)_j-2s_iA_{ji}>0$. For the lower bound with five extra balls it would suffice, for each allowed matrix, to find $s,i$ such that $(As)_j\le\max(1,2s_iA_{ji})$ holds for all rows.

<a name="s044-01"></a>

### At most four free coordinates

In $\{y\in[-1,1]^d:Ay\le0\}$, minimize $\mathbf1^\top Ay$, and denote the optimal image as $z=Ay$. The dual of the linear programming problem yields $\mu\ge0$, which minimizes $(\mathbf1+\mu)^\top Ay$ over the entire cube. Take a vertex of the fiber $Au=z$ in the cube. It remains the optimal point for the positive normal, so each free coordinate corresponds to a column orthogonal to $\mathbf1+\mu$. The free columns are linearly independent. Otherwise, bidirectional perturbations along the kernel can be applied. Therefore, the number of free coordinates is $k\le4$. Let $B$ be these columns, and $x$ be the corresponding fractional coordinates. If for any such $B,x$, a $s\in\{\pm1\}^k,i$ can be chosen such that $[B(s-x)]_j\le\max(1,2s_iB_{ji})$ holds, then the rows of the original matrix after rounding are $z_j+[B(s-x)]_j$, which yields the desired conclusion. $k=0$ has been completed. This biased rounding condition would suffice. The rank-five example in the article disproves its universal form, even with an unrestricted choice of mark if saturated signs are retained.

<a name="s044-02"></a>

### A carrier argument for arrows in a face

Fix a starting ball, write $F(s)=c\cdot s,\|c\|_\infty=1$, and work on the cross-section $c\cdot x=0$. For the intersecting cube $q$-dimensional surfaces $P$, restrict to only the arrows within those surfaces, $M_P=\max_{i\ {\rm  free }}|c_i|$. The positive shore $A_P$ removes the arrows of $F(s)>M_P,\ F(s^i)>0$, and the negative shore under the front marker $B_P$ removes the arrows of $F(s)<-M_P,\ F(s^i)<0$. What remains are the nodes not covered by the starting ball. $M_P$ The inclusion is monotonic, thus the carrier remains included. $D$ Indicates identical or adjacent tails, or overlapping heads. Take the neighborhood complex $N_P$, whose simplices are subsets of $A_P$ within the $D$ neighborhood of a certain $b\in B_P$. The nerve argument in [Section 28](proof.md#s028) relates it to the double-edge carrier.

Write a four-dimensional face as $F(s)=b+\sum_iw_i(-1)^{s_i}$. Normalization by symmetry gives $w_1=1\ge w_2\ge w_3\ge w_4\ge0,\ 0\le b\le\sum_iw_i$. The cutting hyperplanes come from $b+\varepsilon_2 w_2+\varepsilon_3 w_3+\varepsilon_4 w_4=h$, $\varepsilon_i=\pm1$ and $h=-2,\ldots,2$. Cutting successively gives, for $q=1,2,3,4$, the following triples of counts of active hyperplanes, vertices and full-dimensional chambers, in that order, $(0,2,1),(3,7,5),(9,20,21),(22,62,123)$. A search suggested 2-connected extensions in 117 four-dimensional chambers. No complete list of the vertex orders is supplied, so this count plays no part in a proof. The proposed test starts with a maximal simplex and attaches one cone at a time, checking connectivity and simple connectivity of its link using a spanning tree and the triangle relations. The six remaining representatives have the explicit homology checks described below.

<a name="s044-03"></a>

### Obstructions to extending the carrier

For the parameter $(w_1,w_2,w_3,w_4;b)$ take the successive values $(15,11,10,9;2),(14,11,10,9;1),(15,6,5,4;2),(20,12,10,8;1),(14,5,4,3;1),(10,5,2,1;1)$. At these points the complexes $N_P$ have the triples $(f_2,\mathrm{rank}\,\partial_2,\mathrm{rank}\,\partial_3)$ given by $(12112,1074,11037),(11790,1068,10721),(13444,1118,12325),(12910,1118,11791),(14266,1163,13102),(14300,1167,13132)$, over $\mathbb F_2$ throughout. Thus all six second Betti numbers equal one. More importantly, the actual section boundary represents a nonzero homology class at each representative. Appendix G chooses a node on each intersected edge as a zero-chain and fills the boundary chains successively inside the faces. On the true subfaces, the corresponding reduced homology vanishes. The outer boundary is cyclic, and adding this column increases the rank of $\partial_3$ by 1. Therefore, changing the low-dimensional filling cannot eliminate this obstacle. All subdivisions arising from possible changes in the threshold of the interior factor surface have been calculated for each cell. This conclusion excludes the extension of specific carriers, and it is not an example where the five spheres cannot cover the region.

<a name="s030"></a>

## 30. The first lattice point of convergence

<a name="s030-01"></a>

### Theorem 22

Fix $p>1$. Let $s=1-1/p$, $S_{\ell,p}(1/n)=n^{\ell p}\widetilde\rho_n^{(\ell,p)}$ be the unique analytic germs determined by the large integer $n$. For all sufficiently large integers $\ell$, regardless of parity, the minimal allowed integer $N\ge\ell$ that can be expressed by a real-coefficient power series for all $n\ge N$ is: when $1<p<2$, $N=\ell+1$. When $p\ge2$, $N=\ell$. The latter is $1/\ell$ absolutely convergent. The Taylor coefficients of the former have infinitely many positive and negative values. This classification allows coefficients to be negative. The full non-negativity of non-integer $p>2$ is another separate issue. The lower bound for the order can depend on $p$.

<a name="s030-02"></a>

### Convergence radius

Let $R$ be the radius of the Taylor series, $L=\log\ell$. When $s\ge1/2$, it is sufficiently high-order; $R=1/\ell$. When $0<s<1/2$, set $a=1-2s$ and $C_s=\Gamma(a)\Gamma(1+s)/\Gamma(1-s)$, then $R^{-1}=\ell+a+\{\log C_s-(s+1)\log(2L)+o(1)\}/L$ holds. In particular, exponents less than 2 do not render the power series invalid for all integers: when sufficiently high-order, the first integer required by the original problem is the only integer that lies outside the convergence circle.

Continue using $E_j,B_\ell,I_\ell$ from [Sections 10](proof.md#s010) and 23. Write $Z=z+k$, $z=-1/x$, $k=\ell-j\in\{0,\ldots,\ell\}$, and $w=Z-\ell$. Ignore the local non-zero common factors. The zero of $E_j(x)$ is equivalent to $I_\ell(w,s)=0$. $E_j$ is entire at $|x|<1/\ell$, and its value at the origin is positive. To control all shifts, it is crucial $|z|\le\max(|Z|,|Z-\ell|)$, since $|Z-k|$ is a convex function of the real variable $k$. Therefore, we only need to study the exterior of the two circles below. The negative real axis on the boundary is interpreted as a unilateral value extended analytically, and the local phase does not affect the zeros.

<a name="s030-03"></a>

### Outside the first circle

Let $|Z|\ge\ell$ first, and set $\eta=\ell/Z$. Rotate the full integral in [Section 23](proof.md#s023) into $t=Zv$, yielding $I_\ell=Z^{s-1}J$, where

$$
J=\int_0^\infty\frac{v^s}{(v+1)(v+1-\eta)}\prod_{j=1}^{\ell-1}\frac{v-(j/\ell)\eta}{v+1-(1-j/\ell)\eta}\,dv.
$$

The product index of the denominator pairs in reverse order. When $\Im Z>0$, all poles of the original integrand lie in the lower half-plane, the rotation path is in the upper half-plane, and the long arc vanishes according to $O(R_0^{s-1})$. The other side is obtained via conjugation. This formula can also be derived from substitutions on the positive real $Z>\ell$ and analytic extension.

Write $u=j/\ell$, $e=|1-\eta|$. The difference between the square of the denominator and the square of the numerator for each ratio is $2v[1-(1-2u)\Re\eta]+(1-u)e^2+u(1-|\eta|^2)\ge0$. In $v\ge1$, only $1/4\le u\le3/4$ is taken. The modulus of the product is at most $C\exp(-c\ell/v)$. Let $v=\ell y$. By expanding the logarithm using $\sum_{j=1}^{\ell-1}(1+(2j/\ell-1)\eta)=\ell-1$, the product converges to $e^{-1/y}$. Therefore, this integral segment is $\ell^{s-1}(\Gamma(1-s)+o(1))$, and the error is consistent with $|\eta|\le1$.

For $0\le v\le1$, the same intermediate index range yields $C e^{-c\ell v}$. If $v\le e/8$, then $u\le e/8$ is taken, with the numerator at most $e/4$ and the denominator at least $3e/4$. The total product is also controlled by $C e^{-c\ell e}$. If $v>e/8$, a joint decay of the same order can be obtained from the original exponent boundary. In summary, the product is at most $C e^{-c'\ell(e+v)}$, and $|v+1-\eta|\ge (v+e)/\sqrt 2$. Therefore, the absolute value of the small segment integral is at most $C\ell^{-s}e^{-c'\ell e}$. Two estimates indicate that any external zero point must have $\ell|1-\ell/Z|=O_s(L)$, i.e., $|w|=O_s(L)$, and $\Re w\ge-|w|^2/(2\ell)$.

<a name="s030-04"></a>

### Back to the short interval

In this case, integrate along the real $t$ in the logarithmic neighborhood. Write $I_\ell=(-1)^{\ell-1}N+M+T$ instead. The three integration segments are the same as in [Section 23](proof.md#s023). Take the absolute value of the numerator of $N$, while retaining the complex phase in the denominator. By the real estimate in [Section 23](proof.md#s023), $T=\ell^{2s-2}(\Gamma(1-s)+o(1))$ holds consistently: in $t\ge\ell-1$, the change in the absolute value of the denominator is at most equivalent to taking the real shift as $\pm O(L)$. Its effect on $t=\ell^2y$ approaches zero. Specifically, $\prod_{j=1}^{\ell-1}|(t-j)/(t+j+w)|\le C e^{-c\ell^2/t}$. This is because the leading term of $\sum_j 2j$ is $\ell^2$, and after subtracting $O(\ell L)$ it remains positive (for $t-j\ge0$, $\log(1-v)\le-v$ can be used. The influence of $w$ is estimated separately by $O(\ell L/t)$). Both end factors are comparable to $t$, and can serve as dominant convergence. In the middle section, there is $|M|=O_s(\ell^{-2}/L)$: for $t+j\le\ell$, the outer circle condition yields $|t+j+w|\ge t+j$. For its remainder, the total product loss of $\Re w\ge-O(L^2/\ell)$ is at most $\exp(O(L^3/\ell))$. The same holds for the beginning section, which gives $|N|\le C_s\ell^{-1}L^{-s}$. Thus, if $s\ge1/2$ and $|N|+|M|=o(|T|)$ exist, there are no zeros in the entire first outer circle region, including the endpoint values corresponding to $Z=\ell$.

If $s<1/2$ and $\Re w=h$ lie within a compact interval of $(0,\infty)$, [Section 23](proof.md#s023) provides $|N(w)|\le N(h)\sim\ell^{-1-h}\Gamma(h)\Gamma(1+s)/(2L)^{1+s}$. For $h$ greater than a certain fixed number, one can first compare the denominators individually until that fixed number is reached. At the zero point, $|N|\ge|T|-|M|$. First, $h\le a+o(1)$ must be established. Taking the logarithm of $h=a+o(1)$ and using $|Z|=\ell+h+O(L^2/\ell)$, it can be shown that the modulus of all external zeros does not exceed the right-hand side of the above $R^{-1}$ expansion (including $o(1/L)$). When $h$ is fixed below $a$, this upper bound holds automatically.

<a name="s030-05"></a>

### Zero points in the opposite direction

For the compact set $w$ located within $\Re w>0$,

$$
N=\frac{\ell^{-1-w}\Gamma(w)\Gamma(1+s)}{(2L)^{s+1}}(1+o(1)).
$$

Specifically, in $0<t<1$, the first integrand is $t^s\Gamma(\ell-t)\Gamma(w+t)/[\Gamma(1-t)\Gamma(\ell+w+t)(\ell+w+t)]$. By using the local uniform asymptotic of the Gamma ratio and substituting $v=2Lt$, this formula is obtained. Set $b_\ell=a+[\log C_s-(s+1)\log(2L)]/L$. In $w=b_\ell+v/L$, the normalization $I_\ell/[\ell^{2s-2}\Gamma(1-s)]$ tends locally uniformly to $1+(-1)^{\ell-1}e^{-v}$ (according to odd-even subsequences). Rouché's theorem states that there is exactly one simple zero near each fixed model zero point: $v=2k\pi i+o(1)$ (even order), or $v=(2k+1)\pi i+o(1)$ (odd order). There is no positive real $w$ zero in [Section 23](proof.md#s023) for odd orders. The conjugate zeros also fall within $|Z|>\ell$.

<a name="s030-06"></a>

### In another circular region, all shifts are taken into account

Let $|Z-\ell|\ge\ell$. When $Z\ne0$, $\Re(\ell/Z)\le1/2$. Taking the natural order of the denominator in the rotation integral, each term becomes $(v-j/Z)/(v+1-j/Z)$, with the modulus at most 1. If $|Z|\to\infty$, write $H=\ell/|Z|$. In $v\ge\max(1,H)$, taking the first half of the indicators, the difference of squares modulo $2v+1-2\Re(j/Z)\ge2v+1/2$, and the product is governed by $Ce^{-c\ell/v}$. For fixed $y=v/\ell>0$ and $\max_j |j/(Zv)|\to0$, the product of individual logarithms tends to $e^{-1/y}$. At $v\le\max(1,H)$, taking $j\le\min(\ell/2,|Z|(v+1)/4)$, the modulus of each corresponding factor is at most $\exp[-c/(v+1)]$. Thus, the product of the segment is at most $C\exp[-c\min(\ell,|Z|)]$. Meanwhile, $|v+1-\ell/Z|\ge c(1+v+H)$. After removing the product, the integral of the small segment is at most $C\max(1,H)^{s-1}$. When the two segments are combined, we obtain $J/\ell^{s-1}\to\Gamma(1-s)$, so there is no zero.

If $Z$ is bounded, let $W=-Z$, $\Re W\ge-O(1/\ell)$. Reverse and reverse-order the independent variable of the original difference. Except for non-zero phases that are independent of $W$, the normalization kernel becomes $\int_0^\infty \frac{t^s}{(t+W)(t+W+\ell)}\prod_{j=1}^{\ell-1}\frac{t+j}{t+W+j}\,dt$. This also applies to the remainder integration of the reflected polynomial in [Section 23](proof.md#s023). The outer circle condition yields $|t+W|\ge t$ at $t\le\ell$, and a comparable lower bound exists at $t>\ell$. The modulus of the product is at most $\exp(O(\log\ell/\ell))$. By substitution $t=\ell y$, for any subsequence of $W\to W_*$, the product tends to $(y/(1+y))^{W_*}$, and the dominating function can be taken as $C y^{s-1}/(1+y)$. After division by $\ell^{s-1}$, the limit is $\mathrm B(s+W_*,1-s)\ne0$, because $\Re W_*\ge0$. This also handles the boundary values of $Z=0$. According to the subsequence criterion, both cases cover the entire second outer domain.

<a name="s030-07"></a>

### Returning from the kernel to the power series

For $s<1/2$, take the newly constructed simple zero $Z_*=\ell+b_\ell+O(1/L)$, and set $z=Z_*$. The remaining shifts $Z_*+k$ ($k\ge1$) lie above the upper bound of zeros proven by the theorem, hence all are non-zero. Along the path avoiding each inner discrete zero within $|x|<1/\ell$ from a small neighborhood of the origin, the function remains analytic near $x_*=-1/Z_*$. Only $E_\ell^{p-1}$ has non-integer-order branches. Its two coefficients are non-zero and cannot be canceled out. This gives the lower bound $R^{-1}$. Conversely, once $|z|$ exceeds the upper bound on all possible external zeros, each $E_j$ has no zero in the corresponding origin disk, and can be taken as a holomorphic logarithm, thus yielding the upper bound $R^{-1}$. The inner layer on positive real $0<x<1/\ell$ is strictly positive ([Section 9](proof.md#s009)). Pringsheim’s theorem excludes the possibility that a certain sign appears only a finite number of times. $1/(\ell+1)<R<1/\ell$, and any interpolation series is uniquely determined by the convergence point $1/n\to0$, hence the minimum starting point is $\ell+1$.

For $s\ge1/2$, the absence of zeros in the two outer regions yields $R\ge1/\ell$, which includes non-zero values inside the boundary. In $x=1/\ell$, only one of the $k=\ell$ terms in $D_0$ contains $(1-\ell x)^s$. Its polynomial coefficients, denominator, and interior endpoint values are all non-zero. Thus the outer power retains a nonzero term of exponent $s$, so $R=1/\ell$. At $x=-1/\ell$, likewise, only $D_\ell$ contains $(1+\ell x)^s$. The remaining points on the circumference are holomorphic. To verify endpoint convergence, the local expressions at both ends can be written as analytic functions $A(t,t^s)$, $t=1\mp\ell x$. The difference along both sides of the short secants is $O(|t|^s)$. By pushing the Cauchy contour of the coefficients across the unitized circumference, the two secant integrals are controlled by $C\int_0^\epsilon t^s(1+t)^{-m-1}dt=O(m^{-1-s})$, while the remaining outer arcs decay exponentially. Therefore $\sum_m |[x^m]S|\,\ell^{-m}<\infty$. Defined by continuity and endpoint differences, it indeed equals the target value.

<a name="s009"></a>

## 9. Integral exponents and lower bounds for the alternative weight

<a name="s009-00"></a>

This section deals with $\widetilde\rho$ different from that in [Section 1](proof.md#s001). Let $b=1/p,\ s=1-b,\ r=p-1,\ rb=s,\ C=(s)_\ell$, and set $f(x)=x^s\prod_{i=1}^{\ell-1}(x-i)$ ( $f(0)=0$). The numerator given by formulas (2.16)–(2.17), Theorem 2.8, and Conjecture 5.6 [R26](references.md#r26) is $(-1)^\ell\Delta^\ell[(\nabla^\ell f)^r](n)$, and the denominator is $f(n)^r$. $\Delta$ denotes the forward difference, $\nabla$ denotes the backward difference, $n\ge\ell$. Here, the inner difference is positive, and real power exponents do not require any sign convention.

Section 6 of the TrureTuring counterexample report [R2](references.md#r2) motivates the following question. After refuting the general coefficient conjecture, the report asks whether integer $p\ge2$ still gives a nonnegative expansion at every order. The following theorem provides an affirmative answer. The report also asks whether, when the second coefficient changes from negative to positive at the second order, the entire series remains non-negative. [Section 10](proof.md#s010) provides a negative answer.

<a name="s009-01"></a>

### Theorem 5 (Integer Exponent)

For each integer $p\ge2$, each integer $\ell\ge1$, and each integer $n\ge\ell$, there exists $\widetilde\rho_n=C^p n^{-\ell p}(1+\sum_{k\ge1}\widetilde A_k n^{-k})$. The series converges and the coefficients are non-negative. When $\ell\ge2$, each $\widetilde A_k$ is strictly positive. When $\ell=1$, the odd-order corrections are zero. This solves the above integer exponential problem.

<a name="s009-02"></a>

### Centered formula

Write $c=\ell/2$ and take $U,V$ independent, each distributed as the sum of $\ell$ independent uniform variables on $[-1/2,1/2]$. Expand $f$ in terms of $x^{j-b}$ and differentiate $\ell$ times to obtain $f^{(\ell)}(x)=\sum_{j=0}^{\ell-1} d_j x^{-b-j}$, where $d_0=C$ and all $d_j>0$. The signs of the coefficients in the falling factorial expansion match the negative factors produced by differentiation. Let $H(y)=E f^{(\ell)}(y-U)=Cy^{-b}K(y)$, $y>c$. By repeatedly applying the fundamental theorem of calculus, we obtain $\nabla^\ell f(n)=H(n-c)$. The outer difference also yields a precise numerator $E[(-1)^\ell(H^r)^{(\ell)}(n+V)]$. First take the real number $n>\ell$. Due to symmetry, $\mathbb E U^{2j+1}=0$. Therefore, in $y>c$, $K(y)$ are non-negative coefficient series related to $1/y$, with a constant term of 1.

<a name="s009-03"></a>

### Proof in the integer case

When $r$ is a positive integer, $H^r=C^r y^{-s}K^r$ also has a non-negative normalized expansion. Multiplying by $(-1)^\ell$ and then taking the $\ell$ th derivative yields a positive factor $(s+k)_\ell$ for each $y^{-s-k}$. Substituting $y=n+V$ into the equation, the $1/n$ expansion of each term after taking the expectation is still non-negative, as all odd moments are eliminated. The two expansions and individual derivatives converge absolutely uniformly on the compact subinterval of $n>\ell$ ($n-c>c$), and also in $|V|\le c$). Moreover, monotonic convergence summation can be used after expanding even moments. Dividing by $f(n)^r=n^{r(\ell-b)}\prod_{i=1}^{\ell-1}(1-i/n)^r$ yields the constant term $C^{r+1}=C^p$. If $\ell\ge2$, then only $(1-1/n)^{-r}$ ensures that the coefficients of each order after normalization are strictly positive. $n\downarrow\ell$ The time-nonnegative series converges monotonically, and the original finite difference equations are continuous and finite at the endpoints, hence they also converge there.

<a name="s009-04"></a>

### Theorem 6 (Optimality and pointwise improvement)

Within each of the following ranges, $\widetilde\rho$ satisfies the optimality condition defined in the cited paper, and strictly exceeds $C^p n^{-\ell p}$ for all $n\ge\ell$: ① $\ell=1,2,3,4$, any real number $p>1$. ② Any $\ell$ and integer $p\ge2$. ③ $5\le\ell\le7,\ p\ge2$. ④ $\ell\ge8,\ p\ge\ell-5$. These ranges overlap, and they are not claimed to cover all possible values.

<a name="s009-05"></a>

### Lemma · Comparison Lemma

If on $y>c$ the derivatives of $K^r$ through order $\ell$ have alternating weak signs, then by the Leibniz rule, $K^r\ge1$ and $H^r=C^r y^{-s}K^r$, it follows that $(-1)^h(H^r)^{(h)}(y)\ge C^r(s)_h y^{-s-h}>0$ holds for $0\le h\le\ell$. The integral difference yields condition (A2) in the cited paper as well as strictness (A3). Even when the starting point is on the boundary, taking the limit of continuity over an interior interval preserves strictness. The other two conditions are given by Proposition 5.4(1) in the cited paper, hence they can be utilized using Theorem 2.8. For $h=\ell$, integration outward yields $EV=0$ and strict convexity, $E(n+V)^{-s-\ell}>n^{-s-\ell}$. Together with the above denominator, (ii) is obtained, and the endpoints can also be continuously taken as limits. When $\ell\ge2$, the denominator itself is strictly less than the corresponding power, while for $\ell=1$, the strict lower bound of Jensen is retained.

<a name="s009-06"></a>

### Higher orders

The function $K$ is completely monotone on $y>c$ because its series is a nonnegative combination of $y^{-j}$. For integral $r$ multiplication preserves the signs. The theorem of van Haeringen cited in Lemma 5.3 of the original paper gives, for every $t>1$, nonnegative alternating derivatives of $K^t$ through order seven. If $K^t$ maintains sign preservation up to $N$ order, then by $-(K^{t+1})'=(t+1)K^t(-K')$ and the Leibniz formula, sign preservation holds for $K^{t+1}$ to $N+1$ orders. Iteration yields claims ③ and ④ of the theorem. The equal sign endpoints are integer exponents. Another direct but narrower criterion is that the falling factorial in the Faà di Bruno formula at $r\ge\ell-1$ is non-negative.

<a name="s009-07"></a>

### Low-order positive measure representations

Here, the multiplication of non-negative series cannot be directly applied to arbitrary real power functions. $S_B$ denotes functions that can be written as a sum of non-negative constants and $(y-t)^{-B}$ positive mixtures, with support parameter $t\le c$, and the integration is $y>c$ finite. Smaller positive orders can be raised to larger orders using the beta integral. $K$'s $j$ term, excluding a positive constant factor, is $y^{-j}E(1-U/y)^{-j-b}$. Take an independent $W\sim{\rm Beta}(j+b,1-b)$, let $Z=WU$, from $EW^k=(j+b)_k/(j+1)_k$, and this quantity is exactly $E[y/(y-Z)^{j+1}]$.

When $j=0$, using $EZ=0$, this equation equals $1+E[Z^2\int_0^1(y-tZ)^{-2}\,dt]$, which belongs to $S_2$. When $j\ge1$ and $Z$ involve zero symmetry and a monotonically decreasing density on the positive half-axis. The reason is that the convolution of a uniform central density preserves a symmetric single peak (the convolution of densities over two intervals yields a trapezoid shape, extended as positive mixing), and random positive scaling also maintains this property. According to the density level set, this distribution can be written as a mixture of a central uniform interval. For each $Z\sim{\rm Unif}[-a,a]$, a single partial integration yields $E[y/(y-Z)^{j+1}]=\frac{j-1}{j}E[(y-Z)^{-j}]+\{(y-a)^{-j}+(y+a)^{-j}\}/(2j)$, which belongs to $S_j$. Thus, $K\in S_{\max(2,\ell-1)}$. When $\ell\le4$, only $S_3$ needs to be processed. For $\ell\le3$, it can also be expressed using Kristiansen's theorem and its Stieltjes function. [R27](references.md#r27) can be directly derived from $S_2$ to yield a fully monotonic logarithmic function.

<a name="s009-08"></a>

### A fourth-moment certificate

For any $F\in S_3$, under a fixed $y>c$ with a normalized positive measure based on the kernel value, the random variable $T\ge0$ can be chosen such that $(-1)^kF^{(k)}/F=(3)_k E T^k$, and the constant term corresponds to $T=0$. Only $ET>0$ needs to be discussed. All expressions are homogeneous, and the mean can be normalized to 1. Write $u=ET^2,\ v=ET^3,\ w=ET^4$. Cauchy–Schwarz yields $u\ge1,\ v\ge u^2,\ w\ge v^2/u$. The expressions for the first to third orders of the interleaved logarithmic derivative are $3,\ 12u-9,\ 60v-108u+54$, all of which are positive. The fourth-order expression divided by 3 is $120w-240v-144u^2+432u-162$. After substituting $w\ge v^2/u$, the right-hand side is non-decreasing with respect to $v\ge u^2$. Thus, the lower bound is $120u^3-384u^2+432u-162$. This polynomial is increasing at $u\ge1$, and equals 6 at 1. Thus, $K^r=\exp(r\log K)$ preserves the sign for all orders from $r>0$ to the fourth derivative, and claim ① of Theorem 6 is established. This method cannot automatically extend to the fifth order: $F(x)=1+(1+x)^{-4}$ has a fifth-order alternating logarithmic derivative of $-72$ in $x=0$, which constitutes an obstacle to the general $S_4$ method, and is not a counterexample to any Hardy principle.

<a name="s009-09"></a>

### The tail of all parameters

Let $L=\ell(\ell-1)/2$. In the centered expansion we have $K(y)=1+B/y+O(y^{-2})$, where $B=Lb/(\ell-b)$ comes from $f(x)=x^{\ell-b}(1-L/x+O(x^{-2}))$. The centered displacement has zero mean. Taking the power, the outer difference and the denominator correction gives $\widetilde A_1=rB(s+\ell)/s+rL=L[p+1/(\ell-b)]$. These operations apply to analytic germs at zero. They give a rigorous tail expansion even if the power series fails to extend to $1/\ell$. Therefore, for all $\ell\ge2,\ p>1$, (ii) holds at least for a sufficiently large $n$.

<a name="s010"></a>

## 10. An obstruction on the negative real axis

<a name="s010-01"></a>

### Theorem 7

Let $\ell=2,\ p_*=\log2/\log(3/2)\approx1.70951129$. If $1<p<p_*$, then there exists no real-coefficient power series $S$ such that $S(1/n)=n^{2p}\widetilde\rho_n$ holds for all integers $n\ge2$, even when coefficient sign changes are allowed. If $p=p_*$, it is still impossible to have all coefficients being non-negative. Furthermore, let $p_{**}\approx1.75694942$ be the unique solution of $(p_*,2)$ with $(1-\tfrac43 2^{-(1-1/p)})^{p-2}=3$. In $p_*<p<p_{**}$, it is also impossible to have all coefficients being non-negative. The last two cases exclude only non-negative expansions. Neither of these numbers is a proven complete classification threshold.

<a name="s010-02"></a>

### Fix the analytic germ, and do not take negative numbers as fractional powers

Let $D_j(x)=\sum_{k=0}^2(-1)^k\binom2k(1+(j-k)x)^s(1+(j-k-1)x)$, $E_j=D_j/[x^2(1-x)]$, $j=0,1,2$. By directly taking the second-order Taylor coefficients, we obtain $E_j(0)=s(s+1)>0$. Therefore, these functions and their positive real branches raised to the $r$ th power are analytic near 0. Let $T=E_0^r-2E_1^r+E_2^r$. For $n>2$, there is $T(1/n)=n^{2p-2}\widetilde\rho_n$. If $S$ is given, the convergence requirement in $1/2$ requires a radius of at least $1/2$, and the identity theorem yields $T=x^2 S$ near the origin. Thus, its analytic branch must be extended to the entire disk.

For $x=-1/z,\ z>2$, let $F(y)=y^s(y+1)$, $B(z)=F(z)-2F(z-1)+F(z-2)$. Substituting each term yields $D_j(-1/z)=B(z+2-j)/z^{s+1}$. $B(2)=3\cdot2^s-4$, and $B(z)\sim s(s+1)z^{s-1}>0$. Let $U_2$ be the sum of two $[0,1]$ uniform quantities, $Y=z-U_2$. Then $B(z)=E F''(Y)=s E[Y^{s-2}]\{(s+1)m(z)-(1-s)\}$, where $m=E[Y^{s-1}]/E[Y^{s-2}]$. Relative to the density weight $Y^{s-2}$, $m'=1+(s-2)\operatorname{Cov}(Y,1/Y)\ge1$. Thus, if $p<p_*$, $B$ has a unique simple zero $z_*>2$, and $B(z_*+1)$ and $B(z_*+2)$ are strictly positive. Hence $x_*=-1/z_*$ is a non-eliminable critical point for $E_2^r$: the derivative approaches zero from the right and diverges according to $(x-x_*)^{r-1}$, while the other two are positive and analytic. This contradicts the analyticity within the disk.

<a name="s010-03"></a>

### Boundary comparison

If the coefficient of $T=x^2 S$ is non-negative, then $|T'(-t)|\le T'(t)$ must hold for $0<t<1/2$. When $p\ge p_*$ and $B(z)>0$ are true for $z>2$, the negative axis can always take the positive real branch. The only non-analytic term at the positive endpoint comes from $E_0$: in $x\uparrow1/2$, the constant term of $E_0$ is 4, and the leading coefficient of $(1-2x)^s$ is $-4$. The only non-analytic term at the negative terminal comes from $E_2$: in $x\downarrow-1/2$, its constant term is $4A$, the leading coefficient of $(1+2x)^s$ is $4/3$, where $A=1-\frac43 2^{-s}$. These coefficients can be directly obtained from the above three finite formulas, and the remaining smooth factors can be differentiated term by term.

At $p=p_*$ and $A=0$, the derivative at the negative terminal diverges according to $(1-2t)^{sr-1}$, while that at the positive terminal diverges according to $(1-2t)^{s-1}$. Due to $r<1$, the derivative inequality is violated. At $p_*<p<2$ and $A>0$, the ratio of the absolute values of the derivatives approaches $A^{p-2}/3$. When this value is greater than 1, a contradiction also arises. $A$ strictly increases with $p$ and is less than 1. Thus, this ratio strictly decreases from infinity to $1/3$, providing the only $p_{**}$ stated in the theorem. This does not determine $p=p_{**}$. In example $p=3/2$, $B(2)=3\sqrt[3]2-4<0$ requires solving a simple zero. By using integer cubes to bound each radical, $B(2.01316)<-0.0000518,\ B(2.01318)>0.0000450$ can be obtained. Therefore, the zero point indeed lies within this open interval.

<a name="s010-04"></a>

### Theorem 8 (There is a failure interval for any even-order polynomial)

For each even $\ell\ge2$, there exists a $\eta_\ell>0$ that can be explicitly given, such that when $1<p<1+\eta_\ell$ holds, the normalization power series of the alternative right to use cannot be satisfied for all $n\ge\ell$, even if signed coefficients are allowed. The explicit intervals here are not optimal.

Proof. Set $P(y)=\prod_{h=1}^{\ell-1}(y+h),\ F(y)=y^sP(y),\ B_\ell(z)=\nabla^\ell F(z)$. The $D_j$ of general order is $\sum_{k=0}^\ell(-1)^k\binom\ell k(1+(j-k)x)^s\prod_{h=1}^{\ell-1}(1+(j-k-h)x)$. Take $E_j=D_j/[x^\ell\prod_{h=1}^{\ell-1}(1-hx)]$, then $E_j(0)=C$. $T=\sum_j(-1)^j\binom\ell j E_j^r$ must equal $x^\ell S(x)$. In $x=-1/z,\ z>\ell$, $E_j$ equals a strictly positive common analytic factor multiplied by $B_\ell(z+\ell-j)$. The signs from $x^\ell$ and the reverse arrangement cancel each other out. At $z=\ell,\ s\downarrow0$, the function values of positive integer nodes approach $P(i)$, and the zero values remain 0. And $\nabla^\ell P=0$, hence $B_\ell(\ell)\to-P(0)=-(\ell-1)!$. At infinity $B_\ell(z)\sim C z^{s-1}>0$.

An upper bound on the multiplicity of zeros is given without relying on $s$. For non-zero $\sum_{i=1}^m Q_i(z)(z-t_i)^{a_i}$ and $\deg Q_i\le D$ on $z>\max t_i$, the multiplicity of each zero is at most $N(m,D)=(2^m-1)(D+1)-1$. This is obvious in the single-case scenario. Excluding $(z-t_1)^{a_1}$, it is differentiated $D+1$ times, and then multiplied by $(z-t_1)^{a_1+D+1}$. The first term vanishes. After extracting each $(z-t_i)^{a_i-D-1}$ using the Leibniz formula, the remaining polynomial has a degree at most $2D+1$. If the derivative is zero, the normalized original function is a polynomial of degree at most $D$. Otherwise, the multiplicity is at most $D+1+N(m-1,2D+1)$, which is the so-called bound.

Take $N=\ell(2^{\ell+1}-1)-1,\ W=\sum_{i=1}^\ell\binom\ell i P(i)i\log i$, which can be replaced by $\eta_\ell=\min\{1/N,(\ell-1)!/W\}$. Since $0<s<r=p-1$ and $i^s-1\le s\,i\log i$, then within this range $B_\ell(\ell)<0$ holds. $B_\ell$ has the rightmost zero at $(\ell,\infty)$ ($z_*$), with fixed signs at both ends and isolated zeros inside. The total count is $q\le N$. In $-1/z_*$, only the term $j=\ell$ reaches zero, while all other terms remain strictly positive. Due to $0<qr<1$, the right-hand derivative diverges. This excludes the analytic germs with radius at least $1/\ell$. Proof complete.

<a name="s023"></a>

## 23. Failure at large even orders below exponent two

<a name="s023-01"></a>

### Theorem 17

Fix any real number $1<p<2$. For all sufficiently large even numbers $\ell$, there exists no power series with real coefficients $S$ such that $S(1/n)=n^{\ell p}\widetilde\rho_n^{(\ell,p)}$ holds for every integer $n\ge\ell$. The convergence radius of the unique possible Taylor expansion at the origin is strictly less than $1/\ell$, and there are infinitely many positive coefficients and infinitely many negative coefficients. Here, $p$ is fixed first, and then the order is increased. In [Section 10](proof.md#s010), an even order is fixed first, and $p$ is made close to 1. As shown in [Section 18](proof.md#s018), the same exponent can have a strictly positive coefficient expansion in the second order, but such an expansion does not exist in the full half-line expansion for all sufficiently high even orders with associated signs.

<a name="s023-02"></a>

### Locatable zero point

Set $s=1-1/p$, $P(y)=\prod_{j=1}^{\ell-1}(y+j)$, $B_\ell(z;s)=\nabla^\ell[y^sP(y)](z)$. For any sufficiently large even number $\ell$, there exists a unique $s_\ell\in(0,1/2)$ such that $B_\ell(\ell;s_\ell)=0$. The function $w\mapsto B_\ell(\ell+w;s)$ has a zero at $w>0$ if and only if $0<s<s_\ell$. In this case, the zero is unique and simple, and it lies within $(0,1)$. The corresponding exponent $p_\ell=1/(1-s_\ell)$ satisfies $p_\ell=2-\log(2\log\ell)/\log\ell+o(1/\log\ell)$. This threshold characterizes this specific negative real axis obstacle. For $p>p_\ell$, it is not possible to derive the expansion from this. For all sufficiently large odd numbers $\ell$, the same $B_\ell$ below is strictly positive for any $w\ge0,\ 0<s<1$.

<a name="s023-03"></a>

### Precise integration

Write $c_s=\sin(\pi s)/\pi$. Substitute $y^s=c_s\int_0^\infty t^{s-1}y/(y+t)\,dt$ into the finite difference. In the polynomial division of $yP(y)/(y+t)$, the remainder is $-tP(-t)/(y+t)$, and the degree of the quotient is less than $\ell$, so it disappears after differentiation. Thus, $I_\ell(w,s)=B_\ell(\ell+w;s)/(c_s\ell!)$ equals $\int_0^\infty \frac{t^s}{(t+w)(t+w+\ell)}\prod_{j=1}^{\ell-1}\frac{t-j}{t+w+j}\,dt$. The endpoint $w=0$ can still be integrated. The absolute value of the integral on $(0,1)$ is denoted as $N$. The signed integral and absolute integral on $(1,\ell-1)$ are denoted as $M,U$, respectively. The positive integral on the final segment $(\ell-1,\infty)$ is denoted as $T$. Thus, $I_\ell=(-1)^{\ell-1}N+M+T$.

<a name="s023-04"></a>

### Unified estimation of the middle and tail segments

For $w\ge0,\ 0<s<1$, there is $U=O(\ell^{-2}/\log\ell)$. The constant is independent of $s,w$. For $1\le t\le\sqrt\ell$, only the factor $j>\lceil t\rceil$ is retained, using $(1-t/j)/(1+t/j)\le e^{-2t/j}$, so the absolute value of the product is at most $[(\lceil t\rceil+1)/\ell]^{2t}\le(9/\ell)^t$. The previous factor is at most $1/\ell$. For $\sqrt\ell\le t\le\ell-1$, only the factor $t/4\le j\le t/2$ is retained, and the product is $O(e^{-ct})$. On the other hand, $0\le w\le1$ implies that the product of the numerator and denominator on $[\ell^2,2\ell^2]$ has a positive constant lower bound, since each ratio is $1-(2j+w)/(t+w+j)$. The sum of these deficits also has a unified upper bound. Hence $T\ge c\ell^{2s-2}$, and therefore $U=o(T)$ holds for all the above parameters.

At $w=1$, $N=O(\ell^{-2}/\log\ell)$ is also consistent with $0<s<1$. In fact, at $(0,1)$, $\prod_{j=1}^{\ell-1}|(j-t)/(j+t+w)|\le C\ell^{-2t-w}$ holds for $0\le w\le1$: starting from $j\ge2$, the sum of the square terms of the logarithm is bounded, and $j=1$ provides an upper bound separately. Therefore, $I_\ell(1,s)>0$, and the tail segment exceeds the first two segments in absolute value. When increasing from $w=1$ to any $w>1$, the integrand is multiplied by a positive increasing function $\prod_{j=0}^{\ell}(t+1+j)/(t+w+j)$, and this advantage in the tail remains. The odd-order case in $0\le w\le1$ has been established as positive by $N\ge0,\ T>U$.

<a name="s023-05"></a>

### Existence and uniqueness of roots

At even-order $w=0$, $I_\ell(0,s)$ strictly increases with $s$. The derivative multiplies the integrand by $\log t$. The first segment contributes positively, the last segment contributes at least $\log(\ell-1)T$, and the middle segment loses at most $\log(\ell-1)U$. When $s\downarrow0$, the negative first segment integral tends to negative infinity while the remaining segments are bounded. At $s=1/2$, $N=O(\ell^{-1}(\log\ell)^{-1/2})$, and $T\ge c/\ell$, thus a unique critical point $s_\ell<1/2$ appears. Here, the monotonicity is the normalized integral, which is sufficient to determine the zeros of the original function.

When $0<w\le1$ is differentiated with respect to $w$, the integrand is multiplied by $-D(t)$ and $D(t)=\sum_{j=0}^{\ell}(t+w+j)^{-1}$. In the first paragraph $D\ge\log\ell-C$, in the middle paragraph $D\le\log\ell+C$, and in the last paragraph $D\le2$. As long as $I_\ell(w,s)\le0$, for even orders, there is $N\ge T-U$, thus $\partial_w I_\ell\ge(\log\ell-C)N-(\log\ell+C)U-2T>0$. Therefore, all internal zeros can only pass strictly upward. If $I_\ell(0,s)=0$, continuity and the strict positive derivative on non-positive regions also exclude falling below zero. Combined with the positivity in $w\ge1$, this yields the assertion of all real-axis roots.

<a name="s023-06"></a>

### Two asymptotic and critical positions

For $s$ on the compact interval in $(0,1)$ and $w$ on the compact interval in $(0,1]$, $T\sim\ell^{2s-2}\Gamma(1-s)$ and $N\sim\ell^{-1-w}\Gamma(w)\Gamma(s+1)/(2\log\ell)^{s+1}$ hold uniformly. The first equation uses $t=\ell^2v$ in the integration. The product tends to $e^{-1/v}$, and can be governed by $\exp[-\ell(\ell-1)/t]$. The second equation uses $\prod_{j=1}^{\ell-1}(j-t)/(j+t+w)=\Gamma(\ell-t)\Gamma(1+t+w)/[\Gamma(1-t)\Gamma(\ell+t+w)]$, sets $t=v/(2\log\ell)$, and uses the unified bound of the upper-segment product as a governing principle. $w=0$ The $t$ in the denominator leaves a different first term $N\sim\ell^{-1}\Gamma(s)/(2\log\ell)^s$. These identities with $U=o(T)$ indicate $s_\ell\to1/2$, and taking the logarithm at the root yields $(2s_\ell-1)\log\ell=-s_\ell\log(2\log\ell)+\log\Gamma(s_\ell)-\log\Gamma(1-s_\ell)+o(1)$. This gives the aforementioned $p_\ell$ asymptotic formula.

Fix $s<1/2$, write $w_0=1-2s$. Select a fixed interior point on both sides of $w_0$. According to the powers of $N/T$, the unique zero is $w_\ell\to w_0$. Another balance yields a more precise $w_\ell=w_0+\{\log[\Gamma(w_0)\Gamma(s+1)/\Gamma(1-s)]-(s+1)\log(2\log\ell)+o(1)\}/\log\ell$. These asymptotic expressions are not consistent with any path approaching $s=0$ or $1/2$ as $\ell$ approaches.

<a name="s023-07"></a>

### From root to expansion

Take $x=-1/z$ along the negative real axis. As shown in [Section 10](proof.md#s010), $E_j(x)$ is the same positive analytic factor multiplied by $B_\ell(z+\ell-j;s)$. In $z=\ell+w_\ell$, only $j=\ell$ encounters a simple zero, while the remaining terms and the right side of this zero remain positive. Due to $0<r=p-1<1$, its $r$ th power generates a root that cannot be canceled by other terms at $x_*=-1/(\ell+w_\ell)$. If a series is interpolated at all integers $n\ge\ell$, its analytic branch at the origin is uniquely determined by $1/n$ tending to zero, yet it must converge at $1/\ell$, which is contradictory. This branch can be analytically extended in the positive real region $0<x<1/\ell$, because the inner layer of the original difference is strictly positive there. If there are only a finite number of negative coefficients, removing a finite number of terms forces the positive real endpoint of the convergence circle to be a singularity according to Pringsheim's theorem, which is also contradictory. The same applies to opposite cases. Therefore, there are infinitely many positive and negative coefficients.

At the critical value $s=s_\ell$ for sufficiently large even orders, the open interval above contains no root. Even so, there is no expansion with nonnegative coefficients on the whole half-axis. At the negative end $z=\ell$, $B_\ell(\ell+w;s)=P(0)w^s+O(w)$. Thus, the first non-analytic exponent after taking the outer power is $sr$. The inner values at the positive end are strictly positive, and their first non-analytic exponent is $s$. Both leading coefficients are nonzero. Since $r<1$, the derivative at the negative endpoint diverges faster, which contradicts $|T'(-x)|\le T'(x)$ required for non-negative coefficients ($T=x^\ell S$. See [Section 10](proof.md#s010)). This does not exclude the presence of a signed expansion at the critical point.

<a name="s001"></a>

## 1. An expansion for the optimal discrete weight

> The series refers to the original weight. The alternative generator is treated separately.

<a name="s001-00"></a>

Fix an integer $\ell\ge1$ and $p>1$. Put $r=p-1,\ b=1/p,\ s=1-b=rb$. Denote $(s)_\ell=s(s+1)\cdots(s+\ell-1)$ as the rising factorial. For $n\ge\ell$, let $\rho_n$ be the weight generated by $g_n=\Gamma(n+s)/\Gamma(n-\ell+1)$. The optimality is established in Štampach–Waclawek’s original Theorem 2.11 and Remark 2.14 [R1](references.md#r1), and whether it can be expanded over the entire half-axis by a sequence of positive coefficients is investigated in Equation (2.15). The cited paper treats $\ell=1$ and $p=2$. We answer the expansion question for the stated generator.

<a name="s001-01"></a>

### Theorem 1

We have $\rho_n=(s)_\ell^p n^{-\ell p}\sum_{k\ge0} A_k n^{-k}$, with $A_0=1$, $A_k>0$ for every coefficient in the indicated range, and $A_1=\ell[1+p(\ell-1)]/2$. Set $x=1/n$. The normalized power series has radius of convergence $1/(\ell-1+b)>1/\ell$. Thus for each $n\ge\ell$ the finite truncations increase strictly to $\rho_n$. Substitution into the energy bound of the cited paper gives successively stronger Hardy–Rellich–Birman inequalities. The optimality of the truncation weight itself is not included in this inference.

<a name="s018"></a>

## 18. Two exact thresholds at order two

<a name="s018-01"></a>

### Theorem 12

For the second-order alternative right-hand rule in [Section 9](proof.md#s009), let $F(1/n)=n^{2p}\widetilde\rho_n^{(2,p)}$. A real power series $F(x)=\sum_{k\ge0}a_k x^k$ valid for all integers $n\ge2$ exists if and only if $p\ge p_-=\log2/\log(3/2)\approx1.7095112914$. On the same axis, all coefficients are non-negative if and only if $p\ge p_+\approx1.756949417837948$, and when this holds, each coefficient is strictly positive. Here, $p_+$ is the unique root of the equation $3(1-\frac43\,2^{-(1-1/p)})^{2-p}=1$ in $(7/4,2)$. Both equalities are included within their respective valid ranges. This theorem, together with [Section 10](proof.md#s010), provides a precise classification of the second-order parameter problem [R2](references.md#r2) left by the public counterexample report.

<a name="s018-02"></a>

### Allowing sign changes

Write $s=1-1/p,\ r=p-1,\ C=s(s+1)$ and use $J$ from [Section 14](proof.md#s014). For all $0<s<1$ the upper boundary values of $J$ have positive imaginary part on both cuts. By the minimum principle on semicircles used there, $\Im J(z)>0$ for $\Im z>0$. Thus $J$ has no nonreal zeros and is increasing on the real axis in $(-1,1)$. Indeed its derivative from above satisfies $J'(t)\ge0$ and the function is nonconstant. We have $J(-1)=(3\cdot2^s-4)/C$. Hence $p\ge p_-$ at $J$ is strictly positive in $(-1,1)$. Each $E_j$ in [Section 10](proof.md#s010) can be written as a non-zero analytic factor multiplied by $J(x/(1+(j-1)x))$, $j=0,1,2$. The specific factor is $C(1+(j-1)x)^{s-1}/(1-x)$. Thus $F=x^{-2}(E_0^r-2E_1^r+E_2^r)$ is analytic in $|x|<1/2$, and the origin takes a removable value.

Take a circle slightly larger than $1/2$, remove the two short solid cut lines, and select the aforementioned branches. The radius can be chosen sufficiently small so that there are no new zeros except at the endpoints. For $p>p_-$, the jumps on the upper and lower sides at both ends are $O(u^s)$, where $u=2|x|-1\downarrow0$. For $p=p_-$, the constant term at the negative end $E_2$ is zero, while the $u^s$ term is non-zero, and the jump is $O(u^{sr})$. The right endpoint remains $O(u^s)$. Due to $s,sr>0$, the Cauchy integral yields $|a_k|=O(2^k k^{-1-\min(s,sr)})$. Here, $\int_0^\epsilon u^\tau(1+u)^{-k-1}du=O(k^{-1-\tau})$ is used. Therefore, $x=1/2$ is absolutely convergent, and the original difference equation is continuous, giving the endpoint values. The infeasibility of $p<p_-$ and the non-negativity constraint of $p<p_+$ have been proven in [Section 10](proof.md#s010). The ratio in this section is strictly monotonic, and $p_+>7/4$ can be verified by $8\cdot20^7<27^7$. $p\ge2$ has been handled in [Section 14](proof.md#s014). Only $p_+\le p<2$ needs to be dealt with below.

<a name="s018-03"></a>

### Two secants

Let $h=1-r=2-p\in[0,1/4]$. When $1/2<t<3/4$, write $u=2t-1,\ y=1-t,\ k_+=(1+3u)/(1-u),\ k_-=(1-u)/(3+u)$. From the original three-term difference equation in [Section 10](proof.md#s010), $\Im F(t+i0)=t^{-2p}\Im A^r,\ \Im F(-t+i0)=t^{-2p}\Im B^r$, where $A=1+2uy^{s-1}-k_+u^s e^{-i\pi s}$ and $B=1-2y^s/(1+t)+k_-u^s e^{i\pi s}$. The secant line has a jump only at $E_0$, and the tangent line has a jump only at $E_2$. Other real factors remain positive due to the non-zero nature of the preceding segment. $\Re B\ge A_0=1-\tfrac43\,2^{-s}>0$, and $M=k_+/k_-$ satisfies $M/3=1+16u/[3(1-u)^2]$.

For $\Im A>0$ the relation $\sin(r\theta)\ge r\sin\theta$ gives $\Im A^r\ge r\Im A\,|A|^{-h}$. For $B$ integrate vertically from its real part to obtain $\Im B^r\le r\Im B\,(\Re B)^{-h}$. To verify $|1-u^s e^{i\pi s}|\le(1+u)^s$ put $\beta=2s\le1$. When $\beta<1$, apply Cauchy–Schwarz to the product in the integral representation of $t^\beta$, namely $c_\beta\int_0^\infty(1-e^{-tv})v^{-1-\beta}dv$, to obtain $1+u^\beta-(1+u)^\beta\le(2-2^\beta)u^{\beta/2}\le2\cos(\pi\beta/2)u^{\beta/2}$. The final step uses $\cos(\pi\beta/2)\ge1-\beta,\ 2^\beta\ge2\beta$. $\beta=1$ is taken directly as equal.

Thus $|A|\le1+8.5u/(1-u)$. Due to $p\ge p_+$, there is $3A_0^h\ge1$. Hence $\Im B^r/\Im A^r\le (3/M)|A|^h\le[1+(17/8)u/(1-u)]/[1+(16/3)u/(1-u)^2]\le1-u/4$ holds for $0<u\le1/2$. Also $|A|^{-h}\ge1/2,\ \sin(\pi s)\ge1/2,\ r\ge3/4$. Consequently, the difference between the imaginary parts of the two curves is at least $u^{1+s}/24$, and the sum also satisfies the same upper bound. This estimate remains strictly controlled for each $u>0$ in $p=p_+$.

<a name="s018-04"></a>

### Infinite tail

Using the non-real nullity of $J$, $F$ can take continuous branches on $|z|<3/4$, which is the region where the two real secants are removed. On $|z|=3/4$ there is $|F|\le1100$, and since the modulus of each $D_j$ in [Section 10](proof.md#s010) is at most $4\sqrt{2.5}\cdot3.25<21$, the external factor modulus is controlled by $|z|^{-2p}|1-z|^{-r}$. By shifting the Cauchy contour to this circle and the two secant lines, the negative secant band has a factor $(-1)^{k+1}$. Thus $a_k\ge (24\pi)^{-1}\int_{1/2}^{3/4} t^{-k-1}(2t-1)^{1+s}dt-1100(4/3)^k$. For $k\ge100$, taking only $1/k\le u\le2/k$ yields $a_k\ge 2^k/(1600 k^{5/2})-1100(4/3)^k>0$. The latter expression is positive at 100, and the ratio of the two terms increases subsequently.

<a name="s018-05"></a>

### The continuous parameter certificate for the first hundred items

Test the larger interval $7/4\le p\le2$. Use BigInt arithmetic with outward rounding after every operation. In particular lower endpoints are rounded down and upper endpoints up. Appendix A subdivides the interval into 64 closed intervals at precision $2^{-112}$. Set $h_m=(1/p)_m/m!$, compute $u_m$ from [Section 14](proof.md#s014) and apply the recurrence $c_0=1,\ c_m=\sum_{j=1}^m(pj/m-1)u_jc_{m-j}$ to obtain $J^r$. Convolve with $(1-x)^{-r}$ using the even-difference formula from that section. All 6400 $a_k/(2^k C^r)$ lower endpoints are strictly positive, with the minimum lower endpoint being $6243467023131639840466215209782316772932945833516787414913586437292032/2^{242}>0.0008834$, which occurs in the initial interval $k=98$. The second implementation uses a different coefficient recurrence, 128 intervals, and $2^{-192}$ accuracy, and provides a certificate that all 12800 coefficient intervals have lower endpoints greater than $0.0007169$. Both operations cover continuous parameters. With the infinite tail, Theorem 12 is established.

<a name="s018-06"></a>

### The third order will also lose positivity

Using the direct rational number procedure in [Section 12](proof.md#s012), $\ell=3,\ p=21/20$, the third correction coefficient after normalization of the first term is exactly $-58775627270691/6618798736000$. It can also be shown that this phenomenon occurs throughout the entire interval in $p\downarrow1$. In [Section 9](proof.md#s009), the first three correction coefficients of the central core approach $3/2,9/4,9/8$ at this point (with the variance of the central displacement being $1/4$), and the corresponding logarithmic coefficients are $3/2,9/8,-9/8$. Taking the limit at the outer boundary, the first-order variation of $H^r/C^r$ is $-\log y+\log K(y)$ multiplied by $r$, and the polynomial correction in the denominator approaches 1. Each fixed Taylor coefficient can be computed term by term. After normalizing the third derivative, the third correction coefficient approaches $(3\cdot3/2)\binom52/4+30(-9/8)=-45/2$. This complements the general even-order counter-example in [Section 10](proof.md#s010).

<a name="s012"></a>

## 12. Exact checks for the alternative Birman weight

<a name="s012-00"></a>

The auxiliary Birman-weight calculation uses exact rational arithmetic on the nested finite differences. In the integer grid $\ell=1,\ldots,6,\ p=2,3,4,7$, the checks cover all 24 choices, including signs, low-order cancellations and the normalized expansion of $\widetilde A_1$ through the tenth term. For example, in $\ell=2,p=3$, the first five terms of the alternative weights are $1,18/5,3007/375,2068/125,32606/1125$, and the gamma-type weights for those parameters give different coefficients. In $p=11/10$, the alternative weights $\widetilde A_2=-16301/52800$ match the values reported in the public certificate. The following equations use BigInt fractions. These finite checks do not serve as infinite-order proofs.

```javascript

function g(a,b){return b?g(b,a%b):a<0n?-a:a}

function Q(a,b=1n){a=BigInt(a);b=BigInt(b);let k=g(a,b)*(b<0n?-1n:1n);return [a/k,b/k]}

const add=(a,b)=>Q(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),neg=a=>[-a[0],a[1]],str=a=>a[1]===1n?String(a[0]):a.join('/');

function bin(n,k){let v=1n;for(let t=1;t<=k;t++)v=v*BigInt(n+1-t)/BigInt(t);return v}

function alt(l,p,K){const r=add(p,Q(-1)),b=div(Q(1),p),s=add(Q(1),neg(b)),N=l+K,M=N+l;

const zero=n=>Array.from({length:n+1},()=>Q(0));

function times(a,b,n){return zero(n).map((_,i)=>{let z=Q(0);for(let k=0;k<=i;k++)z=add(z,mul(a[k]||Q(0),b[i-k]||Q(0)));return z})}

let total=zero(N), C=Q(1);for(let h=0;h<l;h++)C=mul(C,add(s,Q(h)));

for(let j=0;j<=l;j++){let D=zero(M);

for(let k=0;k<=l;k++){let v=j-k,f=[Q(1)];for(let i=1;i<=M;i++)f[i]=mul(f[i-1],mul(Q(v,i),add(s,Q(1-i))));for(let i=1;i<l;i++)f=times(f,[Q(1),Q(v-i)],M);

for(let i=0;i<=M;i++)D[i]=add(D[i],mul(f[i],Q(k%2?-bin(l,k):bin(l,k))))}

if(D.slice(0,l).some(q=>q[0]!==0n)||str(D[l])!==str(C))throw Error('inner');

let f=D.slice(l).map(v=>div(v,C)),g=[Q(1)];

for(let i=1;i<=N;i++){let z=Q(0);for(let k=1;k<=i;k++)z=add(z,mul(add(mul(p,Q(k,i)),Q(-1)),mul(f[k],g[i-k])));g.push(z)}

total=total.map((v,i)=>add(v,mul(g[i],Q(j%2?-bin(l,j):bin(l,j)))))}

for(let i=1;i<l;i++){let d=[Q(1)];for(let k=1;k<=N;k++)d[k]=mul(d[k-1],mul(Q(i,k),add(r,Q(k-1))));total=times(total,d,N)}

if(total.slice(0,l).some(q=>q[0]!==0n)||str(total[l])!==str(C))throw Error('outer');return total.slice(l).map(v=>div(v,C))}

let results=[];let tests=0;for(let l=1;l<=6;l++)for(let p0 of [2,3,4,7]){let p=Q(p0),v=alt(l,p,10);for(let i=0;i<v.length;i++)if(v[i][0]<0n||(l>1&&v[i][0]===0n))throw Error("sign");let a1=mul(Q(l*(l-1),2),add(p,div(Q(1),add(Q(l),neg(div(Q(1),p))))));if(str(a1)!==str(v[1]))throw Error("first coefficient");tests++}

console.log({tests,rellich3:alt(2,Q(3),4).map(str),rellich11over10:alt(2,Q(11,10),3).map(str)});

```

<a name="s012-01"></a>

### Scope of the argument

This auxiliary discussion concerns the results on integer exponents in the Birman-weight problem. For orders two, three, and four, (i) and (ii) cover all real numbers $p>1$. General even orders have clear failure intervals. For the remaining parameters, especially $\ell\ge5$ and non-integer $p$, this paper does not prove that (i) and (ii) hold for all $n$. Only the tail facts provided in [Section 9](proof.md#s009) are presented. For the non-integer case of $\ell=2,\ p\ge p_{**}$, we also do not provide a complete classification for (iii). No priority claim is made here.

[R30](references.md#r30) distinguishes public claims from verified results. The Birman weight question follows the counterexample by TrureTuring. The covering arguments have separate hypotheses. No external formal verification or peer review of these arguments is claimed.

<a name="s014"></a>

## 14. Real exponents for the alternative Rellich weight

<a name="s014-01"></a>

### Theorem 10

For $\ell=2$ and each real number $p\ge2$, Štampach–Waclawek’s Conjecture 5.6(iii) [R26](references.md#r26) holds, and all normalized Taylor coefficients are strictly positive. The series converges for every integer $n\ge2$. There is also a similar conclusion for the interval $2-10^{-6}\le p<2$. The latter endpoint is merely a conservative result of the following estimates. [Section 10](proof.md#s010) has excluded $1<p<p_{**}$, and $p_{**}\approx1.7569494178$ as well.

Set $\alpha=1/p,\ s=1-\alpha,\ r=p-1,\ C=s(s+1),\ g(y)=y^s(y-1)$. Central difference $g(y+1)-2g(y)+g(y-1)=Cy^{-\alpha}J(1/y)$, where $J(z)=\{(1+z)^s+(1-2z)(1-z)^s-2+2z\}/(Cz^2)$. In $z=0$, take a removable value $J(0)=1$. Denote $u_m=[z^m](J-1)$. The binomial expansion gives odd $m$ when $u_m=2(\alpha)_m/[(2-\alpha)(m+1)!]$, and even $m$ when $u_m=2(\alpha)_m/(m+2)!$. Thus, they are all positive.

<a name="s014-02"></a>

### Double secant integral

For now, set $p\ge2$. Hence $1/2\le s<1$. In the upper half-plane, take the principal power of $1\pm z$. For $x>1$, multiply $J(x+i0)$ and $J(-x+i0)$ by $Cx^2$, and the results are denoted as $A=h+iMv$ and $B=k+iv$ respectively. Here, $M=2x-1,\ v=(x-1)^s\sin(\pi s)>0,\ h=(1+x)^s-M(x-1)^s\cos(\pi s)+2x-2,\ k=(2x+1)(1+x)^s+(x-1)^s\cos(\pi s)-2x-2$. There is also $h\ge0,\ k\ge0,\ Mh\ge k$. The last equation is derived from $Mh-k=4x^2-4x+4-2(1+x)^s-(M^2+1)(x-1)^s\cos(\pi s)\ge2(2x-1)(x-1)$.

Proof $k\ge0$. If $x\ge2$, $k\ge2x(1+x)^s-2(x+1)\ge0$. If $1\le x\le2$, set $u=s-1/2$. Then $(x-1)^s\le1$ and $-\cos(\pi s)\le\pi u$ hold. The function $(1+2x)(1+x)^s-2(1+x)$ is increasing on this interval, and its value at 1 is at least $3\sqrt2(1+u\log 2)-4$. Hence $k\ge3\sqrt2-4+(3\sqrt2\log2-\pi)u>1/35$, where $\sqrt2>7/5,\log2>2/3,\pi<22/7,\ u<1/2$ is used.

The imaginary part on the upper half of the real axis is non-negative, $J(z)=O(|z|^{s-1})$ tends to zero at infinity. Using the minimum principle for the semicircle and letting the radius approach infinity, $\Im J>0$ holds on the upper half-plane, while the lower half-plane is given by the conjugate. Moreover, $J(1)=2^s/[s(s+1)]\le4\sqrt2/3<2$ can be determined because its logarithmic derivative is negative. Positive coefficients yield $|J(z)-1|\le J(1)-1<1$ for $|z|\le1$. Therefore, on the double-segment plane $\mathbb C\setminus((-\infty,-1]\cup[1,\infty))$, complex powers continuous with $J(0)=1$ can be taken.

Take $1\le v_0\le2$, set $e=v_0-1$. For $h,w\ge0$ and $\Re(h+iw)^e$, they are non-decreasing with $w$, since their derivative is $-e\,\Im(h+iw)^{e-1}\ge0$. Meanwhile, $\Im(h+iv)^{v_0}$ is also non-decreasing with $h$. Thus, $0\le\Im B^{v_0}\le\Im(Mh+iv)^{v_0}=v_0M^e\int_0^v\Re(h+iy/M)^e\,dy\le v_0M\int_0^v\Re(h+iMy)^e\,dy=\Im A^{v_0}$. The endpoints of the branch points are bounded, and the infinite-distance arc disappears. The Cauchy coefficient integral is transferred to the two tangent lines, yielding $[z^m]J^{v_0}=\pi^{-1}\int_1^\infty\{\Im(J(x+i0)^{v_0})+(-1)^{m+1}\Im(J(-x+i0)^{v_0})\}x^{-m-1}dx\ge0$. Multiplying by the integer powers of $J$ covers all of $r\ge1$.

<a name="s014-03"></a>

### Back to the original weights

Write $J(z)^r=\sum c_m z^m$, $x=1/n$. For $n>2$, the outer second-order difference and denominator give $n^{2p}\widetilde\rho_n=C^r(1-x)^{-r}\sum_{m\ge0,\,j\ge1}2c_m(s+m)_{2j}x^{m+2j-2}/(2j)!$. This formula is directly obtained from the even-order expansion of $(n-1)^{-s-m}+(n+1)^{-s-m}-2n^{-s-m}$. At this point, the coefficients of $c_m\ge0,\ c_0=1$ and $(1-x)^{-r}$ are strictly positive. Thus, all coefficients are strictly positive, and the constant term is $C^p$. When $x\uparrow1/2$, the monotone convergence and the continuous finite value of the original difference equation yield the equality at the endpoint $n=2$.

<a name="s014-04"></a>

### Cross 2 from the left side

Write $\eta=2-p\in[0,10^{-6}],\ r=1-\eta,\ h_0=1+s$. By the rising factorial formula and $m^\alpha\le\prod_{j=1}^{m-1}(1+\alpha/j)\le e^\alpha m^\alpha$, there is $u_m\le2m^{-h_0}$. When $m$ is odd, $u_m\ge m^{-h_0}/4$, and $U(1)=J(1)-1<0.9$, where $U=J-1$. For $j\ge2$, $|\binom rj|\le\eta/j$. In $U^j$, the index is at least $m/j$, hence $[z^m]U^j\le2j^{h_0+1}(0.9)^{j-1}m^{-h_0}$. Summation and use $\sum_{j\ge1}j^2(0.9)^{j-1}=1900$ to obtain $|c_m-ru_m|\le3800\eta m^{-h_0}$. Thus, for odd $m$, $c_m>0.24m^{-h_0}$. For even positive numbers $m$, $c_m\ge-0.0038m^{-h_0}$.

Let the coefficients of the outer and inner terms be denoted as $A_k=2\sum_{m+2j-2=k}c_m L_{m,j}$, where $L_{m,j}=(s+m)_{2j}/(2j)!$. When $k$ is odd, $A_k>0$ occurs. For an even $k$ term, there is a negative contribution. Therefore, there must be an even $m\ge2$. When $m\ge2j$ occurs, it is controlled by the $(m-1,j)$ terms of $A_{k-1}$, due to $L_{m,j}/L_{m-1,j}=(s+m+2j-1)/(s+m-1)<3$. When $m<2j$, take $(m+1,j-1)$, then $j\ge2$, with the corresponding ratio $(s+m)(s+m+2j-1)/[(2j)(2j-1)]<3$, and $(1+1/m)^{h_0}<3$. Each term is used at most twice, hence $A_k\ge-0.285A_{k-1}$. Let $\beta_i=(r)_i/i!$, and there is $\beta_{i+1}\ge r\beta_i$. When convolving with $\beta$, adjacent odd and even terms are paired, all of which are non-negative, and there is also $A_0\beta_i>0$. This proof only requires expansion in $|x|<1/2$, and finally the endpoints are obtained via monotone convergence of the total series.

<a name="s014-05"></a>

### The tail of the coefficients

For fixed $p\ge2$ the continuation of $F(x)=n^{2p}\widetilde\rho_n,\ x=1/n$ has just two branch points on $|x|=1/2$, namely $\pm1/2$. The shifted central variables are $x/(1+jx)$ and $j=-1,0,1$. Every other point lies in the zero-free region of $|z|<1$. The endpoint expansions in [Section 10](proof.md#s010) imply that if $A=1-\tfrac43\,2^{-s}$, then $[x^k]F(x)=4^p r\,2^k k^{-s-1}\{1-(-1)^k A^{r-1}/3+o(1)\}/|\Gamma(-s)|$. At each end we use $[z^k](1-z)^s\sim k^{-s-1}/\Gamma(-s)$. The remaining non-integer power exponents are strictly greater than $s$, and can be analytically extended outside the local tangent line. Therefore, the radius is exactly $1/2$.
