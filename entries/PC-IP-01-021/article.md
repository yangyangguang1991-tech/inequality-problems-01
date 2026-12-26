# The critical mass ratio for a nine-dimensional simplex with one stable facet

Yang-Guang Yang

## Abstract

For an interior reference point of a simplex, define the mass ratio as the ratio of its largest to its smallest barycentric coordinate. We characterize the infimum for monostability in dimension nine by an isolated real solution of a quadratic system. Its value lies strictly between $1.0480871674$ and $1.0480871678$. The infimum is unattained. The obstruction is a rooted tree with arms of lengths four and five. The proof combines a rank-two planar limit with certificates for a box of barycentric coordinates. We also prove strict bounds for the least volume-density ratio, using a second, oblique hyperplane cut. An exact arithmetic verifier and its data are supplied.

## 1. Statement and background

A facet is stable if the perpendicular projection of the reference point to its supporting hyperplane belongs to its relative interior. A projection on a boundary counts as a failure. Normalize positive masses $q_i$ so that their minimum is one. Placing masses proportional to $q_i$ at the vertices realizes the reference point. These masses specify the point only. We impose no density model inside the simplex.

**Theorem.** Let $R_*$ be the last but one coordinate of the zero specified in Section 3 below. A nondegenerate nine-dimensional simplex with exactly one stable facet and mass ratio at most $R$ exists if and only if $R>R_*$. Moreover,

$$
1.0480871674 < R_* < 1.0480871678.
$$

