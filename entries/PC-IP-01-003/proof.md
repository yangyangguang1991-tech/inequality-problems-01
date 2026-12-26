# Supporting arguments

PC-IP-01-003 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

<a name="s004"></a>

## 4. A moment threshold for the first-order power weight

<a name="s004-00"></a>

Given $0<a<1,r=p-1>0$, let $A(z)=[1-(1-z)^a]/(az)$ have its continuous extension $A(0)=1$, and $F(z)=A(z)^r=\sum_{j\ge0}c_jz^j$. The power function $u_n=n^a$ generates weights $w(n)=[1-(1-1/n)^a]^r-[(1+1/n)^a-1]^r$. Its expansion is $\sum_{k\ge0}M_k n^{-p-2k}$ and $M_k=2a^rc_{2k+1}$. Let $h_n=u_n-u_{n-1}$, then $w(n)=(h_n^r-h_{n+1}^r)/u_n^r$. For a finitely supported sequence with $f_0=0$, writing $f_n/u_n$ as a convex combination of $(f_n-f_{n-1})/h_n$ and $f_{n-1}/u_{n-1}$, using convexity of the function $x\mapsto |x|^p$, multiplying by $u_n h_n^r$ and summing yields $\sum|\Delta f|^p\ge\sum w(n)|f_n|^p$, where at $n=1$ the term of weight $u_0/u_1=0$ is omitted before forming any quotient.

<a name="s004-01"></a>

### Theorem 3

All $c_j>0$. Fix integers $d\ge1$ and $B\ge0$. Subsequences $u_k'=c_{dk+B}$ satisfy all $(-1)^m\Delta^m u'_k\ge0$ if and only if $\lambda=r(1-a)\le1$. On and within the critical line, each finite-order alternating difference is strictly positive. Above this threshold every fixed arithmetic subsequence violates at least one alternating difference inequality.

<a name="s004-02"></a>

### Proof

$A(z)=\int_0^1(1-vz)^{a-1}dv$. In the upper half-plane, the integrand lies within the convex sector of the open angle $(1-a)\pi<\pi$, so the integral is non-zero. The conjugate and real positivity yield analytic powers on the cut plane $\mathbb C\setminus[1,\infty)$. $F$ is bounded near 1, and $O(|z|^{-\lambda})$ at infinity. By transforming the Cauchy integral of the coefficients to both sides of the cut line, with the contributions of the large and small circles tending to zero, we obtain $c_j=\int_0^1 t^j g(t)\,dt$, where $g(t)=\operatorname{Im}F(1/t+i0)/(\pi t)$. The two ends are $O(t^{\lambda-1})$ and $O((1-t)^a)$, representing a finite signed density.

Write $v=(1/t-1)^a$, $\theta=\arg(1-v e^{-i\pi a})$. The sign of the density is the sign of $\sin(r\theta)$. $d\theta/dv=\sin(\pi a)/|1-ve^{-i\pi a}|^2>0$. Thus, the argument sweeps across $(0,(1-a)\pi)$. For $\lambda\le1$ the density is positive in the open interval. For $\lambda>1$ it is negative on at least one open subinterval. The density has exactly $\lceil\lambda\rceil-1$ interior sign changes. By pushing $t^Bg(t)\,dt$ forward through $t\mapsto t^d$, the moment measure of the subsequence is obtained. In the positive region each difference is the integral of $y^k(1-y)^m$ and is strictly positive. In the other region the pushforward under the injection retains negative mass on an interval. Density of polynomials on a compact interval rules out any positive measure representing the same moments. By the Hausdorff moment theorem some difference is negative. For integer $L\ge\lambda$ the coefficients of $A^{r/L}$ are already known to be strictly positive. Taking a product of $L$ factors proves positivity for arbitrary $r$. Positivity and $F(1)=a^{-r}$ give absolute convergence also at $n=1$ by monotone convergence.

<a name="s004-03"></a>

### Short certificates and verification

Here is an elementary proof of coefficient positivity. Let $a_j=(1-a)_j/(j+1)!$, then $A=\sum a_j z^j$, and the ratio $R_i=a_{i+1}/a_i$ is strictly increasing. Let $B=1-1/A=\sum_{j\ge1}b_jz^j$, then $b_1=a_1$, $b_n=\sum_{j=1}^{n-1} b_j a_{n-1-j}(R_{n-1}-R_{n-1-j})>0$. Therefore, the coefficient of $A^r=(1-B)^{-r}$ is strictly positive. Example $a=1/2,r=6$ gives $c_1=3/2,c_3=55/32$, and the first difference of odd coefficients yields $M_0-M_1=-7/1024$. At $a=1/2,r=3$, the fourth-order initial alternating difference of the complete sequence is $-3/128$.

<a name="s004-04"></a>

### Coefficient tail

When $t\uparrow1$, $g(t)\sim r a^{-r}\sin(\pi a)(1-t)^a/\pi$. The moment integral is mainly around $t=1$. Using the beta integral and the reflection formula, we obtain $c_j\sim r a^{1-r}j^{-1-a}/\Gamma(1-a)$. Therefore, when $n=1$, omitting the tail $k>K$ gives an error asymptotic to $rK^{-a}/[2^a\Gamma(1-a)]$.

<a name="s004-05"></a>

### Attribution

The optimal weight of Fischer, Keller and Pogorzelski [R4](references.md#r4) corresponds to $a=1-1/p$. Štampach and Waclawek [R5](references.md#r5) proved the moment property for that special case. Liu and Pego [R6](references.md#r6) give a criterion for powers of generating functions of completely monotone sequences. Their classification of Raney numbers also includes $a=1/2$. Besenyei–Petz [R7](references.md#r7)’s operator monotonicity involves critical powers. This paper provides an explicit criterion for each arithmetic subsequence, without claiming to be the first to use such a method.

A boundary-value formula separates positivity of moments from positivity of the individual coefficients.