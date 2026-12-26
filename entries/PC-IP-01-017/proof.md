# Supporting arguments

Section numbers serve as locators within the volume. The following result and its proof appear in the [article](article.md) and [typeset paper](article.pdf).

We prove the sharp global square-root bound analytically. For a prescribed deficit through 71/100 we classify every maximizing law with exact rational checks for the higher indices. The first tie lies strictly between 0.61807655884 and 0.61807655885.

PC-IP-01-017 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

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

<a name="s074"></a>

## 74. The optimal bound given a mean and variance

<a name="s074-01"></a>

### Theorem 58

Fix an achievable pair $(\lambda,v)$ in Theorem 57. Put $\tau=\lambda-v$, $J=\{\lfloor\lambda\rfloor,\lceil\lambda\rceil\}$ and $H(Y)=\max_{j\in J}\Pr(Y=j)/\pi_\lambda(j)$ in this section only. Then $F(\lambda,v)=\sup\rho$ is the maximum of $H$ over the list below. All sums of random variables use independent summands. Every candidate requires only finitely many terms in each convolution at a specified index. The list is countable and the truncation bound below gives arbitrary precision for exact inputs with the requisite comparisons available.

For each integer $0\le t\le\lfloor\tau\rfloor$ write $L=\lambda-t$, $Q=\tau-t$. If $Q=0$ include $t+\operatorname{Poi}(L)$ and finish this branch. If $Q>0$, range over integers $1\le h\le L^2/Q$. When $L^2=hQ$ and $L/h\le1$ include $t+\operatorname{Bin}(h,L/h)$. For each integer $m\ge1$ with $D=(m+h)Q-L^2\ge0$ set
$$
x=\frac{L-\sqrt{hD/m}}{m+h},\qquad y=\frac{L+\sqrt{mD/h}}{m+h}.
$$
For $0\le x\le y\le1$ include $t+\operatorname{Bin}(m,x)+\operatorname{Bin}(h,y)$. Also set $y_\infty=\sqrt{Q/h}$ and $a_\infty=L-hy_\infty$. When $y_\infty\le1$ and $a_\infty\ge0$, include $t+\operatorname{Bin}(h,y_\infty)+\operatorname{Poi}(a_\infty)$. When $\tau=0$ the only law is Poisson and $F=1$.

<a name="s074-02"></a>

### Finite extremizers