The unweighted case has a short proof by polarity from Corollary 6 of [Papp, Regős, Domokos and Bozóki](https://doi.org/10.1016/j.ejor.2023.04.028). Their [proof and certificates](https://github.com/dpapp-github/mono-unstable) concern equal point masses at the vertices. We use their rooted-tree method. The question here is how far the reference point can move, measured by a multiplicative change in its barycentric coordinates. Our proof permits some multipliers to depend on the masses. This keeps the certificate matrix affine throughout a closed box, including the singular corner.

## 2. Polarity and the quadratic certificate

Translate the reference point to zero. Let $v_i$ denote the vertices and let $u_i$ be the outward normal of the opposite facet, scaled so that its supporting equation is $u_i\cdot x=1$. Writing $M=\sum_i q_i$ gives

$$
 u_i\cdot v_j=1-\mathbf 1_{i=j} M/q_i,\qquad
 \sum_i q_i v_i=\sum_i q_i u_i=0.
$$

Indeed the off-diagonal entries are fixed and either weighted relation determines the diagonal. The table has rank nine. Conversely, ten vectors $u_i$ of rank nine satisfying the positive relation determine such a simplex in their span. Every nine are independent, so intersect the other nine planes to obtain $v_i$. The table gives strict feasibility for the remaining inequality and affine independence of the vertices. The restrictions cut out exactly their convex hull since $q_i(1-u_i\cdot x)/M$ are its barycentric coordinates.

The foot of the perpendicular is $u_i/\|u_i\|^2$. A failed facet therefore has a witness $p(i)$ with

$$
 e_i(u)=\|u_i\|^2-u_i\cdot u_{p(i)}\le 0.
$$

Norms strictly increase along these arrows by Cauchy--Schwarz and distinctness. Thus exactly one stable facet forces a rooted tree, with root numbered zero. Conversely, a full-rank realization of all nine arrows suffices, since a maximum-norm vector is stable.

For a scalar coordinate put $x=(x_1,\ldots,x_9)^T$, $q'=(q_1,\ldots,q_9)^T$ and $x_0=-q'^Tx/q_0$. Write $b_i$ for basis vectors in nine dimensions. Assign multiplier $q_0 w_i$ to an edge to the root and $w_i$ to every other edge. Set $a_i=w_i$ for a child of the root and zero otherwise. Twice the weighted sum of scalar edge expressions has matrix

$$
\begin{aligned}
 B(q,w)={}&\sum_{p(i)>0}w_i(2b_ib_i^T-b_ib_{p(i)}^T-b_{p(i)}b_i^T)\\
 &+2q_0\sum_{p(i)=0} w_i b_i b_i^T + aq'^T+q'a^T .
\end{aligned}
$$

**Box criterion.** Keep the $w_i$ on root edges constant and let all other $w_i$ be affine functions of $q$. If at every corner of $[1,R]^{10}$ the weights are positive and $B$ is positive semidefinite with positive trace, the tree cannot be realized in rank nine. Indeed these properties extend by convex combinations. The coordinate columns on the nine nonroot vertices span the entire nine-dimensional scalar space. The sum of their quadratic forms is strictly positive, contradicting the nine edge inequalities.

## 3. A planar system and a certified zero

Use the parent list $(0,1,2,3,0,5,6,7,8)$ and put $z_0=(1,0)$. In the order used by the verifier, the unknowns are the two components of each $z_1,\ldots,z_9$, nine weights $w_i$, the ratio $r$ and a scalar $k$. Set $L=(1,k)$ and $q_0=q_1=q_5=1$, with all seven other masses equal to $r$. Our 29 equations are

$$
\begin{aligned}
 e_i(z)&=0 &&(1\le i\le9),\\
 \sum_{i=0}^9 q_i z_i&=0,\\
 w_i(2z_i-z_{p(i)})-\sum_{p(j)=i}w_jz_j+q_iL&=0 &&(1\le i\le9).
\end{aligned}
$$

The data field **83.seed** in [the certificate](code/mass-certificate.json) gives a vector of integers. Divide by $10^{14}$ to obtain the center $c$. Use the closed ball in maximum norm of radius $\eta=10^{-10}$ about $c$. The center and the equations specify the number in the theorem without reference to any search algorithm.

**Lemma 1.** This ball contains exactly one zero. Its Jacobian is invertible, and its $r$ coordinate satisfies the stated strict bounds.

**Proof.** Let $f$ be the polynomial system and $J=f'(c)$. Exact Gauss--Jordan elimination in [the verifier](code/P116.py) checks

$$
 \|J^{-1} f(c)\|_\infty < \eta/4,\qquad
 40\eta\|J^{-1}\|_\infty < 1/4 .
$$

Matrix norms here are maximum absolute row sums. Centered differences of unit step give the derivative exactly. In each row the sum of the absolute quadratic coefficients is at most nine. Thus 40 is a valid Lipschitz bound for the derivative. The map $y\mapsto y-J^{-1} f(y)$ maps the ball into itself and has Lipschitz constant below $1/4$ there. The contraction theorem gives the zero and uniqueness in the ball. The same bound on the derivative of the map proves invertibility of $f'$ throughout the ball. Direct rational comparisons of the endpoints for $r$ prove the enclosure. $\square$

Write $r=R_*$ at this zero. The zero supplies both the obstruction and an approximating construction. To connect it with the matrix, let $S=w_1z_1+w_5z_5$. Add the root equation to the last nine vector equations, leaving its residual $L-S$ at the root. Taking the sum of scalar products with the corresponding $z_i$ gives $2\sum_i w_i e_i(z)+L\cdot\sum_i q_i z_i=0$. Taking products with the same vectors rotated through a right angle also gives zero, since contributions of the two ends of each edge cancel. Hence $L-S$ is perpendicular to both $z_0$ and its rotation. Thus $S=L$ and the two nonroot coordinate columns belong to the kernel of $B$. They are independent by the nonzero determinant of $z_8,z_9$ checked with the error margin in Lemma 1.

## 4. Exhausting the trees

Encode a rooted tree by enclosing the sorted list of its children's codes in parentheses. Sort children first by size and then lexicographically. The verifier forms the child multiset recursively in nondecreasing order, adding up to the required size minus one. Removing the root recovers that multiset uniquely. Lexicographic sorting within each size and preorder traversal fix all indices. The counts for sizes one through ten are

$$
1,\ 1,\ 2,\ 4,\ 9,\ 20,\ 48,\ 115,\ 286,\ 719 .
$$

The data use zero-based tree indices. For 717 trees we work at the slightly larger rational ratio $10481/10000$. Denote the supplied positive base weights by $w$ and form $Q=B(\mathbf1,w)$. At a general mass vector $q$, use $w_i(q)=w_i$ for edges to the root and $w_i(q)=q_0 w_i$ for all other edges. Thus every actual edge multiplier is $q_0 w_i$. This affine choice leaves the root-edge weights fixed as required by the box criterion. With $\mathbf1$ now the nine-vector of ones, the matrix is $q_0Q+a(q'-q_0\mathbf1)^T+(q'-q_0\mathbf1)a^T$, where $q'$ denotes the nine nonroot masses. Fraction-free elimination verifies all leading minors positive. Set $D=\det Q$ and $H=\operatorname{adj}Q$. The program checks $QH=DI$. For the binary vector $s$ of nonroot mass changes define

$$
 A=a^THa,\qquad F=s^THs,\qquad G=a^THs.
$$

In particular, multiplying the corner matrix by 10000 gives $10000Q+481(as^T+sa^T)$ at the lower root mass. At the upper root mass the matrix is $10481Q-481(as^T+sa^T)$, with $s$ now indicating low nonroot masses. Congruence by $Q^{-1/2}$ gives the two possible nonzero eigenvalues $(G\pm\sqrt{AF})/D$ for the unscaled perturbation. A missing direction contributes zero. For each of 512 binary vectors the program verifies

$$
 \min(10000D+481G,10481D-481G)>481\sqrt{AF}
$$

by checking the sign and the square. This covers all corners. No rounded eigenvalues enter the proof.

For indices 83 and 84 the second arm respectively ends in a chain and a fork. The data give a matrix $C$ with ten rows and nine columns, scaled by $10^6$. After dividing by this factor put

$$
 w_i(q)=w_i^0+\sum_{j=0}^9 C_{ji}(q_j-\bar q_j).
$$

Columns 1 and 5 vanish. At index 84, $w^0$ and the value of $r$ for the anchor $\bar q=(1,1,r,r,r,1,r,r,r,r)$ are simply rational data taken from **84.seed** divided by $10^{14}$. Use the full box up to $10481/10000$. At index 83 they are the exact weights and ratio from Lemma 1 and the box ends at $R_*$. No assumption about the optimality of the coefficients of $C$ is needed.

For both indices the program evaluates the rational centers of the corner matrices. It checks $1/2<w_i(q)<15$ there and subtracts $10^{-6} I$ before testing positive definiteness by fraction-free elimination. The only exception is the anchor corner at index 83, where this test is performed on the first seven rows and columns.

Here is the error estimate for index 83. Each mass and each anchor mass changes by at most $\eta$. Since $|C_{ji}|<5$, a weight changes by at most $101\eta$, and each root weight by at most $\eta$. Root weights stay below 11 and masses below 2. Each product of a root weight and a mass changes by at most $13\eta$. Thus every matrix entry changes by less than $300\eta$ and the operator norm changes by at most $2700\eta<10^{-6}$. Positivity survives in each tested block. At the exceptional corner the two independent kernel vectors already found and the positive seven-dimensional block give inertia $(7,0,2)$ in positive, negative and zero order. This proves the box criterion for all trees, including equality at the threshold.

## 5. Approaching the threshold

Replace the nine equations $e_i(z)=0$ in Section 3 by $e_i(z)=-t$, keeping every other equation unchanged. Invertibility in Lemma 1 and the implicit function theorem give solutions continuous in $t$ for all sufficiently small positive $t$. Their ratios $r(t)$ tend to $R_*$ and remain greater than one. Fix any $R>R_*$ and take $t$ small enough that $r(t)<R$.

To attain full rank, append to $z_i(t)$ the vector

$$
 \epsilon\left(d_i-q/M\right),
$$

where $d_0,\ldots,d_9$ are the ten standard basis vectors. The weighted sum is still zero. The appended vectors alone have rank nine because their only relation is proportional to $q$. The full vectors have exactly that rank as well. The edge inequalities are strict for sufficiently small positive $\epsilon$ by continuity. Section 2 now constructs a nondegenerate simplex with exactly one stable facet. Together with the box criterion this proves the theorem. $\square$

## 6. An application to volume densities

[Almádi, Dawson and Domokos, Theorem 2.5](https://arxiv.org/abs/2612.20133) study the least ratio between the largest and smallest densities of a solid whose center of mass is prescribed. Their optimal density takes two values on opposite sides of a hyperplane. The ratio in our theorem concerns barycentric coordinates. The following estimates relate the two optimization problems.

**Corollary.** Let $D_*$ be the infimum of the essential density ratio over nondegenerate solid nine-simplices with exactly one stable facet at their center of mass. For $a=7R_* /(3+7R_*)$ put

$$
 J(a)=252\int_a^1(t-a)t^6(1-t)^2\,dt.
$$

Then

$$
 1.09848 < R_*^2 < D_* < 1.159606 < 1+\frac{a-7/10}{J(a)} < 1.19189 .
$$

**Proof.** Write $X$ for barycentric coordinates of a uniform point. An affine change of variables gives the uniform distribution on the probability simplex. Conditional on the sum of two coordinates, their split is uniform. Integrating the two simplices of fixed block masses shows that the sum of any seven coordinates has density $252t^6(1-t)^2$ on the unit interval.

Normalize the volume density $f$ to satisfy $1\le f\le D$. If two center coordinates have ratio $r\ge1$, put $Y=X_i-rX_j$, with $i$ the larger. Then $\mathbb E(fY)=0$. The conditional split and $\mathbb E(X_i+X_j)=1/5$ give $\mathbb E Y_+=1/(10(1+r))$. Thus

$$
 0\le (1-r)/10+(D-1)/(10(1+r)).
$$

Taking the extreme pair gives $D\ge r^2$. This proves the weak lower bound. Strictness for the infimum is proved below.

For a first upper bound use the approximating simplices of Section 5. Write $r=r(t)$ and $a_r=7r/(3+7r)$. Let $T$ be the sum of the seven coordinates belonging to the heavier group. Set

$$
 f=1+\frac{a_r-7/10}{J(a_r)}\,\mathbf 1_{T>a_r}.
$$

The equality $\mathbb E[f(T-a_r)]=0$ and permutation symmetry within each group give exactly the required center. This density is optimal for that particular center, since under $1\le f\le D$ the largest possible value of $\mathbb E[f(T-a_r)]$ is $7/10-a_r+(D-1)J(a_r)$. Pass to the limit by continuity. The function $J$ is positive and decreasing here. Evaluating the polynomial integral at both rational endpoints of the enclosure for $R_*$ bounds the limiting ratio for this center strictly between $1.19$ and $1.19189$.

**Strictness of the lower bound.** Suppose that a sequence of monostable examples has density ratios tending to $R_*^2$. By the theorem and the pairwise estimate its barycentric ratios tend to $R_*$. Normalize the least mass to one. Pass to a subsequence with one fixed rooted tree and convergent masses. The limiting matrix for the certificate of Section 4 must be singular. Indeed positive definiteness and positivity of the multipliers would persist in a neighborhood of the limit, contradicting the edge inequalities there. Only tree 83 at the anchor is possible. At any other point the convex combination involves at least one positive definite corner with positive coefficient. The center mass of the seven specified coordinates thus tends to $a$. Writing that mass as $b$, the inequality

$$
0=\mathbb E[f(T-b)]\le 7/10-b+(D-1)J(b)
$$

gives a limiting density ratio of at least $1+(a-7/10)/J(a)>1.19$. This contradicts $R_*^2<1.19$.

**An oblique cut.** Use the ordered coordinates from tree 83. Set

$$
\begin{aligned}
g={}&(10000,1449,-1245,-2185,-2480,\\
    &\quad 2248,-665,-1827,-2263,-2403),\\
h={}&159606/10^6,\qquad f(X)=1+h\mathbf 1_{g\cdot X<0}.
\end{aligned}
$$

For distinct nonzero entries of $g$ define

$$
V(g)=\sum_{k:g_k>0}\frac{g_k^{10}}{\prod_{j\ne k}(g_k-g_j)}.
$$

Then $V(g)=10\mathbb E[(g\cdot X)_+]$. To see this, take the ninth divided difference of $s\mapsto(s_+)^{10}$. Its interpolation formula is the displayed sum. For completeness, the divided difference on $n+1$ knots is the integral of the $n$th derivative at their barycentric combination over the standard coordinate simplex of volume $1/n!$. This follows by induction from the constant one-knot rule. Hold the $n-1$ middle coordinates fixed and integrate over the split of the remaining mass between the first and last knots. The fundamental theorem of calculus gives the difference of the two lower-order integrals divided by the last knot minus the first. In our case the ninth derivative is $10!s_+$, proving the formula. Differentiation under the expectation is justified by the bound $X_i$ on the difference quotients of the positive part and the nullity of the cutting plane.

Thus the center has masses proportional to

$$
q_i=10\mathbb E[f X_i]=1+h(1-\partial_i V(g)).
$$

In order, let $10^{12}z_i$, for $1\le i\le9$, be the rows of the following integer matrix.

$$
\begin{pmatrix}
184139421676&387597845777\\
-93998604881&300632583510\\
-199101297674&191168464681\\
-236857481165&109494873650\\
185412221542&-388631605295\\
-96615724966&-296835516049\\
-201027985701&-180636377310\\
-235627582546&-92497828579\\
-243735592011&-33491697672
\end{pmatrix}
$$

Set $z_0=-\sum_{i=1}^9q_i z_i/q_0$. Direct rational substitution, implemented in the function **density** of the verifier, gives $e_i(z)<-5/10^9$ for all nine edges. Section 5 now supplies the full-rank lift, preserving the center. The same strict inequalities persist for a sufficiently small decrease of $h$, since only $q$ and the resulting $z_0$ vary continuously. This gives the strict upper bound. The exact infimum for volume densities remains undetermined. $\square$

## 7. Reproduction and attribution

In the local **code** directory run **python -B P116.py** under Python 3.10 or later. The only input is [mass-certificate.json](code/mass-certificate.json). All comparisons are rational or integral. The proof requires the explicit inequalities in Section 4, the contraction argument and the implicit function theorem in addition to the finite computations. This is a computer-assisted proof proposal. It has no formal proof assistant certificate.

The starting point for the equal-mass bound is [Corollary 6 and Theorem 7 of Papp et al.](https://arxiv.org/pdf/2302.04252#page=5). The question for a [homogeneous simplex in dimension nine](https://lefttosolve.com/physics/p/monostable-homogeneous-simplex-dimension-nine) is a distinct statement. See also [Dawson and Finbow](https://doi.org/10.1023/A:1010339220243). For the associated uniform constructions and a weaker rational enclosure, see the [supporting proofs](proof.md#s104).
