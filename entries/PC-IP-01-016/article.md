# Permanent bounds beyond the Gyires ratio

Yang-Guang Yang

## Question

When is the permanent of a stochastic Gram matrix bounded by that of its doubly stochastic factor?

## Result and approach

For a nonnegative doubly stochastic matrix $A$ with at most two row types or at most two column types, we prove
$$
 \max\{\operatorname{per}(AA^T),\operatorname{per}(A^TA),\operatorname{per}(A^2)\}\le\operatorname{per} A .
$$
A rank-two matrix can have more than two types on both sides. In that case the finite calculation tests 41,553 polynomial families for orders three through twenty after symmetry reductions. Interpolation uses integer values and an extra test point. The test point is a consistency check. The degree bound is necessary for the proof. At bounded rank with a fixed gap and sufficiently small maximum entry both one-sided comparisons hold with a quadratic lower bound. Both Gram comparisons hold with a fixed spectral gap and a bounded centered trace norm for small entries. Using Pouly's expansion, a logarithmic entry cutoff suffices even with growing squared mass. For arbitrary rank, the direct argument also gives a strict comparison off the uniform matrix when the squared second singular value is at most $5309/25600$.

## Scope and attribution

Dev D. Goyal proved the rank-two comparison through order fifteen and in several all-order classes. At rank two above order twenty, the one-sided comparison remains open outside the ranges proved here. The all-order squared-ratio result does not settle it.

## A uniform one-sided comparison with few column types

**Theorem.** Fix $q$ and $\eta,\gamma>0$. Let $A$ be doubly stochastic of order $n$ with its columns partitioned into $q$ classes. The columns within a class are identical. Class $b$ has size $n\beta_b\ge n\eta$. Assume the second singular value squared is at most $1-\gamma$. For all sufficiently large $n$ depending only on these three constants,

$$
\operatorname{per} A-\operatorname{per}(A^\top A)\ge d_n\frac{\gamma}{4}\|A-J_n\|_F^2,\qquad d_n=n!/n^n,
$$

where all entries of $J_n$ equal $1/n$. Transpose for the other Gram product under the row-type assumption. The number of types on the other side may grow without bound.

**Counting reduction.** Write $p_i$ for the column vector of class probabilities in row $i$. Its average over rows is $\beta$. Put $B=\operatorname{diag}(\beta)$, $v=\sqrt\beta$ entrywise, and

$$
C=B^{-1/2}\left(\frac1n\sum_i(p_i-\beta)(p_i-\beta)^\top\right)B^{-1/2},\qquad V=\operatorname{tr}C .
$$

Compression onto the normalized class indicators identifies $A^\top A$ there with $vv^\top+C$. The matrix vanishes on the orthogonal complement. Thus $Cv=0$, $0\preceq C\preceq(1-\gamma)I$ and $V=\|A-J_n\|_F^2$. Applying this construction to $A^\top A$ replaces $C$ by $C^2$.

Choose one column independently in each row. Given the class counts $n\beta_b$, the probability of selecting every column once is identical for $A$ and $J_n$, by uniformity within classes. Thus the normalized permanent is the ratio of the two probabilities of these counts. The case $q=1$ is immediate. Otherwise we will show

$$
\operatorname{per} A/d_n=\det(I-C)^{-1/2}+O_{q,\eta,\gamma}(V/n).
$$

