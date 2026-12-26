# Supporting arguments

Section numbers serve as locators within the volume. The following result and its proof appear in the [article](article.md) and [typeset paper](article.pdf).

For smooth boundary covers with positive curvature coefficient, the fractional cost has an expansion in even powers to every finite order. The ordinary cost has a periodic correction at the adjusted perimeter. These are boundary estimates.

PC-IP-01-009 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

<a name="s046"></a>

## 46. Products, joins and pyramids

<a name="s046-00"></a>

Let $g(K)$ be the infimum over $\sum_j|\tau_j|$ of all finite translation homothety coverings of $\{z_j+\tau_jK:0<|\tau_j|<1\}$, with only central reflection and scaling allowed. [Section 40](proof.md#s040) has established that any $d$-dimensional simplex $g(\Delta_d)=d$ exists. The exact values are determined below for non-simplices, as well as a propagation theorem between various classes of convex bodies. Ambrus’s conjecture 4 [R65](references.md#r65) predicts all convex bodies $g(K)\ge\dim K$. This paper does not prove the entire conjecture.

<a name="s046-01"></a>

### Theorem 33 (Exact constants of simplex direct sums)

For $P=\prod_{i=1}^s\Delta_{d_i}$ and $d_i\ge1$, let $V=\prod_i(d_i+1)$. Then

$$
g(P)=V\max_i\frac{d_i}{d_i+1}.
$$

Fix $i$, and select one vertex for each of the other factors, resulting in $V/(d_i+1)$ parallel sections of the $i$ factor. A strictly reduced copy can touch at most one of them, because the difference between two distinct vertices of a simplex in a certain centroid coordinate is 1, and the width of the positive and negative reduced copies in that coordinate is less than 1. Each section requires a ratio sum of at least $d_i$, as derived in [Section 40](proof.md#s040). The upper bound is taken as a uniform ratio $r=\max_i d_i/(d_i+1)$, and positive copies $(1-r)v+r\Delta_{d_i}$ are taken at the vertices of each factor. They cover the factor, since the maximum centroid coordinate is at least $1/(d_i+1)\ge1-r$. Taking the direct product of all vertex combinations yields $V$ copies with a ratio of $r$, thus the lower bound is achievable. In particular, the exact value of $\Delta_m\times[0,1]^k$ is $2^k m$.

The general direct product also retains the lower bound property. For $K\times L$, if a point is taken on each of the two oppositely parallel support surfaces in $L$, the two $K$ sections cannot be touched by the same strictly reduced copy simultaneously. Hence, $g(K\times L)\ge 2g(K)$ holds, and the exchange factor is also valid. If both factors satisfy the lower bound on dimension, then $g(K\times L)\ge2\max(\dim K,\dim L)\ge\dim(K\times L)$ follows. This argument relies solely on the properties of the relative support points and the sections of the direct product.

<a name="s046-02"></a>

### Theorem 34 (Affine joins)

Let $K,L$ be a positive-dimensional convex set of dimension $p,q$. Embed them in an independent coordinate subspace with heights 0 and 1, and take the convex hull of both $K*L$. The cross-section with height $u\in[0,1]$ can be written as $(1-u)K\times uL$. If $g(K)\ge p,\ g(L)\ge q$, then $g(K*L)\ge p+q+1$. Similarly, any pyramid on a positive-dimensional convex set satisfying a lower bound also has a lower bound of one more in the base dimension, which can be used iteratively. When considering only positive homothets, the assumptions for the two factors also need to be in the positive-scale version.

<a name="s046-03"></a>

### Proof

The height projection length of the copy of the absolute ratio $\lambda<1$ is $\lambda$. Therefore, the two groups at heights 0 and 1 do not intersect. The left group at height 0 is projected by the $K$ factor as a positive or negative homothety of the absolute ratio $a_j\le\lambda_j$. Even if the other factor only intersects part of the target end face, this projection is sufficient to cover the touched point. Based on the assumption of the base $A=\sum a_j\ge p$, write $e=A-p$. Define $B=\sum b_j,\ f=B-q$ at the right end in the same way. The claim follows if $e+f\ge1$. Otherwise for every $e<u<1-f$, positive copies in the left group have section scale on $K$ at most $(a_j-u)_+$. Indeed, let their height interval be $[h,h+\lambda_j]$ with $h\le0\le h+\lambda_j$. For positive orientation we have $a_j=h+\lambda_j$. If the number of elements $\le p$ is strictly less than $1-u$ for each individual element, and their sum is less than $p(1-u)$. If the number of elements $k\ge p+1$ has a sum of at most $A-ku<p(1-u)$. Therefore, $x\in(1-u)K$ can be selected and is not covered by these projections. Similarly, $y\in uL$ is also not covered by the right-side duplicate copies. In this case, $(x,y,u)$ can only be covered by copies that do not touch the end faces or by negative end face copies. The ratio of the negative copy on the left end at $K$ increases with height according to $a_j$, with a slope of 1. Its projected length at the height in $[0,1]$ is at most $\lambda_j-a_j$. The same applies to the negative copy on the right end. Adding the lengths of all these height intervals yields $1-e-f\le W-A-B$, where $W$ is the original total ratio. Therefore, $W\ge p+q+1$. The pyramid only needs to retain the left-end group. All other copies are projected over the entire height, yielding $1-e\le W-A$. This also avoids the scaling cost associated with defining the base in zero-dimensional space.

For example, ellipsoids, simplices, and proven centrally symmetric planes allow repeated operations of direct product and connection. This holds for any number of pyramid-like figures as well. The proportional relationship can be extended to the initial body classes using Soltan–Vásárhelyi [R67](references.md#r67)’s planar results. The proportional conclusions in this paper were not directly used as a mixed symbol theorem for non-centrally symmetric convex disks.

<a name="s046-04"></a>

### One factor is an ellipsoid, and the other factor is arbitrary

If $K=P^p\times E^q$ and $p\ge1,\ q\ge2$, then $W>2\max\{q,p+1\}\ge p+q+1$. First, fix two antipodal points of $P$. The resulting two sets of ellipsoidal fibers cover each other without overlap. The costs of each set are strictly greater than $q$, using the ball covering theorem of Glazyrin [R73](references.md#r73). Then, $E$ is affine transformed into a unit ball, and the unit circle in its central two-dimensional cross-section is taken with a uniform measure. A ball of scale $\lambda$ covers at most the fraction $\arcsin\lambda/\pi<\lambda/2$ of the circumference. For every point on the circle the corresponding fiber $P$ meets at least $p+1$ copies by the antipodal covering lemma of [Section 40](proof.md#s040). Integration gives the second lower bound. The prism argument proves $q=1$. If $P$ has $a$ pairwise antipodal points, the first lower bound can be replaced by $aq$.

<a name="s047"></a>

## 47. Integral versus fractional covering costs

<a name="s047-01"></a>

### Theorem 35

Let $O_d=\{x:\|x\|_1\le1\}$, $d\ge3$. Let $\eta_d$ be the unique root of $(d+\eta)(1/2+\eta)^{d-1}=1$ at $(0,1/2)$. The total proportion $W$ of the strictly shrinking homothety covering by any finite band symbols satisfies

$$
W\ge d+\eta_d>d,\qquad \lim_{d\to\infty}\eta_d=1/2.
$$

On the other hand, when allowing non-negative weights to be assigned to each copy such that the total coverage weight at each point is at least 1, the infimum of the minimum weighted ratio equals $d$. These two problems allow arbitrary ratios, differing from the [R47](references.md#r47) problem involving a fixed number by Joós. The exact optimal value for integer coverage in $d\ge3$ has not been determined.

The vertices of the graph are $\pm e_i$. Points on different axes are connected by an edge, totaling $H=2d(d-1)$ edges. The parameter length for each edge is 1. If two edges do not share a vertex, the $\ell^1$ distance between any two points is 2, because the non-zero coordinates of the two points do not have a common axial vertex with the same sign. Therefore, the edges touched by each copy of radius $r<1$ must share a common vertex. In such edge families in simple graphs, they always belong to a star or a triangle. The parameter length covered by each edge by the sphere is at most $r$, since the whole edge norm has length 2. Each sphere encounters at most $2(d-1)$ edges, and the integral is given by $W\ge H/[2(d-1)]=d$. This also holds for fractional weights.

Take a sphere with the maximum radius $R$. If its touching edge family lies within a star centered at $v$, removing $v$ allows a Hamilton cycle to be formed at the remaining $2d-1$ vertices. For example, when removing $+e_1$, sequentially select $-e_1,+e_2,\ldots,+e_d,-e_2,\ldots,-e_d$ and then return to the starting point. Each of the remaining spheres touches at most two cycle edges, since the cycle length is at least 5, and there are at most two edges between the stars or triangles on the graph and the cycle. This circle is completely unaffected by the removed ball, hence $W-R\ge d-1/2$. If the touching edge family is triangular, the reflection coordinates make all three vertices positive, taking the matching $+e_i$ to $-e_{i+1}$ (cyclic indices). Each ball touches at most one matching edge, and the selected ball touches none at all, which is a stronger $W-R\ge d$. Balls that do not touch any edge can also use any matching. The volume relationship gives $1\le\sum r_j^d\le R^{d-1}W$, hence $1\le W(W-d+1/2)^{d-1}$. The existence, uniqueness, and limits of roots are determined by monotonicity and $(d+\eta)(1/2+\eta)^{d-1}\to0$ on the left side when $0<\eta<1/2$ is fixed.

<a name="s047-02"></a>

### General upper bound for fractions

Any polyhedron $P$ with $V$ vertices has a signed fractional covering cost $\le V/2$, and a positive copy is sufficient. For each vertex $v$, take $(1-r)v+rP$ according to the Lebesgue weight on $0<r<1$. If $x=\sum_v p_vv$ is any convex combination, then $r\ge1-p_v$ contains $x$ as a component. Thus, its total coverage weight is at least $\sum_vp_v=1$, with a cost of $V\int_0^1r\,dr=V/2$. If only finite weights are allowed, take $r=h/N,\ 1\le h<N$, with weights of $1/N$. The coverage weight is at least $1-V/N$. Rescale all weights by the reciprocal of this lower bound and let $N\to\infty$. On the cross-polytope $V=2d$, it coincides with the lower bound of edge measure. On this body the maximum admissible barycentric coefficient of vertex $v$ in a representation of $x$ is $(1-\|x\|_1)/2+(v\cdot x)_+$.

<a name="s048"></a>

## 48. The covering cost of a hypersimplex

<a name="s048-01"></a>

### Theorem 36

Let $P=\Delta(k,n)=\{x\in[0,1]^n:\sum x_i=k\}$, $2\le k\le n-2$ have dimension $n-1$. Write $V=\binom nk$. Then the supremum of the signed fractions covering all parameters is

$$
g_{\rm frac}(P)=\min\left\{\tfrac12\binom nk,\binom n{k-1},\binom n{k+1}\right\}=:B_{k,n}.
$$

When $3\min(k,n-k)\le n+1$, the usual non-weighted cover also satisfies $g(P)=B_{k,n}$. This infimum does not have a finite cover within this range. For example, for each $n\ge5$ and $g(\Delta(2,n))=n$, but the ratios and of each finite cover are strictly greater than $n$. In the strict intermediate range $3\min(k,n-k)>n+1$, the non-weighted infimum is strictly greater than $V/2$, and the value of the gap is unknown. Finally, an independent compactness proof is provided.

<a name="s048-02"></a>

### Unified lower bound

Using the indicator vector of $k$ elements as vertices, edges are connected when two points are exchanged once, resulting in a Johnson graph. Each exchange edge causes a change of $t,1-t$ in both coordinates simultaneously, $0\le t\le1$. There are a total of $V k(n-k)/2$ edges. A copy with an absolute ratio of $\lambda<1$ has a width of $\lambda$ in each coordinate. Therefore, among all the fixed coordinates of the edges it touches, 0 and 1 cannot appear in the same coordinate. These requirements are combined into a common binary vector $v$. If an edge is touched, $|v|$ must be one of $k-1,k,k+1$. $|v|=k$ refers to all such edges belonging to the star of that vertex, at most $k(n-k)$ edges. $|v|=k-1$ refers to the clique of $k$ elements containing the $(k-1)$ set, at most $\binom{n-k+1}{2}$ edges. $|v|=k+1$ The number of pairs is at most $\binom{k+1}{2}$. The length covered by each edge is at most $\lambda$. Dividing the total number of edges by the maximum number of edges among the three categories yields exactly $B_{k,n}$. The same summation applies to non-negative fractional weights.

<a name="s048-03"></a>

### Near-optimal coverage

Take $\varepsilon>0$ to be sufficiently small. For each $(k-1)$-element set $S$, take a positive copy $a+(1-\varepsilon)P$ with a ratio $1-\varepsilon$. $a_i=k\varepsilon/(k-1)$ when $i\in S$, and the others are 0. The sum of the coordinates of all copies remains $k$. If there are at most $k-1$ coordinates in point $x\in P$ that exceed $1-\varepsilon$, then $S$ of the largest coordinates are selected to include them. The $k$ largest coordinate is at least $1/(n-k+1)$, and since the sum of the first $k-1$ coordinates is at most $k-1$, all selected coordinates under $\varepsilon$ are not less than $a_i$. Other coordinates also satisfy the required upper bounds. If at least $k$ items exceed $1-\varepsilon$, and there are $k$ items when the size is small $\varepsilon<1/(k+1)$. The sum of the remaining coordinates is less than $k\varepsilon$. Thus, it falls within $(1-k\varepsilon)v+k\varepsilon P$ of the corresponding vertex $v$. By adding all $V$ such small copies, the total cost becomes $\binom n{k-1}(1-\varepsilon)+Vk\varepsilon$. Let $\varepsilon\downarrow0$, and take $x\mapsto\mathbf1-x$, giving an unconstrained upper bound $\min\{\binom n{k-1},\binom n{k+1}\}$. The general fraction upper bound in [Section 47](proof.md#s047) provides $V/2$. By comparing binomial coefficients, the claimed parameter range can be obtained. Taking the four-dimensional $\Delta(2,5)$ as an example, $0<\varepsilon<1/8$ yields five copies of the ratio $1-\varepsilon$ and ten vertices of the ratio $2\varepsilon$, with a total cost exactly $5+15\varepsilon$. The lower bound is 5.

<a name="s048-04"></a>

### Why finite coverage cannot be equalized

Equality forces each copy of positive scale to meet the maximum possible number of edges and cover a length of $\lambda$ on each edge it meets. For a full clique of type $(k-1)$ each exchangeable coordinate is fixed at zero on another edge met by the same copy. Its projection in $P$ therefore has upper endpoint at most $\lambda$. Covering an exchange edge requires $t,1-t\le\lambda$, leaving length at most $(2\lambda-1)_+<\lambda$. The argument for type $(k+1)$ is identical. Here, the graph must be a complete graph. The enhanced length boundary cannot be applied to copies that only touch a single edge. If the maximum size can only be either of these two cases, it is contradictory. Otherwise, each copy can only use a complete vertex star. By exchanging edges along $i\in A,j\notin A$ starting from $v=\mathbf1_A$, if the two coordinate projections are $[L_i,U_i],[L_j,U_j]$ and the segment of length $\lambda$ requires $[1-U_i,1-L_i]=[L_j,U_j]\subset[0,1]$. Additionally, the edges are frozen such that position $i$ is 1 and position $j$ is 0. Therefore, this interval must be $[0,\lambda]$. Each copy then falls into the vertex box $x_i\ge1-\lambda\ (i\in A),\ x_j\le\lambda\ (j\notin A)$. No positive-length overlaps are allowed on the edges, so each star has at most one copy. All vertices must be covered, hence each star has exactly one. The sum of the ratios of adjacent stars is 1, and the connected Johnson graph with triangles forces all to be $1/2$. However, taking $k-1$ coordinates as 1 and the rest as $1/(n-k+1)<1/2$, this point does not belong to any of the above semi-scale vertex boxes. Contradiction.

<a name="s048-05"></a>

### The lower bound of the strict intermediate range also has gaps

Suppose $h=k(n-k)$, so that both cliques have strictly fewer than $h$ edges. Assume a finite cover with $W_\nu\downarrow V/2$. For each ball define its deficit as $h\lambda$ minus the total edge length it covers. These deficits are nonnegative. The sum of the deficits and the total excess coverage length on the graph equals $h(W_\nu-V/2)\to0$. Discard copies disjoint from $P$, order the others by decreasing scale and pad with zeros. The ratio of $j$ terms is at most $(V/2+1)/j$. Take the diagonal subcolumns term by term, so that the ratios, translations, signs, edge types, and the closed segments (or empty sets) covering each edge converge. Bounded translations arise from intersection properties. Each positive limit radius must be a complete star type, and the length of the limit segment for all $h$ star edges is equal to that radius, even if the limit is 1. Taking the limit along the original edge types, by comparing the upper interval segments, these limit segments all start from the star tip. The same star cannot have two positive limits, otherwise there will be non-eliminating repeated lengths in the original coverage.

For any $\gamma>0$, the parameter segment $[\gamma,1-\gamma]$ of an edge is strictly positive in distance from all other closed edges. The sufficiently small copies that touch the segment copy only one side due to diameter constraints, and their deficit is at least $(h-1)\lambda$. Thus, the total length covered by these small balls on the segment approaches zero, rather than multiple tiny copies compensating for a missing edge. The number of balls that can touch the remaining segments has a uniform upper bound, which is taken care of by the positive limit terms above. Let $\gamma\downarrow0$, where the limiting star segments on each edge exactly cover the edge without any positive length overlap. Therefore (with no positive limit, the radius is zero), the sum of the radii at both ends of each edge is 1, implying that all are $1/2$. These $V$ positive limit terms have been exhausted by $V/2$, so the remaining terms tend to zero in proportion. These semi-scale limit boxes do not cover the points given in the previous section. Due to the finite union compactness, a relative interior light shift toward $P$ leaves a positive volume ball. The large copy of the original sequence also eventually loses this ball. The total excess volume is at most $\mathrm{vol}(P)(\sum_{\rm  remainder }\lambda)^{n-1}\to0$, which is contradictory. This argument is deliberately not used when stars and clusters coexist, because complete clusters tending to 1 do not produce a unified deficit in such cases.

<a name="s049"></a>

## 49. Hanner polytopes and convex bodies defined by graphs

<a name="s049-01"></a>

### Theorem 37

Any real Hanner polytope $P$ satisfies $g(P)\ge|\mathrm{vert}\,P|/2\ge\dim P$, and the fractional covering cost is exactly $|\mathrm{vert}\,P|/2$. Start from symmetric line segments and iterate Cartesian products ($\ell_\infty$ sums) and convex hulls of the two factors placed in complementary subspaces ($\ell_1$ sums). See Hanner’s original work [R74](references.md#r74) and Kim’s research on this type of polyhedron [R75](references.md#r75). The lower bound here involves only the covering on the edges.

In the norm with $P$ as the unit ball, two distinct vertices, a vertex and a nonincident edge, and two edges with no common vertex can each lie on a pair of opposite support surfaces, with a constant distance of 2. This can be constructed inductively. In the direct product, only one factor is active. Different fixed vertices belonging to the same active factor can be separated using a fixed factor, while two edges belonging to different active factors have a common vertex if both their fixed vertices lie on the active edge of the other. Otherwise, they are separated using the vertex and the nonincident edge. In a free sum, an edge is either a true edge of a single factor or a crossing edge formed by two factors with one vertex each. Between different factors, two functionals with norm at most 1 can be combined into a dual functional with norm at most 1. Two non-intersecting crossing edges can separate distinct vertices in each factor. One internal edge and one crossing edge separate the internal edge from the corresponding non-associated vertex, while the other factor takes the desired sign support value. Two internal edges are supported either by the same factor or by different factors, using inductive or independent support respectively. The same applies to vertices and edges, as well as the case of two vertices. There are no exceptions for single line segments where there are non-associated vertices and edges.

Its vertex graph also contains perfect matchings. The direct product requires a matching of one factor per fiber. Freedom preserves two matchings when both factors are at least two-dimensional. If one factor is a line segment, it is no longer a true edge in freedom and middle, and this old edge is replaced by two new vertices connected to the endpoints of a matching edge of the other factor. The two line segments take a pair of opposite sides of a quadrilateral. Each strictly reduced copy touches at most one matching edge, and along any side, it covers at most a parameter length $\lambda$ (the endpoint distance is 2). The integral gives the required lower bound. A centrally symmetric polyhedron with $d$ dimensions spanning all space has at least $d$ vertices. The upper bound is given by the vertex construction in [Section 47](proof.md#s047).

<a name="s049-02"></a>

### Graph bodies and their covering functionals

For the finite graph $G$, let $\mathcal M(G)$ denote the maximal independent set in the included sense. In $\mathbb C^n$, take the convex hull $K_G$ of all coordinate unit disks supported on $S\in\mathcal M(G)$. This type and illumination number are described in Section 4 of the Hexagon manuscript [R76](references.md#r76). The actual strict reduction covering of this type is proposed in this paper.

$$
W>\sum_{S\in\mathcal M(G)}2^{|S|}\ge 2n=\dim_{\mathbb R}K_G.
$$

This does not treat the illumination number or fractional illumination number as a coverage ratio. Take the torus $T_S$ corresponding to each $S$ (the active coordinate modulo is 1, and the rest are zero). Different maximal independent sets $S,R$ are not independent, so there are adjacent $i\in S\setminus R,j\in R\setminus S$ among them. The whole body satisfies $|z_i|+|z_j|\le1$. By selecting a real support functional based on the phase of the two given points, each point can obtain $+1,-1$. Therefore, the same small copy cannot intersect two such tori. On $T_S$, use a uniform independent phase measure. A planar disk of radius $\lambda$ can intersect the unit circle at most with a arc length ratio of $\arcsin(\lambda)/\pi<\lambda/2$. The coordinate projection of each copy has a cutting weight strictly less than $(\lambda/2)^{|S|}\le\lambda/2^{|S|}$, which can be obtained by area integration over each ring. Finally, $2^h\ge2h$ and all vertices lie within some maximal independent set.

The same structure can replace the disk by any centrally symmetric convex block $B_i$. Suppose every cover of its boundary by smaller homothets has sum of scales at least $b_i$. For each $S$, take the boundary direct product with support $S$. The aforementioned antiparallel separation still holds. Fix $i\in S$, and assign each of the remaining blocks a pair of antipodal points with equal weight. The covering cost of the $i$ th fiber block for each constant value is at least $b_i$, and any small block can at most touch one of the pair of claws. The average value is

$$
W\ge\sum_{S\in\mathcal M(G)}2^{|S|-1}\max_{i\in S} b_i.
$$

If $b_i\ge\dim B_i$, then the lower bound of the dimension of the entire solid is derived. Examples include cross-polytopes with dimension at least 2, cubes, and ellipsoids with corresponding spherical covering boundaries. A single solid interval has only two boundaries, and thus it cannot be automatically assigned $b_i=1$.

<a name="s053"></a>

## 53. Sources on graph bodies and lattice transitions

<a name="s053-01"></a>

### Graph bodies and illumination

The [Hexagon preprint](references.md#r80) by Alon Schejter, “Illumination of several families of complex convex bodies”, studies the same [complex graph bodies](references.md#r76) as Section 49. It discloses AI assistance. Its illumination results concern the number or weight of directions. The proofs here also account for the contraction ratios of the copies.

<a name="s053-02"></a>

### Problem statements and prior work

Fejes Tóth’s original problem [R77](references.md#r77), Ambrus’s negative simplex theorem and mixed propositions [R65](references.md#r65), Glazyrin’s spherical cap theorem [R73](references.md#r73), and Hanner’s recursive polyhedra [R74](references.md#r74) are examined separately. It was also compared with Joós' journal paper on the number of copies of cross-polytope [R47](references.md#r47) and Liu, He, and Wu's paper on finite attainment [R48](references.md#r48). The latter studies different problems involving a given number of copies, the minimum common scale, and the sum of the ratios of the number of copies and the scale changes allowed in this paper. This paper, based on super simplex, Johnson diagram, homothety coverage ratio, fractional coverage, Hanner polytope, and the names and keywords of the original problem, did not find a prior proof that covers the entire conclusion of [Section 48](proof.md#s048). No claim of priority is made.

The original preprint by Štampach–Waclawek [R26](references.md#r26) and the preliminary second-order counterexample for 5.6(iii) [R2](references.md#r2) concern the alternative weight. [Study 004, Sections 51 and 52](https://github.com/yangyangguang1991-tech/inequality-problems-01/blob/v1.0.0/entries/PC-IP-01-004/proof.md#s051) address when the actual weight changes sign at lattice points moving with the order. This issue is more detailed than finding a single counterexample, and differs from when the coefficients become negative. The geometric argument in [Section 48](proof.md#s048) can be reviewed independently and does not rely on these complex analysis estimates.

<a name="s053-03"></a>

### The comparison class

A dual measure proves a lower bound by integration against each allowed copy. Optimality among measures with a prescribed product structure need not persist when that restriction is removed.

<a name="s053-04"></a>

### Limits of the argument

The general signed covering conjectures for convex bodies and for planar convex bodies remain open here. For hypersimplices in the strict intermediate range we prove a gap above the fractional cost without determining its size. The cross-polytope problem at $d\ge6$ with $2d+5$ equal-scale copies also requires further analysis. The auxiliary sign tests cover only the stated deviation range. Conclusions involving higher-order terms or fixed real exponents are not considered as comprehensive parameter classifications.

<a name="s055"></a>

## 55. Ordinary and fractional costs for the Birkhoff polytope

<a name="s055-01"></a>

### Theorem 42

Let $P=B_n$ be the convex hull of all $n\times n$ permutation matrices, $V=n!,\ n\ge3$. Use the definitions in [Sections 46](proof.md#s046) and 47. $g$ is the ratio and infimum of ordinary finite coverings, while $g_f$ allows assigning non-negative weights to each copy, with the total weight covering each point being at least 1. Both are allowed in reverse order.

$$
g_f(B_n)=\frac{n!}{2},\qquad g(B_n)\ge\frac{n!}{2}\left(1+\frac1{168}\right).
$$

The first formula provides the lower bound for finite weighted coverings, and the minimum achievable value for general Borel weighted coverings. The following section describes the total measure optimization. $B_2$ is an interval, and both costs are 1. The classical vertex graph of the permutation matrix is presented in Brualdi–Gibson [R82](references.md#r82).

<a name="s055-02"></a>

### Edges and coordinates

When two permutations differ by a transposition or a 3-cycle, the segment connecting them is an edge of $P$. After fixing the common zero position at both ends, the allowed perfect match forms an even alternating cycle in different parts. Selecting one of the positions forces the entire cycle to be alternately selected, thus there are only two endpoint permutations. Each edge is parameterized by the interval $[0,1]$. At least one coordinate has an endpoint difference of 1, and the projection lengths of the positive and negative copies at each scale $r$ are both $r$. Therefore, the length on an edge is at most $r$. The transposed edge is weighted with $w=2$ ($n=3$) or $w=1$ ($n\ge4$), while the three-cycle edge is weighted with 1. The sum of the edge weights of the relevant edges for each vertex is $H=w\binom n2+2\binom n3$, and the total weight of all edges is $VH/2$.

The edges touched by the same copy are compatible with each other at the fixed binary coordinates on those edges, since $r<1$. The specified coordinates can be arbitrarily complemented into a binary matrix $U$. If $U$ is a permutation, the even cycle property implies that each touched edge has it as an endpoint. If $U$ is not a permutation, the total compatible edge weights are at most $H-1$. To prove the latter, rows other than 1 are called bad rows. If the sum of all rows equals 1, transpose it so that there is at least one bad row. The two or three active rows must contain all bad rows. After fixing the set of active rows, if the external rows form a valid partial match, the remaining columns are determined. A two-row group provides at most one transposition edge. The six three-cycle edges of a three-row group lie in the odd and even triangles of $S_3$. A single edge excludes the three positions in the third permutation of the same triangle across three by three blocks.

There is exactly one bad row, and at most $n-1$ transpositions. Each of the other two rows in a three-row group has a designated 1. If they are outside the active rows, they are incompatible. When in different columns, the two positions belong to the same permutation, while in another parity class, they belong to two different permutations. Therefore, the third excluded permutation has at most $2+1=3$ choices. When in the same column, there are at most $1+1=2$ choices. The total number of three-cycle transpositions is at most $3\binom{n-1}2$. There are at most one transposition edge for two bad rows, and at least one 1 exists in each of three row groups. Thus, the total number of three-cycles is at most $4(n-2)$. For at least three bad rows, there are no transposition edges, and at most one three-row group provides six edges. For $n=3$, the three types of weights are at most 7, 6, and 6 respectively, all of which are less than $H=8$. For $n\ge4$, the sum of a bad row and $H$ is at least $\tfrac23(n-3)\binom{n-1}2>0$. The other two have $1+4(n-2)<H,\ 6<H$. The integer edge weights yield a deficit of at least 1.

<a name="s055-03"></a>

### Fractional cost

The weighted edge length covered by each copy is at most $Hr$. Integration along each edge, or using Tonelli's theorem for Borel weights, yields $g_f\ge V/2$. For each vertex $v$, take the Lebesgue measure on $0<r<1$ and obtain $(1-r)v+rP$. If $x=\sum p_vv$, all copies of $r\ge 1-p_v$ at that vertex cover $x$, the total weight is at least $\sum p_v=1$, and the total cost is exactly $V/2$. Place $1/M$ weights on $r=j/M,\ 1\le j<M$, and the total weight of the points is at least $1-V/M$. After unifying and increasing the weights, $M\to\infty$ yields a finite weighted upper bound.

<a name="s055-04"></a>

### The gap in ordinary coverage

If a copy touches all the aforementioned relevant edges that form a vertex, it is said to cover a complete star for that vertex. The total edge weight touched by the remaining copies is at most $H-1$. The ordinary covering cost is written as $V/2+E$. The size and notation of the latter type of copies are $B$, while those of the former type are $R_v$ according to the size and notation of the star center. On edge $e=vw$, the sum of the actual lengths of the latter type of copies is denoted as $b_e$. There is $b_e\le B,\ \sum w_e b_e\le(H-1)B$, and covering the entire edge requires $s_e=R_v+R_w-1+b_e\ge0$. The sum yields $\sum w_e s_e\le HE-B$, especially $B\le HE$. Each vertex $v$ lies in a triangle $v,u,w$ generated by a three-cycle, with the side equations being two plus one minus

$$
2R_v\le1+s_{vu}+s_{vw}+b_{uw}\le1+HE.
$$

The copy of the complete star contains a 1 at every position 1 in $v$, as it is always possible to choose a permutation edge that does not change that row. Therefore, each point in the copy has a value of at least $1-r\ge(1-HE)/2$ at these positions. Let $J$ be the full $1/n$ matrix. If $HE<(n-2)/(3n-2)$, there exists a $q>B$ such that $1/n+(1-1/n)q<(1-HE)/2$. Thus, $J+q(P-J)$ is only covered by the remaining copies. The projection length of any of its coordinates is $q$. The sum of their scales must be at least $q$, which contradicts $B<q$. This is first given as $g(B_n)\ge V/2+(n-2)/[(3n-2)H]$.

<a name="s055-05"></a>

### Fixed relative gap

Fix the permutation values of row $4,\ldots,n$, resulting in $n!/6$ faces of $B_3$ dimension. The values of different faces at a fixed coordinate are 0 and 1, and any strictly reduced copy touches at most one of them. The count of $n=3$ is repeated within each face. Only three rows and three columns are used on the faces. Even if the shape of the general copy intersects this face changes, its coordinate width remains at most $r$. The 1-coordinate of each active star is still fixed by a transposition edge. If the scale sum of the surface is $3+E_F$, the above argument is given by $H=8$, the central active coordinate $1/3$, the projection length of the active coordinate of the small surface $q$, and $8E_F\ge1/7$. By summing over each surface, the relative differences of the theorem are obtained.

<a name="s055-06"></a>

### Characterization of fractional optimal measures

At each vertex, a uniform positive vertex cap $tv+(1-t)P$ $0<t<1$ is placed. All measures reaching $V/2$ are precisely given by such a construction, where the distribution $t$ is a symmetric probability measure with respect to $1/2$, and its cumulative distribution function $F$ satisfies $F(a+b)\le F(a)+F(b)$ ($a,b\ge0,\ a+b\le1$). The uniform distribution is equal. Another continuous family is $F(s)=s+\alpha\sin(2\pi s)$ $0<\alpha\le1/(2\pi)$. Subadditivity follows from $\sin(2\pi a)+\sin(2\pi b)-\sin(2\pi(a+b))=4\sin(\pi a)\sin(\pi b)\sin(\pi(a+b))$.

Indeed, when equality holds, the non-negative deficit integral of each individual is zero. Almost every copy contains a full star, and the length of each star edge is exactly $r$. Measured along the edge from the center of the star, the intersection falls at $[0,r]$, because a certain 1 coordinate of the variation remains fixed at 1 on the other star edge. When filled completely, it contains the entire $[0,r]$. Each coordinate can be frozen or changed on a transposition edge. Thus, the projection of each zero position is exactly $[0,r]$, and the projection of each one position is exactly $[1-r,1]$. The positive copy must be $(1-r)v+rP$. If the negative copy intersects, the sum of its displacement matrix rows must be $1+r$, but the sum of the rows for the projection endpoints is $1+(n-1)r$; $n\ge3$ excludes this case.

Let the cumulative mass of $t=1-r$ on each star be $F_v(s)$. The finite cost holds for $F_v(s)<\infty$ with respect to $s<1$, and $F_v(0+)=0$. Equality along each edge holds for $F_v(s)+F_w(1-s)=1$ almost everywhere. The graph is connected and contains triangles, hence the equality and right continuity. All $F_v$ are equal, $F(1-)=1$. The probability measure is symmetric with respect to $1/2$. Consider the triangle formed by $\mathrm{id},(12),(23)$, with the remaining rows fixed. The three permutations allow only the union of positions, and only these three permutations are supported. Each of them has a dedicated 1 coordinate, which is $(2,2),(1,2),(2,3)$. The centroid coordinate is $(a,b,1-a-b)$ for points satisfying $F(a)+F(b)+F(1-a-b)\ge1$. First, combine the continuity conditions with the edge equations, then take the limit from the right, yielding the subadditivity at $a+b<1$, which is directly obtained from edge coverage at $a+b=1$. Conversely, the covering weights at each $x=\sum p_vv$ are at least $\sum F(p_v)\ge F(1)=1$, and symmetry implies a cost of $V/2$. The finite support is zero before the first positive jump point, and subadditivity leads to $F(1)=0$. Therefore, a finite weighted coverage cannot be equalized.

<a name="s056"></a>

## 56. Fractional cost for complex graph bodies

<a name="s056-01"></a>

### Theorem 43

Let the finite simple graph $G$ have at least one vertex, and $\mathcal M$ be its maximal independent set family. For each $S\in\mathcal M$, take a unit multi-disk with support on $S$ in $\mathbb C^n$. Their convex hull is denoted as $K_G$. If the total covering weight of each point is at least 1, then the infimum of the weighted proportion sum is

$$
g_f(K_G)=W_G=\sum_{S\in\mathcal M}2^{|S|}.
$$

Both finite and Borel weighted coverings can approximate this value, and any practical coverage cost strictly exceeds it. This class of bodies and the fractional illumination equation originate from a recent paper on human-machine collaboration. The following lower bounds and the steps to transform the direction into a truly strict reduction coverage determine the proportional cost. See [R80](references.md#r80) for the source explanation and Theorem 6 [R83](references.md#r83) in the original paper. See also Naszódi’s paper on fractional illumination [R84](references.md#r84).

At each activity coordinate, modulo 1 is applied to obtain the torus $T_S$, which is assigned a Haar measure. There are adjacent $i\in S\setminus R,\ j\in R\setminus S$ among different maximal independent sets $S,R$. The entire convex set satisfies $|z_i|+|z_j|\le1$. By taking the phase of the two torus points as a real linear functional, the two can respectively take support values $+1,-1$. Thus, a copy of the scale $r<1$ touches at most one torus. If $h=|S|$, the radius $r$ of the coordinate projection of the disk covers at most a arc length ratio $\arcsin(r)/\pi$ on the unit circle, then the Haar measure is at most $(\arcsin(r)/\pi)^h<r/2^h$. By weighting with $2^h$ and performing cyclic arean integrals, a lower bound and its strictness are obtained. When the cost is limited, a non-zero covering measure can be decomposed into a finite number of finite measure sets according to $r\ge1/j$, and the deficit integral, which is strictly positive everywhere, is also strictly positive.

Take $m\ge1,\ N=2m+1$. For each $S$, take $N$ equally spaced unit phase values for each coordinate, combine them into directions $d$. The remaining coordinates are zero, with weight $m^{-|S|}$ per direction. For any $x\in T_S$, each coordinate has at least $m$ phases that form obtuse angles with $x_i$. The direction obtained by selecting these phases has a total weight of at least 1, and for sufficiently small $t>0$, each active coordinate modulus of $x+td$ is strictly less than 1. This point belongs to some $\lambda K_G,\lambda<1$, thus it lies inside. The convex hull of the torus is the set of all $K_G$. If any point on the torus is expressed as a finite convex combination, the direction that illuminates a positive coefficient term also illuminates that point, as follows from the definitions of convexity and interiority.

For each point, a direction with a total weight of at least 1 is selected, and it falls within some $\lambda_i K_G$ during the same small step size $t_i>0$, $\lambda_i<1$. The same selection applies to a relative neighborhood of that point. A finite neighborhood subcover is taken due to compactness, denoted as $t=\min_i t_i$. For $y\in K_G$ in the selected neighborhood, there is $y+td=(1-t/t_i)y+(t/t_i)(y+t_i d)$. Taking $\lambda=\max_i[1-(t/t_i)(1-\lambda_i)]<1$, a finite number of $-td+\lambda K_G$ satisfy the covering weight condition at each point. The total cost is at most $\sum_S[(2m+1)/m]^{|S|}\to W_G$.

<a name="s062"></a>

## 62. Products of smooth centrally symmetric disks

<a name="s062-01"></a>

### Theorem 47

For $h\ge1$ let $K=K_1\times\cdots\times K_h$, with each $K_i$ a smooth centrally symmetric convex disk. "Smooth" means that each boundary point has a unique supporting line. For finite covers by translates of strictly smaller homothets of either sign, the infimum of the sum of absolute scales is

$$
g(K)=2^{h+1}-2.
$$

Every finite cover strictly exceeds this value if each factor is strictly convex. The additional argument in the article removes the strict convexity hypothesis for smooth factors. For the direct product of any centrally symmetric planar convex set (which may have corners), the same number remains a lower bound. In particular, the ordinary cost of the polydisk $D^h$ is exactly $2^{h+1}-2$, while the fractional cost in [Section 56](proof.md#s056) is $2^h$. These two numbers for the bidisk are 6 and 4, respectively.

<a name="s062-02"></a>

### Measure on the planar boundary

Let $B$ be a strictly convex, smooth, zero-centered convex disk, regarded as the unit ball of its gauge norm, and take the boundary arc length probability $\mu$. It can be expressed in Euclidean arc length. If $C=z+rB,\ 0<r<1$, then $\mu(\partial B\cap C)<r/2$. The following proof provides a Euclidean arc length certificate that is compatible with the norm arc length version. For the existing theorem on the ratio of unit arc chords, see Geometric dilation of closed curves in normed planes [R94](references.md#r94).

The outward normal $u$ of each point belonging to the intersection satisfies $\langle u,z\rangle\ge(1-r)h_B(u)>0$, and $h_B$ is the support function. Therefore, this compact intersection lies within a segment of an open half-plane (with the endpoints being the tangency points of the support tangents parallel to $z$, and they are mutual central symmetric points). Take the shortest boundary arc $\Gamma$ enclosing the intersection point. Both endpoints $x,y$ belong to the intersection. The cases of empty set and single point also hold directly. Let $q=\|x-y\|_B/2\le r$, $B'=(x+y)/2+qB$. Both endpoints lie on the boundary of the two convex disks. When two strictly convex homothetic disks of unequal size have two distinct common boundary points, one of the boundary arcs connecting them lies within the smaller convex disk. Due to $q<1$, this arc cannot contain an antipodal pair of $B$. Thus, it is exactly $\Gamma$.

To verify the above intersection properties, take the center of the positive homothety as the origin. If the center lies within the large convex disk, strict convexity implies that the small disk is at most tangent to the center. If it lies outside, choose coordinates such that the large disk is at $X>0$. The projection transformation $(X,Y)\mapsto(Y/X,1/X)$ transforms it into a strictly convex disk, with the vertical cross-section written as $[a(u),b(u)]$. $a>0$ is strictly convex, while $b$ is strictly concave. The same vertical cross-section for the small disk is $[a(u)/q,b(u)/q]$. The two intersection points correspond to the two zeros of $b-a/q$, and the upper boundary between them lies within the small disk. This also indicates that there is no common boundary arc outside the two intersection points.

By connecting $\Gamma$ with its arc reflected around $(x+y)/2$, a closed convex curve in $B'$ is obtained. Indeed, the two arcs are on opposite sides of the chord. The tangential angle of $\Gamma$ rotates at most $\pi$, while the tangential angle of the reflection arc increases by $\pi$. The turning at the junction is also non-negative. The convex set enclosed by this curve is a proper subset of $B'$, since the interior points of $\Gamma$ lie inside $B'$. The perimeter of a planar convex set is strictly monotonic with respect to inclusion, which can be seen from the integral of the projection width of the perimeter. Thus, we obtain $2\,\mathrm{length}(\Gamma)<q\,\mathrm{per}(B)\le r\,\mathrm{per}(B)$, yielding the required measure bound.

<a name="s062-03"></a>

### Integrate over a coordinate circle

Put $I_k=2^{k+1}-1$ for $k\ge0$, in particular $I_0=1$. Rotem, Schejter, and Slomka prove that covering the $k$-dimensional torus with products of open semicircles requires at least $I_k$ such products. The boundary points of a smooth convex disk determine the open semicircles of illuminating directions based on their outward normal. Even if the support surface contains line segments, every normal still has a support point. At a covered boundary point, the displacement of the strictly smaller copy has strictly positive inner product with the outer normal. Thus the normals lie in an open semicircle. A product of $k$ factors consequently needs at least $I_k$ copies. See Theorems 1.4 and 1.6 in [R95](references.md#r95).

Fix one boundary point of the first factor $x$. All projections covering copies of $x$ must provide a complete coverage on the fibers of the remaining $h-1$ factor, with a minimum of $I_{h-1}$ such coverages. Using the above arc-length probability integral, we obtain $\sum_jr_j>2I_{h-1}$. For a general centrally symmetric convex disk, take a centrally symmetric, smooth, and strictly convex approximation, for example, smoothing the support function and adding a small disk. If the limit body inherently has a total cost below the lower bound with a finite covering, each copy is slightly enlarged around the interior point so that its interior still covers the limit body at a total proportion below the lower bound. For sufficiently close approximation bodies, the same translation and scaling continue to cover, as compactness provides a positive residual for the open covering, and the support function’s uniform convergence provides a corresponding internal residual for the copies. Approximate the factors separately and take their product. This proves the lower bound for products of arbitrary centrally symmetric convex disks.

<a name="s062-04"></a>

### Remove one illuminating direction

Cover the $h$-dimensional torus of normals by $I_h$ products of open semicircles. Remove one product. The compact set left uncovered lies inside that open product, so its projection onto each factor lies in a closed arc shorter than a semicircle. An orientation-preserving circle homeomorphism commuting with the half-turn carries open semicircles to open semicircles. In each coordinate choose such a homeomorphism taking the short arc into a prescribed small arc. To construct this homeomorphism, first map it and its inverse arc to the specified arcs and inverse arcs in a monotone linear manner, and then extend it linearly over the two residual arcs. Thus, the $I_h-1$ open direct product can press the gap into any small normal neighborhood.

In each convex disk, a normal with a single support point $v_i$ is taken, for example, the radial normal at the contact point on the circumcircle centered at the origin. When the normal is close enough, all support points are close to $v_i$, as can be seen from the closure and compactness of the support relations. The above direction illuminates all points except for any small neighborhood around $v=(v_i)$. All factors are directly seen as normals at the boundary. As long as one factor is present inside, a normal direction outside the small arc can be added to this coordinate. Using the direction that illuminates all the normal directions, the actual internal coordinates have no constraint on small step sizes. The illumination direction on the compact set can be adjusted according to the step size and scale in [Section 56](proof.md#s056), resulting in $I_h-1$ actual copies with a scale less than 1. The remaining small neighborhood is filled by a copy centered at $v$ with a scale approaching zero. As the neighborhood shrinks, $g(K)\le I_h-1=2I_{h-1}$ is obtained.

<a name="s063"></a>

## 63. Complex graph bodies and sums of two planar factors

<a name="s063-01"></a>

### Theorem 48

Using the notations from [Sections 49](proof.md#s049) and 56. For a finite non-empty graph $G$, let $\mathcal M$ be all maximal independent sets, and $M=|\mathcal M|$, $K_G=\operatorname{conv}\bigcup_{S\in\mathcal M}D^S$. Here, $D$ is the unit complex disk, and the unlisted coordinates are set to zero. Let $I_G=\sum_{S\in\mathcal M}(2^{|S|+1}-1)$. Then

$$
I_G-M\ \le\ g(K_G)\ \le\ I_G-1.
$$

Each finite ordinary cover strictly exceeds the left endpoint. As long as there is a maximal independent set with at least two elements, $g(K_G)>g_f(K_G)$ holds, since $g_f(K_G)=\sum_S2^{|S|}$ follows from [Section 56](proof.md#s056). $I_G$ itself is the illumination number given by Theorem 6 of the recent human-machine collaboration manuscript. Manuscript Theorem 6: [R83](references.md#r83)

<a name="s063-02"></a>

### Lower bound

Take the extreme torus $T_S=\{x:|x_i|=1\ (i\in S),\ x_i=0\ (i\notin S)\}$ on each $S$. Two points from different $T_S,T_R$ are 2 apart under the $K_G$ norm. Indeed, maximality ensures that there is a pair of adjacent vertices between $S\setminus R$ and $R\setminus S$. Otherwise, the union of the two sets remains independent. Select these two coordinates, so that a real linear functional takes $1,-1$ at each of the two points. Each independent set contains at most one of the two chosen vertices, so its absolute value on $K_G$ is at most 1. A strictly smaller copy can therefore meet only one such torus. Fix the phase of the first coordinate in $S$. At least $I_{|S|-1}$ copies are needed for the other phases by the open-semicircle covering theorem in [Section 62](proof.md#s062). On the unit circle in the complex plane, a disk of radius $r<1$ intercepts a normalized arc of length at most $\arcsin(r)/\pi<r/2$. Optimize the center along the perpendicular bisector of the chord to obtain the first estimate and use strict convexity for $\arcsin$ to obtain the second. Integrate over the phase of the first coordinate and sum over $S$ to obtain the strict lower bound for finite covers.

<a name="s063-03"></a>

### Upper bound

Each maximal independent set uses the $I_{|S|}$ product of open semicircles on its active coordinates according to [Section 62](proof.md#s062). Take one of the independent sets, omit one direction, and press the remaining gap on the ring surface into any small neighborhood of $v$. Fill in zeros in the other coordinates to obtain the illumination directions in the entire space, since the points where the active modulus is strictly less than 1 after movement lie in $\lambda K_G$, which is some $\lambda<1$. The convex hull of all $T_S$ is $K_G$. If a positive-weight point in the convex combination can be moved into the interior along $d$, then the entire convex combination can also be moved into the interior along $d$, by multiplying the step length by the weight of that point. The gap is placed within the convex neighborhood $v+\delta K_G$, so every point outside this neighborhood can be illuminated in the remaining direction. By taking a compact set in a slightly larger neighborhood, covering it with $I_G-1$ strictly shrinking copies at the same scale, and then filling the neighborhood with a copy of zero scale, the limit is obtained.

<a name="s063-04"></a>

### Exactly solvable elements of the second family

If $A,B$ is a smooth planar convex disk centered at zero, let $L=\{(x,y):\|x\|_A+\|y\|_B\le1\}$. Then $g(L)=4$. If the two factors are also strictly convex, any finite covering strictly exceeds 4. In particular, the complex two-dimensional $|z|+|w|\le1$ has a normal cost of 4, while the direct product of the same factors has a normal cost of 6.

Assume first that the two factors are strictly convex. Two points on the unit circles of different coordinate axes are 2 apart under the $L$ norm. The copies covering these two circles are counted without overlap. After each projection, the integral is taken using the arc length lemma in [Section 62](proof.md#s062), and each total ratio is strictly greater than 2. For a general centrally symmetric convex disk, a smooth strictly convex disk is used as a approximation. The obtained $\ell_1$ sum is the convex hull of the two disks embedded in coordinates, and thus also converges in Hausdorff distance. Using the argument in [Section 62](proof.md#s062) that slightly expands the existing coverage, a weak lower bound of 4 is obtained.

Take a pair of opposite single-point exposure normal directions from $A,B$, and normalize them into the dual unit vector $\pm p_A,\pm p_B$. Select a non-zero original space vector $e_A\in\ker p_A,\ e_B\in\ker p_B$, and then choose $m_B$ to obtain $p_B(m_B)>0$. For $\eta>0$, use four directions.

$$
d_{1,\pm}=(\pm e_A,\eta m_B),\qquad d_{2,\pm}=(0,\pm e_B-\eta m_B).
$$

Appointed lighting is $x-td$. When both components are non-zero, $u,v$ denotes the normed support functional of the two norms at that point. The maximum rate of decrease for each set is $|u(e_A)|+\eta v(m_B)$ and $|v(e_B)|-\eta v(m_B)$, respectively. If $v(m_B)>0$, then the first set is strictly positive. If $v(m_B)<0$, then the second set is strictly positive. If $v(m_B)=0$, the independence of $e_B,m_B$ ensures $v(e_B)\ne0$. Therefore, all boundary points with non-zero components are illuminated.

On the $A$ axis, the descent rate of the first group is $|u(e_A)|-\eta\|m_B\|_B$. On the $B$ axis, the second group yields $|v(e_B)|-\eta v(m_B)$. When $\eta\downarrow0$, the possibly missing support functionals accumulate respectively at $\{\pm p_A\}$ and $\{p_B\}$. If the limit of the latter axis is $-p_B$, then $v(m_B)<0$, the second group is illuminated. The single-point exposure and tightness cause the corresponding unexposed points to concentrate within a small neighborhood of three points. They can be covered by three copies of arbitrarily small scale. The rest of the compact set is divided into four strictly reduced copies in the four aforementioned directions. Thus $g(L)\le4$. The proof here also applies to smooth norms with line segments on the boundary.

<a name="s040"></a>

## 40. Signed homothetic coverings of simplices

<a name="s040-01"></a>

### Theorem 29 (Simplex case of Fejes Tóth conjecture)

Let $T$ be a non-degenerate simplex of dimension $d\ge1$, $\tau_j\in(-1,1)\setminus\{0\}$, allowing mixed positive and negative values. If the translation set $v_j+\tau_jT$ is a finite union covering $T$, then

$$
\sum_j|\tau_j|\ \ge\ d.
$$

The constant can be achieved for each dimension. In particular, for all $\tau_j>0$, a positive homothety covering by Soltan and the conclusion on all simplices are obtained. The negative sign indicates central reflection around a point, scaling, translation, and no arbitrary rotation are allowed. The proof is finite-dimensional and does not rely on discrete search, numerical optimal solutions, or the conjecture results in previous sections. The original proposition and the known theorem on full negative ratios can be found in Ambrus, page 6 [R65](references.md#r65).

<a name="s040-02"></a>

### Lemma · Sign lemma

Given a finite number of non-degenerate line segments, their Minkowski sum is $Z$ (and can also undergo arbitrary global translation). A flat plate is assigned to each segment, with the two boundary hyperplanes being perpendicular to that segment. If the width of each plate is strictly less than the corresponding segment length, then $Z$ contains a point that avoids all closed plates. Write $Z$ as $z_0+\sum_j[-v_j,v_j]$, denote $u_j=v_j/\|v_j\|$, and the median hyperplane of the $j$ th plate as $\langle u_j,z-z_0\rangle=c_j$. Maximize in the symbol $\sigma_j=\pm1$

$$
\left\|\sum_j\sigma_jv_j\right\|^2-2\sum_j\sigma_j c_j\|v_j\|.
$$

By flipping a single symbol and comparing the two values, $\sigma_j(\langle u_j,\sum_h\sigma_hv_h\rangle-c_j)\ge\|v_j\|$ is obtained, which holds for every $j$. The sum of the selected endpoints plus $z_0$ gives the desired point. It is not necessary that it is a pole of $Z$. This is the Bang symbol argument used in the proof.

<a name="s040-03"></a>

### Loss of scale on a facet

Working on $T=\{x\ge0:\sum_{i=1}^{d+1}x_i=1\}$, let the absolute scale of the copy be $\lambda\in(0,1)$. The positive copy can be set to $x_i\ge a_i$, $a_i\ge0,\ \sum a_i=1-\lambda$. The original negative lower bound can be set to zero first, and then the positive lower bound can be lowered to maintain the total sum. The original coverage will only expand. The negative copy is written as $x_i\le b_i$, $\sum b_i=1+\lambda$. It is useful only when intersecting with $T$, at which point each $b_i\ge0$. If $b_i\ge1$, its intersection can be expanded into a positive vertex copy $x_i\ge1-\lambda$, due to $\sum_{h\ne i}x_h\le1+\lambda-b_i\le\lambda$. After removing useless copies, each vertex only needs to retain one maximum positive vertex copy, with a ratio of $\lambda_i$, and a threshold of $t_i=1-\lambda_i$. Each vertex indeed has such a copy, as it must be covered. The lower bound vectors of all remaining positive copies have at least two positive components, while all remaining negative copies satisfy $b_i<1$. During the expansion or reduction process, the overall ratio does not increase.

Opposite side $F_i=\{x_i=0\}\cap T$, the proportion of the $j$ th residual copy that is lost is $c_{ji}$. The positive copy is restricted to a scale-equal copy at $a_i=0$, and does not intersect the surface at $a_i>0$, hence $c_{ji}=\lambda_j\mathbf1_{a_i>0}$. The negative copy is restricted to a scale $(\lambda_j-b_i)_+$ negative copy or an empty set, hence $c_{ji}=\min(\lambda_j,b_i)$. The single point at scale zero is negligible, because a finite number of closed sets, if they cover the region except for finite points, also cover the closure. There is $\sum_i c_{ji}\ge2\lambda_j$ for each residual copy. The positive sign arises from at least two positive lower bounds. The negative sign holds immediately if there are at least two $b_i\ge\lambda_j$. If there is exactly one such case, the sum of the remaining $b_i$ is greater than or equal to $\lambda_j$. If all are less than $\lambda_j$, then the sum is $1+\lambda_j>2\lambda_j$.

<a name="s040-04"></a>

### The contrapositive gives a strict margin

The interval length gives the one-dimensional case. Assume the signed bound in dimension $d-1$. Write $D=d+1,\ E=\sum_{\rm  remainder }\lambda_j,\ W=\sum_i\lambda_i+E$. Suppose for a contradiction that $W<d$. Apply the induction hypothesis to the family of copies restricted to each facet to obtain

$$
I_i:=\lambda_i+\sum_j c_{ji}\ \le\ W-(d-1)<1.
$$

Again $W+E\le\sum_i I_i\le(d+1)(W-d+1)$, thus $E\le dW-(d^2-1)<1$. Set $L=\sum_i t_i-1=d-\sum_i\lambda_i$, then $L>E$. After the substitution $y=t-x$, as long as $0<y_i<t_i$ and $\sum y_i=L$, then $x$ lies within $T$, and avoids all vertex copies. Below, within this relative open region, a point that avoids all other copies is constructed.

<a name="s040-05"></a>

### Choosing a segment for each remaining copy

For the positive copy, select two indices $i,h$ from its positive lower bound, and let $J_j=\lambda_j[e_i,e_h]$. In the $e_i-e_h$ direction, the transformed positive copy lies within a plate with width $\lambda_j\sqrt2$, because the width of the entire homothety simplex in the unit direction $(e_i-e_h)/\sqrt2$ is $\lambda_j\sqrt2$. The plate width equals $J_j$. For the negative copy, after transformation, its intersection with the original simplex is exactly $t-b+C_j$, where

$$
C_j=\{u:\ \sum_i u_i=\lambda_j,\quad 0\le u_i\le c_{ji}\}.
$$

Indeed $u=b-x$, $u_i\le b_i$ and $u_i\le\lambda_j$. $C_j$ is non-empty and not a single point, as there are at least two positive capacities. Moreover, $\sum_i c_{ji}\ge2\lambda_j>\lambda_j$ can be distributed proportionally among the capacities, and then slightly moved between the two positive coordinates. Take a diameter segment $J_j$ from $C_j$. The projection width along the diameter direction equals the diameter. Thus, the shifted $C_j$ is contained within the closed plate with a width equal to the segment length.

Write $J_j=[u^j,v^j]$, $m_{ji}=\max(u_i^j,v_i^j)$. Both types of line segments satisfy that the endpoint coordinates are non-negative and the row sum is $\lambda_j$. Moreover, $m_{ji}\le c_{ji}$, $\sum_i m_{ji}\le2\lambda_j$. Due to the strict residual in $I_i<1,\ E<1,\ E<L$, $\eta>0$ can be chosen such that $S=(1+\eta)E<\min(L,1)$ and all $T_i=(1+\eta)\sum_j m_{ji}<t_i$. Select $0<q_i<t_i-T_i$ and $\sum_iq_i=L-S$. Feasibility follows from $L-S>0$ and

$$
\sum_i(t_i-T_i)\ge 1+L-2S>L-S.
$$

For example, it can be distributed according to the ratio $t_i-T_i$. Thus, $Z=q+\sum_j(1+\eta)J_j$ is entirely within the required residual region. Each enlarged line segment is wider than the corresponding projection plate. The symbol lemma allows point $y\in Z$ to avoid all these plates. If there are no residual copies, simply use $y=q$. $x=t-y$ is then a missing point, which contradicts the covering condition. The induction is complete.

<a name="s040-06"></a>

### Optimality and Countable Extensions

Pick any $t_i\in(0,1)$ satisfying $\sum_{i=1}^{d+1}t_i=1$. $d+1$ positive copies $x_i\ge t_i$ cover $T$, since all $x_i<t_i$ and $\sum x_i=1$ are contradictory. Their overall ratio is exactly $d$. At $d\ge2$, even if two symbols are required to appear in reality and all copies are included in $T$, the constant remains sharp. Use $d+1$ positive copies of scale $(d-1)/d$ given by $x_i\ge1/d$ and the negative copy of scale $-1/d$ given by $x_i\le1/d$, for all $i$ simultaneously. The total absolute scale is exactly $d$. More generally, one may choose $0<t_i<1$, $L=\sum_i t_i-1\in(0,1)$. Using these vertex copies and an upper bound vector $t$ with a ratio of $-L$, and similarly for the copies. When $L\le\min_i t_i$ occurs, the negative copy itself is also included. If the total ratio of the countable cover is less than $d$, and since the series is convergent and each term is less than 1, the supremum of all ratios is strictly less than 1. Each copy is enlarged uniformly according to $1+\varepsilon$ around its interior point, with all ratios less than 1 and the total ratio less than $d$. The enlarged interior provides an open cover. The compactness is taken as a finite subcover, which contradicts the above statement. If scale zero is allowed, the finite number of elements has no effect. The countable generalization is limited to non-zero ratios. It is not claimed that any convex body, any rotation, or all equalities also have been resolved.

<a name="s040-07"></a>

### Corollary · Prisms with either sign of homothety

If $K$ is affinely equivalent to $P\times[0,1]$, where $P$ is any $m=d-1$-dimensional convex body, every such mixed cover satisfies $\sum|\tau_j|\ge d$. Central symmetry of the base is unnecessary. The following counting lemma is used: For any $m$-dimensional convex set $P$ covered by a finite number of $\pm\lambda_j P+t_j$ elements, $\max\lambda_j=q<1$, at least $m+1$ copies are required. Take $F_\epsilon(u)$ as the unique maximum point of $\langle u,x\rangle-\epsilon\|x\|^2$ on $P$. It is continuous with respect to $u\in S^{m-1}$. By comparing with two opposite support points, we obtain $\langle u,F_\epsilon(u)-F_\epsilon(-u)\rangle\ge w_P(u)-2\epsilon\max_{x\in P}\|x\|^2>q w_P(u)$, where $\epsilon$ is taken as small, since the minimum width is strictly positive. Therefore, the inverse image of each closed copy contains no antipodal points. These inverse images cover the sphere. The Lusternik–Schnirelmann sphere covering theorem requires at least $m+1$ blocks. Almost every horizontal cross-section must be covered by at least $d$ copies, and the projection length of each copy in the vertical direction is $|\tau_j|$. The integral follows accordingly. The known positive prism results can be compared with Glazyrin’s proposition 1 [R66](references.md#r66). For any product body $P^m\times G^k$, the same count yields $\sum|\tau_j|^k\ge m+1$. Integrate the number of intersecting copies over the second factor $G$. For $k>1$ this is a higher-moment bound.
