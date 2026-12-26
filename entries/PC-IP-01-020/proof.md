# Supporting arguments

PC-IP-01-020 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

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

<a name="s111"></a>

## 111. References on simplex stability and communication

<a name="s111-01"></a>

### The public problem

The [Left to Solve catalog](references.md#r57) presents the [nine-dimensional problem](references.md#r159) with its own formal requirements. The facet must contain the orthogonal projection in its relative interior. The polarity argument uses precisely this strict test, including when a projection falls on the boundary. No formal acceptance is claimed. The [three-dimensional models](references.md#r170) involve different mass distributions.

<a name="s111-02"></a>

### Attribution of the two problems

The ten-dimensional construction, the normal-vector method and the rooted-tree interpretation of tipping have prior sources. [Papp and coauthors](references.md#r171) establish the eleven-vertex lower bound for mono-unstable point configurations. Polarity transfers that obstruction to the present homogeneous simplex. The integer tree tests supply a way to reproduce the obstruction, with weighted variants treated separately. In the companion communication problem [Cruzeiro](references.md#r172) treats general measurements in dimension three and a separation in dimension five. The restrictions to projective measurements and to a specified number of receiver settings matter.

<a name="s111-03"></a>

### Probability and Information Inequality

[Wu and Peng](references.md#r129) give an endpoint constant and [determine the jumps](https://doi.org/10.5281/zenodo.24710718) in a restricted model. Distinguish those statements from conclusions for arbitrary probability laws. Other contextual sources concern [queueing](references.md#r173), [separable states](references.md#r174) and [information inequalities](references.md#r175). None is used to infer the simplex obstruction or the communication bounds.

<a name="s111-04"></a>

### What the certificate checks

With the witness map fixed, the integer calculation checks the stated polynomial inequalities. It does not check the geometric implication from a failure of stable contact to that witness map.

<a name="s111-05"></a>

### A boundary contact

An equality at a second facet puts the foot of the perpendicular on the boundary. Stability in this problem requires the foot to be in the relative interior.

<a name="s111-06"></a>

### Scope of the conclusions

[Section 104](proof.md#s104) treats the uniform simplex problem in dimension nine. [Sections 105](proof.md#s105)–107 give checks and a preliminary weighted bound. The [separate article on the critical mass ratio](https://github.com/yangyangguang1991-tech/inequality-problems-01/tree/v1.0.0/entries/PC-IP-01-021) sharpens this bound. The results about $S_2(\varphi)$ are independent of this geometric argument.

Polarity converts the facet test to the equal-point-mass vertex criterion. The eleven-vertex lower bound excludes dimension nine. An integer construction gives examples from dimension ten on.