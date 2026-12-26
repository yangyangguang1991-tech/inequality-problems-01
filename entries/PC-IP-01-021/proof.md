# Supporting arguments

PC-IP-01-021 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

<a name="s104"></a>

## 104. Stable facets of a uniform simplex in dimension nine

> The equal-mass vertex obstruction is due to Papp and coauthors. Its application here uses polarity.

<a name="s104-01"></a>

### Theorem 84

Every nondegenerate nine-dimensional simplex of uniform volume density has at least two stable facets. More generally, for $d\ge1$ a uniform simplex of dimension $d$ with exactly one stable facet exists if and only if $d\ge10$. Throughout, a facet has codimension one. Dawson constructed the ten-dimensional example in 1985. Dawson and Finbow ruled out dimensions at most eight in 2001. Bozóki and coauthors recorded the remaining dimension-nine case. Left to Solve lists the formal question separately. The argument here is a mathematical proof proposal with no claim of a verified Lean submission. The original problems related to the nine-dimensional space are [R159](references.md#r159), Dawson–Finbow’s history and criteria [R160](references.md#r160), Dawson–Finbow 2001 [R161](references.md#r161), and Bozóki et al.’s discussion of the nine-dimensional space [R162](references.md#r162).

<a name="s104-02"></a>

### Center of mass and polar simplex

Let the vertices of the non-degenerate simplex be $v_0,\ldots,v_d$. Translate an internal reference point to the origin. Write its positive barycentric weights as $q_i$, i.e., $\sum_i q_i v_i=0$, and denote it as $M=\sum_iq_i$. The uniform solid can be taken as $q_i=1$. Let $u_i$ be the normal vector of the opposite hyperplane, and normalize it to obtain the equation as $\langle u_i,x\rangle=1$.

$$
\langle u_i,v_j\rangle=1\quad(j\ne i),\qquad
\langle u_i,v_i\rangle=1-M/q_i,\qquad \sum_iq_i u_i=0.
$$

The first equation defines the hyperplane, the second equation is derived from the linear relationships of the vertices. The last equation merely requires an inner product with each $v_j$. These normal vectors span the entire space, with each $d$ being linearly independent. In fact, fixing $k$, if $\sum_{i\ne k}a_i u_i=0$, and an inner product with $v_k$ yields $\sum a_i=0$, then comparing with each $v_j$ gives $a_j=0$. Conversely, for any $d$ rank and $d+1$ normal vectors satisfying the above positive relations, the $d$ planes other than the $i$ th one are combined to obtain $v_i$. The same inner product relation indicates that $v_i$ satisfies all half-space constraints, $\sum q_i v_i=0$, and each face pairs with its opposite vertex. Thus, a simplex with that point as a reference point is constructed.

<a name="s104-03"></a>

### Projection Criterion

The perpendicular foot from the origin to the affine hull of facet $i$ is $u_i/\|u_i\|^2$. It lies in the relative interior precisely when $\langle u_i,u_j\rangle<\|u_i\|^2$ holds for every $j\ne i$. Thus facet $i$ fails to be stable if and only if there is a witness $j\ne i$ satisfying

$$
\langle u_i,u_j\rangle\ge\|u_i\|^2. \tag{104.1}
$$

Equality puts the foot on another supporting hyperplane and therefore excludes relative-interior contact as well. By Cauchy–Schwarz and $u_i\ne u_j$, the arrow $i\to j$ strictly increases the norm. Every vector of maximum norm gives a stable facet. If exactly one facet is stable, choosing one arrow at each other index yields a tree rooted at that facet. Conversely, a full-rank structure satisfying all root-directed arrows has exactly one stable facet, since at least one facet is stable and the arrows exclude every facet except the root.

<a name="s104-04"></a>

### The published results yield a negative answer

In the uniform case $\sum_i u_i=0$. Placing equal masses at the vertices $u_i$ of the polar simplex therefore puts their center of mass at the origin. A vertex is the unique point of contact with the supporting hyperplane perpendicular to $u_i$ precisely when it satisfies all the strict inequalities in the preceding section. This is exactly the criterion for unstable equilibrium at a vertex used by Papp, Regős, Domokos, and Bozóki. Their Theorem 7 uses the weak inequality (104.1) at the remaining points. Their Corollary 6 requires at least eleven equal point masses for such a skeleton to have a single unstable vertex, regardless of ambient dimension. A nine-simplex has only ten facets. This argument also excludes lower dimensions, and a segment can be checked directly. The known constructions from dimension ten on complete the proof. [Section 106](proof.md#s106) gives a uniform rational realization. The proof method and the priority of the eleven-vertex lower bound belong to the cited authors. This paper points out its direct implications for open nine-dimensional problems, and provides a compressed proof and weighted generalization of the entire computation. Papp et al. originally derived Theorem 7 [R163](references.md#r163), the 2023 official publication version [R164](references.md#r164), and the author's original computation proof [R165](references.md#r165)

<a name="s105"></a>

## 105. An exhaustive set of 719 integer certificates

<a name="s105-01"></a>

### Theorem 85

Suppose that at most ten vectors have sum zero. If these vectors satisfy each edge $u_i\cdot(u_i-u_{p(i)})\le0$ in a rooted tree, then they are all zero. Repeated vectors and arbitrary finite ambient dimensions are allowed. The equal weights in the hypothesis refer to vertices.

Take ten points, with the root number being 0. For any coordinate, set $x=(x_1,\ldots,x_9)^t$, and eliminate $x_0=-\mathbf1^t x$. Let $e_i$ be the $i$ th unit vector. Define a symmetric integer matrix of order nine.

$$
B_i=\begin{cases}
2e_i e_i^t-e_i e_{p(i)}^t-e_{p(i)}e_i^t,&p(i)\ne0,\\
2e_i e_i^t+e_i\mathbf1^t+\mathbf1 e_i^t,&p(i)=0 .
\end{cases}
$$

Each item $x^t B_i x=2x_i(x_i-x_{p(i)})$. If there exists a positive integer $w_i$ such that $Q=\sum_i w_i B_i$ is positive definite, then as long as one coordinate contains $x\ne0$, the sum over all coordinates yields $\sum_i2w_i u_i\cdot(u_i-u_{p(i)})>0$, which contradicts the edge condition. With fewer than ten points, a zero vector can be added under the root until ten points are reached, still satisfying the same condition. The addition is used solely for this vector lemma.

The subtrees of the root can be uniquely decomposed into several unordered rooted trees. Using a bracket encoding with pairs of brackets around each subtree, and concatenating them according to the size of the subtrees and lexicographical order for equal sizes, all unlabeled types without omissions can be listed individually by induction. The numbers of subtrees ranging from 1 to 10 are $1,1,2,4,9,20,48,115,286,719$. The trees are sorted lexicographically based on the complete bracket string, and non-root nodes are numbered in preorder. Appendix O, paragraph 1, lists all integer weights in this order, with the maximum component being 1024. The nine order principal minors of Bareiss fractions free elimination exact verification $Q$ are all positive. Thus, 719 matrices cover the $9!=362880$ parent index table of the original paper examined by increasing labels. The weights are used only for row-by-row verification of clear inequalities, and there is no need to reproduce the numerical optimization of the weights. Section 2.3 of the original paper [R166](references.md#r166)

<a name="s105-02"></a>

### A theorem of alternatives for fixed weights and a fixed tree

For any positive $q$, the root can be eliminated. Let $F_i$ denote the symmetric matrix of $2q_0x_i(x_i-x_{p(i)})$. The given parent index can be achieved by $d+1$ full-rank normal vectors, provided there exists a positive definite $d$-order Gram matrix $G$ such that $\operatorname{tr}(F_iG)\le0$ holds for all $i$. Conversely, $G$ can be decomposed into all non-root vectors, and the weighted sum can be restored to zero to obtain the root. This feasibility condition is also equivalent to the cone $\{\sum_i c_iF_i:c_i\ge0\}$ containing no nonzero positive semidefinite matrix. In fact, if both matrices exist simultaneously, the trace inner product leads to a contradiction. If the positive definite cone and the polyhedral cone $\{G:\operatorname{tr}(F_iG)\le0\}$ do not intersect, a convex separation theorem with one side as an open set yields a non-zero separation matrix. Both sides are closed under scaling, so the separation constant must be zero. The matrix is non-negative on the positive definite cone, hence positive semidefinite. It is non-positive on the polyhedral cone, so by the finite-dimensional Farkas lemma, it is a non-negative linear combination of $F_i$. [Section 105](proof.md#s105) actually finds a positive definite combination, thus the rank-decreasing vector group is also excluded.

<a name="s106"></a>

## 106. An integer seed in dimension ten

<a name="s106-01"></a>

### Theorem 86

Each $d\ge10$ possesses a uniform simplex implemented by a full-rank rational Gram matrix, and except for the unique stable facet, each surface violates stability with strictly positive residual terms. The ten-dimensional seed requires only two columns of planar integer coordinates and a regular simplex. Dawson has proved this existence result. The seed here follows the two-arm structure of Conway's double helix, and Table 1 by Domokos–Kovács provides examples of relevant angles. Early constructions and sources [R160](references.md#r160), Domokos–Kovács Table 1 [R167](references.md#r167)

Let $n=d+1$. First take $n=11$. The plane roots are $z_0=(24,0)$, and the two arms are

$$
(5,\pm10),\quad(-2,\pm8),\quad(-5,\pm5),\quad(-6,\pm3),\quad(-6,\pm2),
$$

The edges are connected to the root in the listed order, all along the same symbol. Let $a_i=11z_i+(4,0)$, then $\sum_i a_i=0$. The five $\langle a_i,a_{p(i)}-a_i\rangle$ listed outward from the root for each arm are successively $231,550,132,44,242$. Take $u_i=(a_i,e_i-\mathbf1/11)$. The additional coordinates reduce the residual of each edge by exactly 1, while ensuring that these vectors have rank ten and sum to zero. The polar simplex in the linear span of this space provides the required example.

If $m=n-11\ge1$, the original root $a_0=(268,0)$ is replaced by $99a_0/100$, and $m$ plane vectors $a_0/(100m)$ are added, all connecting edges are formed to the new root. The plane remains zero. The residual of the two edges originally connected to the root only decreases by $268\cdot59/100<231$. The residual of each added vector is $\|a_0\|^2(99m-1)/(100m)^2$. Each plane vector is assigned the $(e_i-\mathbf1/n)/(100m)$. The residual of all edges decreases by only $(100m)^{-2}$, thus remaining strictly positive. The rank of the assigned coordinates is $n-1$, and the zero sum of all vectors limits the total rank to $n-1$. All $d\ge11$ are obtained via the inverse construction in [Section 104](proof.md#s104).

<a name="s107"></a>

## 107. A rational bracket and a weighted construction

> This section gives a preliminary bracket and explicit witnesses. The [threshold article](article.md) supplies the exact characterization and the separate result on volume densities.

<a name="s107-01"></a>

### Theorem 87

Let $d\le9$ be the point designated by the positive centroid coordinates $q_i$ as the centroid. If $\max q_i/\min q_i\le30/29$, each non-degenerate $d$-dimensional simplex has at least two stable faces. In nine-dimensional space, there exists an example with exactly one stable face, and the ratio of its positive barycentric weightss is $201/190$. Therefore, the lower bound of the mass ratio that makes a single stable simplex in nine dimensions possible lies at $[30/29,201/190]$, and the numerical value is approximately $[1.03448,1.05790]$. The exact critical value between two rational numbers remains to be determined. The mass here can be achieved using vertex weights, and the uniform solid corresponds to equal values in all coordinates.

<a name="s107-02"></a>

### Exclusion of the entire mass range

The re-scaleing makes $1\le q_i\le30/29$. Fix the trees and certificates in [Section 105](proof.md#s105). Denote $a_i=w_i$ as $p(i)=0$, and the rest as $a_i=0$. By $q_0x_0=-\sum_{i>0}q_ix_i$, after eliminating the root coordinates and removing the denominators, the certificate matrix becomes

$$
Q(q)=q_0 Q+a(q'-q_0\mathbf1)^t+(q'-q_0\mathbf1)a^t,\qquad q'=(q_1,\ldots,q_9)^t.
$$

These are ten affine functions for mass parameters. Thus, it suffices to prove that all vertices of the mass box are positive definite. After multiplying by 29, when $q_0$ takes the lower endpoint, $29Q+as^t+sa^t$ is obtained, and when it takes the upper endpoint, $30Q-as^t-sa^t$ is obtained, where $s\in\{0,1\}^9$ can be any value. In the upper-end case, $s_j=1$ represents the lower endpoint of the $j$ th mass parameter.

Let $D=\det Q>0$, $H=\operatorname{adj}Q$, $A=a^tHa$, and $F=s^tHs$, $G=a^tHs$. After the $Q^{-1/2}$ congruence transformation, the rank-two eigenvalues in the space spanned by the two vectors are $(G\pm\sqrt{AF})/D$. When degenerate, the missing direction can be denoted as zero. Thus, the following four pure integer comparisons ensure positive definiteness.

$$
29D+G>0,\quad(29D+G)^2>AF,\quad
30D-G>0,\quad(30D-G)^2>AF.
$$

Appendix O also verifies $QH=DI$, and then validates these comparisons one by one for $719\cdot2^{10}=736256$ corner points. Any interior point is a convex combination of corner points, and positive definiteness extends throughout the closed box. When there are fewer than ten points, any zero vector added can be assigned a mass within the box.

<a name="s107-03"></a>

### Nine-dimensional weight distribution example

The root has a number of 0, and the non-root indicators are the parent indicators from 1 to 9 in order: $(0,1,2,3,0,5,6,7,7)$. Take the planar integer points in this order.

$$
\begin{aligned}
z_0&=(100000,0),&z_1&=(18827,39092),&z_2&=(-9410,30327),\\
z_3&=(-20039,19265),&z_4&=(-23846,11014),&z_5&=(18528,-38851),\\
z_6&=(-9881,-29251),&z_7&=(-20174,-17105),&z_8=z_9&=(-23243,-7239).
\end{aligned}
$$

Take $q_0=q_1=q_5=190$, and the remaining seven are all 201. The total mass is $M=1977$, $b=\sum q_i z_i=(414,-38)$. Write $l_i=Mz_i-b$, and take

$$
u_i=(l_i,e_i-q/M),\qquad q=(q_0,\ldots,q_9)^t.
$$

Then $\sum q_i u_i=0$, the additional coordinates make the linear span of the space exactly nine-dimensional. The smallest value in the planar quantity $\langle l_i,z_{p(i)}-z_i\rangle$ is $82751921$. The total edge residue equals $M$ times this planar quantity plus $-1+(q_i-q_{p(i)})/M$, which remains strictly positive. By applying the inverse construction in [Section 104](proof.md#s104), the nine-dimensional solid and the required internal centroid are obtained. Paragraph 2 of Appendix O calculates each item individually to include all actual Gram inner products involving duplicate planar points.

An isolated zero of a system of 29 quadratics specifies the infimum between 1.0480871674 and 1.0480871678. A singular certificate excludes the endpoint and a perturbation approaches it. For volume densities the infimum is strictly between the square of this ratio and 1.159606.