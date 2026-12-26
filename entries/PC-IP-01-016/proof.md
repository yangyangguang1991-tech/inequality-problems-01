# Supporting arguments

Section numbers serve as locators within the volume. The following result and its proof appear in the [article](article.md) and [typeset paper](article.pdf).

At every rank, the one-sided permanent comparisons hold for squared second singular value at most 5309/25600. The proof uses a joint lower bound for diagonal and off-diagonal row energies and rational certificates. A positive four-cycle family gives an upper obstruction.

PC-IP-01-016 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

<a name="s066"></a>

## 66. A sharp permanent ratio with two entries per row

<a name="s066-00"></a>

Write $\operatorname{per}A=\sum_{\pi\in S_n}\prod_i A_{i,\pi(i)}$ and $d_n=n!/n^n$. Gyires's 1978 problem compares the permanents of $\operatorname{per}(A)^2$ and $AA^T,A^TA,A^2$ for a nonnegative doubly stochastic matrix $A$. One human–AI collaboration treats mixtures of at most six permutations of order five. A separate manuscript proves the result in order four and obtains local results at higher orders. For the fourth order, there are already prior works by Ozols, and Lavi has also reported that two permutation mixtures of any order satisfy the original conjecture. Below, using the Birkhoff polyhedra used in [Section 55](proof.md#s055), we ask about the optimal constants for the two versions on their sparse faces. Lavi’s paper and prior results [R98](references.md#r98), the manuscript on the fifth and all-order neighborhoods [R99](references.md#r99), and the formulas (1) and (2) in the main text of the fourth-order manuscript [R100](references.md#r100).

<a name="s066-01"></a>

### Theorem 51

Let $n\ge2$, with at most two positive elements per row. Let $\lambda=1+\sqrt2,\ \mu=1-\sqrt2$, and define

$$
H_k=\lambda^k+\mu^k+2,\qquad c_k=4/H_k.
$$

Among all such $n$-order doubly stochastic matrices, the following two ratios achieve their minimum values within this class $c_n$.

$$
\frac{\operatorname{per}(A)^2}{\operatorname{per}(AA^T)},\qquad
\frac{4\operatorname{per}(A)^2}{\operatorname{per}(AA^T)+\operatorname{per}(A^TA)+2\operatorname{per}(A^2)}.
$$

All minimal matrices of the first form are precisely the independent row and column permutations of $(I+P_n)/2$, and $P_n$ is a single $n$ cycle. The second form also requires that the multiset of row vectors equals the multiset of column transposes. This condition can be satisfied. $c_2=d_2=1/2$. All $n\ge3$ have $c_n>d_n$. For example, the optimal coefficient for the fifth order is $1/21$, while the coefficient for the general Gyires conjecture is $120/3125$.

<a name="s066-02"></a>

### The constants of each face

If a row contains only one positive element, that element is 1, and the column it belongs to also has a single element. The same conclusion applies to columns with only one positive element. After removing all such isolated matches, the remaining columns have at least two positive elements. The total number of positive elements in each row and column indicates that the degree of every remaining row and column is 2. Therefore, its bipartite support graph decomposes into disjoint even cycles. By permuting the rows and columns separately, the matrix is divided into isolated $[1]$ and $A_k(t)=(1-t)I_k+tP_k$ blocks. On each cycle of length $2k$ the row and column sums force alternating weights $t,1-t$. On the closed surface defined by these rings, $0\le t\le1$ can be selected independently in blocks. The two Gram permanents remain unchanged under independent row and column permutations, and the block permanents are multiplied together. If the block size is $k_1,\ldots,k_m$ (including a single point), the optimal constant for the first ratio of that face is exactly $\prod_j c_{k_j}$, and $t=1/2$ must be used for each non-trivial ring.

<a name="s066-03"></a>

### Calculation for a single cycle

Write $\alpha=1-t,\ \beta=t,\ p=\alpha\beta,\ a=\alpha^2+\beta^2$. The original matrix has only two complete matches, so $\operatorname{per}(A_k)=\alpha^k+\beta^k$. Its Gram matrix is $aI+p(P_k+P_k^T)$. When $k\ge3$, the permutation in the permanent consists of several adjacent transpositions and fixed points, or it is one of two oriented rings. The weight of optional fixed points is $a$, the weight of each transposition is $p^2$, and the weight of each ring term is $p^k$. The sum over circular matchings is the trace of $\left(\begin{smallmatrix}a&p^2\\1&0\end{smallmatrix}\right)^k$. To see this, along the ring, it is recorded whether the current position has been occupied by the previous paired side. Completing one full cycle requires the initial and final states to be consistent.

$$
\operatorname{per}(A_k A_k^T)=L_+^k+L_-^k+2p^k,\qquad L_\pm=(a\pm\sqrt{a^2+4p^2})/2.
$$

For $k=2$ the two off-diagonal entries are $2p$. Direct expansion gives $a^2+4p^2$, in agreement with the formula. If $p=0$, the ratio is one.

When $p>0$, by symmetry, set $\alpha\ge\beta$, then $u=\log(\alpha/\beta)\ge0$ and $\sinh v=\cosh u$. After division by $p^k$, the numerator is $2+2\cosh(ku)$. The denominator is $2+2\cosh(kv)$ when $k$ is even, and $2+2\sinh(kv)$ when $k$ is odd. The logarithmic derivative of the numerator with respect to $u$ is $k\tanh(ku/2)$. The logarithmic derivative of the denominator with respect to $v$ is strictly less than $k$ in both cases. Its value is $k\tanh(kv/2)$ for even numbers and $k\cosh(kv)/(1+\sinh(kv))$ for odd numbers. For $u>0$ and $v'=\sinh u/\cosh v<\tanh u\le\tanh(ku/2)$. Therefore, the ratio strictly increases with $u$, and the unique minimum occurs at $u=0$, which is $t=1/2$. At this point, $\exp(v)=\lambda$, and substituting back gives $c_k$.

<a name="s066-04"></a>

### From one row to a full sparse matrix

For each $k\ge1$, there is $\lambda^k<H_k<2\lambda^k$. The second case is directly verified in $k=1$, and $H_k/\lambda^k\le(1+\lambda^{-k})^2<2$ is used in $k\ge2$. Thus, $H_iH_j<4H_{i+j}$ is equivalent to $c_ic_j>c_{i+j}$. When multiple blocks are involved, the constant is strictly greater than that of a single full-length ring, which proves all cases of equality in the first equation. There is also $\lambda H_k-H_{k+1}=2\sqrt2(1+\mu^k)>0$, so $c_{k+1}/c_k>1/\lambda$. On the other hand, $d_{k+1}/d_k=(k/(k+1))^k$ decreases with $k$ and for $k\ge4$ is at most $(4/5)^4<1/\lambda$. Checking $c_2=1/2,c_3=1/4,c_4=1/9$ directly gives the comparison with $d_k$. Here the base of exponential growth of $c_k/d_k$ is $e/(1+\sqrt2)$.

<a name="s066-05"></a>

### The original Gyires inequality and equality cases

For any real matrix $X,Y$, the inner product of the symmetric tensor products of the rows gives $\operatorname{per}(XY^T)$ (the sum of the tensors arranged in all rows divided by $\sqrt{n!}$). Cauchy–Schwarz therefore yields $\operatorname{per}(A^2)\le\sqrt{\operatorname{per}(AA^T)\operatorname{per}(A^TA)}$. In the class of matrices mentioned above, the two Gram permanents are equal, since each cyclic block exchanges with its own transpose. Hence, the trinomial ratio is also at least $c_n$. To achieve equality, apply the reflected permutation $R$ with a negative subscript and multiply it left by $(I+P_n)/2$. $R$ and $RP_n$ are both symmetric matrices, and the resulting matrix is symmetric. Hence, the three terms are equal. When the first ratio equals 1, the second ratio equals 1 only if the two symmetric tensors above are proportional. The corresponding polynomials are a product of row linear forms and a product of column linear forms, with the all-ones vector being 1. The unique factorization of polynomials and the condition that each row and column sum is 1 indicate that proportionality is equivalent to the multiplicity set being identical for two sets of vectors. Thus, this subclass of any order simultaneously satisfies two sharp inequalities and all their equality conditions.

<a name="s067"></a>

## 67. Sources on permanent ratios

<a name="s067-01"></a>

### permanent inequality

