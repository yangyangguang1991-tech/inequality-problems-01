# Supporting arguments

Section numbers serve as locators within the volume. The following result and its proof appear in the [article](article.md) and [typeset paper](article.pdf).

Weak Perron numbers characterize feasibility thresholds in the stated range. Empirical counts separate the three components of variation. Power integrals of a single sequence of step functions test for densities in each prescribed integrability class above one.

PC-IP-01-018 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

<a name="s082"></a>

## 82. Finite-support thresholds for sums of independent copies

<a name="s082-00"></a>

Let $r\ge2$ be an integer, $n=r+1$, and $X_0,\ldots,X_r$ be independent observations from a common Borel law on $[0,\infty)$. Let $S_r(c)$ be the supremum of $\Pr(X_1+\cdots+X_r<cX_0)$ over all common distributions, and $S_{r,m}(c)$ restricts the common distribution to at most $m$ values. This is the extremum problem of Bellec–Fritz. Zaytsev–Bellec has obtained specific values such as $S_3(2)$, and Wu–Peng has proven that $S_2(c)$ satisfies the first-order endpoint condition at $c\uparrow2$. This section and the next three sections discuss the support size, the endpoint of the general $r$, and the jump locations. The original problem is [R133](references.md#r133), the four-variable manuscript is [R128](references.md#r128), and the three-variable endpoint manuscript is [R129](references.md#r129).

<a name="s082-01"></a>

### Theorem 64

Define $C_1=1$ and

$$
C_{m+1}=1-\frac{n-1}{n}(nC_m)^{-1/(n-1)}.
$$

For each $1<c\le r$, $m\ge2$, we have $S_{r,m}(c)\le1-C_m$. This upper bound can be achieved provided that

$$
(r-c)c^{m-1}<r-1.
$$

When the conditions are not satisfied, the supremum is strictly less than $1-C_m$, including the critical equality case. When the conditions are satisfied, the ordered mass vectors of all optimal laws are identical, and all degrees of freedom at the support positions are given by a set of strict linear inequalities below.

<a name="s082-02"></a>

### Minimum observation value and mass vector

The minimum value of all samples in a set cannot be overcome. If the support is ordered from small to large as $x_1<\cdots<x_m$, and the mass is $p_i$, then it is written as $T_i=\sum_{h\ge i}p_h$. The probability of obtaining the sample minimum at a specified position is $\sum_i p_iT_i^{n-1}$, where simultaneous occurrences are also counted. This expression shows that the minimum value of the probability simplex is exactly $C_m$. With a minimum mass of $p$ for the lowest layer, and optimization according to the conditional rule, the recurrence relation $\min_{0\le p\le1}\{p+(1-p)^n C_{m-1}\}$ is obtained. The unique optimal ratio is $1-p=(nC_{m-1})^{-1/(n-1)}$. Moreover, since $\sum_i p_i T_i^{n-1}$ is a strict upper bound on $\int_0^1 t^{n-1}dt$, then $C_m>1/n$. All optimal masses are strictly positive, and $C_m$ is strictly decreasing. This argument also applies to cases with fewer than $m$ support points.

<a name="s082-03"></a>

### Support locations

Take $x_m=1$ as the normalization. Each non-minimum value wins, provided that $x_i+r-1<c x_{i+1}$ holds for every $i<m$. The necessity is achieved by using the target $x_{i+1}$, a competitor $x_i$, and $r-1$ competitors with value 1. The sufficiency is achieved by using a competitor lower than the target, with the remaining competitors having a value of at most 1. Starting from $u_0=0$ and iterating with $u_{j+1}=(u_j+r-1)/c$, we obtain $u_j=(r-1)(1-c^{-j})/(c-1)$. The entire set of strictly constrained feasible proper $u_{m-1}<1$. When there is a positive surplus, an explicit choice is $x_j=(1-c^{-(j-1)})/(1-c^{-(m-1)})$. This makes all $cx_{i+1}-x_i$ equal to a number that is strictly greater than $r-1$. This condition is equivalent to the threshold in the theorem. If it is infeasible, and the winning probability of the column rule approaches $1-C_m$, its mass vector must tend to the interior optimal vector due to compactness and uniqueness. In each support configuration, there is always a set of sample instances at non-minimum positions that fail to meet the criteria. The probability of each sample is ultimately at least a fixed positive number. This is a contradiction. This argument excludes the possibility that the upper bound is only reached through limits.

Let $H_m=C_m-1/n$, $\gamma_n=2(n-1)/n^2$. And also

$$
H_m=\frac{\gamma_n}{m}+\frac{2(n-1)(n-2)}{3n^3}\frac{\log m}{m^2}+O_n(m^{-2}).
$$

Let $u_m=nH_m$, then $u_{m+1}=(n-1)[1-(1+u_m)^{-1/(n-1)}]$, and $u_m\downarrow0$. The Taylor expansion gives $u_{m+1}=u_m-Au_m^2+Bu_m^3+O_n(u_m^4)$, $A=n/[2(n-1)]$, and $B=n(2n-1)/[6(n-1)^2]$. First, sum the reciprocal differences to obtain $1/u_m=Am+O_n(\log m)$. Then substitute this estimate back into the linear term of the reciprocal differences to get $1/u_m=Am+(A^2-B)\log(m)/A+O_n(1)$. The inverse transformation proves the result. The logarithmic term here belongs to finite-support mass optimization.

<a name="s082-04"></a>

### The full-parameter formula for two values

Apply $s=\lceil c\rceil-1$ to $0<c\le r$. A low value cannot win. After normalizing the high value to 1 and reducing the low value to 0, every high-value win can be retained. Thus, $S_{r,2}(c)$ equals the maximum value of $p\sum_{j=0}^{s}\binom rj p^j(1-p)^{r-j}$ at $0\le p\le1$. Its unique interior maximum is determined by the positive root $y=p/(1-p)$.

$$
\sum_{j=0}^{s}\binom rj y^j=(r-s)\binom rs y^{s+1}.
$$

Differentiate and telescope the resulting sum. Dividing the left side by $y^{s+1}$ gives a strictly decreasing function. For $c>r$ any positive constant random variable gives success probability one.

<a name="s083"></a>

## 83. Endpoint coefficients for any number of summands

<a name="s083-01"></a>

### Theorem 65

Under the notation in [Section 82](proof.md#s082), fix $r=n-1\ge2$. Set $\epsilon=r-c$ and $L=\log(1/\epsilon)/\log r$. When $c\uparrow r$,

$$
\frac r n-S_r(c)=\frac{2(n-1)}{n^2L}+O_n\!\left(\frac{\sqrt{\log L}}{L^{3/2}}\right).
$$

In particular, the three summands correspond to $S_3(c)=3/4-3/(8\log_3(1/(3-c)))+o(1/\log(1/(3-c)))$. In $c=r$, the supremum is $r/n$, and the actual winning probability for each common distribution is strictly less than it. The first term $4/9$ of $r=2$ and errors of the same order have been proven by Wu–Peng. Below, all $r$, atomic distributions, and unbounded supports are treated simultaneously. The three-variable prior result [R134](references.md#r134)

<a name="s083-02"></a>

### Any-law loss

Let $J$ be the number of winning positions in a sample, $H=\mathbb E(r-J)/n$. Since at least one minimum position fails, $H\ge0$, and the exchangeability gives $H=r/n-\Pr(\sum_{i=1}^r X_i<cX_0)$. Take $b=r(1-1/L)>1$, $d=\lceil 2\log L/\log b\rceil+2$, and $K=\lceil\log(r/\epsilon)/\log b\rceil$. A sufficiently large $L$ satisfies $b[1+(r-1)b^{-d}]\le c$, and there are also $d=O_n(\log L)$ and $K=L+O_n(1)$. Only $H\le2\gamma_n/L$ needs to be considered below. The rest of the rules already satisfy the required lower bound. For $c<r$, there is always $H>0$. If there is positive mass, $(0,\infty)$ can be divided into a finite number of narrow multiplication intervals, and the maximum-to-minimum ratio in each interval is less than $r/c$. There must be an interval with positive mass where no one wins when all samples are drawn. The zeros can be considered separately.

Let $B=2/(n-1)$, $s=(n-2)/2$, $\xi=(4dBH)^{1/n}<1$. Take $1-\xi$ percentile $z$, so that $\Pr(X>z)\le\xi\le\Pr(X\ge z)$. If $z=0$, the event with zero total loss is given as $H\ge(r/n)(1-\xi)^n$, which contradicts the above small loss range. Let $t_i=1-b^{-i}$, $T_i=\Pr(X\ge t_i z)$, $a_i=T_i-T_{i+1}$. There are $T_0=1$, $T_i\ge\xi$. If both values fall within $[t_i z,t_{i+1}z)$, and all other $n-2$ values are at least $t_{i+d}z$, then both low values fail, because

$$
t_i+(r-1)t_{i+d}-ct_{i+1}=\epsilon+b^{-i}[c/b-1-(r-1)b^{-d}]\ge0.
$$

Each $i$ and the low-value positions are mutually exclusive for the corresponding events, hence when written as $w_i=a_iT_{i+d}^{s}$, $\sum_{i\ge0} w_i^2\le BH$ is obtained. Moreover, all samples in $[t_Kz,z]$ fail, due to $r t_K\ge c$. Its mass $q$ satisfies $q^n\le nH/r$, thus $T_K\le \xi+(nH/r)^{1/n}$. Both estimates allow atoms at the percentile points.

<a name="s083-03"></a>

### Summation error

From $\sum a_i^2\le BH/\xi^{2s}$, we obtain $T_i-T_{i+d}\le\sqrt{dBH}/\xi^s=\xi/2$. Thus, $T_i/T_{i+d}\le3/2$. Let $C_s=s(3/2)^{\max(s-1,0)}$. The mean value theorem and Cauchy–Schwarz apply successively.

$$
\sum_{i<K}a_i(T_i^s-T_{i+d}^s)
 \le C_s\,\xi^{-(s+1)}\sum_{j=0}^{d-1}\sum_{i<K} w_iw_{i+j}
 \le C_s\,\xi^{-(s+1)}dBH=O_n(\sqrt{dH}).
$$

Step 1 uses $a_i a_{i+j}T_{i+d}^{s-1}\le w_i w_{i+j}/\xi^{s+1}$. $T_K^{s+1}=O_n(\sqrt{dH})$ is given by the top mass boundary. Compare the upper and lower limits of $\int_{T_K}^1 t^sdt$ to obtain

$$
\sqrt{KBH}\ge\sum_{i<K}w_i\ge\frac2n-O_n(\sqrt{dH}).
$$

By moving terms and substituting the value of $K,d$, we obtain $H\ge\gamma_n/L-O_n(\sqrt{\log L}/L^{3/2})$.

<a name="s083-04"></a>

### Achieve the first term

Take $m=\lceil\log((r-1)/\epsilon)/\log c\rceil=L+O_n(1)$, which satisfies the strict feasibility condition in [Section 82](proof.md#s082). The mass vector and support of this section give $H=H_m=\gamma_n/L+O_n(\log L/L^2)$. The combination of the two proves the result. For $c=r$, any finite $m$ satisfies the threshold condition. Let $m\to\infty$ denote the supremum. If the joint distribution is non-degenerate, two separate intervals with positive mass can be chosen, where the lower interval is narrow enough so that when the two values within it and the remaining $r-1$ values in the upper interval are drawn simultaneously, both low positions fail to be drawn. Specifically, $a<b$ can be chosen as the support point, and the interval radius $\eta>0$ satisfies $a-\eta+(r-1)(b-\eta)>r(a+\eta)$. The degenerate law has no winner under strict comparison. Thus, the supremum at the endpoints cannot be achieved by a single law.

<a name="s084"></a>

## 84. Quantiles and support size near an endpoint

<a name="s084-01"></a>

### Theorem 66

Choose a sequence of common distributions along $c\uparrow r$ such that the loss in [Section 83](proof.md#s083) satisfies $LH\to\gamma_n$. Using $z,b,K,d,\xi$ defined in that section, the following estimate holds uniformly for $0\le j\le K$.

$$
\Pr\{X\ge (1-b^{-j})z\}^{n/2}=1-j/K+o(1).
$$

Therefore, the remaining mass within the geometric interval is determined by $r$. This necessary shape applies to discrete laws with parallel values. There is also a sharp transition in the number of support points. If the integer $m=m(c)$ satisfies $m/L\to\alpha\in(0,\infty]$, then

$$
L\{r/n-S_{r,m}(c)\}\ \longrightarrow\ \gamma_n\max(1,\alpha^{-1}).
$$

If $m=o(L)$, when closely approaching the endpoints, yields a more accurate equation $S_{r,m}(c)=1-C_m$.

<a name="s084-02"></a>

### Proof of the shape

The previous section gives $\sum_{i<K}w_i\to2/n$ and $K\sum_{i<K}w_i^2\le KBH\to4/n^2$, therefore

$$
\sum_{i<K}(w_i-2/(nK))^2=o(1/K).
$$

For any prefix, using Cauchy–Schwarz gives $\sum_{i<j} w_i=2j/(nK)+o(1)$. The error is consistent with $j$. The total error of comparing $a_iT_i^s$ and $w_i$ is $o(1)$. There is also $\max_i a_i^2\le BH/\xi^{2s}\to0$, so the difference between the upper and lower Riemann sums of $[T_j,1]$ is at most the continuous modulus of $t^s$ at the step size $\max_i a_i$. Thus, the same prefix also equals $\int_{T_j}^1t^sdt+o(1)=(2/n)(1-T_j^{n/2})+o(1)$, and the conclusion follows.

<a name="s084-03"></a>

### Support budget

Regardless of $c$, the loss with finite support is at least $H_m$ (here taken as $c\le r$). It is also at least the loss of the unrestricted optimal rule. Taking the opposite, $k=\min(m,\lceil\log((r-1)/(r-c))/\log c\rceil)$: [Section 82](proof.md#s082) accurately implements $H_k$ at point $k$. This can be achieved using $k/L\to\min(\alpha,1)$ and the estimates in [Sections 82](proof.md#s082)–83. In particular, if only the number of support points required for the optimal first term is given, the threshold is $\log_r(1/(r-c))$.

<a name="s085"></a>

## 85. An arithmetic restriction on jump locations

<a name="s085-01"></a>

### Theorem 67

For each $r\ge2$, each jump point of $S_r(c)$ in $(0,r)$ is the spectral radius of a finite directed multigraph, where the out-degree of each vertex is at most $r$. Therefore, the jump points must be algebraic integers, and the modulus of each algebraic conjugate is no larger than it. In particular, all non-integer rational points and all transcendental points are continuous points. A lower bound on the jump magnitude can also yield a finite set of candidate positions. Zaytsev–Bellec’s open problem investigates the structure of jump points and continuous parts. This criterion excludes many positions, and whether the continuous parts are always zero remains to be determined. Section 7 of the open problem [R135](references.md#r135)

<a name="s085-02"></a>

### A threshold for prescribed strict wins

Use $m$ labels with positive values $x_i$, allowing ties. A prescribed win at target label $j$ has the form $cx_j>\sum_i b_i x_i$ with nonnegative integers $b_i$ summing to $r$. Adding a small positive constant to every coordinate preserves any finite family of strict wins, so zeros need not be treated separately. Write $T_j(x)$ for the maximum prescribed right side for label $j$, or zero if there are no requirements. Let $\mathcal B$ consist of matrices obtained by selecting one prescribed row independently at each label, with a zero row for each unconstrained label. Then
$$
\kappa=\max_{B\in\mathcal B}\operatorname{spr}(B),\qquad
\exists x>0,\ T(x)<cx\quad\Longleftrightarrow\quad c>\kappa .
$$
Indeed conjugating $B$ by the diagonal matrix of a feasible $x$ gives row sums strictly below $c$. Conversely add $\eta(\sum x_i)\mathbf1$ to $T$ and normalize by the sum of the output coordinates on the probability simplex. Brouwer's theorem gives a fixed point $x>0$. Choosing maximizing rows at $x$ yields $(B+\eta\mathbf1\mathbf1^\top)x=s_\eta x$ for the normalizing factor $s_\eta$, which equals the spectral radius by positivity. Continuity and finiteness give $s_\eta<c$ for small $\eta>0$ if $c>\kappa$. Compare [Blondel and Nesterov](references.md#r136).

Every nonzero row has sum $r$. If $\kappa<r$, at least one target must be unconstrained, since otherwise the all-ones vector gives eigenvalue $r$. In a maximizing matrix delete every zero row and its corresponding column. Ordering those indices last shows by block triangularity that this preserves every nonzero eigenvalue. The resulting square matrix has order at most $m-1$ and every row sum is at most $r$. Conversely take any nonnegative integral matrix with those row-sum bounds. Append a sink with zero row and fill each old row to sum $r$ in the new column. Prescribe one win per old row. The resulting threshold is exactly the old spectral radius. This is a characterization of finite feasibility, not a sufficiency statement for jumps of the optimized probability.

<a name="s085-03"></a>

### Transfer the finite criterion to any probability law

Let $U_m(c)$ be the maximum winning probability on $m$ equally weighted labels. All subsets of wins can be traversed to determine feasibility with $c>\kappa$, and the maximum number of simultaneously feasible ordered label tuples is then divided by $m^n$. This yields a finite left continuous step function. At $m\ge n$, write $a_m=m(m-1)\cdots(m-n+1)/m^n$. The uniform estimate is

$$
U_m(c)\le S_r(c)\le U_m(c)/a_m,\qquad 0\le S_r(c)-U_m(c)\le1-a_m\le\binom n2/m.
$$

In fact, draw $m$ independent samples from any common distribution to form an equally weighted empirical distribution, and then draw $n$ samples from the labels. The probability contribution of an event where all labels are different is exactly $a_m$ times the original winning probability, and the remaining contributions are non-negative. At least one sample configuration meets the expected lower bound. This finite sampling principle has precedents in the general theory presented by Bellec–Fritz. With the spectral radius criterion, this gives a finite algorithm for $S_r(c)$ of any algebraic $c>0$ that includes explicit error terms. The Bellec–Fritz finite sampling bound [R137](references.md#r137)

Uniform convergence implies $S_r$ left continuity. If $c_0$ has a right jump $J>0$, then take $1-a_m<J$. If $U_m$ has no jump at that point, a common value is taken over a small interval on both sides, which contradicts the above consistent error condition. Therefore, the jump point must be the spectral radius of a graph of order at most $m$. The characteristic polynomial of such a non-negative integer matrix is an integral-coefficient monic polynomial, and every algebraic conjugate is an eigenvalue of the matrix. This restriction follows accordingly. This conclusion also gives an upper bound on the degree and the enumerable graph order depending on $J$.

<a name="s085-04"></a>

### A modulus of continuity at nonintegral rational points

Write the simplest non-integer rational numbers $c_0=p/q\in(0,r)$. For any characteristic polynomial $D$ of a candidate matrix of order $m$, there exists $|D(c_0)|\ge q^{-m}$. The modulus of all roots is at most $r$, hence each candidate root $\alpha$ has distance at least $q^{-m}(c_0+r)^{-(m-1)}$ from $c_0$. Within this radius, $U_m$ remains constant, and the total increase of $S_r$ is at most $1-a_m$. Let $m$ be a sufficiently small positive multiple of $\log(1/h)$, then $S_r(c_0+h)-S_r(c_0-h)=O_{n,c_0}(1/\log(1/h))$ is obtained.

<a name="s092"></a>

## 92. Sources on jumps, permanents and graph covers

<a name="s092-01"></a>

### Extremal probabilities for independent copies

Bellec–Fritz proposed general linear inequalities and developed finite sampling methods. Zaytsev–Bellec obtained the exact value for three summands at $c=2$, and identified a series of jumps and plateaus for two summands. Wu and Peng obtained the logarithmic endpoint coefficient $4/9$ for $r=2$. Their paper describes the use of geometric bands and staircase supports, documents Codex assistance and distinguishes the scope of human review from Lean verification. For the restricted problem see [Wu and Peng, Theorems 3 and 4 and Corollaries 6 and 7](https://doi.org/10.5281/zenodo.24710718). [Sections 82](proof.md#s082)–85 start from these origins, provide the general $r$ coefficients, near-extreme shape, and transition to the number of supports, and constrain the jump positions using the spectral radii of the row selections. The logarithmic correction for the recursive finite support mass and the second term of the unrestricted optimal value are different problems. We do not determine the unrestricted second term, whether the whole variation consists of jumps, or which candidate spectral radii produce jumps. Bellec–Fritz [R141](references.md#r141), Zaytsev–Bellec [R135](references.md#r135), and Wu–Peng’s original manuscripts along with the preliminary literature list [R134](references.md#r134)

<a name="s092-02"></a>

### Gyires and permanent

Wang–Zhu’s paper used Gemini research and Codex review to report results on near-uniform matrices and the mixing of five to six permutation matrices. McBee’s December paper reports complete certificates for general fourth-order structures and several theorems of arbitrary order, while Ozols’s public record contains a fourth-order proof. The separate permanent comparison includes reflected rank-two families and all rank-two matrices through order twenty. Beyond rank two, even $\operatorname{per}(A^2)\le\operatorname{per}A$ itself will fail. Van Name's fourth-order symmetric example is

$$
A=\tfrac12\begin{pmatrix}1&0&1&0\\0&0&1&1\\1&1&0&0\\0&1&0&1\end{pmatrix},\qquad
\operatorname{rank}A=3,\quad \operatorname{per}A=1/8,\quad \operatorname{per}(A^2)=9/64.
$$

This is an example against a stronger proposition. Gyires' original formula is given in Section 77. For the one-sided comparison, see the order and spectral hypotheses in [study 016](https://github.com/yangyangguang1991-tech/inequality-problems-01/tree/v1.0.0/entries/PC-IP-01-016). Background sources include the Gyires problem [R98](references.md#r98), Wang–Zhu [R99](references.md#r99), McBee [R102](references.md#r102), Ozols' code [R101](references.md#r101), and the original counterexample provided by Van Name [R142](references.md#r142)

<a name="s092-03"></a>

### Poisson approximation

The [Evidence Press question](references.md#r112) asks about the square-root order. [Baillon, Cominetti and Vaisman](references.md#r113) established the sharp normalized point-mass bound for sums of independent Bernoulli variables. [Study 017, Sections 89 and 90](https://github.com/yangyangguang1991-tech/inequality-problems-01/blob/v1.0.0/entries/PC-IP-01-017/proof.md#s089) study the displacement from the nearest integer, the finite-mean correction and the endpoint slope at a fixed relative deficit. The [density-ratio paper](https://github.com/yangyangguang1991-tech/inequality-problems-01/tree/v1.0.0/entries/PC-IP-01-017) gives an analytic proof of the sharp coefficient and a separate computer-assisted proof.

<a name="s092-04"></a>

### Mathematical Physics

The graph-cover comparison in [Study 019, Section 91](https://github.com/yangyangguang1991-tech/inequality-problems-01/blob/v1.0.0/entries/PC-IP-01-019/proof.md#s091) concerns zeros of a ferromagnetic partition function. It develops the cyclic comparison of [Watanabe](references.md#r143). The extremal probabilities for independent sums in this article do not use a graph-cover hypothesis.

<a name="s092-05"></a>

### Strict inequalities at a threshold

A strict event omits all atoms on the boundary. Under a one-sided change that enlarges the event, some or all of that mass may enter. The direction of the change matters when taking limits.

<a name="s093"></a>

## 93. An extremal reduction on finite partially ordered sets

<a name="s093-00"></a>

Let $r\ge2$, $n=r+1$, and $X_0,\ldots,X_r$ be non-negative independent and identically distributed variables. Use $S_r(c)=\sup\Pr(\sum_{j=1}^r X_j<cX_0)$ from [Section 82](proof.md#s082). [Sections 93](proof.md#s093)–95 allow any common distribution. [Sections 96](proof.md#s096)–100 require the common distribution to be supported within the positive interval, and the ratio of the maximum and minimum values is constrained. [Sections 101](proof.md#s101)–102 limit only the number of values. The jumping points for each of the three extreme value problems need to be proven separately. Bellec–Fritz [R141](references.md#r141), Zaytsev–Bellec problems 7.1–7.3 [R135](references.md#r135)

<a name="s093-01"></a>

### Theorem 74

On a finite partial order set, the masses of the points are $p_x$, with a total sum of 1. Let $L_x$ be the total mass strictly less than $x$, $I_x$ be the total mass incomparable with $x$, and it is also agreed that $I_x$ is included in $p_x$. For any non-negative $b_0,\ldots,b_r$, define

$$
G(p)=\sum_x p_x\sum_{j=0}^r b_j I_x^j L_x^{\,r-j}.
$$

The zero power is defined as 1. There exists a chain and a mass distribution on it such that $G$ is at least the same as before, and the number of points used is at most the original number of points. When the partial order and mass are relaxed and the limit is at most $m$ points, the exact maximum value is $D_m$. Set $h(u)=\sum_j b_j u^{j+1}(1-u)^{r-j}$. The initial value and recursion are

$$
D_m=\max_{0\le u\le1}\{h(u)+(1-u)^nD_{m-1}\}\quad(m\ge2),\qquad D_1=h(1).
$$

When the number of elements is unlimited, the supremum is $\sup_{0<u\le1} h(u)/(1-(1-u)^n)$, which also includes the limit of $u\downarrow0$.

<a name="s093-02"></a>

### Proof

Remove the zero mass point. Fix the total mass of all maximal elements, and only change their distribution. No maximal element is strictly less than any point, so all $L_x$ remain unchanged. For the maximal element $x$, $I_x$ contains the mass of all maximal elements and also remains unchanged. Thus, its contribution is linear with respect to this distribution. For all remaining points, $p_x$ is fixed, and $I_x$ is a non-negative affine function of the distribution. All coefficients are non-negative, and $I_x^j$ is a convex function. The total sum at a vertex of the partition simplex remains at least equal to its original value. Concentrate the mass at this maximum element and remove the remaining maximum elements. Sometimes, removal may reveal new maximum elements. In such cases, concentrate again. At least one positive mass point is reduced each time. Eventually, if there is only one maximum element, it is strictly greater than all the other points. After fixing its mass $u$, its contribution is $h(u)$, and the remaining contributions are $G$ multiplied by $(1-u)^n$. By recursion, a chain and the above finite-point formula are obtained. For the upper bound on an infinite number of points, $h(u)\le D[1-(1-u)^n]$ is applied layer by layer and canceled out, where $D$ is the supremum of the given ratio. For any fixed $u>0$, let the mass of each layer be $u(1-u)^k$ from top to bottom. When truncating, the remaining mass is placed in the last layer. As the number of layers increases, a reverse boundary is obtained.

For strictly probabilistic events, the transition from a finite law to any Borel law can directly utilize the empirical distribution bound in [Section 85](proof.md#s085). If $m$ samples are drawn from any law and then $n$ draws are performed with equal probability and returned to the population, the expected winning rate is at least $(m)_n/m^n$ times the original winning rate. Therefore, it is sufficient to prove only the upper bound for all finite laws. When the finite support includes 0, adding the same sufficiently small positive number to each value can preserve all original strictly winning outcomes. This also indicates that when the ratios on the positive side are ordered, the entire distribution in the original problem is covered.

<a name="s094"></a>

## 94. The first plateau and two jump points

<a name="s094-01"></a>

### Theorem 75

At $0<c\le1$, $S_r(c)=1/n$. Over the entire interval $1<c\le\sqrt2$,

$$
S_r(c)=P_r=\max_{t>0}\frac{t(1+rt)}{(1+t)^n-1}>\frac1n.
$$

The maximum point $t_r$ is unique. Therefore, $1$ and $\sqrt2$ are the first two jump points for every $r\ge2$. The right jump at $\sqrt2$ satisfies

$$
S_r(\sqrt2+)-P_r\ \ge\ \frac4{27}\binom r2\frac{t_r^3}{(1+t_r)^n-1}>0.
$$

When the number of values is limited to at most $m$, the complete optimal value within the platform interval is given by $D_m$ in Theorem 74, with $b_0=1,\ b_1=r$ taken, and all other coefficients being zero. The existing manuscripts have respectively obtained the corresponding platforms for $r=2,3$. Here, the same partial order proof is used to handle any order and finite support constraints. The binary original theorem [R146](references.md#r146) and the three-term original theorem [R147](references.md#r147)

<a name="s094-02"></a>

### Upper bound and equilibrium construction

On the positive support, $y\prec x$ holds if and only if $cy\le x$. By $c>1$, this is a strict partial order. To win a game, the values of each opponent must be strictly less than $cx$. If two opponents are not comparable to the target $x$, each exceeds $x/c$, so their sum exceeds $2x/c\ge cx$. Therefore, the conditional win probability is at most $L_x^r+rI_xL_x^{r-1}$. Theorem 74 provides an upper bound. On a chain, arranging the value of layer $k$ as $\rho^k$, $0<\rho<\min(1/c,(c-1)/r)$. The goal is to win when it is exactly in the top non-empty layer and there is at most one opponent at the same level. Otherwise, the player loses. Thus, the mass vector on any chain exactly achieves the above upper bound. Let $t=u/(1-u)$ to obtain the listed formula. Write $D(t)=((1+t)^n-1)/t$. The derivative has the sign of $rD-(1+rt)D'$. This expression decreases strictly from $rn-\binom n2>0$ to negative values because its derivative is $-(1+rt)D''<0$. The maximum is unique and exceeds the limit at $t=0$. For $0<c\le1$ only a unique sample maximum can win, giving the upper bound $1/n$. For the reverse inequality take arbitrarily many equally likely values with successive ratios greater than $r/c$. The tie probability tends to zero.

<a name="s094-03"></a>

### Why does the right end actually increase?

Given $c>\sqrt2$, take $1<s<c$ and $2<cs$. Replace each original layer by a pair of values from $1,s$, and then scale each layer by the same small ratio. The mass distribution for each layer is $2/3,1/3$. The wins of the original layers can still be retained, as there is a strict margin of $c-s>0$ when there is at most one opponent in the same layer. When the target is $s$, and exactly two opponents take 1 in this layer, while all other opponents are in the lower layer, the result is a win. The remaining value is $cs-2>0$. The maximum value of each lower layer can be made sufficiently small in general. The relative mass of a single layer is taken as $u=t_r/(1+t_r)$. By summing the probabilities of new events across layers, a strict lower bound is obtained. The distance between $c$ and $\sqrt2$ only affects the support intervals. No change in mass is required.

As a test for the order, $nP_r\to\max_{x\ge0}x(1+x)/(e^x-1)$, extends continuously to 1 at 0. Substituting $t=x/n$, there is uniform convergence on the bounded $x$. When $x$ is large, the cubic term in the denominator $(1+x/n)^n-1$ yields a uniform upper bound on $O(1/x)$, thus the supremum and limit can be interchanged.

<a name="s094-04"></a>

### Rate of approximation to the plateau with finite support

Write $u_*=t_r/(1+t_r)$ and $\lambda_r=(1-u_*)^n$. Place mass $u_*(1-u_*)^j$ at value $\rho^j$ ( $j=0,1,\ldots$, $\rho$ as above), which attains the plateau value with countably infinite support. No finite number of points can reach it. More precisely, there exists $K_r\in(0,\infty)$ such that $P_r-D_m\sim K_r\lambda_r^m$. To prove this, let $d_m=P_r-D_m$ and $k(u)=P_r-h(u)-P_r(1-u)^n$. $k\ge0$, with $0,u_*$ being zero, and $k(1)=P_r>0$. The recurrence relation for Theorem 74 is rewritten as

$$
d_m=\min_{0\le u\le1}\{k(u)+(1-u)^n d_{m-1}\},\qquad d_1=P_r.
$$

Testing the objective at the positive zero of the first summand gives $0<d_m\le\lambda_r d_{m-1}$. Positivity follows by induction since the two terms cannot vanish together. Every minimizer satisfies $u\ge u_*$ because going below that point strictly increases the second summand. At $t_r$ the derivative numerator vanishes with strictly negative derivative and the denominator is positive. Thus the smooth ratio has strictly negative second derivative there. The change from mass to odds has positive derivative. Multiplying the difference between the maximum and the ratio by the positive factor one minus the probability of missing the layer preserves strict quadratic growth. Hence $k''(u_*)>0$. As $d_{m-1}\to0$, the minimizers approach the sole zero on the restricted interval, $u_*$. The stationary equation gives $u=u_*+O_r(d_{m-1})$. Substituting back yields $d_m=\lambda_r d_{m-1}+O_r(d_{m-1}^2)$. Due to $\sum_m d_m<\infty$, the infinite product of the adjacent ratio $d_m/(\lambda_r d_{m-1})$ converges to a positive number, which yields the stated equivalence.

<a name="s095"></a>

## 95. Positive weights and a majority condition

<a name="s095-01"></a>

### Theorem 76

Let $a_i>0$, normalize them to the unit of minimum weight to get $\min_i a_i=1$, and divide the threshold $c$ by the same unit. Denote it as $S_{\boldsymbol a}(c)=\sup\Pr(\sum a_iX_i<cX_0)$. Define $s>0$ accordingly.

$$
b_j(s)=\#\{J\subseteq\{1,\ldots,r\}: |J|=j,\ \sum_{i\in J}a_i<s\},\qquad
B(s)=\sup_{t>0}\frac{\sum_{j=0}^r b_j(s)t^{j+1}}{(1+t)^n-1}.
$$

For $c>1$, there is $B(c)\le S_{\boldsymbol a}(c)\le B(c^2)$. If there is no weight subset sum in $[c,c^2)$, then there is an exact equality $S_{\boldsymbol a}(c)=B(c)$.

<a name="s095-02"></a>

### Proof

Take the ratio partial order of [Section 94](proof.md#s094). There is no larger opponent in victory. Let $J$ be the set of opponent labels that are incomparable with the target $x$. Each such value is strictly greater than $x/c$, so the sum of their weights must be strictly less than $c^2$. Summing over all allowed $J$, Theorem 74 provides an upper bound. The game is played by arranging the distributions in geometric layers with sufficient spacing, where the target is on the top layer and the sum of weights of opponents in the same layer is strictly less than $c$. There are only a limited number of allowed subsets. Thus, a common ratio between layers for all strict residuals can be chosen, and the mass of the geometric layers is taken, yielding an lower bound. The case with $t\to\infty$ includes the limit of the single-layer degradation law.

Let the minimum weight occur $h$ times, and $b>1$ be the smallest subset sum strictly greater than 1. Then the exact value at $1<c\le\sqrt b$ is $\sup_{t>0}(1+ht)/D(t)$, and $D$ is described in [Section 94](proof.md#s094). The proof of the unique maximum at $0<c\le1$ remains $1/n$. The inter-layer ratio can exceed $\sum a_i/c$ to achieve approximation. Since $hD-(1+ht)D'$ strictly decreases on the positive half-axis, its value at the zero point is $n(h-r/2)$. Therefore, $c=1$ has a right jump if and only if the number of occurrences of the minimum weight strictly exceeds half. When exactly half occur, the supremum remains $1/n$. This condition indicates that even if new optimal outcomes occur on a finite support, the optimal success probability may remain unchanged.

When $h>r/2$ and $\sqrt b$ are also right jumps. Take a non-empty subset $J$ of the weight sum $b$, and set it to $s<c,\ b<cs$ in the dual value layer of [Section 94](proof.md#s094). The original layer rule only requires retaining the empty set and a minimum weight opponent. All these wins still have positive surplus. Let the target take $s$, and all opponents in $J$ take the low value 1 of this layer. The rest are in the lower layers. Thus, a new event with a fixed positive probability is introduced. Here, the two relative masses and the optimal $t$ remain fixed, so a strict increment of the right limit is obtained.

<a name="s096"></a>

## 96. Finite evaluation under a ratio constraint

<a name="s096-00"></a>

Write $A=\sum_{i=1}^r a_i,\ a=\min_i a_i>0$, and retain the original units in this section. Let $R>1$, and define $\beta_{\boldsymbol a}(c;R)$ as the supremum of $\sum_i a_iX_i<cX_0$ over the common distribution supported by $[1,R]$. Due to homogeneity, this is equivalent to restricting the maximum-minimum ratio of the positive support to at most $R$. Define the critical threshold

$$
C_R=a+\frac{A-a}{R}.
$$

<a name="s096-01"></a>

### Theorem 77

For each $0<c<C_R$, starting from the point $1$, repeatedly add numbers that are strictly less than $R$ until the set no longer increases.

$$
\Phi_c(y_1,\ldots,y_r)=\frac1c\sum_{i=1}^r a_i y_i.
$$

This process must be finite, and the resulting set is denoted as $E$. Thus

$$
\beta_{\boldsymbol a}(c;R)=\max_{p\in\Delta_E}
 \sum_{z,y_1,\ldots,y_r\in E}\mathbf1_{\{\sum a_i y_i\le c z\}}\ p_z\prod_i p_{y_i}.
$$

On the right side, weak comparisons must be used, while a strict upper bound $R$ is required when $E$ is included. Performing a small affine expansion on the values in $E$ yields an optimal finite distribution for the original strict problem. It is also true that the support diameter must be strictly less than $R$.

<a name="s096-02"></a>

### Causes of finiteness

Let $u=\max_i y_i$, then $\sum a_i y_i\ge a u+(A-a)$. On $1\le u\le R$, the minimum value of $(a-c)u+A-a$ is strictly positive. Each newly generated value is at least one fixed positive number greater than its maximum input. Therefore, the depth of the generation tree has a unified upper bound, and each vertex has only $r$ ordered subnodes. A unified depth bound can be adopted when the parameter $c$ falls within a tight interval below the critical value. This also holds for $R(c)>1$, which varies continuously with $c$, as long as the entire paragraph strictly satisfies $c<C_{R(c)}$.

<a name="s096-03"></a>

### Feasibility in two directions

For any finite support law, record all its strict wins. Treat each requirement as a constraint that maps from $r$ opponents to the target value. The target is strictly greater than each input, hence there are no directed cycles. In increasing order of values, assign the minimum feasible value $t_j$ to each label, i.e., take 1 and the maximum value on $\Phi_c$ of the assigned values to the right of all specified wins. Inductively, $t_j\le x_j$ is assigned, and non-leaf labels also have $t_j<x_j\le R$. Each $t_j$ belongs to $E$. By combining equal-value masses, the original wins become weak wins in the table. Any Borel law can then be approximated by the empirical distribution limit. Conversely, all $t\in E$ are replaced by $(1+\eta)t-\eta$, where $\eta>0$ is sufficiently small yet still contains $1\le(1+\eta)t-\eta<R$. The residual for each weak win becomes $1+\eta$ times the original residual plus $\eta(A-c)>0$, thus all conditions are strictly satisfied. The finite probability simplex is compact, and the maximum value in the formula can be reached.

<a name="s096-04"></a>

### Stairs and candidate positions

When $R$ is fixed, or $R=R(c)$ continuously and monotonically increases, there are only a finite number of jumps within any compact subinterval that satisfies the above strict subcritical conditions. Otherwise, the interval is piecewise constant. To capture all its boundaries, an upper bound $M$ is imposed on the number of points satisfying the optimal rule using a unified finite tree depth bound and the number of node types on this segment. A subset of strict winning configurations with $M$ labels that must hold simultaneously is enumerated. Constraints involving directed cycles are impossible to satisfy. When there is no cycle, the minimum value is taken along the topological order. The minimum value for non-leaf trees is the maximum root value of finite trees. All minimum values are strictly less than $R$ if and only if the configuration is feasible. The sufficiency remains the aforementioned affine extension. It is possible to retain only the feasible candidates with a depth within a unified limit, or directly use $M$ to restrict the depth of the cycle-free constraints. The root value of each non-leaf tree is $\sum_{d\ge1} b_d c^{-d}$, where $b_d\ge0$ is the sum of the weight products along the leaf paths at depth $d$. It is strictly decreasing for $c$, so its feasibility can only change when the root value equals $R(c)$. The maximum value of the probability polynomial on the fixed feasible family is independent of $c$. For algebraic inputs, the above finite table, algebraic root isolation, and real algebraic optimization on compact simplex also provide an exact evaluation algorithm.

<a name="s097"></a>

## 97. Infinitely many jumps and failure of attainment

<a name="s097-01"></a>

### Theorem 78

For any $r\ge2$, positive weights, and fixed $R>1$, $\beta_{\boldsymbol a}(c;R)$ has infinitely many actual right jumps in each left neighborhood of $C_R$. They have no convergence points within $(0,C_R)$. In $c=C_R$, no finite support law can reach the supremum. The same conclusion applies to the bandwidth $R(c)=c/a$ that increases with the coefficient, and its natural domain is $c>a$. Here the critical point $C$ satisfies

$$
C=\frac{a+\sqrt{4aA-3a^2}}2.
$$

In both cases, the bandwidth allows a strict upper bound. For two equal-weight cases, $R(c)=c$, this corresponds to the single-scale problem in Zaytsev–Bellec Section 7.3, with the critical point being the golden ratio. [Wu and Peng, Theorem 4](references.md#r277) give the jump set in this case. For the definition see [R148](references.md#r148). The results and support conditions are compared in [Section 103](proof.md#s103).

<a name="s097-02"></a>

### Strictly improve any finite law at the critical point

The critical value is less than $A$, and a point mass gives zero probability of success. For $C_R R=aR+A-a>A$, therefore, a positive mass at both endpoints results in a positive probability of success. For any non-degenerate finite rule, its minimum and maximum values are linearly mapped to 1 and $R$. This transformation is of the form $t\mapsto ut+v$, where $u>0$ and $v\le0$ apply, since the original maximum-minimum ratio is at most $R$. Thus, all original strict wins are preserved. Let the endpoint mass be $p_1,p_R>0$. Transfer half of the mass at the highest point to $R-\eta$, and keep the rest unchanged. A finite number of original strict wins are all preserved under a sufficiently small $\eta>0$. Another target is set as $R$. An opponent with a weight of $a$ takes $R-\eta$, while the remaining opponents take 1. Originally, this labeled event was just equal. Now, the opponent wins strictly, with a gain of at least $p_R^2p_1^{r-1}/4$. If the interval bandwidth is required, gently press the support back into the interior, preserving these limited strictly winning outcomes. Thus, each finite law can be strictly improved.

The winning probability is continuous to the left at the critical point. For any finite law approaching the upper bound, first slightly push the support into the interior of the interval, then move the coefficient closer to the critical value from the left. All original strict wins can be preserved. The empirical distribution approximation covers any such law. By adjusting the moving bandwidth, the same approach applies to slightly smaller $R(c)$ regions as well. If a critical left-neighbor region contains only a finite number of jumps, Theorem 77 provides a constant-value interval that terminates at the critical point. Select a sub-critical coefficient within this interval, and adopt the finite optimal rule, which maintains at least the same winning rate up to the critical point. Left continuity forces it to reach an upper bound there, which contradicts endpoint splitting. The critical values of the two models are obtained respectively by $c=C_R$ and $c=C_{c/a}$.

<a name="s097-03"></a>

### The first two jumps of the fixed bandwidth can also be accurately located

Its positions are $c_1=A/R$ and $c_2=[A-a+\sqrt{(A-a)^2+4aAR}]/(2R)$. $c\le c_1$ has no wins, and the exact value at $c_1<c\le c_2$ is $r^r/(r+1)^{r+1}$. In fact, the win target must exceed $A/c$, and each opponent must be less than $1+(cR-A)/a$. Within these intervals, the two values do not intersect. If the mass of all potential opponents is $p$, the probability of victory is at most $p^r(1-p)$. By allocating $r/(r+1)$ and $1/(r+1)$ at the two endpoints, the maximum value can be achieved. $c_2$ represents the positions where the two intervals touch exactly, and $A/R<c_2<A$... Since $Rc^2-(A-a)c-aA$ is negative at $A/R$ and positive at $A$. After just passing $c_2$, choose $1<z<R$ to achieve $A/c<z<1+(cR-A)/a$. Transfer half of the original highest point's mass to $z$. All original wins are retained. Additionally, the highest goal, a opponent with the minimum weight in $z$, and the remaining opponents all win with a fixed positive probability event at 1, thus the second jump point also has a strictly positive jump amplitude.

<a name="s098"></a>

## 98. Steps before the first accumulation point

<a name="s098-00"></a>

The weight of this section is equal to 1. Let $\beta_r(c)=\beta_{\mathbf1}(c;c)$, $1<c<r$, and $C=(1+\sqrt{4r-3})/2$ be denoted. Define

$$
A_0(c)=1,\qquad A_{j+1}(c)=\frac{A_j(c)+r-1}{c}.
$$

Let $c_j$ be the root of $A_j(c)=c$ at $(1,C)$, $j\ge1$. There are $c_1=\sqrt r$, $c_j\uparrow C$, and

$$
c_j^j(c_j^2-c_j-r+1)=c_j-r,\qquad
 C-c_j\sim\frac{r-C}{2C-1}\,C^{-j}.
$$

<a name="s098-01"></a>

### Theorem 79

If $r\ge3$ and $\beta_r$ at all the jump points in $(1,C)$ are exactly as described in $c_j$. Given $c<C$, let $m=\#\{j\ge1:A_j(c)<c\}$. The number of layers at the jump points must be smaller. $m=0$ at $\beta_r(c)=0$. $m\ge1$ at

$$
\beta_r(c)=B_m=\max_{t\ge0}\frac{t(1+d_m t)}{(1+t)^{r+1}},\qquad
d_m=\frac r2(1-1/m).
$$

The maximum point is the only positive root of $1+(2d_m-r)t-(r-1)d_m t^2=0$, and $m=1$ corresponds to $1/r$. Therefore, the height of each segment can at most require a square root. Let $t_*=\sqrt{2/[r(r-1)]}$ and $D_r=\tfrac r2t_*^2/(1+t_*)^{r+1}$ be considered. The critical value $\beta_r(C)$ is equal to replacing $d_m$ with $r/2$, taking $t$ as the value of $t_*$, and

$$
\beta_r(C)-B_m=D_r/m+O_r(m^{-2}),\qquad m^2(B_{m+1}-B_m)\longrightarrow D_r.
$$

<a name="s098-02"></a>

### Proof

Except for the lowest point 1, a tree value is at least $A_1=r/c$. If a win involves two non-lowest opponents, the sum is at least $r-2+2r/c$. At $c\le C$ and $r\ge3$, this value is at least $c^2$. Only at $C$ needs to be checked, and the condition becomes $r+1\ge2C$. At $r=3$, the value is equalized. Since the tree value must be strictly less than $c$, the above opponent combination cannot reach a weak win scenario in Theorem 77. Therefore, the tree table has only $1,A_1,\ldots,A_m$. When $c<C$, the fixed point of the iteration function $(r-1)/(c-1)>c$ occurs, and $A_j$ strictly increases with $j$ until this fixed point. Each $A_j(c)$ strictly decreases with $c$, and $A_j(C)<C$. Therefore, each threshold exists and is unique. Solving the linear recurrence yields the equation for $c_j$. This equation is also given by $C-c_j=O(c_1^{-j})$, hence $(C/c_j)^j\to1$. Taking another limit gives the equivalent expression.

The mass at the lowest point is $p$. The masses of the remaining layers are $p_i$. The total is $s=1-p$. All opponents take value 1, and the contribution of the target in the upper layer is $p^r s$. When there is exactly one opponent in the upper layer, the target only needs to be in a layer higher than it, with a contribution of exactly $\tfrac r2 p^{r-1}(s^2-\sum p_i^2)$. Therefore, when $p$ is fixed, the equal distribution of the upper layer masses accurately achieves the maximum value. Taking $t=s/p$ yields the formula in the theorem. An additional layer strictly reduces the square sum of the upper and middle masses in the optimal configuration, thereby causing a true jump at each threshold. The maximum point is obtained through differentiation and varies smoothly with $d$ within the $d=r/2$ neighborhood. If $B(d)$ represents the corresponding maximum value, then $B'(d)=t(d)^2/(1+t(d))^{r+1}$. At $d=r/2$, a Taylor expansion is used, and the mean value theorem is applied to the adjacent $d_m$, yielding two asymptotic expressions.

<a name="s099"></a>

## 99. Two summands below the golden ratio

<a name="s099-00"></a>

Let $\varphi=(1+\sqrt5)/2$, $1<c<\varphi$. Let $T(x)=(1+x)/c$, $A_j=T^j(1)$. Then let $H_0=4/c^2$, $H_j=T^j(H_0)$. Define $m=\#\{j\ge1:A_j<c\}$ and $b=\#\{j\ge0:H_j<c\}$. When $m\ge1$, set $e=m-1-b$. Until the second sequence enters the interval, $b=0$. Give a class of size zero total mass zero and omit its quotient below.

<a name="s099-01"></a>

### Theorem 80

If $m=0$, $\beta_2(c)=0$. If $m\ge1$, maximize the following polynomial over nonnegative masses with sum one.

$$
\beta_2(c)=\max_{p+q+u+w=1}
 \left\{p(1-p)-p\!\left(q^2+\frac{u^2}{e}+\frac{w^2}{b}\right)+q^2w\right\}.
$$

Write $p,q$ for the masses at the lowest point and the first upper level. Let $u,w$ be the total masses on the remaining ordinary and reward levels. Within each class the mass is distributed uniformly. Each plateau height is computable using an equation of degree at most two if $b=0$, or a polynomial of degree at most six with a unique root in the stated interval if $b>0$. All jump points are roots of $A_j(c)=c$ ($j\ge1$) and roots of $H_j(c)=c$ ($j\ge0$). The two sequences of thresholds increase to $\varphi$. Zaytsev and Bellec constructed the two families. Wu and Peng proved that they exhaust the one-scale jumps and identified the increments as differences of successive maxima. We derive the same classification below and give a polynomial evaluation of each plateau. The prior constructions of steps and branch steps are [R149](references.md#r149).

<a name="s099-02"></a>

### Two branches of the tree table

The smallest value above one is $A_1=2/c$ and the next value is at least $A_2=(1+2/c)/c$. Since $A_1+A_2=3/c+2/c^2>c^2$ for $1<c<\varphi$ (equality at $\varphi$), the only pair of inputs strictly above one that can produce an output below $c$ is $(A_1,A_1)$. This gives $H_0$. Every other new value comes from applying $T$ to an earlier value. Hence the table consists of one and the two interlacing sequences, with

$$
H_0-A_3=(c-1)(2-c)/c^3>0,\qquad
A_4-H_0=(c-2)(c^2-c-1)/c^4>0,
$$

and $T$ is strictly increasing. Thus $A_{j+3}<H_j<A_{j+4}$. If $H_j<c$ then $A_{j+3}<c$, and all preceding $H_i$ also lie below $c$ since $T(c)>c$. Hence every prerequisite is present. As a function of $c$, each $H_j$ is strictly decreasing. Its threshold lies strictly between the thresholds for $A_{j+3}$ and $A_{j+4}$, so these thresholds also converge to $\varphi$.

<a name="s099-03"></a>

### Why can only one chain be retained

On positions above the minimum put $y\prec z$ if $T(y)\le z$. This is a strict partial order because $T$ is increasing and $T(y)>y$ throughout the admissible interval. A pair of opponents $(1,y)$ scores precisely against targets above $y$ in this order in the compressed table. Two opponents at $A_1$ also score against any target at least $H_0$. Fix $p,q$. Transfer mass between two incomparable occupied positions other than $A_1$. The objective is affine along this transfer because it contains neither their product nor either square, and the reward is linear in their masses. Move to the better endpoint. Iteration leaves a chain, to which $A_1$ may be adjoined as its first member. For such a chain, the score involving a single lowest opponent is $p[(1-p)^2-\sum_{j\ge1}p_j^2]$, the score involving two lowest opponents is $p^2(1-p)$, and additionally $q^2w$ is added.

The non-lowest positions of the chain are at most $m$, because at least one $T$ is applied each time starting from $A_1$. The rewarding positions are at most $b$, because the first one is at least $H_0$. These two upper bounds can be achieved simultaneously. If $b=0$, use the full $A$ chain. When there are rewarding positions, $b$ equals $m-3$ or $m-2$. The former takes $A_1,\ldots,A_m$, where $A_4,\ldots,A_m$ receives a reward. The latter takes $A_1,A_2,H_0,\ldots,H_{b-1}$, since $T(A_2)=A_3<H_0$. Any shorter chain can incorporate mass into this chain, and additional reward positions can also accommodate the mass of ordinary positions. The formula is obtained using the square sum inequality within the group.

<a name="s099-04"></a>

### All candidates are actual jump points

For $m\ge2$ the optimal value is strictly greater than $4/27$. For example, on the reward-free chain in $m=2$, taking $p=1/\sqrt3$ and dividing the two upper levels equally yields $1/(3\sqrt3)$. Thus, in the optimal configuration, $p>0$, since $p=0$ reaches at most $\max q^2(1-q)=4/27$. Similarly, $p<1$. If $q=0$, a small mass is emitted from a positively massive upper layer into an empty $A_1$, the sum of squared masses strictly decreases. Thus $q>0$. If all the remaining upper layers are empty and $m\ge2$, a small portion is emitted from $q$, which also improves the situation. Even when there is a rewarding position, there must be positive mass. By transferring a part of the ordinary mass to the rewarding position, this can be observed.

It remains to show $u>0$ when $e,b\ge1$. If $u=0$, denote $w=1-p-q>0$, then $q^2\ge2p w/b$. Otherwise, a small amount of points can be gained by distributing from the reward positions to empty ordinary positions. The original value obtained by exchanging the lowest and the first upper layer mass minus the value after exchange is $(p-q)[pq+w^2-\sum_{\rm  reward }p_j^2]$, hence $p\ge q$. Within $u=0$, $p,q,w$ are all positive. Derivative with respect to $p,q$ is

$$
2(1-2p)q-3q^2+2p w/b=0,\qquad 1-2p=2q^2+w(w-2p)/b.
$$

Place $h=(1-2p)/q$. The first formula yields $1\le h<3/2$. From $p\ge q$, we obtain $q\le1/(h+2)$, and thus $w-2p=[-1+(3h-2)q]/2<0$. However, the second formula requires $h<2q<1$, which is contradictory. Therefore, all existing positions on an optimal chain take positive masses. When an additional ordinary position is added, the original ordinary mass can be distributed to more points to achieve strict improvement. When the first single upper layer becomes two upper layers, $q$ is directly separated. When the number of layers remains unchanged but the reward positions are increased, a normal position with positive mass receives an additional $q^2p_j>0$. The initial $A_1$ increases the zero value to $4/27$. At each threshold, strict bandwidth allows only old chains. New chains appear just after the threshold. Therefore, the above improvement is precisely a right jump.

<a name="s099-05"></a>

### Evaluation on each plateau

If $b=0$, and all upper layers have equal mass, then taking $r=2$ in $B_m$ of Theorem 79 yields the height. If $b>0$, then $e\in\{1,2\}$. Write $h=e+b=m-1$, set $z=q/p$, $L=(1-p)/p$, and let $k$ be the mass of a single ordinary position divided by $p$. The internality and inter-group differentiation in the previous paragraph give the mass of each reward position as $p(k+z^2/2)$, and thus $k=(L-z-bz^2/2)/h$. Write the probability as

$$
F(L,z)=\frac{L+L^2-z^2-hk^2+bz^4/4}{(1+L)^3}.
$$

Holding $L$ fixed and differentiating $F$ with respect to $z$ gives

$$
k=\frac{z(1-bz^2/2)}{1+bz},\qquad L=z+bz^2/2+hk.
$$

Set $s=\sqrt{2/b}$. Due to $k>0$, there is $0<z<s$. Fix $z$ and differentiate with respect to $L$, resulting in $1-L^2-2(1+L)k+3z^2+3hk^2-3bz^4/4=0$. The following expression completely eliminates the auxiliary variable.

$$
S=1+bz,\quad K=2z-bz^3,\quad N=2(h+1)z+3bz^2-bez^3,
$$

$$
P(z)=4S^2-N^2-2(2S+N)K+12z^2S^2+3hK^2-3bz^4S^2.
$$

Substituting the unique root of $P(z)=0$ in $(0,s)$ into $k,L,F$ gives the exact height and the optimal masses on the compressed chain. For example, when $H_0$ just enters and $A_4$ has not yet entered, $b=e=1$, the polynomial becomes $4-28z^2-20z^3+8z^4+6z^5$, and the height is $0.214593295296\ldots$.

To prove that the root is unique, write $P(z)=\sum_{j=0}^6 a_j z^j$, let $Q_i=\sum_{j=0}^i \binom i j a_j s^j/\binom6j$. Then the coefficient indexed by $i$ of $(1+t)^6 P(st/(1+t))$ is $\binom6i Q_i$. $Q_0=4$, $Q_1=4+8(b-1)s/6>0$, $Q_6=P(s)=4(1+bs)^2(-2s+s^2/2)<0$. Substitute $b=2/s^2$ and expand $e=1,2$ separately, and it can be directly obtained.

$$
\begin{aligned}
60(Q_3-2Q_2)&\le -304/s-400+32s-32s^2<0,\\
60(Q_4-Q_3)&\le -272/s-432-224s-56s^2<0,\\
60Q_5&\le -640/s-1120-640s-120s^2<0 .
\end{aligned}
$$

Equality holds in all three coefficient bounds when $e=1$, and $0<s\le\sqrt2$. These symbols ensure that the non-zero coefficients arranged in powers change sign exactly once. Due to the Descartes' rule of signs and the opposite signs at the endpoints, there is exactly one positive root, and it is a simple root. This corresponds one-to-one with the roots of $P$ in $(0,s)$.

<a name="s100"></a>

## 100. Fractional powers at the golden ratio

<a name="s100-01"></a>

### Theorem 81

Use $m$ from [Section 99](proof.md#s099). When $c\uparrow\varphi$,

$$
\beta_2(c)=\frac14-\frac1{8m}+\frac1{3\sqrt6\,m^{3/2}}+O(m^{-2}),\qquad
\beta_2(\varphi)=\frac14.
$$

At the $A$ threshold, the right jump multiplied by $m^2$ tends to $1/18$. At the $H$ threshold, the same normalized limit is $5/72$. $m$ gives the same limit on either side of the threshold. For the original problem with a completely open range, this yields

$$
\frac{\sqrt{61}-5}{6}=0.468374945984\ldots\ \le S_2(\varphi)\le 0.4702903.
$$

The upper bound uses Zaytsev–Bellec certificates. Whether equality holds on the left side remains to be determined. Original Table 2 and scale recurrence [R149](references.md#r149)

<a name="s100-02"></a>

### Endpoint expansion

Write $s=1-p$. For the given $p,q$, treat all the remaining upper layers as rewards, and use their squares and lower bounds to obtain

$$
U_m(p,q)=p(1-p)+(1-2p)q^2-q^3-p(s-q)^2/(m-1).
$$

For a lower bound put mass $q$ at $A_1$ and divide $s-q$ equally among $A_2,\ldots,A_m$. For $c$ sufficiently close to $\varphi$, every position from $A_4$ onward is a reward position. Therefore, the difference between this construction and $U_m(p,q)$ is at most $3q^2/(m-1)$. The first three terms sum to

$$
1/4-(p-1/2+q^2)^2-q^3(1-q).
$$

It reaches $1/4$ only at $p=1/2,q=0$ on $0\le p,q,\ p+q\le1$. By comparing with $p=1/2,q=0$, every maximizing pair for $U_m$ converges to this point by uniform convergence on the compact triangle. For the small $q$, first fix $q$ and take the maximum for $p$. The derivative gives $p=1/2-q^2+O(1/m)$, and the error is consistent. The maximum value obtained at $q\to0$ is

$$
\frac14-\frac1{8(m-1)}+\frac{q}{2(m-1)}-q^3
 +O(q^4+q^2/m+m^{-2}).
$$

By comparing with $q=0$ and absorbing the higher-order terms, the optimal solution is obtained $q=O(m^{-1/2})$. At this point, the residual term is $O(m^{-2})$, and the maximum value of $q/(2m)-q^3$ on the positive half-axis is $1/(3\sqrt6\,m^{3/2})$. A matching lower bound follows from the $A$ chain with $q=1/\sqrt{6m},p=1/2$. The value of the critical point is derived from the left continuity in [Section 97](proof.md#s097).

<a name="s100-03"></a>

### Two marginal gains for ordinary positions and reward positions

For the actual optimum in [Section 99](proof.md#s099), $p,q$, there is also $p\to1/2,\sqrt m\,q\to1/\sqrt6$. In fact, its $U_m$ value is not less than the just-mentioned matching lower bound. Thus, on the single-variable variable after maximizing $p$, $q=O(m^{-1/2})$. After scaling by $m^{3/2}$ the only possible limit of $q\sqrt m$ is the unique nonnegative maximizer of $z/2-z^3$. Fix this pair $p,q$, and let the single-point masses at the ordinary position and the reward position be $x,y$. The first-order conditions for the quadratic objective give

$$
y=x+q^2/(2p),\qquad x=\frac{s-q-bq^2/(2p)}{e+b}.
$$

The maximizers on both sides of each threshold satisfy $mx\to1/3,\ my\to1/2$. The adjacent two sets of counts are interpolated linearly, and the optimal $p,q$ on either side is fixed during the interpolation. The above formula still yields a positive $x,y$, and these limits are consistent along the interpolation. The derivatives of the optimal value with respect to the ordinary position count $e$ and the reward position count $b$ for a fixed $p,q$ are respectively $p x^2,p y^2$. Just by differentiating against the constraints $e x+b y=s-q$ and the objective $-p(e x^2+b y^2)+bq^2 y$ can be verified. When passing the $A$ threshold, only one ordinary position increases. When passing the $H$ threshold, one ordinary position becomes a reward position. Using the optimal positions on both sides of $p,q$ to enclose the actual gain, and then integrating the derivatives, yields $1/18$ and $5/72$. The sum of these two equals $1/8$ in the first term.

<a name="s100-04"></a>

### Back to the original question

Fix a finite one-scale law with success probability $\beta$ and repeat it on successively smaller scales of relative mass $u$ in the remaining population. The strict support-ratio margin allows a sufficiently small common scale factor. A target on the highest occupied scale then beats any two opponents if at least one is on a lower scale. Conditioning on that highest scale gives the lower bound $[u(1-u)^2+2u^2(1-u)+\beta u^3]/[1-(1-u)^3]$. Maximizing over $0<u<1$ gives the Zaytsev and Bellec expression $V(\beta)=\tfrac23(\sqrt{7-15\beta+9\beta^2}-2+3\beta)$ for $0\le\beta\le1/4$. Taking the finite law approaching the critical $\beta=1/4$, we obtain the numerical values in the theorem. The infinitely many jumps in [Section 99](proof.md#s099) belong to the restricted function $\beta_2$. The construction gives only the lower bound $S_2(c)\ge V(\beta_2(c))$. It does not transfer these jumps to $S_2$.

The lower bound at the golden ratio for unrestricted support also follows from the finite steps in the cited paper. On an $A$ chain place mass $1/2$ at the lowest point and mass $1/(2m)$ at each of the $m$ higher points. The step count given by Zaytsev–Bellec section 6.1.4 yields $\beta\ge 1/4-1/(8m)$. Letting $m\to\infty$ gives the same recursive lower bound. The single-scale upper bound of $1/4$ at the endpoints, the finite-support approximation rate and the two jump sizes require additional arguments. The step counting in the original manuscript [R150](references.md#r150)

<a name="s100-05"></a>

### All approaching sequences of the critical point

There is also a conclusion applicable to each $r\ge2$. Under normalization where the common value range is fixed at $[1,C]$ and the threshold is also $C=(1+\sqrt{4r-3})/2$, the strict winning probability of any Borel probability law is less than $\beta_r(C)$. Any distribution sequence approaching this upper bound converges weakly to the same two-point law.

$$
p_*\delta_1+(1-p_*)\delta_C,\qquad
p_*=\begin{cases}1/2,&r=2,\\[2pt](1+\sqrt{2/[r(r-1)]})^{-1},&r\ge3.\end{cases}
$$

[Section 97](proof.md#s097) first excludes the critical values for the finite law to achieve general bandwidth. Here, for the equal-weight single-scale model, the critical values for continuous or mixed laws are also excluded.

Using $c=C$ from [Section 98](proof.md#s098) and $A_j$, the entire interval is layered using $[A_j,A_{j+1})$ ($j=0,1,\ldots$) and $\{C\}$. The outermost layer is denoted as $\infty$. $A_j\uparrow C$. Each sample is reduced to the left boundary of its layer. When all opponents round down to one, a win requires a target in an upper layer. When there is exactly one upper layer opponent, victory requires the target layer to be strictly higher than it, as $(A_j+r-1)/C=A_{j+1}$ indicates. The opponent has no wins directly at $\infty$ layer. If there are two upper-layer opponents, the sum at $r\ge3$ together with the remainder is at least $C^2$. At $r=2$, only double $A_1$ can produce wins, due to $A_1+A_2=C^2$, and the target must be above $A_1$ layer. These are the necessary conditions for the original strict event, allowing any distribution within the layers.

Let $p$ be the mass of layer 0, and $s=1-p$, $p_j$ be the masses of the subsequent layers (the sum includes $\infty$). When $r\ge3$, the above counts provide an upper bound.

$$
p^r s+\frac r2 p^{r-1}\left(s^2-\sum_{j\ge1}p_j^2\right).
$$

Dropping the negative sum-of-squares term gives the limit function in [Section 98](proof.md#s098). The only maximum point is $p_*$. When $r=2$, write $q=p_1$, and take the upper bound of the potential wins for the double $A_1$ as $q^2(s-q)$. The same counting is organized as

$$
\frac14-(p-1/2+q^2)^2-q^3(1-q)-p\sum_{j\ge2}p_j^2.
$$

The total positive mass of the sequence must have a strictly positive square sum. Therefore, these two upper bounds cannot reach the corresponding extreme values for any given distribution. For any sequence approaching the extreme values, the two equations respectively force $p\to p_*$ and $\sum_{j\ge1}p_j^2\to0$. In the binomial case, a continuous function $(p-1/2+q^2)^2+q^3(1-q)$ is also used, and the unique zero of which lies at $(1/2,0)$ on the probability triangle. Since the mass of each finite layer tends to zero, all the upper layers of mass gradually concentrate at $C$.

Finally, it must be verified that the mass of layer 0 is indeed concentrated at 1. Fix $\varepsilon>0$. If the mass of $[1+\varepsilon,A_1)$ in that layer is at least $\eta>0$ along the subsequence, choose a sufficiently large fixed layer number $J$ such that $A_J>C-\varepsilon/2$. Let both the target layer and the layer number of the specified upper layer opponent be at least $J$, and the target layer be strictly higher. Independence and the vanishing of the square sum make the probability of this event tend to $(1-p_*)^2/2$. Let another designated opponent fall into $[1+\varepsilon,A_1)$, while the remaining $r-2$ opponents are at layer 0. This is included in the upper bound for the above single upper-layer opponent, but the total number of actual opponents is greater than $C+r-1+\varepsilon/2=C^2+\varepsilon/2$. There is thus a gap between the upper bound and the winning probability, which is at least $(1-p_*)^2\eta p_*^{r-2}/2>0$, contradicting the approach to the extreme value. Thus the limiting mass $p_*$ of layer zero concentrates at the point $1$. This proves the claimed weak convergence. The strict winning probability of the limit two-point rule itself is $p_*^r(1-p_*)$, and it equals $1/8$ in the binomial case. A high opponent and the remaining low opponents exactly match each other at this point.

<a name="s100-06"></a>

### The right jump at the first accumulation point

Let $q$ be the mass at the highest point, $p=1-q$, and define

$$
M_r=\max_{0\le q\le1}q\big[(1-q)^r+r q(1-q)^{r-1}\big].
$$

Once $c>C$, place two atoms at $1,c$. The goal is to win strictly when the target value is high, and when at most one opponent has a high value, a win is achieved strictly, due to $c^2>c+r-1$. If it is required that the values be strictly less than $c$, the highest point can be slightly shifted inward, preserving these wins. Thus $\beta_r(C+)\ge M_r>\beta_r(C)$. For $r\ge3$, set $p=p_*$ and compare [Section 98](proof.md#s098) of the critical formula. The square term coefficient increases from $r/2$ to $r$. For $r=2$, $M_2=2/(3\sqrt3)>1/4$. Thus, the first accumulation point of each $r$ is itself a real jump point.

The right-hand value at the golden ratio can also be evaluated exactly. Let $\alpha_1$ be the positive root of $c^3=c^2+2$. Zaytsev–Bellec’s theorem 1.2 gives $S_2(c)=V(2/(3\sqrt3))$ when $\varphi<c\le\alpha_1$. On the other hand, the recursion in [Section 100](proof.md#s100) yields $S_2(c)\ge V(\beta_2(c))$. Within this range, $V$ is strictly increasing. It can be differentiated from explicit expressions, or the recursion relations can be compared at strictly positive scale weights. Combining the lower bound of the two-point law, we obtain

$$
\beta_2(c)=\frac{2}{3\sqrt3}\quad(\varphi<c\le\alpha_1),\qquad
\beta_2(\varphi+)-\beta_2(\varphi)=\frac{2}{3\sqrt3}-\frac14.
$$

The unrestricted platform used here is from the original paper, and the left-end value of the golden ratio is determined by the single-scale upper bound in this section. Zaytsev–Bellec theorem 1.2 [R151](references.md#r151)

If $r\ge4$, a specific interval on the right side can also be directly determined. Let $d_r$ be the positive root of $d_r^3-(r-2)d_r-2r=0$. Then $d_r>C$ and $\beta_r(c)=M_r$ exist in $C<c\le d_r$. Any winning target is strictly greater than $r/c$. All values greater than $r/c$ are called high values, and their mass is denoted as $q$. When both opponents draw high values their sum exceeds $r-2+2r/c\ge c^2$, so the trial is lost. Thus the winning probability is bounded by the polynomial defining $M_r$, with equality for a two-point law. For $r\ge4$, [Section 98](proof.md#s098) gives $r-2+2r/C>C^2$. Its left side decreases with $c$ and the right side increases with $c$, giving $d_r>C$. This argument determines the height of the listed entire paragraph. Whether the platform crosses $d_r$ is another issue.

<a name="s101"></a>

## 101. The last jump with a support bound

<a name="s101-00"></a>

Back to $S_{r,m}(c)$ in [Section 82](proof.md#s082). It allows up to $m$ non-negative values, with both position and mass being free. Still refer to $n=r+1$, $T_i=\sum_{j=i}^m p_j$, and $C_m=\min_{\Delta_m}\sum_i p_iT_i^r$. Let $(m-1)(r-1)>1$ be such that the equation

$$
(r-1)\sum_{j=1}^{m-1}c^{-j}=1
$$

In $(1,r)$, there is a unique root, denoted as $\kappa_m$. The term "last" below refers to $(1,r)$.

<a name="s101-01"></a>

### Theorem 82

$S_{r,m}(c)$ The final jump point is precisely $\kappa_m$. Its exact value on $\kappa_m$ and its adjacent left neighborhood is

$$
1-\min_{p\in\Delta_m}
  \left\{\sum_{i=1}^m p_iT_i^r+r p_m^{\,r-1}\min_{1\le i<m}p_i p_{i+1}\right\}.
$$

From its right until $r$, the exact value is $1-C_m$. Thus, the jump amplitude $J_m$ equals the minimum value inside the parentheses in the above formula minus $C_m$. This is a minimum problem for at most $m-1$ rational-coefficient polynomials on a simplex. The strict loss at the critical equality is proven in [Section 82](proof.md#s082). Here, it is determined which tuples contribute to the loss and the exact optimal probability.

<a name="s101-02"></a>

### The tuples that must be lost

Normalize the highest point to $x_m=1$. Let the condition "all non-minimum targets win" be denoted as $c x_{i+1}>x_i+r-1$, $1\le i<m$. When $c\le\kappa_m$ is sufficiently close to $\kappa_m$, one condition fails. Thus, all events where the target is at $i+1$, exactly one opponent is at $i$, and the remaining $r-1$ are at the highest point fail, with a probability of $r p_i p_{i+1}p_m^{r-1}$. This is the additional loss when the specified target is not the minimum value, and the added event and the target at the minimum value do not intersect. Allowing zero mass can cover fewer support points. The degenerate zero law directly satisfies the upper bound.

<a name="s101-03"></a>

### Limit the loss to this tuple type

In $c=\kappa_m$, the strictly increasing support generated from $x_1=0$ according to $x_{j+1}=(x_j+r-1)/c$ ends exactly at $x_m=1$. For a given non-minimum target, the worst-case sum of opponents is one opponent at the lowest level and all others at the highest level. Except for these critical tuples, all wins for non-minimum targets already have a strict margin. A gap $i$ is specified. Set $g_j=1$ for all $j\ne i$ and use $\sum_{j=1}^{m-1}c^{j-1}g_j=0$ to determine $g_i\le0$. Choosing $d_1=0,\ d_{j+1}=(d_j+g_j)/c$ gives $d_m=0$. Replace the original locations by $x_j+\eta d_j$. For sufficiently small $\eta>0$ the old strict inequalities and the ordering persist, while the change in the critical margin is $\eta g_j$. Hence only the specified type of nonminimal tuple is lost. $m=2$ at $g_i=0$, the original equalities still fail under strict events. By slightly moving $c$ to the left, the retained finite set of wins remains strict, while the lost tuples remain lost. Taking a common left neighborhood for a finite number of $i$ and optimizing the mass yields an equality. The exact value on the right side is given in [Section 82](proof.md#s082). The bracketed minimum is strictly greater than $C_m$. This can also be directly inferred from the unique point with extremely small original mass, all coordinates being positive, and compactness.

<a name="s102"></a>

## 102. A power law and pointwise stability for near optimizers

<a name="s102-01"></a>

### Theorem 83

Fix $r\ge2$. Set $n=r+1$, $v_k=(nC_{k-1})^{-1/r}$ ($k\ge2$), and let

$$
\Pi_n=\lim_{m\to\infty}m^{2/n}\prod_{k=2}^m v_k\in(0,\infty).
$$

The jump size from [Section 101](proof.md#s101) satisfies

$$
J_m\sim \frac{4r}{n^2}\Pi_n^{\,r-1}\,m^{-(4-4/n)}.
$$

Its position satisfies $r-\kappa_m=(r-1)\kappa_m^{1-m}\sim(r-1)r^{1-m}$. These expressions quantify how the critical layer with finite support approaches the endpoint of the unbounded problem.

<a name="s102-02"></a>

### Mass without additional losses

Let $p_i^*$ be the unique optimal mass in [Section 82](proof.md#s082), numbered starting from the lowest point. If there is a remaining $k=m-i+1$ layer, then the conditional residual ratio is $T_{i+1}^*/T_i^*=v_k$. The scalar expansion in [Section 82](proof.md#s082) gives $1-v_k=2/(nk)+O_n(\log(k)/k^2)$. By comparing with the logarithmic and harmonic series, it can be ensured that $\Pi_n$ exists, is finite, and is strictly positive. Moreover, $T_i^*\asymp_n (k/m)^{2/n}$ is consistent for all $k$, $p_m^*\sim\Pi_n m^{-2/n}$, and $p_1^*,p_2^*\sim 2/(nm)$. The optimal mass remains unchanged in sequence. If the adjacent masses are $p>q$, exchanging them will reduce the loss by $p q[f(q)-f(p)]>0$, where $f(x)=[T^r-(T-x)^r]/x$ and $T$ represent the tail masses at that position. It is a strictly decreasing function, and since it is a strictly decreasing function, $r(T-t)^{r-1}$ is the average value at $[0,x]$.

<a name="s102-03"></a>

### Small error control per coordinate

Let any $p\in\Delta_m$ have $D=\sum p_iT_i^r-C_m=o(m^{-2})$. Then for all $1\le i\le m$, it holds uniformly for $p_i/p_i^*=1+O_n(m\sqrt D)$. To prove this, write $u_i=T_{i+1}/T_i$. Terms with zero mass at the end are omitted for now. Let $g_k(u)=1-u+C_{k-1}u^n$, and the unique minimum point $v_k$ of it be $C_k$. The terms cancel layer by layer.

$$
D=\sum_{i<m}T_i^n[\,g_{m-i+1}(u_i)-C_{m-i+1}\,].
$$

The parentheses are at least $c_n(u_i-v_k)^2$, where $c_n>0$ is independent of $k$. In fact, for $1/n\le C_{k-1}\le1$ and $v_k$, they are far from zero. The secant quadratic remainder divided by $(u-v_k)^2$ is continuously extended on the corresponding compact set, taking $g_k''(v_k)/2>0$ along the diagonal, and the remaining points are also positive due to strict convexity. Until $T_i/T_i^*$ first leaves $[1/2,2]$, Cauchy–Schwarz gives

$$
\sum_{j\le i}|u_j-v_{m-j+1}|\ \le\ C_n\sqrt D\,\left(\sum_{j\le i}(T_j^*)^{-n}\right)^{1/2}=O_n(m\sqrt D).
$$

$\sum_{k=1}^m(m/k)^2=O(m^2)$ was used. It is estimated that the proportion causing the next boundary crossing is included, so all these $u_j$ values are also far from zero. Taking the logarithm of the product eliminates the first boundary crossing, yielding the overall $T_i/T_i^*=1+O_n(m\sqrt D)$. Further, from the individual residual bounds, $1-v_k\asymp_n1/k$, and the tail mass estimation, $|u_i-v_k|/(1-v_k)=O_n(m\sqrt D)$ can be obtained. This proves that the mass for each layer includes the topmost layer.

Write $P(p)=r p_m^{r-1}\min_{i<m}p_i p_{i+1}$. Substituting $p^*$ gives

$$
P(p^*)=r(p_m^*)^{r-1}p_1^*p_2^*
 \sim (4r/n^2)\Pi_n^{r-1}m^{-(4-4/n)}=o(m^{-2}).
$$

For any optimal mass of theorem 82, there exists $0\le D\le P(p^*)$. Hence, all coordinate ratios tend to 1. Thus, $P(p)/P(p^*)\to1$. By enclosing $J_m=D+P(p)$ with $P(p)$ and $P(p^*)$, the first term of the jump amplitude is obtained. The position formula arises from defining the equation. Since $\kappa_m\uparrow r$ and $r-\kappa_m$ are exponentially small, $(r/\kappa_m)^{m-1}\to1$.

<a name="s103"></a>

## 103. Related results on sums of independent copies

<a name="s103-01"></a>

### Results that can be directly compared with publicly available problems

Zaytsev and Bellec give exact plateaus and several jump locations for unrestricted laws. For all $r\ge2$, [Section 94](proof.md#s094) gives the exact values of the first two jump points and the intervening plateau. [Sections 96](proof.md#s096)–100 solve the jump sets and step heights for the equal-weight single-scale model before the first accumulation point, and provide the function values at that accumulation point. Attainment at the first accumulation point and the weak limit of all maximizing sequences are determined in [Section 100](proof.md#s100). [Sections 101](proof.md#s101)–102 explain why the trailing jump amplitude eventually disappears when a fixed number of points is used. The recurrence across scales in [Section 100](proof.md#s100) can transform the single-scale result into a numerical lower bound for the unrestricted problem. Table 2 uses the lower bound $0.4649467$ for the entire segment containing the golden ratio. The limiting construction in [Section 100](proof.md#s100) recovers the [Wu and Peng lower bound](references.md#r277) of $(\sqrt{61}-5)/6$ at the golden ratio. This is less than $0.001916$ from the upper bound $0.4702903$ of Theorem 1.2. Obtaining a similarly strong unrestricted upper bound at this point remains a specific gap. See [Table 2](references.md#r151) and the [open questions](references.md#r135).

<a name="s103-02"></a>

### Open questions and paragraph numbers in the cited paper

The discussion on the unrestricted problem in related arguments is provided in [Sections 85](proof.md#s085) and 92 of this paper. By checking each section of the original paper, section 7.1.3 asks whether $S_2,S_3$ has infinitely many discontinuities, section 7.1.4 asks about all discontinuities near the cluster point, section 7.2 asks whether the continuous part is zero, section 7.3 asks whether $S_2(c)=V(\beta(c))$ holds for all cases, and section 7.3 also asks whether $S_2$ is a step function where the jumps are algebraic numbers. This paper has demonstrated that there exist infinitely many discontinuities under single-scale constraints, and corresponding theorems also apply to general bandwidths. When there are no value restrictions, the above infinitude, global pure jumps, and general $V$ equations remain open. Sections 7.1–7.3: original text [R135](references.md#r135)

<a name="s103-03"></a>

### Attribution of the one-scale results

The ladder families come from [Zaytsev and Bellec](references.md#r149). [Wu and Peng](references.md#r129) give the two-summand logarithmic endpoint coefficient $4/9$. In their [one-scale paper](references.md#r277), Theorems 3 and 4 give the finite reduction and the full jump set below the golden ratio. Corollary 6 establishes the endpoint value $1/4$ and nonattainment. Corollary 7 gives $S_2(\varphi)\ge(\sqrt{61}-5)/6$. Their condition $ca>1$ on the support $[a,1]$ is exactly the strict ratio constraint after rescaling. [Section 99](proof.md#s099) and [Section 100](proof.md#s100) rederive these results and analyze the plateau equations, the endpoint expansion and the two normalized jump sizes. We make no priority claim for the overlapping statements.

<a name="s103-04"></a>

### Clues to Probability Theory

The scale separation estimate in [Wu and Peng, Theorem 8](references.md#r277) controls the unrestricted probability by the one-scale optimum plus an error depending on the law. To obtain a matching upper bound for arbitrary laws one must also control that error. The small singular value estimate for random sign matrices [R154](references.md#r154) concerns a fixed entry distribution and supplies no such control.

<a name="s103-05"></a>

### The support constraint

A finite support calculation fixes the number of available atoms. Passing to unrestricted support requires the uniform approximation argument, even when the candidate distribution has only a few atoms.

<a name="s103-06"></a>

### Empirical counts

The same empirical sizes may be used at all endpoints of one partition if their total approximation error tends to zero. The number of endpoints grows with the depth of the partition.

<a name="s103-07"></a>

### Origin of the probability problem

Bellec and Fritz posed the extremal problem. The results for particular values and jumps by Zaytsev and Bellec and the two-summand work by Wu and Peng are discussed in the [article](article.md).

<a name="s110"></a>

## 110. Finite support at the golden ratio

<a name="s110-00"></a>

Let $\varphi=(1+\sqrt5)/2$. Let $\beta_{2,m+1}(\varphi)$ be the maximum winning probability of three non-negative independent and identically distributed variables under the strict event $Y+Z<\varphi X$, with the common value lying in $[1,\varphi]$ and the number of support points at most $m+1$. [Section 100](proof.md#s100) yields the supremum $1/4$ for any allowed support. The exact formula for each finite budget is given below.

<a name="s110-01"></a>

### Theorem 90

When $m\ge2$,

$$
\beta_{2,m+1}(\varphi)=\max_{\substack{p,q,w\ge0\\p+q+w=1}}
\left[p(1-p)-p\left(q^2+\frac{w^2}{m-1}\right)+q^2w\right].\tag{110.1}
$$

This maximum value can also be achieved under the strict bandwidth $\max X/\min X<\varphi$. At $m=0,1$, the corresponding value is $0,4/27$. When $m\to\infty$,

$$
\beta_{2,m+1}(\varphi)=\frac14-\frac1{8m}+\frac1{3\sqrt6\,m^{3/2}}+O(m^{-2}).
$$

<a name="s110-02"></a>

### Upper bound

The scaling makes the minimum support point equal to 1. Write $T(x)=(1+x)/\varphi$, $A_0=1,\ A_{j+1}=T(A_j)$, then $A_j\uparrow\varphi$. $[A_j,A_{j+1})$ and the terminal single point $\{\varphi\}$ serve as the respective layers. The bottom layer has a mass of $p>0$, the upper layer has a mass of $p_j$, and the total is $s=1-p$. If the target wins, it must be in the upper layer, since the opponent’s sum is at least 2. The two bottom layers contribute at most $p^2s$. When there is exactly one lower-level opponent, the target layer must be strictly higher than the other opponent layer, because $\varphi A_{j+1}=1+A_j$. This contributes at most $p(s^2-\sum_jp_j^2)$. If both opponents are at the upper level, they must be both in the first upper level, and the target is in a higher level, because $A_1+A_2=\varphi^2$ and $2A_1>\varphi A_2$.

The upper layer may occupy at most $m$ layers. If the first upper layer is non-empty, its mass is $q$, and the total of the remaining layers is $w=s-q$. There are at most $m-1$ layers remaining, and the square sum is at least $w^2/(m-1)$. Possible additional wins are at most $q^2w$. Combining the first three items yields the upper bound for (110.1). If the first upper layer is empty but there is another upper layer, the earliest non-empty upper layer is taken as $q$. The same sum and bound hold, and the last added non-negative term can still serve as an upper bound. When there is no upper layer, $q=w=0$ is used.

<a name="s110-03"></a>

### Reaching the upper bound

Place the mass $p$ at 1, and place $q$ at $A_1$. The remaining $m-1$ points are arranged in order.

$$
H,\ T(H),\ldots,T^{m-2}(H),\qquad H=4/\varphi^2=A_4,
$$

Place $w/(m-1)$ at each position. Each upper point can achieve a weak win when two bottom points are against the opponent. When one bottom point and one upper point are against the opponent, any higher target also achieves a weak win. When two $A_1$ are against the opponent, all targets starting from $H$ achieve a weak win. All points are less than $\varphi$. At the same time, all supports are transformed via $x\mapsto(1+\eta)x-\eta$, the sufficiently small $\eta>0$ maintains a bandwidth strictly less than $\varphi$, and each weak win margin is increased to $(1+\eta)(\varphi x-y-z)+(2-\varphi)\eta>0$. The sum of the probabilities of the above events is exactly (110.1). When $m=1$, only high targets and two low opponents can win, and the optimal value is $\max p^2(1-p)=4/27$. $m=0$ is zero.

<a name="s110-04"></a>

### Actual evaluation

Let $t=m-1$. Write (110.1) as $U_m(p,q)$ in [Section 100](proof.md#s100). For $0<p<1$, its derivative with respect to $q$ is a quadratic function: positive at 0 and negative at $1-p$. The only positive root is

$$
q(p)=\frac{b+\sqrt{b^2+6p(1-p)/t}}3,\qquad b=1-2p-p/t.
$$

By comparing $U_m(p,q(p))$ with the roots of $(0,1)$ for the equations below the endpoints, the exact value can be obtained

$$
t(1-2p-2q(p)^2)-(1-p-q(p))^2+2p(1-p-q(p))=0.
$$

The root set is finite. The function after substitution is a non-constant algebraic real analytic function, and it is analytic in the neighborhood of the closed interval, since the radical is strictly positive throughout the interval and the function values at the two endpoints are different. Therefore, the zeros of the derivative are finite on the closed interval. The radical can also be eliminated by squaring, and pseudo-roots can be excluded using the original equation. The asymptotic expansion is directly obtained from the estimate for the same $U_m$ in [Section 100](proof.md#s100). All reward positions are accurately achieved starting from the first tail point.

<a name="s110-05"></a>

### A limited budget for more than three opponents

For $r\ge3$ and $C=(1+\sqrt{4r-3})/2$ in [Section 98](proof.md#s098), similarly, $\beta_{r,m+1}(C)=B_m$ (and $m\ge1$) can be obtained at the first accumulation point itself. Scale any rule with at most $m+1$ points so that the minimum value is 1, and apply $A_j(C)$ stratification from [Section 98](proof.md#s098). Two upper-level opponents will result in a total of at least $C^2$. If one upper-level opponent wins, the target must be located at a higher level. There can be at most $m$ non-empty layers, so their square sum is at least $s^2/m$. Using the finite chain $1,A_1(C),\ldots,A_m(C)$ in reverse, the layers have equal mass, and a single affine perturbation converts all weak wins into strict wins (the constant for the increment of each remainder is $(r-C)\eta$), thereby achieving two upper bounds on the counts simultaneously. Thus, $B_m=\max_{t\ge0}t[1+\frac r2(1-1/m)t]/(1+t)^{r+1}$ provides an exact answer for all finite support values.

<a name="s110-06"></a>

### Unlimited model support budget

Let $S_{2,N}(\varphi)$ limit the number of support points to at most $N$, and the ratio between different scales is arbitrary. Let

$$
L=\frac{\sqrt{61}-5}{6},\quad u=\frac{13-\sqrt{61}}9,\quad z=1-u,\quad a=z^{3/2}.
$$

Then there is a constructible side estimate

$$
\limsup_{N\to\infty}N\{L-S_{2,N}(\varphi)\}
\le\frac{u^3}{8(1-z^{3/2})^2}=0.0456565520\ldots .\tag{110.2}
$$

Here, $L$ is the unrestricted lower bound of [Section 100](proof.md#s100). The unrestricted optimum is known to lie in $[L,0.4702903]$. The original scale recurrence and upper bound of Zaytsev–Bellec are [R149](references.md#r149).

Each layer takes a proportion $u$ of the remaining mass, and the remaining proportion $z$ proceeds to the next layer. All finite single-scale examples have a strict bandwidth, so the next layer can be sufficiently reduced such that this layer serves as the target and there is exactly one or zero opponents for this layer. All cross-layer events that win accordingly win strictly simultaneously. Specifically, the minimum value $h$ and the maximum value $H'$ satisfy $\varphi h>H'$, and all values in the lower layers can be chosen to be less than $\min((\varphi h-H'),\varphi h/2)$. An ideal layer satisfies the internal winning probability of $1/4$.

$$
L=uz^2+2u^2z+u^3/4+z^3L.
$$

$u$ is the corresponding optimal layer mass, which can be obtained from $9u^2-26u+12=0$. Take layer $K=\lceil 2\log N/(3|\log a|)\rceil$, with number $0\le \ell<K$. Assign layer $\ell$.

$$
m_\ell=\lfloor(N-K-1)(1-a)a^\ell\rfloor
$$

The number of upper points and one lower point, and the terminal residual is set to 0. The total number of points is at most $N$, and the minimum $m_\ell$ is on the order of $N^{1/3}$. Compared with the ideal recurrence, the total loss is at most

$$
Lz^{3K}+u^3\sum_{\ell<K}z^{3\ell}\,[1/4-\beta_{2,m_\ell+1}(\varphi)].
$$

The first term is $O(N^{-4/3})$. Since all $m_\ell$ terms tend to infinity uniformly, the remaining terms can be uniformly replaced by $1/(8m_\ell)(1+o(1))$. The geometric series sum is given by $\sum_{\ell<K}z^{3\ell}/m_\ell=(1+o(1))/(N(1-a)^2)$, yielding (110.2). This estimate provides an explicit cost for approaching the known lower bound. It does not give an upper bound on the matching of the unrestricted golden-ratio problem.
