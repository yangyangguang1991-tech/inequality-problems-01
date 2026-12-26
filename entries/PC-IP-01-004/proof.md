# Supporting arguments

Section numbers serve as locators within the volume. The following result and its proof appear in the [article](article.md) and [typeset paper](article.pdf).

The alternative discrete weight is eventually negative for fixed exponents between one and two. When phase exponents coincide, we prove a uniform oscillatory estimate. Its decay exponent is optimal for the stated amplitude norm and freely chosen coefficients.

PC-IP-01-004 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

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

<a name="s015"></a>

## 15. A derivative criterion for order five

<a name="s015-01"></a>

### All computational sufficient conditions for all orders

Using the central kernel $K(y)$ and comparison lemma $r=p-1$ from [Section 9](proof.md#s009), $M_j=(-1)^jK^{(j)}/K$ is defined at a point. The Laplace representation of a completely monotonic function yields $M_j=ET^j$, where $T\ge0$ holds, hence the order moments satisfy $\prod M_{i_h}\le M_{\sum i_h}$. In the Faà di Bruno formula in $K^r$, the counting by set partition gives a single block contribution of $rK^r M_k$. Thus the required alternating derivatives are strictly positive whenever every $1\le k\le\ell$ satisfies $\sum_{m=2}^k {k\brace m}\max\{0,-(r-1)^{\underline{m-1}}\}<1$. Braces denote Stirling numbers of the second kind and the underline denotes a falling factorial. The left side vanishes at each positive integer $r$. Hence, for each fixed $\ell$, Conjecture 5.6(i) and (ii) hold on a computable open neighborhood of each integer $p\ge2$. If represented by $S_B$ in [Section 9](proof.md#s009), the moment product ratio bound for each segment can also be multiplied by $\prod_h(B)_{i_h}/(B)_k$.

<a name="s015-02"></a>

### An independent sharp threshold value

If $F$ belongs to $S_4$ defined in [Section 9](proof.md#s009) (a non-negative constant), then all such $F$ have $F^r$ that satisfy the non-negativity of the first to fifth order alternating derivatives, provided that $r\ge r_*$. Here $r>0$ is restricted. $r_*\approx0.055929906$ is the unique positive root of the polynomial $P(r)=72961747r^6+110063935r^5+65221505r^4+18772529r^3+2660292r^2+83124r-16956$. For the fifth-order specific alternative weight, $p\ge1+r_*$ is therefore a sufficient condition. The sharpness mentioned below refers to the entire function class, and it cannot be used to determine whether a specific weight fails at a smaller parameter.

<a name="s015-03"></a>

### Proof

Ignore constant functions. The positive measure allows writing $(-1)^k F^{(k)}/F=(4)_k E Z^k$ at a point, and is normalized by homogeneity $EZ=1$. Let $u,v,w,z$ be the second to fifth moments, respectively. Define $\kappa_k=(-1)^k(\log F)^{(k)}$: all the following expressions are calculated after normalizing by the mean. The first to third moments are $4,20u-16,120v-240u+128$, which are positive as seen in $v\ge u^2$. The fourth moment divided by 4 is $210w-480v-300u^2+960u-384$. According to $w\ge u^2+(v-u)^2/(u-1)$, when $u\ge8/7$, the lower bound for $v\ge u^2$ is $6(35u^3-130u^2+160u-64)>0$. When $1<u\le8/7$, a concave quadratic function is obtained with a positive value at both endpoints at $v=u+8(u-1)/7$. $u=1$ can be directly derived from constant random variables. Therefore, $(-1)^5(F^r)^{(5)}/(rF^r)$ equals the positive coefficient polynomial of $\kappa_5$ plus $r$ (after successive differentiation of the exponential function), and strictly increases with $r>0$.

Let $h=1-r$. The same fifth-order expression is $E=6720z-16800h w-24000h uv+19200h(1+h)v+24000h(1+h)u^2-12800h(1+h)(2+h)u+1024h(1+h)(2+h)(3+h)$. If $u\ge5/3$, $0\le h\le19/20$, and $z\ge w^2/v,\ w\ge v^2/u,\ v\ge u^2$ provide lower bounds in sequence, the second step uses $13440w/v-16800h>0$. The minimum derivative in the third step is $20160u^2-57600hu+19200h(1+h)>0$ (which is minimal at $u=5/3,h=19/20$ in this region). The resulting fourth-order expression is $Q_h(u)=6720u^4-40800hu^3+43200h(1+h)u^2-12800h(1+h)(2+h)u+1024h(1+h)(2+h)(3+h)$. The two-point distribution $\Pr(Z=u)=1/u,\ \Pr(Z=0)=1-1/u$ makes these lower bounds equal, and is achieved by the combination of a constant and a single quartic inverse kernel.

<a name="s015-04"></a>

### A rational certificate for small moments

When $1\le u\le5/3$, it only needs to be verified in $r=1/20$. Let $a=u-1,\ v=u^2+ab,\ w=u^3+2uab+ab^2+abc$ be considered. The above Hankel moment inequality yields $b,c\ge0$, and $z\ge v^2+ab(u+b+c)^2$. The last equation can be derived using Cauchy–Schwarz for the density weights $Z$. When $a=0$ or $ab=0$ occur, the random variable degenerates into one of the aforementioned two cases, and a limit can be directly taken. Substituting $E$, with $t=b+c$, we obtain $E\ge\min\{F_0,G(a,t)\}$, where $F_0=88704/625+(3528/5)a+4068a^2-11880a^3+6720a^4$, $G=F_0+at[B_0+Dt+6720t^2]$, and $B_0=1008-14400a+20160a^2,\ D=-2520+13440a$. This is because the residual after substitution is $ab[B_0+Dt+6720t^2+6720ab]$, and $0\le b\le t$. When $t\ge1$ is in parentheses, because $B_0>-1600,\ D\ge-2520$.

For $0\le t\le1$, expand $G$ in the Bernstein basis of bidegree $(4,3)$ with second variable $x=3a/2$. The coefficients are multiplied by $50625$, and according to $t$, they are $(7185024,13138524,34347024,26260524,11529024)$, $(7185024,15973524,22017024,5965524,15669024)$, $(7185024,11721024,12312024,14808024,92259024)$, and $(7185024,57081024,118632024,222888024,468099024)$ respectively in four layers. Each term is positive, and $F_0>0$ is also proved in the first row. The corresponding coefficients can be calculated individually using the third-order versions of $x^k=\sum_{i=k}^4\binom ik\binom4k^{-1}\binom4i x^i(1-x)^{4-i}$ and $t$.

<a name="s015-05"></a>

### Determine the critical point

At $r=1/20,u=2$ we have $Q_{1-r}(u)=-152796/625<0$. At $r=1/5$, even under $u\ge1$, the three moment lower bounds can be inserted successively, giving the final derivative bound $20160u^2-46080u+27648>0$. We obtain $Q_{4/5}(1+t)=229824/625+(8832/5)t+t^2(4608-5760t+6720t^2)>0$. The critical value lies between these numbers. Positivity holds for small moments and $Q$ tends uniformly to positive infinity at infinity. At the critical value a multiple root must occur at some $u>5/3$. By directly taking the discriminant of the quartic polynomial, $\operatorname{disc}_u Q_h=33397665693696000\,h^3(1+h)^2(2+h)P(1-h)$ is obtained. $P$ increases on the positive half-axis and changes sign only once. Combining the strict monotonicity of the fifth-order expression with the achievable equalization of two points, necessity and sufficiency are also established.

<a name="s016"></a>

## 16. The fifth-order alternative Birman weight

<a name="s016-01"></a>

### Theorem 11

For each real $p>1$, the function $\widetilde\rho^{(5,p)}$ is an optimal discrete Birman weight in the sense of the definition of Štampach and Waclawek [R26](references.md#r26), with exponent $p$. Moreover $\widetilde\rho^{(5,p)}_n>((1-1/p)_5)^p/n^{5p}$ holds for every $n\ge5$. This establishes the fifth-order cases of Conjecture 5.6(i) and (ii). The critical power for the larger function class in [Section 15](proof.md#s015) imposes no restriction here.

<a name="s016-02"></a>

### Reduce the specific nucleus to third order

Following $b=1/p,\ C=(1-b)_5$ in [Section 9](proof.md#s009). In the fifth-order central difference, $U$ is the sum of five independent central uniform variables, supported by $[-5/2,5/2]$. For $j=0,\ldots,4$, $V_j\sim{\rm Beta}(j+b,1-b)$ and $U$ are independent, $Z_j=UV_j$. [Section 9](proof.md#s009) presents $CK(y)=\sum_{j=0}^4 d_j\, E[y/(y-Z_j)^{j+1}]$, and $d_j/C=e_j(1,2,3,4)(b)_j/(5-b)^{\underline j}$, $e_j$ are basic symmetric polynomials. The first four terms are all constants plus $S_3$. Below, a part of the positive measure $j=2$ is retained, which is used to absorb the negative part generated by the reduction $j=4$.

Let $f$ be the density of $U$, and $f_4(t)=E[V_4^{-1}f(t/V_4)]$. For the $j=4$ term, perform a partial integration first. The density of the fourth-order kernel is $(3f_4-t f_4')/4$. After another partial integration, the signed density of the third-order kernel is $(t f_4''-2f_4')/12$. $EV_4^{-3}<\infty$. Therefore, it can be differentiated twice, and $f_4,f_4'$ is zero at both support endpoints, so the boundary term vanishes. Let $D(t)=t f''(t)-2 f'(t)$, then $t f_4''-2f_4'=E[V_4^{-2}D(t/V_4)]$.

The density of the five-fold uniform convolution is $f(t)=\tfrac1{24}\sum_{i=0}^5(-1)^i\binom5i(t+5/2-i)_+^4$. $D$ is an odd function, $t\ge0$ is $0\le D\le7/4$. It can be verified segment by segment: at $[0,1/2]$, it equals $5t/4+t^3$. At $[1/2,3/2]$, the third-order Bernstein coefficient is $(3/4,17/12,7/4,13/12)$. At $[3/2,5/2]$, it equals $(5/2-t)^2(t/6+5/6)$, and it becomes zero beyond that point. The expression decreases in the latter interval. Thus, after the fourth term is reduced in order, there can only be a negative part at $t<0$, and its density may lose at most $d_4(7/4)EV_4^{-2}/12$.

The second term can be written as the symmetric probability measure $\mu_2$ multiplied by $d_2$ of $S_2$, as shown in the central interval representation in [Section 9](proof.md#s009). The mass is 1, directly obtained from the first term of $y\to\infty$. Using $(y-z)^{-2}=2\int_{-\infty}^z(y-t)^{-3}\,dt$, when elevated to $S_3$, its density is $2d_2\mu_2([t,\infty))$, and in $t\le0$ it is at least $d_2$. Now $EV_4^{-2}=12/[(3+b)(2+b)]$, while $d_4EV_4^{-2}/(12d_2)=24/[35(3-b)(2-b)]\le12/35$. Therefore, the density loss is at most $3d_2/5$. The second and fourth terms combine to be non-negative everywhere, and the remaining terms remain in their original form. Thus, the specific $K$ belongs to a constant plus $S_3$.

<a name="s016-03"></a>

### The fifth-order logarithmic derivative of the third-order kernel

[Section 9](proof.md#s009) has shown that the first four logarithmic derivatives for $S_3$ have the required alternating signs (all vanish in the constant case). Similarly, the first moment is normalized to 1, and the second to fifth moments are denoted as $u,v,w,z$. The fifth-order expression is $\kappa_5=2520z-5400w-7200uv+10800v+12960u^2-19440u+5832$. If $u\ge15/14$, then $z\ge w^2/v,\ w\ge v^2/u,\ v\ge u^2$ gives the lower bound. The derivative of the second step is $5040w/v-5400\ge0$. The lower bound for the derivative of the third step is $7560u^2-18000u+10800>0$. The result written as $t=u-1$ is $72+360t+t^2(1080-2520t+2520t^2)>0$.

If $1\le u\le15/14$, then $2520w^2/v-5400w\ge-(20250/7)v$. After combining the remaining terms, the coefficient of $v$ is $10800-7200u-20250/7$, which is positive and can be substituted for $v\ge u^2$. The lower bound $B(u)=(23760-20250/7)u^2-7200u^3-19440u+5832$ takes $414/7$ when 1, and $B'$ is a concave quadratic function. Both ends of the interval are positive, so it is positive throughout the interval. Thus, for any $r>0$, $K^r=\exp(r\log K)$ to the fifth order satisfy the required alternating derivative signs. [Section 9](proof.md#s009) Comparison Lemma provides optimality and a strict lower bound. At the endpoints $n=5$, the original difference converges continuously to $g(0)=0$. The strict Jensen gap of the outer average remains positive at the endpoints. This completes the proof of Theorem 11.

<a name="s017"></a>

## 17. Tests and limitations for derivative positivity

<a name="s017-01"></a>

### Two independent calculations

The rational number finite difference program in [Section 12](proof.md#s012) directly defines the first 14 correction coefficients for the complex second-order calculation, all of which are strictly positive in $p=1999999/1000000,\ 21/10,\ 5/2,\ 8/3,\ 33/10$. For example, the normalized first four coefficients in $p=5/2$ are $1,25/8,15369/2560,48983/4096$. It is worth noting that $p=171/100$ also passes the same first 14 terms check, but [Section 10](proof.md#s010) has shown that it is impossible for all of them to be non-negative. This indicates that the finite positive term table cannot replace the proof for the entire series.

The geometric computation takes $\delta=1/q$. Using $0,1/N,\ldots,1$ for each coordinate, all grid points in the outer region of the separate single-corner covering test are enumerated in order of size, and the box constraints and coordinate sum constraints of each candidate copy are directly checked. The parameter $(d,q,N)$ is taken in turn as $(3,30,36),(3,4,36),(3,3,36),(4,5,20),(4,4,20),(5,8,14),(6,6,10),(8,11,6)$. The corresponding number of grid points is $9135,8879,7558,10551,10017,11619,7918,3001$, and the number of uncovered points is zero. The coordinates and translations are normalized and compared as integers. The 20 Bernstein coefficients in [Section 15](proof.md#s015) are computed using independent rational algorithms, and the quartic discriminant is also verified using an integer Sylvester determinant.

<a name="s017-02"></a>

### Another Proof of Large Exponent

[Section 14](proof.md#s014)’s integration method covers $p\ge2$. In the narrower $p\ge120$, the conclusion can also be obtained directly via convolution estimation. With $\alpha=1/p,\ h=2-\alpha,\ U=J-1$, using the coefficient formula in this section yields $u_m\le1.02\alpha m^{-h}$ and $U(1)\le0.83\alpha$. The latter is derived from $\log(1+U(1))=-\alpha\log2-\log(1-\alpha)-\log(1-\alpha/2)\le0.82\alpha$. If $m<n$ is odd, then $u_m\ge\alpha n^{-h}$ can be verified directly from the product lower bound. Therefore, for odd $n\ge3$, using $(2,n-2)$ and in reverse order, we obtain $[z^n]U^2\ge\alpha^2n^{-h}/6$. Even $n\ge2$ can be obtained with $(1,n-1)$ to yield at least $\alpha^2n^{-h}/2$. In the triple convolution, one index is at least $n/3$, hence $[z^n]U^3\le19\alpha^3n^{-h}$. Thus, $U^3$'s coefficients do not exceed $U^2$. By induction, $U^j$ does not exceed $j\ge2$ and also does not exceed $U^2$. When $1<t<2$ and $\sum_{j\ge3}|\binom tj|=t-1-\binom t2<\binom t2$ are satisfied, then all terms of $(1+U)^t$ are non-negative. Multiplying by integer powers yields the required $J^r$. Here, 120 has no critical significance.

<a name="s017-03"></a>

### Two discrete generators

Compare [Section 5 of the original preprint](references.md#r26) and [the counterexample for the alternative weight](references.md#r2). The assertion for the gamma-ratio generator is separate from the three assertions about the alternative weight. The sign analysis here concerns the latter.

<a name="s017-04"></a>

### Scope of the tests

For parts (i) and (ii) with the alternative weight, all real parameters are now covered by $\ell=1,\ldots,5$. For $\ell\ge6$, only the parameter ranges and general tail results specified in [Sections 9](proof.md#s009) and 15 apply. Part (iii) holds for every integer $p\ge2$ in the stated range of orders. $\ell=2$ holds in $p\ge1.999999$, but not in $1<p<p_{**}$; $[p_{**},1.999999)$ is unclassified. The original Γ-type weight is another sequence, and its full-parameter coefficient theorem remains in [Sections 1](proof.md#s001)–3. The single-angle geometry theorem solves the specified class of defects of arbitrary shapes. The seven-copy problem for general three-dimensional bodies remains open here.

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

<a name="s019"></a>

## 19. The sixth-order alternative Birman weight

<a name="s019-01"></a>

### Theorem 13

For every real $p>1$, the weight $\widetilde\rho^{(6,p)}$ satisfies the full optimality definition [R26](references.md#r26) in the original paper and $\widetilde\rho_n^{(6,p)}>((1-1/p)_6)^p/n^{6p}$ holds for every $n\ge6$. This establishes the sixth-order cases of Conjecture 5.6(i) and (ii).

<a name="s019-02"></a>

### Third-order generalized Stieltjes representation

Take $b=1/p$. Replace the centered variable $U$ in [Section 9](proof.md#s009) by the sum of six centered uniform variables with density of the sum given by $f(t)=\sum_{i=0}^6(-1)^i\binom6i(t+3-i)_+^5/120$. Take $V_j\sim\operatorname{Beta}(j+b,1-b)$ independent and put $Z_j=UV_j$. Integrate term $j$, given by $E[y/(y-Z_j)^{j+1}]$, by parts to obtain $S_j$. Rewrite the terms $j=3,4,5$ by integrating by parts $j-3$ times to obtain $S_3$. If $f_j$ is the density of $Z_j$, the resulting density is $(-1)^{j-3}\cdot2[2 f_j^{(j-3)}-t f_j^{(j-2)}]/j!$. $f$ is a four-time continuously differentiable compact support function, for which a negative moment exists, and the boundary terms at the endpoints vanish.

These terms have the same scaling distribution. In fact, $v^{-(j-2)}\Pr(V_j\in dv)$ equals $\operatorname{Beta}(2+b,1-b)$ distributed multiplied by $j!/[2(b+2)_{j-2}]$. And $d_j/C=e_j(1,\ldots,5)(b)_j/(6-b)^{\underline j}$. After canceling a positive constant factors, only $P_b(t)=225(3-b)(2-b)L(t)+274(2-b)D(t)+120E(t)\ge0$ needs to be proved, where $L=2f-tf',\ D=tf''-2f',\ E=2f''-tf'''$. $L,E$ is even, and $D$ is odd. In $0\le b\le1$, expand for $t=\pm(k+x),\ k=0,1,2,\ 0\le x\le1$ separately. The minimum values of the $(5,2)$-th order two-dimensional Bernstein coefficients of $9600P_b$ are $2448000,3064000,0,65920,219200,0$. The six blocks are arranged as three positive and three negative. The sum of the coefficients in each block is $163846800,156594600,20302920,80989200,20471400,4915080$. Each block is non-negative. The remaining $j=0,1,2$ is refined in [Section 9](proof.md#s009), so $K$ belongs to constants plus $S_3$. Appendix B provides a verification program starting from spline polynomials.

<a name="s019-03"></a>

### Third-order kernel to sixth-order logarithmic derivative

Write $M_j=(-1)^jF^{(j)}/F=(3)_j\mu_j$, $\mu_j$ are the moments of the normalized non-negative random variable $Z$, $\mu_1=1$. The constant function is handled separately and directly. Let $\kappa_n=M_n-\sum_{j=1}^{n-1}\binom{n-1}{j-1}\kappa_j M_{n-j}$ be the alternating logarithmic derivative. Based on [Section 16](proof.md#s016), only $\kappa_6\ge0$ needs to be proved. Write the non-negative Stieltjes continued fraction coefficient as $1,a,b,c,d,e$. $\mu_j$ is the sum of the weights of all Dyck paths of length $2j$. From a height $i$, descending one step multiplies by the coefficient indexed by $i$, and ascending multiplies by 1. This formula can be verified using the Jacobi matrix of multiplication operators. In the orthogonal polynomial basis, the matrix $J\ge0$ multiplied by $Z$ is tridiagonal, and its Cholesky decomposition $J=LL^\mathsf T$ has $L$ as a doubly diagonal matrix. After placing $L,L^\mathsf T$ into the two off-diagonal blocks of the symmetric matrix and arranging the basis alternately, a path matrix is obtained. The closed path of length $2j$ has a return weight at zero level of $\mu_j$. The initial weight is $\mu_1=1$. For a distribution with rank degradation, add a small positive perturbation and take the limit.

When the path polynomial is substituted into the cumulant recurrence, the only term containing $e$ is $20160abcde$. Remove this term to obtain the lower bound. For the remaining variables in the order of $a,b,c,d$, L represents covering $[0,1]$ with $v/(1+v)$, and H represents covering $[1,\infty)$ with $1+v$. There are only five blocks: LLLL, LLLH, LLH, LH, H. The unreplaced variables remain as $[0,\infty)$. The actual number of times this variable is pressed each time clears the positive denominator. The minimum value of the non-zero coefficients of the resulting polynomial is $360,360,360,360,7200$, and the sum of the non-zero coefficients is $315555840,160174080,92436480,31007520,3457800$. Thus, the required alternating signs are established. Referring to Appendix B, it can be reconstructed item by item via recursion, without the need to find the numerical extremes of the moment distribution.

Thus, $K^r=\exp(r\log K)$ has alternating derivative signs up to the sixth order for each $r>0$. Theorem 13 follows from the comparison lemma in [Section 9](proof.md#s009). The case $n=6$ follows from continuity of finite differences and strict Jensen inequality at the endpoints. This method also applies to the reduction density of general $\ell,m$ involving polynomials, and $\sum_{j=m}^{\ell-1}(-1)^{j-m}e_j(1,\dots,\ell-1)[(m-1)f^{(j-m)}-tf^{(j-m+1)}]/(\ell-b)^{\underline j}$. The sixth-order certificate does not prove that it remains non-negative at the seventh order. The seventh order requires a separate argument.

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

<a name="s024"></a>

## 24. A coefficient range for each fixed order

<a name="s024-01"></a>

### Theorem 18

For each fixed integer $\ell\ge2$, there exists a finite $P_\ell$ that can be explicitly computed, such that all real numbers $p\ge P_\ell$ satisfy the substitution power conjecture 5.6(iii) [R26](references.md#r26), including the endpoints $n=\ell$, and all normalization coefficients are strictly positive. In particular, the exponent does not need to be an integer. The following thresholds are only sufficient conditions.

Set $a=1/p,\ L=\ell/2,\ d=2-a$. $Z$ is the sum of $\ell$ independent central uniform quantities divided by $L$, $M_k=EZ^k$. The kernel in [Section 9](proof.md#s009) is written as $H(y)=Cy^{-a}(1+U(L/y))$. Let $u_m=[t^m]U(t)$, $A_m=(a)_m/m!$, $\tau_j(a)=e_j(1,\ldots,\ell-1)/[L^j(\ell-a)^{\underline j}]$. The positive term expansion gives $u_m=A_m\sum_j\tau_j(a)m^{\underline j}M_{m-j}$, where $0\le j\le\min(m,\ell-1),\ m-j$ is even. For $0<a\le1/2$, there is $am^{a-1}\le A_m\le2am^{a-1}$. Write $Z=1-\sum X_i/L$, $X_i$ are independent and uniformly distributed on $[0,1]$. Using symmetry and the expectation of $e^{-k\sum X_i/L}$, as well as event $X_i\le1/[4(k+1)]$, we obtain $c_M(k+1)^{-\ell}\le M_k\le C_M(k+1)^{-\ell}$ for even $k\ge0$, where $c_M=4^{-\ell}/2,\ C_M=2\ell^\ell$.

We can choose $C_1=4(2\ell)^\ell\sum_j\tau_j(1/2)$ and $b_1=\min\{\tau_{\ell-1}(0)c_M2^{1-2\ell},\ \min_{1\le m<2\ell}m\sum_j\tau_j(0)m^{\underline j}M_{m-j}\}>0$. The second summation still satisfies the above index conditions. Then $u_m\le C_1 a m^{-d}$, and when $m\equiv\ell-1\pmod2$ or $m<2\ell$, $u_m\ge b_1 a m^{-d}$. For the lower bound under large indices, we only need to choose $j=\ell-1$. For $[t^m]U^2$, choose a value in $i=1,2$ such that $m-i$ has a lower bound; $m=2$ can be directly replaced by $u_1^2$, yielding at least $b_1^2 a^2 m^{-d}/4$. The triple convolution has at least one criterion reaching $m/3$, and also $U(1)\le3C_1a$, thus $[t^m]U^3\le243 C_1^3 a^3m^{-d}$. Consequently, $P_\ell=\max\{2,\lceil 972 C_1^3/b_1^2\rceil\}$ is sufficient to ensure that $U^3$ does not exceed $U^2$ per coefficient.

As in [Section 17](proof.md#s017), when $1<t<2$, the sum of the absolute values of all third-order and higher generalized binomial coefficients is less than $\binom t2$. Combined with $U^j\preceq U^2$ and $j\ge2$, the $(1+U)^t$ coefficients are non-negative. First, perform formal power series operations. The absolute values of their coefficients are controlled term by term by $1+tU+(\sum_{j\ge2}|\binom tj|)U^2$, and thus they also converge within the unit open disk. Multiply by integer powers to cover $r=p-1\ge1$. The symmetric dipole moment of the outer layer center difference and the reciprocal of the denominator remain non-negative, ensuring that all final coefficients are strictly positive. The endpoints are handled according to the monotonic limit procedure in [Section 9](proof.md#s009).

<a name="s024-02"></a>

### The effective bound for order three

When $\ell=3$, $M_{2j}=(27/4)(1-3^{-2j-2})/[(2j+1)(2j+2)(2j+3)]$ can be obtained via a convolution integral with uniform density. Odd $m$ has $u_m=A_m\,27(1-3^{-m-1})/[2(3-a)(m+1)(m+2)]$. Even $m\ge2$ has $u_m=A_m\{27(1-3^{-m-2})/[4(m+2)(m+3)]+6(1-3^{-m})/[(3-a)(2-a)]\}/(m+1)$. When $a\le0.01$, $u_m\le1.6a m^{-d}$ can be directly derived. For even $m<n$, $u_m\ge(8/9)a n^{-d}$ occurs, and $u_1\ge2a/3,\ u_2\ge(11/54)a$ also holds. $1+U(1)=6\cdot2^{-a}/[(1-a)(2-a)(3-a)]$'s logarithmic derivative yields $U(1)\le1.18a$. Therefore, $[t^m]U^2\ge0.17a^2m^{-d}$, $[t^m]U^3\le61a^3m^{-d}$, can be replaced by $P_3=400$.

<a name="s024-03"></a>

### What remains of the third order?

For all $p\ge2$, these coefficients $u_m$ increase with $a$. At $a=1/2$, $u_1=2/5,\ u_2=79/360$, and $\sum_{m\ge3}u_m<0.644$. For all $0<a\le1/2$, there is $u_2\ge u_1^2$, which can be verified by the second term $8a(a+1)/[9(3-a)(2-a)]$. Thus, at $|z|\le1$, $\Re(1+U(z))\ge1-u_2-u_1^2/(8u_2)-0.644>0.011$. The shift at each center $Lx/(1+(j-L)x)$ maps $|x|\le1/3$ onto a closed unit disk. Thus, the original weight has only $\pm1/3$ two branch points on the circle. According to the finite formula in [Section 10](proof.md#s010), the first non-analytic exponent at both positive and negative ends is $s=1-a$. The ratio of the amplitude at the negative end to that at the positive end is $A^{p-2}/10\le1/10$, where $A=1-\tfrac95(2/3)^s+\tfrac9{10}(1/3)^s\in(0,1)$. The coefficient transfer contribution at the positive end is positive, and both parity cases are therefore strictly positive in the end.

The tail estimate permits a uniform truncation on the compact parameter interval $2\le p\le400$. This is because the closed disk has no zero and there is a uniform remainder. By choosing a small cut-line neighborhood at both endpoints, a series expansion with the first term plus the remainder can be obtained. The coefficient of the first term is continuous and has a positive lower bound, and all secondary non-integer power exponents have a consistent positive gap with $s$. Based on the Cauchy coefficient estimates of the two short cut-lines, the remainder approaches zero uniformly with respect to the first term. No explicit numerical values for this truncation and a proof for all previous coefficients have been obtained, so it is not claimed that the entire $p\ge2$ interval of the third order has been resolved.

<a name="s025"></a>

## 25. The seventh-order alternative Birman weight

<a name="s025-01"></a>

### Theorem 19

For each real $p>1$, the weight $\widetilde\rho^{(7,p)}$ satisfies the full optimality definition [R26](references.md#r26) of the original paper, and $\widetilde\rho_n^{(7,p)}>((1-1/p)_7)^p/n^{7p}$ holds for each integer $n\ge7$. This proves the seventh-order cases of Conjecture 5.6(i) and (ii). Appendix C provides the finite sign checks.

<a name="s025-02"></a>

### Integral representation

Let $b=1/p,\ c=7/2,\ c_i=c-i,\ w_i=(-1)^i\binom7i,\ F_\alpha(z)=z_+^\alpha/\Gamma(\alpha+1)$. The density of the sum of seven central uniform quantities is $f(t)=\sum_{i=0}^7 w_i F_6(c_i-t)$. Set $a_j=e_j(1,\ldots,6)/(7-b)^{\underline j}$. Using the Beta representation from [Section 9](proof.md#s009), the normalized correction kernel can be written as $K(y)=1+\int_{-\infty}^c b\,E[q_0(t/V)](y-t)^{-2}dt$, where $V\sim\operatorname{Beta}(1+b,1-b)$. Here, $q_0$ may be renumbered temporarily.

Specifically, the zero-term of $q_0$ is $\int_t^\infty u f(u)du$: raising $y/(y-Z)-1=Z/(y-Z)$ to the second order kernel, and $V_0\sim\operatorname{Beta}(b,1-b)$ weighted by $V_0$ yields the distribution for $b$ as above $V$. The first term is $a_1(tf(t)+\int_t^\infty f)$, which is obtained by further raising the first-order density after partial integration. For $j\ge2$, by applying the partial integration up to the second order as in [Section 19](proof.md#s019), each term becomes $(-1)^{j-2}a_j(f^{(j-2)}-tf^{(j-1)})$. The common coefficient for the beta scaling is $b$. The endpoint derivatives required for the tight support spline are all absent here. Therefore, $t<-c$ corresponds to $q_0(t)=a_1>0$, while $t>c$ is zero.

Let $q_\delta(s)=\Gamma(\delta)^{-1}\int_s^\infty(t-s)^{\delta-1}q_0(t)dt$. By the beta integral, $K-1$ is the integral of the $2+\delta$ th order kernel and density $b\Gamma(2+\delta)E[V^\delta q_\delta(t/V)]$. The absolute value of the left-hand density grows at most as $O((1+|t|)^\delta)$, so it is absolutely integrable after reordering. The unified explicit expression is $q_\delta(s)=\sum_i w_i\sum_{j=0}^6 a_j[(1+\delta)F_{8-j+\delta}(c_i-s)+sF_{7-j+\delta}(c_i-s)]$. It comes from the right-hand fractional integral, which transforms $F_k$ into $F_{k+\delta}$, and $tF_k$ into $sF_{k+\delta}+\delta F_{k+\delta+1}$.

<a name="s025-03"></a>

### Proof $q_{1/2}\ge0$

Write $B=1-b$, and eliminate the positive denominator $(7-b)^{\underline6}$. For $-7/2\le s\le5/2$, Appendix C provides a guaranteed lower bound for each of the seven coefficients of $B^0,\ldots,B^6$. Take the scale $D=2^{16}$, and represent $Ds$ using integer endpoints. For each interval $[l,r]$ with length not exceeding $D$ and without crossing spline nodes, the value of $\sqrt{x}$ is rounded to an integer square root with precision $2^{-40}$. Set $k=7-j$. Each term, after removing a positive constant factor, should be bounded by $(c_i-s)^{k+1/2}(2ks+3c_i)$. The lower or upper endpoint of the product is chosen according to the sign of the linear term, and then multiplied by the signed $w_i$. The remaining factors are non-negative integers or polynomials with cleared denominators. The undetermined interval is divided until all seven coefficients have positive lower bounds. A total of 8548 leaf intervals are obtained, with the maximum division depth being 14. All $B\in[0,1]$ and the above continuous $s$ intervals are covered. In $5/2<s<7/2$, only $i=0$ terms appear, and $s>0$ terms are positive. Further to the right, they are zero.

To control $s<-7/2$, write $G(u)=q_1(-c)-q_1(u)=\int_{-c}^u q_0(t)dt$. On seven spline intervals of length 1, expand according to $B^h$, and express each coefficient as a ninth-order Bernstein polynomial over that interval. Appendix C performs integer verification on a total of 490 coefficients. The first interval contains 14 zeros, and all other coefficients are strictly positive. Therefore $G\ge0$. In the integral of $q_{1/2}(s)$, the $[s,-c]$ segment is non-negative due to $q_0=a_1>0$. The $[-c,c]$ segment is integrated by parts to yield $G(c)(c-s)^{-1/2}+\frac12\int_{-c}^c G(u)(u-s)^{-3/2}du\ge0$. This proves that $K$ is a constant plus $S_{5/2}$.

<a name="s025-04"></a>

### Seventh-order interleaved logarithmic derivative

$S_{5/2}\subset S_3$, thus the first six orders are established by [Section 19](proof.md#s019). At order seven use the Dyck path moments and the cumulant recurrence, with scaled moments $2^j(5/2)_j\mu_j$. The last continued fraction parameter $f_0$ appears only in the positive term $11486475\,abcde f_0$ of $128\kappa_7$, and can be removed to obtain the lower bound. The remaining five non-negative parameters are divided into six groups—LLLLL, LLLLH, LLLH, LLH, LH, and H—according to the method in [Section 19](proof.md#s019). After clearing the denominators, the minimum values of the non-zero coefficients for these six groups are $230400,230400,230400,230400,230400,11486475$, with all other values being zero. The sums of the coefficients for the six groups are $25058868019200,8083007078400,2861530790400,875375539200,145618025625,8050108950$. Therefore, the interleaving signs for $K^{p-1}$ up to the seventh order are correct, and the comparison lemma in [Section 9](proof.md#s009) applies to the entire real parameter range. The endpoint $n=7$ is obtained from the continuous sum of the original differences and the strict Jensen gap. This theorem does not determine the positivity of the seventh-order full coefficients, nor does it extend optimality to any order.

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

<a name="s031"></a>

## 31. Complex zeros, transitions and eventual signs

<a name="s031-01"></a>

### Theorem 23

Fix $0<s<1/2$. In [Section 30](proof.md#s030), the total number of zero points of the non-shifted kernel $B_\ell(Z;s)$ at $|Z|\ge\ell$ (by multiplicity) is $(2(1-2s)/\pi^2+o(1))(\log\ell)^2$. The outermost zero points are unique simple real zeros for even orders, and a unique pair of simple conjugate zeros for odd orders. The former causes the alternative weights to normalize, resulting in alternating Taylor coefficients term by term. The latter yields cosine-type dominant terms for the coefficients. The following numbers represent the zero points of the analytic kernel. These counts themselves do not indicate the sign of a given coefficient.

<a name="s031-02"></a>

### Several roots along the imaginary direction

Still remember $a=1-2s$. [Section 30](proof.md#s030) has restricted the external root to $|w|\le C_s L$ and $\Re w\ge-O(L^2/\ell)$. To verify the boundary root, the rectangle can be expanded to $-\epsilon\le\Re w\le3$, where $0<\epsilon<\min(1/4,2s)$. In $1/2\le|\Im w|\le(C_s+1)L$, the first Gamman integral still yields a relative error of $O_s((\log L)/L+L^2/\ell)$. In fact, $\Gamma(\ell-t)/\Gamma(\ell+t+w)=\ell^{-2t-w}(1+O(L^2/\ell))$. After dividing $\Gamma(w+t)$ by $\Gamma(w)$, the logarithmic derivative $O(\log(2+|w|))$ is estimated on the scale of $t=O(1/L)$. $1/\Gamma(1-t)=1+O(t)$. The remaining $t$ is controlled by exponential weights. The initial relative estimation retains the complex phase of $\Gamma(w)$. In the middle section $|M|=O(\ell^{-2+\epsilon}/L)=o(|T|)$, this corresponds to a loss of at most $C_\epsilon\ell^\epsilon$ when the real shift is reduced from 0 to $-\epsilon$. The tail behavior is asymptotically invariant.

Choose continuous logarithms of Gamma separately on the upper and lower half-rectangles and write $\Psi(w)=(a-w)L+\log\Gamma(w)-(s+1)\log(2L)+\log[\Gamma(1+s)/\Gamma(1-s)]$. Equivalently, using the exact analytic phase $h(w)=\log[N/(T+M)]$, set $h=\Psi+o(1)$. On a slightly smaller rectangle Cauchy's estimate gives $h'=-L+O(\log L)$. Integrating along line segments, strict negativity of the real part implies that $h$ is injective on each convex rectangle. Zeros correspond to $h=2k\pi i$ for even order and $h=(2k+1)\pi i$ for odd order. Write $w=x+iy$, Stirling’s formula gives $x=a-\pi|y|/(2L)+O(\log L/L)$, and also $\Im h=-yL+O(L\log L)$. For a fixed $0<c<d'<2a/\pi$, each $y\in[cL,d'L]$ has a unique $x=a-\pi y/(2L)+o(1)>0$ such that $\Re h=0$ is obtained by the opposite sign in the $x$ direction and strict monotonicity. Along this line, $\Im h$ is continuous and monotonic, with a derivative of $|h'|^2/\Re h'$. Hence the number of roots there with positive imaginary part is $(d'-c)L^2/(2\pi)+o(L^2)$. Conversely all outer roots satisfy $|y|\le(2a/\pi+o(1))L$. The total phase range and injectivity give the matching upper bound.

To complement $|y|\le 1$, the compact set separated from 0 by $w$ also uses the Gamma asymptotic, and the zeros must satisfy $x=a+o(1)$. If $w\to0$ and $L|w|\to\infty$, and $(t+w)^{-1}$ in the first paragraph is replaced by $w^{-1}$, the relative integral error is $O(1/(L|w|))$. Since the outer circle condition ensures $|t+w|\gtrsim t+|w|$ ($0\le t\le1$). At this point, $|N/T|\to\infty$. If $L|w|$ is bounded, after the substitution $v=2Lt$, the $\Phi_s(2Lw)$ defined below appears. It is non-zero on every compact set in the closed right half-plane, and the normalized ratio also tends to infinity, thus it cannot be a root. Therefore, this narrow band only needs to be phase-locked using $x=a+o(1)$, contributing to $O(L)$. Adding the upper and lower parts and using $c\downarrow0,\ d'\uparrow2a/\pi$ yields the total number of theorems.

<a name="s031-03"></a>

### The outermost zero point and coefficients

Fix a small disk near the real point $a$. Take the branch of $h$ where the real axis is real, yielding $h'=-L+\psi(w)+o(1)$, $h''=\psi'(w)+o(1)$. $\psi=\Gamma'/\Gamma$. The real part error and derivative estimate are obtained via the consistent analytic asymptotic and Cauchy formula for a slightly larger disk. Let $c_\ell$ be the real solution of $h(c_\ell)=0$. Since $\psi'(a)>0$, $\Re h''>c>0$ can be maintained within a fixed small radius. The equal modulus line is denoted as $x=f(y)$, where $f(0)=c_\ell$, $f'(y)=\Im h'/\Re h'\le-c'y/L$ hold for small positive $y$. Thus, $(\ell+f(y))^2+y^2$ strictly decreases with respect to $y>0$. Meanwhile, $\Im h$ strictly decreases on this line. Therefore, even orders are uniquely dominated by $y=0$, while odd orders are dominated by the first pair of $y=(\pi+o(1))/L$. For any fixed small $\eta>0$ and $|y|\ge\eta$, on the candidate $x=a+o(1)$ interval, $|\Gamma(x+iy)|/\Gamma(x)\le\rho_\eta<1$ (the strict triangle inequality of the Gamman integral and the Stirling formula). This makes $x$ at least $c_\eta/L$ smaller than $c_\ell$, exceeding the circular modulus correction $O(L^2/\ell)$. The first pair of relative $c_\ell$ losses are only $O(1/L^3)$, as can be seen from the same derivative formula. All external roots are at the right end. A non-zero translation $k$ only reduces $|\ell+w-k|$. Therefore, the outermost core root is the nearest singularity of the weight, and no other shifts can cancel it out.

For each nearest singularity $\xi=-1/Z_*$, the local first non-analytic term is $D_\xi(1-x/\xi)^{r}$, where $r=p-1\in(0,1)$, $D_\xi\ne0$. Other nearby singularities are further away, as the inner layer for a fixed $\ell$ is analytic near this circle and its zeros are isolated. By local expansion and binomial coefficient formulas, $[x^m]S=m^{-r-1}\sum_{|\xi|=R} D_\xi\xi^{-m}/\Gamma(-r)+o(R^{-m}m^{-r-1})$. This is the additive error, which applies even when the cosine is close to zero. Even-order terms yield a final alternating series. Odd-order lemma $\theta=\arg\xi$: If $\theta/\pi$ is irrational, a circular equal distribution yields a negative coefficient natural density $1/2$. If the phase is rational, counting per period, excluding at most two remaining classes that exactly make the leading term zero, the upper and lower densities deviate from $1/2$ by $O(1/(\ell L))$, because $|\pi-|\theta||\asymp1/(\ell L)$ forces the minimum period to be at least a constant multiple of $\ell L$.

Furthermore, within any fixed compact parameter interval $K\Subset(0,1/2)$, for sufficiently high odd orders, the phase function is strictly monotonic on $s$, hence the above rational phase parameters are at most countable. In a slightly larger complex $s,w$ neighborhood, Cauchy estimates can be applied to $h=\Psi+o(1)$. The main terms of the integral depend entirely on $s$, and the error and its first two derivatives are both of the form $o(1)$. At the first upper half zero point $h=-i\pi$, write $w=x+iy$. Using the real part of $h_s$ as $-2L+O(\log L)$ and the imaginary part as $o(y)$, as well as $\Im h_w=(\psi'(a)+o(1))y$. The implicit derivative $w'=-h_s/h_w$ gives $y'=-(2\psi'(a)+o(1))y/L$, thus $\partial_s\arg(\ell+w)=-(2\pi\psi'(a)+o(1))/(\ell L^2)<0$. For high-order terms, countably many terms are taken, and except for countably many parameters, there is an exact half-density.

<a name="s031-04"></a>

### The final value of the coefficients greater than 2 is positive

Fix $p\ge2$ and a sufficiently high $\ell$. Both endpoints proven in [Section 30](proof.md#s030) have no inner zeros. Compare the first-term amplitudes of $(1-\ell x)^s,(1+\ell x)^s$ at both endpoints. In $+1/\ell$, $E_0=\ell^\ell$, and the coefficient of the fractional power term is $-\ell^\ell$. In $-1/\ell$, $E_\ell=\ell^\ell A$, $A=B_\ell(\ell;s)/[\ell^s\prod_{j=1}^{\ell-1}(\ell+j)]$, the absolute value of the coefficients of the fractional power terms is $\ell^\ell/\binom{2\ell-1}{\ell-1}$, which directly comes from the finite product in [Section 10](proof.md#s010). Therefore, the ratio of the absolute values of the negative and positive amplitudes at $S$ is $A^{p-2}/\binom{2\ell-1}{\ell-1}$. The short-interval estimate in [Section 30](proof.md#s030) gives $B_\ell(\ell;s)\sim(\sin(\pi s)/\pi)\ell!\,\ell^{2s-2}\Gamma(1-s)>0$, while $\ell!/\prod_{j=1}^{\ell-1}(\ell+j)=2\ell/\binom{2\ell}{\ell}$. Thus, $0<A<1$ holds for higher orders. The positive terminal amplitude and $\Gamma(-s)$ are also negative, so the coefficients of both even and odd cases are ultimately strictly positive. This conclusion still allows for a finite number of initial negative coefficients.

<a name="s031-05"></a>

### Critical transition

Let $s\to1/2$, keep $\Lambda=\ell^{1-2s}(2L)^{-s}\Gamma(s)/\Gamma(1-s)\to\lambda\in(0,\infty)$, and write $u=2Lw$. $(t+w)^{-1}$ is retained in the first integral, and $v=2Lt$ is substituted. The normalized $I_\ell$ tends to $1+(-1)^{\ell-1}\lambda G(u)$, where $G(u)=e^{-u/2}\Phi_{1/2}(u)$, $\Phi_b(u)=\Gamma(b)^{-1}\int_0^\infty v^be^{-v}/(v+u)\,dv$, and $\Phi_b(0)=1$ appear. The limit is uniform on the compact set in the closed right half-plane, and also holds for the outer circular region $|Z|\ge\ell$ where points converge to the boundary, which is governed by $|t+w|\gtrsim t+|w|$. In this window, $|N/T|\le C\Lambda/(1+L|w|)$ is derived from the same substitution and $|w|\le C L$ in [Section 30](proof.md#s030). Therefore, all external roots lie in $|u|\le C_\lambda$. No roots exist in another outer circular region.

For even-order limit equations, there is a positive real root at $\lambda>1$, but no positive real root at $\lambda\le1$. For odd-order equations, higher conjugate roots approach the threshold. Let $\vartheta(y)=-\arg\Phi_{1/2}(iy)$, take continuous arguments of angle, $y>0$. After the substitution $v=yt$, $\tan\vartheta=1/E_y[t]$, and the probability density is proportional to $t^{1/2}e^{-yt}/(1+t^2)$. Due to $\partial_y E_y[t]=-\operatorname{Var}_y(t)<0$ and $\vartheta$, they are strictly increasing. $|\Phi_{1/2}(iy)|$ Strictly decreasing to zero: The real kernel of the square modulus double integral is $(ab+y^2)/[(a^2+y^2)(b^2+y^2)]$, which equals $a/[(a+b)(a^2+y^2)]+b/[(a+b)(b^2+y^2)]$. For $k\ge0$, set $y_k/2+\vartheta(y_k)=(2k+1)\pi$, $\lambda_k=1/|\Phi_{1/2}(iy_k)|$. Then the initial threshold is $\lambda_0>1$. Numerical integration is merely used for positioning in $y_0\approx3.785,\ \lambda_0\approx8.475$.

In $\Re u\ge0$, there is $|G|\le1$. Therefore, when $\lambda<1$, the odd-order limit has no zeros. Meanwhile, $G\to0$ holds uniformly for the closed right half-plane at infinity, as seen in $|v+u|\gtrsim v+|u|$. As $\lambda$ increases, using the discriminant principle, zeros can be counted, and only these imaginary axis points allow zeros to enter and exit. $\Re(\log G)'(iy_k)=-1/2-\vartheta'(y_k)<0$. Thus, each is a simple root, and the real part of $du/d\log\lambda=-1/(\log G)'$ is positive. At each $\lambda_k$, a pair is introduced. In the window avoiding the threshold, local uniform convergence and Rouché’s theorem transfer the count of all external roots to the finite $\ell$ (points on the non-zero imaginary axis are holomorphic across the axis, and the consistency of the above integration excludes spurious roots at the origin).

For sufficiently large odd orders, there is a unique local critical point in the first transition window $s^*_\ell=1/2-\log(2L)/(4L)-\log\lambda_0/(2L)+o(1/L)$. Specifically, using $\beta=\log\Lambda$ as the local complex parameter, its derivative $s$ is $-2L-\log(2L)+\psi(s)+\psi(1-s)$. Near $\beta=\log\lambda_0$, the normalized integral and its simple root branches converge locally uniformly to $\beta$, and the derivative also converges by the Cauchy formula. The outer circle criterion is $\Re u+|u|^2/(4\ell L)\ge0$. At the first root, the derivative of $\beta$ approaches the strictly positive crossing velocity mentioned above. Thus, there is a unique crossing at finite orders as well. What is determined here is the local transition between these two roots, and it is not asserted that all smaller finite orders share a precise positive coefficient threshold.

<a name="s034"></a>

## 34. Negative values of the alternative Birman weight

> Negativity is asserted at an actual lattice site, with the exponent fixed before the order increases.

<a name="s034-01"></a>

### Theorem 24

For each fixed $1<p<2$, there exists $\ell_0(p)$ such that every integer $\ell\ge\ell_0(p)$ satisfies $\widetilde\rho^{(\ell,p)}_{\ell+1}<0$. The sign is that of the alternative weight at an admissible integer site. According to the definition 2.1 and conjecture 5.6 [R26](references.md#r26) by Štampach–Waclawek, the weights must be non-negative term by term, while the classical Birman weights are strictly positive term by term. This refutes the universal assertions in Conjecture 5.6(i) and (ii). This negative value also excludes the case of fully non-negative coefficients in (iii). A second-order public counterexample [R2](references.md#r2) exists for (iii). The focus of this theorem lies on (i) and (ii). It does not refute another weight used in the original main theorem, nor does it claim that a signed sequence must fail the weighted summation inequality.

<a name="s034-02"></a>

### Counterexample · A finite counter-example that can be verified independently

Take $\ell=512,\ p=65/64,\ n=513$. Let $f(m)=m^{1/65}\binom{m-1}{511}$ (equal to zero when $1\le m<512$), $\nabla f(m)=f(m)-f(m-1)$. The right to substitute in the cited paper here equals $N/(512\cdot513^{1/65})^{1/64}$, where

$$
N=\sum_{j=0}^{512}(-1)^j\binom{512}{j}\bigl(\nabla^{512}f(513+j)\bigr)^{1/64},\qquad
-\frac{26860922602}{10^{18}}<N<-\frac{26860922601}{10^{18}}.
$$

This is the positive denominator expression for the actual weight. The interval only encloses the numerator. When $g$ is divided by $511!$, the same-order positive factors in numerator and denominator cancel out exactly. Definition 2.1 [R58](references.md#r58) in the cited paper requires that the weight sequence is non-negative, (ii) the classical comparison weights are strictly positive, and (iii) all terms of the claimed series are non-negative. Therefore, this negative value simultaneously negates all three universal propositions.

<a name="s034-03"></a>

### How to prove on finite intervals

Take $S=2^{2148}$. For $m=1,\ldots,1025$, take an integer $a_m=\binom{m-1}{511}\lfloor(mS^{65})^{1/65}\rfloor$. After performing 512 adjacent term operations on the entire table and subtracting the previous value, 513 integers $v_j$ are obtained. According to the binomial formula, the absolute value of the difference between $v_j$ and $S\nabla^{512}f(513+j)$ does not exceed $E=2^{512}\binom{1024}{511}$. Check each term individually for $v_j>E$. Let $L_j=\lfloor((v_j-E)S^{63})^{1/64}\rfloor$, $H_j=1+\lfloor((v_j+E)S^{63})^{1/64}\rfloor$. For the lower bound of $SN$, take $L_j$ for even terms and $H_j$ for odd terms. For the upper bound, make the opposite choice, and then perform the two strict integer-coefficient comparisons above. Appendix E provides the complete set of code, and each integer root is verified by the bracketing of two adjacent integer powers. This finite certificate does not rely on the following analytical asymptotic arguments. The second set of calculations uses 2176 bits, with binomial and direct methods for propagating the input interval over each inner difference, thereby independently obtaining the same two rational endpoints. Using $\ell=1300,\ p=65/64,\ n=1301$, and the 5300-bit bounded integer root method, the corresponding normalized numerator can be placed within $(-204275799441,-204275799440)\,10^{-18}$. This example provides another set of parameters, and the main counter-example only requires 512 orders.

<a name="s034-04"></a>

### Nuclear and difference equations

Set $s=1-1/p\in(0,1/2)$, $r=p-1\in(0,1)$, $g(y)=y^s\prod_{j=1}^{\ell-1}(y-j)$. Define $\Re z>0$.

$$
F_\ell(z)=\ell^{1-s}\int_0^\infty\frac{t^s}{(t+z)(t+z+\ell)}\prod_{j=1}^{\ell-1}\frac{t+j}{t+z+j}\,dt.
$$

Multiplying by a positive factor $(\sin(\pi s)/\pi)\ell!\,\ell^{s-1}$ yields $\nabla^\ell g(\ell+z)$. During verification, substitute $y^s=(\sin(\pi s)/\pi)\int_0^\infty t^{s-1}y/(y+t)\,dt$ and divide by the polynomial quotient of $y+t$. The $\ell$ th order difference is eliminated, and the remainder cancels out with the difference sign. Write $D_\ell f(n)=\sum_{j=0}^\ell(-1)^j\binom{\ell}{j}f(n+j)$. Due to the denominator $g(\ell+1)^r>0$, the required sign is exactly equal to the sign of $D_\ell(F_\ell^r)(1)$. Along the positive axis core, it is strictly positive. Take the positive real power. After fixing $c>0$, the second outer circle estimate in [Section 30](proof.md#s030) is applied using $Z=-z$, since $\Re z\ge c$ implies $|Z-\ell|\ge\ell$. The bounded part of this half-plane is locally consistent by $F_\ell\to\mathrm B(z+s,1-s)$, and if $\ell,|z|$ tends to infinity simultaneously, the rotation integral in [Section 30](proof.md#s030) yields $F_\ell(z)/z^{s-1}\to\Gamma(1-s)$. Neither limit is zero, so a single-valued holomorphic positive real power can be taken in this half-plane with sufficient high order. This outer circle estimate only requires $0<s<1$. Moreover, $|F_\ell(z)|\le F_\ell(c)$ is directly given by the modulus of the denominators in the positive real integral.

<a name="s034-05"></a>

### Sign of the limiting expression

Take $0<c<1-s$ with $c<1$ and write $B(z)=\mathrm B(z+s,1-s)$,

$$
D(z)=\int_0^\infty t^{s-1}\left(\frac{\Gamma(t+z)}{\Gamma(t)}-t^z\right)dt.
$$

Valid for a fixed positive integer $n$

$$
\lim_{\ell\to\infty}\ell^{n+s}D_\ell(F_\ell^r)(n)=J_n=\frac{r}{2\pi i}\int_{\Re z=c}\Gamma(n-z)B(z)^{r-1}D(z)\,dz.
$$

The straight line is always from bottom to top. Take $c<n$. Do not first replace $F_\ell$ with the pointwise limit, and then take the order of the difference that varies with $\ell$. The two cases are handled separately below.

Write the integral as $\ell^{1-s}\int t^{s-1}(t+\ell)^{-1}[\Gamma(t+z)/\Gamma(t)] [\Gamma(t+\ell+1)/\Gamma(t+\ell+1+z)]\,dt$. Replace the two square brackets with $t^z$ and $(t+\ell)^{-z}$, and the result is exactly $B(z)$. Fixing $z$ on the straight line gives $\ell^{s+z}(F_\ell-B)\to D(z)$. Specifically, the last value differs from the relative $(t+\ell)^{-z}$ by $O((1+|z|^2)/(t+\ell))$, which is consistent within $|\Im z|\le A\log\ell$. It generates the error of $O((1+|z|^2)/\ell)$ in $F_\ell$ due to $|\Gamma(t+z)/\Gamma(t)|\le\Gamma(t+c)/\Gamma(t)\le t^c$. The absolute value of the first square bracket minus $t^z$ is at most $C t^c\min(1,(1+|z|^2)/t)$. This is derived from the Gamma ratio estimate at $t\gg1+|z|^2$ and the triangle inequality for the remaining regions. It is integrable when multiplied by $t^{s-1}$. Due to $s+c<1$, the dominant convergence yields the stated limit. On the growing vertical segment, it also gives $\ell^{s+c}|F_\ell-B|\le C(1+|z|^2)$. Moreover, $|B(c+iy)|\asymp(1+|y|)^{s-1}$ implies that $F_\ell/B\to1$ is consistent on this segment, and its real powers can be expanded along the line.

The Nörlund–Rice contour formula can be directly obtained from the residue theorem here. Integrate along $\Re z=c$ with $f(z)K_\ell(z)$, where $K_\ell(z)=\ell!\,\Gamma(n-z)/\Gamma(\ell+1+n-z)$, and then close to the right to obtain $D_\ell f(n)$. For $f=F_\ell^r$ or $B^r$, the closing is valid because both functions are bounded at $\Re z\ge c$, and the kernel decays according to $|z|^{-\ell-1}$ at infinity. Fix $z$ and then $\ell^{n-z}K_\ell\to\Gamma(n-z)$. In $z=c+iy$, $\ell^{n-c}|K_\ell|\le C\prod_{j=0}^{\ell}(1+y^2/(n-c+j)^2)^{-1/2}$. When $1\le |y|\le\ell$, a constant multiple of $|y|$ factors yield $Ce^{-c_0|y|}$. When $|y|>\ell$, retain two factors to control the integrable tail, and the rest give $Ce^{-c_0\ell}$. After selecting a sufficiently large $A$, the integral of $|y|>A\log\ell$ multiplied by $\ell^{n+s}$ can be neglected. The power difference on the growth segment, multiplied by $\ell^{s+c}$, grows at most according to a fixed polynomial of $|y|$. Substituting the pointwise limit of the upper segment into the contour formula of $F_\ell^r-B^r$ yields $J_n$ on the right side.

Final processing baseline $B^r$. Move the line to the left to $d=-s-\eta>-1$, where $\eta>0$ is sufficiently small. There are $|B(-s-v)^r|\le C v^{-r}$ on both sides of the real-axis cut of the first pole $-s$, and no other Gamma singularities or zeros fall within the region. The absolute value of the cut integral is at most $C\ell^{-n-s}\int_0^\eta \ell^{-v}v^{-r}dv=O(\ell^{-n-s}(\log\ell)^{r-1})$, and the new line contributes $O(\ell^{-n-s-\eta})$. Due to $r<1$, the baseline indeed disappears at the selected scale. All these limits are first fixed at $p$, without being consistently extended to $p=2$.

<a name="s034-06"></a>

### The limit is strictly negative

For $0<a\le1$, first remove $B^{r-1}$, and calculate

$$
H(a)=\frac1{2\pi i}\int_{\Re z=c}\Gamma(1-z)a^zD(z)\,dz
=\Gamma(1+s)\left(\frac{a}{(1+a)\log^{\,1+s}(1+a)}-a^{-s}\right).
$$

The integrable difference bounds and the vertical line exponential decay of Gamma allow for the reordering of $t$ and $z$. For a fixed $t>0$, the Mellin inversion of the two terms is respectively $t a(1+a)^{-1-t}$ and $ta e^{-ta}$. Integration yields a closed form. Only the monotonicity of this real function is used thereafter.

In fact, $H(0+)=0$ and $H$ are strictly decreasing. Write $x=\log(1+a)/a\in[\log2,1)$. After taking the closed derivative, $H'<0$ is equivalent to $1-x+s>s(1+a)^2x^{s+2}$. The right-hand side divided by the left-hand side increases strictly with $s\in(0,1/2]$, because its logarithmic derivative is $(1-x)/[s(1-x+s)]+\log x>0$. $x>2/3$ and $-\log x\le(1-x)/x$ can be used. Therefore, it suffices to prove $3-2x>(1+a)^2x^{5/2}$. Set $v=a/(2+a)\in(0,1/3]$, then $x=(1-v)\operatorname{arctanh}(v)/v\le(3-2v^2)/[3(1+v)]$, which comes from the Taylor series of $\operatorname{arctanh}$. Square the denominator at this upper bound, and require

$$
Q(v)=27(3+9v+4v^2)^2(1-v)^4-(1+v)(3-2v^2)^5>0.
$$

Appendix E provides the integer polynomial certificate, including $v=1/3$ endpoints.

By the beta integral and binomial expansion, $B(z)=\sum_{j\ge0}(s)_j/[j!(z+s+j)]$ is a non-zero Stieltjes function. According to the theorem of Schilling, Song, and Vondraček on complete Bernstein functions [R59](references.md#r59), its inverse is a complete Bernstein function, and taking the $1-r\in(0,1)$ th power of it remains a complete Bernstein function. Thus $B^{r-1}=b+\int_{(0,\infty)}(1-e^{-zu})\,\mu(du)$, $b=B(0)^{r-1}>0$, $\int\min(1,u)\,\mu(du)<\infty$. There is no linear drift term, since on the positive axis $B(x)^{r-1}=O(x^{(1-s)(1-r)})=o(x)$. Using $|1-e^{-zu}|\le C(1+|\Im z|)\min(1,u)$ and the aforementioned integration limits, the order is reversed to obtain $J_1/r=bH(1)+\int[H(1)-H(e^{-u})]\,\mu(du)<0$. This completes the proof of Theorem 24.

<a name="s034-07"></a>

### Visible quantifier differences

The explicit exponent $p=3/2$ can be taken. In this case, the conclusion ensures that all sufficiently high orders are negative at $n=\ell+1$. The proof does not provide the first failing order. Appendix E uses integer root approximation to directly compute $\ell=16,32,64,128,256$, and this value remains strictly positive for these five orders. Such small-order calculations are consistent with the asymptotic proof. The classical positive leading term at the far ends of each fixed order remains valid. Previous proofs of full real parameters for orders 1 to 7, the large real exponent results for each order, and the original author’s integer exponent theorem have not been refuted.

<a name="s043"></a>

## 43. The first sign change near exponent two

<a name="s043-01"></a>

### Theorem 32 (First failing order at a fixed exponent and offset)

Fix $p=16385/16384$ and evaluate the alternative weight only at $n=\ell+1$. The first failure occurs at order 359. For each $\ell=1,\ldots,358$ the weight at this site strictly exceeds the classical Birman weight. At $\ell=359$ it is strictly negative. After removing the positive factorial factors in [Section 34](proof.md#s034), its numerator $N$ satisfies

$$
-591744463575/10^{23}<N<-591744463574/10^{23}.
$$

No minimum over all exponents and lattice sites is asserted. At order 359 and the same offset the sign is also negative for $p=65537/65536$ and positive for $p=4097/4096$. The certificate P018 in Appendix G tests every preceding order for $p=16385/16384$.

<a name="s043-02"></a>

### Recurrence of certificates

Set $s=1-1/p=1/16385,\ r=p-1=2^{-14}$. Let $G_\ell(m)=\nabla^\ell[x^s\binom{x-1}{\ell-1}](\ell+m)$, $m\ge1$. By using the product formula for binomial differences, $\ell G_{\ell+1}(m)=(m+1)G_\ell(m+1)+(\ell-m)G_\ell(m)$. Simply substitute $\binom{x-1}{\ell}=(x-\ell)\binom{x-1}{\ell-1}/\ell$ into it. Applying the same recurrence to the integer input table still yields an exact division. The total input error after reaching the given order can be controlled by multiplying the maximum original error with $2^\ell\binom{2\ell}{\ell-1}$ using the original difference equation. After performing 14 directed rounding operations on the inner positive interval to obtain an integer square root, take the correct signs for the upper and lower bounds in the outer two-sum operation.

Compute $x^s=\exp((\log x)/16385)$ with rational fixed-point bounds. For $z=N/D\le1/3$ use $2\operatorname{atanh}z=2\sum_{i\ge1} z^{2i-1}/(2i-1)$. Round each multiplication and integer division downward at scale $S=2^B$. The multipliers are at most $1/9$ and have small truncation errors, giving scaled error at most 2 in each power. Once the approximant vanishes, the scaled error for the remaining exact tail is at most 4. The non-zero number of cycles does not exceed $B$. Let $6B+10$ be the conservative error of the entire series. $v=2^h(v/2^h)$ is further divided according to $j=\lfloor16v/2^h\rfloor$, and the three logarithms correspond to $2$, $j/16$, and $16v/(j2^h)$ respectively. The exponential Taylor series at fixed points has a input less than $1/2$. The error is scaled by at most 2 term by term, and the tail is less than 4. The initial logarithmic error is amplified according to $\exp(x)\le2$. The code incorporates these bounds. At $\ell\le358$, the classical comparison threshold is $[(s)_\ell/(\ell+1)^\ell]^p[\ell(\ell+1)^s]^r < (101/100)s(\ell-1)!/(\ell+1)^\ell$, as defined by $\prod_{h=1}^{\ell-1}(1+s/h)\le e^{s H_{\ell-1}}$ and $sH_{\ell-1}+r\log\ell+rs\log(\ell+1)<0.001$. The order-by-order certificate actually compares this slightly larger rational bound.

<a name="s043-03"></a>

### The limit as the exponent decreases to one

Fixed order and offset $m\ge1$, let $A_\ell(m)=\nabla^\ell[\binom{x-1}{\ell-1}\log x](\ell+m)>0$. It also equals $G_\ell(m)/s$ at $s\downarrow0$. Positivity arises from the corresponding expression of the positive kernel in $s=0$ in [Section 34](proof.md#s034). The numerator after removing the positive factor $s^r$ is $P(s)=\sum_j(-1)^j\binom\ell j\exp[r\log(G_\ell(m+j)/s)]$. It is real and analytic near zero, $P(0)=0$, $P'(0)=D_\ell(m):=\sum_j(-1)^j\binom\ell j\log A_\ell(m+j)$. The first coefficient of the improvement over the classical weight is $D_\ell(m)-(\ell-1)!/(\ell+m)^\ell$. If the first term is exactly zero, the first non-zero Taylor term can be used for determination. Such a term must exist. Otherwise, the analytic extension would violate the strict positivity or strict improvement condition of $p=2$. At the boundary $m=0$, there is a term without a $s$ factor, and the normalized numerator is $r\log(1/s)+O(r)>0$.

In a separate fixed-point interval computation, $D_\ell(1)$ is positive at $\ell=1,\dots,358$ and negative at $\ell=359,\dots,550$. For $m=2,3,4,5,8$ the sign remains positive through order 550. In particular $1.7714089169\cdot10^{-8}<D_{358}(1)<1.7714089173\cdot10^{-8}$, whereas $-1.8208316353\cdot10^{-7}<D_{359}(1)<-1.8208316351\cdot10^{-7}$. These endpoint derivative checks are independent of the finite counterexamples with a fixed rational exponent.

<a name="s043-04"></a>

### High-order differences at fixed interior sites

Use $F_\ell,B_s(z)=\mathrm B(z+s,1-s)$ from [Section 34](proof.md#s034), and the alternating difference operator $\mathcal D_\ell f(m)$. Fix $p>2,\ m\ge1$. At this lattice point the alternative weight strictly exceeds the classical weight for all sufficiently large orders. The Rice estimate of the difference kernel in [Section 34](proof.md#s034) in the proof gives $\mathcal D_\ell(F_\ell^r-B_s^r)(m)=O(\ell^{-m-s})$ for any fixed $r=p-1>0$. The leading term $\mathcal D_\ell B_s^r(m)$ is then strictly greater than any constant multiple of this order. Specifically, the Laplace density of $B_s$ is $e^{-st}(1-e^{-t})^{-s}$, which is not less than $e^{-st}$. $B_s$ is a positive Stieltjes function and is therefore logarithmically completely monotone. Its positive powers are completely monotone, so $B_s^{r-1}=\mathcal L\mu$, $\mu\ge0$. $\int e^{at}d\mu=B_s(-a)^{r-1}$ holds for $0\le a<s$ (with expansion at the zero point and monotonic convergence), when $a\uparrow s$ is unbounded. Thus, the convolution density is not less than $e^{-st}\int_0^t e^{su}d\mu(u)$. By integrating $e^{-mt}(1-e^{-t})^\ell$ with respect to $\log\ell\le t\le1+\log\ell$, the conclusion is obtained. According to the positive scaling in [Section 34](proof.md#s034) and the asymptotic behavior of the Gamma ratio with fixed $m$, the original weight only requires multiplying by a positive factor of the same order as $\ell^{-mr}$. The classical weight $[(s)_\ell/(\ell+m)^\ell]^p$ decays exponentially.

$m=0$ when, $F_\ell(0)=B_s(0)$ are exactly equal. Thus, the difference of two powers can be further treated using Rice’s estimation on $0<c<1-s$’s line, and the residues at node 0 cancel each other. The convolution argument in $p>2$ remains valid. For $1<p<2$, in the limit formula of [Section 34](proof.md#s034), $\Gamma(1-z)$ is replaced by $\Gamma(-z)$, and the corresponding real function is $H_0(a)=\Gamma(s)[\log(1+a)^{-s}-a^{-s}]>0$. Derived from $a/\log(1+a)=\int_0^1(1+a)^v\,dv\le1+a/2<(1+a)^{2/3}\le(1+a)^{1/(1+s)}$ ( $0<a\le1$), the derivative yields $H_0$ which is strictly increasing. In [Section 34](proof.md#s034), both the constant term and the difference $H_0(1)-H_0(e^{-u})$ in the complete Bernstein representation are positive. The baseline multiplication $\ell^s$ tends to zero. Therefore, all fixed $p>1$ strictly improve the classical weight at the outermost boundary $n=\ell$ of sufficient order, including the originally known $p=2$. The symbolic conclusions of the outermost boundary and the first interior site cannot be exchanged.

<a name="s043-05"></a>

### Real parameter transition near $p=2$

Take the true parameter vectors $p\to2$ and $(2-p)\log\log\ell\to\lambda\in\mathbb R$, and let $\delta_*=1-1/[2(\log2)^{3/2}]\in(0,1)$. Then

$$
\ell^{1+s}\mathcal D_\ell(F_\ell^r)(1)\ \longrightarrow\ \Gamma(3/2)\big(e^{-\lambda}-\delta_*\big).
$$

The difference kernel proof in [Section 34](proof.md#s034) is consistent when $s$ lies in the immediate neighborhood of $1/2$, and $r$ lies in the immediate neighborhood of 1. Fix $0<c<1-\sup s$. The Gamma ratio, truncation, and no-zero estimates can be obtained using a unified constant on the compact set. Hence, the limit of the difference kernel is directly given by $H(1)$ in $-\Gamma(3/2)\delta_*$ for $s=1/2,r=1$. For the baseline, subtract $(z+s)^{-r}$ from $B_s(z)^r$. Since the beta pole residue is 1, the remainder near the tangent line is $O(|z+s|^{1-r})$. Shift the line to the left according to [Section 34](proof.md#s034), and its contribution is $O(\ell^{-1-s}(\log\ell)^{r-2})$ plus a smaller exponential term. The difference of the model to be subtracted is $\Gamma(r)^{-1}\int_0^\infty e^{-(1+s)t}(1-e^{-t})^\ell t^{r-1}dt$. Setting $t=\log\ell+u$ yields the main term $\Gamma(1+s)\ell^{-1-s}(\log\ell)^{r-1}/\Gamma(r)$. The left tail of the integral is controlled by $(1-e^{-t})^\ell\le e^{-\ell e^{-t}}$, while the right tail is controlled by $e^{-(1+s)t}$. $t$ less than 1 can be directly replaced by $1-e^{-t}\le t$.

Therefore, the real critical parameter is $\lambda_*=-\log\delta_*\approx2.0131046735$. The limiting signs on both sides are opposite, and continuity ensures that in any fixed neighborhood, there exists at least one true zero point for all sufficiently high orders. The limiting parameter of the zero points in any bounded transition interval must be $\lambda_*$. This neither proves uniqueness of zeros of finite order nor classifies all lattice points of $p\ge2$.

<a name="s043-06"></a>

### Supplementary calculations for taking the limit in the opposite direction

For a fixed $m\ge1$, the endpoint derivative satisfies $\lim_{\ell\to\infty}\ell^mD_\ell(m)=-2^{-m}\int_0^1(v)_m2^{-v}dv<0$. In particular, $m=1$ gives $(\log2-1)/(4(\log2)^2)$. In [Section 34](proof.md#s034), after dividing by $r$ and setting $r,s\to0$, the limit weight factor is $1/B_0(z)=z$, $B_0(z)=1/z$. Directly use $s=0$ for the same Rice estimate on $\log F_\ell$, with a baseline $\mathcal D_\ell[-\log z](m)=O(\ell^{-m}/\log\ell)$. In $\Re z=c>0$’s rotation integral, to control the small variable end of $s=0$, the factor $j\ge2|z|(v+1)$ is retained, and their modulus is at most $e^{-\kappa c/j}$. Thus, adding one $\min(1,((v+1)|z|/\ell)^{\kappa c})$ is sufficient to eliminate logarithmic losses. The real axis inversion function $H_{m,0}(a)$ has an exponential generating function $\sum_{m\ge1}H_{m,0}(a)x^m/m!=\log[(1-x)\log(1+a)/\log(1+a(1-x))]$ (by summing the two Mellin kernels separately and applying the Frullani integral). Differentiating $a$ at one gives $1/(2\log2)-(1-x)/[(2-x)\log(2-x)]$. The latter fraction equals $\int_0^1(2-x)^{-v}dv$, so coefficient comparison proves the claim. This negative limit and the continuity of $J_m/r$ from [Section 34](proof.md#s034) at $s=r=0$ also imply that for any prescribed $M$ there exists $\varepsilon_M>0$ such that, for each fixed $1<p<1+\varepsilon_M$, all sufficiently high orders are simultaneously negative at $n=\ell+1,\ldots,\ell+M$. The quantifiers here cannot be replaced by a unified lower-order threshold.

<a name="s043-07"></a>

### Another remote limit

$c_s=\sin(\pi s)/\pi$. The exact multiplier for restoring the true power is $c_s^r[\ell/(\ell+m)]^{sr}\binom{\ell+m-1}{m}^{-r}$, which is multiplied by $\mathcal D_\ell F_\ell^r(m)$. When the order is fixed and $N=\ell+m\to\infty$, the classical power and the true power have the same order. In this case, the next term needs to be compared. For $\ell\ge2$, set $\gamma=\ell-1+s,\ A=-\ell(\ell-1)/2$. Taking $g(N)=N^\gamma(1+A/N+O(N^{-2}))$ as the forward and backward differences, the relative correction coefficient for the inner layer is $(s-1)(A/\gamma-\ell/2)$. Taking the $r$ th power, performing outer differences and dividing by $g^r$ yields

$$
\widetilde\rho_N=[(s)_\ell]^p N^{-\ell p}\left(1+\frac{\ell(\ell-1)}{2N}\left[\frac{\ell+s}{\ell-1+s}+r\right]+O(N^{-2})\right).
$$

The expansion can be obtained by applying the binomial series term by term for each fixed integer shift. Therefore, any fixed-order $\ell\ge2$ sufficient condition provides a strict improvement. The first-order correction is zero, and a strict improvement requires the use of known first-order results.

<a name="s051"></a>

## 51. A unique critical exponent at each interior lattice site

<a name="s051-01"></a>

### Theorem 39

For any fixed integer $m\ge1$, when $\ell$ is sufficiently large, the actual Birman weight $\widetilde\rho^{(\ell,p)}_{\ell+m}$ in the cited paper changes sign exactly once with respect to $p$ at $1<p\le2$. Write $p_{\ell,m}$ for the zero. The weight is negative to its left and positive to its right. Set $s=1-1/p$, $r=p-1$ and $L=\log\ell$.

$$
p_{\ell,m}=2-\frac{-\log d_m}{\log\log\ell}+o(1/\log\log\ell),\qquad 0<d_m<1,\qquad d_m\sim\frac1{8m}.
$$

Here $d_1=1-[2(\log2)^{3/2}]^{-1}$, so the coefficient of the first interior site is $-\log d_1\approx2.0131046735$. This represents the uniqueness and full shift generalization of [Section 43](proof.md#s043)’s real critical window. The positive denominator used in Štampach–Waclawek’s original definition [R26](references.md#r26) does not affect sign change.

<a name="s051-02"></a>

### Difference kernel and real function

Continue with $F_\ell$ and $\mathcal D_\ell$ from [Section 34](proof.md#s034). Let $B_s(z)=\Gamma(z+s)\Gamma(1-s)/\Gamma(z+1)$, $D_s(z)=\int_0^\infty t^{s-1}[\Gamma(t+z)/\Gamma(t)-t^z]dt$, and take $0<c<\min(m,1-s)$:

$$
J_m=\frac r{2\pi i}\int_{\Re z=c}\Gamma(m-z)B_s(z)^{r-1}D_s(z)\,dz.
$$

Let $rB_s^{r-1}$ be removed and multiply by the integral of $a^z$, resulting in $H_m(a)$. Its inverse real integral is $\int_0^\infty t^{s-1}[(a/(1+a))^m(t)_m(1+a)^{-t}-a^mt^m e^{-at}]\,dt$. Taking an exponential generating function of $m$ yields $\sum_m H_m(a)x^m/m!=\Gamma(s)f_s(a(1-x))$ and $f_s(t)=[\log(1+t)]^{-s}-t^{-s}$. Therefore, $H_m=\Gamma(s)(-1)^m a^m f_s^{(m)}(a)$, $H'_m=\Gamma(s)(-1)^m a^{m-1}(a f_s')^{(m)}(a)$, and $a f_s'=s[a^{-s}-a/((1+a)\log^{1+s}(1+a))]$.

<a name="s051-03"></a>

### Each offset kernel is negative

For $0<s\le1/2$, $h(t)=t/\log(1+t)=\int_0^1(1+t)^u\,du$ is a completely Bernstein function. $h^s$ also belongs to this category. Thus $(h^s-1)/t$ is a Stieltjes transformation, and its measure is supported on $[1,\infty)$ (which is real analytic on $(-1,0)$ with no poles at the zeros. No constant drift due to $h^s=o(t)$). Refer to the previous theorem on the representation of Bernstein functions [R79](references.md#r79). $f_s$ Therefore, it is the positive mixture of $g_u(t)=t^\alpha/(t+u)$, $\alpha=1-s,\ u\ge1$. Let $x=a/(a+u)\le1/2,\ b_j=(-1)^{j-1}\binom\alpha j>0$. There

$$
(-1)^m a^m g_u^{(m)}(a)/m!=-g_u(a)A_m(x),\quad A_m(x)=\sum_{j=1}^m b_j x^{m-j}-x^m.
$$

$A_m>0$ is given by $\alpha\ge x$ and the remaining positive terms (the equality at the endpoints of a single term does not affect the positive mixture). $m\ge4$ at $A'_m(x)/x^{m-2}\ge(m-1)\alpha+(m-2)\alpha(1-\alpha)-m/2\ge(m-4)/4$, and $g'_u\ge0$. The integration yields $H_m<0,\ H_m'<0$ at $0<a<1$.

To verify $m=1,2,3$ under $H'_m<0$, let $x=\log(1+a)/a,\ b=1+s$, $P_m(z)=\sum_j c_{mj}(b)_j z^{m-j}$, where $c_{mj}=[t^j]\prod_{h=1}^m(t+h)$. Differentiating the above $a f_s'$ with respect to the denominator yields

$$
P_m(ax)-m(1+a)xP_{m-1}(ax)-(s)_m(1+a)^{m+1}x^{m+1+s}>0.
$$

Let $v=a/(2+a)\le1/3$. From the $\operatorname{arctanh}$ series, we have $x_-=(1-v)(1+v^2/3)\le x\le x_+=x_-+v^4/[5(1+v)]$. Positive terms are denoted by $x_-$, negative terms by $x_+$, and $x^s\le1-s+sx$. $m=1$ is then minus the second-order upper bound of $s(1-s)(1-x)^2/2$ (which remains positive and increasing). After substituting $v=U/[3(1+U)]$ and $s=W/[2(1+W)]$, the integer polynomial in expansion H of Appendix H has a clear denominator. All three sets of non-zero coefficients are positive, with the number of terms being 72, 75, and 118 respectively. The degree pairs are $(18,3),(19,3),(24,4)$. The highest positive degree corresponds to the endpoint of $a=1,s=1/2$, and no numerical sampling is required. Therefore, each $m\ge1$ exhibits a strict decreasing behavior. For $0<r<1$, substituting the complete Bernstein representation of $B_s^{r-1}=b_0+\int(1-e^{-zt})d\mu$ yields $J_m/r=b_0H_m(1)+\int[H_m(1)-H_m(e^{-t})]d\mu<0$.

<a name="s051-04"></a>

### Real parameter consistency estimation and uniqueness

Write $K_\ell(z)=\ell!\,\Gamma(m-z)/\Gamma(\ell+1+m-z)$, $E_\ell=\ell^{s+z}(F_\ell-B_s)$, $\xi=\ell^{-s-z}E_\ell/B_s$. The difference term $\ell^{m+s}\mathcal D_\ell(F_\ell^r-B_s^r)(m)/r$ in [Section 34](proof.md#s034) is integrated over $|\Im z|\le A L$ as $\ell^{m-z}K_\ell E_\ell B_s^{r-1}U_r(\xi)$, $U_r(z)=((1+z)^r-1)/(rz)$ (extended at zero). For $s$ in the neighborhood of $1/2$, and $r$ in the neighborhood of 1, this expression and its two real partial derivatives are uniformly bounded. Specifically, in the integration of $E_\ell$, the common factor is $t^{s-1}(1+t/\ell)^{-1-z}$, which is then multiplied by $[\Gamma(t+z)/\Gamma(t)-t^z]$ and $\Gamma(t+z)/\Gamma(t)[(t+\ell)^z\Gamma(t+\ell+1)/\Gamma(t+\ell+1+z)-1]$ and added together. Differentiating $s$ only introduces $\log t$, without producing $\log\ell$. The result still has a polynomial bound at mid-frequencies. $\log\ell$ in $\partial_s\xi$ is absorbed by $\ell^{-s-c}$. In the high-frequency region, use $|\partial_s F_\ell(c+iy)|\le C$ (the original value is taken absolute, plus one factor $|\log(t/\ell)|$. Alternatively, $t=\ell u$). There is no zero estimate in the right half-plane, denoted as $|F_\ell|\gtrsim(1+|y|)^{s-1}$. The logarithmic branch is continuous in the compact segment, and the ratio of positive multiples of $|z|$ and $z^{s-1}$ approaches 1. Thus, only fixed polynomial or logarithmic losses occur. The Rice kernel index tail controls its integration. Throughout the argument, only $z$ is a complex variable.

The baseline is subtracted by $(z+s)^{-r}$ from $B_s^r$. Write $w=z+s$, $T_s(w)=w B_s(w-s)=\Gamma(1+w)\Gamma(1-s)/\Gamma(1-s+w)$. The residual on the curve is $w^{-r}(T_s(w)^r-1)$, $T_s(w)^r-1=O(r|w|)$. Differentiating with respect to $r$ results in at most one pair of numbers. Differentiating with respect to $s$ at $w$ does not affect $L$. When $\Gamma$ normalization kernel is compared with $s$, the $L$ term involving logarithmic derivatives cancels out. Therefore, the real partial derivative of the baseline margin (after $r$) is $O(L^{r-2}(1+\log L))$. The positive real integral of the model is exactly $L^{r-1}C_\ell(s,r)$ after $r$, where

$$
C_\ell=\Gamma(1+r)^{-1}\int_{-L}^{\infty} e^{-(m+s)u}(1-e^{-u}/\ell)^\ell(1+u/L)^{r-1}du\ \longrightarrow\ \Gamma(m+s)/\Gamma(1+r).
$$

Both real partial derivatives are bounded: In $t=L+u\le1$, $(1-e^{-t})^\ell\le(1-e^{-1})^{\ell-1}t$ can be used alone to cancel the power of small $t$, and in the remaining intervals, $u$ or $\log(1+u/L)$ can be multiplied to obtain a dominant estimate.

Thus, for each bounded $\lambda=(2-p)\log L$ interval, $\ell^{m+s}\mathcal D_\ell F_\ell^r(m)/r$ converges to $\Gamma(m+1/2)(e^{-\lambda}-d_m)$ and $-\Gamma(m+1/2)e^{-\lambda}$ along with the first derivative of $\lambda$ at $d_m=-H_{m,1/2}(1)/\Gamma(m+1/2)$. $d_m>0$ has been proved. The first term in the inverse formula is strictly positive, and the second term integrates to $\Gamma(m+1/2)$ at $a=1$, hence $d_m<1$. The derivative of a strictly monotonic limit at a compact interval far from zero yields a unique crossing within that interval. To eliminate zero points outside the window, any subsequence of parameters can be chosen. $p$ holds for compact subsets of $(1,2)$, with the baseline approaching zero; $J_m/r$ is strictly negative. $p\to2$ whereas for $\lambda\to+\infty$, the model $L^{r-1}=e^{-\lambda}\to0$ and difference kernel remain negative. $p\downarrow1$ When $\log F_\ell-\log B_s$ is used to multiply two positive power interpolation integrals, $(F_\ell^r-B_s^r)/r$ can be estimated. Combined with the small segment product bound of the reverse limit in [Section 43](proof.md#s043), the logarithmic loss in $s=0$ is eliminated, and the limit is $-2^{-m}\int_0^1(v)_m2^{-v}dv<0$. The model baseline also approaches zero after $r$. This exhausts the subseries of $1<p\le2$, proving the assertion of fixed $m$.

<a name="s052"></a>

## 52. Width of the first negative region

<a name="s052-01"></a>

### Theorem 40

Fix $1<p<2$. When $\ell$ is sufficiently large, the outermost boundary $n=\ell$ is positive, and from $m=n-\ell=1$ onward, there is a continuous segment of negative weight. At least within $1\le m\le\ell^{1/256}$, all regions after this segment are positive, with at most one integer lattice point being exactly zero. For $S_{\ell m}=\ell^{m+s}\mathcal D_\ell F_\ell^r(m)/\Gamma(m+s)$, perform linear interpolation between adjacent integers. The only position of sign change is

$$
m_\ell=c_p(\log\ell)^{2-p}+(1-s)+\frac{(2-s)^{2-r}(5-3s)}{12}+o(1),\quad c_p=\frac{\Gamma(p)s(1-s)^{3-p}}2.
$$

Here $s=1-1/p$, $r=p-1$, and all error constants may depend on a fixed $p$. If the dominant term approaches an integer, this asymptotic formula alone cannot determine exactly which integer sign change occurs. This result resolves the issue of drift in the first negative region due to the order of the system, and by itself does not classify all $m>\ell^{1/256}$. The larger offsets are treated in Section 58.

<a name="s052-02"></a>

### The large shift of the limit difference kernel

Using $f_s$ in [Section 51](proof.md#s051), let $q_s(u)=\mathrm{Im}\, f_s(-u+i0)$ be denoted by this. By deforming the Cauchy contour to the negative axis, $m\ge1$ has

$$
H_m(a)=-\Gamma(s)m!/\pi\int_0^\infty q_s(av)(1+v)^{-m-1}dv.
$$

$u$ expands into $q_s(u)=\sin(\pi s)[s u^{1-s}/2+s(5-3s)u^{2-s}/24+O(u^{3-s})]$. On the positive axis, $q_s$ is bounded, and $u=1$ is continuous. Its derivative has a integrable bound at that point $C+C|u-1|^{-1}|\log|u-1||^{-1-s}$, and the integral at infinity is also absolutely integrable. For the first two terms, use the beta integral. The remainder divided by $\Gamma(m+s)$ is $O_s(m^{-3})$. Differentiating with respect to $1/2\le a\le1$ and $a$ still yields a term of the same order: the small $v$ can be expressed using a differentiable power series, while $v\ge1/2$ uses $u=av$ and the above integrability properties, with an exponential decay behavior according to $m$ at the tail. Therefore, the remaining term of $H_m(1)-H_m(e^{-t})$ has an additional $\min(1,t)$ that can be integrated over a Lévy measure. The complete Bernstein representation in [Section 51](proof.md#s051) now gives

$$
\frac{J_m}{\Gamma(m+s)}=-\frac C{m+s-1}-\frac E{(m+s-1)(m+s-2)}+O_{p}(m^{-3}),
$$

Among them $C=rs(1-s)^{2-r}/2$, $E/C=(2-s)^{2-r}(5-3s)/12$. The first two are given by $B_s(1-s)=1/(1-s)$ and $B_s(2-s)=1/[(1-s)(2-s)]$ respectively. Let $s=1/2,r=1$ be equivalent to $d_m\sim1/(8m)$ in the previous section.

<a name="s052-03"></a>

### The unified error between real differences and limits

Take $c=1/4$, $\epsilon=1/8,\ Y=\ell^{1/128}$. Thus, $Y\gg m+\log\ell$ is consistent for all $m\le\ell^{1/256}$. On the line of $|\Im z|\le Y$, the integration in [Section 51](proof.md#s051) gives $D_s,E_\ell=O((1+|y|)^2)$ and

$$
E_\ell-D_s=O\!\left(\ell^{-1/8}Y^{2+1/8}+\ell^{-1/4}Y^2\right).
$$

The first term uses $|(1+t/\ell)^{-1-z}-1|\le C(1+|y|)^\epsilon(t/\ell)^\epsilon$, and the $t$ integrals with near-zero and infinite values both converge. The second term uses the Gamma-Stirling bound and $s+c<3/4$. Meanwhile, $\ell^{m-z}K_\ell(z)=\Gamma(m-z)(1+O(Y^2/\ell))$ and $|\Gamma(m-z)|/\Gamma(m+s)\le C_s$. $1/|B_s|=O((1+|y|)^{1-s})$. The relative perturbation of powers is $O(\ell^{-1/4}Y^3)$. After accounting for the integration length, the error in the normalized difference kernel replaced by $J_m/\Gamma(m+s)$ does not exceed a constant multiple of $\ell^{-1/8}Y^{4+1/8}+\ell^{-1/4}Y^7+\ell^{-1}Y^6=O(\ell^{-1/16})$. In the high-frequency region, the Gamma factor is rotated by $\pi/4$ to obtain $\exp(O(m)-\pi|y|/4)$. The original Rice kernel retains a constant multiple of $|y|$ modulo factors for the exponential tail, while $|y|>\ell$ items are reserved for integrable functions $y^{-2}$. After fixing $p$, these estimates are sufficient to absorb the normalized powers.

<a name="s052-04"></a>

### Baseline

Write $L_m=\log[\ell/(m+s)]$. The first pole subtraction is given in $\Gamma(m+s+v)/\Gamma(m+s)\le C m^v$. Replacing $L$ in the segment with $L-\log m$ still yields $O(L_m^{r-2})$. The true integral of the model is denoted by $Z\sim\mathrm{Beta}(m+s,\ell+1)$, and $\mathbb E[(-\log Z)^{r-1}]$ is estimated. Gamma ratio is given in $\mathbb E[(\ell Z/(m+s))^{\pm1/2}]\le C$ and $\mathbb E[(1-Z)^{-2}]\le C$. Therefore, the probability beyond $|\log(\ell Z/(m+s))|\le C_K\log L$ is $O(L^{-K})$. The negative powers of the abnormal set are expressed using $-\log Z\ge1-Z$ and Cauchy–Schwarz, while those within the normal set are expanded directly. The normalized Beta ratio itself has only a relative error of $O(m^2/\ell)$. Thus, the baseline is $L_m^{r-1}/\Gamma(r)+O_p(L^{r-2}\log L)$. For fixed powers from $m$ to $L$, the previous term can be replaced by $L^{r-1}/\Gamma(r)$ while maintaining the same additive error.

<a name="s052-05"></a>

### Determination of crossing

Set $x_\ell=C\Gamma(r)L^{1-r}$. If $m$ is bounded, use the strict negativity of full offset as described in [Section 51](proof.md#s051). If $m\to\infty$ and $m/x_\ell$ maintain a fixed distance from 1, compare with the baseline and $-C/m$ to obtain the corresponding sign. Specifically, for $m\gg x_\ell$ and $L_m^{r-1}\ge L^{r-1}(1-o(1))$, these values are positive up to the aforementioned power range. If $m/x_\ell\to1$, combining the first two terms yields the adjacent $S_{\ell,m+1}-S_{\ell m}=C/m^2+O(m^{-3}+L^{r-2}\log L+\ell^{-1/16})>0$, due to $m^2L^{r-2}\log L=O(L^{-r}\log L)\to0$. Multiplying by $m^2$ gives the linear interpolation zero $x_\ell+(1-s)+E/C+o(1)$. The subsequence splitting eliminates the additional sign change in the middle. The classical weight is at most $e^{-c\ell}$ under the same normalization, because when $p$ is fixed, its original threshold contains $e^{-p\ell}$, and the additional multiplier for $m\le\ell^{1/256}$ is $e^{o(\ell)}$. The interpolation boundary of the classical right-hand rule differs from the zero-crossing boundary by $O(m^2e^{-c\ell})$, and it is not guaranteed that the nearest integer values of both are always the same.

<a name="s052-06"></a>

### $p>2$ One side

Each fixed $p>2$ has $\delta_p>0$, which strictly improves the classical weight on $0\le n-\ell\le\ell^{\delta_p}$ for all sufficiently high orders. Take $c=(1-s)/2,\ \epsilon=(1-s)/4$, and then take a sufficiently small $\delta_p$ to replace the upper frequency band with $Y=\ell^{2\delta_p}$, so that the errors of the various Stirling and Taylor polynomials remain $o(1)$. At this point, $B_s^{r-1}$ is the Laplace transform of a finite positive measure, and $J_m/r$ can be written as an integral of a positive measure with respect to $H_m(e^{-t})$. Its absolute value divided by $\Gamma(m+s)$ is bounded, and under large $m$, it equals $O(1/m)$. The lower bound for the baseline convolution density in [Section 43](proof.md#s043) is $e^{-st}M(t)$, $M(t)\uparrow\infty$. In the above Beta representation, the probability of $-\log Z\ge(1-\delta_p)L/2$ tends consistently to 1. Thus, after baseline normalization, it tends consistently to infinity, forming the dominant difference term. $m=0$ has been proven separately. This does not provide a unified constant for $p$ without an upper bound.

<a name="s057"></a>

## 57. An inverse kernel at a large offset

<a name="s057-01"></a>

### Theorem 44

Consider the alternative weight in [Section 34](proof.md#s034) $\widetilde\rho_N^{(\ell,p)}$, $N=\ell+m,\ s=1-1/p,\ r=p-1$. For each fixed real number $p\ge2$, there exists $\ell_0(p)$ such that all $\ell\ge\ell_0(p)$ alternative weights are optimal, and each $N\ge\ell$ strictly improves the classical weight $[(s)_\ell/N^\ell]^p$. For each fixed $1<p<2$ and sufficiently large orders, the boundary site $m=0$ strictly improves the classical weight. A single interval of negative weights starts at $m=1$. After this crossing determined in [Section 52](proof.md#s052), no negative weight exists for all integer semi-axes. The boundaries compared with the classical weight are also given in [Section 52](proof.md#s052), and each boundary has at most one exactly equal inner lattice. The two critical integers must be determined separately. The original definition and problem are described in Štampach–Waclawek Conjecture 5.6 [R26](references.md#r26).

[Section 52](proof.md#s052) has demonstrated the sign classification of $1<p<2$ up to $m\le\ell^{1/256}$, including the zero points of linear interpolation

$$
m_\ell=c_p(\log\ell)^{2-p}+(1-s)+(2-s)^{2-r}(5-3s)/12+o(1),\qquad c_p=\Gamma(p)s(1-s)^{3-p}/2.
$$

This section shows a strict improvement within the range of $\ell^{\delta_p}$ for a fixed $p>2$. The following proof demonstrates that for any fixed $0<\varepsilon<1$, all $m\ge\ell^\varepsilon$ are strictly improved. The constants in the error bound may depend on $p,\varepsilon$.

<a name="s057-02"></a>

### Normalization

Set $c_s=\sin(\pi s)/\pi,\ r(1-s)=s$, $E$ represents forward translation, $D=1-E$. Take $g(x)=x^s\prod_{j=1}^{\ell-1}(x-j)$, and fill in zeros in the integer $x<\ell$. Use

$$
F_\ell(z)=\ell^{1-s}\int_0^\infty\frac{t^s}{(t+z)(t+z+\ell)}
\prod_{j=1}^{\ell-1}\frac{t+j}{t+z+j}\,dt,\qquad B_s(z)=\frac{\Gamma(z+s)\Gamma(1-s)}{\Gamma(z+1)}.
$$

According to $x^s=c_s\int_0^\infty xt^{s-1}/(x+t)\,dt$, divide $x\prod(x-j)$ by $x+t$ and compute the $\ell$ th forward difference of the remainder to obtain $(E-1)^\ell g(m)=c_s(\ell-1)!\ell^sF_\ell(m)$, $m\ge0$, and $F_\ell(0)=B_s(0)$. By the definition of the original weight, the actual weight equals

$$
c_s^r(\ell/N)^{sr}\binom{N-1}{m}^{-r}D^\ell(F_\ell^r)(m).
$$

$F_\ell$ Can also be written as $\ell^{1-s}\int t^{s-1}(t+\ell)^{-1}\frac{\Gamma(t+z)}{\Gamma(t)}\frac{\Gamma(t+\ell+1)}{\Gamma(t+\ell+1+z)}\,dt$. Taking $t=\ell y$ and replacing the two ratios with $t^z,(t+\ell)^{-z}$ yields $B_s(z)$. The boundary of the Gamma ratio on the compact set in the right half-plane is given as $F_\ell\to B_s$ locally uniformly. $t<1$ contributes to $O(\ell^{-s-\inf\Re z})$.

<a name="s057-03"></a>

### Unified high-frequency expansion

Let $w=1/z,\ A_\ell(w)=z^{1-s}F_\ell(z)$, and rotate the integral ray to $t=zv$. There are no poles within the sector traversed. The integral of the large circular arc is $O(R^{s-1})$, thus

$$
A_\ell(w)=\ell^{1-s}\int_0^\infty
\frac{v^s}{(1+v)(1+v+\ell w)}\prod_{j=1}^{\ell-1}\left(1-\frac1{1+v+jw}\right)\,dv.
$$

$A_\ell(0)=\Gamma(1-s)d_\ell$, where $d_j=\Gamma(j+s)/(\Gamma(j)j^s)=1+O(1/j)$. For each fixed $k$, there exists $|A_\ell^{(k)}(w)|\le C_{k,s}$. And for sufficiently large $\ell$ and $\Re w\ge0,\ |w|\le w_0$, they are consistent.

To prove this, set $H=\ell|w|$. When $v\ge\max(1,H)$, the multiplier $q_j=1-(1+v+jw)^{-1}$ satisfies $|q_j|^2=1-(1+2v+2j\Re w)/|1+v+jw|^2\le e^{-c_1/v}$. Its $h$ th derivative is at most $h!j^h/(1+v)^{h+1}$. The derivatives are distributed among $b$ different multipliers, and after summing according to the indices, the corresponding factors are at most $(\ell/(1+v))^{k+b}$. The derivative of the denominator is also controlled by powers of the same type. At least $\ell-1-k$ of the parameters exhibit exponential decay in retention exponent, hence this part is at most $C\ell^{1-s}\int_1^\infty v^{s-2}e^{-c_2\ell/v}(1+\ell/v)^{2k}dv=O(1)$. When $H\le1,\ v\le1$, the undifferentiated parameters satisfy a unified modulus less than a certain $q<1$. When $H\ge1,\ 0<v<H$, taking the $j\le\min(\ell/2,(1+v)/(4|w|))$ remaining parameters yields the product bound $C_k e^{-c_3/|w|}$. Due to $|1+v+jw|\ge(1+v+j|w|)/\sqrt2$, each $h$ factorial subderivative is at most $C_h|w|^{-h}/(1+v+j|w|)$, and the sum of these inverse denominators is at most $C|w|^{-1}[1+\log(1+H/(1+v))]$. The relative $h$ derivative of the denominator consumes at most $C_h|w|^{-h}$. Using $v=Hy$ and integrating $y^{s-1}(1+|\log y|)^k$ over $(0,1)$, the upper bound for small segments is $C|w|^{s-1-2k}e^{-c_3/|w|}$. The function fixed at $\ell$ has a analytic neighborhood at zero. Integrating the remainder along $[0,w]$ yields a unified Taylor expansion of any fixed order.

<a name="s057-04"></a>

### Coefficient error

On the positive real axis, the inverse Laplace kernel of $(z+t)_{\ell+1}^{-1}$ is $e^{-tu}(1-e^{-u})^\ell/\ell!$. Expanding the molecular product and integrating, we obtain the inverse kernel of $F_\ell$.

$$
d_\ell u^{-s}\left(\frac{1-e^{-u}}u\right)^\ell\sum_{j=0}^{\ell-1}
 \frac{e_j(1,\ldots,\ell-1)u^j}{(\ell+s-j)_j}.
$$

Here $e_j$ is an elementary symmetric polynomial. For fixed $j$ the expansion coefficient of $A_\ell$ at zero is $d_\ell\Gamma(1-s+j)$ times the corresponding Taylor coefficient of the analytic factor apart from $u^{-s}$, after removing the prefactor $d_\ell$. This follows by scaling the Laplace integral along the positive real axis. After removing $d_\ell$, the coefficient is a rational function of $\ell$ as determined by the Newton identity. The uniform derivative bound up to $j+1$ provides the $C^j$ tightness on the real interval, and every positive $w$ limit is $w^{s-1}B_s(1/w)$. Therefore, the coefficient has a limit, and its error is $O_j(1/\ell)$, since rational functions with finite limits possess this error. Taking the limit of the retained uniform remainder also yields a sectorial expansion of the same order as $B_s$.

Take $c=(1-s)/2$. The above estimate makes $A_\ell(w)$ closely approach a positive number $A_\ell(0)$ at $|w|$. The compact segment for $\Re z\ge c$ is guaranteed to have no zeros by local uniform convergence and $B_s\ne0$. Therefore, $F_\ell^r$ has a holomorphic branch with a positive real axis and a positive value in that half-plane. For any fixed $M$,

$$
F_\ell^r=\sum_{j<M}\alpha_{j,\ell}z^{-s-j}+O_M(|z|^{-s-M}),\quad
 B_s^r=\sum_{j<M}\beta_jz^{-s-j}+O_M(|z|^{-s-M})
$$

And $\alpha_{0,\ell}=[\Gamma(1-s)d_\ell]^r,\ |\alpha_{j,\ell}-\beta_j|\le C_j/\ell$. This is derived from taking analytic powers within the center disk and $r(1-s)=s$.

<a name="s057-05"></a>

### Low-frequency and inverse nucleus

Write $a_0=s+c<1,\ Y=\ell^\theta$. On $z=c+iy,\ |y|\le Y,\ \theta<1/4$ the first gamma ratio differs from $t^z$ by at most $Ct^c\min(1,(1+y^2)/t)$, using the Stirling expansion for $t\gg1+y^2$ and the estimate $|\Gamma(t+z)|\le\Gamma(t+c)\le t^c\Gamma(t)$ on the remaining interval. The second ratio $\Gamma(t+\ell+1)/\Gamma(t+\ell+1+z)$ multiplied by $(t+\ell)^z$ differs from one by at most $C(1+y^2)/(t+\ell)$. In the integral for $\ell^{s+z}(F_\ell-B_s)$ the common factor is $t^{s-1}(1+t/\ell)^{-1-z}$. The first integral is at most $C(1+y^2)$. The second integral multiplied by $t^c$ gives $C(1+y^2)\ell^{a_0-1}$. Thus, $|F_\ell-B_s|\le C\ell^{-a_0}(1+y^2)$. From $|B_s(c+iy)|\asymp(1+|y|)^{s-1}$, when $3\theta<a_0$, the power difference $G=F_\ell^r-B_s^r$ has a low-frequency $L^1$ norm at most $C\ell^{-a_0}Y^4$.

After subtracting $\alpha_{0,\ell} z^{-s}$ from $F_\ell^r$, the remainder formula is absolutely inverse in $\Re z=c$. Let the real inverse kernel after adding back the first term be $f_\ell$. The remainder formula closes to zero to the right in $t<0$, and the product with $t$ yields a Cauchy kernel, whose Laplace transform can be returned to the remainder formula. Conjugate symmetry and the above bound on the remainder give

$$
|f_\ell(t)|\le C(t^{s-1}+e^{ct}),\qquad f_\ell(t)=K d_\ell^r t^{s-1}+O(t^s)\quad (0<t\le t_0),\qquad K=\Gamma(1-s)^r/\Gamma(s).
$$

The second formula moves the inversion line to $\Re z=1/t$, using $\int|1/t+iy|^{-s-1}dy=C_s t^s$. $t_0$ can thus be uniformly taken as small, and $f_\ell(t)$ is positive in this segment.

For $b_r=\mathcal L^{-1}(B_s^r)$, there is $b_r(t)\ge C e^{-st}(1+t)^{\min(r-1,0)}$ ($t\ge t_0$). The Laplace density of $B_s$ is $e^{-st}(1-e^{-t})^{-s}$. Expanding the second factor yields the Stieltjes representation. At $0<r<1$, $B_s^r$ is also a Stieltjes function. At $x=-s-v,\ 0<v<\eta<1-s$, $B_s$ is a negative real value and the argument approaches $-\pi$, hence the Stieltjes spectral density is $\sin(\pi r)|B_s(-s-v)|^r/\pi\gtrsim v^{-r}$. Integrating the exponential function over this interval yields the boundary. At $r>1$, as shown in $-(\log B_s)'=\int_0^\infty e^{-(z+s)t}(1-e^{-(1-s)t})/(1-e^{-t})dt$, $B_s^{r-1}=\mathcal L\mu$, where $\mu$ is a positive measure. It has positive mass at $[0,t_0/2]$, because there is only power-law decay on the positive axis. Compiled with $e^{-st}(1-e^{-t})^{-s}$, the boundary is obtained, and $r=1$ can directly adopt this density. The representation theorem used is described in Schilling–Song–Vondraček [R79](references.md#r79).

Fix $\delta=\varepsilon/4,\ T=(1-\delta)\log\ell$, take $\theta=\min(1/16,a_0\delta/16,(1-a_0)/4)$, and then take $\theta(M+s-1)>a_0+1$. Subtract $P=\sum_{j<M}(\alpha_{j,\ell}-\beta_j)z^{-s-j}$ from $G$. The low-frequency $L^1$ norm is at most $C_M(\ell^{-a_0}Y^4+\ell^{-1}Y)$, and the high-frequency norm is at most $C_M Y^{1-s-M}$. During inversion, multiply by $e^{ct}$ and divide by the lower bound of $b_r$ in the above section. The three $\ell$ exponents in $[t_0,T]$ are at most $-a_0\delta+4\theta,\ -1+\theta+a_0(1-\delta),\ a_0(1-\delta)-\theta(M+s-1)$, and all are strictly negative. The inverse kernel of $P$ is $O_M(\ell^{-1}(1+\log\ell)^M)=o(b_r)$ in this section. Thus, $f_\ell\ge b_r/2$ is contained in $[t_0,T]$, and together with $t$, it satisfies the boundary condition. Consequently, the entire $0<t\le T$ has $f_\ell(t)\ge C_1\ell^{-C_2}$.

<a name="s058"></a>

## 58. A lattice-wide comparison and optimality

<a name="s058-01"></a>

### A uniform lower bound at large offsets

For $m\ge1$, applying $D^\ell$ to the Laplace integral in the previous section yields $\int_0^\infty e^{-mt}(1-e^{-t})^\ell f_\ell(t)\,dt$. Dividing by $\mathrm B(m,\ell+1)$ gives $\mathbb E f_\ell(-\log U)$, $U\sim{\rm Beta}(m,\ell+1)$. On $-\log U>T>1$, $|f_\ell|\le C U^{-c}$. Let $k=\lfloor m/2\rfloor$, then $\mathbb E U^{-k}=\prod_{j=1}^k(m+\ell+1-j)/(m-j)\le[2(1+(\ell+1)/m)]^k$. Therefore, the expected absolute value of this tail is at most

$$
C e^{cT}\,[2e^{-T}(1+(\ell+1)/m)]^k
 \le\ell^{O(1)}(C'\ell^{\delta-\varepsilon})^{\lfloor m/2\rfloor}.
$$

For $m\ge\ell^\varepsilon$ the displayed bound is smaller than any fixed negative power of $\ell$, uniformly in $m$. The same argument with $c=0$ bounds the probability of the exceptional set. Due to the positive lower bounds in the remaining intervals of [Section 57](proof.md#s057), the overall expectation is at least $C_1'\ell^{-C_2}$.

<a name="s058-02"></a>

### Compare with classical values point by point

After removing both the positive multiplier of the original right and $\mathrm B(m,\ell+1)$, the classical comparison threshold becomes exactly

$$
T_{\ell m}=K d_\ell^p(m/N)(N/\ell)^{1-s}\prod_{j=1}^{\ell-1}(1-j/N)^p.
$$

It can be obtained by directly eliminating the Gamma factor using $\mathrm B(m,\ell+1)^{-1}=m(N/\ell)\binom{N-1}m$ and $c_s\Gamma(s)\Gamma(1-s)=1$. For fixed $B>1$ and $\ell^\varepsilon\le m\le B\ell$, the product is at most $\exp[-p\ell(\ell-1)/(2N)]$. Therefore, the threshold decays exponentially in $\ell$ and lies below the preceding lower bound.

For comparing any large $m$, let $m\ge\ell,\ W=1-U$. When $W$ is small, $-\log U=W(1+O(W))$, and for the remaining intervals, use the growth bounds of the inverse kernel. Both arguments give

$$
f_\ell(-\log U)\ge Kd_\ell^r W^{s-1}-C W^sU^{-c}.
$$

The beta integral is precisely given

$$
\mathbb EW^{s-1}=\frac{d_\ell}{d_N}(N/\ell)^{1-s},\qquad
\frac{\mathbb E(W^sU^{-c})}{\mathbb EW^{s-1}}
=\frac{(\ell+s)\Gamma(m-c)\Gamma(N+s)}{\Gamma(m)\Gamma(N+1+s-c)}
\le C_0\ell/N.
$$

In the latter case, the Gamma ratio estimate with a fixed offset and $N/m\le2$ is used. After division by $Kd_\ell^r\mathbb EW^{s-1}$, the actual expectation is at least $1-C_1\ell/N$, and the classical value is $d_N(m/N)\prod_{j<\ell,j\ge1}(1-j/N)^p\le e^{-y}$, where $y=p\ell(\ell-1)/(2N)$. $d_N<1$ is given by the strict concavity of $X\sim{\rm Gamma}(N,1)$ on $x^s$. A sufficiently large $B$ ensures $C_1/(B+1)<1-e^{-1}$. $m\ge B\ell$ When $y\ge1$, the two boundaries are strictly separated directly. If $0<y<1$, then $1-e^{-y}\ge(1-e^{-1})y>C_1\ell/N$ holds for sufficiently large $\ell$. The required comparison is proved for any $m\ge\ell^\varepsilon$.

<a name="s058-03"></a>

### The optimality conditions of the original problem

$1<p<2$ takes $\varepsilon=1/256$, $p>2$ takes $0<\varepsilon\le\min(\delta_p,1/2)$, and is concatenated with [Sections 43](proof.md#s043) and 52. In particular, on the latter side, $h(m)=[(E-1)^\ell g(m)]^r$ satisfies $D^\ell h(m)>0$ for all $m\ge0$, and $h$ as well as all finite-order differences tend to zero at infinity. By descending with $D^j h(m)=\lim_{M\to\infty}\sum_{u=m}^M D^{j+1}h(u)$, all $0\le j\le\ell$-order differences are strictly positive. The original notation $\nabla=1-E^{-1}$ assigns values to $\nabla^\ell g_N=(E-1)^\ell g(N-\ell)>0$ and $-\Delta_p^{(\ell-k)}\nabla^k g_N=D^{\ell-k}h(N-\ell)$, thus satisfying (A2) and the strict (A3). (A1) and (A4) can also be directly summed as prefixes starting from $\nabla^k g_{\ell-1}=0$, and $g_N$ can be verified via a finite power expansion. Hence, the optimality theorem of the cited paper applies. $p=2$ is given by the existing results. This proof provides a sufficiently high-order range for each fixed $p$, but the problems involving lower orders for non-integer $p>2$ and general power series coefficients still require separate analysis. The original theorem 2.8 [R85](references.md#r85) and proposition 5.4 as well as conjecture 5.6 [R26](references.md#r26).

<a name="s001"></a>

## 1. An expansion for the optimal discrete weight

> The series refers to the original weight. The alternative generator is treated separately.

<a name="s001-00"></a>

Fix an integer $\ell\ge1$ and $p>1$. Put $r=p-1,\ b=1/p,\ s=1-b=rb$. Denote $(s)_\ell=s(s+1)\cdots(s+\ell-1)$ as the rising factorial. For $n\ge\ell$, let $\rho_n$ be the weight generated by $g_n=\Gamma(n+s)/\Gamma(n-\ell+1)$. The optimality is established in Štampach–Waclawek’s original Theorem 2.11 and Remark 2.14 [R1](references.md#r1), and whether it can be expanded over the entire half-axis by a sequence of positive coefficients is investigated in Equation (2.15). The cited paper treats $\ell=1$ and $p=2$. We answer the expansion question for the stated generator.

<a name="s001-01"></a>

### Theorem 1

We have $\rho_n=(s)_\ell^p n^{-\ell p}\sum_{k\ge0} A_k n^{-k}$, with $A_0=1$, $A_k>0$ for every coefficient in the indicated range, and $A_1=\ell[1+p(\ell-1)]/2$. Set $x=1/n$. The normalized power series has radius of convergence $1/(\ell-1+b)>1/\ell$. Thus for each $n\ge\ell$ the finite truncations increase strictly to $\rho_n$. Substitution into the energy bound of the cited paper gives successively stronger Hardy–Rellich–Birman inequalities. The optimality of the truncation weight itself is not included in this inference.

<a name="s002"></a>

## 2. Removing alternating signs in the binomial basis

<a name="s002-00"></a>

Write $D(x)=\prod_{i=0}^{\ell-1}(1-ix)^{-r}$ and $P_m(x)=\prod_{i=0}^{m-1}[(1-ix)/(1-(i+b)x)]^r$, and the empty product is 1. Use $\Delta f(m)=f(m+1)-f(m)$. Substitute $m=\ell-j$ for the original expression (2.11), and from $\Gamma(t+1)=t\Gamma(t)$, the gamma-function ratio in each term is $\Gamma(n-\ell+1)\Gamma(n+1)^{-1}\prod_{i<m}(n-i)/(n-i-b)$. Thus, there exists an exact identity

$$
\rho_n=(s)_\ell^r x^{\ell r}\,D(x)\,\Delta_m^\ell P_m(x)|_{m=0}.
$$

Choose the branch of every power that takes value one at the origin. The $x^h$ coefficient of the logarithm is a polynomial $L_h(m)=\frac rh\sum_{i=0}^{m-1}((i+b)^h-i^h)$. Use the binomial basis $\binom{i}{j}$. The coefficient of $\binom{i}{j}$ in $i^d$ is $j!S(d,j)\ge0$, where $S$ denotes a Stirling number of the second kind. In the ordinary power basis, $(i+b)^h-i^h$ has strictly positive coefficients in degrees $0,\dots,h-1$. The summation transforms $\binom{i}{j}$ into $\binom m{j+1}$. Therefore, $L_h$ has nonnegative coefficients in the binomial basis, with a degree of at most $h$. When $h\ge\ell$, the $i^{\ell-1}$ term ensures that the coefficient of $\binom m\ell$ is strictly positive.

The multiplication structure constants for this basis are non-negative. In fact, $\binom m u\binom m v$ counts two ordered subsets, which can be grouped according to the size of their union. Thus, $[x^h]\exp(\sum_{j\ge1}L_j(m)x^j)$ remains non-negative in this basis, with the degree at most $h$. When $h\ge\ell$, the first-order term $L_h$ ensures that the coefficient of $\binom m\ell$ is strictly positive. The forward difference of order $\ell$, evaluated at zero, extracts exactly this coefficient. As a result, all terms below $\ell$ vanish, and all terms starting from $\ell$ are positive. The expansion of $D$ is non-negative, and the constant term is 1. Multiplying by it preserves strictness.

<a name="s002-01"></a>

### Normalization

The leading term of $L_h(m)$ is $(s/h)m^h$. Therefore, $[m^h x^h]P_m=[y^h](1-y)^{-s}=(s)_h/h!$. Taking $h=\ell$ and using $\Delta^\ell m^\ell=\ell!$ yields a first term of $(s)_\ell$. Multiplying by the external factor gives the $(s)_\ell^p$ of the theorem.

<a name="s002-02"></a>

### Radius and the first correction

All products in the finite sum are analytic for $|x|<1/(\ell-1+b)$. At the positive boundary, only the term with $m=\ell$ diverges, with positive sign. The remaining terms and $D$ are bounded, and $D$ is non-zero, so there is no cancellation. To obtain $A_1$, apply $\sum_{i<m}i^{h-1}=m^h/h-m^{h-1}/2+O(m^{h-2})$ to $h\ge2$ (the same holds for $h=2$), yielding $[m^{h-1}]L_h=-s^2/2$, and $L_1=sm$. Put $y=mx$. The two highest diagonals in the series for $P_m$ are $(1-y)^{-s}$ and $-xs^2 y(1-y)^{-s-1}/2$. Using $\Delta^\ell m^{\ell+1}|_0=\ell!\binom{\ell+1}{2}$, the linear coefficient of the normalized difference is $\ell^2/2$. $D$ then contributes $r\ell(\ell-1)/2$, and their sum yields the stated formula.

<a name="s002-03"></a>

### Corollary · Coefficient growth

Let $d=\ell-1+b$. At $x=1/d$, only the product for $m=\ell$ contains $(1-dx)^{-r}$. The other factors are analytic, and are non-zero at that point. All remaining $m$ terms can be analytically extended over the circle. The main term is multiplied by $x^{-\ell}/(s)_\ell$ and used with $[x^k](1-dx)^{-r}=d^k(r)_k/k!$. The remaining factors have exponentially decaying coefficients after scaling the variable by $1/d$. Convolution, or equivalently the transfer theorem for algebraic singularities, gives $A_k\sim d^{\ell+r(\ell-1)} k^{r-1}d^k /\{(s)_\ell ((\ell-1)!)^r\Gamma(r)\}$. This asymptotic expression is not used in the positivity proof.

<a name="s002-04"></a>

### Independent arithmetic verification

Directly expand according to $\sum_{m=0}^\ell(-1)^{\ell-m}\binom\ell m\prod_{i<m}(1-(i+b)x)^{-r}\prod_{i=m}^{\ell-1}(1-ix)^{-r}$, and the coefficients of each single factor are recursively expressed as $f_0=1,\ f_j=f_{j-1}c(r+j-1)/j$ (the factors are $(1-cx)^{-r}$). Use rational numbers of arbitrary precision to verify all 36 pairs of $\ell=1,\ldots,6$ and $p=11/10,3/2,2,3,7/2,7$, and verify cancellation in the lower degrees, the leading coefficient, $A_1$, and the remaining coefficients through $A_{12}$. Taking $\ell=2,p=3$ as an example, $A_0,\ldots,A_5=1,4,458/45,2848/135,15767/405,16220/243$. These finite checks are independent of the full-parameter proof.

<a name="s002-05"></a>

### Distinguishing the two weights

The certificate report of TrureTuring [R2](references.md#r2) gives a counterexample for $\ell=2,\ p=11/10$ to Conjecture 5.6(iii) on the alternative weight $\widetilde\rho$ in (2.17). This paper deals with $\rho$ for equation (2.11). In the cited first arXiv version, Remark 2.12 improves the lower bound. Remark 2.14 asks about positivity of the coefficients. The external Lean project was not rerun here.

<a name="s012"></a>

## 12. Exact checks for the alternative Birman weight

<a name="s012-00"></a>

The auxiliary Birman-weight calculation uses exact rational arithmetic on the nested finite differences. In the integer grid $\ell=1,\ldots,6,\ p=2,3,4,7$, the checks cover all 24 choices, including signs, low-order cancellations and the normalized expansion of $\widetilde A_1$ through the tenth term. For example, in $\ell=2,p=3$, the first five terms of the alternative weights are $1,18/5,3007/375,2068/125,32606/1125$, and the Γ-type weights with the same parameters as in [Section 2](proof.md#s002) are indeed different. In $p=11/10$, the alternative weights $\widetilde A_2=-16301/52800$ match the values reported in the public certificate. The following equations use BigInt fractions. These finite checks do not serve as infinite-order proofs.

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