The coefficient of the original Gyires problem is $d_n=n!/n^n$. Lavi’s paper clearly includes the progress made on any order of two permutation mixtures that satisfy the original inequality, and the early computer proof for the fourth order is attributed to Chris Ozols. Ozols’ public repository description uses Lean’s native_decide. the manuscript explained the proof and certificate for Gemini development candidates, which were reviewed and recalculated by OpenAI Codex. The range of "at most six permutations" corresponds to a fifth-order problem. McBee's manuscript and code release page provided a complete argument in a fourth-order Gram form, and the models listed are Gemini and ChatGPT. [Section 66](proof.md#s066) actually determines the optimal Gram coefficients on the support surface, the optimal coefficients for the two ratios across the entire sparse class, and the configuration attaining equality. Each ring has independent parameters, covering matrices that typically cannot be expressed as a single permutation to uniformly mix weights. Lavi’s paper on the Foregger conjecture also provides the extreme values of the permanent for a single ring matrix. This paper does not provide the complete Lean documents for these projects. The Gyires conjecture for dense matrices of order greater than five remains unresolved. Lavi problem records [R98](references.md#r98), Ozols original repository [R101](references.md#r101), certificates in order five and contribution descriptions [R99](references.md#r99), McBee version and certificates [R102](references.md#r102), and Foregger manuscript [R103](references.md#r103).

<a name="s067-02"></a>

### Convex Geometry