See [McCullagh](https://arxiv.org/abs/1205.5723) for the determinant approximation. Here the error must shrink with $V$ even arbitrarily close to the uniform matrix.

**Fourier estimate.** Interpolate $p_i(u)=\beta+u(p_i-\beta)$ for $0\le u\le1$. Put $h=q-1$, $\theta_q=0$, $z_b=e^{i\theta_b}$. Fourier extraction gives the count probability times $n^{h/2}$ as

$$
I_n(u)=\frac{n^{h/2}}{(2\pi)^h}\int_{[-\pi,\pi]^h}e^{-in\beta^\top\theta}\prod_i(p_i(u)^\top z)\,d\theta .
$$

The average single-trial covariance is $S(u)=B^{1/2}(I-vv^\top-u^2C)B^{1/2}$. Write $S_0$ for its leading $h$-square submatrix. We have $S(u)\succeq\gamma(B-\beta\beta^\top)$. The sum of $1-|p_i(u)^\top z|^2$ is therefore at least $n\gamma\sum_{b<q}\beta_b\beta_q|z_b-1|^2\ge c n|\theta|^2$ for fixed $c>0$. Deleting two factors costs at most two in this sum. Using $t\le\exp((t^2-1)/2)$ for $t\ge0$ gives bounds $C_0 e^{-cn|\theta|^2/2}$ and $C_0 n^2V e^{-cn|\theta|^2/2}$ for the product and its second derivative in $u$. For the derivative use Cauchy–Schwarz on the differentiated factors and $\sum_i\|p_i-\beta\|^2\le nV$.

Set $G(u)=(2\pi)^{-h/2}\det S_0(u)^{-1/2}$. We claim

$$
I_n(0)=G(0)+O(1/n),\qquad
\sup_{0\le u\le1}|I_n''(u)-G''(u)|=O(V/n).
$$

Set $\theta=x/\sqrt n$. Outside $|x|\le n^{1/16}$ the preceding bounds give an exponentially small tail retaining the factor $V$ for the second derivative. The Gaussian tails satisfy the same estimates since $S_0$ is uniformly positive definite. Inside the ball take the logarithm of each characteristic factor with value zero at the origin. After subtracting the centering phase the sum is

$$
-\tfrac12 x^\top S_0(u)x+i n^{-1/2}T_u(x)+R_u(x),
$$

where $T_u$ is a real odd cubic with bounded coefficients and $|R_u(x)|\le C_1|x|^4/n$. For the first and second $u$-derivatives the coefficient and remainder bounds gain a factor $V$. Indeed the logarithm is smooth with bounded derivatives in a uniform neighborhood of the origin for every probability vector. Two derivatives of each Taylor coefficient or integral remainder contribute two factors $p_i-\beta$. Their average squared norm is at most $V$. One derivative vanishes after averaging at $u=0$ and is controlled by integrating the second derivative. The same argument applies to the quadratic term.

Exponentiate, keeping $1+i n^{-1/2}T_u$ times the Gaussian. The error and its second derivative are bounded by $C_2/n$ and $C_2 V/n$, respectively, times $(1+|x|^{12})e^{-c'|x|^2}$ for some $c'>0$. Indeed the exponent beyond the quadratic is uniformly small on the ball, its square is bounded by a constant times $(|x|^6+|x|^8)/n$, and at most two derivatives hit the Gaussian. Use the integral Taylor remainder of the exponential and $V\le q$. The odd term integrates to zero even after differentiation. This proves the claim.

Both first derivatives vanish at zero. Integrating twice gives $I_n(1)-I_n(0)=G(1)-G(0)+O(V/n)$. The cofactor formula on $v^\perp$ gives $\det S_0(u)=(\prod_b\beta_b)\det(I-u^2C)$, by deleting coordinate $q$ of the matrix with unit null vector $v$ before diagonal scaling. Hence $G(1)-G(0)=O(V)$. Dividing by $I_n(0)$ proves the estimate.

**Comparison.** The logarithm of the ratio of the determinant factors for $A$ and $A^\top A$ is $\tfrac12\sum_j\log(1+\lambda_j)$ for the eigenvalues of $C$. This is at least $\tfrac12\sum_j\lambda_j(1-\lambda_j)\ge\gamma V/2$. The smaller factor is at least one and $\operatorname{tr}C^2\le V$. Absorbing both errors proves the theorem.

**Corollary.** For any fixed doubly stochastic $D$, both Gram comparisons hold for $D\otimes J_t$ for all sufficiently large $t$. For connected bipartite support the top singular value is simple by irreducibility of $D^\top D$, so both type bounds apply. Otherwise split the matrix by independent row and column permutations into connected blocks, necessarily square by equality of the two totals in each component. Multiply the comparisons for the blocks. Equality for large $t$ holds exactly when each block is uniform.

## Both Gram products at bounded rank

**Theorem.** Fix a rank bound $r$ and $0<\gamma<1$. There exists $\epsilon(r,\gamma)>0$ such that every doubly stochastic $A$ of rank at most $r$, with $\|A-J_n\|_{\rm op}\le1-\gamma$ and $\max A_{ij}\le\epsilon(r,\gamma)$, satisfies
$$
\frac{\operatorname{per} A-\max\{\operatorname{per}(AA^\top),\operatorname{per}(A^\top A)\}}{d_n}
\ge \tfrac14\|A-J_n\|_F^2 .
$$
In particular the column-class result above has a comparison in both directions for large orders. Neither side needs repeated rows or columns here. For sufficiently small operator norm depending only on $r$ the entry restriction is unnecessary.

The determinant in this argument is [McCullagh's](https://arxiv.org/abs/1205.5723). See also [Pouly's third-moment estimate](https://hexagonmath.org/2612.02156v1) and [Cinna Davis's rank, moment and spectral results](https://itsdavis.com/solved-conjectures/results/gyires-rank-two/). Davis credits Goyal for the one-sided rank-two comparison through order fifteen. The all-order squared inequality there has a different normalization. We give the integral argument because the error here must be small compared with the squared distance to $J_n$.

**Integral representation.** Put $D=A-J_n$, $q=\operatorname{rank}D$, $s=\|D\|_{\rm op}$ and $V=\|D\|_F^2$. The case $q=0$ is immediate. Use singular vectors to write $nD_{ij}=u_i^\top v_j$ with centered real $q$-vectors whose two empirical second-moment matrices both equal the diagonal matrix $S$ of positive singular values of $D$. Indeed multiply the singular vectors by $\sqrt n\,S^{1/2}$ in the singular coordinates. Write $L(D)=\operatorname{per}(J_n+D)/d_n$. Then
$$
L(D)=\frac{(n+q)!}{n!\pi^q}
\int_{\mathbb C^q}\frac{\prod_i(1+u_i^\top z)\prod_j(1+v_j^\top\bar z)}
{(1+\|z\|^2)^{n+q+1}}\,dz .
$$
To see this, expand two products of linear forms in a standard complex Gaussian vector $(g_0,g)$ with independent entries of density $e^{-|z|^2}/\pi$. Use factors $g_0+u_i^\top g$ and their conjugate counterparts with $v_j$. Matching ordinary and conjugate monomials gives the permanent of the matrix with entries $1+nD_{ij}$, since $\mathbb E|g_i|^{2m}=m!$. Divide by $n!$ and change variables $g=g_0z$, with Jacobian $|g_0|^{2q}$. The remaining scalar integral gives the displayed factor.

**Small $s$.** For complex $t$ represent $L(tD)$ by multiplying the two families of vectors by $\sqrt{|t|}$ and putting the phase of $t$ on just one family. Centering and the arithmetic-geometric mean inequality applied to the squared moduli bound the numerator by $(1+|t|s\|z\|^2)^n$. Under the normalized measure with density proportional to $(1+\|z\|^2)^{-n-q-1}$, the radial variable $w=\|z\|^2$ has moment $(q)_j(n-j)!/n!$ for $0\le j\le n$, with rising factorial $(q)_j$. On $|t|=1/(2s)$ this gives $|L(tD)|\le\sum_{j\ge0}(q)_j2^{-j}/j!=2^q$.

The linear term vanishes. Summing the products of entries from different rows and columns gives the quadratic coefficient $nV/(2(n-1))$, using the zero row and column sums twice. Cauchy's coefficient bound thus gives, uniformly for $s\le1/4$,
$$
L(D)=1+\frac{nV}{2(n-1)}+O_r(s^3).
$$
The centered Gram matrices have positive singular values $S^2$ and squared Frobenius norm at most $s^2V$. Since $V\ge s^2$, applying the same estimate to them proves the stated bound for all sufficiently small $s$.

**Remaining range.** Along any sequence with $\max A_{ij}\to0$ we have $n\to\infty$. Take a subsequence of constant $q$ with $S$ convergent. Every row of $D$ has squared norm at most $\max A_{ij}$, as does every column. If $b_{ik}$ is a left singular vector entry, then $\sigma_k |b_{ik}|^2\le\sqrt{\max A_{ij}}$ by $\sigma_k^2 |b_{ik}|^2\le\max A_{ij}$ and $|b_{ik}|\le1$. Consequently the maximum of all $\|u_i\|,\|v_i\|$ is $o(\sqrt n)$.

Substitute $z=x/\sqrt n$. For fixed $x$, the two centered products together equal $\exp(-\operatorname{Re}(x^\top Sx)+o(1))$. In the logarithmic Taylor expansion the sum of absolute cubic errors is bounded by a constant times the largest scaled linear form times the bounded sum of squares. The denominator converges to $e^{\|x\|^2}$. On $\|x\|^2\le n$ the arithmetic-geometric bound divided by the denominator is at most $e^{-\gamma\|x\|^2/2}$. On the complement the bound is
$$
(1-\gamma/2)^n(1+\|x\|^2/n)^{-q-1},
$$
whose integral tends to zero. The prefactor after scaling tends to $\pi^{-q}$. Integration in real and imaginary coordinates now gives
$$
L(D)=\det(I-S^2)^{-1/2}+o(1).
$$
The same argument applies to both Gram products, whose entries are at most $\max A_{ij}$. The logarithm of the ratio of the two determinant factors is $\tfrac12\sum_i\log(1+\sigma_i^2)\ge(\log2)V/2$. The smaller factor is at least one, so their difference is at least $(\log2)V/2$. Outside the small-$s$ range $V$ is bounded away from zero. A violating sequence with maximum entry tending to zero would therefore contradict $(\log2)/2>1/4$. This proves existence of the asserted threshold.

## A trace norm bound in place of the rank bound

Fix $M<\infty$ and $0<\gamma<1$. The following comparison allows arbitrary rank. If $A$ is doubly stochastic, $D=A-J_n$, $\sum_i\sigma_i(D)\le M$, $\|D\|_{\rm op}\le1-\gamma$ and $\max A_{ij}$ is sufficiently small depending only on $M,\gamma$, then
$$
\operatorname{per}A-\max\{\operatorname{per}(AA^\top),\operatorname{per}(A^\top A)\}
\ge d_n\|D\|_F^2/4 .
$$
In fact small $\|D\|_F$ suffices without the entry assumption, with the other bounds retained.

**Uniform tails.** Use the preceding Gaussian integral with $R=1+\gamma/2$. For $|t|\le R$, the arithmetic-geometric mean estimate on the numerator can be kept in the form $(1+Rz^*Sz)^n$. For a nonnegative multi-index $\beta$ of weight $k\le n$, the normalized integral of $|z^\beta|^2$ is $\beta!(n-k)!/n!$ by the same scalar Gaussian substitution. Expanding the majorant thus gives
$$
|L(tD)|\le\sum_{|\beta|\le n}\prod_i(R\sigma_i)^{\beta_i}
\le\prod_i(1-R\sigma_i)^{-1}\le \exp(2RM/\gamma).
$$
Here $R\sigma_i\le1-\gamma/2$. The coefficient tail at one after degree $k$ is $O_{M,\gamma}(R^{-k})$ by Cauchy's estimate. This applies also to any singular value truncation and to both centered Gram products.

**Low degrees.** Write $c_k(D)=[t^k]L(tD)$, $V=\|D\|_F^2$. Expanding the permanent, for $1\le k\le n$,
$$
c_k(D)=\frac{n^k(n-k)!}{n!\,k!}
\sum_{\substack{i_1,\ldots,i_k\ {\rm distinct}\\j_1,\ldots,j_k\ {\rm distinct}}}
\prod_{\ell=1}^k D_{i_\ell j_\ell}.
$$
Enforce distinctness by summing over permutations of the $k$ positions with sign, imposing equality within each cycle. This works because the signed sum over permutations preserving a tuple is zero unless all its entries are distinct. Apply this independently to both index sets. Any singleton cycle kills its whole term by centering. The remaining bipartite multigraph has one vertex per cycle and one edge per position, with every degree at least two.

Even for different centered edge matrices $D_\ell$, the unrestricted sum of the absolute products for such a graph is at most $\prod_\ell\|D_\ell\|_F$. Indeed for fixed column indices sum each row vertex by Hölder with exponent its degree, bounding each resulting norm by the Euclidean column norm. Then sum independently at each column vertex by the same inequality. Since $n^k(n-k)!/n!\le e^k$ by comparison of the log sum with the integral of $-\log(1-t)$ from zero to $k/n$ times $n$, we obtain
$$
|c_k(D)|\le e^k k! V^{k/2}.
$$
Telescoping one edge at a time gives uniform Lipschitz continuity in Frobenius norm for each fixed $k$ on centered matrices of bounded Frobenius norm, independently of dimension. Degrees above $n$ vanish.

**Near the center.** For $V\downarrow0$ take $k_0=\lceil3\log(1/V)/\log R\rceil$. The tail beyond this cutoff is $O_{M,\gamma}(V^3)$. Up to the cutoff the ratio of successive low-degree majorants is at most $e(k_0+1)\sqrt V<1/2$ eventually. Thus the sum of degrees three and higher is $O_{M,\gamma}(V^{3/2})$. The quadratic term is $nV/(2(n-1))$ for $n\ge2$. The centered Gram products have squared Frobenius norm at most $V^2$. This proves the estimate for sufficiently small positive $V$ and equality is immediate at zero.

**Away from the center.** Consider any sequence with maximum entry tending to zero. Retain the largest $l$ singular values in $D_l$. The squared norm of the remainder is at most $M^2/(l+1)$ since $\sigma_{l+1}\le M/(l+1)$. By uniform tails followed by fixed-degree continuity, $L(D_l)-L(D)$ tends to zero uniformly as $l\to\infty$. The discarded part of $-\tfrac12\sum_i\log(1-\sigma_i^2)$ is $O_\gamma(M^2/(l+1))$ and the whole sum is bounded. For each fixed $l$ the preceding bounded-rank integral limit applies to $D_l$. Its row and column norms are bounded by those of $D$ and centering is preserved. The rescaled integral used only these facts and the spectral gap, so no positivity of $J_n+D_l$ is needed. Letting $l$ grow after the dimension gives
$$
L(D)=\prod_i(1-\sigma_i^2)^{-1/2}+o(1).
$$
The same proof applies to both Gram products. Their entries are bounded by the largest entry of $A$ and their centered singular values are $\sigma_i^2$. The difference of the limiting expressions is at least $(\log 2)V/2$ as above. On a sequence of violations the near-center bound would keep $V$ bounded away from zero, which contradicts this estimate. This proves the assertion.

## A comparison allowing the squared mass to grow

Here we use [Pouly, Theorems 1.1 and 10.1 and Section 6](https://hexagonmath.org/pdf/2612.02156v1#page=18) as external inputs. In particular the scalar critical point formula below is Pouly's. The following argument retains the centered squared mass in a bound for each connected term. This matters when that mass is small relative to the maximum entry times the dimension.

**Theorem.** Fix $0<\gamma<1$. Write $L_n=\log(en)$, $D=A-J_n$, $V=\|D\|_F^2$ and $M=\max_{ij}A_{ij}$ for a doubly stochastic matrix with $\|D\|_{\rm op}\le1-\gamma$. There is a constant $c_\gamma>0$ such that if $M\le c_\gamma L_n^{-6}$ then
$$
\log\frac{\operatorname{per}A}{\operatorname{per}(A_1 T A_2)}\ge V/4
$$
for any doubly stochastic $T$ of the same order and independent choices $A_i\in\{A,A^\top\}$. Also, for every fixed $K$ the conclusion holds under $V\le K$ and $\sum_{ij}|D_{ij}|^3\le c_{\gamma,K} V$ in place of the entry cutoff, for a sufficiently small positive constant. The logarithm is natural. All these permanents are positive by the doubly stochastic permanent lower bound. In particular this covers both Gram matrices and $A^2$. It gives a one-sided comparison in the stated regimes. It does not address arbitrary entries at arbitrary gap.

**Determinant comparison.** For any centered matrix $B$ define
$$
Z_B(z)=\det(I-z^2 B^\top B)^{-1/2},
$$
with branch one at zero. Put $B=A_1 T A_2-J_n=D_1 T D_2$ where $D_i=A_i-J_n$. Then $\|B\|_{\rm op}\le(1-\gamma)^2$ and $\|B\|_F^2\le V$. For every integer $j\ge1$, Hölder's inequality for Schatten norms with exponents $4j,\infty,4j$ gives $\sum_i\sigma_i(B)^{2j}\le\sum_i\sigma_i(D)^{4j}$. Expanding the logarithm therefore gives
$$
\log Z_D(1)-\log Z_B(1)\ge
\tfrac12\sum_i\log(1+\sigma_i(D)^2)\ge (\log 2)V/2 .
$$
Moreover $A_1 T A_2$ has maximum entry at most $M$, and $\sum |B_{ij}|^3\le\sum|D_{ij}|^3$ by $B=D_1(T A_2)$ and Jensen's inequality in each row.

**Bounded mass.** By Pouly's Theorem 1.1 the relative error of the determinant approximation to $\operatorname{per}(J_n+D)/d_n$ is $O_{\gamma,K}(V/n+\sum |D_{ij}|^3)$ when $V\le K$. The same upper bound applies to $B$. For large enough $n$ and small enough $c_{\gamma,K}$ these errors are small enough to take logarithms and their combined absolute logarithmic error is less than $((\log 2)/2-1/4)V$ if $V>0$. For the finitely many smaller orders the third moment condition forces $\sqrt V\le n c_{\gamma,K}$ by Hölder. At each fixed order $n\ge2$ the centered expansion above gives $\log L(D)=nV/(2(n-1))+O_n(V^{3/2})$ and $\|B\|_F\le V$. Decreasing the constant covers these orders too. The case $V=0$ is immediate. This argument covers the entry cutoff as well for $V\le1$, since $|D_{ij}|\le M$.

**A connected-term estimate.** In Pouly's notation let $C_r(z)$ be the sum in (6.2) restricted to connected graphs of excess $r\ge1$, weighted by $z$ to the number of edges. Let $J=\lceil b L_n\rceil$ with the absolute $b$ in Theorem 10.1. For sufficiently large $n$ and $|z|\le1+1/L_n$ we claim
$$
|C_r(z)|\le V(C_\gamma r^3 M L_n^2)^r,\qquad 1\le r\le J .
$$
Here and below constants denoted by $C_\gamma$ may increase. We give details because estimates depending only on $nM$ could swamp the determinant gap.

After collapsing vertices of degree two, each core has $v\le2r$ vertices and $e=v+r\le3r$ edges, with loops and parallel edges allowed. The core records vertex colors and cyclic orders. There are at most $(C r^3)^r$ possibilities. Indeed order the vertices, choose a composition of $2e$ for their degrees and their colors, and give each vertex cyclically ordered slots. There are at most $2^{2e+v}$ such choices at fixed $e,v$. Pair the slots in at most $(2e)^e$ ways. Summing over $v$ is absorbed by the absolute constant. This overcount is harmless since the reciprocal automorphism factors are at most one.

A length-$p$ path supplies an alternating product $H_p$ of $D$ and $D^\top$ with the prescribed endpoint colors. Use the nonnegative entrywise majorant $\sum_p |z|^p |H_p|$ on each edge, with the sum over compatible lengths only. With $\rho=1-\gamma$ its largest entry is $O_\gamma(M)$, since at length one the entry is at most $M$ and at larger lengths it is at most $M\rho^{p-2}$ by the row and column Euclidean norm bounds. Its Frobenius norm is $O_\gamma(\sqrt V)$ since $\|H_p\|_F\le\sqrt V\rho^{p-1}$. For a loop the sum of its diagonal entries is $O_\gamma(V)$ by even length and $\operatorname{tr}H_p\le V\rho^{p-2}$, with $H_p$ positive semidefinite. The absolute row and column sums of the majorant are $O_\gamma(L_n)$. Indeed for each length use the smaller of $2$ and $\sqrt n\,\rho^p$ before multiplication by $|z|^p$. The first bound follows by subtracting $J_n$ from the corresponding stochastic product and the second by the operator norm. Split the sum at a sufficiently large constant times $L_n$ and use the geometric tail. In particular the operator norm of the nonnegative majorant is $O_\gamma(L_n)$ by its row and column sums.

Choose a spanning tree and one more edge. Pay the maximum entry bound on the other $r$ edges. Peel off all leaves of the retained unicyclic graph, paying one line-sum bound each. The final cycle of length one costs $O_\gamma(V)$. At length at least two, write the contracted sum as a trace, transposing kernels as needed. Bound two factors by Frobenius norms and the rest by operator norms. Thus a core costs at most $C_\gamma^{e} M^r V L_n^v$. This proves the claim, including the case of a single vertex.

**Evaluation at the critical point.** For brevity write $L=L_n$ here, retaining the notation $L(D)$ for the normalized permanent. Since $J=O(L)$ and $M\le c_\gamma L^{-6}$, the preceding geometric majorant gives $\sum_{r=1}^J |C_r(z)|=O_\gamma(V/L)$ uniformly on the indicated disk. By Pouly's Theorem 10.1, with
$$
S(x)=\log Z_D(1/x)+\sum_{r=1}^J C_r(1/x),\qquad
\psi(x)=\log x-x+1+S(x)/n ,
$$
there is a real critical point $x_*=1+O_\gamma(M)$ with $\psi''(x_*)=-1+O_\gamma(M)$ and
$$
\log L(D)=n\psi(x_*)-\tfrac12\log(-\psi''(x_*))+O_\gamma(M/n).
$$
Here $L(D)$ denotes the normalized permanent as before. Take the cutoff constant no larger than Pouly's and take $n$ large. On $|x-1|\le1/(3L)$ the argument $1/x$ lies inside the preceding disk, and the analytic logarithm of the determinant factor is $O_\gamma(V)$ by its series. Cauchy's estimate gives $S'(x_*)=O_\gamma(VL)$. The critical equation $x_*-1=x_* S'(x_*)/n$ now yields
$$
n|x_*-1|^2=O_\gamma(V^2L^2/n)=O_\gamma(V M L^2)
$$
since $1+V=\sum A_{ij}^2\le nM$. The derivative of the logarithmic determinant term alone is $O_\gamma(V)$ near one. Consequently
$$
\log L(D)=\log Z_D(1)+O_\gamma(V/L+M).
$$
Apply the same bound to $B$ using the original $M$ as an upper bound. For $V\ge1$ the combined error is $o_\gamma(V)$, and the determinant comparison proves the assertion. Decrease $c_\gamma$ to exclude the finitely many smaller orders using $M\ge1/n$. This completes the proof subject to the cited asymptotic theorems.

For example a simple regular bipartite graph with degree at least $c_\gamma^{-1}\log^6(en)$ and normalized second singular value at most $1-\gamma$ obeys both one-sided Gram comparisons for its normalized biadjacency matrix. Its centered squared mass is the order divided by the degree minus one, which need not remain bounded.

## A one-sided spectral range at every order

**Theorem.** Let $A$ be any nonnegative doubly stochastic matrix of order $n\ge2$, let $J$ have entries $1/n$, and set $B=A-J$. Write $q=\|B\|_{\rm op}^2$ and $Y=\|B\|_F^2$. If $0<q\le1/10$, then
$$
\operatorname{per} A >
\max\{\operatorname{per}(AA^T),\operatorname{per}(A^TA),\operatorname{per}(A^2)\}.
$$
The same strict conclusion holds if $n\ge21$, $A$ has rank two and $0<q\le7/20$. At $J$ all four permanents agree.

**Inputs and scope.** This argument adapts the strategy of [Cinna Davis's spectral proof](https://itsdavis.com/solved-conjectures/results/gyires-rank-two/centered/) for the squared Gyires ratio. We use its inequalities (3) and (4) and the [positive semidefinite trace theorem](https://itsdavis.com/solved-conjectures/results/gyires-rank-two/centered/trace/), (1). The first uses bounds of Lelarge and Gurvits. The [project record](https://itsdavis.com/solved-conjectures/results/gyires-rank-two/) credits OpenAI Codex and Cinna Davis and describes Goyal's earlier cases. For the one-sided conclusion the logarithmic upper bound in a putative counterexample has a factor of two. We retain the cubic correction through interpolation, use partial sums at intermediate orders and integrate a bound on the partial sums of a singular vector for rank two.

**Reduction.** Write $d_n=n!/n^n$, $\Delta=2\log(\operatorname{per} A/d_n)$ and $L(q)=q/(1-q)+\log(1-q)$. The permanent of $A^2$ is at most the geometric mean of the two Gram permanents. Indeed, symmetrize the tensor products of the rows of $A$ and of $A^T$ by averaging over all permutations. Their inner product is $\operatorname{per}(A^2)/n!$ and the squared norms are the corresponding Gram permanents divided by $n!$. Apply Cauchy-Schwarz.

If strict comparison fails, apply the trace theorem to $BB^T$ or $B^TB$ for the larger Gram permanent. Both matrices kill the constant vector, are positive semidefinite, have norm $q$ and trace $Y$. Consequently
$$
\Delta\le \frac{n}{n-1}\frac{2L(q)}{q^2}\,qY .
$$
For any set $K$ of $k$ columns, $0<k<n$, and any unit right singular vector $u$ at $\sqrt q$ of $B$, the two lower bounds above give
$$
\operatorname{per} A\ge d_{n-k}\prod_{j\in K}\prod_i(1-A_{ij})^{1-A_{ij}},
\qquad
\Delta\, k(1-k/n)\ge(1-1/n)q\left(\sum_{j\in K}u_j\right)^2 .
$$
Use continuity at entry one. The second estimate extends to both trivial sets because $\sum_j u_j=0$. At $k=1$ subtract the tangent of $(1-x)\log(1-x)$ at $1/n$. Its second derivative is at least one and $d_{n-1}(1-1/n)^{n-1}=d_n$. Thus $\Delta\ge\max_j\|B_{\cdot j}\|^2\ge Y/n$.

**Arbitrary rank.** Suppose $q\le1/10$. The positive series
$$
L(q)=\sum_{j\ge2}(1-1/j)q^j
$$
gives $2L(q)/q^2<1.151$, by taking through degree five in $L$ and bounding the tail by $q^6/(1-q)$. Put $D=\Delta/q$ and $c_n=1.151n/(n-1)$. We have $D<c_nY$. Orders $2\le n\le7$ are impossible since $1.151n^2<10(n-1)$ there and $\Delta\ge Y/n$.

Let $n\ge8$, $R(t)=-t-\log(1-t)$. Order $|u_j|^2$ decreasingly and let $s(k/n)$ be the sum of the first $k$ of them, extended linearly on grid intervals. At a grid point $t=k/n<1$ the multicolumn bound gives
$$
\Delta\ge \sum_{j\in K}\|B_{\cdot j}\|^2-R(t)+\frac13\sum_{j\in K}\sum_i A_{ij}^3.
$$
Indeed $2(1-x)\log(1-x)\ge-2x+x^2+x^3/3$ and $2\log(d_{n-k}/d_n)\ge2k+\log(1-t)$ by summing $(m+1/2)\log(1+1/m)>1$. Each column has cube sum at least its squared mass squared by Cauchy-Schwarz, so the average cube sum is at least $(1+Y)^2/n^2$. Averaging over column sets gives
$$
\Delta\ge tY-R(t)+\frac{t(1+Y)^2}{3n}.
$$
In the ordered set of the first $k$ columns we may use $\|B_{\cdot j}\|^2\ge q u_j^2$ and the lower bound $1/n^2$ for each cube sum.

For $t\le1/4$ the right endpoint of an interpolation interval is at most $3/8$. Thus the chord error for $R$ is at most $1/(8(5/8)^2n^2)=0.32/n^2$. At $t=1/4$ the averaged inequality, with this error subtracted, and $\Delta<c_nY/10$ imply
$$
(1/4-c_n/10+1/(6n))Y
<0.0377+0.32/n^2-1/(12n).
$$
Here $R(1/4)<0.0377$. The left coefficient exceeds $0.1349$ and the right side is less than $0.0377(1-1/n)$ for $n\ge8$. Hence
$$
Y<0.28(1-1/n),\qquad D<0.323.
$$
For both column estimates the term $t/(3n)$ absorbs the interpolation error for $t\ge1/n$. Below $1/n$ use $\Delta\ge\max_j\|B_{\cdot j}\|^2$ directly. We have on the full interval $0\le t\le1/4$
$$
\Delta\ge tY-R(t),\qquad \Delta\ge q s(t)-R(t).
$$

For $8\le n\le39$ reorder $u$ in decreasing signed order. Set $U_i=\sum_{j\le i}u_j$ and $b_i=\sqrt{i(1-i/n)}$. The cut bound gives $U_i\le C b_i$ with $C^2=D/(1-1/n)$. Summation by parts gives
$$
1=\sum_{i=1}^{n-1}(u_i-u_{i+1})U_i
\le C\sum_{i=1}^n u_i(b_i-b_{i-1}).
$$
The sum of squared increments of $b$ is at most
$$
2(1-1/n)+\int_1^{n-1}
\left(\frac1{4x}+\frac1{4(n-x)}-\frac1n\right)\,dx
=1+\tfrac12\log(n-1).
$$
Use Cauchy-Schwarz on each interior unit interval for the derivative of $\sqrt{x(1-x/n)}$. Thus $D\ge (1-1/n)/(1+\log(n-1)/2)$. This last function decreases for $n\ge8$ by differentiation, and at $39$ exceeds $0.34$, a contradiction.

For $n\ge40$, $c_n<1.181$. Use $t=Y/(1+Y)<1/4$. Then
$$
\Delta\ge Y-\log(1+Y)\ge0.421Y^2 .
$$
Indeed the quotient by $Y^2$ is $\int_0^1 s/(1+sY)\,ds$, decreasing in $Y$, and at $0.28$ it is at least $1/2-0.28/3+0.28^2/4-0.28^3/5$. Consequently $D<(1.181)^2q/0.421<3.32q$. For $t=1.8q$ we have $R(t)/q\le10 R(0.18)<0.185$, by the positive series for $R$. Hence $s(t)<0.332+0.185=0.517$.

On the uniform probability space of coordinates, split off the largest fraction $t$ of $\sqrt n|u_j|$, dividing an atom if needed. At the dividing value $a>0$ the upper part contributes at least $ta$ to the mean. On the lower part use $v\ge v^2/a$. Hence
$$
\|u\|_1/\sqrt n\ge ta+(1-s(t))/a\ge2\sqrt{t(1-s(t))}.
$$
Use the positive coordinates in the cut estimate. Their sum is $\|u\|_1/2$ and $k(1-k/n)\le n/4$. Thus
$$
D\ge4(1-1/n)t(1-s(t))>4(39/40)(1.8)(0.483)q>3.32q,
$$
the required contradiction.

**Rank two.** Here $Y=q$. Suppose $n\ge21$ and $q\le7/20$. The single nonzero singular value of $B$ gives
$$
nA_{ij}=1+\sqrt q\,x_i y_j,
$$
where both lists have mean zero and mean square one. Denote their respective ranges by $[-a,b]$ and $[-a',b']$ with all four positive. Nonnegativity implies $ab'\le1/\sqrt q$ and $a'b\le1/\sqrt q$. After transposing if necessary assume $ab\le1/\sqrt q$. We also have $ab\ge1$ by averaging $(x_i+a)(b-x_i)$.

Let $Z$ on $[0,1]$ be the decreasing step function with values $x_i$, each on an interval of length $1/n$. Set $C=D/(1-1/n)$. Applying the cut bound to the transpose at all grid points and using concavity between them gives
$$
\int_0^t Z\le H(t)=\min\{bt,a(1-t),\sqrt{Ct(1-t)}\}.
$$
We show below that $0<C<1$. Since $C<ab$, the curved part starts at $t_0=C/(b^2+C)$ and ends at $t_1=a^2/(a^2+C)$. Partial summation against the nonnegative drops of $Z$ yields
$$
1=\int_0^1 Z^2\le\int_0^1 Z H'\le\left(\int_0^1(H')^2\right)^{1/2}.
$$
The first comparison follows by replacing the primitive of $Z$ at every drop by $H$, with both primitives zero at the endpoints. Direct integration gives
$$
\begin{aligned}
1&\le b^2 t_0+a^2(1-t_1)+C\int_{t_0}^{t_1}
\left(\frac1{4t}+\frac1{4(1-t)}-1\right)dt\\
&=C(1+\tfrac12\log(ab/C))
\le C(1+\tfrac12\log(1/(\sqrt q C))).
\end{aligned}
$$

In fact the upper bound on $\Delta$ and $Y=q$ give
$$
0<C\le(21/20)^2\,2L(q)/q<0.68s,\qquad s=q/(7/20).
$$
The last inequality follows by monotonicity of $L(q)/q^2$ and the series at $7/20$. The right side of the integral bound is increasing in $C$ up to $0.68s$, since $\sqrt q C<1$. Substitution, using $0.68\sqrt{7/20}>0.4$ and $\log(5/2)<0.92$, now gives
$$
1<0.68s(1.46-0.75\log s)\le0.68(1.46)<1.
$$
The middle inequality follows by differentiation for $0<s\le1$. All decimal comparisons in the proof are rational bounds. For example, for $-\log(1-t)$ at $t\le7/20$ retain ten terms with tail at most $t^{11}/(11(1-t))$. For the positive logarithms use the lower Taylor sum of the exponential through degree twelve at the proposed upper bound.

**Corollary.** In either range of the theorem, still assuming $A\ne J$, the same strict comparison holds for every matrix $A_1 T A_2$ with $A_1,A_2$ chosen independently from $A,A^T$ and $T$ any doubly stochastic matrix. Indeed $T$ is a Euclidean contraction by rowwise Jensen and the column sums. Apply its tensor power to the symmetrized product of the columns of $A_2$ in the inner-product proof. It commutes with permutation averaging and cannot increase the norm. The resulting cross permanent is therefore bounded by the larger of the same two Gram permanents.

## Larger spectral intervals by sampling the remaining columns

**Theorem.** The same strict comparisons, including the corollary for an intervening doubly stochastic factor, hold for every order and every rank when $0<q\le27/250$. For rank two they also hold when $n\ge200$ and $0<q\le3/8$. The preceding rank-two result for $n\ge21$ remains in force.

### Arbitrary rank

It suffices to consider $0.1\le q\le0.108$. With the notation of the preceding proof, failure would imply
$$
D<cY,\qquad c=1.164n/(n-1),
$$
since $2L(q)/q^2<1.164$ by the positive series. The single-column bound excludes $n\le6$ since $1.164(0.108)n^2<n-1$ for $2\le n\le6$. For $n=7$ the same test is just short of sufficient. We handle this order directly below.

Keep the cubic term separately in every column, writing $y_j=\|B_{\cdot j}\|^2$. Since the column sum is one, Cauchy-Schwarz gives
$$
\sum_i A_{ij}^3\ge(1/n+y_j)^2\ge1/n^2+2y_j/n .
$$
Thus for a set of size $k$ with $t=k/n$,
$$
\Delta\ge b\sum_{j\in K}y_j-R(t)+t/(3n),\qquad b=1+2/(3n).
$$
For order seven, take $k=2$ and average. Then
$$
(2b/7-cq)Y<R(2/7)-2/147 .
$$
Here $2b/7-cq>0.16$ and $R(2/7)<0.051$. Thus $D<cY<0.32$, contradicting the partial-sum estimate $D\ge(1-1/n)/(1+\log(n-1)/2)$, whose proof above applies already for $n=7$.

Suppose $n\ge8$. Take $T=0.24$. Choose a random final size from the neighboring integers to $nT$ with mean $nT$. For any specified initial set of size $k\le\lfloor nT\rfloor$, complete it uniformly to the chosen size from the remaining columns. Put $t=k/n$. Each remaining column has inclusion probability $(T-t)/(1-t)$. Averaging the last estimate and using the interpolation error $0.32/n^2$ from the preceding proof gives
$$
\begin{aligned}
Z+\frac{T-t}{1-t}(Y-Z)&<X,\qquad Z=\sum_{j\in K}y_j,\\
X&=\frac{cqY+R(T)-T/(3n)+0.32/n^2}{b}.
\end{aligned}
$$
Here $K$ denotes the initial set. The empty initial set gives $TY<X$. Consequently, with $r=Y/q$,
$$
r<r_*=\frac{R(T)-0.08/n+0.32/n^2}{q(bT-cq)}
<2.8(1-1/n).
$$
Indeed $R(T)<0.03444$ and $0.08-0.32/n>0.03444$. Also $0.16/n>1.164q/(n-1)$, so the denominator is at least $q(T-1.164q)>0.01234$ by concavity and the two endpoints. Thus $D<cY<0.352$. For $8\le n\le19$ the preceding partial-sum bound is larger, since $\log18<2.9$ and $(7/8)/(1+2.9/2)>0.352$.

Now let $n\ge20$. Take the initial set in decreasing order of $|u_j|$ and use $Z\ge q s(t)$. Clearing the denominators yields
$$
s(t)<tr+(1-t)\frac{X-TY}{q(1-T)}
=tr+(1-t)\frac{T-cq/b}{1-T}(r_*-r).
$$
The right side is affine in $t$, so this holds also between the grid points up to $\lfloor nT\rfloor/n\ge0.19$. Use $t=0.18$. Since $c/b>1.164$,
$$
(1-t)\frac{T-cq/b}{1-T}
\le0.82(0.24-0.1164)/0.76<0.18 .
$$
It follows that $s(t)<0.18r_*<0.504(1-1/n)$. Applying the sign cut as above gives, with $x=1-1/n$,
$$
D>0.72x(1-0.504x)>0.356 .
$$
The last comparison follows at both ends of $[0.95,1]$ and hence throughout by concavity. This contradicts $D<0.352$.

### A rank-two criterion depending on the order

Put $U=(n/(n-1))^2\,2L(q)/q$. The integral estimate proves strict comparison whenever $0<q<1$, $U<1$ and
$$
U(1+\tfrac12\log(1/(\sqrt q U)))<1 .
$$
Indeed failure gives $0<C\le U$ and the expression is increasing in $C$ up to $U$. For $n\ge200$, $q\le3/8$, set $s=8q/3$. Monotonicity of $L(q)/q^2$ yields $U<0.701s$. Since $0.701\sqrt{3/8}>\exp(-0.85)$, the left side is bounded by
$$
0.701s(1.425-0.75\log s)\le0.701(1.425)<1 .
$$
All logarithmic comparisons follow by retaining twenty terms in the series for $-\log(1-x)$ with tail at most $x^{21}/(21(1-x))$ for $0\le x\le3/8$, or twenty terms of the positive exponential series for upper bounds on positive logarithms.

As before, the proof controls the two Gram permanents first. The tensor argument therefore gives the full conclusion for every doubly stochastic intervening factor.

## A two-direction estimate through one eighth

**Theorem.** For any order and any rank the strict one-sided comparisons hold when $0<q\le 1/8$. In particular they hold with any intervening doubly stochastic factor as in the tensor corollary.

We use the full cut inequality from [Davis, equation (4)](https://itsdavis.com/solved-conjectures/results/gyires-rank-two/centered/), before projection onto one singular vector, and the same trace theorem. The two additions are a correction to the trace estimate by independent rounding of eigenvalues and a cut in a rotating singular direction.

Write $x=1-1/n$, $D=\Delta/q$, $r=Y/q$, and suppose the comparison fails. By the preceding theorem it suffices to consider $0.108\le q\le 1/8$. The trace estimate gives
$$
D<1.194qr/x
$$
by the series for $2L(q)/q^2$, whose largest value here is below $1.194$. Orders through five are excluded by $\Delta\ge Y/n$ since $1.194n^2/8<n-1$. At orders six and seven average the previous cubic estimate over sets of two columns. Writing $b=1+2/(3n)$ gives
$$
(2b/n-1.194q/x)Y<R(2/n)-2/(3n^2).
$$
Use $R(1/3)<0.073$ and $R(2/7)<0.051$. At six this gives $D<0.42$ and at seven $D<0.38$. Both contradict the partial-sum bound, which exceeds $0.44$ at these two orders.

### A restriction from two singular directions

Let $n\ge8$ and $T=1/4$. Put
$$
A_x=0.03769-(1-x)/12+0.32(1-x)^2,\qquad
W=(D+A_x/q)/b .
$$
For any nonnegative list dominated termwise by $y_j/q$, the sum over its largest fraction $T$ of entries, with linear interpolation, is less than $W$. Indeed the previous cubic estimate bounds the two neighboring partial sums. Use the same chord error for $R$, and $R(1/4)<0.03769$. In particular $r<4W$ by taking the list $y_j/q$. Thus
$$
D<\frac{1.194 A_x}{xb/4-1.194q}<0.45 .
$$
The denominator is positive. At $q=1/8$ the difference $0.45(xb/4-1.194q)-1.194A_x$ is concave in $x$ and positive at $7/8,1$.

Let $1=\theta_1\ge\theta_2=\theta\ge\cdots\ge0$ be the eigenvalues of $B^\top B/q$, and let $u,v$ be orthogonal unit vectors for the first two, chosen orthogonal to the constants even when $\theta=0$. The full cut estimate gives for any set $K$ of size $k$
$$
D k(1-k/n)\ge x\|B\mathbf1_K\|^2/q
\ge x[(\textstyle\sum_K u_j)^2+\theta(\textstyle\sum_K v_j)^2].
$$
First use the positive coordinates of $u$. The scalar sign argument at fraction $T$ gives $D\ge x(1-W)$. Since $W\le D+0.03769/0.108$, this implies $D>0.30$.

Now take the positive coordinates of $u\cos t+\sqrt\theta\,v\sin t$. Its absolute sum divided by $\sqrt n$ is at most $\sqrt{D/x}$, by the same estimate and the zero sum. Average over a full circle. The average absolute value of a scalar sinusoid is $2/\pi$ times its amplitude, so
$$
\sqrt{D/x}\ \ge\ \frac{2}{\pi\sqrt n}\sum_j\sqrt{u_j^2+\theta v_j^2}
\ \ge\ \frac{2}{\pi}\sqrt{1+\theta-W}.
$$
For the last step the squared list before taking square roots has total $1+\theta$ and is dominated by $y_j/q$ by spectral decomposition. Its largest quarter has mass less than $W<0.80$. Split at this quarter as in the scalar sign argument, using the lower bound on the mean obtained from the dividing value. Consequently
$$
\theta<2.47D/x+W-1.
$$

### A correction for unequal eigenvalues

Take $T_0=BB^\top$ or $B^\top B$ for the larger Gram permanent. In its real orthonormal eigenbasis replace $q\theta_i$ independently by $q$ with probability $\theta_i$ and by zero otherwise, giving a matrix $T_1$. It still kills the constants. Write $G(T)=\operatorname{per}(J+T)/d_n$. As a polynomial in the eigenvalues of $T$, the coefficients of $G$ are nonnegative. Indeed write $J+T$ in the common basis including the constant unit vector. Its tensor power is diagonal on the product basis and the permanent is the quadratic form on the normalized symmetrization of the standard basis vectors. Each coefficient is a sum of squared coordinates.

For any unit eigenvector $w$ perpendicular to the constants, the coefficient of the square of its eigenvalue alone is $1/(2x)$. Expanding $\operatorname{per}(J+tww^\top)/d_n$ gives the degree-two coefficient $n^2(\sum_{i<j}w_iw_j)^2/\binom n2=1/(2x)$. Every other monomial has nondecreasing expectation under the rounding, by independence. Hence, writing $g=L(q)/x$ and $a_0=\exp(g)-1$, the trace theorem applied after rounding gives
$$
G(T_0)+\frac{q^2}{2x}\sum_i\theta_i(1-\theta_i)
\le\mathbb E G(T_1)\le\prod_i(1+\theta_i a_0)\le\exp(ra_0).
$$
Here $g<0.0107$, $2xa_0/q^2<1.208$, and $\exp(-ra_0)>0.93$ since $r<4W<3.2$. For instance $\exp(g)-1\le g/(1-g)$ suffices. Since $qD\le2\log G(T_0)$, taking logarithms and using $\log(1-t)\le-t$ yields
$$
D\le\frac qx\left[1.208r-0.93(1-\theta)(r-1)\right].
$$
The gain uses all directions except the first.

### Closing the numerical inequalities by rational bounds

Use the five intervals with consecutive endpoints
$$
0.875,\quad0.89,\quad0.91,\quad0.94,\quad0.97,\quad1 .
$$
For $x\in[l,h]$ put $V=(D+A_h/q)/(1+2(1-h)/3)$. Then $W\le V$ because $A_x$ increases in this range. Substitute $r<4V$, $\theta<2.47D/l+V-1$ in the last bound. Both replacements increase the right side since $r\ge1$ and the slope in $r$ is positive. Thus
$$
0<\frac ql\left[4(1.208)V-0.93(2-2.47D/l-V)(4V-1)\right]-D .
$$
For each fixed $q$ the right side is convex in $D$. For each fixed $D$ it is affine in $q$ plus a positive multiple of $1/q$. It is therefore enough to evaluate the four corners $D\in\{0.30,0.45\}$ and $q\in\{0.108,0.125\}$. Direct rational substitution gives the following strict upper bounds on the four values in each interval, in order,
$$
-0.008,\quad-0.011,\quad-0.009,\quad-0.010,\quad-0.006 .
$$
All decimals are rational. Bounds on logarithms used above follow by the same positive series with twenty terms and a geometric tail, and $\pi^2/4<2.47$ follows from $\pi<22/7$. The contradiction proves the theorem.

## A three-direction estimate through one seventh

**Theorem.** For every order and every rank the strict one-sided comparisons, including the intervening doubly stochastic factor, hold for $0<q\le1/7$. The uniform matrix is the equality case at $q=0$.

Keep the notation of the two-direction proof. A counterexample would now have $1/8\le q\le1/7$. By the same external trace estimate and the series for $L$,
$$
D<1.227qr/x,\qquad x=1-1/n .
$$
We strengthen the estimate on large column norms and then bound the sum of squared normalized eigenvalues by using cuts in a three-dimensional subspace.

### A finite-order correction

At a grid fraction $t=k/n<1$, the cubic estimate for any $k$ columns improves to
$$
\Delta\ge b\sum_{j\in K}y_j-R(t)+t/(2n),\qquad b=1+2/(3n).
$$
Indeed in the factorial quotient the step with index $m$ has excess
$$
(2m+1)\log(1+1/m)-2
\ge\frac{2}{3(2m+1)^2}>\frac1{6n^2}
$$
by the positive series for twice the inverse hyperbolic tangent at $1/(2m+1)$. Here $n-k\le m<n$. Adding the $k$ gains to $t/(3n)$ gives the asserted improvement.

The single-column estimate excludes $2\le n\le4$ since $1.227n^2/7<n-1$. For $n=5,6,7$ use $t=2/n$ and average the last bound. It implies
$$
D<\frac{1.227(R(t)-t/(2n))}{xbt-1.227/7}.
$$
In order, these three bounds are less than $0.465,0.410,0.402$, while the partial-sum lower bounds $x/(1+\log(n-1)/2)$ exceed $0.47,0.46,0.45$, respectively. The partial-sum proof works unchanged for these orders. All three denominators are positive.

For $n\ge8$ use the following constants.
$$
\begin{array}{c|rrrr}
 t&0.20&0.29&0.30&0.35\\ \hline
 R_t&0.02315&0.05250&0.05668&0.08079\\
 c_t&0.28&0.37&0.38&0.46
\end{array}
$$
For any nonnegative list dominated coordinate by coordinate by $y_j/q$, the sum of its largest fraction $t$ is at most
$$
W_t(x)=\frac{D+A_t(x)/q}{1+2(1-x)/3},
\qquad A_t(x)=R_t-t(1-x)/2+c_t(1-x)^2 .
$$
Indeed $R_t>R(t)$ and $c_t\ge1/(8(1-t-1/8)^2)$ bound the interpolation error as before. All four $A_t$ are positive and increasing on $[7/8,1]$. So are the $W_t$. Taking the full list gives $0.29r\le W_{0.29}(x)$. The first sign cut gives
$$
D\ge0.8x(1-W_{0.20}(x))\ge0.7(1-D-8\cdot0.02315)
$$
whenever $1-D-8\cdot0.02315$ is positive, and otherwise the desired lower bound is automatic. Thus $D>0.32$.

### Spherical cuts and the second spectral moment

Use $m=2$ or $3$. Write $s_m=\sum_{i=1}^m\theta_i$ and let $u_i$ be the corresponding orthonormal eigenvectors perpendicular to the constants. Take a uniform unit vector $w$ in real dimension $m$ and use the positive coordinates of $\sum_i w_i\sqrt{\theta_i}u_i$ in the cut inequality. The normalized absolute sum is at most $\sqrt{D/x}$. The average of the absolute first coordinate of $w$ is $a_2=2/\pi$ or $a_3=1/2$, the latter since height is uniform on $[-1,1]$ on the unit sphere. Therefore
$$
s_m\le W_t(x)+D/(4tx a_m^2).
$$
To see this, the coordinatewise squared lengths $\sum_i\theta_i(u_i)_j^2$ are dominated by $y_j/q$ and have sum $s_m$. If $s_m>W_t(x)$, splitting at the largest fraction $t$ gives a lower bound $2\sqrt{t(s_m-W_t(x))}$ for the sum of their square roots divided by $\sqrt n$. This is the same dividing-value argument used for a scalar direction. If $s_m\le W_t(x)$ the result is immediate.

Take $l\le x\le h$. In the following formulas let
$$
\begin{aligned}
U&=W_{0.29}(h)/0.29,\qquad c=\theta_2,\\
C&=W_{0.30}(h)+0.618D/(0.30l)-1,\\
B_*&=W_{0.35}(h)+D/(0.35l)-1.
\end{aligned}
$$
We have $r\le U$, $c\le C$, and $c+\theta_3\le B_*$ by the spherical estimates and $\pi^2/16<0.618$.

The rounding proof gives, with $K_2=\sum_i\theta_i^2$,
$$
D\le\frac ql\big[1.25r-0.93(r-K_2)\big].
$$
Here $D<0.58$ follows from the table below independently of rounding. Hence $r\le U\le(0.58+8\cdot0.05250)/0.29<3.45$. For $g=L(q)/x$ we have $g<0.0144$, $2x(\exp(g)-1)/q^2\le1.227/(1-g)<1.25$ and $\exp(-r(\exp(g)-1))>0.93$. These justify both rounded coefficients.

Three expressions suffice to bound the right side. In the lower range of $D$ use $r=U$ and replace $K_2$ by $K_a=1+C(U-1)$, since every eigenvalue after the first is at most $C$. In the upper range use $r=U$ and the larger of
$$
K_b=1+B_*(U-1)/2,\qquad K_c=2+(B_*-1)(U-2).
$$
Indeed
$$
K_2\le1+c^2+\min(c,B_*-c)(r-1-c).
$$
For the actual $c$ the minimum is nonnegative, so replacing $r$ by $U$ increases the bound and the full right side. For $c\le B_*/2$ this gives at most $K_b$. For $B_*/2\le c\le1$ the resulting quadratic is convex in $c$, and the two endpoints give $K_b,K_c$. When this interval is empty the first bound suffices.

### Rational endpoint verification

Set $E(K)=q[1.25U-0.93(U-K)]/l-D$. The columns give the dividing value $v$, an upper bound $H$ on $D$, and strict upper bounds for $E(K_a),E(K_b),E(K_c)$ on their respective rectangles.
$$
\begin{array}{cc|cc|rrr}
l&h&v&H&a&b&c\\ \hline
.875&.895&.460&.53&-.008&-.032&-.006\\
.895&.915&.460&.54&-.008&-.032&-.010\\
.915&.935&.450&.54&-.008&-.032&-.009\\
.935&.955&.440&.56&-.007&-.026&-.008\\
.955&.970&.430&.56&-.008&-.027&-.008\\
.970&.980&.425&.56&-.009&-.028&-.009\\
.980&.990&.420&.57&-.005&-.023&-.007\\
.990&1&.410&.58&-.003&-.018&-.003
\end{array}
$$
Here are full instructions for the arithmetic. For $H$ combine $D<1.227qr/x$ and $r\le U$ to check
$$
D<\frac{1.227A_{0.29}(h)}
{0.29l(1+2(1-h)/3)-1.227/7}<H .
$$
Each denominator is positive. For column $a$ use $D=0.32,v$ and for columns $b,c$ use $D=v,H$. In each column use both $q=1/8$ and $q=1/7$. These four evaluations suffice because each $E$ is convex in $D$ at fixed $q$ and is affine in $q$ plus a positive multiple of $1/q$ at fixed $D$. In particular, taking the maximum never requires a joint convexity assumption. All numbers in the tables are rational. The bounds on $R$ and $L$ follow from twenty terms of the positive logarithmic series and the geometric remainder. For $\log(n-1)$ at orders five to seven use the same series with sixty terms.

Thus every applicable upper bound is negative, contradicting the rounding inequality. This proves the asserted range. The endpoint is a sufficient condition, with no optimality claim.

## A five-direction estimate up to singular value two fifths

**Theorem.** In every order and rank the one-sided comparisons are strict for $0<q\le4/25$, where $q$ is the squared second singular value. This includes the intervening doubly stochastic factor of the tensor corollary. At $q=0$ the matrix is uniform and equality holds. The proof below includes a finite rational certificate. No optimality of the endpoint is asserted.

Write $Q=4/25$, $q_0=1/7$ and $c=63/50$. Suppose that a strict comparison fails. By the preceding result we can use $q_0\le q\le Q$. Keep $x=1-1/n$, $D=\Delta/q$, $r=Y/q$ and the normalized eigenvalues $\theta_i$ in decreasing order, padded with zeros. In particular $\theta_1=1$. The trace bound and the increasing series for $2L(q)/q^2$ give
$$
D<cqr/x .
$$

### Column estimates and small orders

For a column whose squared Euclidean norm is $1/n+y$, the power sum of degree $i\ge2$ is at least $(1/n+y)^{i-1}$ by Jensen with the entries themselves as weights. Define
$$
F(w)=2\sum_{i\ge2}\frac{w^{i-1}}{i(i-1)},\qquad
b(x)=1+2(1-x)/3+(1-x)^2/2 .
$$
The expansion of twice the sum of $(1-u)\log(1-u)$ over the entries in the column gives at least $-2+F(1/n+y)$. Its increase from the uniform column is at least $b(x)y$ by the first three terms and positivity. In particular $\Delta\ge b(x)Y/n$ by the single-column test. This excludes $n=2,3,4$, since $xb(x)>ncQ$ there.

For $n=5,6$ the partial-sum argument gives $D>0.45$. Average the two-column inequality and use convexity to obtain
$$
\Delta\ge 2F((1+Y)/n)
 +\sum_{m=n-2}^{n-1}\big[2m\log(1+1/m)-2\big].
$$
Substitute $Y>xD/c$. At $D=0.45$ the right side after substitution is strictly larger than $QD$ for both orders, using the terms through $i=17$ in $F$. Its derivative is at least $2x/(nc)>Q$. This contradicts $\Delta=qD$.

Let $n\ge7$. In the grid estimate of the three-direction proof retain also the linear gain from the fourth power, which is $y/(2n^2)$ per column by the power-sum bound. Thus $b(x)$ can replace the old linear coefficient without reducing its constant term. For any list dominated coordinatewise by $y_j/q$, its sum over the largest fraction $t$ of entries, with fractional splitting, is bounded by
$$
W(t,q)=\frac{D+A(t,x)/q}{b(x)},\qquad
A(t,x)=R(t)-\frac{t(1-x)}2+\frac{(1-x)^2}{8(x-t)^2}.
$$
Here $t$ runs through $0.20,0.22,\ldots,0.36$. The last term bounds the linear interpolation error because $R''(v)=(1-v)^{-2}$ and the next grid point is at most $t+1/n$. The estimate also holds when a grid point coincides with $t$. In particular
$$
t r\le W(t,q),\qquad D\ge4xt(1-W(t,q)).
$$
The second is the sign cut for the first direction. Taking $t=0.20$ and bounding $R(t)<0.02315$, $x\ge6/7$ gives $D>0.30$. The certificate below gives $D<0.80$ and $r<4$ using only these restrictions and the unrounded trace bound.

### A sharper use of the dividing value

For $2\le m\le5$ write $s_m=\sum_{i\le m}\theta_i$. With $a_m$ the mean absolute first coordinate on the real unit sphere in dimension $m$, the values in order are
$$
2/\pi,\quad 1/2,\quad 4/(3\pi),\quad 3/8 .
$$
These follow by integration of the first-coordinate density proportional to $(1-v^2)^{(m-3)/2}$. The spherical cut gives an upper bound $\sqrt{D/x}/a_m$ for the mean of the nonnegative lengths
$$
z_j=\sqrt{n\sum_{i\le m}\theta_i(u_i)_j^2}.
$$
Their mean square is $s_m$. Write $W=W(t,q)$. Their top fraction $t$ contributes at most $W$ to that mean square. We claim
$$
s_m\le\max\left\{2W,\ \frac1{a_m}\sqrt{\frac{DW}{tx}}\right\}.
$$
It suffices to treat $s_m>2W$. Then the dividing value $z$ is positive and $tz^2\le W$. The mean is at least $tz+(s_m-W)/z$, a decreasing function up to $\sqrt{W/t}$ under this hypothesis. Evaluation there gives $s_m\sqrt{t/W}$ and proves the claim.

### Combining prefix bounds

For $K=\sum_i\theta_i^2$, the independent rounding estimate now gives
$$
D\le(q/x)(0.351r+0.922K).
$$
Indeed set $g=L(q)/x$, $g_*=7cQ^2/12$. Then $g\le g_*$ and $\exp(g)-1\le g(1+g/(2(1-g)))$. Hence $2x(\exp(g)-1)/q^2<1.273$ and $\exp(-r(\exp(g)-1))>0.922$ for $r<4$. The rounding estimate subtracts a multiple of $r-K\ge0$.

On a rectangle $l\le x\le h$, $m_0\le D\le M$, put
$$
\begin{aligned}
A_t^+&=R_t-t(1-h)/2+(1-l)^2/(8(l-t)^2),\\
W_t&=(M+A_t^+/Q)/b(h),\qquad B_t=(M+A_t^+/q_0)/b(h),\\
J_t&=\max(W_t,z_0 B_t),\qquad z_0\ge\sqrt{q_0/Q},\\
U&=\min_t W_t/t,\quad V=\min_t J_t/t,\quad V_0=\min_t B_t/t .
\end{aligned}
$$
Use $R_t\ge R(t)$ as specified below. Then $qr\le QU$, $r\le V_0$. A rectangle can be excluded if
$$
m_0 l>cQU\qquad\text{or}\qquad
M<4lt(1-B_t)\quad\text{for some }t.
$$
For the remaining rectangles the test requires $V_0<4$ before using rounding.

Put $\xi_i=\sqrt{q/Q}\,\theta_i$. The total is at most $V$ because the upper bound for $\sqrt{q/Q}\,W(t,q)$ is of the form $a\sqrt q+b/\sqrt q$ with nonnegative coefficients. Its maximum occurs at one of the two endpoints. This argument uses convexity in $\sqrt q$. Also $qW(t,q)\le Q W_t$. Thus the following are upper bounds for the partial sums of $\xi$:
$$
\begin{aligned}
S_0&=0,\qquad S_1=1,\qquad S_j=V\quad(j\ge6),\\
S_j&=\min\left\{j,V,\min_t\max\left(2J_t,\frac1{a_j}\sqrt{\frac{M W_t}{tl}}\right)\right\}
\quad(2\le j\le5).
\end{aligned}
$$
Summation by parts followed by Cauchy-Schwarz gives
$$
\begin{aligned}
\sum_i\xi_i^2
&\le\sum_j(\xi_j-\xi_{j+1})S_j
=\sum_j\xi_j(S_j-S_{j-1}),\\
(q/Q)K&\le\sum_{j=1}^6(S_j-S_{j-1})^2 .
\end{aligned}
$$
This argument requires only that the actual eigenvalue list be decreasing. It needs no concavity of the bounds $S_j$.

### Reproducing the finite comparisons

Use $-\log(1-t)$ through power thirty and add $t^{31}/(31(1-t))$ for an upper bound. Subtract $t$ and round up to a multiple of $10^{-8}$ for $R_t$. The small-order lower bounds on logs use the same series without its remainder at $t=1/(m+1)$. For the partial-sum estimate use 75 terms and the corresponding geometric upper remainder. For $L(Q)$ use the thirty-term lower log sum at $Q$. For each upper square root, including $z_0$, use $(1+\lfloor10^8\sqrt w\rfloor)/10^8$ at argument $w$. Use $11/7,2,33/14,8/3$ as upper bounds on the four reciprocal spherical averages.

Divide $[6/7,1]$ into sixteen equal intervals. On each such interval at $t=0.34$ direct substitution gives
$$
c A_t^+ < 0.80(ltb(h)-cQ).
$$
Combining $D<cqr/x$ with $t r\le W(t,q)$ therefore gives $D<0.80$. Start with ten equal intervals for $D$ between $0.30$ and $0.80$. On each rectangle first use the two exclusions. Otherwise accept the rectangle if $V_0<4$ and
$$
\frac Ql\left[0.351U+0.922\sum_{j=1}^6(S_j-S_{j-1})^2\right]-m_0<0.
$$
If neither step succeeds, bisect both intervals and apply the rule to all four children. The complete integer and rational calculation is supplied in Moment-Checks.py. There are 173 exclusions. At depths zero through three there are respectively 15, 123, 1006 and 262 accepted rectangles. No deeper subdivision is needed. On the accepted rectangles the left side is at most $-0.00001253$ and $V_0\le3.90051368$. This contradicts the rounded upper bound throughout the range.

## A one-sixth bound for arbitrary rank

**Theorem.** If the squared second singular value satisfies $0<q\le1/6$, the one-sided permanent comparisons are strict in every rank and order. The intermediate doubly stochastic factor in the tensor corollary is allowed. At $q=0$ the uniform matrix gives equality. This proof uses the two external permanent estimates stated earlier and a finite rational certificate. The threshold is sufficient and no sharpness assertion is made.

By the five-direction argument we need only exclude a counterexample with
$$
q_0=4/25\le q\le Q=1/6 .
$$
Keep $x,D,r,\theta_i,K$ from that argument and put $c=1.27285$. The series for $L$ gives $2L(q)/q^2<c$, so $D<cqr/x$. The column estimate excludes $2\le n\le4$ since $xb(x)>ncQ$ there. For $n=5,6$ the partial-sum inequality gives $D\ge x/(1+\log(n-1)/2)>0.46$. In the two-column bound substitute $Y>xD/c$. With the new $c,Q$ the right side exceeds $QD$ at $D=0.46$ and its derivative exceeds $Q$. This excludes those two orders.

### Two refinements

Suppose $n\ge7$. Write $S$ for the sum over the largest fraction $t$ of a nonnegative list dominated by $y_j/q$. At the grid point $t=k/n$ retain also the term $y_j^2/3$ from the cubic power sum in each selected column. Cauchy-Schwarz gives the extra term $q S^2/(3nt)$ after division by $q$. This uses the estimate on the selected columns before any part of their mass is discarded. Since $q\ge4/25$, the extra term is at least
$$
\frac{4}{75nt}(5tS-25t^2/4)=\frac{4S}{15n}-\frac{t}{3n}.
$$
This is the tangent inequality at $S=5t/2$ for the lower quadratic with $q=4/25$. Interpolate the resulting linear inequality with the earlier factorial and chord corrections. With $A(t,x)$ as in the five-direction proof this gives
$$
\begin{aligned}
b_1(x)&=1+14(1-x)/15+(1-x)^2/2,\\
W(t,q)&=\frac{D+A(t,x)/q+t(1-x)/3}{b_1(x)},\qquad S\le W(t,q).
\end{aligned}
$$
In particular $tr\le W(t,q)$ and $D\ge4xt(1-W(t,q))$. The earlier proof of $D>0.30$ used only $q\ge1/7$ and the weaker column estimate, so it still applies.

The second refinement takes logarithms before estimating the product in the rounding argument. Set $g=L(q)/x$, $a_0=\exp(g)-1$ and $P=\prod_i(1+\theta_i a_0)$. For $0\le w\le g$ the second derivative of $\log(1-\theta+\theta\exp(w))$ is
$$
\frac{\theta(1-\theta)\exp(w)}{(1-\theta+\theta\exp(w))^2}
\le \theta(1-\theta)\exp(g).
$$
Consequently $\log P\le gr+g^2\exp(g)(r-K)/2$. The isolated squared eigenvalue coefficients give
$G(T_0)+q^2(r-K)/(2x)\le P$ as before. Thus
$$
D\le\frac qx\left[
cr-\left(\frac1P-\frac{xg^2}{q^2}\exp(g)\right)(r-K)
\right].
$$
Here $G(T_0)>0$ and we used $\log(1-y)\le-y$ for $0\le y<1$. Since $P\le\exp(ra_0)$ and $xg/q^2<c/2$, if $r\le V_0$ and $g\le g_*<1$ the coefficient in parentheses is bounded below by
$$
\eta=1-(V_0+c/2)g_* /(1-g_*) .
$$
Indeed $\exp(-ra_0)\ge1-ra_0$, $a_0\le g/(1-g)$ and $\exp(g)\le1/(1-g)$.

### Covering the parameter range

Use the following ten values of $100t$.
$$
20,\quad24,\quad28,\quad30,\quad32,\quad33,\quad34,\quad36,\quad38,\quad40.
$$
For $l\le x\le h$, $m_0\le D\le M$ use the same $A_t^+$ as above. It is positive for each test. Replace the two endpoint bounds by
$$
W_t=\frac{M+A_t^+/Q+t(1-l)/3}{b_1(h)},\qquad
B_t=\frac{M+A_t^+/q_0+t(1-l)/3}{b_1(h)} .
$$
Keep $J_t=\max(W_t,z_0B_t)$ with $z_0\ge\sqrt{q_0/Q}$ and $U=\min W_t/t$, $V_0=\min B_t/t$, $V=\min J_t/t$. In particular $qr\le QU$ and $r\le V_0$ without using the refined rounding inequality. The upper bound for $\sqrt{q/Q}\,W(t,q)$ is still convex in $\sqrt q$. The five-direction prefix bounds $S_j$ apply with the new $W_t,J_t,V$. In particular $(q/Q)K\le\sum_{j=1}^6(S_j-S_{j-1})^2$.

Divide $[6/7,1]$ into sixteen equal intervals. On each, at $t=0.36$, check
$$
c(A_t^++Qt(1-l)/3)<0.90(ltb_1(h)-cQ).
$$
Substituting $tr\le W(t,q)$ in $D<cqr/x$ now yields $D<0.90$. Start with twelve equal intervals for $D$ from $0.30$ to $0.90$. Use the same exclusions $m_0l>cQU$ and $M<4lt(1-B_t)$ for any tested $t$. On remaining rectangles put $g_*=cQ^2/(2l)$. Accept if $\eta>0$ and
$$
\frac Ql\left[(c-\eta)U+\eta\sum_{j=1}^6(S_j-S_{j-1})^2\right]-m_0<0.
$$
The coefficient $c-\eta$ is positive. Acceptance therefore contradicts the rounding estimate even when the actual list of eigenvalues is much shorter than the list of prefix bounds. Otherwise bisect both intervals and test all four children.

Use the logarithm series, directed roundings and small-order tests in the five-direction proof with the new constants, replacing the two reciprocal spherical averages involving $\pi$ by $355/226$ and $1065/452$. Machin's identity with nine terms for $\arctan(1/5)$ and eight for $\arctan(1/239)$ gives $\pi<355/113$ by the alternating remainder. The resulting rational certificate in Rounding-Checks.py excludes 188 rectangles by the two preliminary tests. Numbers accepted at depths zero through seven are
$$
19,\quad66,\quad1128,\quad1200,\quad349,\quad251,\quad169,\quad44 .
$$
The largest upper bound in the final test, rounded up to a multiple of $10^{-8}$, is $-6\cdot10^{-8}$. This is a strict rational margin. No rectangle remains.

## A cubic estimate and a comparison at a larger spectral parameter

**Theorem.** The strict one-sided comparisons, including the intervening doubly stochastic factor, hold in every rank and order for $0<q\le7/40$. At zero the equality case is the uniform matrix. This extension uses the same external estimates and the rational certificate Cubic-Checks.py.

Assume failure and take $1/6\le q\le7/40$. Transpose $A$ if necessary so that the larger Gram permanent comes from $A^\top A$. Thus all column estimates and the cut estimate refer to the same matrix $T=B^\top B/q$. Keep $x,D,r,K,\theta_i$ from the prefix argument. The trace estimate gives $D<cqr/x$ with $c=1.29$. For $2\le n\le4$ the derivative of the column function $F$ at $1/n$ is at least
$$
\sum_{i=2}^{12}2/(i n^{i-2})>cn(7/40)/x.
$$
Convexity and the single-column estimate exclude these orders. In what follows $n\ge5$. The lower bound $D>0.30$ remains valid, using the partial-sum bound for five and six.

### Controlling the third coefficient from column norms

Write $G(s)=\operatorname{per}(J+sT)/d_n$ in this section. Its first three nonconstant coefficients satisfy
$$
[s]G=0,\qquad [s^2]G=\frac{K}{2x},\qquad
[s^3]G=\frac{2\sum_{i,j}T_{ij}^3}{3x(2x-1)} .
$$
Indeed write $T$ as the Gram matrix of vectors $v_i$ of sum zero. For a standard circular complex Gaussian vector $g$ let $X_i=v_i^\top g$. Splitting off a common independent scalar Gaussian in the permanent identity gives the coefficient of degree $k$ as
$$
\frac{n^k(n-k)!}{n!}\,\mathbb E|e_k(X)|^2 ,
$$
where $e_k$ is the elementary symmetric function. To see this, expand the product of the entries of the Gaussian vector with coordinates $Z/\sqrt n+\sqrt s X_i$ and take its squared modulus in expectation. Circular symmetry removes mixed degrees. The identities $e_2=-\sum X_i^2/2$ and $e_3=\sum X_i^3/3$ now give the formulas by $\mathbb E X_i^k\overline{X_j}^k=k!T_{ij}^k$, obtained by expanding the Gaussian moments.

Let $a_i$ be the diagonal entries of $T$ in decreasing order and $b_0=b(x)$ from the five-direction estimate. Since $0\le T\le I$ in the positive semidefinite order,
$$
\sum_{i,j}T_{ij}^3\le\sum_i T_{ii}(T^2)_{ii}\le\sum_i a_i^2 .
$$
The first inequality uses $T_{ij}\le(T_{ii}+T_{jj})/2$. For $2\le k\le n/2$ define
$$
W_k=\frac{D+(R(k/n)-k/(2n^2))/q}{b_0}.
$$
We have $a_1\le D/b_0$ and $w=\sum_{i\le k}a_i\le W_k$ by the single-column and grid estimates. Split the squares at $a_k$. The sum is at most
$$
a_1(w-ka_k)+r a_k\le W_k\max(D/b_0,r/k).
$$
This last step maximizes an affine function over $0\le a_k\le w/k$. Write $H$ for any upper bound so obtained.

### Comparing two scales

Use the auxiliary radius $\rho=7/25$ and $t_0=q/\rho$. The coefficients of $G$ are nonnegative. The independent rounding argument at $\rho$ gives
$$
G(\rho)\le P-\rho^2(r-K)/(2x),\qquad
P=\prod_i(1+\theta_i(\exp(L(\rho)/x)-1)).
$$
No entrywise sign condition at the auxiliary radius is needed in the trace theorem. Bound all degrees at least four at $q$ by $t_0^4$ times their value at $\rho$. After isolating the two lower nonzero coefficients this gives
$$
\begin{aligned}
G(q)-1\le{}&q^2K/(2x)+(1-t_0)q^3[s^3]G\\
&+t_0^4\big(P-1-\rho^2 r/(2x)\big).
\end{aligned}
$$

On a rectangle with $l\le x\le h$ and $r\le V_0$, let $G_0\ge L(\rho)$, $g\ge G_0/l$, $v=gV_0$, and take upper bounds
$$
\begin{aligned}
A_1&\ge 2G_0(\exp(v)-1)/(v\rho^2)-1,\\
B_1&\ge G_0g\exp\big(g+(g+g^2\exp(g)/2)V_0\big)/\rho^2 .
\end{aligned}
$$
Then $2x(P-1)/\rho^2-r\le A_1r+B_1(r-K)$. Indeed for $a=L(\rho)/x$ the logarithmic estimate gives $\log P\le ar+a^2\exp(a)(r-K)/2$. Bound $\exp(ar)-1$ by $ar(\exp(v)-1)/v$. Bound the remaining increase by the second term of the logarithmic estimate times the exponential of the full upper bound. Use $xa\le G_0$ before replacing $a$ by $g$.

Failure implies $G(q)\ge\exp(qD/2)$. Retaining three positive terms after the constant term in this exponential yields
$$
\begin{aligned}
D(1+qD/4+q^2 D^2/24)
&\le\frac qx\Big[K+\frac{4q(1-t_0)H}{3(2x-1)}\\
&\hspace{25mm}{}+t_0^2(A_1 r+B_1(r-K))\Big].
\end{aligned}
$$

### Rational verification

Take the two intervals $[q_0,Q]$ separated at $43/250$ between $1/6$ and $7/40$. Use the one-sixth proof's bounds $U,V_0,V,S_i$ on each. For $5\le n\le24$ take $l=h=x$ and fractions $t=k/n$ for $1\le k\le\lfloor 11n/20\rfloor$. Omit the interpolation error at these grid points. At order five use only the first four directions and set $S_5=V$. For $n\ge25$ take eight initial intervals of length $1/200$ from $24/25$ to one and use
$$
100t\in\{18,20,22,24,26,28,30,31,32,33,34,35,36,38,40,42,44\}.
$$
The check giving $D<0.90$ uses any one successful fraction in the respective list. Use the same twelve initial intervals of $D$ and both preliminary exclusions. Take $H$ to be the least of the preceding column bounds for $2\le k\le\min(7,\lfloor n/2\rfloor)$. In them use $M,q_0,b(h),V_0$ for $D,q,b_0,r$ and $1-l$ for $1/n$ in the numerator of $W_k$. This last replacement is valid since $R(kz)-kz^2/2$ increases with $z$.

Put $K_+=\sum_i(S_i-S_{i-1})^2$ through the first final bound $S_5=V$ at order five or through $S_6=V$ otherwise. Write $t_*=Q/\rho$. Check that $t_*\le2/3$, $A_1>0$ and $0<t_*^2 B_1<1$. Since $q^2(1-q/\rho)$ is increasing in this range and $r-K\ge0$, the last displayed upper bound is at most
$$
\frac Ql\left[(1-t_*^2B_1)K_++t_*^2(A_1+B_1)U+
\frac{4Q(1-t_*)H}{3(2l-1)}\right].
$$
Here the factor $t_0^2$ is enlarged before combining the two occurrences of $K$. Compare with the lower bound at $m_0,q_0$ on the left. Bisect the $D$ interval on failure and also bisect the nondegenerate $x$ interval at depths zero through two.

The certificate rounds bounds upward to multiples of $10^{-8}$, using the preceding square-root rule, 45 log terms with the geometric remainder for $R$, and 30 terms without a remainder for the subtracted logarithmic series in $L$. For $0\le w<1$ use the exponential polynomial through degree ten plus $w^{11}/(11!(1-w))$. All intermediate comparisons use rational arithmetic. Of 3986 terminal regions, 297 use a preliminary exclusion. Acceptance counts at depths zero through five are $128,386,1509,1356,282,28$ in order. The largest upward-rounded difference of the final upper and lower bounds is $-661/10^8$. This proves the strict comparison.

## A centered cubic bound and a quartic cancellation

**Theorem.** For every order and rank the strict one-sided conclusions, also with the intervening doubly stochastic factor of the tensor corollary, hold for
$$
0<q\le3/16 .
$$
At zero the uniform matrix gives equality. This is a sufficient range. We use the same external trace and column inequalities and the exact rational tests in Quartic-Checks.py.

It remains to exclude failure on $7/40\le q\le3/16$. Orient the matrix as in the cubic argument. Continue to write $T=B^\top B/q$, $K=\operatorname{tr}(T^2)$, $r=\operatorname{tr}T$, $x=1-1/n$ and $G(s)=\operatorname{per}(J+sT)/d_n$. The constant $c=329/250$ gives $2L(q)/q^2<c$ by the increasing power series and the upper endpoint check with thirty logarithm terms, hence $D<cqr/x$. The column derivative test with the terms through twelve excludes orders two and three.

### Two coefficient estimates

Write $a_i=T_{ii}$ and take $H\ge\sum_i a_i^2$. Centering implies $0\le T\le I-J$. The entrywise square $T\circ T$ is positive semidefinite, being a Gram matrix of tensor squares. Consequently
$$
\sum_{ij}T_{ij}^3
=\operatorname{tr}(T(T\circ T))
\le\operatorname{tr}((I-J)(T\circ T))\le H-K/n .
$$
The subtraction is useful at small orders.

For $n\ge4$ the fourth coefficient satisfies
$$
[s^4]G\le\frac{K^2+2K}{8x(2x-1)(3x-2)}.
$$
Indeed put $p_j=\sum_i X_i^j$ for the centered Gaussian vector in the cubic proof. Newton's identity gives $e_4=p_2^2/8-p_4/4$. Circular Gaussian moments yield
$$
\begin{aligned}
\mathbb E|p_2|^4&=8K^2+16\operatorname{tr}T^4,\\
\mathbb E(p_2^2\overline{p_4})&=24\sum_i ((T^2)_{ii})^2,\\
\mathbb E|p_4|^2&=24\sum_{ij}T_{ij}^4.
\end{aligned}
$$
For the first equality diagonalize $T$ over the reals. Then $p_2$ is the sum of independent squares of standard circular Gaussians weighted by the eigenvalues. Terms with one repeated index use the eighth absolute moment $24$. A pair of distinct indices has coefficient $4$ and product of fourth absolute moments $4$. For the next two identities expand the products and pair the four factors with their conjugate partners in all $24$ orders. The mixed term in $\mathbb E|e_4|^2$ cancels at least the entire last term because
$\sum_i(\sum_j T_{ij}^2)^2\ge\sum_{ij}T_{ij}^4$. Use $\operatorname{tr}T^4\le K$ and the Gaussian coefficient formula.

### Order four

Here $[s^4]G\le5$ follows directly from $T\le I-J$. The fourth tensor power preserves this order by telescoping. Testing on the symmetrized tensor of the four distinct basis vectors compares the permanents. The upper one divided by $d_4$ is
$$
\frac{1}{d_4}\sum_{k=0}^4\binom4k k!(-1/4)^k=5.
$$
Write $f$ for the sum through degree index thirteen in $F$, and $b=241/200<f'(1/4)$. On $q_0\le q\le Q$, $l\le r\le h$, put
$$
m=\max\{12/25,(f((1+q_0 l)/4)-f(1/4))/q_0\}.
$$
Then $D\ge m$ by the earlier partial-sum estimate with $\log3<11/10$ and the single-column bound averaged over columns. The secant slope is increasing and all omitted differences are nonnegative. Each diagonal entry satisfies $a_i\le\min(x,D/b)$ by the single-column bound and $T\le I-J$. Thus $H=h\min(x,D/b)$ suffices. Set $K_h=\lfloor h\rfloor+(h-\lfloor h\rfloor)^2$. The bound $K\le K_h$ follows by pushing a pair of fractional eigenvalues with a fixed sum apart until one reaches zero or one.

From $G(q)\ge\exp(qD/2)$ a necessary condition for failure is
$$
\begin{aligned}
m(1+q_0 m/4+q_0^2m^2/24)
&\le (Q/x)\big[K_h+10xQ^2\\
&\quad{}+(8Q/3)(h\min(x,m/b)-K_h/4)\big].
\end{aligned}
$$
First enlarge $q$ on the upper side using the nonnegative cubic bound, then increase $K$ since its combined coefficient is positive. Replacing $D$ by $m$ is valid because the slope on the right is at most $8Q^2h/(3xb)<1$. Use twenty intervals with endpoints $j/1600$, $280\le j\le300$. Bisect $[1,3]$ in $r$ as necessary. All 241 terminal comparisons are strict in the opposite direction.

### Higher orders

Use $\rho=3/8$ and $t=q/\rho$. Apply the cubic argument at this auxiliary radius, now bounding all degrees at least five by $t^5$ times their contribution there. In the resulting bound for $G(q)-1$, the quadratic term is unchanged, the cubic term has multiplier $1-t^2$, the quartic term has multiplier $1-t$, and the remaining term is
$$
t^5(P-1-\rho^2 r/(2x)).
$$
In fact subtracting the degree-two contribution at the auxiliary radius combines with the rounding correction to give $r$ here. With $A_1,B_1$ of the cubic proof, a necessary condition becomes
$$
\begin{aligned}
D(1+qD/4+q^2D^2/24)\le\frac qx\bigg[&
K+t^3(A_1 r+B_1(r-K))\\
&+\frac{4q(1-t^2)(H-K/n)}{3(2x-1)}\\
&+\frac{q^2(1-t)(K^2+2K)}{4(2x-1)(3x-2)}\bigg].
\end{aligned}
$$

The lower bound $D>0.30$ used here follows for five and six by the partial-sum bound, and for larger orders from the sign cut at fraction $1/5$ as before. Use the same grid and prefix bounds for a rectangle $l\le x\le h$, $q_0\le q\le Q$. In particular $(q/Q)K\le K_+$ and $(q/Q)r\le U$. Write $t_*=Q/\rho$ and
$$
e=\frac{4q_0(1-t_*^2)(1-h)}{3(2h-1)} .
$$
The right side is bounded above by
$$
\begin{aligned}
\frac Ql\bigg[&(1-t_*^3B_1-e)K_++t_*^3(A_1+B_1)U\\
&+\frac{4Q(1-t_*^2)H}{3(2l-1)}
+\frac{Q^2(1-t_*)(K_+^2+2K_+)}{4(2l-1)(3l-2)}\bigg].
\end{aligned}
$$
Indeed first increase $t^3$ in the nonnegative rounding term. In the subtracted cubic term keep $(q/Q)K$ and take the remaining coefficient at least $e$. In the positive cubic term use monotonicity of $q^2(1-t^2)$. For the quartic term factor out $((q/Q)K)^2$ or $(q/Q)K$ respectively and use monotonicity of $q(1-t)$ and $q^2(1-t)$. The first monotonicity here needs $t\le1/2$. The radius $3/8$ ensures this even at the upper endpoint. The coefficient of $K_+$ is checked positive on every surviving rectangle.

Use the preceding cubic grid, column-square bound and rounding rules. In the test forcing $D$ below an initial upper bound use one in place of $0.90$. Take $D$ intervals of length $1/20$ from $0.30$ to one, and divide the $q$ interval at $91/500$ and $37/200$. The two preliminary exclusions remove 267 regions. The last test accepts $568,983,105,2$ regions at depths zero through three. Its largest upward-rounded difference is $-4023/10^8$. This covers every remaining case and proves strictness.

The quartic coefficient estimate and the centered subtraction are independent of the finite search. The rational certificate is needed here for the uniform endpoint. No assertion of sharpness in $q$ is made.

## An averaged column correction at order four

**Theorem.** The strict contraction inequalities of the spectral theorem hold at every rank and order for $0<q\le19/100$, including the intervening doubly stochastic factor. At zero there is equality. The input inequalities are the same as in the preceding spectral comparisons.

We give the verification for $3/16\le q\le19/100$. At order four, the single-column secant alone loses accuracy when the normalized trace approaches three. Average the two-column lower bound over all pairs. Each column appears in exactly half the pairs. The same Jensen estimate as in the five-direction argument therefore gives
$$
qD\ge2F((1+qr)/4)+4\log(3/2)+6\log(4/3)-4.
$$
In particular the right side at $q_0,l$, with $F$ replaced by its partial sum $f$ and the two logarithms replaced by their lower alternating sums of forty terms, divided by $Q$, gives a third candidate in the maximum defining $m$. Here $q_0,Q,l$ have the same meanings as in the order-four calculation. If the numerator is negative it is redundant because $D$ is positive. If it is nonnegative, monotonicity and $q\le Q$ justify the division. Retain the earlier two candidates. The substitution of $m$ for $D$ is again justified by the slope bound, checked on each interval.

Use the quartic proof with radius $19/50$ and trace multiplier $53/40$. They satisfy $q/\rho\le1/2$ and $2L(q)/q^2<53/40$ by the positive series and the thirty-term lower logarithm sum at $19/100$. Through order three keep the derivative test through index twelve. At order four take the four consecutive intervals with endpoints $j/1600$ from $j=300$ through $304$, bisecting $[1,3]$ in the trace. This gives 37 accepted leaves, with largest upward-rounded difference $-7298/10^8$.

From order five use the two intervals with endpoints $150/800,151/800,152/800$. The bound $D>0.30$ is unchanged since it came from the cut and partial sums, not the auxiliary radius. Use the same upper test at one, the same order grid, the same initial intervals for $D$, and the same rounding directions as in the quartic proof. In particular the negative cubic coefficient uses both the lower endpoint for $q$ and the upper endpoint for $q/\rho$. No subtraction of a lower bound on $K$ is performed after replacing it by $K_+$. The combined coefficient stays positive. There are 149 preliminary exclusions, then $284,746,620,92,4$ final acceptances at depths zero to four. The largest upward-rounded difference in the final comparison is $-1593/10^8$. The independent file Column-Checks.py specifies every arithmetic operation using rational numbers and integer square roots. The endpoint is sufficient and no optimality is inferred from this test.

## A tangent bound for selected columns

**Theorem.** The squared second singular value may be taken up to $77/400$ in the arbitrary-rank comparison, with the same strictness for positive $q$ and the same allowed intervening doubly stochastic factor. The statement uses the permanent estimates cited in the preceding proofs and the exact comparisons specified here.

It remains to consider $19/100\le q\le77/400$. Take auxiliary radius $\rho=2/5$ and trace multiplier $c=168/125$. The trace inequality holds even up to $1/5$ by checking the increasing series there. This check alone does not extend the theorem to that endpoint. In orders two and three use the derivative test through index twelve with the same upper argument $1/5$. At order four keep all three lower bounds from the averaged column proof and use the four intervals with endpoints $j/1600$, $304\le j\le308$. The bisection has 40 accepted leaves with largest rounded difference $-75623/50000000$.

For $n\ge5$ let $A_k$ be the sum of the largest $k$ diagonal entries of $T$ from the cubic proof. On those $k$ columns the mean squared column norm of the original matrix is $1/n+q A_k/k$. The selected-column bound and convexity of $F$ give
$$
qD\ge kF(1/n+q A_k/k)
+\sum_{j=n-k}^{n-1}(2j\log(1+1/j)-2).
$$
Indeed each column contributes at least $F$ of its squared column norm minus two, and the remaining factorial ratio contributes the logarithmic terms. This estimate uses the selected set before taking a tangent. Let $f$ be the sum defining $F$ through index fifteen. Write $C_k$ for the displayed sum with the logarithms replaced by their alternating sums through index forty and set $u=7/(5n)$. On a rectangle with $q\le Q$ and $D\le M$,
$$
q A_k\le P_k=
\frac{QM-k(f(u)+f'(u)(1/n-u))-C_k}{f'(u)} .
$$
Here $f'(u)>0$, and convexity makes the tangent a lower bound on either side of $u$. Since $r\ge1$, every $A_k$ with $k>0$ is positive.

For $5\le n\le30$ use all $t=k/n$ with $1\le k\le\lfloor11n/20\rfloor$. Exclude a box if the upper rounding of $P_k$ is nonpositive. Otherwise the bounds for $(q/Q)A_k$, $A_k$ and $\sqrt{q/Q}\,A_k$ can be reduced separately by taking the minimum of each old bound with, respectively,
$$
P_k/Q,\qquad P_k/q_0,\qquad P_k/\sqrt{Q q_0}.
$$
Use the upper roundings in the program. The last minimum is taken only after forming the older bound from both endpoints. This avoids assuming convexity of a minimum. Every dominated list in the directional estimate has a prefix bounded by the same $A_k$.

Use the same four consecutive intervals for $q$ as at order four. For $n\ge31$ cover $x$ by the ten intervals from $290/300$ to one in steps of $1/300$. In these intervals use the interpolated bound with the fractions in the program, without the tangent refinement. In the column-square estimate test $2\le k\le\min(12,\lfloor n/2\rfloor)$, using twelve for the continuous grid. There the quantity $R(k(1-x))-k(1-x)^2/2$ increases with $1-x$ since $R'(v)=v/(1-v)$. The upper test from the quartic proof uses $3/2$ in place of one. Thus start with $D$ from $0.30$ through $1.50$ in steps of $1/20$. Bisect $D$ as needed and also bisect nondegenerate $x$ intervals at the first two levels. The exponential upper sum through index ten uses the first omitted term divided by $1-v/12$ because subsequent ratios are at most $v/12$ for the argument $0\le v<2$.

The final comparison is the quartic one, including the negative cubic subtraction. The certificate Tangent-Checks.py has 1666 preliminary exclusions and the following acceptance counts at depths zero through seven:
$$
977,\ 1516,\ 2098,\ 603,\ 156,\ 24,\ 7,\ 2 .
$$
Its largest upward-rounded final difference is $-907/10^8$. All operations on endpoints are rational, with integer square roots for the enclosures. The endpoint is a sufficient condition.

## A fifth coefficient and the endpoint one fifth

**Theorem.** The one-sided comparison, including the intervening doubly stochastic factor, is strict at every rank and order for $0<q\le1/5$. Equality holds at the uniform matrix. This is a sufficient range. The proof uses the same external estimates as the spectral theorem, the preceding comparisons through $77/400$, and the rational certificate Fifth-Checks.py.

### A bound for the fifth coefficient

Keep the notation of the cubic and quartic comparisons. For $n\ge5$ let $p_j=\sum_i X_i^j$ for the centered circular Gaussian list with real covariance $T$. Write $w_i=(T^2)_{ii}$, $a=\max_i T_{ii}$ and take $H\ge\sum_i T_{ii}^2$. The power $T^3$ in the following trace is a matrix power. Counting Gaussian pairings gives
$$
\begin{aligned}
\mathbb E|p_2p_3|^2
={}&12K\sum_{ij} T_{ij}^3
 +72\operatorname{tr}\big(T^3(T\circ T)\big)+36 w^\top T w .
\end{aligned}
$$
Indeed match the five factors on the left to the five conjugates. When two, one or zero factors of the first pair hit the conjugate pair the counts are $12,72,36$. In the middle case the product is $T_{ik}T_{il}T_{jk}T_{jl}^2$ with left indices $i,j$ of multiplicities two and three and right indices $k,l$ of the same multiplicities. Summing first over $i,k$ gives the trace displayed. With no such hits the product is $T_{il}^2 T_{jk}^2 T_{jl}$. This gives the last term.

Since $0\le T^3\le T\le I$ in semidefinite order and $T\circ T$ is positive semidefinite, the middle trace is at most $H$. Also $0\le w_i\le T_{ii}$, hence $w^\top T w\le H$. Positive semidefiniteness gives $|T_{ij}|\le(T_{ii}+T_{jj})/2$, so $\sum_{ij}|T_{ij}|^3\le\sum_i T_{ii}w_i\le H$. In particular $\mathbb E|p_5|^2=120\sum_{ij}T_{ij}^5\le120 a^2 H$.

Since $p_1=0$, Newton's identity is $e_5=p_5/5-p_2p_3/6$. Bounding the squared norm of a difference by twice the sum of the squared norms gives
$$
[s^5]G(s)\le
\frac{2H(24a^2/5+K/3+3)}{x(2x-1)(3x-2)(4x-3)} .
$$
No cancellation between the two degree-five terms is used.

### Passing to the certificate

Use $\rho=9/20$, $t=q/\rho$. The auxiliary-radius argument with the tail starting at degree six leaves the cubic, quartic and fifth coefficients multiplied respectively by $1-t^3$, $1-t^2$ and $1-t$. The coefficient of the rounding term in the necessary inequality is $t^4$. This follows by subtracting the terms through degree five from the upper bound at $\rho$ before multiplying by $t^6$. Nonnegative coefficients justify the comparison for all omitted degrees. The same subtraction of the quadratic coefficient combines with the rounding correction into the term involving $r$, exactly as at degree four.

Use the tangent certificate's rectangles and its symbols $l,h,m,M,Q,q_0,U,V_0,K_+,H,A_1,B_1$. Put $v=Q/\rho$, $a_*=\min(M/b_0(h),h)$ with $b_0(h)=1+2(1-h)/3+(1-h)^2/2$, and
$$
e_*=\frac{4q_0(1-v^3)(1-h)}{3(2h-1)} .
$$
Since $a\le D/b_0(x)$ and $a\le x$, the choice of $a_*$ is valid. Use $K\le r\le V_0$ in the fifth coefficient. The right side of the necessary inequality is at most $Q/l$ times
$$
\begin{aligned}
&(1-v^4B_1-e_*)K_++v^4(A_1+B_1)U\\
&+\frac{4Q(1-v^3)H}{3(2l-1)}
+\frac{Q^2(1-v^2)(K_+^2+2K_+)}{4(2l-1)(3l-2)}\\
&+\frac{4Q^3(1-v)H(24a_*^2/5+V_0/3+3)}
{(2l-1)(3l-2)(4l-3)} .
\end{aligned}
$$
Indeed enlarge $t^4$ before combining the two terms in $K$. The subtracted part of the cubic uses the lower coefficient $e_*$ on $(q/Q)K$. The positive cubic and fifth terms use the increase of $q^2(1-t^3)$ and $q^4(1-t)$. For the quartic use the increase of $q(1-t^2)$ and $q^2(1-t^2)$ after taking out the scaled powers of $K$. All four functions are increasing for $0\le t\le1/2$. The certificate verifies that the coefficient of $K_+$ is nonnegative before substitution.

For orders at least six use the lesser of this upper bound and the quartic one evaluated at the same new radius. For order five the quartic comparison suffices. Use the same scalar trace multiplier $168/125$, derivative test through order three, and three lower estimates at order four. The twelve intervals have endpoints $j/1600$ from $j=308$ through $320$. The $x$ and $D$ grids, directional estimates, column tangents, upward rounding and bisection rules are those of the preceding comparison. At order four there are 138 terminal intervals and the largest rounded difference is $-4409/12500000$. At higher orders 4606 preliminary cuts and
$$
3985,\ 4190,\ 1160,\ 173,\ 35,\ 6
$$
accepted intervals by depth give 14155 leaves. The largest upward-rounded difference against $m(1+mq_0/4+(mq_0)^2/24)$ is $-9/25000000$. All tests are strict. The separate Wick-Checks.py verifies the pairing counts and Newton identity on exact examples. Only the rational interval certificate is used for the finite comparisons.

## A strict quartic loss and a larger spectral interval

**Theorem.** At every order the one-sided permanent comparisons of the spectral theorem, including the intervening doubly stochastic factor, hold strictly for
$$
0<q\le161/800 .
$$
Here $q$ is the squared second singular value. At zero the input is the uniform matrix. We retain the analytic inputs of the preceding comparisons. The additional interval uses the rational checker Quartic-Strict.py.

### A loss from centering

For the centered covariance $T$ put $a_i=T_{ii}$, $w_i=(T^2)_{ii}$ and $K=\sum w_i$. In row $i$, the sum of off-diagonal entries is $-a_i$. By Cauchy-Schwarz, $w_i-a_i^2\ge w_i/n$. Since $0\le T\le I$, we have $a_i\ge w_i$. Consequently
$$
\sum_i w_i^2-\sum_{ij}T_{ij}^4
\ge 2\sum_i a_i^2(w_i-a_i^2)
\ge 2K^3/n^3 .
$$
In the second absolute moment of $e_4$, this difference is subtracted with multiplier $3/2$. Applying the Gaussian normalization gives
$$
[s^4]G(s)\le
\frac{K^2+2K-24K^3/n^3}{8x(2x-1)(3x-2)} .
$$
For the fifth coefficient use the triangle inequality in the Gaussian norm before squaring. In the pairing identity one has
$$
\operatorname{tr}(T^3(T\circ T))\le H-K/n,\quad
w^\top T w\le H-K^2/n.
$$
Indeed $T^3\le I-J$ and $T\le I-J$ in semidefinite order. The rank-one projection $J$ gives the two subtractions. Use also the centered cubic estimate and $K\ge1$. Thus we may replace $2H(24a^2/5+K/3+3)$ in the fifth coefficient bound by
$$
\left(\sqrt{24a_*^2 H/5}+
\sqrt{(V_0/3+3)(H-1+h)}\right)^2 .
$$
Here $H\ge\sum_i a_i^2\ge r^2/n\ge1-h$ on a feasible rectangle. A smaller upper bound for $H$ excludes it. The symbols $a_*,h,V_0$ are as in the fifth coefficient proof.

### Scaling the corrected polynomial

Keep the two estimates at auxiliary radius $9/20$ and the notation of the preceding proof. Write $z=q/Q$ in this paragraph. The quantity $K_+$ bounding $zK$ can also be capped by $n-1$ for fixed orders, and by
$$
\lfloor V\rfloor+(V-\lfloor V\rfloor)^2 .
$$
Indeed $zK=\sum(\sqrt z\,\theta_i)^2$ with each scaled eigenvalue in $[0,1]$ and their sum at most $V$. Push fractional entries apart as at order four. A bound on $zr$ alone would not justify this step.

Put $v=Q/\rho$, and use $j=1,2$ for the quartic and fifth estimates respectively. In the positive part of the fourth coefficient, after scaling out $zK$ the factors $q(1-t^j)$ and $q^2(1-t^j)$ are increasing, where $t=q/\rho$. For the negative part the factor after removing $(zK)^3$ is proportional to $1-t^j$, which is at least $1-v^j$. Thus in both bounds replace $K_+^2+2K_+$ by
$$
K_+^2+2K_+-24(1-h)^3 K_+^3 .
$$
This polynomial is increasing on the relevant interval. Its derivative is concave and positive at zero. For $n\ge5$ its derivative at $n-1$ is $2n-72(n-1)^2/n^3>0$, as $(n-1)^2/n^4$ decreases there and the inequality holds at five. On the continuous grid use the same reasoning with $1/(1-h)$ in place of $n$, or omit the subtraction at $h=1$. The finite program checks the derivative at the actual upper argument. All remaining replacements have the same direction as in the fifth coefficient proof.

### A finite tail at small orders

For $5\le n\le8$ also test the direct sum through degree four with the remaining coefficients bounded using $T\le I-J$. Indeed each coefficient is a sum of positive tests on tensor products with some factors $T$ and the rest $J$, by testing on the unit symmetrization of the distinct basis vectors. Replacing one factor at a time preserves the order. The upper polynomial is
$$
\operatorname{per}((1-s)J+sI)/d_n
=\sum_{i=0}^n n^i s^i(1-s)^{n-i}/i!
$$
by selecting $i$ identity entries. Write its coefficients as $c_k$. In the necessary comparison with $m(1+mq_0/4+(mq_0)^2/24)$ the additional upper estimate is $Q/l$ times
$$
\begin{aligned}
&\left(1-\frac{4q_0(1-h)}{3(2h-1)}\right)K_+
+\frac{4QH}{3(2l-1)}\\
&+\frac{Q^2(K_+^2+2K_+-24(1-h)^3 K_+^3)}
{4(2l-1)(3l-2)}
+2l\sum_{k=5}^n c_k Q^{k-2}.
\end{aligned}
$$
This uses the same scaling, with no auxiliary radius and $l=h=x$. Use the minimum of the applicable upper estimates.

### Rational certificate

Take the endpoints $320/1600,321/1600,322/1600$ and trace multiplier $27/20$. Use the previous small-order checks and the same $D$ grid and refinements. Test exact fractions $k/n$ as in the tangent argument through order 49. For all larger orders cover $x$ from $294/300$ to one with six consecutive intervals of width $1/300$. Use the interpolation correction and all other grids of the fifth coefficient proof. The $D$ upper test and the coefficient signs are checked before accepting a final comparison. At order four there are 28 leaves with rounded upper difference $-6657/20000000$. At larger orders 971 preliminary exclusions and $908,1029,553,253,40,3,2$ acceptances by depth give 3759 leaves. The largest rounded upper difference is $-2119/100000000$. This proves the strict comparison on the extra interval. The threshold is sufficient and no optimality claim is made.

## A diagonal bound with a retained quadratic term

**Theorem.** The arbitrary-rank one-sided comparisons, with the same strictness and the same intervening doubly stochastic factor, hold through $q=163/800$. We use the preceding result through $161/800$ and give the remaining exact interval test in Diagonal-Cap.py.

For one selected column the correction cancels $F(1/n)$ exactly, since
$$
F(t)=2+2(1-t)\log(1-t)/t .
$$
Consequently, with $a_i=T_{ii}$,
$$
D\ge\frac{F(1/n+q a_i)-F(1/n)}q
\ge b_0(x)a_i+q a_i^2/3 .
$$
Indeed the derivative at $1/n$ is at least $1+2/(3n)+1/(2n^2)$ by its series. The quadratic term in $F$ alone supplies the displayed curvature. All other contributions to the Taylor remainder are nonnegative.

On a rectangle from the strict quartic comparison let
$$
C=\min\left(h,\frac{2M}{b_0(h)+\sqrt{b_0(h)^2+4q_0M/3}}\right).
$$
Then $a_i\le C$. Use this bound also in the first square root of the fifth coefficient estimate. There is a further correction to the estimate of $H$. Write the diagonal entries in decreasing order and fix an index $j$ in the earlier grid for $H$. Let $w$ be the upper bound on their first $j$ terms in sum, namely
$$
w=\frac{M+(R(j(1-l))-j(1-l)^2/2)/q_0}{b_0(h)} .
$$
Here $R(v)=-v-\log(1-v)$. For a continuous rectangle the numerator is an upper bound since $R(jt)-jt^2/2$ is increasing for $0\le jt<1$. Under failure, $r>ml/(cQ)$ by the trace inequality with multiplier $c$. The entries after $j$ are bounded by $a_j$, and there are $n-j$ of them. Hence
$$
\left(\frac{ml}{cQ}-w\right)_+\frac{1-h}{1-j(1-h)}
\le a_j\le w/j .
$$
At $h=1$ simply use zero on the left. Splitting the squares as in the cubic estimate gives
$$
\sum_i a_i^2\le Cw+(V_0-jC)a_j .
$$
Evaluate the right side at both endpoints and take the larger, then minimize over $j$. This also works with an upward rounding of the cap since the bound before splitting holds for every valid cap. The resulting $H$ replaces the previous one in both coefficient estimates. If the interval for $a_j$ is empty, there is no feasible case.

At order four replace $\min(x,m/b)$ by the same positive quadratic inverse with $h=x$, $M=m$, $b_0(h)=b=241/200$. Here $b$ is the earlier strict lower bound for $F'(1/4)$. The use of the lower endpoint $m$ for $D$ is justified because the inverse as a function of $D$ is Lipschitz with constant $1/b$, even after taking the minimum with $x$. Thus the derivative comparison from the fourth-order argument is unchanged.

Take $c=34/25$ and endpoints $j/1600$ for $322\le j\le326$. Use the same orders, grids, tests and refinements as in the strict quartic comparison. In the denominator of the cap, the integer square-root routine subtracts one rounding unit from the upward root to give a lower bound. The other square roots are rounded up. The trace multiplier and orders two and three are verified at the upper endpoint. The order-four bisection accepts 61 leaves with largest rounded difference $-9401/10^8$. The other orders give 1798 preliminary exclusions and respectively $1927,2109,1295,301,26,6,4$ strict acceptances by depth. The largest rounded difference is $-51/20000000$. All comparisons in the program are rational. The finite calculations certify the scalar bounds under the analytic reductions, without an optimality assertion for the endpoint.

## A selected-column refinement through 41/200

**Theorem.** The one-sided comparisons for every rank, with strictness away from the uniform matrix and the same intervening doubly stochastic factor, hold for $q\le41/200$. We use the proof through $163/800$ and give a rational calculation for the additional interval in Selected-Columns.py.

### The fourth coefficient at order four

Here $r=\operatorname{tr}T$, with $T$ centered, positive semidefinite and of norm one. Choose a unit top eigenvector $v$ and let $P=vv^\top$. Write $J$ for the constant projection. In the fourth tensor power,
$$
T^{\otimes4}\le (1-\beta)P^{\otimes4}+\beta(I-J)^{\otimes4},
\qquad \beta=\min(1,r-1).
$$
Indeed all three matrices commute. In a tensor eigenbasis any product outside the top tensor line is zero if a constant factor occurs, and otherwise has a factor at most $\beta$. This includes a multiple top eigenvalue, when $\beta=1$. Testing on the normalized symmetrization of the four distinct coordinate vectors gives the permanent. After division by $d_4$, the two upper tests are at most one and exactly five respectively. For the first use $4^4\prod_i v_i^2\le1$. The second was computed in the centered quartic argument. Thus for $r\le h$ use
$$
[s^4]G(s)\le\min(5,1+4(h-1)).
$$
This term is independent of the variable $D$ in the slope comparison. In the upper estimate at order four replace $10xQ^2$ by $2xQ^2\min(5,1+4(h-1))$.

### Partial diagonal sums at larger orders

With the diagonal in decreasing order put $A_j=\sum_{i=1}^j a_i$. At the integer grid point $j/n$, retain the quadratic term of the column series on **each** selected column. The increase of $F$ above $F(1/n)$ is at least $b_0(x)q a_i+q^2 a_i^2/3$. As in the three-direction argument the base contribution from the $j$ uniform columns and the factorial correction is at least $-R(j/n)+j/(2n^2)$. Indeed $F(1/n)\ge1/n+1/(3n^2)$ and summing the factorial step inequality there supplies another $j/(6n^2)$ beyond the logarithmic term. Hence
$$
b_0(x)A_j+\frac{q}{3j}A_j^2
\le D+\frac{R(j/n)-j/(2n^2)}q .
$$
Here we used $\sum_{i=1}^j a_i^2\ge A_j^2/j$. The correction in the numerator is nonnegative. For a rectangle use
$$
N=M+\frac{R(j(1-l))-j(1-l)^2/2}{q_0},\qquad
w=\frac{2N}{b_0(h)+\sqrt{b_0(h)^2+4q_0N/(3j)}} .
$$
The monotonicity used in the preceding diagonal bound gives $A_j\le w$. For fixed orders also take the smaller of this upper bound and the earlier unscaled column bound at $t=j/n$, including the tangent improvement. Likewise intersect the cap $C$ on one entry with the unscaled column bound at $1/n$. All these integer grid points are present because $j\le n/2$. At variable orders use the quadratic refinement alone for $w$ and keep the previous single-entry cap.

For clarity the split at $a_j$ uses $a_i^2\le(C+a_j)a_i-Ca_j$ for $i\le j$ and $a_i^2\le a_j a_i$ afterwards. Thus $\sum_i a_i^2\le Cw+(V_0-jC)a_j$. Retain the previous lower and upper bounds on $a_j$ with the new $w$, evaluating both endpoints. Use the smaller cap in the fifth coefficient as well. None of these changes require a lower bound on a spectral gap of $T$.

### Exact calculation

Use endpoints $j/6400$ for $1304\le j\le1312$ and trace multiplier $34/25$. Keep the previous orders, initial grids, bisections and outward rounding. In particular the denominator in the new quadratic inverse uses the upward square root minus one rounding unit. The program checks the trace comparison and the orders below four at the upper endpoint. At order four it accepts 88 leaves with largest rounded upper difference $-553047/10^8$. For the remaining orders it has 3478 preliminary exclusions and $3867,3987,3266,1540,470,66,18,4$ strict acceptances by depth. The largest rounded upper difference is $-1/500000$. Thus the comparison is strict throughout this extra interval. This argument gives a sufficient endpoint.

## Retaining diagonal mass through 659/3200

**Theorem.** The same one-sided comparisons at every rank and with the stated intervening factor hold for $q\le659/3200$, strictly off the uniform matrix. To cover the interval above $41/200$ we give two refinements and the exact certificate in Diagonal-Mass.py. The analytic inputs are those used for the preceding interval.

### A second loss at degree four

As before, transpose if necessary so that the larger Gram permanent uses the columns under consideration. Write $T=B^\top B/q$, $a_i=T_{ii}$, $w_i=(T^2)_{ii}$, $K=\sum_i w_i$ and $H_0=\sum_i a_i^2$. Let $\delta_i=w_i-a_i^2$. Since $0\le w_i\le a_i\le1-1/n$, we have $0\le\delta_i\le w_i(1-w_i)$. In the quartic loss from centering we may use
$$
\begin{aligned}
\sum_i a_i^2\delta_i
&\ge \sum_i w_i^2\delta_i
\ge \sum_i\frac{\delta_i^3}{(1-w_i)^2}
\ge \frac{(K-H_0)^3}{(n-K)^2}.
\end{aligned}
$$
The last step is Jensen's inequality with weights proportional to $1-w_i$. Recall that the row difference in the quartic argument is at least twice the left side and enters the normalized numerator with multiplier twelve.

Write $z=q/Q$, $X=zK$, and let $H$ bound $H_0$. For every $u\ge0$,
$$
z^3\frac{(K-H_0)^3}{(n-K)^2}
\ge\frac{(X-zH_0)^3}{(n-X)^2}
\ge3u^2(X-H)-2u^3(n-X).
$$
The tangent is applied at nonnegative argument $(X-zH_0)/(n-X)$ before replacing $zH_0$ by $H$. For $u\le1/5$ the polynomial
$$
X^2+2X-24\big(3u^2(X-H)-2u^3(n-X)\big)
$$
is increasing for $X\ge q_0/Q$ on these intervals. Indeed its derivative is at least $2q_0/Q+2-24(3/25+2/125)>0$. Since the norm of $T$ is one, $X\ge q_0/Q$. Thus use the previous scaling rule with the larger of the old loss and the new tangent losses at $K_+$, the upper bound on $X$. This is the minimum of increasing upper estimates. We apply this improvement only at fixed orders, using $u=1/5,3/20,1/10,1/15,1/20$. The earlier loss is retained on the continuous grid. The code uses the untrimmed upper bound $H$ in the tangent even when the next split permits decreasing it.

### A split for large orders

For $n\ge20$ partition at $H_0=7/20$. On the lower part cap $H$ by $7/20$ in the cubic and fifth bounds. On the upper part the prefix inequalities improve. Let $V_0$ be the original bound on $r=\sum_i a_i$, with the diagonal in decreasing order. For every positive $j\le n$,
$$
\sum_{i>j}a_i^2\le a_j(r-j a_j)\le V_0^2/(4j).
$$
At a tested fraction $t$ put $j=\lfloor t/(1-l)\rfloor$, which is positive and no larger than $\lfloor nt\rfloor$ because $l\le1-1/n$. At either interpolation endpoint the selected columns with largest diagonal have squared sum at least
$$
\delta=\max(0,7/20-V_0^2/(4j)).
$$
Use the column estimate **before** the linear tangent used to define $b_1$. In the selected columns retain $q\sum_i a_i^2/3$ after division by $q$, with the sum restricted to those columns. This yields a subtraction of at least $q_0\delta/3$ at both neighboring grid points. The same bound for the full diagonal prefix bounds the prefix of every dominated list even if its ordering differs.

With $A_t^+$ the existing upper correction including the chord error where needed, set $P=M-q_0\delta/3$. The program checks $P>0$. The interpolated prefix is at most
$$
(P+A_t^+/q)/b_0(h).
$$
Thus intersect the bounds on the prefix scaled by $q/Q$, by one, and by $\sqrt{q/Q}$ with
$$
a=(P+A_t^+/Q)/b_0(h),\quad
b=(P+A_t^+/q_0)/b_0(h),\quad
\max(a,\sqrt{q_0/Q}\,b)
$$
respectively. The last endpoint argument follows by convexity in $\sqrt q$ since $A_t^+\ge0$. Compute these independently before taking minima, then recompute $U,V_0,V$. The preliminary exclusion tests use the old bounds.

### Rational verification

Use endpoints $j/3200$ for $656\le j\le659$, trace multiplier $34/25$ and auxiliary radius $9/20$. Use the preceding grids and rounding rules. Both parts of the split are tested at every affected initial rectangle. At order four the program accepts 33 leaves with largest rounded upper difference $-35527/12500000$. Above order four it counts 2057 preliminary exclusions and $2604,2482,2407,1023,277,51,13,2$ strict acceptances by depth. The largest rounded upper difference is $-381/10^8$. The small orders and scalar comparisons are checked at the upper endpoint. This establishes the claim without asserting optimality of the endpoint.

## A variance estimate for the diagonal prefixes

**Theorem.** The one-sided comparison at every rank extends to $q\le331/1600$, with the same intervening doubly stochastic factor and strictness for $q>0$. We prove the part above $659/3200$. The computation in Variance-Prefix.py uses the preceding coefficient estimates with the following changes.

### Prefix displacement

Let $A(t)$ be the linearly interpolated sum of the largest $nt$ entries of the decreasing diagonal $a$, with $A(0)=0$, $A(1)=r$. For $0<t\le1/2$,
$$
A(t)\ge t\left(r+\sqrt{H_0-r^2/n}\right).
$$
Indeed subtract the constant vector of mean $r/n$. The result is a sum of centered initial indicators of lengths $j=1,\ldots,n-1$ with coefficients $a_j-a_{j+1}\ge0$. Each centered indicator has Euclidean norm $\sqrt{j(1-j/n)}$. Its interpolated sum is $\min(j(1-t),t(n-j))$. Both arguments are at least $t\sqrt{j(1-j/n)}$, since $j$ and $n-j$ are positive integers. Take the triangle inequality for the sum. The norm of the centered diagonal is exactly the square root displayed above.

For every order from twenty onwards replace the split at $7/20$ by one at
$$
H_*=(1-l)V_0^2+1/100
$$
with $V_0$ the **initial** upper bound on $r$ in that rectangle. Below the split intersect $H$ with $H_*$ in the cubic and fifth bounds. Above it $H_0-r^2/n\ge1/100$. Consequently each tested $t\le1/2$ gives three additional upper bounds
$$
V_0:\ B_t/t-1/10,\qquad
U:\ W_t/t-q_0/(10Q),\qquad V:\ J_t/t-q_0/(10Q).
$$
Here $B_t,W_t,J_t$ are the prefix bounds with multipliers $1,q/Q,\sqrt{q/Q}$, including the interpolation or tangent correction. Both latter multipliers are at least $q_0/Q$. Take minima with the original total bounds. Do not subtract anything from the individual directional prefixes. A rectangle is impossible if a reduced total bound is below $1,q_0/Q,q_0/Q$ respectively, since the largest eigenvalue of $T$ is one. The two parts use the same preliminary exclusions.

### Larger tangents in the combined bound

At each fixed order above four also test $u=1/4,3/10,1/3$ in the tangent loss. With these larger arguments one must check monotonicity of the **combined** estimate. Put $X=(q/Q)K$. In each applicable test the terms depending on $X$ after the scaling estimates are
$$
aX+b\left(X^2+2X-24\{3u^2(X-H)-2u^3(n-X)\}\right).
$$
Here $a$ is the coefficient after the rounding and cubic subtractions in that test, and $0\le b\le Q^2/(4(2l-1)(3l-2))$. Since $X\ge q_0/Q$ and $3u^2+2u^3\le11/27$, the derivative is positive by the rational check
$$
a>\frac{Q^2(24\cdot11/27-2-2q_0/Q)}{4(2l-1)(3l-2)} .
$$
This check is repeated separately for the fourth, fifth and finite-tail bounds wherever used. Thus each tangent estimate may be evaluated at $K_+$ before taking the smallest one. The loss $24(1-h)^3X^3$ retains its own derivative check. As before, the $H$ in a tangent need not be reduced on the lower part of the split. No new tangent is used on the continuous order grid.

### Finite verification

Use trace multiplier $34/25$, auxiliary radius $9/20$ and the three intervals with endpoints $j/3200$, $659\le j\le662$. The order and deficit grids, the exclusion rules apart from the total tests just given, and all rounding directions are those in the preceding argument. The program verifies the scalar trace and small-order inequalities at the upper endpoint. At order four there are 33 strict leaves with largest rounded difference $-1743/10^7$. At higher orders the certificate records 2033 exclusions and $2771,2785,1407,358,136,49,13,2$ acceptances at depths zero through seven, totaling 9554 leaves including the exclusions. The largest upward-rounded difference there is $-329/10^8$. The arithmetic is rational, including outward rounding of the square roots with integer square roots. The certificate proves this sufficient interval and makes no claim about the largest valid endpoint.

## Convexity in the energy off the diagonal

**Theorem.** The one-sided comparison, including the intervening doubly stochastic factor, holds at all orders through $q=663/3200$, with strictness for $q>0$. We certify the part from $331/1600$ to $663/3200$. All notation is as in the variance estimate.

Put $z=q/Q$ and $\delta_i=w_i-a_i^2$. Since $w_i\le a_i$,
$$
0\le v_i=z\delta_i\le (za_i)(1-za_i)\le1/4 .
$$
On $[0,1/4]$ define
$$
u(v)=(1-\sqrt{1-4v})/2,\qquad \phi(v)=v\,u(v)^2 .
$$
The function $u$ is nonnegative, increasing and convex. The same holds for $u^2$ and for its product with $v$, by differentiating in the interior and taking limits at the endpoints. Since $za_i\ge u(v_i)$, we obtain
$$
z^3\sum_i a_i^2\delta_i\ge\sum_i\phi(v_i).
$$
At the argument $u(1-u)$ for $0<u<1/2$ the slope of $\phi$ is $s=u^2(3-4u)/(1-2u)$. The sum of the arguments is $X-zH_0\ge X-H$. Consequently one may subtract the additional candidate loss
$$
24\left(s(X-H)+n(u^2-s)u(1-u)\right)
$$
in the scaled fourth numerator. As in the earlier proof the scaling of a nonnegative loss by $z^3$ is conservative where only $z^2$ is required. Take the maximum of the candidate losses, without adding them.

At order six test $u=3/10,8/25,1/3$. The slopes are at most $5/9$. In the combined derivative check of the variance estimate replace $11/27$ by $5/9$ at that order. All three tests include the derivative check. The row-energy tangent uses the original bound $H$ at order six. At continuous orders, meaning the grid for $n\ge50$, change the split in the variance estimate from $1/100$ to $1/25$ above $(1-l)V_0^2$. This allows subtraction of $1/5$ instead of $1/10$ in the unscaled total test, and of $q_0/(5Q)$ in the two scaled tests. The implementation uses a lower bound for the square root. The split at orders 20 through 49 is unchanged.

The [exact certificate](Row-Energy.py) uses the intervals with endpoints $1324/6400,1325/6400,1326/6400$. The trace multiplier remains $34/25$ and the auxiliary radius is $9/20$. It verifies the small orders and the derivative comparisons, with 22 accepted leaves at order four and largest rounded difference $-11789/10^8$. Above order four there are 1344 exclusions and 4798 acceptances. The largest rounded difference on accepted leaves is $-1/2000000$. The [output](Row-Energy.txt) includes the counts by depth. This certificate gives a sufficient interval. The general one-sided inequality cannot be inferred by dropping the spectral restriction.

### An upper obstruction from the four-cycle

A one-sided Gram inequality without a restriction is false. The [Davis research notes](https://itsdavis.com/solved-conjectures/docs/gyires-ratio-research/) discuss the endpoint example $(I+C_4)/2$. Here is the exact transition along the segment from the uniform matrix to this example.

Take the cyclic permutation matrix $P$ of order four and set $A=(1-x)J+x(I+P)/2$, $0\le x\le1$, $z=x^2$. Fourier diagonalization gives $q=z/2$ from the three nonconstant modes. The first rows of $4A$ and $4AA^{\mathsf T}$, up to cyclic orientation, are
$$
(1+x,1+x,1-x,1-x),\qquad (1+z,1,1-z,1).
$$
The remaining rows are cyclic shifts. Summing the 24 permutation products gives
$$
\begin{aligned}
256\operatorname{per} A&=24+16z-8z^2,\\
256\operatorname{per}(AA^{\mathsf T})&=24+8z^2+4z^4 .
\end{aligned}
$$
For an explicit expansion, the coefficient at degree $k$ in the row parameter $x$ or $z$ is the sum over permutations $\pi$ and $k$-subsets $S$ of $\prod_{i\in S}v_{\pi(i)-i}$ with residues modulo four, for $v=(1,1,-1,-1)$ or $(1,0,-1,0)$. Shifting all column labels by two kills odd degrees. At degree two the sum is $-2\sum_{i<j}\sum_u v_{u-i}v_{u-j}$, hence $4\sum v_u^2$. At degree four the second list admits four nonzero positive products from the two parity classes. For the first list, two permutations use only positive entries and two use only negative entries. For exactly one negative entry there are eight permutations, since each of the eight choices for that entry forces the other three positive matches along the broken cycle. The shift by two gives eight with three negative entries. The other four have two negative entries. This gives $-8$ as claimed.

Both Gram matrices agree, and $A^2$ is a column permutation of their common value. The difference multiplied by 256 is $4z(4-4z-z^3)$. There is a unique zero $z_*$ of the parenthesis on $(0,1)$ by strict decrease. Equality holds there away from the uniform matrix, and the comparison reverses for $z>z_*$. In particular no universal interval of strict contraction can include $q=z_*/2$. The example is positive when $x<1$. The squared Gyires ratio is a different inequality.

## A joint bound for the diagonal and the row energy

**Theorem.** The one-sided comparison with the intervening doubly stochastic factor holds at every order through $q=1327/6400$, strictly for $q>0$.

It remains to cover $q_0=663/3200\le q\le Q=1327/6400$. Keep $z=q/Q$, $X=zK$, $H_0=\sum_i a_i^2$, and $v_i=z(w_i-a_i^2)$ from the variance and row-energy estimates. Write $x_i=za_i$ and let $h_0$ denote the upper bound on $a_i$ called `cap` in the certificate. Thus
$$
0\le x_i\le h_0,\quad 0\le v_i\le x_i(1-x_i),\quad
\sum_i v_i=X-zH_0,\quad \sum_i x_i^2=z^2H_0.
$$
For $0<u<1/2$ and $T>0$ put
$$
s=\frac{u^2(3-4u)-2uT}{1-2u},\qquad
b=(s-u^2)u(1-u)+Tu^2 .
$$
Use a candidate only when
$$
T<s\le11/27,\quad T h_0^2\le b,\quad
b/u^2+(1-2u)h_0-h_0^2\ge0 .
$$
We have $x_i^2v_i\ge s v_i+T x_i^2-b$. Indeed, if $x_i^2\ge s$, this follows from $v_i\ge0$ and the second test. Otherwise substitute the upper bound for $v_i$ in the difference. At $x=x_i$ this gives
$$
(x^2-s)x(1-x)-T x^2+b
=(x-u)^2\big(-x^2+(1-2u)x+b/u^2\big)\ge0
$$
by concavity of the last factor and its endpoint tests. Since $zH_0\le H$ and $s-Tz>0$, summing gives
$$
\begin{aligned}
z^3\sum_i a_i^2(w_i-a_i^2)
&\ge sX-(s-Tz)zH_0-nb\\
&\ge s(X-H)+T(q_0/Q)H-nb .
\end{aligned}
$$
Multiply the last expression by 24 and take the maximum with the earlier candidate losses in the scaled fourth numerator. As a function of $X$ this new candidate has slope $24s$, so the previous derivative checks for the combined estimates still apply. No two losses are added.

At orders five through fourteen use the pairs
$$
\begin{gathered}
(1/3,3/20),\ (11/50,3/40),\ (11/50,3/50),\\
(1/4,2/25),\ (7/25,1/10),\ (9/50,1/25)
\end{gathered}
$$
subject to the stated tests. All other bounds and the variance split follow the row-energy certificate. The [rational certificate](Joint-Energy.py) verifies the constants and small orders, then accepts 12 leaves at order four with largest rounded difference $-41043/25000000$. At higher orders it excludes 669 cells and accepts 2427, with largest rounded difference $-771/50000000$. The [output by depth](Joint-Energy.txt) records these comparisons. This is a sufficient interval only.

## A finer rational interval

**Theorem.** The same strict comparison holds in every order for
$$
0<q\le5309/25600 .
$$
We give the certificate for the remaining closed interval with left endpoint $q_0=1327/6400$ and right endpoint $Q=5309/25600$. All previously proved inequalities in the joint row-energy argument apply with these endpoints. To enlarge the finite set of supporting lines, add the following pairs $(1000u,1000T)$ at orders five through fourteen:
$$
\begin{gathered}
(232,70),\ (232,68),\ (230,66),\ (229,64),\ (228,62),\\
(226,60),\ (223,57),\ (220,53),\ (217,49).
\end{gathered}
$$
The [certificate](Energy-Interval.py) computes $s$ and $b$ exactly for each pair. It discards a line when $T h_0^2>b$ and verifies the remaining support and derivative tests before using the maximum loss. It never extrapolates from the values at the endpoints. At order four there are eleven accepted cells and the largest rounded upper bound on the difference is $-2301/12500000$. The higher-order partition excludes 669 cells and accepts 2417. The largest rounded upper bound there is $-2557/100000000$. These numbers and the counts at each depth appear in the [output](Energy-Interval.txt). The low-order tests and the tail at unbounded order are part of the same rational calculation. The obstruction from the positive four-cycle family remains separate.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