Fix a finite number of trials and an index $j$. Maximize $P_j$ at the prescribed first two power sums and then maximize $\sum p_i^3$ over that compact maximizing set. Given three distinct interior probabilities, fixing their sum and square sum fixes the first two elementary symmetric functions of the triple. Perturbing the constant coefficient of their monic cubic in either direction preserves three distinct roots in the open unit interval for sufficiently small perturbations. The third elementary symmetric function can thus vary both ways. The mass is affine in this function by symmetry and multiaffinity. If the slope is nonzero the mass can increase. If it vanishes the sum of cubes can increase, by Newton's identities. Both contradict the selection. Compare [Mattner's multi-moment theorem](references.md#r115).

Delete zero probabilities and count the deterministic successes as $t$. For two interior probabilities $x\le y$ of multiplicities $m,h$, solve $mx+hy=L$, $mx^2+hy^2=Q$ to obtain the displayed formulas. The inequalities $Q\le yL$, $hy\le L$ give $hQ\le L^2$. The single-type case gives the separate binomial branch.

<a name="s074-03"></a>

### Uniform truncation within a branch

Only finitely many pairs $(t,h)$ occur. Along a feasible sequence with $m\to\infty$, one has $x\le L/m$, $y\to y_\infty$ and $mx\to a_\infty$. In fact $h(y_\infty^2-y^2)=mx^2\le L^2/m$. Coupling a Bernoulli trial to a Poisson variable of the same mean costs $x(1-e^{-x})\le x^2$ in total variation. Changing a Poisson mean or a Bernoulli parameter costs at most its absolute change. Since $|mx-a_\infty|=h|y-y_\infty|$, the distance to the limit law, when admissible, is at most
$$
mx^2+2h|y-y_\infty|\le\frac{L^2}{m}(1+2\sqrt{h/Q}).
$$
If $h<Q$ then $Q-h\le mx^2$ gives $m\le L^2/(Q-h)$. Enumerate this whole finite range. For $h\ge Q$ the limit is admissible, since $hQ\le L^2$. Keep the limit and all finite candidates through $m=M$. Write $p_*=\min_{j\in J}\pi_\lambda(j)>0$. The retained maximum is an achievable lower bound. Its shortfall is bounded by the maximum of $L^2(1+2\sqrt{h/Q})/(Mp_*)$ over truncated branches, or zero if none occur.

<a name="s074-04"></a>

### Closure at exactly fixed moments

With infinitely many positive probabilities retain the first $n$ trials. Let $d$ be the mean of the discarded trials and the original Poisson component together, and $q>0$ the sum of squares of the discarded probabilities. Put $s=\lceil d^2/q\rceil\ge2$. Interpolate between the length-$s$ constant vector with entries $d/s$ and the vector with one zero and $s-1$ entries $d/(s-1)$. Both have sum $d$, and their squared norms bracket $q$. For large $n$ all entries belong to $[0,1]$. Indeed $d\to0$ if the Poisson component vanishes, and otherwise $s\to\infty$. The old and new tails are each within $q$ of $\operatorname{Poi}(d)$ in total variation. This gives exact moment matching with total variation error at most $2q\to0$.

For finitely many positive probabilities and a Poisson mean $a>0$, choose a positive probability $c$ if there is one. Replace this trial and the Poisson term by a trial of probability $y$ and $m$ trials of probability $x=(a+c-y)/m$. The square-sum condition is $y^2+(a+c-y)^2/m=c^2$. At $y=c$ its left side is larger, and at any fixed $y=c-\epsilon\in(0,c)$ it is smaller for large $m$. Choose a solution approaching $c$. Then $mx\to a$ and the replacement converges in total variation. Pure Poisson and finite Bernoulli laws were already covered.

The central-index reduction now passes the upper bound to the entire class. Every listed law has the required moments. The finitely many branches and their included limits ensure attainment in the closed model. The formula does not classify the winning multiplicity pair throughout the parameter plane.

<a name="s074-05"></a>

### Examples of minimum viable variance

If $\lambda=k+\delta$ and $0<\delta<1$, then for any integer-valued variable, $\mathbb E[(X-k)(X-k-1)]\ge0$ holds. Hence $v\ge\delta(1-\delta)$. The equality forces $X=k+\operatorname{Bern}(\delta)$, and thus the $F$ of this boundary is the larger of $(1-\delta)/\pi_\lambda(k)$ and $\delta/\pi_\lambda(k+1)$. For example, when $\lambda=3/2,\ v=1/4$, the optimal coefficient is $4e^{3/2}/9$, which is achieved by point 2.

<a name="s074-06"></a>

### The strict model

When each probability must be strictly less than one, the supremum is still $F$ for every pair achievable in that model. See [the formulation of the problem](references.md#r116). In a maximizing closed-model law with $t\ge1$ deterministic successes replace them by $1-\epsilon$. This removes mean $t\epsilon$ and squared probability sum $D=t(2\epsilon-\epsilon^2)$. If its Poisson mean is $a>0$, add one Bernoulli trial of probability $\sqrt D$ and set the Poisson mean to $a+t\epsilon-\sqrt D$. Both moments are restored for all sufficiently small $\epsilon>0$ and the laws converge in total variation.

Without a Poisson component choose two interior probabilities $x,y$ if available, allowing $x=y$. Replace them by probabilities with sum $x+y+t\epsilon$ and square sum $x^2+y^2+D$. Their squared difference is
$$
(x-y)^2+2t(2-x-y)\epsilon-t(t+2)\epsilon^2>0
$$
for small positive $\epsilon$. Their limits are $x,y$, so both stay interior. Zero interior trials would force zero variance. The only remaining possibility is $t+\operatorname{Bern}(\delta)$ with $0<\delta<1$. Its moments force support on $\{t,t+1\}$ by the preceding variance identity. The strict model has $\Pr(X=0)=e^{-a}\prod_i(1-p_i)>0$ by summability. Hence those moments are infeasible there. The example $(3/2,1/4)$ belongs to the closed model only.

<a name="s075"></a>

## 75. Comparison with the Poisson approximation literature

<a name="s075-01"></a>

### Probability inequalities

[Dümbgen and Wellner](references.md#r117) conjectured $\rho\le\lambda/v$. The [Evidence Press report](references.md#r112) presents a candidate proof and poses a square-root question. The [external code](references.md#r118) has its own verification scope. [Section 73](proof.md#s073) gives an elementary square-root estimate and the large-mean limit. The opening article establishes the proposed sharp global coefficient. [Section 74](proof.md#s074) treats prescribed moments by a candidate formula with a truncation error. Allowing deterministic successes gives attainment in the enlarged model. The argument for strict success probabilities uses moment-preserving approximation. The linear bound may give the smaller estimate near $\lambda/v=1$.

<a name="s075-02"></a>

### Related prior methods

Hoeffding's reduction for a fixed mean value, Mattner's generalization for multiple moments, and the point mass sharp constants of Baillon, Cominetti, and Vaisman are respectively covered in [Sections 68](proof.md#s068), 74, and 73. Kleiner studies when the unnormalized lattice point masses are reversed. Long’s paper investigates the tail probability difference and total variation when the mean difference between two sets of parameters is given, and reveals the involvement of GPT-6 Astra and Claude Opus 5 in discovery, verification, and editing. The quantity discussed in this paper is the maximum density ratio of a single distribution relative to a Poisson or binomial distribution with the same mean. The searches cover the above manuscript, the publication page, and relevant keyword terms. We make no priority claim. Hoeffding [R110](references.md#r110), Mattner [R115](references.md#r115), Point Mass Sharp Bound [R113](references.md#r113), Kleiner [R119](references.md#r119), Long and Contribution Explanation [R120](references.md#r120).

<a name="s075-03"></a>

### Permanents and coverings

Wang and Zhu describe candidate arguments developed with Gemini, computations with Codex and their review. Their results concern selected faces in order five and neighborhoods in general order. McBee’s paper lists Gemini, ChatGPT, certificates in order four, and the Lean version. One cited manuscript gives an all-order Gram estimate when the second singular value is at most $1/5000$. [Sections 68](proof.md#s068)–70 of this paper allow column types distinct from uniform matrices, and reduce the global minimum points of strong ratios to the boundary. Proofs are provided for both the column mixing on one side of any two types of columns and the bilateral results for special column families. Counterexamples for three types of columns are only extended for column mixing. High-order general doubly stochastic matrices and the signed sharp covering costs for general quadrilaterals remain independent open issues. The triangular input for the new lower bound of the quadrilateral has been proven in published works. Wang–Zhu [R99](references.md#r99), McBee [R102](references.md#r102), subsingular value estimation [R121](references.md#r121), Dumitrescu–Jiang [R122](references.md#r122).

<a name="s075-04"></a>

### A constant and a fixed-deficit problem

The uniform square-root comparison uses the sharp point-mass constant of Baillon, Cominetti and Vaisman. The classification at prescribed deficit involves an additional optimization and uses the interval bounds specified in the [article](article.md).

<a name="s078"></a>

## 78. Small parameters at a fixed relative variance deficit

<a name="s078-00"></a>

Let $X=\operatorname{Poi}(a)+\sum_i\operatorname{Bern}(p_i)$ with independent summands, $\lambda=\mathbb EX<\infty$, $v=\operatorname{Var}X>0$. Set $\delta=1-v/\lambda=\lambda^{-1}\sum p_i^2$, $\rho=\max_{j\ge0}\Pr(X=j)/\pi_\lambda(j)$ and $\pi_\lambda(j)=e^{-\lambda}\lambda^j/j!$. [Sections 78](proof.md#s078)–80 study $C(\delta)=\sup\rho$. Only $\delta$ is fixed in the supremum, so the mean may vary. Proposition 8.1 of the cited manuscript places this quantity between $\max\{e^\delta,(1-\delta)^{-1/2}\}$ and $(1-\delta)^{-1}$. The second follow-up problem asks for its sharp value. Public title [R112](references.md#r112), original manuscript proposition 8.1 [R116](references.md#r116).

<a name="s078-01"></a>

### Theorem 61

For $0<\delta\le1/1200$, there is $C(\delta)=e^\delta$. The probability of success $\delta$ corresponds to a Bernoulli trial reaching equality. The above comparison is strict for $\lambda\ge1$. $1/1200$ represents the range guaranteed by the following estimation, and where the exact equation extends can still be studied. $\delta=0$ has a Poisson distribution for the distribution, $C(0)=1$.

<a name="s078-02"></a>

### Consistent point probability expansion

Write $\tau=\sum p_i^2=\lambda\delta$, $z=e^{it}-1$, $u=1-\cos t=|z|^2/2$. The prime factor of the $i$ term is $h_i=1+p_i z$, and the mean-square Poisson factor is $g_i=e^{p_i z}$. Let $d_i=h_i-g_i$ be used. Integrate the exponential term along the real line, and use $\operatorname{Re}z\le0$ to obtain

$$
|d_i|\le p_i^2|z|^2/2,\qquad |d_i+(p_i^2z^2/2)g_i|\le p_i^3|z|^3/3.
$$

The second method is to subtract $e^{s p_i z}$ and $g_i$ within the remainder integral, and then use $\int_0^1(1-s)^2ds=1/3$. Both the true factor and the Poisson factor are at most $e^{-p_i(1-p_i)u}$. successively replace $h_i$ with $g_i$, and perform a similar expansion for all the remaining unsubstituted factors of the first-order difference terms. Each pair of $i<j$ with the factor $d_id_j$ appears once. By removing one or at most $1/4$ from the reference variance $v$, and two or at most $1/2$. Thus, the characteristic function $\varphi$ satisfies

$$
|\varphi(t)-e^{\lambda z}(1-\tau z^2/2)|
\le e^{-vu}\left(\frac{e^{1/2}}3\sum_i p_i^3|z|^3+\frac e8\tau^2|z|^4\right).
$$

The independent Poisson term is preserved throughout. In the countable case, it is obtained via the consistent convergence of $\sum p_i<\infty$ and the product, and the remainder.

Perform Fourier inversion on the right side using $|z|\le|t|$ and $u\ge2t^2/\pi^2$. The integral of order $k$ divided by $2\pi$ is at most $\Gamma((k+1)/2)(\pi^2/(2v))^{(k+1)/2}/(2\pi)$. Let $j\in\{\lfloor\lambda\rfloor,\lceil\lambda\rceil\}$. If $\lambda\ge1$, the mode limit in [Section 73](proof.md#s073) and the adjacent Poisson ratio give $\pi_\lambda(j)\ge1/(2e\sqrt\lambda)$. Taking $\sum p_i^3\le\tau^{3/2}$, we obtain

$$
\left|\frac{\Pr(X=j)}{\pi_\lambda(j)}-1-\frac{\delta}{2\lambda}\bigl(j-(j-\lambda)^2\bigr)\right|
\le \frac{12\delta^{3/2}}{(1-\delta)^2}+\frac{22\delta^2}{(1-\delta)^{5/2}}.
$$

Here, $z^2$ corresponds to the second-order difference of the Poisson mass. The two up-floor constants come from $2e(e^{1/2}/3)\pi^3/8<12$ and $2e(e/8)\Gamma(5/2)(\pi^2/2)^{5/2}/(2\pi)<22$, respectively. The Poisson-Charlier expansion has well-developed theory. Here, only the pointwise remainder and its unified constant are written. Zacharovas–Hwang’s Charlier-Parseval method [R124](references.md#r124)

Write $j=\lambda+d$, then $j-(j-\lambda)^2=\lambda+d-d^2\le\lambda+1/4$. The above first-order term is at most $5\delta/8$. At $\delta\le1/1200$, the remainder is less than $3\delta/8$, which can be directly calculated using $(1-\delta)^{-5/2}<1.01$ and $\sqrt{1200}>69/2$. The maximum density ratio point can be obtained from these two central cells, hence $\lambda\ge1$ corresponds to $\rho\le1+\delta<e^\delta$. $\lambda\le1$ Directly apply Dümbgen–Wellner theorem 2 $\rho\le e^\delta$. The extension with Poisson term is described in [Section 73](proof.md#s073). The single $\operatorname{Bern}(\delta)$ at lattice point 1 equals $e^\delta$, thereby completing the sharpness proof. The original Dümbgen–Wellner theorem [R114](references.md#r114)

<a name="s079"></a>

## 79. Extremizers near unit relative deficit

<a name="s079-01"></a>

### Theorem 62

Still use $C(\delta)$ from [Section 78](proof.md#s078). Let $H(v)=e^{-v}I_0(v)$ and $\eta=\max_{v>0}\sqrt v\,H(v)$ be the point mass constants calculated by Baillon–Cominetti–Vaisman.

$$
\lim_{\delta\uparrow1}\sqrt{1-\delta}\,C(\delta)=\sqrt{2\pi}\,\eta\simeq1.175.
$$

This holds for every sequence of real parameters tending to 1. If $F(\lambda,v)$ is the double moment value in [Section 74](proof.md#s074), then for positive integers $m\to\infty$ and $v_m\to v\in(0,\infty)$ we have

$$
\lim_{m\to\infty}\pi_m(m)\,F(m,v_m)=H(v).
$$

In the first limit the relative deficit is prescribed. In the second limit the variances are prescribed. Both use the [point-mass constant](references.md#r113).

<a name="s079-02"></a>

### Construction with prescribed moments

Take $m>v_m$, set $q_m=m(1-\sqrt{1-v_m/m})$, and take the independent sum $X_m=\operatorname{Bin}(m,1-q_m/m)+\operatorname{Poi}(q_m)$. Its mean is exactly $m$, and its variance is exactly $v_m$. Event $X_m=m$ is equivalent to the number of failures of this binomial variable being equal to the independent Poisson variable. $q_m\to v/2$: The number of failures converges to $\operatorname{Poi}(v/2)$ according to the total variation, so the equal probability tends to $e^{-v}\sum_{j\ge0}(v/2)^{2j}/(j!)^2=H(v)$. The upper bound in reverse is the Fourier bound in [Section 76](proof.md#s076). The maximum density ratio of the integer mean can be obtained in $m$, yielding the second equation.

Now fix any $v_*>0$. For a given $\delta\uparrow1$, take the positive integer $m$ closest to $v_* /(1-\delta)$, and set $v_m=m(1-\delta)$. The single binomial success probability in the above construction is exactly $\sqrt\delta<1$. The Stirling formula gives $\sqrt m\,\pi_m(m)\to(2\pi)^{-1/2}$, so the lower limit of the first equation is at least $\sqrt{2\pi v_*}\,H(v_*)$. Taking the upper bound of $v_*$ yields the required lower bound. For the upper bound, if the mean of a sequence is bounded, then $\lambda\ge\delta$. The two central Poisson masses have a common positive lower bound within this range, hence $\rho\sqrt{1-\delta}\to0$. If the mean tends to infinity, the upper bound for the large mean in [Section 73](proof.md#s073) gives at most $\sqrt{2\pi}\eta$. All possible cases can be covered by using subsequences.

<a name="s079-03"></a>

### Structure Required for Approaching Sharp Values

Let $\delta_\nu\uparrow1$, and a sequence of allowed distributions reach the above normalization limit. The mean must tend to infinity. If there exists a subsequence with variance tending to zero, $\Pr(X=j)\le1$ and the central Poisson asymptotic formula imply that the normalization value tends to zero. If there exists a subsequence with variance tending to infinity, the local limit theorem in [Section 73](proof.md#s073) implies that the normalization value tends to 1, $\sqrt{2\pi}\eta>1$. Thus, the variance ultimately falls into a compact interval of $(0,\infty)$. Let the subsequence $v_\nu\to v_*$ be taken, and choose a central maximum cell $j_\nu$. Then there must be $\sqrt{v_*}H(v_*)=\eta$ and $\Pr(X_\nu=j_\nu)\to H(v_*)$.

Let $w_i=p_i(1-p_i)$. Also retain the quadratic term of $\tfrac12\log(1-2w_i u)$ in the upper bound. The modulus of the characteristic function is at most $\exp(-v_\nu u-u^2\sum_iw_i^2)$, $u=1-\cos t$. If $\sum_i w_i^2$ does not tend to zero, a consistent positive quantity will be lost on the fixed arc segment of $1/2\le u\le3/2$, which contradicts reaching $H(v_*)$. Therefore $\sum_i\min(p_i,1-p_i)^2\to0$. Let $k_\nu$ be the number of trials where the probability exceeds $1/2$, $\alpha_\nu=a_\nu+\sum_{p_i\le1/2}p_i$, and $\beta_\nu=\sum_{p_i>1/2}(1-p_i)$. There are $\lambda_\nu-k_\nu=\alpha_\nu-\beta_\nu$ and $\alpha_\nu+\beta_\nu\to v_*$. Through the sequential Bernoulli-Poisson coupling, the total variation of $X_\nu-k_\nu$ minus two independent Poisson variables tends to zero, with parameters $\alpha_\nu,\beta_\nu$ for each.

If $\alpha_\nu,\beta_\nu\to\alpha,\beta$ holds for a subsequence, then passing to a further subsequence makes the bounded integer sequence $j_\nu-k_\nu$ constant, say $d$. The Poisson difference must achieve the Fourier modulus integral $H(v_*)$ at $d$, and $(\alpha-\beta)\sin t-dt$ must have complex exponential equal to one over the entire integration interval. Due to continuity and the zero value at 0, this phase is always zero, hence $d=0,\ \alpha=\beta=v_*/2$. Therefore, the selected central maximum cell is ultimately $k_\nu$, and $\lambda_\nu-k_\nu\to0$. For each such convergent subsequence, the mass of the same Poisson difference at $\pm1$ is strictly less than that at 0, and the ratio of the Poisson denominators of adjacent cells approaches 1. Using the monotonicity outside the central interval in [Section 72](proof.md#s072), when the interval is sufficiently large, $k_\nu$ is the unique maximum cell. Conversely, if the aforementioned rare successes and rare failures converge under these parameters, and $\sqrt{v_*}H(v_*)=\eta$ and the mean tend to infinity, then the mass in $k_\nu$ and the central Poisson asymptotic formula yield a sharp limit. This configuration indicates which type of counting yields the constant.

<a name="s079-04"></a>

### Finite evidence of pure Bernoulli

Take 24 trials with success probability $59/60$ and 24 with success probability $1/60$. Then $\lambda=24,\ v=59/75$ and $P=\Pr(X=24)=60^{-48}\sum_{j=0}^{24}\binom{24}{j}^2 59^{2(24-j)}$. The resulting $\rho\sqrt{v/\lambda}\simeq1.1668184$ strictly exceeds $\sqrt{e/2}\simeq1.1658220$ for a single fair trial. Appendix L uses the Taylor lower bound of order 128 for $e^{47}$ to verify $2v(24!P)^2 e^{47}>24^{49}$. This finite configuration was missed by the numerical scan in the cited manuscript. Numerical search in the source manuscript [R116](references.md#r116)

<a name="s080"></a>

## 80. A sharp bound over the full deficit range

<a name="s080-01"></a>

### Theorem 63

For each $0<\delta<1$, the optimal coefficient $C(\delta)$ of the fixed deficit can be determined to any desired precision using the following finite candidate maxima and explicit errors. The candidates consist solely of endpoints and stationary points of one-dimensional algebraic equations. In models where success probabilities may equal one, the maximum value always occurs at a finite mean value. The original requirement states that the upper bound is the same when each success probability is strictly less than 1. This representation covers the parameters between the exact expression in [Section 78](proof.md#s078) and the endpoint asymptotic expression in [Section 79](proof.md#s079).

<a name="s080-02"></a>

### Original model and closure

The allowable limit containing $t$ deterministic successes can be approximated under the constraint of $\delta$. Replace these $t$ ones with $1-\varepsilon$, and the left side of equation $\sum_i(p_i^2-\delta p_i)=\delta a$ decreases by $t((2-\delta)\varepsilon-\varepsilon^2)$. If $a>0$, reduce the Poisson mean by the loss divided by $\delta$. If $a=0$ and $t>0$, then due to $\delta<1$, there must be another interior point probability $p$. The function $p^2-\delta p$ can increase any sufficiently small positive quantity at each interior point through a small perturbation, including the minimum point where its derivative is zero. This compensates exactly for the loss. The mean and the probability at each point converge. If only finitely many Bernoulli trials with probabilities strictly below one are allowed, the two-moment approximation in [Section 74](proof.md#s074) can also be used to absorb the Poisson term and countable tails, as shown in $\lambda\delta>0$. Thus, all the following closed model candidates provide the approximability lower bounds for the original problem.

<a name="s080-03"></a>

### Parts with high mean values

$\sum p_i^2\le(\sum p_i)^2\le\lambda^2$ has $\lambda\ge\delta$. Let $A_\infty=(1-\delta)^{-1/2}$ be an integer $L\ge\max(2,20/(1-\delta))$. When $\lambda\ge L$, the Stirling formula for the two central cells gives

$$
\sqrt{2\pi\lambda}\,\pi_\lambda(j)\ge e^{-2/\lambda}.
$$

In fact $\lambda-j+j\log(j/\lambda)\le(j-\lambda)^2/\lambda$, $\tfrac12\log(j/\lambda)\le1/(2\lambda)$, the logarithmic remainder of the factorial is at most $1/(12j)\le1/(6\lambda)$. By the upper bound $H(v)$ in [Section 76](proof.md#s076), there

$$
\rho\le A_\infty\exp\bigl((2+1/[5(1-\delta)])/L\bigr).
$$

In fact, $C(\delta)>A_\infty$ holds for every interior point $\delta$. Take $X\sim\operatorname{Bin}(n,\delta)$, set $j=\lceil n\delta\rceil,\ d=j-n\delta,\ k=n-j$, and write the log Stirling remainder of the factorial $R_k$. Its density ratio at that lattice divided by $A_\infty$ yields exactly the logarithm.

$$
-d+(k+1/2)\log(1+d/k)+R_n-R_k
=\frac{6d(1-d)-\delta}{12k}+O_\delta(k^{-2}).
$$

If $\delta$ is rational, infinitely many $n$ can be chosen such that $d\in[1/3,2/3]$. If $\delta$ is irrational, this can also be achieved due to the density of its integer multiples modulo 1. In such cases, the numerator of the main term is at least $4/3-\delta>0$. Hence, a finite binomial witness strictly exceeds $A_\infty$. Comparing with the above can rule out sufficiently large means. When $\delta$ is fixed, the case with a large mean close to $A_\infty$ is insufficient to obtain a global supremum. Prior analysis of mean-zero binomial and Poisson [R125](references.md#r125)

In a bounded mean interval, the closed model is compact. By arranging the Bernoulli parameters in non-decreasing order and adding zeros, if $\lambda\le L$, then $p_i\le L/i$ and $\sum_{i>K}p_i^2\le L^2/(K+1)$. From a sequence of distributions, select sub-sequences whose mean and all coordinates converge. The sum outside the truncation and the total variation of the mean-poisson variable are at most the tail square sum. Thus, the limit distribution is the retained Bernoulli sum plus an independent Poisson term. The consistent bound on the tail square sum also ensures $\sum p_i^2=\delta\lambda$ remains in the limit. The maximum density ratio only needs to be compared on $0\le j\le\lceil L\rceil$, and the Poisson denominator has a unified positive lower bound on $\lambda\ge\delta$. Therefore, the maximum value can be achieved. [Section 74](proof.md#s074) guarantees that a candidate of two-group binomial or binomial plus Poisson can be taken on the mean of the maximum value.

<a name="s080-04"></a>

### Explicit enumeration

Choose $0<\epsilon<\delta^2$ and the integer $M\ge1$, and set $h_{\max}=\lceil L^2/\epsilon\rceil$. Let $\lambda$ vary within $[\delta,L]$. Iterate over $0\le t\le\lfloor\delta L\rfloor$ and set $T=\lambda-t>0,\ Q=\delta\lambda-t\ge0$. If $Q=0$, incorporate $t+\operatorname{Poi}(T)$. If $Q>0$, iterate over the integer $1\le h\le h_{\max}$, and include it in the following feasible distribution. The random variables in each convolution are independent of each other.

- If $T^2=hQ$ and $T/h\le1$, then take $t+\operatorname{Bin}(h,T/h)$.

- For $1\le m\le M$, set $D=(m+h)Q-T^2$. If $D\ge0$, take $x=(T-\sqrt{hD/m})/(m+h)$ and $y=(T+\sqrt{mD/h})/(m+h)$. When $0\le x\le y\le1$, take $t+\operatorname{Bin}(m,x)+\operatorname{Bin}(h,y)$.

- If $y_*=\sqrt{Q/h}\le1$ and $a_*=T-hy_*\ge0$, then take $t+\operatorname{Bin}(h,y_*)+\operatorname{Poi}(a_*)$.

Include the feasible endpoints as well. For example, the limit at $Q=0$ is given by the first Poisson candidate. Let $B$ be the maximum density ratio of these candidates at $0\le j\le\lceil L\rceil$ and the maximum value in $A_\infty,e^\delta$. The computation of the inner maximum here is finite. For a fixed weight, the parameter feasible region consists of a finite number of intervals and isolated points at $\lambda$. The mass $P_j$ at point $j$ of the finite Bernoulli candidate is an algebraic function with respect to $\lambda$. The interior stationary points of its density ratio satisfy $(\lambda-j)P_j+\lambda P'_j=0$. When there is a Poisson mean $a_*$, the point mass is expressed as $e^{-a_*}S_j$, and the corresponding equation is $(\lambda(1-a_*')-j)S_j+\lambda S'_j=0$. $S_j$ is an algebraic function given by finite convolution. Including non-differentiable points, feasible endpoints, and isolated points, finding roots according to algebraic branches and back-substituting into the original equation. A constant branch yields only one value. Thus, the given algebraic $\delta$ can be calculated by isolating real roots and using rational approximations of exponents. For general real parameter values, the above expression provides a representation of the same function.

<a name="s080-05"></a>

### Truncated error

Place

$$
d_0=\frac{\delta}{2e\sqrt{1+L}},\qquad K_0=\frac{e}{\sqrt{2(1-\delta)}},\qquad w=L^2/M.
$$

In the central cell of $\delta\le\lambda\le L$, $\pi_\lambda(j)\ge d_0$. For $\lambda\ge1/2$, use the mode boundary from [Section 73](proof.md#s073) and the adjacent ratio of at least $1/2$. For $\lambda<1/2$, directly use $\pi_\lambda(0),\pi_\lambda(1)$. Define

$$
E_1=K_0(e^{\epsilon/\delta}-1)+\epsilon(1+1/\delta)/d_0,\qquad
 E_2=w(1+2L/\epsilon)/d_0,\qquad
 E_3=K_0(e^{w/\delta}-1)+w(3+1/\delta)/d_0.
$$

Then there is a double boundary that can directly stop the calculation

$$
B\ \le\ C(\delta)\ \le\ \max\left\{A_\infty e^{(2+1/[5(1-\delta)])/L},\ B+\max(E_1,E_2,E_3)\right\}.
$$

To prove the upper bound, first consider the small residual $0<Q<\epsilon$ for any complete candidate in [Section 74](proof.md#s074). At this point, it is $t>0$. Otherwise, it is $Q=\delta\lambda\ge\delta^2$. Replace the remaining trials with identically mean Poisson distributions, and the total variation is at most $Q$. Then replace with $Y_0=t+\operatorname{Poi}(\lambda_0-t)$, where $\lambda_0=t/\delta\le\lambda$ applies, resulting in a loss of $Q/\delta$. $Y_0$ has been included, and $\pi_{\lambda_0}(j)/\pi_\lambda(j)=e^{\lambda-\lambda_0}(\lambda_0/\lambda)^j\le e^{Q/\delta}$ as well. Using $\rho(Y_0)\le K_0$ yields $E_1$. If $Q\ge\epsilon$, then there is $h\le T^2/Q\le h_{\max}$. Only $m>M$ needs to be processed. If $Q\le h$, the corresponding Poisson limit is a candidate solution, due to $h\le T^2/Q$. [Section 74](proof.md#s074) indicates that the total variation is at most $T^2(1+2\sqrt{h/Q})/m$, hence the error is at most $E_2$.

If $Q>h$, let $R=mx^2\le w$, then $Q-h\le R$ and $h(1-y)\le h(1-y^2)\le R$. Replace $h$ high-probability trials with deterministic successes, and low-probability trials with Poisson variables, and adjust the Poisson mean to $\lambda-t-h$. These three steps result in a total variation loss of at most $3R$. Finally, adjust the total mean to $\lambda_0=(t+h)/\delta\le\lambda$, incurring an additional loss of $(Q-h)/\delta\le R/\delta$, and the resulting candidate is also included. By comparing with the same Poisson denominator, $E_3$ is obtained. First, select $L$ to control the large mean value, then $\epsilon$, and finally $M$. The total error can be made arbitrarily small. The result provides a fixed sharp value representation of a relative deficit, and the exhaustive boundary of the algebraic multiplicity is more conservative.

<a name="s089"></a>

## 89. Integer effects and a second term in Poisson approximation

<a name="s089-00"></a>

Use the model of independent Bernoulli and Poisson summands in [Section 78](proof.md#s078). Let $v=\operatorname{Var}X>0$, $\lambda=\mathbb EX$, $Q(X)=\rho(X)\sqrt{v/\lambda}$, $M(\lambda)=\sup_{\mathbb EX=\lambda}Q(X)$. Write $H(v)=e^{-v}I_0(v)$, $h(v)=\sqrt v H(v)$, $v_*$ for the unique maximizer of $h$, $K=\sqrt{2\pi}\,h(v_*)$. The values are $v_*\simeq0.78997842$, $K\simeq1.17516337$. The function $h$ and its maximum come from the point-mass theorem of Baillon–Cominetti–Vaisman. Original paper [R113](references.md#r113)

<a name="s089-01"></a>

### Theorem 71

If $\lambda\to\infty$ and $d_\lambda=\operatorname{dist}(\lambda,\mathbb Z)\to0$, then

$$
\frac{M(\lambda)}{K}
 =1-\frac1{24\lambda}-\frac{2v_*-1}{4v_*^2}\,d_\lambda^2
 +o(\lambda^{-1}+d_\lambda^2).
$$

If there is a uniform positive lower bound for the distance from integers, then the upper limit of $M(\lambda)$ on large means is strictly less than $K$. In particular, there exists $L_0<\infty$ such that each $\lambda\ge L_0$ and each allowed distribution satisfies $Q(X)<K$. The supremum on any such upper semi-axis of large means remains $K$.

<a name="s089-02"></a>

### Constants and derivatives

By the series or integral of $I_0$, $H$ satisfies $vH''+(2v+1)H'+H=0$, hence $(e^{2v}h')'=-e^{2v}h/(4v^2)<0$. $h(0)=0$, $h(v)\to1/\sqrt{2\pi}$, and $h(1)\ge5/(4e)>1/\sqrt{2\pi}$. Thus the maximum point is unique. $h'(1/2)>0$ is obtained from $I_0'(1/2)>0$. At the maximum point, there are $H'/H=-1/(2v_*)$, $H''/H=1/(2v_*^2)$, and $h''/h=-1/(4v_*^2)$. Write

$$
J(v)=\pi^{-1}\int_0^\pi e^{-v(1-\cos t)}\sin^2t\,dt=(H+H')/v,
$$

The final step is obtained by integrating the derivative of $\sin t\,e^{-v(1-\cos t)}$.

<a name="s089-03"></a>

### Local expansion near the sharp value

Consider a sequence of laws with $\lambda\to\infty$ and $Q(X)\to K$ first. According to [Sections 73](proof.md#s073) and 79, $v\to v_*$ and $k=\#\{i:p_i>1/2\}$ ultimately yield the central maximum, while $d=\lambda-k\to0$ and $W=\sum_i[p_i(1-p_i)]^2\to0$. These conclusions can also be directly obtained from the Fourier equality conditions in [Section 79](proof.md#s079). Subsequences with infinite variance correspond to $Q\to1$, and those with zero variance correspond to $Q\to0$. Thus, there are no additional subsequences.

Set $w_i=p_i(1-p_i)$, $q_i=\min(p_i,1-p_i)$, $u=1-\cos t$. The logarithmic modulus of the characteristic function of $X-k$ is equal to $-vu-Wu^2+o(W)$, because $\tfrac12\log(1-2w_i u)=-w_i u-w_i^2u^2+O(w_i^3)$, $\sum w_i^3=o(W)$. Its phase is equal to $d\sin t+O(W)$. Indeed, the factor for low-probability success is $1+q_i(e^{it}-1)$. The factor for high-probability success can be rewritten as the conjugate of rare failures, plus the phase of the Poisson term. The sum of continuous logarithmic branches starting from zero yields a second-order error that is at most a constant multiplied by $\sum q_i^2\le4W$. Therefore, Fourier inversion gives

$$
\Pr(X=k)=H(v)-WH''(v)-\tfrac12 d^2J(v)+o(W+d^2).
$$

The phase remainder is uniform because $|d|W+W^2+d^4=o(W+d^2)$. The Stirling formula is given as $\sqrt{2\pi\lambda}\,\pi_\lambda(k)=1-1/(12\lambda)+o(\lambda^{-1})$, due to $k-\lambda\to0$. Combining these yields a signed stability expansion.

$$
\frac{Q(X)}K=1-\frac{(v-v_*)^2}{8v_*^2}-\frac{W}{2v_*^2}
-\frac{2v_*-1}{4v_*^2}d^2+\frac1{12\lambda}
+o\big((v-v_*)^2+W+d^2+\lambda^{-1}\big).
$$

<a name="s089-04"></a>

### Upper and lower bounds for the fixed mean

Let $\beta$ be the expected number of failures in the high-probability group. According to [Section 79](proof.md#s079), $\beta\to v_*/2$, and $\sum_{p_i>1/2}w_i=\beta+o(1)$. This group contains $k\sim\lambda$ items, hence

$$
W\ge \frac{(\sum_{p_i>1/2}w_i)^2}{k}=\frac{v_*^2+o(1)}{4\lambda}.
$$

By absorbing the remainder into the coefficients of the three negative square terms in the expansion, the upper bound of the theorem is obtained. For a prescribed sequence of means choose laws whose scores are within $o(\lambda^{-1}+d_\lambda^2)$ of the suprema. The construction below forces their scores to tend to $K$, so the expansion applies.

Let $k$ be a nearest integer to a large mean $\lambda$, set $d=\lambda-k$, and let $q=k(1-\sqrt{1-(v_*-d)/k})$. Take the independent sum

$$
X=\operatorname{Bin}(k,1-q/k)+\operatorname{Poi}(q+d).
$$

It has a mean $\lambda$, variance $v_*$, $q\to v_*/2$, and $W=(v_*^2+o(1))/(4\lambda)$. As the mass in $k$ approaches $H(v_*)$, hence $Q\to K$, substituting into local expansion yields two correction coefficients. If only strict finite Bernoulli sums are allowed, [Section 74](proof.md#s074) maintains the same upper bound for the two moments approximation. If $\lambda$ maintains a positive distance from the integer mean while still yielding $Q\to K$, it contradicts $d\to0$. Finally, if there exists an arbitrarily large mean satisfying $Q\ge K$, [Section 73](proof.md#s073) forces it to approach $K$, and the two strictly negative primary correction terms above eliminate this distribution. Construction along the integer mean can still approach $K$.

<a name="s090"></a>

## 90. An endpoint slope and a finite approximation scheme

<a name="s090-01"></a>

### Theorem 72

The next term for the optimal coefficient $C(\delta)$ of the fixed relative variance deficit in [Section 78](proof.md#s078) is at the high-deficit endpoint.

$$
\sqrt{1-\delta}\,C(\delta)
=K\left(1-\frac{1-\delta}{24v_*}+o(1-\delta)\right),\qquad \delta\uparrow1.
$$

Therefore, this endpoint is approached from below. The relative slope is $1/(24v_*)\simeq0.05274406$. The absolute constant over the entire interval $C_0=\sup_X Q(X)$ can be obtained using the following finite algorithm by sandwiching it between two sides to any desired precision. The sharp-constant theorem in the accompanying article gives $C_0=K$. The approximation here is independent of that theorem.

<a name="s090-02"></a>

### Endpoint expansion

Write $\epsilon=1-\delta$, and take the integer $m$ closest to $v_*/\epsilon$. Given $\delta$, take $X=\operatorname{Bin}(m,\sqrt\delta)+\operatorname{Poi}(m(1-\sqrt\delta))$, thus having $\lambda=m,\ v=m\epsilon=v_*+O(\epsilon)$, and $W=(v_*^2+o(1))/(4m)$. Substitute the expansion from [Section 89](proof.md#s089) for the lower bound. Conversely, choose a distribution within $o(\epsilon)$ of the optimum at this deficit. By [Section 79](proof.md#s079), there must be $v\to v_*$, $\lambda\to\infty$. The upper bound in [Section 89](proof.md#s089) can eliminate the non-positive mean shift and variance shift terms, yielding $Q/K\le1-1/(24\lambda)+o(1/\lambda)$. If $d^2$ or $(v-v_*)^2$ is larger, the retained negative terms will only reduce the upper bound. This is proved using $1/\lambda=\epsilon/v$.

If a distribution at this endpoint achieves the error $o(\epsilon)$, it expands back to $v-v_*=o(\lambda^{-1/2})$, $\lambda-k=o(\lambda^{-1/2})$, and $\lambda W\to v_*^2/4$. The proof involves first using the positive lower bound of the negative coefficients, substituting the near-optimal difference bound back into the expansion, resulting in $(v-v_*)^2+d^2+W=O(\lambda^{-1})$. Then, the lower bound of $W$ from [Section 89](proof.md#s089) is taken term by term. Specifically, $\lambda\sum_{p_i\le1/2} w_i^2\to0$. And if $\bar w=k^{-1}\sum_{p_i>1/2}w_i$, then $\lambda\sum_{p_i>1/2}(w_i-\bar w)^2\to0$. These conditions describe to what extent rare failures must be spread across the high-probability trials to attain the second-order bound.

<a name="s090-03"></a>

### Global absolute constant

Given the integer $L\ge2$, the central cell Stirling lower bound in [Section 80](proof.md#s080) (whose proof holds for $\lambda\ge2$) and the point mass bound $\sqrt v\,\Pr(X=j)\le h(v_*)$ give $Q(X)\le K e^{2/L}$ for $\lambda\ge L$. $\lambda\le1$ is then given by the small mean value bound with $Q(X)\le\max_{0\le\delta\le1}\sqrt{1-\delta}\,e^\delta=\sqrt{e/2}$. The two numbers $K$ and $\sqrt{e/2}$ are both approximable lower bounds.

Take the integer $N,M$, and define $w=L^2/(N+1)$, $a=(N+1)/M\le1/2$. Enumerate $N$ values, taking the Bernoulli probability of $0,1/M,\ldots,1$ and a non-negative $1/M$ grid Poisson mean, and keep the candidate for the total mean $\lambda'\in[1/2,L]$. Compute the normalized density ratio at $0\le j\le\lceil L\rceil$, denoted as 0 when the variance is zero. Let $B$ be the maximum value of these values, $K$ and $\sqrt{e/2}$. Then

$$
B\le C_0\le\max\left\{K e^{2/L},\ e^aB+2e\sqrt L\,[\,w+a+\sqrt{w+a}\,]\right\}.
$$

If the grid candidate has a deterministic success, it can be approximated according to [Section 80](proof.md#s080). $K$ can also be strictly enclosed by the unique extremal point in [Section 89](proof.md#s089) and the Bessel positive series.

To prove the upper bound, only $1\le\lambda\le L$ is needed. By arranging the Bernoulli probabilities in nonincreasing order and replacing the tail after $N$ with a Poisson term with the same mean, the total variation and variance increase at most to the sum of squared tail probabilities, bounded by $w$. This is because $p_{N+1}\le L/(N+1)$. The remaining parameters and the Poisson mean are rounded down to the grid, resulting in a maximum additional loss of $a$ in total variation and variance, and $\lambda-a\le\lambda'\le\lambda$. The total variation between the equal mean Bernoulli and Poisson distributions is at most the square of the probability, and the coupling error between similar parameters is at most the difference between parameters. Therefore, at the maximizing central index of the original distribution, $\pi_{\lambda'}(j)/\pi_\lambda(j)\le e^a$, and $\sqrt{v/\lambda}\le\sqrt{v'/\lambda'}+\sqrt{w+a}$, $\pi_\lambda(j)\ge1/(2e\sqrt L)$. By substituting the point probability error and the square root error respectively, we obtain the stated upper bound. First, increase $L$, then increase $N$ and $M$ to reduce the gap, and the scale of the algorithm can be very large. [Section 89](proof.md#s089) also states that if $C_0>K$, the large mean can be excluded. In the closed model of bounded means, the boundedness of the mean, as described in [Section 80](proof.md#s080), yields this maximum value. Here, the lower bound of the mean can be a positive constant, because $\lambda\downarrow0$ implies $Q\le e^\lambda\to1$.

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