[Rotem, Schejter and Slomka](references.md#r95) determine the illumination number of a polydisk and the covering number of a torus by products of open semicircles. [Schejter](references.md#r80) studies complex graph bodies. The variable-scale cost differs from the number of illuminating directions. For the scale functional $g_\alpha$ and related questions see [Glazyrin](references.md#r93) and [Gorodzha](references.md#r104). The [three-dimensional Hadwiger paper](references.md#r105) concerns the eight-copy bound.

<a name="s067-03"></a>

### Reverse covering and plane problems

Fáry–Rédei’s simplex central symmetry volume is the input for Section 64. This section transforms quantities at a fixed scale of 1 into the optimal unit cost efficiency for all strictly reduced scales, considering both the boundary and interior regions. Januszewski–Lassak studies the common scale of reverse copies under a specified number of slices, including the sharp result for the two-slice scale $4/3$. The plane positive lower bound of Soltan–Vásárhelyi, the sign-containing conclusion of Dumitrescu–Jiang for the triangular band, and Fejes Tóth's question about the sign choice provide a starting point for the quadrilateral problem in Section 65. The construction of equal positive values for the three sides of a quadrilateral also yields the dimensions, positions, and applicable ranges. The mixed lower bound of a general quadrilateral retains the information of the side intercepts. Fáry–Rédei [R96](references.md#r96), Januszewski–Lassak [R106](references.md#r106), Soltan–Vásárhelyi [R67](references.md#r67), Dumitrescu–Jiang [R78](references.md#r78), Fejes Tóth [R77](references.md#r77).

<a name="s067-04"></a>

### Normalization of the permanent

The direct one-sided bound is compared with the squared-ratio conjecture in the [comparison table](Permanent-Comparisons.md). Keeping the normalization by the permanent of the uniform matrix is essential when changing between these formulations.

<a name="s067-05"></a>

### The spectral restriction

The all-order interval for the second singular value concerns its square. The proof of the interval is in the [spectral paper](Spectral-Proof-016.md).

<a name="s068"></a>

## 68. Two column types and a Poisson binomial maximum

<a name="s068-01"></a>

### Theorem 52

Let $A$ be a doubly stochastic matrix of order $n$ with at most two distinct columns. For every column-stochastic matrix $B$ of the same order we have

$$
\operatorname{per}(AB)\le\operatorname{per}(A).
$$

Equality holds for $B=I$. Hence the right-hand side is the exact maximum among all allowed column mixtures. In particular, $\operatorname{per}(AA^T)\le\operatorname{per}(A)$, and $\operatorname{per}(A)^2\ge d_n\operatorname{per}(AA^T)$, where $d_n=n!/n^n$. Equality in the latter inequality holds only at $A=J_n$, as can be seen from the van der Waerden permanent theorem and its equality conditions. If there are also at most two distinct rows, transposition gives the other Gram comparison and hence the original three-term inequality of Gyires. The statement allows strictly positive matrices and arbitrary multiplicities. The Gyires original problem and known special cases [R98](references.md#r98) and van der Waerden’s theorem [R109](references.md#r109) exist.

<a name="s068-02"></a>

### Lemma · A probability lemma

Given $0\le x_i\le1,\ \sum_i x_i=m$, where $1\le m<n$ is an integer. For Bernoulli trials with an independent success probability of $x_i$, let $p_j$ be the probability of exactly $j$ successes. Let $\theta=m/n$ and $b_j=\binom nj\theta^j(1-\theta)^{n-j}$ be defined. Then

$$
\frac{p_j}{b_j}\le\frac{p_m}{b_m}\qquad(0\le j\le n).
$$

Here, the comparison is made with respect to the density ratio of the same mean binomial distribution. The proof uses Hoeffding's method for extremizing over a fixed success probability sum. Hoeffding original manuscript [R110](references.md#r110)

Fix $j$, and minimize $p_m/b_m-p_j/b_j$ on the compact set. This objective is symmetric with respect to $x_i$ and affine. Fix the sum of a pair of probabilities and the remaining probabilities, and the objective is the affine function of their product. Select the endpoint coordinates among all minimal points that are at most one. If two distinct interior coordinates exist, their product strictly lies within the feasible product interval of that pair of coordinates. Thus, the objective can only be constant on this interval. Pushing one of them to 0 or 1 leads to a contradiction. Thus, only the $l$ ones, $z$ zeros, and $k=n-l-z$ identical interior points $t=(m-l)/k$ need to be verified. For such a vector, the number of successes is $l+\operatorname{Bin}(k,t)$.

Write $r=m-l,\ s=k-r=n-m-z$. On the right side of the central cell, the adjacent probability ratio is at most $p_{m+1}/p_m=r/(r+1)$ to $b_{m+1}/b_m=m/(m+1)$. On its left side, it is at most $p_{m-1}/p_m=s/(s+1)$ to $b_{m-1}/b_m=(n-m)/(n-m+1)$. Across the entire support section, the normalized ratio $p_j/b_j$ has an adjacent ratio of

$$
\frac{p_{j+1}/b_{j+1}}{p_j/b_j}=
 \frac{t(1-\theta)}{(1-t)\theta}
 \frac{n-z-j}{n-j}\frac{j+1}{j-l+1}.
$$

The right side remains constant with $j$. Therefore, the central cell simultaneously controls both the left and right supports, with no external support. If $k=0$ holds, the number of successful cases is always equal to $m$, which is directly established. This extremalization is applied to each $j$, thereby proving the lemma.

<a name="s068-03"></a>

### Application to the matrix

One version contains $m$ copies, and the other contains $n-m$ copies. In row $i$, the elements of both types are $a_i=x_i/m$ and $c_i=(1-x_i)/(n-m)$, $\sum x_i=m$. If these columns are randomly selected, and exactly $j$ columns of the first type are chosen, the permanent of the resulting matrix $A_j$ is

$$
\operatorname{per}(A_j)=\frac{j!(n-j)!}{m^j(n-m)^{n-j}}p_j=d_n\,\frac{p_j}{b_j}.
$$

The original matrix corresponds to $j=m$. Each column of $AB$ is a convex combination of columns of $A$, and the permanent expansion per column is a convex combination of the above values, thus establishing the theorem. If all columns are identical, then $A=J_n$ holds directly. For a matrix with two types of rows and two types of columns, the result can also be applied to $A^T$, using $\operatorname{per}(A^2)\le\sqrt{\operatorname{per}(AA^T)\operatorname{per}(A^TA)}$ ([Section 66](proof.md#s066)). Equality in any of the three original comparisons forces $J_n$.

<a name="s068-04"></a>

### Counterexample · An example for three types of columns

Take $4A=\left(\begin{smallmatrix}0&1&3\\2&1&1\\2&2&0\end{smallmatrix}\right)$. Its row sum and column sum are both 4, and $\operatorname{per}(4A)=20$. Selecting the first, first, and third columns of the original matrix in order, the permanent of the matrix after multiplying by 4 is 24. Therefore, when general nonnegative column-stochastic right factors are allowed, these two types of columns are the maximum number of types that can ensure this upper bound for all matrices in the theorem. This example concerns unrestricted column mixing.

<a name="s069"></a>

## 69. One exceptional column of a stochastic matrix

<a name="s069-01"></a>

### Theorem 53

In any order $n\ge2$, if the doubly stochastic matrix $A$ has all columns equal except for one column, then

$$
\max\{\operatorname{per}(AA^T),\operatorname{per}(A^TA)\}\le\operatorname{per}(A).
$$

The same conclusion applies to matrices where all rows are identical except for one row. Together with the comparison for $A^2$, these two bounds give the 1978 inequality of Gyires below.

$$
4\operatorname{per}(A)^2\ge d_n\{\operatorname{per}(AA^T)+\operatorname{per}(A^TA)+2\operatorname{per}(A^2)\},
$$

Equality in this last inequality holds exactly at $A=J_n$. The exceptional column can be any probability vector, so the family has $n-1$ free parameters and need not be symmetric.

<a name="s069-02"></a>

### Reduction of any two types of columns

Keep the general weight $m,n-m$ and row parameters $x_i$ from [Section 68](proof.md#s068). Let $\theta=m/n,\ v_i=(x_i-\theta)/\sqrt{\theta(1-\theta)}$ and $u_j=(\mathbf1_{j\le m}-\theta)/\sqrt{\theta(1-\theta)}$. Then $A=(\mathbf1\mathbf1^T+vu^T)/n$. The sum of the coordinates of the two vectors is zero, so $\eta=\sum v_i^2/n\in[0,1]$. Thus $A^TA=(\mathbf1\mathbf1^T+\eta uu^T)/n$. Let $e_j$ be the $j$ th elementary symmetric polynomial, $e_0=1$. By selecting the rows and columns with rank terms from the permanent and summing them up, we have

$$
\frac{\operatorname{per}(A^TA)}{d_n}=V(\eta):=\sum_{j=0}^n\frac{e_j(u)^2}{\binom nj}\eta^j.
$$

All coefficients are non-negative, $e_2(u)=-\sum u_i^2/2\ne0$. Therefore, $V$ is strictly convex in $[0,1]$.

According to [Section 68](proof.md#s068), $\operatorname{per}A=d_n p_m(x)/b_m$. Fix the sum of the two row parameters, $p_m(x)$ is affine with respect to their product, and $\eta$ is also affine with respect to the product and has a non-zero slope. Therefore, $p_m(x)-b_mV(\eta)$ is strictly concave with respect to the feasible product, and its minimum point cannot have two distinct interior point coordinates. Just take $l$ ones, $z$ zeros, and the remaining $k$ are $r/k$, where $r=m-l,\ s=k-r=n-m-z$. When $k>0$, denote $q=rs/k$. At this point, $\sum_i x_i(1-x_i)=q$, and $p_m(x)=\binom{k}{r}(r/k)^r(s/k)^s$.

For $A^T A$, the total probability of the row indexed by $m$ being in the first category column is $1-q/m$. The remaining $n-m$ rows are $q/(n-m)$. Therefore

$$
b_m V(\eta)=\Pr\{\operatorname{Bin}(m,q/m)=\operatorname{Bin}(n-m,q/(n-m))\},
$$

The two binomial variables on the right are independent. On the left is the central probability obtained by applying the permanent formula from [Section 68](proof.md#s068) to $A^TA$. Thus, the strong comparison on the other side of the two types of columns is strictly reduced to a finite number of binomial probability comparisons, and each fixed $n,m$ can be precisely determined using rational numbers.

<a name="s069-03"></a>

### A special column completes the comparison for all orders

Now $m=1$. If $x$ is a 0 or 1 vector, the central probabilities on both sides are both 1. The remaining minor candidates have $k\ge2$ non-zero parameters, each being $1/k$. Thus $q=(k-1)/k\in[1/2,1)$. Write $N=n-1$, $Y_N\sim\operatorname{Bin}(N,q/N)$. The equal probabilities at the boundary are

$$
D_N=(1-q)\Pr(Y_N=0)+q\Pr(Y_N=1).
$$

It strictly decreases with the integer $N\ge1$. In fact, let $N$ be a real number, and set $x=q/N$. The logarithmic derivative of the zero-point mass $(1-x)^N$ is $\log(1-x)+x/(1-x)>0$. And the logarithmic derivative of $F_N=\Pr(Y_N\le1)=(1-x)^{N-1}(1+q-x)$ is

$$
\log(1-x)+\frac{x}{1-x}-\frac{x^2}{(1-x)(1+q-x)}\le\log(1-x)+\frac{2x}{2-x}<0.
$$

The last formula is obtained from $-\log(1-x)-2x/(2-x)$ where the value at zero is zero, and from $(0,1)$ where the derivative is strictly positive. Thus, $\Pr(Y_N=1)=F_N-\Pr(Y_N=0)$ is also strictly decreasing. Writing $D_N$ as $(1-q)F_N+(2q-1)\Pr(Y_N=1)$ completes the proof.

Because $N\ge k-1$, only $N=k-1$ needs to be considered. At this point, $q/N=1/k$: by taking the complement of the first Bernoulli variable, $D_{k-1}=\Pr\{\operatorname{Bin}(k,1/k)=1\}=p_1(x)$ is obtained. This proves $\operatorname{per}(A^TA)\le\operatorname{per}A$. The comparison holds only when the special column is a uniform vector or a unit vector in some coordinate. Strict concavity requires all interior coordinates to be equal, and in $2\le k<n$, the above $N$ comparison is strict. By combining the other side estimate in [Section 68](proof.md#s068), the Cauchy–Schwarz inequality, and the equality conditions in van der Waerden, the original equation and all the claimed versions of the original equation are equal.

<a name="s070"></a>

## 70. Boundary reduction for the Gram inequality

<a name="s070-01"></a>

### Theorem 54

Let $\Omega_n$ be the set of $n$-order doubly stochastic matrices, $\partial\Omega_n$ denotes the relative boundary, each term in $J_n$ is $1/n$, $d_n=n!/n^n$. For $n\ge2$, set $R(A)=\operatorname{per}(A)^2/\operatorname{per}(AA^\top)$. At each global minimum point in $\Omega_n$, two rows with the same positive support must be equal. In particular, $\min_{\Omega_n}R=\min\{d_n,\min_{\partial\Omega_n}R\}$. If only the minimum value is sought on a doubly stochastic matrix with rank at most two, it is also required that two columns with the same positive support be equal. After each row and column is rearranged, there are at most three rows and three columns of minimal points. Therefore, only at most $3\times3$ constant blocks and their multiplicities need to be studied.

<a name="s070-02"></a>

### Row variation

For the row vector $a_1,\ldots,a_n$, denote it as $w_A=(n!)^{-1/2}\sum_{\sigma\in S_n}a_{\sigma(1)}\otimes\cdots\otimes a_{\sigma(n)}$. Expanding the inner product according to the ordering yields $\|w_A\|^2=\operatorname{per}(AA^\top)$ and $\langle w_A,w_I\rangle=\operatorname{per}A$. The permanent of a doubly stochastic matrix is positive. For example, the positive permutation term can be observed from the Hall condition on the support. Take two rows $c+v,c-v$ with the same support but not equal, and rewrite them as $c+tv,c-tv$. The average point $t=0$ is randomly paired with a certain $T>1$, and at least one item in $T$ first becomes zero. This operation also maintains the given rank upper bound.

Through the correspondence between symmetric tensors and homogeneous polynomials, the variable factors are $(c\cdot X)^2-t^2(v\cdot X)^2$, while the remaining row factors remain constant. Therefore, $w_{A(t)}$ and $\operatorname{per}A(t)$ are both affine with respect to $t^2$. The tensors at both ends of the interval are different, since the product of non-zero factors in a real polynomial ring remains non-zero. At $X=\mathbf1$, the polynomials at both ends have the same positive value, so the two vectors cannot also be in a non-negative ratio. The triangle inequality of the Euclidean norm is strict at each true convex combination at both endpoints. Take $\gamma=\min\{R(A(0)),R(A(T))\}>0$. The function $\operatorname{per}A(t)-\sqrt\gamma\,\|w_{A(t)}\|$ is non-negative at both endpoints, and strictly positive at interior points, hence $R(A(1))>\gamma$. All rows of a positive matrix have the same support. The doubly stochastic matrix with all rows equal is only $J_n$. Completeness ensures that the minimum value is attained. Thus, to prove $\operatorname{per}(A)^2\ge d_n\operatorname{per}(AA^\top)$, it suffices to verify the case where at least one term is zero. If the situation where this boundary is reached on the boundary is also classified, the internal equalities can only occur in $J_n$.

<a name="s070-03"></a>

### Second-order column variation

Excluding $J_n$, a doubly stochastic matrix with rank at most two can be written as $A=(\mathbf1\mathbf1^\top+uv^\top)/n$, where $\sum u_i=\sum v_i=0$ and $u,v\ne0$ also appear. This is because $A$ is partitioned on its orthogonal complement in the constant direction, and the latter block has rank one. Let $s=\sum v_i^2/n$ be defined. By directly selecting the rank one term of the matrix using [permanent], we obtain $\operatorname{per}(AA^\top)/d_n=\sum_{j=0}^n e_j(u)^2s^j/\binom nj$, where $e_j$ is an elementary symmetric polynomial. The square root of this expression is the Euclidean norm of the vector $(1,\alpha_2s,\alpha_3s^{3/2},\ldots,\alpha_ns^{n/2})$, and $\alpha_j=|e_j(u)|/\sqrt{\binom nj}$ and $\alpha_2>0$ are also involved, since $e_2(u)=-\sum u_i^2/2$. All coordinates are non-negative and convex. The vectors corresponding to two different $s$ values are not collinear due to the first two coordinates. Therefore, this norm is strictly convex in $s\ge0$. For two non-equal columns supported by the same support, perform the same variation. In this case, $s$ is strictly increasing and affine with respect to $t^2$, while $\operatorname{per}A$ remains affine. The endpoint argument just mentioned also provides an end point of strict decrease.

The rows of a rank-two doubly stochastic matrix lie on a segment in the probability simplex. Every coordinate is positive in the relative interior. Otherwise a nonnegative affine coordinate would vanish identically on the segment, contradicting the unit column sum. All rows in the relative interior therefore coincide, and the endpoints contribute at most two additional row types. The same reasoning applies to columns. This gives an exact reduction in every order. It remains to compare the three-by-three block extrema for different multiplicities.

<a name="s076"></a>

## 76. An equality probability for two binomial variables

<a name="s076-01"></a>

### Theorem 59

Given a positive integer $r,s$, set $q=rs/(r+s)$. If the integer $M\ge r,\ N\ge s$ exists, and $U\sim\operatorname{Bin}(M,q/M)$ and $V\sim\operatorname{Bin}(N,q/N)$ are independent, then

$$
D(M,N;q):=\Pr(U=V)\ \le\ B(r,s):=\binom{r+s}{r}\frac{r^r s^s}{(r+s)^{r+s}}.
$$

Equality holds exactly at $M=r,\ N=s$. This extremal comparison unifies the binomial probability comparisons of [Section 69](proof.md#s069). Increasing $M$ alone may raise the probability, as in $D(2,5;1/2)>D(1,5;1/2)$.

<a name="s076-02"></a>

### There is a weight that retains its original value

Write $t=r/(r+s)$, independently take $I\sim\operatorname{Bin}(M,r/M)$ and $J\sim\operatorname{Bin}(N,s/N)$. Each trial in the first group is independently marked as active with a probability of $r/M$. Otherwise, it is considered a success. The probability of activity for the second group is $s/N$. Otherwise, it is considered a failure. All active trials then independently succeed with a probability of $t$. The number of failures in the first group and the number of successes in the second group exactly follow the two distributions in the theorem. The probability that the condition is satisfied is $I,J$ equal to the event $f(I,J)=\binom{I+J}{I}t^I(1-t)^J$. At $J=s$, $f(i+1,s)/f(i,s)=t(i+s+1)/(i+1)$, its value is at least 1 if and only if $i+1\le r$. Therefore, $f(r,s)$ is the maximum value. At $M>r$, $I$ has a positive probability, which is taken as $M>r$. Thus, the comparison after taking expectations is more rigorous. $I=r$ is the same. When both remain unchanged, there is $D=B$.

<a name="s076-03"></a>

### Areas with large variance

$r\le s,\ M\ge r+1,\ N\ge s+1$ can be used below. Let $H(v)=e^{-v}I_0(v)$, $I_0(v)=\sum_{k\ge0}(v/2)^{2k}/(k!)^2$. Through the characteristic function estimation in [Section 73](proof.md#s073), invert $U-V$ to obtain

$$
D\le H(v)=\frac1\pi\int_0^\pi e^{-v(1-\cos u)}\,du,\qquad
v=2q-q^2(1/M+1/N).
$$

The function $H$ is strictly decreasing. Let $q_*=MN/(M+N)$. After replacing $M,N$ with the minimum allowable value, $q_*-q-1/2$ equals $(r-s)^2/[2(r+s)(r+s+2)]$, thus $v\ge q+q/(2q+1)$.

Regarding $v\ge20$

$$
H(v)\sqrt{2\pi v}\le1+\frac1{8v}+\frac1{2v^2}.
$$

To prove this formula, replace the integration by $(2/\pi)\int_0^{\pi/2}e^{-2v\sin^2 u}\,du$. In the first half, substitute $x=\sin u$. The binomial series yields $(1-x^2)^{-1/2}\le1+x^2/2+2x^4$ due to $x^2\le1/2$. Extend these three terms to $x\in[0,\infty)$ to compute the Gaussian moment, and after normalization, we obtain $1+1/(8v)+3/(8v^2)$. The second half contributes at most $\sqrt{2\pi v}\,e^{-v}/2\le1/(8v^2)$. The final step is obtained via $e^v\ge v^5/120$ and $480\sqrt{2\pi}\le20^{5/2}$.

The Stirling–Robbins bound is given by $B(r,s)\sqrt{2\pi q}\ge e^{-1/(12q)}$. If $q\ge20$, then

$$
\frac12\log(v/q)\ \ge\ \frac{v-q}{2v}\ \ge\ \frac1{4(q+1)}
\ >\ \frac1{12q}+\frac1{8q}+\frac1{2q^2}.
$$

The last step is equivalent to $q^2-17q-12>0$. Combining with the above, we obtain $H(v)<B(r,s)$, which covers the unbounded large parameter region. Robbins' original paper [R123](references.md#r123)

<a name="s076-04"></a>

### $r=1$ An infinite-parameter band

At this point, $q=s/(s+1)<1$. If $2\le M\le s$, write $a_j=\Pr(U=j)$. $a_0\le a_1$ does not increase from $a_1$ onward, which is directly derived from the adjacent ratio of binomials and $q\ge M/(M+1)$. For $V_N\sim\operatorname{Bin}(N,q/N)$, write $F_N(j)=\Pr(V_N\le j)$. $F_N(0)$ increases with $N$, while $F_N(1)$ strictly decreases with $N$; [Section 69](proof.md#s069) provides a step-by-step differential proof. For $j\ge1$ the mass ratio $\Pr(V_{N+1}=j)/\Pr(V_N=j)$ of successive orders is nondecreasing in $j$ because the factor in its next step is $(N+1-j)(N-q)/[(N-j)(N+1-q)]\ge1$. Thus from lattice site 1 onward the mass difference changes sign at most once, from negative to positive. By $F_{N+1}(1)-F_N(1)\le0$ and the vanishing limiting cumulative difference, for each $j\ge1$ we have $F_{N+1}(j)\le F_N(j)$. Termwise comparison in the summation-by-parts identity $D=\sum_{j\ge0}(a_j-a_{j+1})F_N(j)$ now gives $D(M,N;q)\le D(M,s;q)<B(1,s)$. If $r=s=1$ and $M=2$, then $16D=9\Pr(V=0)+6\Pr(V=1)+\Pr(V=2)\le6+3e^{-1/2}<8$, and $N=2$ is the same for all cases.

<a name="s076-05"></a>

### Exhaustive certificates for small parameters

It remains to consider $q<20$. Here $1\le r\le39$. When $r>1$, denote it as $M_0=r+1,N_0=s+1$. When $r=1$, the above option allows $M_0=N_0=\max(3,s+1)$. For a fixed $r$, $v(r,s,M_0,N_0)$ is non-decreasing with respect to $s$, because on this piecewise smooth curve, $q$ increases, $M_0,N_0$ is non-decreasing, and $q<M_0N_0/(M_0+N_0)$ makes the derivative of $v$ with respect to $q$ positive. The same holds for $M=r+1,N=s+1$. On the other hand, $B(r,s+1)/B(r,s)=(1+1/s)^s/(1+1/(r+s))^{r+s}<1$ has a limiting mass of $\pi_r(r)=e^{-r}r^r/r!$. In $s=1024$, Appendix L provides the $r$ authentication $H(v(r,1024,r+1,1025))<\pi_r(r)$ that still retains $q<20$. Thus, it covers all subsequent $s$.

For $r\le s\le1023$, if the left endpoint of an integer interval $[a,b]$ already contains $q\ge20$ or $H(v(r,a,M_0(a),N_0(a)))<B(r,b)$, then the entire interval is proven. The remaining intervals are divided into single points. On the remaining single points, first verify the $H$ bounds of $M=M_0+4,N=N_0$ and $M=M_0,N=N_0+4$, thereby eliminating two infinite bands. If the $H$ bound is insufficient within the small box, compare directly.

$$
D=\frac{\sum_{j=0}^{\min(M,N)}\binom Mj\binom Nj A^{2j}(M T-A)^{M-j}(N T-A)^{N-j}}{(M T)^M(N T)^N},\qquad A=rs,\ T=r+s.
$$

Appendix L rounds $I_0(v)$ up and $e^v$ down using integer arithmetic. For $v<40$ the successive-term ratio in the numerator series after term 96 is less than $1/16$. In the $e^r$ series used for the Poisson lower bound the corresponding ratio after term 160 is less than $1/8$. Cross-multiplication gives strict inequalities on every remaining branch.

<a name="s077"></a>

## 77. The Gyires inequality for two row or column types

<a name="s077-01"></a>

### Theorem 60

Let $A$ be doubly stochastic of order $n\ge2$, with at most two distinct columns or at most two distinct rows. Then

$$
\max\{\operatorname{per}(AA^\top),\ \operatorname{per}(A^\top A),\ \operatorname{per}(A^2)\}\le\operatorname{per}A.
$$

Consequently the original inequality of Gyires holds in this family,

$$
4(\operatorname{per}A)^2\ge\frac{n!}{n^n}\{\operatorname{per}(AA^\top)+\operatorname{per}(A^\top A)+2\operatorname{per}(A^2)\}
$$

Equality in the three-term inequality holds exactly at the uniform matrix $J_n$. The two multiplicities may be arbitrary. The theorem includes strictly positive matrices as well as matrices with zero entries. For either individual Gram comparison the equality cases, up to independent row and column permutations, are $J_n$ and $J_M\oplus J_N$, where $M,N$ are the two multiplicities. Gyires' original problem and the known structure family [R98](references.md#r98)

<a name="s077-02"></a>

### The second Gram comparison

Order the two column classes in blocks of sizes $M,N$ with $M+N=n$. The entries in row $i$ are $x_i/M$ on the first block and $(1-x_i)/N$ on the second. Thus $0\le x_i\le1$ and $\sum x_i=M$. Set $b=B(M,N)$. Write $P_M$ for the probability that independent Bernoulli variables with parameters $x_i$ sum to $M$. According to [Section 68](proof.md#s068), $\operatorname{per}A=d_nP_M/b$, $d_n=n!/n^n$. [Section 69](proof.md#s069) proves $\operatorname{per}(A^\top A)=d_n V(\eta)$, where $V$ is a strictly convex polynomial, and $\eta=1-\sum x_i(1-x_i)/(n\theta(1-\theta))$, $\theta=M/n$. Fixing the sum of a pair of coordinates, the difference $P_M-bV(\eta)$ is strictly concave with respect to the product of these two coordinates. Therefore, all interior coordinates of the minimum point are identical. On a vector consisting of $l$ 1s, $z$ 0s, and $r+s$ equal interior points, let $r=M-l,\ s=N-z$. We then have $P_M=B(r,s)$ and $bV(\eta)=D(M,N;rs/(r+s))$. Its probabilistic meaning is that after re-weighing the two groups according to $A^\top$, the number of failures in the first group equals the number of successes in the second group. When there are interior points, $r,s$ are positive integers and Theorem 59 gives the claimed comparison. Otherwise both masses are 1. Hence $\operatorname{per}(A^\top A)\le\operatorname{per}A$. In the presence of interior points equality in Theorem 59 requires $M=r,N=s$ and hence all $x_i=\theta$. Without interior points one can reorder the matrix as $J_M\oplus J_N$.

<a name="s077-03"></a>

### All equal signs on the first side

Let $P_j$ be the mass of the above Bernoulli and function, and $b_j$ be the mass of $\operatorname{Bin}(n,\theta)$. By independently selecting the type for each column of $AA^\top$, the expansion in [Section 68](proof.md#s068) gives $\operatorname{per}(AA^\top)/d_n=\sum_j P_j(P_j/b_j)\le P_M/b_M$. The equilibrium condition must ensure that $P_j/b_j$ remains constant on the support. If all supports are positive, this constant can only be 1. Comparing the variances or generating polynomials yields all $x_i=\theta$. If there are $l$ ones, $z$ zeros, $k=n-l-z$ interior points, and $l+z>0$, the integer mean excludes $k=1$. For $k\ge2$, the Newton inequality makes the mass of the free part divided by $\binom kj$ a logarithmically concave sequence. This can also be expressed directly as the $j$ th elementary symmetric polynomial of positive winning probabilities multiplied by a fixed factor. The additional factor $\binom kj/\binom n{l+j}$ is strictly logarithmically concave on the support, due to its adjacent ratio

$$
\frac{k-j}{n-l-j}\frac{l+j+1}{j+1}
$$

Neither factor increases, and at least one strictly decreases. The remaining factors in the binomial denominator form a geometric sequence with $j$. Therefore, $P_{l+j}/b_{l+j}$ cannot remain constant when there are at least three support points. $k=0$ is taken directly as equal.

The permanent Cauchy–Schwarz inequality gives $\operatorname{per}(A^2)\le\sqrt{\operatorname{per}(AA^\top)\operatorname{per}(A^\top A)}$. Using the equality conditions of $\operatorname{per}A\ge d_n$ and van der Waerden’s theorem, the Gyires formula and the full formula also hold equally. The same proof applies to both row cases for $A^\top$. The three types of column counterexamples in [Section 68](proof.md#s068) are extended to arbitrary column random right factors. The general rank-two case here still includes three types of matrices with different columns and three types with different rows. [Section 70](proof.md#s070) presents their extreme reduction.

<a name="s077-04"></a>

### The two endpoints can be different

If $A,B$ satisfies the rows or columns conditions of this theorem, and $C$ is an arbitrary same-order doubly stochastic matrix, then $\operatorname{per}(A^\top C B)\le\sqrt{\operatorname{per}A\,\operatorname{per}B}$. In fact, the symmetric tensor identity in [Section 70](proof.md#s070) expresses the left-hand side as a pair of column-wise symmetric tensor inner products, with $C^{\otimes n}$ playing a role in the middle. The double randomness and row-by-row Jensen inequality are given by $\|C\|_{2\to2}\le1$. The tensor norms at both ends are $\sqrt{\operatorname{per}(A^\top A)}$ and $\sqrt{\operatorname{per}(B^\top B)}$, respectively. Thus, it follows directly that the column grouping in $A,B$ may vary.

<a name="s081"></a>

## 81. Source notes for the extremal distributions

<a name="s081-01"></a>

### Gyires permanent problem

The Lavi Minc problem table retains the original form from 1978. The research record demonstrates a dense asymptotic region near uniform matrices and under the control of entry and operator norms. The version by Wang's team provides exact certificates for the convex combination of up to six permutation matrices of order five, as well as estimates for the neighborhoods of uniform matrices of various orders. The author states that Gemini participated in the derivation and drafting of the certificate, while OpenAI Codex performed the independent computation. A four-dimensional preprint provides a proof of the four-dimensional domain and Lean engineering. The toolbar lists Gemini and ChatGPT. Another four-dimensional document by Ozols explicitly indicates that its certificate passes the `native_decide` check of Lean, relying on the reliability of the compiler. [Section 77](proof.md#s077) concerns matrices with at most two distinct rows or at most two distinct columns. In every order this family includes matrices far from the uniform matrix. [Section 77](proof.md#s077) alone leaves general rank two and arbitrary higher orders open. No priority claim is made for equivalent formulations. Minc problem list [R98](references.md#r98), research record [R126](references.md#r126), manuscript and certificate [R99](references.md#r99), fourth-order manuscript [R102](references.md#r102), Ozols' independent fourth-order archive [R101](references.md#r101).

<a name="s081-02"></a>

### Poisson binomial extreme values

[Dümbgen and Wellner](references.md#r117) give density-ratio bounds, including the small-mean estimate. The [Evidence Press manuscript](references.md#r116) gives the global first-power bound and asks how the optimal ratio depends on the relative variance deficit. The sharp point-mass constant $\eta$ is due to [Baillon, Cominetti and Vaisman](references.md#r113). See also [the question](references.md#r112), [Kanter-type estimates](references.md#r127) and [Charlier expansions](references.md#r124). The fixed-deficit analysis treats small and large deficits and supplies an approximation method in the intermediate interval. The [analytic Poisson comparison](https://github.com/yangyangguang1991-tech/inequality-problems-01/blob/v1.0.0/entries/PC-IP-01-017/Analytic-Proof-017.md) identifies the global value $\sup_{0<\delta<1}\sqrt{1-\delta}\,C(\delta)$. Numerical examples at fixed deficit do not determine where $e^\delta$ remains the exact envelope.

<a name="s081-03"></a>

### Recent evidence on similar probability problems

Zaytsev and Bellec's paper on flag algebras for four independent identically distributed non-negative variables presents the supremum on $\Pr(X_1+X_2+X_3<2X_4)$ and Lean formalization. Wu and Peng’s paper studies the endpoint losses of $\Pr(X+Y<cZ)$ and $c\uparrow2$ for three independent and identically distributed variables. The authors indicate that Codex participated in the proof and Lean was used for writing, and manual verification covered the problem statement and the main theorem statement. They provide a direct comparison using discrete near-extreme configuration to obtain the first-order endpoint constant. The separate distribution problem in [Study 017, Section 79](https://github.com/yangyangguang1991-tech/inequality-problems-01/blob/v1.0.0/entries/PC-IP-01-017/proof.md#s079) fixes the mean and variance of a count. The permanent bounds here do not require that extremal result. The near-extreme configuration can be described by two Poisson components: rare successes and rare failures. Four-variable manuscript [R128](references.md#r128), three-variable manuscript, and contribution description [R129](references.md#r129).

<a name="s081-04"></a>

### Computational inputs

In the permanent argument the row bounds come from the analytic reduction, while each finite interval comparison uses rational endpoints. The [reproduction instructions](REPRODUCE.md) distinguish the input inequalities from the calculations.

<a name="s081-05"></a>

### Gram and one-sided bounds

For the origin of the conjecture and the distinction between the Gram and one-sided comparisons see [the permanent comparisons](Permanent-Comparisons.md).

<a name="s086"></a>

## 86. Rank-two permanents with reflected rows and columns

<a name="s086-01"></a>

### Theorem 68

Let $A$ be a $n$-order doubly stochastic matrix, $\operatorname{rank}A\le2$. Suppose the set of rows obtained by reflecting each row with respect to the uniform row vector $(1/n,\ldots,1/n)$ remains the same as the original, and the columns also have the same property.

$$
\max\{\operatorname{per}(AA^\top),\operatorname{per}(A^\top A),\operatorname{per}(A^2)\}\le\operatorname{per} A.
$$

The equality in the Gram comparison on each side is precisely $J_n$, and $J_{n/2}\oplus J_{n/2}$ occurs for even-order matrices due to independent matrix permutation. Thus, Gyires’ original inequality holds for this family of matrices of any order, and the equality in the original statement is exactly $J_n$. The number of vector types on each side can increase with $n$. For example, for even-order matrices, by choosing two distinct positive amplitudes with opposite signs, and ensuring that the product of the maximum amplitudes is less than 1, we can obtain examples where all elements are positive, and all rows and all columns are distinct. Gyires original problem table [R98](references.md#r98)

<a name="s086-02"></a>

### Converted into two unit cubes

Excluding $J_n$, write $nA=\mathbf1\mathbf1^\top+uv^\top$ according to [Section 70](proof.md#s070), where the coordinates of $u,v$ are both zero. The reflection condition makes each set of coordinates form a pair of $\pm a_i$ or $\pm b_i$. The odd-order ones have an additional zero. Fill in with zero pairs to obtain a $\lfloor n/2\rfloor$ pair. The non-negativity of the matrix is equivalent to $\max a_i\max b_i\le1$, and $X_i=a_i^2,Y_j=b_j^2$ can be reindexed as $u,v$ so that all elements lie within $[0,1]$. Set $d_n=n!/n^n$, $P=\operatorname{per}A/d_n$, $G=\operatorname{per}(AA^\top)/d_n$. The expansion of elementary symmetric polynomials gives

$$
P=\sum_j\frac{e_j(X)e_j(Y)}{\binom n{2j}},\qquad
G=\sum_j\frac{e_j(X)^2(2\sum_iY_i/n)^{2j}}{\binom n{2j}}.
$$

This is because $\prod_i(1+u_i z)=\prod_i(1-X_i z^2)$. $P$ is affine in each individual coordinate, and $G$ is convex in each individual coordinate. Thus, the minimum value of $P-G$ can be attained at the vertices of the cube. If both sides contain non-zero coordinates, the term in $j=1$ also indicates strict concavity of each coordinate, so any equality involving true interior coordinates can be excluded after verifying the vertices.

<a name="s086-03"></a>

### Vertex comparison

Let $X$ contain $k$ ones, and $Y$ contain $l$ ones. $k l=0$ gives $A=J_n$. When $1\le k\le l$ occurs, $\binom lj\ge\binom kj$ and $2l/n\le1$ allow the comparison of $P$ and $G$ item by item. The equality of the 1st term ($j=1$) requires $k=l=n/2$. If $k>l\ge1$, first retain these two numbers on the order $2k$. The resulting matrix has exactly two rows. [Section 77](proof.md#s077) and its equalities provide a rigorous $P_{2k}>G_{2k}$. Write the $j\ge1$ term of their difference.

$$
a_j=\frac{\binom kj}{\binom{2k}{2j}}
 \left\{\binom lj-\binom kj(l/k)^{2j}\right\}.
$$

The sign of the sequence $a_j$ changes at most once from positive to negative. For $j\le l$, $(\binom lj/\binom kj)^{1/j}$ is the geometric mean of the first $j$ non-decreasing positive numbers $(l-i)/(k-i)$, and remains non-decreasing as $j$. After $l$, the brackets become negative. At order $n\ge2k$, $2l/n\le l/k$, so the actual difference is at least $\sum_{j=1}^k a_j\binom{2k}{2j}/\binom n{2j}$. The weight before $a_j$ is positive and remains constant with $j$, and the single change in value along with the weighted sum proposed by $\sum a_j>0$ is also strictly positive.

Transpose to the other side for the Gram comparison. Finally, use $\operatorname{per}(A^2)\le\sqrt{\operatorname{per}(AA^\top)\operatorname{per}(A^\top A)}$ and van der Waerden's theorem. The above $k=l=n/2$ applies to two equal-sized uniform blocks. Simply substitute them directly.

<a name="s087"></a>

## 87. A one-sided Gram bound under row symmetry

<a name="s087-01"></a>

### Theorem 69

Still assume double random $A$ rank at most two. Only the row multiset must satisfy the reflection condition in [Section 86](proof.md#s086), and the column vectors are arbitrary. For $P=\operatorname{per}A/d_n$ and $G=\operatorname{per}(AA^\top)/d_n$, there is

$$
G-1\le(2-2/n)(P-1),\qquad P^2-G\ge(P-1)^2+\frac2n(P-1).
$$

Therefore, the Gyires strong Gram comparison on this side is equal only at $J_n$. For matrices with column reflection symmetry, the transpose yields the corresponding results in $\operatorname{per}(A^\top A)$.

<a name="s087-02"></a>

### Dimension reduction using real-rooted polynomials

Write the paired row parameters as $\pm a_i$. Let $0\le a_i\le1$, $-1\le v_i\le1$, and $\sum v_i=0$ be defined. Such renumbering originates from $A\ge0$. When $v$ is fixed, $P$ is affine with respect to each $a_i^2$, and $G$ is convex with respect to each $a_i^2$. The reason is the same as in [Section 86](proof.md#s086). $e_{2j}(v)$ can retain its original notation. Therefore, only the row parameters with $k$ units of amplitude pairs and zero others need to be checked. This is obvious for $k=0$. Set $m=2k$ and $s=\sum_i v_i^2/n$. Take the $n-m$ th derivative of $\prod_{i=1}^n(z-v_i)$ and make it monic, and denote its $m$ roots as $w_i$. Rolle's theorem and continuous approximation of repeated roots give $w_i\in[-1,1]$. Comparing the coefficients yields

$$
\frac{e_j(w)}{\binom mj}=\frac{e_j(v)}{\binom nj},\qquad
\sum_i w_i=0,\qquad s'=\frac1m\sum_i w_i^2=\frac{m-1}{n-1}s.
$$

In dimension $m$ take $k$ pairs of opposite unit row parameters and column parameters $w$ to form the matrix $A'$. Its normalized permanent satisfies $P'=P$. Write $G'$ for the normalized permanent of its row Gram matrix. [Section 77](proof.md#s077) yields $G'\le P$.

$G$ and $G'$’s $j$ term are respectively $\binom kj^2s^{2j}/\binom n{2j}$ and $\binom kj^2(s')^{2j}/\binom m{2j}$. If $j\ge2$, then

$$
\frac{\binom m{2j}}{\binom n{2j}}\le\left(\frac{m-1}{n-1}\right)^{2j}.
$$

When $n>m$, $\log((m-x)/(n-x))$ is decreasing and concave on $[0,m)$. For $x=0,\ldots,2j-1$, the Jensen inequality can be used, and it follows that the average is at least 1. At $n=m$, both sides are equal. Therefore, only $j=1$ can increase, and its exact increment is

$$
\Delta=\frac{k(1-2k/n)}{(n-1)^2}s^2
=\frac{k(1-2k/n)}{(2k-1)^2}(s')^2.
$$

<a name="s087-03"></a>

### The first term is compensated by the variance difference

Let $p_j$ be the point mass of the Bernoulli sum of parameter $(1+w_i)/2$, and $b_j$ be the mass of $\operatorname{Bin}(2k,1/2)$. [Section 68](proof.md#s068) defines $P=p_k/b_k=\max_j p_j/b_j$, hence $P-1\ge\sum_j(p_j-b_j)^2/b_j$. The mean of the two laws is $k$, and the variance difference is $k s'/2$. For the centralized $(j-k)^2$, under $b$ using Cauchy–Schwarz, and $\operatorname{Var}_b((j-k)^2)=k(2k-1)/4$, we obtain

$$
P-1\ge\frac{k}{2k-1}(s')^2.
$$

Here, the fourth-order moment can be directly expanded from $2k$ independent and symmetric $\pm1/2$ variables. Thus, $\Delta\le (1-2k/n)(P-1)/(2k-1)\le(1-2/n)(P-1)$. Combining with $G\le G'+\Delta$ proves the first equation. The second equation is obtained through algebraic expansion and $P\ge1$.

<a name="s088"></a>

## 88. A scalar criterion at rank two and tests through order twenty

> Dev D. Goyal proved the stronger one-sided Gram comparison through order fifteen in rank two and in several families at all orders. See [the rank-two project](references.md#r271) for the all-order squared-ratio result and the attribution. The finite checks here extend through order twenty.

<a name="s088-01"></a>

### Theorem 70

For each fixed order $n$, the inequality $\operatorname{per}(AA^\top)\le\operatorname{per} A$ for doubly stochastic matrices of rank at most two reduces to the sign of $O(n^4)$ univariate integer polynomials. Each has degree at most $4n$ and is tested on a single interval. For $2\le n\le20$ the integer certificate in Appendix M proves this comparison and its transpose throughout this rank class. Equality in the one-sided comparison occurs precisely at $J_n$ and at direct sums of two uniform blocks up to independent row and column permutations. In the Gyires ratio inequality only $J_n$ gives equality. The one-sided comparison above order twenty remains open here for general rank two.

<a name="s088-02"></a>

### The support of a minimal matrix

Minimize $\operatorname{per}A-\operatorname{per}(AA^\top)$ on the compact set of doubly stochastic matrices of rank at most two. For distinct rows of equal support apply [Section 70](proof.md#s070) to replace them by $c\pm tu$. The original $t=1$ lies in the interior of the feasible interval in $t^2$. Row combinations cannot increase rank. The symmetrized row tensor is nonconstant affine in $t^2$, so its squared norm is strictly convex. The permanent is affine. Strict concavity of the difference excludes an interior minimum. For two distinct columns with equal support, write $nA=\mathbf1\mathbf1^\top+uv^\top$ and vary the two column parameters about their mean. Then $s=\sum v_j^2/n$ is nonconstant affine in $t^2$ and $\operatorname{per}(AA^\top)/d_n=\sum e_j(u)^2s^j/\binom nj$ is strictly convex in $s$ since $e_2(u)\ne0$. The same exclusion follows. Outside $J_n$ all rows lie on a line segment in the simplex. Interior rows have full support since column sums are positive. The same holds for columns, giving at most three types per side. With at most two on either side use [Section 77](proof.md#s077), including its equality cases.

<a name="s088-03"></a>

### Exactly three types on each side

Both row endpoints of this minimal matrix contain zero. Otherwise one endpoint has the same support as the interior point row. Let $\min u=-a,\ \max u=b$, which forces $\min v=-1/b,\ \max v=1/a$. Rescaling each parameter list affinely to $[0,1]$ gives $x_i,y_j$, and the average of the two sets is $\theta=a/(a+b)$. Let $\mu=n\theta$, then

$$
A_{ij}=\frac{x_i y_j}{\mu}+\frac{(1-x_i)(1-y_j)}{n-\mu}.
$$

Write the multiplicities of one and zero in the row parameters as $l,z$. The remaining $k=n-l-z$ are all equal to $(\mu-l)/k$. The corresponding column multiplicities are $h,w,b'=n-h-w$, and the interior values are $(\mu-h)/b'$. These six frequencies are all strictly positive, while $\max(l,h)=L<\mu<U=n-\max(z,w)$. Conversely, each parameter in the interval yields a feasible matrix. The endpoints are handled by continuity or the two-type result. Thus, each set of four integers leaves only one real parameter.

Let $t>0,\ e=1+t,\ M=L+Ut,\ \mu=M/e$. Give the vector $X$ the three values $ke,0,M-le$ in sequence, and the vector $Y$ to take three values of $b'e,0,M-he$ in sequence. Repeat this process for the three types mentioned above. The resulting matrix is $N$ divided by $D$, with integer polynomials in the numerator. Explicitly,

$$
N_{ij}=nX_iY_j+M(kb'e-kY_j-b'X_i),\qquad D=kb'M(ne-M)>0.
$$

Therefore, the comparison over this interval is equivalent to

$$
D^n\operatorname{per}N-\operatorname{per}(NN^\top)\ge0.
$$

Here $N$ is the matrix of order $n$ with all multiplicities expanded. Every entry and the denominator $D$ have degree at most two, giving degree at most $4n$ in the comparison. Real-root isolation decides the sign. For the minimum of the squared ratio, the same support reduction applies by Section 70. Compare the two-type baseline one with endpoint limits and the values of $\operatorname{per}(N)^2/[d_n\operatorname{per}(NN^\top)]$ at positive roots of the numerator of its derivative. A constant branch needs one evaluation.

<a name="s088-04"></a>

### The finite certificate

Simultaneously interchanging zero and one on both sides preserves the matrix. Take only $l<z$ or $l=z,\ h\le w$. There are 41,553 parameter tuples over $3\le n\le20$. For each tuple evaluate at $t=0,\ldots,4n$, recover the power coefficients by exact Newton interpolation and check a further value at $4n+1$. All coefficients of all 41,553 polynomials are nonnegative. Each polynomial has at least one positive coefficient, hence is strictly positive for $t>0$. Keep the exponents for the first two column classes. The row count determines the third. Multiplication by the product of the three column multiplicity factorials restores labeled columns. This is the ordinary row generating function for the permanent. Appendix M gives the counts and code. The three-type case is strict, leaving equality to Section 77. Apply the transposed comparison and the permanent Cauchy–Schwarz inequality to obtain the Gyires comparison.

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

<a name="s073"></a>

## 73. A square-root bound and its large-mean constant

<a name="s073-01"></a>

### Theorem 57

Let $X=N+\sum_i B_i$, where all summands are independent, $N\sim\operatorname{Poi}(a)$, and the finite or countable family of Bernoulli variables has success probabilities $p_i\in[0,1]$. Put $0<\lambda=a+\sum_i p_i<\infty$ and assume $v=a+\sum_i p_i(1-p_i)>0$. With $\pi_\lambda(j)=e^{-\lambda}\lambda^j/j!$ and $\rho=\sup_{j\ge0}\Pr(X=j)/\pi_\lambda(j)$, one has

$$
\rho\le\frac{e}{\sqrt2}\sqrt{\frac{\lambda}{v}}.
$$

This answers the absolute-constant question in the [Evidence Press problem](references.md#r112) for the stated class. Summing the pointwise estimate gives the same bound for the probability ratio of any nonempty event.

<a name="s073-02"></a>

### A point-mass bound

For a finite Bernoulli sum $S$, the identity $|1-p+pe^{it}|^2=1-2p(1-p)(1-\cos t)$ bounds its characteristic function by $|\phi(t)|\le e^{-v(1-\cos t)}$. Fourier inversion, $e^{-z}\le(1+z)^{-1}$ for $z\ge0$, and the substitution $u=\tan(t/2)$ give

$$
\Pr(S=j)\le\frac{1}{2\pi}\int_{-\pi}^{\pi}\frac{dt}{1+v-v\cos t}=\frac{1}{\sqrt{1+2v}}.
$$

Set $k=\lfloor\lambda\rfloor$ and $S_i=S-B_i$. Then $(k+1)\Pr(S=k+1)=\sum_i p_i\Pr(S_i=k)$. Each deletion costs at most $1/4$ in variance. For the two central indices in [Section 72](proof.md#s072) we obtain

$$
\frac{\Pr(S=k)}{\pi_\lambda(k)}\le\frac{1}{\pi_\lambda(k)\sqrt{1+2v}},\qquad
\frac{\Pr(S=k+1)}{\pi_\lambda(k+1)}\le\frac{1}{\pi_\lambda(k)\sqrt{1/2+2v}}.
$$

In particular, $\rho\sqrt v\le1/(\sqrt2\,\pi_\lambda(k))$. When the mean is an integer, only the first comparison is sufficient.

If $\lambda\ge1/2$, then $\sqrt\lambda\,\pi_\lambda(\lfloor\lambda\rfloor)\ge e^{-1}$. In fact, the logarithm of the left side is concave between consecutive integers, and it is continuous across integer boundaries. The value at integer $m\ge1$ is $D_m=\sqrt m\,e^{-m}m^m/m!$, which increases due to $\log(D_{m+1}/D_m)=(m+1/2)\log(1+1/m)-1>0$. The last step comes from $1/t$, where the average value at $[m,m+1]$ is greater than the midpoint value. The value at the endpoint $1/2$ is also greater than $e^{-1}$. When $0<\lambda<1/2$, only the indices zero and one matter. Now $\Pr(S=1)\le\lambda$ gives $\rho\le e^\lambda<\sqrt e<e/\sqrt2$, while $v\le\lambda$. Combining these estimates proves the assertion. For a countable sum with a Poisson component, keep the first $n$ Bernoulli variables and use $m$ equal-probability trials in place of a Poisson variable with parameter $a+\sum_{i>n}p_i$, preserving the total mean $\lambda$ exactly. First let $m\to\infty$, then let $n\to\infty$. The point probabilities and the variances converge. The central positioning in [Section 72](proof.md#s072) is retained along with the above bounds. The case of pure deterministic constants has been excluded in $v>0$.

<a name="s073-03"></a>

### Exact constants at large mean values

[Baillon, Cominetti and Vaisman](references.md#r113) found the sharp point-mass constant for sums of independent Bernoulli variables. It is $\eta=\sup_{S,j}\sqrt{\operatorname{Var}S}\Pr(S=j)=0.4688\ldots$, equal to $\max_{t\ge0}\sqrt t\,e^{-t}I_0(t)$ with $I_0(t)=\sum_{r\ge0}(t/2)^{2r}/(r!)^2$. In the present problem it gives

$$
\lim_{L\to\infty}\ \sup_{\lambda\ge L}\ \rho\sqrt{v/\lambda}=\sqrt{2\pi}\,\eta\ \simeq\ 1.175.
$$

The supremum ranges over the laws in the theorem. Uniformly at the central indices, Stirling's formula gives $\sqrt\lambda\,\pi_\lambda(j)\to(2\pi)^{-1/2}$. Theorem 56 and the point-mass bound give the upper estimate, with the approximation above for infinite sums. For the reverse bound fix a finite Bernoulli sum and any index $j$. Add $M$ deterministic successes. This increases the mean by $M$, preserves the variance and shifts the chosen mass to $M+j$, where $\sqrt{M+\lambda}\,\pi_{M+\lambda}(M+j)\to(2\pi)^{-1/2}$. Let $M\to\infty$, then take the supremum over the original laws and indices. For a model requiring success probabilities below one, first approximate any original deterministic trials and give each additional trial success probability $1-M^{-2}$. The extra variance and the total variation error relative to the deterministic shift both tend to zero. Shifting a fixed nondegenerate Bernoulli variable also rules out any uniform estimate with exponent below $1/2$ on $\lambda/v$.

<a name="s073-04"></a>

### The variance also tends to infinity

When the variance also tends to infinity we have the sharper limit $\rho\sqrt{v/\lambda}\to1$. The logarithm of the centered characteristic function near zero is $-vt^2/2+O(v|t|^3)$ with a uniform implied constant. The third absolute central moment of the Bernoulli variable is at most its own variance, and the logarithm of the Poisson term can be expanded directly. In inversion, $u=t\sqrt v$ is used as a substitution, and the modulus is controlled by $\exp(-2u^2/\pi^2)$, since $1-\cos t\ge2t^2/\pi^2$ holds on $[-\pi,\pi]$. When $|j-\lambda|\le1$, the phase factor approaches 1. Dominated convergence gives $\sqrt v\,\Pr(X=j)\to(2\pi)^{-1/2}$. At either central index the Poisson mass also has the stated local asymptotic with its own variance, which proves the claim. This also gives the leading large-mean term at fixed $1-v/\lambda\in(0,1)$.

<a name="s073-05"></a>

### The sharpness of the sample mean

When $\lambda\le1$, Dümbgen–Wellner’s earlier theorem gives $\rho\le e^\Delta$, where $\Delta=1-v/\lambda$. Approximation at fixed mean extends the inequality to this model. Thus $\rho\sqrt{v/\lambda}\le\max_{0\le x<1}e^x\sqrt{1-x}=\sqrt{e/2}$. One trial of success probability $1/2$ attains equality. This preliminary argument places the optimal uniform constant between $\sqrt{2\pi}\eta$ and $e/\sqrt2$. These preliminary bounds alone leave a gap. The analytic Poisson comparison proves sharpness at the lower endpoint. Dümbgen–Wellner Theorem 2 [R114](references.md#r114)

The known $\eta$ can also be used to improve the constant over the entire range. The mass after removing terms is at most the smaller of $1$ and $\eta/\sqrt{v_i}$, $v_i\ge v-1/4$, and 1 when $v_i=0$ is used. $\sqrt v\,\Pr(S_i=k)\le\sqrt{\eta^2+1/4}$ can be obtained by classifying according to whether $v$ exceeds $\eta^2+1/4$. The direct central mass satisfies $\sqrt v\,\Pr(S=k)\le\eta$. Using the above deletion identity and the Poisson mode lower bound, and applying the small mean sharp value in $\lambda\le1$, we obtain

$$
\sqrt{2\pi}\,\eta\ \le\ \sup_{\lambda,v}\rho\sqrt{v/\lambda}\ \le\ e\sqrt{\tfrac14+\eta^2}\ \simeq\ 1.863.
$$

This upper bound approaches the countable and Poisson terms along a fixed mean.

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

<a name="s072"></a>

## 72. The two central candidates for a density ratio

<a name="s072-01"></a>

### Theorem 56

Let $S=\sum_{i=1}^n B_i$ be the independent Bernoulli sum, with a success probability of $p_i\in[0,1]$ and a mean of $0<\lambda=\sum p_i<n$. Write $P_j=\Pr(S=j)$. Taking a binomial mass $b_j=\Pr\{\operatorname{Bin}(n,\lambda/n)=j\}$ or a Poisson mass $\pi_\lambda(j)=e^{-\lambda}\lambda^j/j!$ with the same mean as the denominator, the density ratio can reach its maximum value in $\{\lfloor\lambda\rfloor,\lceil\lambda\rceil\}$. If $\lambda=k+\delta,\ k=\lfloor\lambda\rfloor,\ 0<\delta<1$, then it is also precisely given as

$$
\frac{\delta(n-k)}{n-\lambda}\ \le\ \frac{P_{k+1}}{P_k}\ \le\ \frac{\lambda}{(k+1)(1-\delta)}.
$$

Both ends can be achieved. The two central points are both within the support. Dümbgen–Wellner 2020 journal paper, proposition 1: Write the point where the maximum Poisson density ratio occurs as $[1,\lceil\lambda\rceil]$. When the mean is an integer, there are ties, such as $S\sim\operatorname{Bin}(2,1/2)$. In this case, $\lambda=1$. The ratios at positions 1 and 2 are both $e/2$, while at position 0, there is only $e/4$. Theorem 56: The quantifier refers to the set in which the existence of a maximum point occurs. This example also shows that the set containing the maximum value may be larger. Journal original proposition 1, page 4 [R111](references.md#r111)

<a name="s072-02"></a>

### Proof

After multiplying each adjacent probability comparison, a symmetric affine function per point under a fixed mean is obtained. Therefore, the two-coordinate extremum argument in [Section 68](proof.md#s068) applies, with only the need to verify $l$ ones, $z$ zeros, and the rest taking a probability strictly between 0 and 1. On the support $l\le j<n-z$,

$$
\frac{P_{j+1}}{P_j}
=\frac{\lambda-l}{j+1-l}\frac{n-z-j}{n-z-\lambda}.
$$

If $j\ge\lambda$, the two factors remain constant with respect to $l,z$, then the ratio is at most equal to $b_{j+1}/b_j$ when $l=z=0$ is taken. If $j+1\le\lambda$, the two factors are neither decreasing nor increasing, an opposite inequality arises. The support endpoints hold directly by cross-multiplication, since the mean lies within the support interval. Vectors consisting entirely of 0 or 1 concentrate the mass at the integer mean. This proves that $P_j/b_j$ is neither decreasing before reaching the two central points, nor increasing after leaving them. Also due to $(b_{j+1}/b_j)/(\pi_\lambda(j+1)/\pi_\lambda(j))=(n-j)/(n-\lambda)$, the Poisson denominator has the same central positioning.

In $j=k$, the first factor does not increase with $l$, and the second factor does not decrease with $z$. According to $0\le l\le k,\ 0\le z\le n-k-1$, the minimum value can be $l=k,z=0$, which corresponds to $n-k$ trials with a success probability of $\delta/(n-k)$. The maximum value can be $l=0,z=n-k-1$, which means there are only $k+1$ non-zero trials, each with a success probability of $\lambda/(k+1)$. By multiplying the upper and lower bounds respectively and then applying the above extreme value reduction, the original assertion is obtained. The parameter set of the fixed mean is connected, the central probability is positive everywhere, and the ratio is continuous. Therefore, every value between the two ends can be achieved.

For example, the Poisson mass ratio for the central step upward is $\lambda/(k+1)$. Therefore, only when $\delta^2+k(n-k+1)\delta-k(n-k)\ge0$ does the Poisson ratio peak for each distribution in the parameter set can be equal to $k+1$. When this expression is strictly less than zero, the two explicit distributions above allow the two central candidates to strictly outperform each other. This also includes the conclusion that the total peak can be 1 when $k=0$.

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
