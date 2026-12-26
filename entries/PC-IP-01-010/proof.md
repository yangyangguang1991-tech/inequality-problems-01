# Supporting arguments

Section numbers serve as locators within the volume. The following result and its proof appear in the [article](article.md) and [typeset paper](article.pdf).

Endpoint reversal applies to small signed copies on a smooth boundary. With positive curvature coefficient a change of arclength gives a uniform expansion of the ordinary boundary cost with error of order five in the scale cap.

PC-IP-01-010 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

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

<a name="s050"></a>

## 50. Mixed costs for convex disks

<a name="s050-00"></a>

G. Fejes Tóth’s original question, on page 4 [R77](references.md#r77), mentions the coverage of all negative values and any symbols. Let the proportional sum of a finite cover be $p$, and the sum of absolute values of negative values be $n$. First, we present two necessary conditions that do not depend on dimension. Denote $s(K)=\inf\{a>0:K\subset z-aK\text{  for some  }z\}$. If $p<1$, then $n\ge s(K)(1-p)$. The reason is that only the copies intersecting with $K$ are retained, and the intersection graph of the finite closed cover is connected within $K$. When two blocks $A,B$ have a common point $x$, $A\cup B\subset A+B-x$. By merging along the generation tree, $K\subset z+pK-nK$. By eliminating the support function $pK$, the result is obtained. In particular, when all values are negative and any scale is allowed, the minimum sum is exactly $s(K)$, which can be equalized by a single appropriate $-s(K)K$. The strictly less than 1 negative proportion coverage still has a same upper bound, but it is not claimed that a single copy can be equal.

Let $g^+(K)$ be the infimum of pure positive covers. If $p<1$, then $g^+(K)\le p+n^2/(1-p)$. On each current negative copy, replace it with the corresponding homothety image of the original cover, while retaining all positive subcopies. The initial positive and negative totals are $p,n$. After iterating $k$ times, the retained positive amounts are $p+n^2\sum_{j=0}^{k-1}p^j$, and the remaining negative amounts are $np^k$. Precisely cover $-K$ with a finite number of positive copies of the fixed scale $0<\rho<1$ (taking a finite subcover after translating out the interior), and the cost is denoted as $M$. After each iteration, the remaining negative patches can be fully restored into a finite positive cover at a cost not exceeding $Mnp^k$. Thus, the limit does not ignore any missing points. In particular, in the case of a full negative cover on a plane, $n\ge\max\{\sqrt2,s(K)\}$. Replacing the copy with a set of convex patches with a diameter less than 1 that are not constrained by shape does not yield the constant 2: in barycentric coordinates of the triangle, the central hexagon $\{x_i\le1-\varepsilon\}$ and three small corners are considered. Calculated according to the triangle difference norm, the diameter of the central part is $1-\varepsilon$, and the diameters of the triangular parts are each $\varepsilon$, with a total of $1+2\varepsilon$. Here, the central hexagon is not a homothetic copy of the given triangle.

<a name="s050-01"></a>

### Theorem 38

Any signed strictly shrinking homothety covering of a planar convex set satisfies $W=p+n\ge(1+\sqrt3)/2$. The constant required by the general planar mixed-signed conjecture is 2, and this theorem has yet to achieve it. There is $s(K)\le2$ in the plane (for example, using the centroid as the origin with a boundary condition on the asymmetry of the plane centroid), and the proportional conclusion of Soltan–Vásárhelyi [R67](references.md#r67) becomes $g^+(K)\ge2$. If each negative ratio is less than $1/2$, it can be contained by a positive copy that is at most twice as large, yielding $p+2n\ge2$. Thus, when $p\ge1$, it must be $W\ge3/2$, and when $p<1$, it must be $n\ge1/2$. The area is given as $p^2+n^2\ge\sum_j|\tau_j|^2\ge1$. Recursive replacement returns to $n^2\ge(1-p)(2-p)$. On $0\le p\le1/2$, $p+\sqrt{(1-p)(2-p)}$ decreases. In $1/2\le p\le\sqrt3/2$, use the concave function $p+\sqrt{1-p^2}$ and its endpoints. In $\sqrt3/2\le p<1$, use $n\ge1/2$. The three parts are combined to obtain the result. This constant is not stated as optimal or the best in the literature.

<a name="s050-02"></a>

### Trapezoid and contained coverage

The trapezoid that is not a parallelogram $K$ has the ratio of the lengths of its two bases denoted as $a\in(0,1)$. By extending the two legs, a triangle $T$ is obtained. The cut-off small end is a triangle aligned with $a$. Each copy is expanded using $|\tau_j|$, which is of the same size and same sign, and the small end is added back. Using Dumitrescu–Jiang’s triangle theorem [R78](references.md#r78), $W\ge2-a$ is obtained. The copies on the two bases repel each other. The horizontal length normalized by the base length is denoted as $W\ge1+a$. The total value is $W\ge\max(2-a,1+a)\ge3/2$. If each proportion is at most $a$, and almost every horizontal cross-section length exceeds the longest parallel chord that each copy can cover, at least two copies are required. Integrating along the height yields $W\ge2$. Let the polygon $K$ have $m$ sides with non-parallel opposite edges, and assume that all copies completely lie within $K$. Negative copies can only touch a single point on these edges. The homothety center $t/(1-r)$ of the positive copy $rK+t\subset K$ must belong to $K$ (support function inequality). It covers a length of $r|E|$ on a particular edge only when the center lies on that edge. At each center, there are at most two edges. The integral over each edge is given as $W\ge m/2$. These restrictions on internal coverage do not apply to general copies that can extend beyond the original body.

<a name="s059"></a>

## 59. All-negative covers of simplices and trapezoids

<a name="s059-01"></a>

### Theorem 45

Consider covers of a $d$-simplex $T$ by translates of $-r_j T$ with $0<r_j<1$. The cost is $\sum_j r_j$. In dimension two its infimum is three and every finite cover has cost strictly greater than three. In dimensions $d\ge3$ the infimum exceeds $\binom{d+1}2$ strictly. The mixed-sign problem in [Section 40](proof.md#s040) has sharp cost $d$. See also [Ambrus](references.md#r65) for the formulation allowing larger reversed copies.

In barycentric coordinates of $\sum x_i=1$, a negative copy is written as $x_i\le b_i,\ \sum b_i=1+r$. When intersecting with $T$, $b_i\ge0$. Let $c_i=\min(1,b_i)$. The parameter length it occupies on edge $ij$ is $\ell_{ij}=(c_i+c_j-1)_+$. Due to $\sum c_i\le2$, any two edges with positive intercepted length must share a vertex. The edges of positive intercepted length form a subset of a star or a triangle. When the center $i$ of a star has $k$ edges of positive length, their total intercepted length is $kc_i+\sum_{\rm  leaf }c_j-k\le\sum c_i-1\le r$. For a triangle it is $2\sum_\triangle c_i-3\le\sum c_i-1\le r$. Integrating over the edges gives the edge-count bound. The argument permits the limiting scale $r=1$.

Suppose a finite cover of a triangle had cost three. Removing all copies whose intersection with $T$ has zero area would still leave a closed set containing a dense subset of $T$. The edge bound precludes any such saving, so every copy has positive area in $T$ and all three bounds $b_i$ are positive. Each copy must attain equality in the intercepted-length estimate, with no positive-length overlap on any edge. Truncating any $b_i>1$ would entail a strict loss. One intercepted edge of positive length misses the contribution of the third positive coordinate. Three such edges give a strict loss since $r<1$. Thus the intercepted edges form a two-edge star whose center $i$ has $b_i=1$. Two stars with the same center overlap near that vertex. At most three copies can occur, and their total cost is less than three.

Conversely, fix $0<\epsilon<1/4$. Take the three permutations of $b=(1,1/2-\epsilon,1/2-\epsilon)$, each of scale $1-2\epsilon$. At an uncovered point two coordinates exceed $1/2-\epsilon$. Each is at most $1/2+\epsilon$ and the third is at most $2\epsilon$. Add the three permutations of $b=(1/2+\epsilon,1/2+\epsilon,2\epsilon)$, each of scale $4\epsilon$. The cost is $3+6\epsilon$.

For $d\ge3$ suppose there are covers of cost tending to $H_0=\binom{d+1}2$. Discard empty intersections, list the copies in decreasing order of scale and pad by zero-scale copies. Each remaining bound lies in $[0,2]$, so a diagonal subsequence gives convergence of the parameters at every fixed position. The cost minus $H_0$ is the sum of all edge deficits of the individual copies and the total excess multiplicity integrated along the edges. Both terms tend to zero. By continuity each positive-scale limit copy attains the edge bound, and two limit copies cannot overlap along a positive length of any edge. A limit copy meeting $T$ in positive volume has every $b_i>0$. With at least four coordinates a triangle of intercepted edges misses a positive coordinate. A single edge also gives strict loss. A star attaining the bound must have $b_i=1$ at its center and positive intercepted length on every incident edge. Its center cannot recur, so at most $d+1$ limit copies have positive volume in $T$.

If $M$ bounds the costs, the total volume after position $L$ is at most $\operatorname{vol}(T)M[M/(L+1)]^{d-1}$ by the scale ordering. A point outside the closed union of the first $L$ limit copies lies outside the corresponding unions along the subsequence eventually. Fatou's lemma bounds the volume missed by the first $L$ limit copies by the same expression. Let $L\to\infty$ and discard the countably many null intersections. The remaining finite closed union covers almost every point and therefore all of $T$. Its cost is at most $d+1<H_0$, contradicting the edge bound, which still holds at scale one. This proves a strict gap without identifying its size.

<a name="s059-02"></a>

### All-negative covers of a trapezoid

For the planar body $K_a$ in [Section 54](proof.md#s054), every all-negative cover satisfies $S=\sum r_j\ge2+(1-a)^2$. Put $h=1-a$. On a reversed copy $(A,B)-rK_a$ the range of $t=x+y$ is $[u,u+hr]$, $u=A+B-r$. If the reversed copy meets the longer base $t=1$, then before clipping to the target, its section length there, in the parameterization $x$, is $W=A+B-1=r+u-1\in[ar,r]$. Its excess height at $t>1$ is $W-ar$. When only one leg is met, the sum $L$ of the intercepted leg lengths is at most $hr-(W-ar)=r-W$. When both legs are met, $L\le A+B-2\max(a,u)\le2r-1-W<r-W$. The same bound holds if neither is met. A copy missing the longer base satisfies $L\le hr$. We have $\sum W\ge1$ over the copies meeting the longer base. None can meet both bases because its height is strictly smaller than the height of the trapezoid. Covering the shorter base therefore costs at least $a$ in the remaining copies. Let the scales of the copies meeting the longer base sum to $P$. Adding the two leg estimates gives $2h\le hS+aP-1\le hS+a(S-a)-1$, which proves the bound.

<a name="s059-03"></a>

### Quadrilateral with Unequal Intercepts

Let the quadrilateral be $\operatorname{conv}\{(a,0),(1,0),(0,1),(0,b)\}$ and $0<a,b<1$. If one positive copy meets both legs on the coordinate axes, its translation coordinates are nonpositive and its scale satisfies $r\ge\max(a,b)$. Replacing it by $rT$ retains its covered portion in the first quadrant and fills the missing corner. Thus the simplex bound gives mixed cost at least two in this case when $a\ne b$. A leg may be shorter than the longest chord parallel to it, which limits the use of separate length estimates on the two legs.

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

<a name="s064"></a>

## 64. Volume efficiency of reversed homotheties

<a name="s064-01"></a>

### Theorem 49

For a full-dimensional convex body $K$, let $|K|$ be the volume and $\sigma(K)=\max_z|K\cap(z-K)|/|K|$ be the Kovner–Besicovitch symmetry coefficient. If $d\ge3$, then

$$
\sup_{0<r<1,\ z}\frac{|K\cap(z-rK)|}{r|K|}=\sigma(K).
$$

Each fixed strictly reduced copy is strictly less than this supremum. Thus, any finite total cost of covering $K$ with reverse copies strictly exceeds that of $1/\sigma(K)$. If the copies are weighted with a non-negative measure for a fractional cover, there is also the same weak lower bound, and the integral cover inequality suffices.

<a name="s064-02"></a>

### Proof

Let $A=K\cap(z-rK)$. By $a,(z-b)/r\in K$, it holds for any $a,b\in A$. Taking a convex combination yields $(z+A-A)/(1+r)\subset K$. This is a centrally symmetric set, and its volume is at most $\sigma(K)|K|$. The Brunn–Minkowski inequality gives $|A-A|\ge2^d|A|$. Combining this with the volume of a smaller copy results in

$$
|A|/|K|\le\min\{r^d,\ ((1+r)/2)^d\sigma(K)\}.
$$

The integral of the convolution $\boldsymbol 1_K*\boldsymbol 1_K$ equals $|K|^2$, and the support is $2K$, thus $\sigma(K)\ge2^{-d}$. When $0<r\le1/3$, $r^{d-1}\le3^{1-d}<2^{-d}$. When $1/3\le r<1$, $((1+r)/2)^d\le((1+r)/2)^3<r$. The last equation is equivalent to $(1-r)(r^2+4r-1)>0$. Together, these two statements provide a strict upper bound. At the point where $\sigma(K)$ occurs, $r\uparrow1$ is obtained. Sharpness is derived from the zero measure of the convex boundary and dominant convergence. The overlapping volume is continuous as a function of translation and has a compact support, hence the maximum value used exists.

<a name="s064-03"></a>

### Explicit expressions for simplexes

Take $T=\Delta_{n-1}=\{x_i\ge0,\ \sum_{i=1}^n x_i=1\}$. The reverse slices define $x_i\le b_i,\ \sum b_i=1+r$. The volume of the intersection is $1/(n-1)$ times $b$ concave, since the Minkowski convex combination of the two intersections lies within the intersection at the interpolation parameters. By averaging all permutations of the coordinates, $b_i=(1+r)/n$ reaches its maximum. Take $r=1$: remove from the standard simplex parts that violate one or more upper bounds, and combine them via inclusion-exclusion

$$
\sigma_n=\sigma(T)=\sum_{0\le2j<n}(-1)^j\binom nj(1-2j/n)^{n-1}.
$$

This simplex formula belongs to Fáry and Rédei. Stein’s 1956 paper, Theorem 4, presents the aforementioned integral identity. Its Theorem 6 yields the value $2/n$, which for dimension 4 does not match $46/125$ from inclusion-exclusion. Therefore, for high-dimensional cases, the inclusion-exclusion formula is used. Here, it is employed to obtain a sharp volume bound for the unit scaling cost, which is combined with edge-by-edge certificates. Fáry–Rédei original [R96](references.md#r96), Stein’s theorems 4, 6 [R97](references.md#r97)

<a name="s064-04"></a>

### Calculate all edges and interior areas simultaneously

Write $H_n=\binom n2,\ E_n=(n-1)!/(n-2)^{n-2}$, $u_+=\max(0,u)$. For $n\ge4$, only the supremum of the cost of the reverse sheet satisfies

$$
g^-(T)\ \ge\ \sigma_n^{-1}+H_n(1-E_n/\sigma_n)_+.
$$

[Section 59](proof.md#s059) also provides $g^-(T)>H_n$. Two quantities in the New Domain can be added, because the internal volume covered by the copies of the accessible edges is more restricted.

Specifically, if a copy touches the edge $ij$, then $b_i+b_j\ge1$, and the sum of the remaining $n-2$ non-negative upper bounds is at most $r$. Using these $n-2$ coordinates as a base, integrate over the remaining free coordinate in the simplex, with the fiber length at most 1. The volume of the entire simplex under this coordinate system is $1/(n-1)!$. Therefore, the relative intersection volume is at most $(n-1)!\prod_{k\ne i,j}b_k\le E_n r^{n-2}\le E_n r$. The total scale of all contact patches is $P$, and all patches are denoted as $W$. Integrating along each edge, [Section 59](proof.md#s059) proves that the sum of the cross-sectional lengths of each patch across all edges is at most $r$, hence $P\ge H_n$. The volume integration yields $1\le\sigma_n W-(\sigma_n-E_n)_+P$, which is the result. Taking $d=20$ as an example, $364.2458\ldots$ is obtained solely from volume, and 210 is obtained solely from edge lengths. When combined, $574.1518\ldots$ is obtained. In $d=30$, the combined boundary is $8291.7718\ldots$. The values use integer fractions from Appendix J.

<a name="s064-05"></a>

### Growth rate

If $f_n$ is the density of $n$ independent $[0,1]$ uniform variables, the cross-sectional exclusion formula for a unit cube along the coordinate sum (or the derivative of the distribution function exclusion formula) yields $\sigma_n=(n-1)!(2/n)^{n-1}f_n(n/2)$. Fourier inversion gives

$$
f_n(n/2)=\frac1{2\pi}\int_{\mathbb R}\left(\frac{\sin(t/2)}{t/2}\right)^n dt\sim\sqrt{\frac6{\pi n}}.
$$

Near zero, set $t=y/\sqrt n$, and the integrand approaches $\exp(-y^2/24)$ with Gaussian control. On a bounded closed interval far from zero, the modulus is at most a certain $\rho^n,\ \rho<1$. Integration using $(2/|t|)^n$ at $|t|>A>2$ is sufficient. By the Stirling formula,

$$
\sigma_n\sim\sqrt3(2/e)^n,\qquad E_n/\sigma_n=O(n^{3/2}2^{-n}).
$$

Therefore $g^-(T)\ge \sigma_n^{-1}+\binom n2-O(n^{7/2}2^{-n})$, the main term provides an exponential lower bound for $(1+o(1))(e/2)^n/\sqrt3$. The existing certificates cannot determine the exact cost of $d\ge3$ or its exponential growth rate.

<a name="s064-06"></a>

### Low-dimensional boundary

When $n=3$, using the same central averaging method, the maximum relative intersection area is $r^2$ at $r\le1/2$ and $1-(2-r)^2/3$ at $1/2\le r\le1$. This is a direct simplification of the three-dimensional coordinate inclusion-exclusion. After dividing the two expressions by $r$, they are strictly increasing at $(0,1)$. Therefore, the upper bound for the volume efficiency of the triangle is $2/3$. Its actual negative cost is 3 in [Section 59](proof.md#s059). The one-dimensional interval allows reverse slices of any size to be placed within the original interval, and the volume efficiency is always 1.

<a name="s065"></a>

## 65. An oblique cut and a quadrilateral construction

<a name="s065-01"></a>

### Theorem 50

Let $T=\{x_i\ge0,\ t=\sum_i x_i\le1\}\subset\mathbb R^d$, $d\ge2$. Given any $0<a_i<1$, write $q(x)=\sum_i x_i/a_i$, $K=T\cap\{q(x)\ge1\}$. There exist $d+1$ strictly shrinking copies that cover $K$, and the overall scaling ratio is exactly $d$. Therefore, every non-parallelogram convex quadrilateral in the plane has three positively oriented covers with an overall ratio of 2. For any convex quadrilateral, the minimum total cost of a pure positive cover is 2. The planar pure lower bound comes from Soltan–Vásárhelyi. Original paper [R67](references.md#r67)

<a name="s065-02"></a>

### Construction

Let $a_*=\max a_i$, $S=\sum_i a_i/(1-a_i)$. Since $S>a_* /(1-a_*)$, there is $a_*S/(S-a_*)<1$. Choose

$$
a_*S/(S-a_*)\le D<1,\qquad \delta_i=\frac{D}{S}\,\frac{a_i}{1-a_i}.
$$

Take $DK$ and $\delta_i e_i+(1-\delta_i)K$, $1\le i\le d$. $\delta_i>0$ and $\sum_i\delta_i=D<1$. If $x\in K,\ t\le D$, then $q(x)\ge1>D$, and the central piece is covered. If $t>D$, then some $x_i>\delta_i$, and there is also $q(x)\ge t/a_*>D/a_*\ge1+D/S$. Therefore $x-\delta_i e_i$ is non-negative, its coordinates are at most $1-\delta_i$, and $q(x)-\delta_i/a_i\ge1-\delta_i$. Thus, the $i$ th vertex patch is covered. The total cost is $D+\sum_i(1-\delta_i)=d$.

Any non-parallelogram convex quadrilateral has a pair of non-parallel opposite sides. The lines extending these sides intersect at $O$. Both lines are support lines, and the quadrilateral lies within the same angular region. Each ray successively intersects the near and far endpoints. Taking $O$ as the origin and using the two far endpoints as basis vectors, $K=\operatorname{conv}\{(a,0),(1,0),(0,1),(0,b)\}$ is obtained. The parallelogram is filled with four copies of the half-scale. Any two strictly reduced positive copies of a planar convex body are insufficient to cover the original body, because the normal direction supported by a single sheet falls within one open half-circle, and the two open half-circles cannot cover the direction circle. The strictly reduced copies of a parallelogram cannot also contain both of its vertices simultaneously. Therefore, the above equalization construction also uses the minimum number of sheets.

<a name="s065-03"></a>

### Lower bound of mixed convex functions for general quadrilaterals

In the above coordinates, reorder them to make $a\le b$. If $a<b$, set $s=(1-b)/(1-a)$. The total proportion of strictly reduced coverage with any mixture of positive and negative values satisfies

$$
W\ge 1+\max\{b,s\}\ge1+\frac1{2-a}>\frac32.
$$

The sharp values of the trapezoid and parallelogram $a=b$ are both 2, as shown in [Section 54](proof.md#s054). The following calculations provide a lower bound that can be obtained directly from the side ratio for each individual quadrilateral.

Consider the edges on the two coordinate axes. If a positive copy touches both sides, its displacement in both coordinates is non-positive, and the scale is $r\ge b$. The part covered by it lies at $rT$, and the corner $\operatorname{conv}(0,ae_1,be_2)$ is also within $rT$. Replace this piece with $rT$, and expand the remaining piece into a copy of $T$ with the same scale and sign. This results in $W\ge2$ derived from the lower bound of the triangle mixture. Without this positive copy, the axis length covered by each copy that touches only one axis edge is at most $r(1-a)$. The longest string in both directions is at most $1-a$. Direct calculation shows that the transverse cross-section length is $0\le y\le b$ and $1-a+(a/b-1)y$, and subsequently $1-y$. The longitudinal cross-section length is $0\le x\le a$ and $1-b+(b/a-1)x$, and subsequently $1-x$.

If the opposite sheet $(A,B)-rK$ touches the edges of the two axes, denote it as $u=A+B-r$. The sum of its cross-lengths is at most $A+B-\max(a,u)-\max(b,u)\le r-b\le r(1-a)$, since the coordinates are not less than $u$ and each coordinate does not exceed $A,B$. The total length of both edges is thus $2-a-b$, which gives $W\ge(2-a-b)/(1-a)=1+s$. If $a<b$, perform the same coordinate transformation along the other pair of opposite edges. Their intersection point is $(-a(1-b)/(b-a),\, b(1-a)/(b-a))$. The distances between the near and far ends of the two new rays are $a'=a(1-b)/(b(1-a))$ and $b'=s$, respectively. Due to $(1-b')/(1-a')=b$, the second estimate yields $W\ge1+b$. Finally, $b$ increases with itself, while $s$ decreases with $b$. When both equal $b=1/(2-a)$, the listed shape boundary is obtained. For general non-trapezoidal quadrilaterals, a sharp lower bound of 2 is allowed for reverse slices, but a complete proof remains lacking.

<a name="s071"></a>

## 71. Triangular bounds and signed covers of quadrilaterals

<a name="s071-00"></a>

Each covering in this section consists of a finite number of forward or reverse homothetic copies after translation, and the absolute proportion of each patch of the original is strictly less than 1. The overall proportion is denoted as $W$.

<a name="s071-01"></a>

### Theorem 55

Let the planar convex body $K$ and the non-degenerate triangle $T$ satisfy $v+\rho T\subset K\subset T$, where $0<\rho\le1$. Then $W\ge2\rho$. Under the coordinates of the quadrilateral $Q(a,b)$ in [Section 65](proof.md#s065), $0<a<b<1$, set $s=(1-b)/(1-a),\ M=\max\{b,s\},\ m=\min\{b,s\}$, then

$$
W\ \ge\ \max\{1+M,\ 2(1-m)/M\}\ \ge\ (\sqrt{17}-1)/2.
$$

Therefore, all convex quadrilaterals have the same lower bound $1.5615528\ldots$, and at $a\to0$, the shape lower bound approaches 2. The exact values for trapezoids and parallelograms are both 2.

<a name="s071-02"></a>

### The cost remaining after a positive copy

If $C=c+t(K-c)$ and $0<t<1$ are parts of the coverage, then the total proportion of the remaining parts is at least 1. Translation yields $0\in\operatorname{int}K$, and thus $h_K(\nu)>0$ holds for every non-zero support normal. If $x\in C$ coincides with $\nu\cdot x=h_K(\nu)$, then $h_C(\nu)=(1-t)\nu\cdot c+t h_K(\nu)$ gives $\nu\cdot c\ge h_K(\nu)>0$. When $c\ne0$, take the unit vector $u\perp c$, and select the point that minimizes $c\cdot x$ for each projection value $u\cdot x=y$. If $y$ is a point within the projection interval, the minimum value on the cross-section is a convex function of $y$. Any lower support line yields the outward normal $\nu=-c+\alpha u$ at that point, thus $\nu\cdot c<0$. At the endpoints, use $\nu=\pm u$. Therefore, each projection fiber has some points outside $C$. If $c=0$, then the entire boundary lies outside $C$. Any direction can be chosen. The projections of the remaining parts must cover the entire projection interval. The projection length of each part is the original width multiplied by its absolute ratio, and the conclusion follows accordingly.

<a name="s071-03"></a>

### Triangle bounding

If the original scale of a certain positive piece is $r\ge\rho$, then $W\ge1+r\ge2\rho$ is given in the upper paragraph. Otherwise, all pieces are expanded from $K$ into copies of $T$ with the same sign and scale, and arranged as triangles with $v+\rho T$ as the unit. The new scale $\lambda=r/\rho$ of all positive pieces is less than 1. If the scales of the transformed reversed copies are also less than 1, the signed covering theorem for triangles is directly given in $W/\rho\ge2$. See [Section 40](proof.md#s040) and Dumitrescu–Jiang [R78](references.md#r78).

There is at least one new scale for the negative slices $\lambda\ge1$. Each edge is normalized to 1 in terms of its total length, giving a total of 3. The positive slices provide an upper bound under barycentric coordinates $x_i\ge a_i$, and their sum is $1-\lambda>0$. Thus, at least one edge is omitted. The intersection lengths of the remaining edges are at most $\lambda$. The negative slices give an upper bound $x_i\le b_i$, $\sum b_i=1+\lambda$. Copies that do not intersect the triangle are ignored, hence $b_i\ge0$. Let $c_i=\min(1,b_i)$ be the length of the intersection on side $ij$, and $(c_i+c_j-1)_+$ be the intersection length. If at most two intersection lengths are positive, their sum is at most $\lambda$. Since $\sum c_i\le1+\lambda$ and each $c_i\le1$. If all three are positive, their sum is at most $2\lambda-1$. The total contribution of negative segments is therefore at most $2\lambda-\min(\lambda,1)$. Adding the three sides gives $2W/\rho\ge3+\sum_-\min(\lambda,1)\ge4$.

<a name="s071-04"></a>

### Quadrilateral

In $T=\operatorname{conv}(0,e_1,e_2)$, the three vertices of triangle $ae_1+(1-a)T$ belong to $Q(a,b)$, hence $W\ge2(1-a)$. The second set of intercepts for a pair of non-parallel sides is given by $a'=as/b,\ b'=s$, and thus $W\ge2(1-a')$. From $1-a=(1-b)/s$ and $1-a'=(1-s)/b$, the larger scale of the two inner triangles is $(1-m)/M$; $b+s>1$ is used in the comparison between the two expressions (due to $a>0$). [Section 65](proof.md#s065) also provides $W\ge1+M$. Finally, $m\le M$, while $1+M$ and $2(1-M)/M$ increase and decrease respectively. The intersection points satisfy $M^2+3M-2=0$. Substituting back yields a unified constant. The upper bound 2 comes from the positive construction in [Section 65](proof.md#s065). Whether the mixed coverage of general quadrilaterals always satisfies $W\ge2$ remains to be determined.

<a name="s054"></a>

## 54. Sharp covering inequalities for parallel truncations

<a name="s054-01"></a>

### Theorem 41

Let $T=\{x\in\mathbb R^d:x_i\ge0,\ \sum_i x_i\le1\}$. Take $d\ge2,\ 0<a<1$, and cut out a small simplex near the origin along a hyperplane parallel to the opposite plane, resulting in $K_a=\{x\in T:\sum_i x_i\ge a\}$. If any finite set of translations of $\pm r_jK_a$ covers $K_a$, where $0<r_j<1$, then $\sum_jr_j\ge d$. $d+1$ positive copies suffice. Thus, the mixed and pure positive covering costs of this body are exactly $d$. All non-parallelogram trapezoids in two dimensions are affine equivalent to some $K_a$. The parallelogram also has a value of 2 according to the direct product formula in [Section 46](proof.md#s046). The original statement of the conjecture can be found in Ambrus, page 6 [R65](references.md#r65).

Let $t=\sum_i x_i,\ h=1-a$. Consider $d$ segments $I_i=[ae_i,e_i]$, each with a length of $t$ equal to $h$. If a positive copy $A+rK_a$ intersects two distinct $I_i$, then all $A_k\le0$. Because for each $k$, one of the two has a coordinate of $k$ equal to zero. The points marked in $K_a$ on this copy satisfy $t\le\sum A_i+r\le r$, and touching a $I_i$ implies $r\ge a$. If replaced with $rT$, the remaining copies expand $K_a$ into $T$ according to their respective symbols and translations, and together with the missing $aT$, they cover $T$. With the total cost unchanged, a lower bound $d$ is provided in [Section 40](proof.md#s040). In the planar case, Dumitrescu–Jiang's triangle theorem [R78](references.md#r78) can also be used.

In the remaining cases, each positive copy touches at most one axis segment. For a copy that touches only one axis segment, the covered length is at most its width in the $t$ direction, $hr$. If the negative copy $A-rK_a$ touches $k\ge2$ axis segments, then all $A_i\ge0$, and its $t$ lower limit is $u=\sum_i A_i-r$. The cut lengths on each contact shaft segment start from $\max(a,u)$ and end at $A_i$. The total length of the cuts shall not exceed

$$
\sum_{i\ {\rm  incident }}A_i-k\max(a,u)\le r+u-k\max(a,u)\le r-(k-1)a\le hr.
$$

The point contact contributes zero length. After integrating each shaft segment $d$ separately and adding them together, $dh\le h\sum_jr_j$ is obtained.

Take $da/(d-1+a)\le D<1$. Use central copies $DK_a$ and $d$, and vertex copies $(D/d)e_i+(1-D/d)K_a$. For $a\le t\le D$, the first sheet is placed at that point. If $t>D$, then some $x_i>D/d$, and $t\ge a+(1-a)D/d$, the corresponding vertex sheets are placed at that point. The total scale is $D+d(1-D/d)=d$. In particular, on the trapezoid in [Section 50](proof.md#s050), both the mixed coverage with any number of pieces and the optimal value using only three pieces are determined simultaneously.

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