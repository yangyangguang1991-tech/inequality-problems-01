# The sharp square-root constant for Poisson-binomial density ratios

Yang-Guang Yang

## Question

What is the sharp uniform square-root factor for pointwise comparison with a Poisson law of equal mean, and how can the optimum at prescribed moments be computed?

## Result and approach

The optimal uniform constant for the square-root bound is determined by the sharp point-mass constant of Baillon, Cominetti and Vaisman. We give an analytic proof. Two moment constraints and first and second variations reduce a possible maximizer to a binomial plus a Poisson variable. Conditioning on a common Poisson summand exchanges the index and the binomial size. On the diagonal a differential inequality for a Laguerre polynomial confines a stationary point to a range where a Bessel comparison is strict. Separate rational certificates enter the fixed-deficit problem through 71/100. We also determine the unique maximizing law for means close to sufficiently large integers and derive the first two correction terms at integer means. At sufficiently small fixed relative variance we determine the optimal laws and prove that two adjacent indices exchange optimality exactly once per cell.

## Scope and attribution

The problem follows the Evidence Press variance-bound manuscript. The argument below establishes the uniform comparison and strict nonattainment. The calculation at prescribed mean and variance is a separate optimization problem. At positive variance deficit at most three fifths the exact optimum is attained by a single Bernoulli trial. The global square-root proof is analytic. The extension of the fixed-deficit result to three fifths uses a rational certificate.

## The sharp global constant

**Theorem.** Let $X$ be the sum of an independent Poisson variable of parameter $a\ge0$ and a finite or countable family of independent Bernoulli variables with summable probabilities $p_i\in[0,1]$. Let $\lambda$ and $v$ be its mean and variance, with $v>0$. Write $\pi_\lambda(j)=e^{-\lambda}\lambda^j/j!$. Then
$$
Q(X)=\sqrt{v/\lambda}\sup_{j\ge0}\frac{\Pr(X=j)}{\pi_\lambda(j)}
<K=\sqrt{2\pi}\,\max_{z>0}\sqrt z\,e^{-z} I_0(z).
$$
Here $I_0(z)=\sum_{n\ge0}(z/2)^{2n}/(n!)^2$. The constant $K$ is best possible and no law attains it. In particular $C_0=K$ in Section 90. The same sharp factor applies to the supremum over events of positive Poisson probability by summation and by considering singletons.

[Evidence Press](https://evidencepress.org/releases/poisson-binomial-density-ratio/) asks whether any absolute constant works with the square root of the mean-to-variance ratio. Its candidate manuscript treats the first power. The argument draws on [Dümbgen and Wellner, Theorem 2](https://arxiv.org/pdf/1910.03444#page=2), an extremal reduction related to [Mattner](https://arxiv.org/abs/2204.06040), and the point-mass constant of [Baillon, Cominetti and Vaisman](https://doi.org/10.1017/S0963548315000127). The key step is the exclusion of finite-mean maximizers. The exchange identity and a differential comparison replace any need for a finite-range computation.

### Central indices and limiting behavior

Set $H(z)=e^{-z}I_0(z)$, $h(z)=\sqrt z\,H(z)$ and $\eta=\max h$. Fourier inversion of the characteristic function bounds each mass by
$$
\frac1\pi\int_0^\pi e^{-v(1-\cos t)}\,dt=H(v).
$$
Indeed the squared modulus of a Bernoulli factor is $1-2p(1-p)(1-\cos t)$. The integral identity follows by expanding the two exponentials with arguments $(v/2)e^{\pm it}$. The series gives $vH''+(2v+1)H'+H=0$, hence $(e^{2v}h')'=-e^{2v}h/(4v^2)<0$. Together with the elementary estimates below this proves that $h$ increases to a unique maximum and decreases thereafter.

For clarity we give the central-index reduction. At fixed mean and number of Bernoulli variables, maximize a linear combination of masses. As a function of the success probabilities it is symmetric and multiaffine. A maximizer chosen to have the fewest interior probabilities has all its interior probabilities equal, since on two unequal interior coordinates with fixed sum it is affine in their product and the product is interior to its feasible interval. At a maximum the slope must then vanish and moving to a boundary with a zero or one reduces the count. For a nondegenerate shifted binomial with $t$ initial successes and last index $n$, the ratio of successive masses on its support is
$$
\frac{\lambda-t}{j+1-t}\frac{n-j}{n-\lambda}.
$$
For $j\ge\lambda$ it is at most $\lambda/(j+1)$, and for $j+1\le\lambda$ it is at least that number. The corresponding cross-multiplied inequalities also hold off the support and for a point mass. Apply the reduction to the signed difference of the two sides in each case. By approximation they hold for the stated model. Thus one of $\lfloor\lambda\rfloor,\lceil\lambda\rceil$ attains the maximum.

As $\lambda\to\infty$, Stirling's formula gives $\sqrt\lambda\,\pi_\lambda(j)\to(2\pi)^{-1/2}$ at either central index. Thus the upper limit of $Q$ is at most $K$. Conversely let $z$ maximize $h$ and take $m$ Bernoulli trials of success probability $1-z/(2m)$ plus an independent Poisson variable of mean $z/2$. The mean is $m$, the variance tends to $z$ and the mass at $m$ tends to the probability that two independent Poisson variables of mean $z/2$ agree, namely $H(z)$. This gives the matching limit. Approximating the Poisson variable by a binomial also gives sharpness for finite sums.

### Scalar bounds and small means

We record three elementary inequalities,
$$
h(4/5)>15/32,\qquad h(3/2)<451/1000,\qquad h(153/100)<4492/10000 .
$$
For a short verification put $D=\sum_{i=0}^4(t/2)^{2i}/(i!)^2$ and $E=\sum_{i=0}^9 t^i/i!$. Each omitted tail is at most twice its first term by term ratios. At $t=4/5$ these sums give $I_0(t)>1.1665$ and $e^t<2.2256$. At $3/2$ and $153/100$ they give upper bounds $1.6468,1.6767$ on $I_0$ and lower bounds $4.4816,4.6181$ on the exponential, respectively. Squaring gives the claims. Since $h$ first increases and its weighted derivative is strictly decreasing, it has a unique maximum and decreases beyond $3/2$. In particular
$$
h(3/2)<\eta(1-1/36),\qquad h(153/100)<\eta(1-1/24).
$$

For $0<\lambda\le1$ we give a direct proof of the upper estimate in [Dümbgen and Wellner, Theorem 2](https://arxiv.org/pdf/1910.03444#page=2). For a finite Bernoulli sum put $q_i=p_i/\lambda$, $F(t)=\prod_i(1-tq_i)$ and $B=\sum_i q_i^2$. All roots of $F$ are at least one, hence so are those of $-F'$ by Rolle's theorem. The latter polynomial has constant term one and linear coefficient $B-1$. Factoring it into normalized linear factors gives $-F'(t)\le e^{-(1-B)t}$ on $[0,1]$, also for the empty product. The mass at one is $-\lambda F'(\lambda)$ and the mass at zero is at most $e^{-\lambda}$. The central-index reduction and approximation with the same mean therefore give, with $\Delta=1-v/\lambda$,
$$
Q\le\sqrt{1-\Delta}\,e^\Delta\le\sqrt{e/2}<\sqrt{2\pi}\,(15/32)<K .
$$
The last comparisons use $e<11/4$ and $\pi>3.14$.

### Reduction of a possible maximizer

Suppose any law gives $Q\ge K$. If the supremum exceeds $K$, choose a maximizing sequence. Its means are bounded by the limiting argument. If the supremum equals $K$, start with the posited equality law. By the preceding strict bound we may assume $\lambda>1$. The central indices stay bounded, so the scores are bounded as well. The variances stay bounded away from zero because the corresponding Poisson masses are bounded below on this compact mean range.

Approximate each law by a finite Bernoulli sum of the same mean, keeping a sufficiently long initial segment and replacing the rest, including the Poisson term, by many equal trials. The variances and chosen masses converge. Holding the finite length, mean and variance fixed, first maximize this mass and then maximize the sum of cubed probabilities among the maximizers. There are at most two distinct interior probabilities. Indeed three distinct ones can be varied by fixing their sum and pairwise product sum and varying the product in both directions. Small changes of the constant term of their monic cubic preserve three distinct roots in $(0,1)$. The mass is affine in that product, and the sum of cubes is strictly increasing in it. This is the two-moment argument of the type studied by Mattner.

Pass to a subsequence keeping the index $j$ fixed and every multiplicity constant or tending to infinity. Deterministic successes have bounded multiplicity. A growing class has probability tending to zero and, after taking a subsequence, converges to a Poisson law with its limiting mean. This follows from the binomial generating function or the sum of the squared probabilities. The resulting law attains the global maximum, has positive variance and has one of two forms apart from deterministic successes. It is either a finite Bernoulli sum with at most two interior types or a Poisson variable plus at most one interior type. We maximize at the selected index, so no differentiability of a maximum over indices is needed. By construction $|j-\lambda|\le1$ in the limit. Reselect a central maximizer if the limiting mean is an integer, giving $|j-\lambda|<1$.

### Stationarity and deterministic successes

Write $P_j=\Pr(X=j)$, $P=P_j$, $d=j-\lambda$ and
$$
A=\frac{d+1/2}{\lambda}-\frac1{2v},\qquad
T=\sum_i p_i^2(1-p_i),\qquad \tau=\sum_i p_i^2=\lambda-v.
$$
We have $\tau>0$ since a Poisson law has $Q=1$. Writing a missing mass as zero, for an interior trial write $R_i(k)$ for the mass after deleting that trial, and $D_i=R_i(j-1)-R_i(j)$. Differentiating the logarithm of the score with respect to $p_i$ gives
$$
D_i/P=A+p_i/v.
$$
For a deterministic success the left side must be at least $A+1/v$. Adding a new trial at zero gives $P_{j-1}/P-1\le A$, with equality if $a>0$ by differentiation in $a$. Use $R_i(j)=P-p_i D_i$ and $R_i(j-1)=P+(1-p_i)D_i$. The identity $jP=aP_{j-1}+\sum p_i R_i(j-1)$ now gives
$$
d=vA+T/v,\qquad d+\tfrac12=\frac{\lambda T}{v\tau}\le1.
$$
The last inequality is Cauchy–Schwarz, $\tau^2\le\lambda\sum p_i^3$. In particular $-1/2\le d\le1/2$.

Let $t$ count deterministic successes. Applying the same counting identity at $j+1$ yields
$$
(j+1-t)P_{j+1}/P=\lambda-t-(\tau-t)A-(\tau-t-T)/v.
$$
Consequently $1-P_{j+1}/P=(\lambda-t)(A+1/v)/(j+1-t)$. For a deterministic trial this left side is $D_i/P$. Since $d>-1$ and $A+1/v>0$, its required inequality is impossible. Thus $t=0$.

### Excluding two distinct interior probabilities

Suppose there are two such values $x<y$, necessarily in a finite sum without a Poisson term. Write $n$ for its length after deleting zeros. Counting failures on the event $X=j-1$ gives
$$
(n-j+1)P_{j-1}=\sum_i(1-p_i)R_i(j-1).
$$
After substitution and use of $d=vA+T/v$ this becomes
$$
(n-j+1)(P_{j-1}/P-1-A)=(d-1)A .
$$
The new-trial inequality implies $A\ge0$.

Use the backward difference $\nabla R(k)=R(k-1)-R(k)$, extending masses by zero. Let $R$ be the law after deleting one $x$ and one $y$. Comparing the two first derivatives gives $\nabla^2 R(j)=-P/v$. Adding back both trials gives $P_{j-1}-P=AP+xy\nabla^3R(j)$, so $\nabla^3R(j)\le0$.

If $x$ occurs twice, let $S$ denote the law after deleting two trials of parameter $x$ and one of parameter $y$. Vary the two $x$ trials by opposite amounts $u,-u$. The variance drops by $2u^2$ and the mass changes by $-u^2\nabla^2(S*\operatorname{Bern}(y))(j)$. At a maximum this second difference must be at least $-P/v$. Comparing with $R=S*\operatorname{Bern}(x)$ gives $\nabla^3S(j)\ge0$.

Put $b_i=\nabla^2 S(i)$, $c_i=\nabla^2R(i)=(1-x)b_i+xb_{i-1}$. We have $c_{j-1}\le c_j<0$ and $b_j\le b_{j-1}$. Thus $b_{j-2}\le b_{j-1}$, and both $b_{j-2}$ and $b_j$ are negative. The coefficients $b_i$ are those of the real-rooted polynomial $(z-1)^2\mathbb E z^S$, writing $S$ also for the deleted sum. There are exactly two sign changes by Descartes' rule applied to the polynomial and to its reflection, since the roots consist of two positive and all remaining negative roots. Both endpoint coefficients are positive. Hence $b_{j-1}\le0$. But
$$
b_{j-1}^2\ge\frac{j}{j-1}b_{j-2}b_j
$$
excludes this local maximum. Indeed $j\ge2$ since $c_0>0$, and the inequality follows from $(f')^2-ff''\ge0$ at zero for the $(j-2)$nd derivative $f$ of the polynomial, by real-rootedness. This proves that $x$ occurs once.

Write $m=n-1$, $w=y(1-y)$, $q=y-x$ and $z=x+vA=d-mwq/v$. Then $0<x\le z<d\le1/2$. Conditioning on the single $x$ gives
$$
\frac{D_x}{P}=\frac{d-q}{n w-q(d-q)}
=\frac{d-q}{v+q(1-2x-d)}=\frac z v.
$$
Here $D_x$ is the derivative for the single trial with probability $x$. The first identity follows by taking the difference of adjacent $\operatorname{Bin}(m,y)$ masses divided by their mixture, also at $j=n$. As $v(d-q-z)=-qx(1-x)$, cross multiplication gives $x(1-x)=z(2x+d-1)$. Thus $2x+d-1>0$ before using $z\le1/2$ and $d\le1/2$ to bound the right side by $x-1/4$. This would require $x\ge1/2$, a contradiction.

### The binomial and Poisson family

We are left with $\operatorname{Bin}(m,p)+\operatorname{Poi}(a)$, where $m\ge1$, $0<p<1$ and $a\ge0$. Write $q=1-p$, $x=mq$ and $\lambda=mp+a$, so $v=px+a=\lambda-mp^2$. The stationary identities simplify to
$$
d=\tfrac12-ap/v,\qquad A=(1/2-p)/v,\qquad D_i/P=1/(2v).
$$
In fact $T=p^2x$ and $\tau=mp^2$. Thus $R_i(j)/P=1-p/(2v)\ge0$, so $v\ge p/2$. We have $j\ge1$ since $\lambda>1$ and $|d|\le1/2$.

**Exchange of index and binomial size.** Put $c=mp/\lambda$, $\theta=1-pc=v/\lambda$ and
$$
Y=\operatorname{Bin}(j,c)+\operatorname{Poi}(x),\qquad
V=\operatorname{Var}Y=m\theta+d\,c(1-c).
$$
For independent Poisson counts $Z,U,W$ of means $mp,x,a$, respectively, condition the event $Z+U=m$, $Z+W=j$ first on the first sum and then on the second. The conditional common count is binomial in each case. Consequently
$$
\frac{P}{\pi_\lambda(j)}=\frac{\Pr(Y=m)}{\pi_m(m)} .
$$
This also holds for $a=0$, when $c=1$.

For any positive integer $n$ the Stirling upper bound on $n!$ gives
$$
\sqrt{2\pi n}\,\pi_n(n)\ge e^{-1/(12n)}>1-1/(12n).
$$
The original Fourier bound and its counterpart for $Y$ imply two exclusions for a score at least $K$.

- If $d\ge0$, $m\ge3$ and $V\ge3/2$, then $\sqrt{m\theta}\Pr(Y=m)\le h(V)\le h(3/2)$. The identity and the Stirling estimate give $Q<K$.
- If $d\le0$, then $j\le\lambda\le j+1/2$. The function $\sqrt t\,\pi_t(j)$ is increasing on this interval. Thus $Q<K$ follows for $j\ge3$ and $v\ge3/2$, or for $j=2$ and $v\ge153/100$, by applying the same estimates to the original law.

### The off-diagonal cases

**More binomial trials than the index.** Suppose $m>j$. Eliminating $a$ from $d=1/2-ap/v$ gives
$$
(m-j)p^2=d\,[v(1+p)-p^2]-vq/2 .
$$
The bracket is at least $pq/2>0$. It follows that $d>0$, so $m>j>\lambda>1$. Moreover $x=m-j+a+d>1$, whence $v=px+a>p$. Substitution gives $x=m-j+1/2+a(1-p/v)\ge3/2$. Thus $V\ge x\ge3/2$ and the first exclusion applies.

**Two identities for small binomial sizes.** If $j>m$ then $a>0$. For $m=1,2$ define
$$
B_0=1,\quad B_1=qa+pj,\quad B_2=B_1^2-p^2j .
$$
For $l=0,1,2$ the mass at $j$ for $\operatorname{Bin}(l,p)+\operatorname{Poi}(a)$ is $\pi_a(j)B_l/a^l$. The stationary deletion identity requires
$$
L_m=2v(B_m-aB_{m-1})-pB_m=0 .
$$
Write $C=1+2p-4p^2$. Substituting $a=v-mpq$ and $j=a+mp+1/2-ap/v$ gives, with the corresponding $m$ in each line,
$$
\begin{aligned}
2vL_1/p^2&=Cv-2p^2q,\\
4v^2 L_2/p^2&=[2Cv-p(64p^3-84p^2+16p+7)]v^2\\
&\quad+16p^3q[(2-p-2p^2)v-p^2q].
\end{aligned}
$$
These expansions can also be obtained by putting $B_1=v-mpq+mp^2+p/2-p^2a/v$ into the formula for $L_m$.

**Index larger than the number of trials, with nonpositive displacement.** Let $k=j-m\ge1$, $d\le0$. Then
$$
v=k+(1+p)x-d\ge1,\qquad
v=k+\tfrac12+x(1+p-1/m-p^2/v).
$$
The second formula uses $-d=p-1/2-p^2x/v$. Its bracket is nonnegative since $v\ge1$. Hence $v\ge3/2$, sufficient when $j\ge3$. If $j=2$ then $m=1$. Now $p\ge1/2$ by the equation for $d$, while $C>0$ by $L_1=0$, giving $p<5/6$. The last formula improves to
$$
v=3/2+qp(1-p/v)>3/2+(1/6)(1/2)(4/9)>153/100 .
$$
This proves the second exclusion in the remaining case.

**Index larger than the number of trials, with positive displacement.** Suppose $j>m$ and $d>0$. Then $\lambda\ge m+1/2$ and $2p\le1+mp^2/\lambda$ by the formula for $d$. Solving the weaker quadratic inequality with $\lambda$ replaced by $m+1/2$ yields
$$
p\le\frac{1}{1+1/\sqrt{2m+1}},\qquad
V\ge m\theta\ge m\left(1-\frac{mp^2}{m+1/2}\right)
\ge\sqrt{2m+1}-1 .
$$
The last quantity exceeds $3/2$ for $m\ge3$. For $m=1,2$ we have $p<7/10$ and $C>11/25$ by concavity. For $m=1$, $v\ge3/2-p^2>1$ and $2p^2q\le8/27$, contradicting $L_1=0$. For $m=2$ we have $v\ge5/2-2p^2>3/2$, giving $(2-p-2p^2)v>p^2q$ since $2-p-2p^2>8/25$ and $p^2q\le4/27$. The other bracket in the expression for $4v^2L_2/p^2$ is at least
$$
g(p)=5+3p-40p^2+76p^3-48p^4>0 .
$$
Indeed with $p=7t/(10(1+t))$ the polynomial $(1+t)^4 g(p)$ has coefficients $5,22.1,16.7,13.168,2.0432$ in ascending order. This contradicts $L_2=0$. All decimals here are exact rationals.

### A differential comparison on the diagonal

Let $j=m$. The case $a=0$ would give $x=1/2$ and $p>1/2$ because $\lambda>1$. Then
$$
P_{m-1}/P-1=(1/2-p)/p>(1/2-p)/v=A ,
$$
contradicting the new-trial inequality. Hence $a>0$. Define
$$
y=a/p,\qquad s=x+y=v/p,\qquad z=xy,\qquad T_s=1-1/(2s).
$$
The deleted mass at $m$ is positive, so $s>1/2$ by $R_i(m)/P=1-p/(2v)$. Since $d=x-py=1/2-py/s$, we have
$$
(2s-1)d=qy,\qquad (y-x)(s-1/2)=xy(s-1)/m .
$$
In particular $d>0$ and $m>\lambda>1$.

Put
$$
F(z)=\sum_{i=0}^m \frac{m(m-1)\cdots(m-i+1)}{m^i}\frac{z^i}{(i!)^2},
\qquad \mu(z)=zF'(z)/F(z)
$$
with constant term one. Conditional on total count $m$, the number $I$ of failed trials has weights proportional to the terms of $F$. Indeed there must be exactly $I$ Poisson arrivals. Thus $\mathbb E I=\mu(z)$ and
$$
\mu(z)=mq\,R_i(m)/P=xT_s .
$$
The ratio of consecutive terms gives $\mathbb E I^2=z(1-\mu/m)$, and differentiation gives
$$
z\mu'(z)=\operatorname{Var} I=z(1-\mu/m)-\mu^2 .
$$
Equivalently $F$ is the Laguerre polynomial $L_m(-z/m)$ in the ordinary normalization. We will need only the displayed recurrence.

**Claim.** The two stationary equations above cannot hold with $s\ge1$.

For every $s\ge1$ take the unique $r\in[0,1)$ solving
$$
\frac{r}{1-r^2}=\frac{s(s-1)}{2m(2s-1)} .
$$
At a stationary point $r=(y-x)/s$ by the equation for $y-x$. Along this curve let
$$
z(s)=\frac{s^2(1-r^2)}4,\qquad M(s)=\frac{(s-1/2)(1-r)}2 .
$$
We prove $\mu(z(s))<M(s)$. At $s=1$, $r=0$ and $z=M=1/4$, while $\mu<z$ by $\mathbb E I\le\mathbb E I^2=z(1-\mu/m)$.

For $u=s-1>0$, put
$$
D=M'-\frac{z'}{z}\{z(1-M/m)-M^2\}
$$
where primes on $M,z$ denote derivatives in $s$. To make the comparison explicit, implicit differentiation and substitution for $1/m$ give
$$
\begin{aligned}
r'&=\frac{r(1-r^2)}{1+r^2}\left(\frac1s+\frac1u-\frac2{2s-1}\right),\\
z'/z&=\frac{2}{1+r^2}\left(\frac1s-\frac{r^2}{u(2s-1)}\right),\\
z(1-M/m)-M^2&=\frac{(1-r^2)(s-1/4)}4
-\frac{r(s-1/2)^2(1-r)}{2u}.
\end{aligned}
$$
Using $2M'=1-r-(s-1/2)r'$ and collecting powers of $r$ now gives
$$
\begin{aligned}
\frac{8s(1+r^2)u^2(2u+1)}{1-r}D
&=u^2(2u+1)(1+r)+r^2u(4u^2+3u+1)\\
&\quad-r^3(u+1)(4u^2+5u+2).
\end{aligned}
$$
Since $r/(1-r^2)$ is increasing and at $r=u/s$ it equals $su/(2s-1)$, the defining equation gives $r\le u/s$. Bound the last term using $r(u+1)\le u$. The right side is at least
$$
u(2u+1)\{u(1+r)-r^2\}>0 ,
$$
as $r<1$ and $r\le u$. Thus $D>0$. At a first zero of $M(s)-\mu(z(s))$ its derivative would be $D>0$ by the differential equation, impossible for a first zero reached from above. This proves the claim, since the required equality would be $\mu=M$.

### The last interval on the diagonal

We have $1/2<s<1$ and $0<y<x$ by the stationary equation, so $y<1/2$. We next show $y>1/4$. The terms of $F$ give
$$
\frac{z}{1+z}\le\mu(z)\le z .
$$
For the lower bound use $\mathbb E I\ge\Pr(I\ge1)=1-1/F(z)$ and $F(z)\ge1+z$. The upper bound follows from the second moment.

Suppose $y\le1/4$. Then $T_s=\mu/x\le y$ gives $s\le2/3$ and $z\le s^2/4\le1/9$. Thus $T_s\ge y/(1+z)\ge9y/10$. With $t=y/s$ we get
$$
t\le 2y(1-9y/10),\qquad (1-s)/s\le1-9y/5 .
$$
The stationary equation gives $m(x-y)T_s=xy(1-s)/s$. Since $m\ge2$ this implies
$$
18(1-2t)\le10(1-t)(1-9y/5).
$$
The difference of the two sides decreases in $t$. At the stated upper bound on $t$ the difference is $8-34y+(54/5)y^2+(162/5)y^3$, decreasing and positive on $[0,1/4]$ by differentiation and evaluation at the right endpoint. This is a contradiction.

Finally $P=e^{-a}p^m F(xy)$, $\lambda=p(m+y)$, so
$$
Q=\sqrt s\,e^{m-x}\frac{m!}{(m+y)^{m+1/2}}F(xy).
$$
Since $F(xy)\le I_0(2\sqrt{xy})\le I_0(s)$, Stirling's upper bound gives
$$
Q\le\sqrt{2\pi}\,h(s)
\exp\left(\frac1{12m}+y-(m+1/2)\log(1+y/m)\right).
$$
For $t\ge0$, $\log(1+t)\ge2t/(2+t)$ by differentiation. Hence the exponent is at most
$$
\frac1{12m}-\frac{y(1-y)}{2m+y}<0 .
$$
Indeed $6y(1-y)>1+y/(2m)$ on $[1/4,1/2]$ for $m\ge2$, by concavity and the endpoints. Thus $Q<K$ also on the diagonal. This rules out every possible maximizing law of value at least $K$. Together with the limiting example it proves strict nonattainment and sharpness. The proof is complete without using any numerical enclosure program.

## Rigidity of sequences approaching the constant

The limiting example is forced up to errors tending to zero. Let $z_*$ be the unique maximizer of $h$. For each law write
$$
m=\#\{i:p_i>1/2\},\qquad
b=a+\sum_{p_i\le1/2}p_i,\qquad c=\sum_{p_i>1/2}(1-p_i),
\qquad U=\sum_i p_i^2(1-p_i)^2 .
$$
Here $m$ counts nearly certain trials and is unrelated to a common binomial size in the reduction.

**Theorem.** Along a sequence of the stated laws, $Q\to K$ if and only if
$$
m\to\infty,\qquad U\to0,\qquad b\to z_*/2,\qquad c\to z_*/2 .
$$
For every such sequence each maximizing central index eventually equals $m$. More quantitatively there are absolute constants $C,\epsilon>0$ such that if $Q>K-\epsilon$ and $j$ is a maximizing central index then
$$
U+(v-z_*)^2+(b-c)^2+(j-m)^2
\le C(K-Q+1/\lambda).
$$

**Proof.** First $\lambda\to\infty$ if $Q\to K$. Otherwise a bounded-mean subsequence would give an actual maximizing law by the same two-moment compactness argument used above. The uniform small-mean bound and the lower bound on the variance apply unchanged. For a central index, Stirling's formula with remainder gives
$$
Q=\sqrt{2\pi v}\Pr(X=j)+O(1/\lambda)
$$
uniformly as $\lambda\to\infty$, since $\sqrt v\Pr(X=j)\le\eta$ and $|j-\lambda|\le1$. Consequently $h(v)\to\eta$. Strict increase and decrease on either side of $z_*$ imply $v\to z_*$. The differential equation yields $h''(z_*)=-h(z_*)/(4z_*^2)<0$. For all scores sufficiently close to $K$ we may therefore work on a fixed compact neighborhood of $z_*$ in $(0,\infty)$, and
$$
(v-z_*)^2+H(v)-\Pr(X=j)\le C(K-Q+1/\lambda)
$$
with a possibly changing absolute constant $C$.

For $u=1-\cos t$, the modulus of the characteristic function is at most $\exp(-vu-Uu^2)$, by $\log(1-x)\le-x-x^2/2$. The estimate extends through a zero factor by continuity. Since $U\le v/4$, integrating on the part $\pi/2\le t\le\pi$ gives $H(v)-\Pr(X=j)\ge c_0 U$ with an absolute $c_0>0$ on this neighborhood.

Let $r_i=\min(p_i,1-p_i)$. Then $0\le b+c-v=\sum_i r_i^2\le4U$. Compare $X-m$ with the difference of independent Poisson variables of means $b,c$. The error in every mass is at most $\sum_i r_i^2$. Indeed a Bernoulli variable of mean $r$ and a Poisson variable of that mean differ in total variation by $r(1-e^{-r})\le r^2$, and convolution with independent factors contracts total variation. Truncation proves the countable version. Thus $b+c$ stays bounded, and $\ell=j-m$ stays bounded since $\lambda=m+b-c$.

For the Poisson difference the loss from $H(b+c)$ at index $\ell$ equals
$$
\frac1\pi\int_0^\pi e^{-(b+c)(1-\cos t)}
[1-\cos((b-c)\sin t-\ell t)]\,dt .
$$
This integral is bounded below by a positive constant times $(b-c)^2+\ell^2$ on the indicated bounded range. In fact on a fixed short interval starting at zero the absolute phase is at most one, so use $1-\cos x\ge x^2/4$ there. The Gram matrix of $\sin t$ and $t$ on that interval is positive definite by linear independence. As $H$ has bounded derivative on this range, the integral is at most $H(v)-\Pr(X=j)+C U$. This proves the quantitative assertion. Integrality now gives $j=m$ eventually. Also $b+c\to z_*$, $b-c\to0$ and $m\to\infty$, as required.

Conversely the four limits imply $\lambda\to\infty$, $v\to z_*$ and $\Pr(X=m)\to H(z_*)$ by the same total variation estimate. Now $m-\lambda\to0$, so the score evaluated at $m$ tends to $K$. The sharp upper bound proves the converse.

## Exact optimizers near large integer means

Write $M(\lambda)=\sup_{\mathbb EX=\lambda} Q(X)$ for the class of the theorem, including the independent Poisson summand. The preceding rigidity can be strengthened to an exact description on open intervals of means.

**Theorem.** There are constants $m_0$ and $d_0>0$ such that for integers $m\ge m_0$ and $|d|<d_0$, the unique maximizing law at mean $\lambda=m+d$ is
$$
\operatorname{Bin}(m,1-c/m)+\operatorname{Poi}(c+d),
$$
with independent terms and a unique parameter $c$ close to $z_*/2$. It is a real analytic function of $(1/m,d)$ in a neighborhood of $(0,0)$, evaluated at these parameters. The maximizing central index is $m$. The same supremum holds for finite Bernoulli sums but is not attained in that smaller class.

At integer means the next correction and the optimal variance are
$$
\begin{aligned}
M(m)/K&=1-\frac1{24m}+\frac{25-12z_*}{1152m^2}+O(m^{-3}),\\
v_{\rm opt}&=z_*-\frac{z_*(2z_*+1)}{4m}+O(m^{-2}).
\end{aligned}
$$
The neighborhood and order thresholds in this result are existential.

### A strict replacement at fixed mean

Consider any sequence with $\lambda=m+d$, $m\to\infty$, $d\to0$ and $Q\to K$. By rigidity the number of trials with $p_i>1/2$ equals $m$ eventually, since it differs from $\lambda$ by $o(1)$. These trials have failure probabilities $r_1,\ldots,r_m$ with sum $c\to z_*/2$. The remaining Bernoulli probabilities $s_i$ and Poisson mean sum to $c+d$. Every individual rare probability tends uniformly to zero. The score is evaluated at $m$.

Replace all failures by trials of probability $\bar r=c/m$ and replace the remaining successes by one Poisson variable of mean $c+d$. Call the new law $X_0$. Define
$$
E_-=\sum_{i=1}^m(r_i-\bar r)^2,\qquad E_+=\sum_i s_i^2,\qquad E=E_-+E_+ .
$$
Then $v_0=\operatorname{Var}X_0=2c+d-c^2/m$ and $v=v_0-E$. If $E=0$ the replacement changes nothing. Otherwise we show the strict gain
$$
\frac{Q_m(X_0)-Q_m(X)}{Q_m(X_0)}
=\left(\frac1{2z_*^2}+o(1)\right)E ,
$$
where $Q_m$ denotes evaluation at index $m$ before maximizing. The remainder must be relative to $E$ even when $E$ is arbitrarily small compared with $1/m$.

Let $a_\pm=e^{\pm it}-1$ and let $\phi,\phi_0$ be the characteristic functions after subtracting $m$. Uniformly on $[-\pi,\pi]$ the logarithms continuous from zero satisfy
$$
\log\phi-\log\phi_0=-\tfrac12(a_-^2 E_-+a_+^2 E_+)+o(E).
$$
For the successes use $\log(1+sa_+)-sa_+=-s^2a_+^2/2+O(s^3)$. For failures expand $\log(1+ra_-)$ about $\bar r$. The first-order terms sum to zero and the second derivative is $-a_-^2+O(\max_i r_i)$ throughout the interval of expansion. These bounds sum absolutely and prove the relative remainder.

As $\phi_0\to e^{-z_*(1-\cos t)}$ uniformly, the imaginary parts of the two squared factors integrate to zero against the limit. With $u=1-\cos t$ their real parts both equal $2(u^2-u)$. Exponentiating and integrating therefore gives
$$
\Pr(X=m)-\Pr(X_0=m)=-E(H''(z_*)+H'(z_*))+o(E).
$$
In the score the variance factor contributes $-E/(2z_*)+o(E)$ in relative units. Since $H'/H=-1/(2z_*)$ and $H''/H=1/(2z_*^2)$ at the maximizer, the asserted gain follows. This step tests the sign of the replacement at a fixed index, so it does not require differentiating a maximum.

### Existence, uniqueness and uniformity

For $h=1/m$ the centered characteristic function of the candidate is
$$
\phi_0(t)=\exp\left((c+d)a_++h^{-1}\log(1+hca_-)\right).
$$
The singularity at $h=0$ is removable by the convergent power series, uniformly in $t$ on the integration interval and locally in all three parameters. At fixed $m,d$ the score at $m$ differs by a positive constant independent of $c$ from
$$
G(c,h,d)=\sqrt{2c+d-hc^2}\ \frac1{2\pi}\int_{-\pi}^\pi\phi_0(t)\,dt .
$$
This function is real analytic near $(z_*/2,0,0)$ and $G(c,0,0)=\sqrt{2c}H(2c)$. Its second derivative in $c$ there is strictly negative. On a fixed small closed interval about $z_*/2$ this strict concavity persists for small $h,d$. The implicit function theorem gives a unique interior critical point and maximizer $c(h,d)$ there. All candidate parameters are feasible after shrinking the neighborhood.

If these maximizers failed to dominate every different law uniformly for large $m$ and small $|d|$, one could choose $m\to\infty$, $d\to0$ and different laws with scores at least the candidate score at $m$. That score tends to $K$ by the formula for $G$ and Stirling's formula. Rigidity now applies. Each competitor is evaluated at $m$ and its failure sum lies in the chosen interval eventually. A positive $E$ gives a strict improvement by replacement, contradicting maximality within the interval. At zero $E$ strict concavity forces the candidate parameter, also a contradiction. This proves the uniform claim against every different law. The candidate itself has no different maximizing central index after shrinking the range, by the same sequential rigidity argument. Finally $c+d>0$, so the optimal law has infinite support. Approximation of the Poisson term by equal Bernoulli trials preserves the mean and proves the assertion for finite sums.

### The second correction at integer means

Set $d=0$ and use $v=2c-c^2/m$ as local parameter, so $c=v/2+v^2/(8m)+O(m^{-2})$. In this subsection primes denote differentiation in $v$. Expanding the formula for $\phi_0$ gives
$$
\begin{aligned}
\log|\phi_0|&=-vu-\frac{v^2u^2}{4m}
+\frac{v^3}{m^2}\left(\frac{u^2}{8}-\frac{u^3}{6}\right)+O(m^{-3}),\\
\arg\phi_0&=-\frac{v^2}{4m}u\sin t+O(m^{-2}).
\end{aligned}
$$
Indeed the failure contribution to the log modulus is $(m/2)\log(1-2(c/m)(1-c/m)u)$ and the Poisson contribution is $-cu$. Use $\sin^2 t=2u-u^2$ in the cosine of the phase. Averaging the real part yields
$$
\Pr(X_0=m)=H-\frac{v^2 H''}{4m}
+\frac{1}{m^2}\left[\frac{v^3}{8}(H''+\tfrac43 H''')
+\frac{v^4}{16}(H''''+H''')\right]+O(m^{-3}).
$$
All remainders here hold with two derivatives in $v$ on a smaller compact neighborhood by the same uniform analyticity. By Stirling's expansion with the $1/(12m)$ term in the logarithm,
$$
Q_m(X_0)/K=\frac{\sqrt v H(v)}{\sqrt{z_*}H(z_*)}
\left[1+\frac{f(v)}m+\frac{g(v)}{m^2}+O(m^{-3})\right],
$$
where
$$
\begin{aligned}
f(v)&=\tfrac1{12}-v^2H''/(4H),\\
g(v)&=\tfrac1{288}-v^2H''/(48H)
+\frac{v^3}{8H}(H''+\tfrac43H''')
+\frac{v^4}{16H}(H''''+H''').
\end{aligned}
$$
Write $z=z_*$. Differentiating the equation for $H$ gives $H'''/H=(z-2)/(2z^3)$ and $H''''/H=(3-2z-z^2)/z^4$ there. Hence
$$
f(z)=-1/24,\qquad f'(z)=-(2z+1)/(16z),\qquad
g(z)=1/72-z/24-z^2/32 .
$$
The leading normalized factor has derivative zero and second derivative $-1/(4z^2)$ at $z$. Stationarity thus gives $v_{\rm opt}=z+4z^2f'(z)/m+O(m^{-2})$. Substitution adds $2z^2 f'(z)^2$ to $g(z)$ in the second coefficient, giving $(25-12z)/1152$ as claimed.

## The optimizer with two prescribed moments

There is a neighborhood of $(z_*,0)$ in the $(v,d)$ plane such that for every sufficiently large integer $m$ and $(v,d)$ in this neighborhood, the unique maximizing law at mean $\lambda=m+d$ and variance $v$ is
$$
X_{m,v,d}=\operatorname{Bin}(m,1-c/m)+\operatorname{Poi}(c+d),
\qquad c=\frac{v-d}{1+\sqrt{1-(v-d)/m}} .
$$
The summands are independent. The central maximizing index is $m$.

**Proof.** The formula is the small root of $2c+d-c^2/m=v$, and $c,c+d$ tend to $z_*/2$ as $1/m,v-z_*,d$ tend to zero. The score at $m$ then tends to $K$. Suppose there were counterexamples along such a sequence. A competing law with score at least this large has its central maximum at $m$ eventually, by rigidity. Let $c_1$ denote its sum of failure probabilities among the $m$ high trials. The fixed-mean replacement above gives the candidate with parameter $c_1$, raising the variance by $E$. We have
$$
E=(c_1-c)(2-(c_1+c)/m),\qquad c_1-c=O(E).
$$
On this short segment the logarithmic derivative in the failure sum of the candidate's score at $m$ is $o(1)$, uniformly by the formula for $G$ and its stationary limit. Restoring the variance therefore costs only $o(E)$ in relative score. The strict gain $(1/(2z_*^2)+o(1))E$ survives whenever $E>0$. For $E=0$ both the failure sum and the law already coincide. This sequential contradiction proves the uniform neighborhood assertion. Rigidity also selects $m$ for the candidate itself.

The same supremum is available with finite Bernoulli sums at exactly these moments. Replace the Poisson component by $N$ trials of probability $(c_N+d)/N$ and solve $2c_N+d-c_N^2/m-(c_N+d)^2/N=v$ near $c$. The derivative in $c_N$ at $1/N=0$ is $2-2c/m>0$, giving feasible solutions converging to $c$. The maximizing law has unbounded support, so no finite sum attains that value.

## A lattice correction at prescribed relative variance

For $0<e<1$ let $C(1-e)$ be the supremum of the pointwise density ratio subject only to $v/\lambda=e$. Both the mean and the variance may vary. This is the fixed-deficit question in [Evidence Press, Proposition 8.1 and the subsequent questions](https://evidencepress.org/releases/poisson-binomial-density-ratio/). We determine its optimizing laws for all sufficiently small positive $e$. The symbol $e$ here denotes the relative variance, and exponentials are written with $\exp$.

**Theorem.** Write $z=z_*$ and set
$$
r_0=-\frac{6z+1}{12},\qquad x=\frac z e+r_0,\qquad
B=\frac{17-36z}{1152}+\frac{z^2}{64(2z-1)} .
$$
Then
$$
\frac{\sqrt e\,C(1-e)}{K}
=1-\frac{e}{24z}+\frac{e^2}{z^2}
\left(B-\frac{\operatorname{dist}(x,\mathbb Z)^2}{8}\right)+O(e^3).
$$
There is a unique optimal law except at one transition in each interval $n\le x\le n+1$ for all sufficiently large integers $n$. At the transition there are exactly two optimal laws. The transition is at $x=n+1/2+O(1/n)$. For each such interval the optimal law is selected from two candidates, with indices $m=n,n+1$. The smaller index wins to the left of the transition. Each candidate has the preceding two-moment form with
$$
\lambda=m+d_m,\qquad v=e(m+d_m),\qquad
d_m=-\frac{ze}{4(2z-1)}+O(e^2).
$$
The exact $d_m$ is the unique critical point near zero of the candidate's score at $m$ along the constraint. The value of the supremum is unchanged for finite Bernoulli sums. It is not attained by such sums in this range.

### A uniform expansion with two free parameters

Let $h=1/m$, $u=1-\cos t$ and $F(v,d,h)=Q_m(X_{m,v,d})/K$. In the following expansion $h$ takes reciprocal-integer values. Put $w=v-z$, $R=|w|+|d|+h$. Then
$$
\begin{aligned}
F={}&1-h/24+g(z)h^2+h f'(z)w-hd/8\\
&-w^2/(8z^2)-(2z-1)d^2/(4z^2)+O(R^3),
\end{aligned}
$$
where $f'(z)=-(2z+1)/(16z)$ and $g(z)=1/72-z/24-z^2/32$ as above. The remainder after $j$ derivatives in $v,d$ is $O(R^{3-j})$ for $j=1,2$.

To verify this, separate the factor
$$
S_m=\frac{m!\exp(m)}{\sqrt{2\pi m}\,m^m}
=1+h/12+h^2/288+O(h^3)
$$
in the score. The other factors are analytic near $(z,0,0)$. They are the ratio $\sqrt v/(\sqrt z H(z))$, the mass at $m$ given by the integral for $G$, and
$$
\exp\left(d-(1/h+1/2)\log(1+hd)\right).
$$
Consequently ordinary Taylor bounds apply with the stated derivatives. The terms at $d=0$ have already been calculated. At $h=0$ the real integrand for the mass is $\exp(-vu)\cos(d\sin t)$, so all first derivatives in $d$ vanish there. Its quadratic coefficient is $-J(v)/2$, where
$$
J(v)=\frac1\pi\int_0^\pi \exp(-vu)\sin^2 t\,dt=\frac{H(v)+H'(v)}v .
$$
The second equality follows by integrating the derivative of $\sin t\exp(-vu)$. It gives the displayed coefficient of $d^2$. Note that $z>1/2$ since the derivative of $\sqrt v H(v)$ at $1/2$ is positive, using $I_0'(1/2)>0$.

For clarity the mixed term can be computed without any second-order substitution in $c$. With $c_0=(v-d)/2$, the first derivative in $h$ of the log modulus at zero is $-c_0^2u^2$, and that of the phase is $-c_0^2u\sin t$. These follow by differentiating the log characteristic function at fixed $v,d$. Thus the mixed derivative of the mass at $d=h=0$ is
$$
\frac v2 H''(v)-\frac{v^2}4 J'(v).
$$
At $v=z$, divide by $H(z)$ and add the mixed derivative $-1/2$ from the exponential normalization. Since $J'(z)/H(z)=-3/(2z^2)+1/z^3$, the result is $-1/8$.

### Localization before rounding

For a benchmark take $m$ nearest to $z/e$, $d=0$ and $v=em$. The expansion gives $F=1-e/(24z)+O(e^2)$. For any sequence of laws with $e\downarrow0$ reaching at least this benchmark, rigidity gives $v\to z$, $m\to\infty$ and $d\to0$ for the number $m$ of nearly certain trials. The fixed-moment result therefore bounds their scores by the candidate scores with the same two moments. This reduction is uniform for small $e$, by contradiction along sequences.

Since $h=e/(v-ed)$, we have $h=e/z+O(e(|w|+e|d|))$. Both quadratic losses in the expansion have positive coefficients. Absorbing the cubic remainder for small $|w|+|d|+e$, comparison to the benchmark gives
$$
w^2+d^2\le C_1(e^2+e(|w|+|d|)).
$$
Consequently $w,d=O(e)$ and $r=m-z/e=w/e-d$ is bounded. This is the step that reduces the unbounded choice of integer to a fixed number of nearby candidates. Only those candidates can equal or exceed the benchmark. A maximum exists because the parameter intervals can now be closed inside the preceding neighborhood and the score is continuous.

For every $m$ with bounded $r$, the function $d\mapsto F(e(m+d),d,1/m)$ is strictly concave in a common small neighborhood of zero. Its second derivative tends at the center to $-(2z-1)/(2z^2)$ and remains negative throughout a sufficiently small neighborhood by continuity. Its first derivative at zero is $-e/(8z)+O(e^2)$. Thus it has a unique interior maximum there, and Taylor expansion gives the formula for $d_m$. All estimates are uniform on any fixed bounded range of $r$.

### Comparing adjacent indices

Write $F_m(e)$ for the optimized value at this index. Using $w=e(r+d_m)$ and $h=e/z-r e^2/z^2+O(e^3)$ gives
$$
F_m(e)=1-\frac{e}{24z}+\frac{e^2}{z^2}
\left[g(z)+\left(\frac1{24}+zf'(z)\right)r
-\frac{r^2}{8}+\frac{z^2}{64(2z-1)}\right]+O(e^3).
$$
Completing the square gives the bracket $B-(m-x)^2/8$. For $n\le x\le n+1$ every integer outside $\{n,n+1\}$ is separated from the nearest integer by a gap of at least one in squared distance. Thus the uniform error excludes all those integers for large $n$. The maximum of the two remaining expressions proves the expansion even at a tie.

To prove uniqueness of the transition one must control slopes as well as values. Keep $m$ fixed and let $e=z/(x-r_0)$. By stationarity in $d$ the derivative of $F_m$ in $x$ is just $(-e^2/z)(m+d_m)\,\partial_v F$, with $F_v$ evaluated at the optimizer. Uniformly on the cell,
$$
F_v=h f'(z)-w/(4z^2)+O(e^2),
\qquad
\frac{d F_m}{dx}=\frac{e^2}{z^2}\left(\frac{m-x}{4}+\frac1{24}\right)+O(e^3).
$$
Here the factor multiplying $F_v$ is $(m+d_m)(-e^2/z)$, since $m$ stays fixed in each derivative. There is no differentiation of a Stirling remainder with respect to an integer. Thus $F_{n+1}-F_n$ has derivative $e^2/(4z^2)+O(e^3)>0$. Its values have opposite signs at the ends of the cell and it vanishes only at the stated transition. Strictness of the two-moment replacement and strict concavity give exactly the claimed number of laws. The finite-sum statement follows by the two-moment approximation above.

## Related optimization problems

[Scott Schubr, edition 2, DOI 10.5281/zenodo.24769557](https://research.luminaryoddities.org/LO-2026-0352/v/2) studies the optimal standardized Bernoulli point probability with a given number of trials and target index. That objective includes the standard deviation. The present objective also contains the mean-dependent denominator $\sqrt\lambda\,\pi_\lambda(j)$. The fixed-mean result allows the number of trials to vary. In the relative-variance problem the denominator varies with the candidate even at fixed index. These differences prevent a direct transfer of the maximizers.

## The location of a tie beyond the second-order lattice term

The transition has a convergent local expansion even though the individual factorial corrections were used only asymptotically. Let $x_n$ be the transition in the cell $[n,n+1]$, and put $e_n=z/(x_n-r_0)$. Then
$$
\begin{aligned}
x_n&=n+\tfrac12+\sigma e_n+O(e_n^2),\\
\sigma&=\frac{(z-1)(120z^3-176z^2+59z-5)}
{288z(2z-1)^2}>0 .
\end{aligned}
$$
Thus the smaller index still wins at the midpoint of every sufficiently late cell. In fact $x_n-n-1/2$ is a real analytic function of $1/(n+1/2-r_0)$ near zero, evaluated at this sequence.

### Why the comparison is analytic

Remove $S_m$ from $F$ and let $\ell(v,d,h)$ denote the logarithm of the remaining positive analytic factor. Use independent variables $e,r,y$ and substitute
$$
h=\frac{e}{z+er},\qquad d=ey,\qquad v=z+er+e^2y .
$$
For a feasible integer index $r=m-z/e$. All local analytic assertions below are uniform for $r$ in a fixed compact interval about the two candidate offsets. The derivative of the substituted $\ell$ with respect to $y$ is divisible by $e^2$ in the analytic power series. The quotient at zero is
$$
-\frac1{8z}-\frac{2z-1}{2z^2}y .
$$
This follows directly from the mixed and pure quadratic terms above. The implicit function theorem therefore supplies an analytic solution $y(e,r)$ with $y(0,r)=y_0=-z/(4(2z-1))$. By the localization and concavity already established this is exactly $d_m/e$ on the integer candidates.

Write $W(e,r)$ for the substituted $\ell$ at this solution. The exact log score difference for the next index minus the present one is
$$
\mathcal D(e,r)=W(e,r+1)-W(e,r)
+1-(1/h+1/2)\log(1+h).
$$
Indeed the last two terms are $\log(S_{m+1}/S_m)$ by the factorial recurrence. The singularity at zero is removable. In particular this analytic extension of the difference makes no assumption of convergence for Stirling's series. Its quotient by $e^2$ is analytic and has value $-(r+1/2-r_0)/(4z^2)$ at zero, by the second-order calculation. Equivalently one may expand the last two terms directly, obtaining $-h^2/12+h^3/12+O(h^4)$.

Set $\delta=x-n-1/2$ and $t=1/(n+1/2-r_0)$. Substitute $r=r_0-1/2-\delta$ and $e=zt/(1+t\delta)$ into this analytic quotient. The derivative in $\delta$ at the origin is $1/(4z^2)>0$. The implicit function theorem and uniqueness of the tie prove analyticity as asserted. The two analytic equations also determine every further coefficient by recursion.

### The cubic coefficient

For a check of the shift put
$$
\begin{aligned}
A(v)&=\tfrac12\log v+\log H(v),&
D_0(v)&=-J(v)/(2H(v)),\\
M(v)&=\frac{v H''(v)}{2H(v)}-\frac{v^2 J'(v)}{4H(v)}-\tfrac12,&
G_2(v)&=g(v)-f(v)^2/2 .
\end{aligned}
$$
In the log score, the terms of degrees zero, one and two in $h$ are respectively
$$
\begin{aligned}
&A(v)-A(z)+D_0(v)d^2+O(d^4),\\
&h\big(f(v)+M(v)d+O(d^2)\big),\\
&h^2\big(G_2(v)+O(d)\big).
\end{aligned}
$$
Here we add $h/12$ to $\ell$ for the first factorial correction. Its adjacent difference agrees with the exact factorial log difference through degree three. The even expansion on the first line uses the cosine integral at $h=0$.

In degree three in $e$, terms from $hd^2$, $h^2d$ and $h^3$ are independent of $r$ at $y=y_0$ and cancel in the comparison. The change from $y_0$ to $y(e,r)$ also contributes nothing in this degree, since the coefficient at degree two is stationary in $y$ at $y_0$. Expanding the displayed terms gives the polynomial $P(r)=p_1r+p_2r^2+p_3r^3$ up to a common constant. All functions on the right below are evaluated at $z$.
$$
\begin{aligned}
p_1&=A''y_0+D_0'y_0^2+M'y_0/z
       +y_0/(8z^2)+G_2'/z^2-2G_2/z^3,\\
p_2&=f''/(2z)-f'/z^2+f/z^3,\qquad p_3=A'''/6 .
\end{aligned}
$$
For reproducibility the required derivatives are
$$
\begin{aligned}
A'''&=(z+1)/(2z^3),& D_0'&=(4z-3)/(8z^3),\\
M'&=3/(16z),& f''&=(2z-1)/(8z),\\
g'&=\frac{12z^3-17z^2-10z+1}{192z}.
\end{aligned}
$$
These follow by differentiating before substitution. In particular, for $h_j=H^{(j)}(z)/H(z)$ use $h_0=1$, $h_1=-1/(2z)$ and
$$
zh_{j+2}+(2z+j+1)h_{j+1}+(2j+1)h_j=0 .
$$
Substitution in $\mathcal D/e^2$ gives the displacement coefficient
$$
-4z^2\big[p_1+2r_0p_2+(3r_0^2+1/4)p_3\big]=\sigma .
$$
To verify its sign, $3/4<z<4/5$ by the sign of $(1-2v)I_0(v)+2vI_0'(v)$ at the endpoints and uniqueness. In each of the series for $I_0$ and $I_0'$ one may use the terms from $(v/2)^{2j}/(j!)^2$ through $j=4$ and their derivatives, with each tail bounded by twice its first term by ratios. The cubic in the numerator is negative on this interval by convexity and its two endpoint values. This proves strict positivity. The derivation uses only the local optimizer for sufficiently small positive relative variance.

## The other endpoint of the fixed-deficit problem

Here the variance is close to the mean. Write $\Delta=1-v/\lambda$, so $\Delta=1-e$ in the preceding notation. The bracket in [Evidence Press, Proposition 8.1](https://evidencepress.org/releases/poisson-binomial-density-ratio/) includes $\exp(\Delta)$ as a lower bound. On an explicit interval this lower bound is the exact maximum.

**Theorem.** For $0<\Delta\le1/16$,
$$
C(\Delta)=\exp(\Delta).
$$
The unique maximizing law is $\operatorname{Bern}(\Delta)$, with maximizing index one. In particular a single finite trial attains this optimum. This conclusion concerns a different endpoint from the switching theorem. The exact first transition is determined in the section on unrestricted sums.

### Strictness at small means

For $\lambda\le1$ use the polynomial argument above with $q_i=p_i/\lambda$, $B=\sum_i q_i^2$ and $M=\sum_i q_i^3$. For a finite Bernoulli sum write $-F'(t)=\prod_j(1-r_j t)$ with $0\le r_j\le1$. Comparing its first two nonconstant coefficients gives
$$
\sum_j r_j=1-B,\qquad
\sum_j r_j^2=B+B^2-2M\ge B(1-\sqrt B)^2
$$
since $M\le B^{3/2}$. Thus the density ratio at one is at most
$$
\exp\big(\Delta-\lambda^2 B(1-\sqrt B)^2/2\big)
$$
by $\log(1-z)\le-z-z^2/2$, also by continuity at a zero factor. The same bound holds by the earlier finite approximation, with $B=\Delta/\lambda$ for the general law. The ratio at zero is at most one. Equality requires $B=1$ because $\Delta>0$. Since $\sum_i q_i\le1$, this forces one trial of probability $\lambda=\Delta$ and no other positive parameter. Conversely that law has ratio $\exp(\Delta)$ at one.

### A uniform coefficient bound at larger means

Take $\lambda\ge1$ and either central integer $j$. Define
$$
\begin{aligned}
b_i&=p_i/\sqrt{\lambda\Delta},\quad s_k=\sum_i b_i^k,\quad s_2=1,\\
A(w)&=\prod_i(1+b_iw)\exp(-b_iw)=\sum_{k\ge0}a_kw^k,\\
B_j(w)&=(1+w/\sqrt\lambda)^j\exp(-\sqrt\lambda\, w)
=\sum_{k\ge0}P_k\,w^k/k!.
\end{aligned}
$$
The normalized product converges locally uniformly by square summability. The Poisson generating function multiplied by $A(\sqrt{\lambda\Delta}(z-1))$ is the probability generating function of $X$. Consequently
$$
\Pr(X=j)/\pi_\lambda(j)=\sum_{k\ge0}a_k P_k\Delta^{k/2}.
$$
Indeed the coefficient ratio for a factor $\exp(\sqrt\lambda\,w(z-1))$ is $B_j(w)$ by changing the Poisson mean. Comparing its Taylor coefficients proves the identity, with termwise extraction justified by local uniform convergence. This is the Poisson-Charlier expansion. See [Zacharovas and Hwang](https://arxiv.org/abs/0810.4756) for the Charlier approach to Poisson approximation. The signed low-degree bounds below are for the two central indices.

For any complex $w$,
$$
|A(w)|\le\exp(|w|^2/2),\qquad
|B_j(w)|\le\exp(|w|^2/2)\left(\exp(\lambda-j)(j/\lambda)^j\right)^{1/2}.
$$
The first estimate uses $|1+y|^2\le\exp(2\operatorname{Re}y+|y|^2)$. For the second put $x=|1+w/\sqrt\lambda|^2$ and maximize $x^j\exp(\lambda(1-x))$ at $x=j/\lambda$. The parenthetical factor is at most $\exp(1/2)$. To see this, the logarithm $\lambda-j+j\log(j/\lambda)$ is largest at an endpoint of the allowed interval. On the upper side $j=\lambda+1$ its value is at most $1/(2\lambda)$ by integrating $\log(1+t/\lambda)\le t/\lambda$ over $[0,1]$. On the lower side hold $j\ge1$ fixed and increase $\lambda$ from $j$ to $j+1$. Integrating $t/(j+t)\le t/j$ gives at most $1/(2j)$.

Cauchy's estimate on the circle of radius $\sqrt k$ and the upper Stirling bound now give, for $k\ge5$,
$$
|a_kP_k|\le\exp(1/4)k!(\exp(1)/k)^k < 3.3\sqrt k .
$$
For the last strict inequality use $\sqrt{2\pi}\exp(1/4+1/60)<3.3$. Thus the absolute tail from degree five, divided by $\Delta$, is less than $0.16$, since it is bounded by
$$
\frac{3.3\sqrt5}{64(1-\sqrt{6/5}/4)}<0.16 .
$$

### The three low coefficients

One has $a_1=0$, $a_2=-1/2$, $a_3=s_3/3$ and $a_4=1/8-s_4/4$. Let $y=j-\lambda$, so $-1\le y\le1$. Direct expansion gives
$$
\begin{aligned}
P_2&=(y^2-j)/\lambda,\\
P_3&=(2j-3jy+y^3)/\lambda^{3/2},\\
P_4&=(3j^2+j(-6+8y-6y^2)+y^4)/\lambda^2 .
\end{aligned}
$$
We verify $-P_2/2\le0.6$, $P_3\le2$ and $|P_4|\le5$.

For $P_2$ a positive extra term $(y-y^2)/\lambda$ in $-P_2$ requires $j\ge2$ and $y>0$. Then $5(y-y^2)\le 2-y\le\lambda$, using the negative discriminant of $5y^2-6y+2$.

For $P_3$, if $y\ge0$ and $j\ge2$, use $3jy-y^3\ge3y$ and $(1-y/j)^{3/2}\ge1-3y/(2j)$. The numerator is at most $2j(1-y/j)^{3/2}$. If $y=-t\le0$ and $j=1$ then $P_3=(2-t)\sqrt{1+t}\le2$. For $j\ge2$ use $2(j+t)^{3/2}\ge2j^{3/2}+3\sqrt j\,t$. Subtracting the numerator leaves a lower bound $(j-\sqrt j)(2\sqrt j-3t)+t^3$. It is nonnegative for $j\ge3$, and for $j=2$ also when $t\le0.9$. Above $0.9$ the last cube exceeds the possible loss, which is less than $0.2$.

For $P_4$, five times the denominator minus the numerator is
$$
2j^2+6j-18jy+6jy^2+5y^2-y^4 .
$$
It decreases up to $y=1$, by differentiation, and is then $2(j-1)(j-2)\ge0$. Five times the denominator plus the numerator is at least $8j^2-14j$ if $j\ge2$. If $j=1$ then $y\le0$ and the sum is $2-2y-y^2+y^4>0$.

Finally $0\le s_3,s_4\le1$. After subtracting one and dividing by $\Delta$, the density ratio is bounded above by
$$
0.6+\frac23\cdot\frac14+\frac58\cdot\frac1{16}+0.16 < 1 .
$$
It is strictly below $\exp(\Delta)$ before normalization. Central-index reduction completes the proof.

## The exact fixed-deficit maximum through one quarter

**Theorem.** For every $0<\Delta\le1/4$ the sharp constant is $C(\Delta)=\exp(\Delta)$. The only maximizing law is a single Bernoulli trial of probability $\Delta$, and its maximizing index is one. This includes the Poisson component and countable Bernoulli families in the competing class.

**Proof.** Retain the preceding notation. At index one the small-mean argument in fact holds for any mean. In the finite approximation every root of $F$ is at least $\lambda$ as well as at least one, since each original probability is at most one. Hence the factors of $-F'$ evaluated at $\lambda$ are nonnegative by interlacing. The same strictness term survives in the limit. For $\lambda\ge1$ and $\Delta\le1/4$ it is strictly positive since $B=\Delta/\lambda<1$. Thus we need only consider $j\ge2$, $|y|=|j-\lambda|\le1$.

Put $u=2\sqrt\Delta\le1$. In the Charlier series subtract one and divide by $\Delta$. The sum of the terms of degrees two to four is at most
$$
-P_2/2+\max(0,P_3)/6+|P_4|/32\le4/5 .
$$
The joint estimate in this display is important. Separate worst-case bounds would lose too much. We give the polynomial details below.

For degrees five and six, expansion of the logarithm of $A$ gives
$$
a_5=s_5/5-s_3/6,\qquad
a_6=-s_6/6+s_4/8+s_3^2/18-1/48 .
$$
Think of the $b_i$ as values with probabilities $b_i^2$. Jensen's inequality gives $s_3^3\le s_5\le s_3$ and $s_4^2\le s_6\le s_4$. Also $s_4\le s_3\le\sqrt{s_4}$. Consequently $|a_5|<0.059$ by the maximum of $x/6-x^3/5$ and the bound $1/30$ in the other direction. For $x=s_4$,
$$
x^2/18-x/24-1/48\le a_6
\le -x^2/6+13x/72-1/48 ,
$$
so $|a_6|<0.029$. The higher coefficients satisfy $|a_k|\le(\exp(1)/k)^{k/2}$ by the preceding circle bound.

Use the next six estimates. The last row bounds $1000|a_kP_k|/2^{k-2}$, using $\exp(1)<2.719$ and squaring where necessary.
$$
\begin{array}{c|rrrrrr}
k&5&6&7&8&9&10\\ \hline
|P_k|\ \text{at most}&11&22&60&176&578&2171\\
\text{contribution bound}&82&40&70&37&21&13
\end{array}
$$
From degree eleven onward the earlier estimate $3.3\sqrt k$ bounds the normalized tail by
$$
u^9\frac{3.3\sqrt{11}}{2^9(1-\sqrt{12/11}/2)}
<0.045u^9 .
$$
Thus the normalized ratio excess is at most
$$
0.8+0.308u^3<1+u^2/8\le(\exp(\Delta)-1)/\Delta .
$$
Here $u^3\le u^2$ and $0.308-1/8<0.2$. The strict comparison and the small-mean equality test prove the theorem.

### Algebra for the central polynomial bounds

The following coefficient test gives a finite way to check the arithmetic by hand. All bounds involve polynomials in two variables only. Write $L=j-y$ and $N_k=L^{k/2}P_k$. The generating function gives
$$
N_0=1,\qquad N_1=y,\qquad N_{k+1}=(y-k)N_k-kL N_{k-1}.
$$
For $y\ge3/4$, $N_3=j(2-3y)+y^3\le0$ since it is decreasing in $y$ there and negative at $3/4$ for $j\ge2$. The earlier bounds $0.6+5/32<4/5$ suffice. On the remaining interval it is enough to check, for each sign,
$$
36(128 L^2+80N_2 L\pm5N_4)^2-160^2 L N_3^2\ge0 .
$$
The bracket is positive by the same separate bounds. Division and taking the square root now give the joint estimate. For the middle degrees the polynomials to check are $M_k^2L^k-N_k^2$ with $M_k$ the first numerical row of the table.

For completeness, here are the substitutions and coefficient counts. For neighboring integers $l,r$ in any indicated list of endpoints, put
$$
y=\frac{l+rt}{4(1+t)},\qquad j=J+x,\qquad x,t\ge0 .
$$
Use all consecutive pairs in the list, including interval endpoints by continuity. For a polynomial $Q=\sum c_{ab}j^a y^b$ multiply the result by $(4+4t)^h$. The coefficient of $x^i t^s$ is the integer
$$
\sum_{a,b} c_{ab}\binom ai J^{a-i}4^{h-b}
\sum_{v=0}^b \binom bv l^{b-v}r^v\binom{h-b}{s-v}.
$$
Omit invalid binomial indices. For a single value $j=J$ keep only $i=0$.

For the joint test use $J=2$, $h=8$, endpoints $-4,-2,0,1,2,3$. The minimum coefficients for the minus and plus signs across the five charts are $1892522500$ and $9364045824$, respectively. For the other tests take $h=2k$. The column for $j=2$ uses endpoints $-4,-2,0,2,4$. The column for $j\ge3$ uses $J=3$ with endpoints $-4,0,4$. Applying the displayed sum gives the following counts of strictly positive coefficients, with all other coefficients zero.
$$
\begin{array}{c|rr}
 k&j=2&j\ge3\\ \hline
5&43/44&132/132\\
6&52/52&182/182\\
7&60/60&240/240\\
8&68/68&305/306\\
9&76/76&380/380\\
10&84/84&462/462
\end{array}
$$
In the first column the denominator is $4(2k+1)$ and in the second it is $2(k+1)(2k+1)$. The entries are counts with their totals. The polynomial test uses the integer restriction on $j$ only to separate $j=2$ from $j\ge3$. This extension leaves the earlier sharp global square-root proof and its analytic switch calculation independent of the coefficient table.

## The exact fixed-deficit maximum through one half

**Theorem.** For $0<\Delta\le1/2$ one has $C(\Delta)=\exp(\Delta)$. The unique maximizing law is Bernoulli with parameter $\Delta$, with maximizing index one. This statement allows countably many Bernoulli terms and an independent Poisson component.

The extension to one half uses a finite integer certificate. The analytic argument for the global square-root constant does not use this verification.

**Proof.** The index-one interlacing argument just given uses only $B=\Delta/\lambda<1$ when $\lambda\ge1$, so it still applies. The smaller means were treated by the same argument with its equality condition. By localization it remains to give a strict upper bound for $j\ge2$, $L=\lambda=j-y$, $|y|\le1$.

Let $r=\sqrt{2\Delta}$ and $T_k=P_k/2^{(k-2)/2}$. In the notation of the Charlier expansion the ratio minus one divided by $\Delta$ is
$$
\sum_{k\ge2}a_k T_k r^{k-2}.
$$
We majorize it strictly by
$$
J(r)=1+r^2/4+r^4/24+r^6/192\le(\exp(\Delta)-1)/\Delta .
$$
Use the random variable $Z$ which takes the values $b_i$ with masses $b_i^2$. In particular $0\le Z\le1$ and $s_k=\mathbb E Z^{k-2}$. The first five terms are bounded above by the expectation of
$$
\begin{aligned}
M(Z,r)={}&-T_2/2+T_3 Zr/3+T_4(1/8-Z^2/4)r^2\\
&+T_5(Z^3/5-Z/6)r^3\\
&+[T_6(-Z^4/6+Z^2/8-1/48)+\max(0,T_6)Z^2/18]r^4 .
\end{aligned}
$$
This follows by expanding the logarithm as above and using $s_3^2\le s_4$ when $T_6$ is positive. Otherwise discard the nonpositive term.

### A mean-square bound on the coefficient circle

We will use, for integers $n\ge8$,
$$
\sum_{k\ge0}|a_k|^2n^k\le0.344\,\exp(n).
$$
Indeed, for $w=\sqrt n\exp(it)$ put $z_i=\cos t+\sqrt n b_i/2$ and $x_i=2\sqrt n b_i z_i$. Then
$$
\exp(-n)|A(w)|^2=\prod_i(1+x_i)\exp(-x_i).
$$
For $x>-1$ Jensen's inequality gives
$$
x-\log(1+x)=x^2\int_0^1\frac{v\,dv}{1+vx}
\ge\frac{x^2}{2(1+2x/3)} .
$$
For $x_i=-1$ the factor vanishes. Otherwise the last bound at $x_i$ is at least $b_i^2 F(z_i)$, where
$$
F(z)=\begin{cases}16z^2/(1+4z)&z\ge0,\\16z^2&z<0.\end{cases}
$$
For $z\ge0$ use that $2n/(1+4\sqrt n z/3)$ increases with $n$ and $\sqrt8<3$. For $z<0$ simply bound the positive denominator by one. Applying convexity of the exponential to the weighted sum with weights $b_i^2$ bounds the product by $\sum_i b_i^2\exp(-F(z_i))$. These arguments hold for countable lists by convergence of the normalized product and Jensen's inequality for the discrete probability measure.

By Parseval it suffices to bound the average of $\exp(-F(\cos t+h))$ for $0\le t\le\pi$ and each fixed $h\ge0$. Shifts greater than one are dominated by the shift one. Divide each of $t/\pi$ and $h$ into 32 equal intervals on $[0,1]$. On each rectangle use the smallest value $v$ of $F$ on an enclosing interval for $\cos t+h$. Take zero if the interval contains zero and otherwise use its endpoint nearest zero. An upper bound for the integrand is
$$
\left(\sum_{i=0}^8 v^i/i!\right)^{-1}.
$$
For the cosine at $k\pi/32$, $0\le k<32$, use the Taylor polynomial through degree 18 at $3.14160k/32$ for the lower bound and through degree 20 at $3.14159k/32$ for the upper bound. These bounds follow by monotonicity and the alternating remainder. Use $-1$ at the final endpoint. The bounds on $\pi$ follow by taking eight and nine terms for the two arctangents in Machin's formula. Rounding each integrand bound up to a multiple of $10^{-9}$, the maximum of the 32 row sums in units of $10^{-9}$ is $10941919835$, less than $32\cdot344000000$. This proves the mean-square bound.

### Tail and finite comparison

For the three triples $(l,h,n)=(7,11,8),(12,16,13),(17,23,19)$ use Cauchy-Schwarz to obtain
$$
\sum_{k=l}^h|a_kT_k|\le
\left(0.344(2.719)^n\sum_{k=l}^h T_k^2/n^k\right)^{1/2}.
$$
For $k\ge24$ take $n=k$ in the circle bound. This improves the earlier estimate on $|a_kP_k|$ by a factor $\sqrt{0.344}$, since the coefficient estimate for $A$ acquires that factor. The sum from 24 onward after division by $r^5$ is at most
$$
\frac{\sqrt{0.344}\,3.3\sqrt{24}}{2^{11}(1-\sqrt{25/48})}<0.017 .
$$
Thus it suffices to verify $M(Z,r)+Hr^5-J(r)<0$ on the unit square, where $H$ is $0.017$ plus the three block bounds. Here we used $r^{k-2}\le r^5$ for $k\ge7$.

For reproducibility, the following gives the full finite test implemented in `Half-Checks.py`. Work in units of $10^{-9}$ for directed rounding. For $2\le j\le16$ put $y=(Y+u)/D$, $|u|\le1$, with $Y=1-D,3-D,\ldots,D-1$. Take $D=64$ at $j=2$, $D=16$ at $j=3,4$ and $D=8$ otherwise. Form the polynomials $D^k N_k$ in $u$ by the recurrence above, for $2\le k\le23$. Bound each by its constant coefficient plus or minus the sum of absolute values of all other coefficients. Divide by the positive interval for $D^k L^{k/2}2^{(k-2)/2}$ to enclose $T_k$.

For $j\ge17$ instead let $x=1/L\in[0,1/16]$. Use the same $y$ intervals with $D=8$ and put $x=(X+v)/256$ for $X=1,3,\ldots,15$, $|v|\le1$. Define $Q_k=L^{(k\bmod2)/2}P_k$. Then
$$
Q_0=1,\quad Q_1=y,\qquad
Q_{k+1}=(y-k)x^{k\bmod2}Q_k-kQ_{k-1}.
$$
Apply the same coefficient bound to $D^k256^{\lfloor k/2\rfloor}Q_k$ in $u,v$. Undo the integer scale, multiply by $\sqrt x$ at odd indices and divide by $2^{(k-2)/2}$. In both procedures round the final interval for each $T_k$ outward. In $H$ use the larger absolute endpoint for each $|T_k|$ and round each block square root strictly up to the next unit.

On each interval $[\ell/8,(\ell+1)/8]$, $0\le\ell<8$, the degree-four Bernstein coefficient of $Z^k$ at position $i$ is
$$
8^{-k}\sum_{h=0}^{\min(i,k)}
\binom kh\ell^{k-h}\binom ih/\binom4h .
$$
For each position form the coefficients in powers of $r$ of $M+Hr^5-J$. Combine the rational multiplier of each $T_k$ before choosing the endpoint that maximizes the product. Treat the positive part of $T_6$ separately. Round each product and each signed term of $-J$ upward. For the resulting power coefficients $c_k$, sum
$$
\sum_{k=0}^i c_k\binom ik/\binom6k,\qquad 0\le i\le6,
$$
rounding each summand upward. These are upper bounds on the tensor product Bernstein coefficients because all weights in the last conversion are nonnegative. The Bernstein basis functions are nonnegative and sum to one in each variable.

There are $64+32+96+64=256$ parameter rectangles and $256\cdot8\cdot5\cdot7=71680$ final coefficients. The largest upper bound in units of $10^{-9}$ is $-9559482$. All square-root roundings can be checked by squaring integers. This proves strictness at every competing central index at least two. Together with the index-one criterion and the value attained by the single trial, it proves the assertion.

## A sharp interval through three fifths and an obstruction beyond it

**Theorem.** For every $0<\Delta\le3/5$ one has $C(\Delta)=\exp(\Delta)$. The unique maximizing law in the full class is a Bernoulli variable of parameter $\Delta$. Its maximizing index is one. There is a number $d_0$ with
$$
0.61808<d_0<0.61809
$$
such that $C(\Delta)>\exp(\Delta)$ for every $d_0<\Delta<1$. The number $d_0$ comes from a particular competing family. This particular comparison is preliminary. We determine the exact first transition below.

The upper estimate uses finite rational certificates. The analytic proof of the sharp global square-root bound is independent of them. It suffices to cover $1/2\le\Delta\le3/5$ in view of the preceding result. The index-one argument remains strict when $B=\Delta/\lambda<1$ and the ratio at zero is at most one. By localization it remains to treat the central indices $j\ge2$, with $|j-\lambda|\le1$.

### Index two by interlacing and three power sums

Here $1\le\lambda\le3$. First take a finite sum and use $q_i=p_i/\lambda$, $\sum q_i=1$. In this subsection write
$$
B=\sum q_i^2,\quad M=\sum q_i^3,\quad T=\sum q_i^4,\quad W=\sum q_i^5,
\qquad A=1-B,\quad m=M/B .
$$
Thus $1/6\le B\le3/5$. Cauchy-Schwarz and the maximum entry bound give $B\le m\le\sqrt B$, so $0\le m-B\le1/4$.

Put $F(z)=\prod_i(1-q_i z)$ and $d_k=(-1)^k F^{(k)}(0)$. Write $F''(z)/A=\prod_i(1-r_i z)$. The roots before differentiation are at least $\lambda$, and interlacing twice gives $0\le\lambda r_i\le1$. The ratio at two is $\exp(\lambda)F''(\lambda)$ by the probability generating function. A zero factor gives strictness immediately. Otherwise let $H,S,U$ denote the sums of the first, second and third powers of the $r_i$. Newton's identities give
$$
\begin{aligned}
N=d_3&=1-3B+2M,\\
d_4&=1-6B+3B^2+8M-6T,\\
d_5&=1-10B+15B^2+20M-20BM-30T+24W,\\
H&=N/A,\quad S=H^2-d_4/A,\quad
U=(d_5/A-H^3+3HS)/2.
\end{aligned}
$$
The identities hold with zero derivatives above the degree, including an empty root list.

For $0\le t<1$ one has
$$
-\log(1-t)\ge a t+b t^2+c t^3,\qquad
(a,b,c)=(0.998,0.53,0.21).
$$
Indeed, after retaining the first three terms of the logarithm and dividing by $t>0$, the difference is a quadratic with positive leading coefficient and negative discriminant. The log ratio is therefore bounded by
$$
\log A+\lambda-a\lambda H-b\lambda^2 S-c\lambda^3 U .
$$

A simultaneous substitution in the last two terms is important. We have $T\ge Bm^2$ and
$$
W\ge Bm^3+2m(T-Bm^2)
$$
by summing $q_i^2(q_i-m)^2$ and $q_i^3(q_i-m)^2$, respectively. After using the second bound, the coefficient of $T$ in $b\lambda^2S+c\lambda^3U$ becomes
$$
\frac{\lambda^2}{2A}\big[12b+c\lambda(-30+18H+48m)\big]>0 .
$$
Indeed $H=1-2B(1-m)/A\ge1-2B$ and $m\ge B$. The bracket is at least $12b-12c(\lambda-\Delta)\ge12b-30c>0$. Thus the combination can be bounded below by substituting $T=Bm^2,W=Bm^3$ together. This argument gives a joint bound and does not require a separate estimate for $U$ after substitution.

Let $C,J$ be $d_4,d_5$ after this substitution, $R=N^2-AC$ and $P=\sum_{i=1}^9 B^i/i$. Using $-\log A\ge P$ and $\lambda=\Delta/B$, a lower bound for $A^3B^3$ times the difference between $\Delta$ and the log ratio is
$$
\begin{aligned}
&(P+\Delta)A^3B^3-\Delta A^3B^2+a\Delta B^2 A^2N\\
&\quad+b\Delta^2BA R+
\frac{c\Delta^3}{2}(A^2J-N^3+3NR).
\end{aligned}
$$
This polynomial is positive on the entire box
$$
(B,m-B,\Delta)\in[1/6,3/5]\times[0,1/4]\times[1/2,3/5].
$$

Here is a reproducible integer and rational test. Affinely map this box from the unit cube. The three degree bounds are $15,3,3$ by expansion. To obtain Bernstein coefficients, evaluate at all tensor nodes $i/n$ for these respective degrees and invert in each direction the matrix with entries $\binom nk(i/n)^k(1-i/n)^{n-k}$. This is exact interpolation since the degrees were bounded first. If some coefficient is nonpositive, bisect all three intervals and repeat on each of the eight children using successive midpoint averages of the Bernstein coefficients. The test terminates with 29 accepted boxes at maximum depth three. The minimum coefficient times $10^{12}$ rounded down is $3087241$.

For a countable sum with a Poisson component, approximate at fixed mean as before. The bound before the box test is a continuous function of the moments on the limiting range. The moment identities and inequalities pass to the limit, since the approximating probabilities converge in each power sum of order at least two, with the mass put into infinitesimal trials contributing zero in the limit. If the limiting mass at two is positive the logarithm also converges. The positive bracket above has strict slack at the boundary, and the polynomial is evaluated at the limiting parameters. This argument does not require the approximations themselves to stay inside the closed deficit interval.

### Higher central indices

For $j\ge3$ repeat the Charlier calculation with $D_*=3/5$, $r=\sqrt{\Delta/D_*}$ and $T_k=P_k D_*^{(k-2)/2}$. The low-degree expression $M(Z,r)$ from the proof through one half has the same form with these new $T_k$. In the comparison polynomial use
$$
J_*(r)=1+0.30r^2+0.06r^4+0.009r^6.
$$
This is bounded by $(\exp(\Delta)-1)/\Delta$.

For integers $n\ge9$ the mean-square estimate improves to
$$
\sum_k |a_k|^2 n^k\le0.315\exp(n).
$$
In the circle proof use $18z^2/(1+4z)$ for $z\ge0$ and $18z^2$ otherwise. For positive $z$ the same increasing function of $n$ now starts at $n=9$. Use 64 equal subintervals for both normalized angle and shift, keeping the same cosine bounds, eighth-order exponential denominator and upward rounding unit. The largest row sum in units of $10^{-9}$ is $19966328139$, below $64\cdot315000000$.

Use the triples
$$
(7,14,9),\quad(15,23,16),\quad(24,29,26),\quad(30,35,32)
$$
in the block estimate, with $0.315$ in place of $0.344$. For degrees at least 36 the residual after removal of $r^5$ is at most
$$
\frac{3.3\sqrt{0.315}\sqrt{36}(3/5)^{17}}{1-\sqrt{(37/36)(3/5)}}<0.009 .
$$
Use the sum of this last upper bound $0.009$ and the four rounded block bounds for $H_*$. It suffices to bound the Bernstein coefficients of $M+H_*r^5-J_*$ strictly below zero.

Use the two parameterizations from the proof through one half and the same outward rounding units. Carry the polynomial recurrences through degree 35. For the $y$ partition start with $D=64$ at indices three and four and $D=8$ otherwise. Use the same eight reciprocal-mean intervals for indices at least 17. The square of the scale from $P_k$ to $T_k$ is now $(3/5)^{k-2}$. Retain the eight intervals of $Z$ and degree pair $(4,6)$. If the test fails on a parameter box, bisect the $y$ interval and, when present, the reciprocal-mean interval. Recompute the enclosures on every child. No independent splitting of $Z$ or $r$ is needed. This gives 382 accepted boxes and $106960$ final Bernstein coefficients. The largest upper bound is $-398835$ in units of $10^{-9}$. The full calculation is in Extension-Checks.py. Hence every competing central index is strictly worse than the single trial. The index-one equality criterion proves the uniqueness assertion.

### A concrete obstruction

Fix $p=3/4$. For $\Delta\le p$ take a binomial of size two and parameter $p$ plus an independent Poisson variable of mean $a=2p(p-\Delta)/\Delta$. The mean is $2p^2/\Delta$, so the deficit is exactly $\Delta$. Dividing its ratio at two by $\exp(\Delta)$ gives
$$
f(\Delta)=\frac{\exp(2p-\Delta)}{2p^2}
\left(p\Delta+\frac{(p-\Delta)^2}{8}\right).
$$
This follows by adding the three possible allocations of two successes. On $[3/5,p]$ the derivative of the bracket is at least $p-(p-3/5)/4$, whereas the bracket itself is at most $p^2$. Thus $f$ increases strictly. The first twelve terms of the exponential series and twice the first omitted term as an upper remainder give $f(0.61808)<1<f(0.61809)$. Let $d_0$ be its unique crossing there. For $\Delta>p$ the binomial of size two with parameter $\Delta$ gives the larger ratio $\exp(2\Delta)/2>\exp(\Delta)$. These examples prove the strict lower comparison in the theorem.

For $d_0<\Delta<p$ the strict improvement is available even among finite sums at the exact same deficit. Replace the Poisson term by $N$ trials of probability $a_N/N$, with $2p^2+a_N^2/N=\Delta(2p+a_N)$. The smaller root tends to $a$, is nonnegative and gives feasible probabilities for large $N$. The strict inequality persists by convergence. At $\Delta=p$ the Poisson term is already zero.

## The exact transition with at most two trials and a Poisson term

Restrict the class to at most two independent Bernoulli trials of arbitrary parameters and an independent Poisson variable of arbitrary nonnegative mean. Write $C_2(d)$ for the maximum density ratio in this class at deficit $d=\Delta$. The subscript counts trials, not the index at which the ratio is evaluated.

**Theorem.** There is a unique transition $d_*$ with
$$
0.61807655884<d_*<0.61807655885 .
$$
For $0<d<d_*$ the unique maximizing law is the single Bernoulli trial of parameter $d$. For $d_*<d<1$ the unique maximizing law is
$$
\operatorname{Bin}(2,p)+\operatorname{Pois}(2p(p-d)/d)
$$
with independent summands. At $d_*$ both laws and only these laws attain the maximum. To determine $p$ and the value for $3/5\le d<1$, put
$$
H=x(1+d-x),\qquad G=2H^2-d^2,\qquad
\Phi(x,d)=\frac{\exp(2x-d)G}{2x^2}.
$$
There is a unique $p=p(d)$ in $(d,1)$ with $\partial_x\log\Phi=0$, and
$$
C_2(d)=\exp(d)\max\{1,\Phi(p(d),d)\}.
$$
In particular the general optimum is strictly larger than $\exp(d)$ everywhere above $d_*$, even for finite sums by the exact-deficit approximation used above. The unrestricted comparison below tests whether extra trials can cause an earlier transition. The test below uses rational polynomial certificates.

### Reduction to two equal parameters

The full-class proof covers $0<d\le3/5$. For the rest write the probabilities as $x\pm\sqrt w$, allowing zeros, and put $Z=x^2+w$. The mean must be $\lambda=2Z/d$, so
$$
0\le w\le\min(x,1-x)^2,\qquad xd\le Z\le x,\qquad x\ge d/2 .
$$
Here $Z\le x$ follows by squaring the two trial probabilities separately and $Z\le2x^2$ gives the last inequality. The Poisson mean is $2Z/d-2x$. The central indices cannot exceed four since $\lambda\le10/3$. Index zero gives at most one, and index one has the strict bound already proved except at the single-trial law. Indeed the derivative roots obey $\lambda r_i\le1$ by interlacing, even when the mean exceeds one.

Put
$$
A=x^2-w,\quad B=x-x^2+w,\quad C=(1-x)^2-w,\quad Y=Z-xd .
$$
The probabilities of two, one and zero successes in the Bernoulli part are $A,2B,C$. For $j\ge2$ the density ratio at $j$ divided by $\exp(d)$ is
$$
\begin{aligned}
F_j&=\exp(2x-d)J_j/Z^j,\\
J_j&=CY^j+jBdY^{j-1}+\tfrac14 j(j-1)Ad^2Y^{j-2}.
\end{aligned}
$$
This follows by conditioning on the number of successes in the two trials. We use $Y^0=1$ even at zero.

Here are four polynomial positivity tests. Each row is evaluated on the full unit cube in $u,v,t$, using $w=Z-x^2$ throughout.

1. Set $x=3/10+u/5$, $d=3/5+(2x-3/5)v$ and $Z=xd+(2x^2-xd)t$. Then $2Z^2/3-J_2>0$.
2. Set $x=(1+u)/2$, $d=3/5+2v/5$ and $Z=x^2+(1-x)^2t$. Then
$$
R=2x^2Z^2-(8dx^3+d^2(1-2x^2))Z+4d^2x^3(1+x)>0 .
$$
3. For $j=3$ set $x=3/5+2u/5$, $d=3/5+(x-3/5)v$ and $Z=x^2+(1-x)^2t$. Then
$$
(1+2(1-x)+2(1-x)^2)Z^j-(507/125)J_j>0 .
$$
4. Use the same test for $j=4$.

Here are all the data for checking the signs. The respective tensor degree bounds are
$$
(6,3,3),\quad(6,2,2),\quad(8,3,4),\quad(10,4,5).
$$
Indeed $Z,Y,A,B,C$ have componentwise degrees at most $(2,1,1)$ after the first and last substitutions, and $d$ has degrees at most $(1,1,0)$. In test two $Z$ is independent of $v$ and $d$ depends only on $v$. Interpolate in the Bernstein basis on the unit cube as in the preceding index-two calculation. Without any subdivisions the minimum coefficients in order are
$$
27/1250,\quad 1/200,\quad 83/3125,\quad 347733/9765625 .
$$
All are positive. The script Two-Trial-Checks.py computes the coefficients and the crossing bracket by rational arithmetic.

Test one covers $x\le1/2$ since $d\le2x$ and $Z\le2x^2$. As $\exp(2/5)<3/2$ this gives $F_2<1$. At $x\ge1/2$ direct expansion yields
$$
\Phi(x,d)-F_2=\frac{\exp(2x-d)wR}{2x^2 Z^2}.
$$
Thus test two compares all unequal trials strictly to the equal-parameter expression. When $x<d$, that expression is used algebraically even though two equal trials would not be feasible. On $[1/2,d]$ one has $G>0$ since $H$ increases there and $2H(1/2)^2-d^2>0$, interpreting $H$ as a function of $x$. Also
$$
\partial_x\log\Phi=2-2/x+4H(1+d-2x)/G
>2-2/(1+d-x)\ge0 .
$$
Thus no infeasible point beats the feasible endpoint $x=d$.

For central $j=3,4$ one has $\lambda\ge2$, hence $x\ge Z\ge d$. Both tests apply. Use $\exp(7/5)<507/125$ and the quadratic lower Taylor bound on $\exp(2(1-x))$ to conclude $F_j<1$. Both numerical exponential comparisons follow by summing through degree 19 and bounding the tail by twice its first term. This leaves only index two with equal parameters and index one at a single trial.

### The unique crossing

On $d\le x\le1$, $d\le H\le x$ and $G>0$. In the second derivative of $\log\Phi$, the coefficient of $(1+d-2x)^2$ is $(4G-16H^2)/G^2<0$. The remaining part is $2/x^2-8H/G<0$ by $G<2H^2$ and $H\le x<2x^2$. Thus the logarithm is strictly concave. Its derivative at $d$ is $2/d-2>0$ and at one it is negative. The maximizing parameter is unique and analytic on the interior by the implicit function theorem.

At this parameter the derivative of the optimized logarithm in $d$ has the sign of
$$
4xH-2d-G=2x^2(1-(x-d)^2)-d(2-d).
$$
The right side is strictly increasing in $x$ on $[d,1]$, since $1-(x-d)^2-x(x-d)>0$. For $d\ge2/3$ its value at $x=d$ is nonnegative. For $3/5\le d\le2/3$ the maximizing $x$ exceeds $7/10$. In fact at $7/10$ one has $3/5\le H<0.677$, $1+d-2x\ge1/5$, and
$$
4xH(1+d-2x)\ge0.336>0.6(2(0.677)^2-0.36)\ge2(1-x)G .
$$
This gives positive $x$ derivative there. The displayed sign expression at $7/10$ is at least $2(0.7)^2(0.99)-8/9>0$. The optimized value therefore increases strictly throughout.

For a reproducible crossing test put $a=0.61807655884$, $b=a+10^{-11}$ and $x_0=0.749192105$. At $d=a$ the logarithmic derivative in $x$ is positive at $0.749192$, negative at $0.749193$ and of absolute value below $10^{-7}$ at $x_0$. These are rational tests. The tangent upper bound for the concave logarithm gives
$$
\Phi(p(a),a)\le\Phi(x_0,a)\exp(10^{-13})<1,
\qquad
\Phi(p(b),b)\ge\Phi(x_0,b)>1 .
$$
The same degree-19 exponential bounds verify both strict inequalities. Continuity and strict monotonicity now give the unique transition. The strict exclusions in the reduction give the asserted list of laws.

## The first transition for unrestricted sums

The first transition just determined for the two-trial class is also the first transition in the full problem. We prove the identity
$$
C(d)=C_2(d)\qquad (0<d\le31/50)
$$
including all maximizing laws, with $d=\Delta$. In particular the first loss of single-trial optimality is now located exactly by an analytic equation. The comparison at higher indices uses a finite rational certificate.

**Theorem.** Use the number $d_*$ and function $p(d)$ from the preceding theorem. In the full class allowing summable Bernoulli parameters and one independent Poisson component, the following list is exhaustive.


For $0<d<d_*$ the maximum is $\exp(d)$ with unique law $\operatorname{Bern}(d)$.

For $d=d_*$ the maximum is $\exp(d)$ with exactly two maximizing laws, the single trial and the two-trial law below.

For $d_*<d\le31/50$ the maximum is $\exp(d)\Phi(p(d),d)$ with unique law
$$
\operatorname{Bin}(2,p(d))+\operatorname{Pois}(2p(d)(p(d)-d)/d)
$$
with independent summands.

For finite sums of Bernoulli trials alone the same supremum holds. Only the single-trial law attains it up to and including the tie. Above the tie in the stated interval it is not attained. Throughout, zero parameters and permutations do not change a law.

### A transfer at index two

Here is the key reduction. Fix $1\le\lambda\le3$, $1/2<d<2/3$ and assume the moment constraints are feasible. Every maximizer of the mass at two at these fixed moments has at most two positive Bernoulli probabilities, allowing an independent Poisson term.

First the maximum exists. In a maximizing sequence arrange the probabilities in decreasing order and take a coordinatewise convergent subsequence, padding by zeros. The tail sum of squares after $N$ is uniformly bounded by $\lambda^2/(N+1)$. Thus the limit has square sum $\lambda d$ and sum at most $\lambda$. Assign the missing mean to the Poisson term. The generating functions converge on $|z|\le1$ by writing them as
$$
\exp(\lambda(z-1))\prod_i (1+p_i(z-1))\exp(-p_i(z-1)).
$$
Each factor differs from one by $O(p_i^2)$ uniformly on this disk. This proves convergence of the mass at two, for example by Cauchy's coefficient formula.

Suppose now a maximizer has at least three positive probabilities, in decreasing order $p_1,p_2,p_3,\ldots$. Then $p_1\ge d>1/2$ by the square sum and $p_2<1$ since $\lambda d<2$. Write $a$ for the Poisson mean. For small $t\ge0$ replace $p_2,p_3$ by
$$
b=\sqrt{p_2^2+t},\qquad c=\sqrt{p_3^2-t},
\qquad a(t)=a+p_2+p_3-b-c .
$$
Here $a(t)$ is the new Poisson mean. The sum $b+c$ is nonincreasing, so the perturbation is feasible even if $a=0$. Both prescribed moments are unchanged.

Let $R_t$ denote the sum after excluding just these two trials, retaining the adjusted Poisson component. Differentiating the generating function of the full sum with respect to $t$ gives
$$
\frac{b-c}{2}(z-1)^3\,\mathbb E z^{R_t}.
$$
Indeed differentiating one compensated factor with respect to the square of its probability gives $-(z-1)^2\exp(-p(z-1))/2$. Subtract the contribution of the other factor and multiply out. Thus the sign of the change at index two for small positive $t$ is the sign of
$$
3\Pr(R_t=1)-3\Pr(R_t=0)-\Pr(R_t=2).
$$
It suffices that this expression is strictly positive at zero, since $b>c$ for every small positive $t$ even if the original pair is tied.

Write $R_0=\operatorname{Bern}(p_1)+T$ with independent terms, and put
$$
v=a+\sum_{i\ge4}\frac{p_i}{1-p_i}
\le\frac{\lambda-p_1-p_2-p_3}{1-p_3}\le3 .
$$
The final inequality uses the order of the probabilities. Write $q=\Pr(T=0)>0$. The masses of $T$ at one and two are $vq$ and at most $v^2q/2$, by expanding the generating function after removing its constant factor. If $p_1<1$, divide the proposed positive expression by $(1-p_1)q$. Its lower bound is
$$
\frac{p_1}{1-p_1}(3-v)+3v-3-v^2/2 .
$$
For $0<v\le3$ this is at least $2v-v^2/2>0$, and for $v=0$ strictness uses $p_1>1/2$. If $p_1=1$ the expression is $q(3-v)>0$, since $p_1>p_3$ makes the bound for $v$ strict. This contradicts maximality and proves the reduction.

### Exclusion of higher central indices through 31/50

It remains to cover $3/5\le d\le D=31/50$ at $j\ge3$, $|j-\lambda|\le1$. The Charlier variables now use $r=\sqrt{d/D}$ and $T_k=P_k D^{(k-2)/2}$. In the degree-six comparison use
$$
J_D(r)=1+Dr^2/2+D^2r^4/6+D^3r^6/24 .
$$
Keep the earlier $M(Z,r)$ with these rescaled coefficients. There is one local improvement. For $j=3$ on any box entirely in $y=j-\lambda\ge3/4$, add $0.06(Z-1/2)$ to $M$. Indeed for the probabilities normalized by $\sqrt{\lambda d}$,
$$
\mathbb E Z=\sum_i b_i^3\ge1/\sum_i b_i\ge\sqrt{d/\lambda}>1/2
$$
by Cauchy-Schwarz, $\sum b_i^2=1$ and $\lambda\le9/4$. This modification increases the expected upper bound. It is used only where the actual deficit is at least $3/5$, even though the resulting polynomial sign is checked on the entire unit square.

**A sharper circle estimate.** For every integer $n\ge9$,
$$
\sum_k |a_k|^2n^k\le0.283\exp(n).
$$
In the previous Jensen argument retain $h=\sqrt n\,b_i/2$ in the denominator. With $z=\cos t+h$ the contribution to the lower bound on the negative logarithm after division by $b_i^2$ is at least
$$
18z^2/(1+8hz/3)\quad(z\ge0),\qquad 18z^2\quad(z<0).
$$
For $h\ge1$ the first quantity is bounded below by the smaller of its value at one and $27/4$. Indeed with $\cos t$ fixed the derivative has sign given, for $z>0$, by $2-(8/3)z\cos t$. Thus there is no interior minimum below both endpoints and the limit at infinity is $27/4$. One may consequently truncate the shift at one if the exponent is also capped at $27/4$.

Use 128 equal intervals for both $t/\pi$ and the truncated shift. Enclose the endpoint cosines by the same Taylor bounds as before with denominator 128. Round the resulting lower and upper endpoints outward to multiples of $10^{-7}$. On a rectangle use the smallest absolute value of $z$ of the required sign, zero if the interval crosses zero. For the positive side use also the upper shift endpoint in the denominator. Cap at $27/4$ and round down to a multiple of $10^{-7}$. Use the reciprocal exponential polynomial through degree eight and round up in units of $10^{-9}$. The maximum row sum in those units is 35938379074, below $128\cdot283000000$. This proves the improved circle estimate.

**The remaining coefficients.** Use the four block triples
$$
(7,14,9),\qquad(15,24,16),\qquad(25,35,26),\qquad(36,48,40)
$$
with factor $0.283$. The remaining tail after extracting $r^5$ is bounded by
$$
\frac{3.3\sqrt{0.283}\sqrt{49}D^{47/2}}{1-\sqrt{50D/49}}<0.001 .
$$
Let $H$ be the sum of this last upper bound $0.001$ and the four rounded block bounds. Test $M+Hr^5-J_D$ including the local linear modification where applicable. Use the three-fifths algorithm through degree 48 with scale squared $(31/50)^{k-2}$. Retain the eight subintervals in $Z$, the Bernstein degrees four and six, and the same starting parameter grids and bisections. Round every contribution up in units of $10^{-9}$, combining the two terms of the local linear modification at each Bernstein position before rounding.

There are 792 terminal parameter boxes and $792\cdot8\cdot5\cdot7=221760$ final Bernstein coefficients. The largest upper bound in units of $10^{-9}$ is $-19692$. The program Central-Checks.py also recovers all $792\cdot47=37224$ intervals for $T_k$ independently from falling factorials. For a fixed index use the coefficients
$$
N_m=\sum_{h=0}^{\min(j,m)}\binom mh(j)_h(-\lambda)^{m-h},
$$
where $(j)_h$ is the descending factorial. For the reciprocal parameter $x=1/\lambda$ expand
$$
\sum_{h=0}^m\binom mh(-1)^{m-h}\prod_{i=0}^{h-1}(1+(y-i)x)
$$
and divide by $x^{\lceil m/2\rceil}$ to get $Q_m$ of the reciprocal-mean calculation. The cancellation is a polynomial identity, checked before division. Both formulas follow by expanding $\exp(-\lambda z)(1+z)^j$ in powers of $z$ and using $j=\lambda+y$. This second calculation checks the interval recurrences independently of the Bernstein sign test.

### Conclusion and finite attainment

For $3/5\le d\le31/50$ the maximum of any given law occurs at a central index. At zero or one the single-trial estimate applies. At two the mean lies between one and three. The transfer reduces the maximum at that mean to at most two trials with a Poisson component. At every higher central index the ratio is strictly below $\exp(d)$. Together with the earlier theorem through three fifths, this proves the asserted identity and equality classification, since an extremizer at index two must also maximize the mass there at its own fixed moments.

In the two-trial law one has $p(d)>d$, so the independent Poisson component has positive mean and the support is infinite. For fixed $p=p(d)$ and $a=2p(p-d)/d$ use $N$ trials of probability $a_N/N$ instead of the Poisson component, taking the smaller root of $a_N^2/N-da_N+da=0$. It tends to $a$ and preserves the deficit exactly. The ratio at index two converges, proving the finite-sum assertions. The following refinement extends the upper endpoint of this classification.

## Classification through two thirds and a bound at index two for all larger deficits

**Theorem.** The formula $C(d)=C_2(d)$ and the list of maximizing laws, including the exact tie and the finite-sum attainment statements, hold for $0<d\le2/3$. Moreover, for every $3/5\le d<1$ a central index two cannot beat $C_2(d)$. These statements keep the global analytic constant separate from the finite verification at a prescribed deficit.

### The endpoint in the transfer

At $1\le\lambda\le3$ and $3/5\le d<1$ maximize the mass at two with both moments fixed. Compactness and continuity are exactly as in the transfer proof. If a maximizing law has at least three positive trials and $p_2<1$, that argument applies without any restriction on $\lambda d$. The only use of $\lambda d<2$ was to ensure $p_2<1$. For clarity, the compensated product of a pair with probabilities $b,c$ is
$$
(1+bu)(1+cu)\exp(-(b+c)u),\qquad u=z-1 .
$$
Differentiating along $b^2=p_2^2+t$, $c^2=p_3^2-t$ gives $(b-c)u^3\exp(-(b+c)u)/2$. This also verifies the direction of the variation for an initially equal pair.

When $p_1=p_2=1$, the probability of no successes in the remaining summands is at most $\exp(2-\lambda)$, including any Poisson component. Since $\lambda d\ge2$, the ratio at two is bounded by
$$
2\exp(2)/\lambda^2\le\exp(2)d^2/2
=\exp(d)\Phi(1,d)<\exp(d)\Phi(p(d),d).
$$
The strict inequality follows from the interior optimum of the two-trial comparison. Thus neither additional trials nor a boundary with two certain successes gives an additional maximizing law at index two. This comparison also covers $d=2/3$.

### A quadratic budget for all higher coefficients

Take $d_1=31/50\le d\le D=2/3$, $r=\sqrt{d/D}$ and $T_k=P_kD^{(k-2)/2}$ in the previous Charlier expansion. The ratio at index two for the feasible trial parameter $p=3/4$ gives the following lower bound for $(C_2(d)-1)/d$:
$$
J(d)=\frac{E((d+1/4)^2-8d^2/9)-1}{d},
\qquad E=\sum_{i=0}^{17}(3/2)^i/i! .
$$
Indeed the Poisson mean is $2p(p-d)/d\ge0$. The multiplier of the exponential is positive. The only nonlinear term of $J$ as a function of $d$ is $(E/16-1)/d$ with negative numerator. The chord $J_0$ from $d_1$ to $D$ is therefore a lower bound. We prove that every higher central index has normalized excess strictly below $J_0(d)$.

Use three squared radii $n=9,17,30$. Put $B_n=0.283(2.719)^n$ and
$$
W_k=\sum_n \pi_n n^k/B_n.
$$
The probability weights in that order, in thousandths, are $(990,9,1)$ for $j=3$, $(900,90,10)$ for $j=4$, and $(800,180,20)$ for $j\ge5$. The circle estimate gives $\sum_{k\ge0} W_k a_k^2\le1$ by addition. Before applying Cauchy-Schwarz we debit the known lower degrees at the first radius.

Use the random variable $Z$ with masses $b_i^2$ as before. Define
$$
\begin{aligned}
U(z)&=z/3,\qquad V(z)=z^3/5-z/6,\\
L(z)&=-z^4/6+z^2/8-1/48+(1.2z-0.36)/18 .
\end{aligned}
$$
Then $a_3=\mathbb E U$, $a_5=\mathbb E V$, $a_6\ge\mathbb E L$. The last inequality replaces $(\mathbb E Z)^2$ by its tangent at $0.6$. For constants $b,c$ with $c\ge0$ let
$$
\begin{aligned}
R(z)={}&85/4+9^3(0.4U(z)-0.04)\\
&+9^5(2bV(z)-b^2)+9^6(2cL(z)-c^2).
\end{aligned}
$$
Then $\sum_{k=0}^6 9^k a_k^2\ge\mathbb E R(Z)$. The constant is $1+9^2/4$ from degrees zero and two. The other terms use supporting lines to the square, and degree four may be discarded.

Put $H^2=\sum_{k=7}^{48}T_k^2/W_k$. By Cauchy-Schwarz and $\sqrt{1-s}\le1-s/2$ for all $s\le1$, the terms from seven through 48 are bounded above by
$$
r^5 H\mathbb E\left[1-\frac{\pi_9 R(Z)}{2B_9}\right].
$$
Indeed $s=\pi_9\mathbb E R(Z)/B_9\le1$ and the omitted powers of $r$ are at most one in modulus. This works even when the lower bound on the used sum is negative. The remaining absolute tail is less than $0.0053 r^5$, by the previous geometric estimate at $D=2/3$ with $\sqrt{50D/49}<0.825$.

### Checking the two scalar variables

For $y=j-\lambda\in[-1,1]$ use the same parameter boxes as for the preceding higher-index certificate. On each take a lower bound $m$ for $\sqrt{d_1/\lambda}$, hence also for $\mathbb E Z$. We certify strict negativity of
$$
\begin{aligned}
&M(z,r)+t(z-m)-J_0(Dr^2)\\
&\quad{}+r^5\left(0.0053+H\left[1-\pi_9R(z)/(2B_9)\right]\right)
\end{aligned}
$$
on $0\le z\le1$, $241/250\le r\le1$. Here $M$ is the degree-six Charlier comparison polynomial with the new $T_k$. The range includes $\sqrt{d_1/D}$. For each parameter box a single choice of $b,c,t$ must work over both variables. The pairs $1000(b,c)$ are $(0,0),(-55,20),(-40,10),(-50,15)$ and $100t$ ranges over $0,10,25,45,75,100,150$. Taking the expectation proves the desired strict comparison since $t\ge0$.

The full rational calculation is in Energy-Checks.py. Use scale $10^9$ as before. For fixed $j$ round $m$ down at the largest mean on the box. Use $m=t=0$ on the reciprocal-mean chart covering $j\ge17$. Round each reciprocal $1/W_k$ up using one plus the integer part in units of $10^{-90}$ and use the same upper square-root rule for $H$ in units of $10^{-9}$. Split $z$ into twelve equal intervals. Use Bernstein degrees four in $z$ and five in $r$. First enclose each product of a signed $T_k$ and the nonnegative Bernstein multiplier of $r^{k-2}$. Then use the upper endpoint for positive multipliers in $z$ and the lower endpoint for negative ones. Round contributions upward before summation. The script checks positivity of every Bernstein multiplier of $H r^5$ before using the upper bound. Bisect the parameter box only if no tested triple works.

The calculation terminates with 723 parameter boxes. The largest upper bound in units of $10^{-9}$ is $-9009$. All coefficient intervals are checked a second way from falling factorials. This excludes $j\ge3$. The bounds at zero and one and the index-two argument finish the proof. In particular, throughout $d_*<d\le2/3$ the optimizer has a strictly positive Poisson component. The same exact-deficit finite approximants apply. A refinement of the circle estimate below continues this comparison beyond two thirds.

## A local circle estimate and classification through seven tenths

**Theorem.** At each fixed variance deficit $0<d\le7/10$ the optimum is $C_2(d)$. The unique maximizing law below the first tie $d_*$ is the single Bernoulli trial. At the tie there are exactly the two laws described above. For $d_*<d\le7/10$ the unique law is the two equal trials at $p(d)$ with the independent Poisson component of mean $2p(d)(p(d)-d)/d$. The Poisson component is then positive, and finite Bernoulli sums approach the value without attaining it. The proof of this fixed-deficit statement uses finite rational inequalities. The proof of the global constant does not use them.

Only $2/3\le d\le D=7/10$ requires further work. Retain the index-two argument for all larger deficits. For this interval the feasible two-trial parameter $p=4/5$ gives the lower comparison
$$
J(d)=\frac{E((d+1/5)^2-25d^2/32)-1}{d},
\qquad E=\sum_{i=0}^{17}(8/5)^i/i!.
$$
The multiplier of the exponential is positive and $E<5$. Thus the nonlinear term $(E/25-1)/d$ makes $J$ concave. Let $J_0$ be its chord between the two endpoints. It suffices to exclude normalized excess at least $J_0(d)$ at every higher central index.

### An estimate retaining the normalized probability

Use the same $Z$ with masses $b_i^2$ at $b_i=p_i/\sqrt{\lambda d}$. At squared radius $n=9,17,30$, write $h=\sqrt n\,z/2$, $w=\cos t+h$ and define
$$
B(n,z,t)=
\begin{cases}
2n w^2/(1+8hw/3),&w\ge0,\\
2n w^2(1-8hw/3),&w<0 .
\end{cases}
$$
Let $C_n(z)$ bound from above the mean of $\exp(-B(n,z,t))$ for $t$ uniform on $[0,\pi]$. Then
$$
\sum_{k\ge0} n^k a_k^2\le \exp(n)\mathbb E C_n(Z).
$$
Indeed put $x=4hw$. In the logarithm of the circle product the cost $x-\log(1+x)$ is at least $x^2/(2(1+2x/3))$ for $x\ge0$ by differentiation. For $-1<x<0$ it is at least $x^2/2-x^3/3$ by the power series. Divide by $z^2$ for $z>0$, and use a zero product at $x=-1$. Jensen's inequality applied to the exponential with weights $b_i^2$ and integration prove the estimate. Zero probabilities have no weight. The countable case follows by the convergent product, or by Jensen for the nonnegative costs with truncation.

For clarity the following rational choices specify $C_n$. Partition $[0,1]$ into 24 equal intervals, subdivide each into 24 parts and partition $t/\pi$ into 384 parts. On each small rectangle use outward bounds $h_-,h_+$ and enclose the cosine using the endpoint Taylor sums with eleven terms at the lower angle and ten at the upper. Use the preceding bounds $3.14159<\pi<3.14160$, with exact value $-1$ at the final endpoint. The enlarged interior angles remain below $\pi$. All square roots and cosine endpoints are rounded outwards in units of $10^{-9}$. On the positive side use the least possible nonnegative $w$ and $h_+$ in the denominator. On the negative side use the least possible magnitude and $h_-$ in the factor. Both functions of the magnitude increase. If the interval crosses zero use zero. Round the exponent bound down. Sum the exponential series for its positive value through power ten, starting with one and rounding each successive term down in the same units. Round the reciprocal up. Average over angles and take the maximum over the 24 subdivisions to obtain one bound on each original interval. At a common endpoint either bound is valid.

### Using the first six degrees at three radii

Set $r=\sqrt{d/D}$ and $T_k=P_k D^{(k-2)/2}$. Keep $B_n=0.283(2.719)^n$ and $W_k=\sum_n\pi_n n^k/B_n$, taking the three weights in thousandths to be $(990,9,1)$ for $j=3$, $(880,119,1)$ for $j=4$ and $(800,190,10)$ otherwise. Define
$$
\begin{aligned}
A_3(z)&=z/3,\qquad A_4(z)=1/8-z^2/4,\\
A_5(z)&=z^3/5-z/6,\\
A_6(z)&=-z^4/6+z^2/8-1/48+(1.2z-0.36)/18 .
\end{aligned}
$$
For $h_3=0.2,h_4=0.03,h_5=b,h_6=c$ with $c\ge0$, put
$$
\begin{aligned}
R_n(z)&=1+n^2/4+\sum_{k=3}^6 n^k(2h_k A_k(z)-h_k^2),\\
L(z)&=\sum_n \pi_n\big(C_n(z)/0.283-R_n(z)/B_n\big).
\end{aligned}
$$
The first three expectations of the $A_k$ give the corresponding coefficients exactly. The fourth underestimates $a_6$ by the tangent inequality at $0.6$ for the square of the mean. Hence the supporting lines to the four coefficient squares give
$$
0\le\sum_{k=7}^{60} W_k a_k^2\le\mathbb E L(Z).
$$
Here we used $\exp(n)<(2.719)^n$ in the positive term only. With $H^2=\sum_{k=7}^{60}T_k^2/W_k$ and $\tau=17/20$, Cauchy-Schwarz bounds the contribution from these degrees by
$$
r^5 H\sqrt{\mathbb E L(Z)}
\le r^5 H\mathbb E\big[(\tau+L(Z)/\tau)/2\big].
$$
No pointwise sign condition on $L$ is used. For the tail from degree 61 use the uniform circle bound at squared radius equal to the degree. After extracting $r^5$ the earlier geometric estimate gives
$$
\frac{3.3\sqrt{0.283}\sqrt{61}D^{59/2}}{1-\sqrt{61D/60}}<0.0024 .
$$
The ratio in the denominator is less than $0.845$.

### Finite comparison on the central charts

Use $M(z,r)$ of the half-deficit proof with the new $T_k$, including the positive part of $T_6$ in its last term and no added linear modification. On every parameter box verify
$$
\begin{aligned}
&M(z,r)+t(z-m)-J_0(Dr^2)\\
&\qquad{}+r^5\left(0.0024+H(\tau+L(z)/\tau)/2\right)<0 .
\end{aligned}
$$
Here $m$ is the downward rounding of $\sqrt{2/(3\lambda_{\max})}$, a lower bound on $\mathbb E Z$ by Cauchy-Schwarz on the trial probabilities. The Poisson component only reduces their sum relative to $\lambda$. Thus the linear modification has nonnegative expectation. Use $39/40\le r\le1$ since $(39/40)^2D\le2/3$. Test every one of the 24 intervals in $z$ whose left endpoint is at most $\sqrt{3/(2\lambda_{\min})}$, using $p_i\le1$. For the reciprocal chart take $m=t=0$ and $\lambda_{\min}=16$.

The exact verifier Profile-Checks.py uses the preceding parameter grids, centered coefficient enclosures and bisection, now through degree 60. For each box choose one pair $1000(b,c)$ from
$$
(0,0),\ (-40,10),\ (-50,15),\ (-55,20),\ (-60,23),\ (-60,26)
$$
and one $100t$ from $0,10,25,45,75,100,150$. A single choice has to work over all required $z,r$ intervals for that box. As above use scale $10^9$, upper reciprocal weights at scale $10^{90}$, outward bounds for signed products and Bernstein degrees four in $z$ and five in $r$. Before multiplying by the upper bound on $Hr^5$, replace each negative Bernstein coefficient of $(\tau+L/\tau)/2$ by zero. This increases the polynomial since the basis is nonnegative. It avoids any inference from the sign of the tangent at individual points.

The verification ends with 804 parameter boxes. The largest certified upper bound is $-37678/10^9$. The independent falling-factorial calculation agrees on all 47436 coefficient intervals. Thus every higher index is strictly excluded. The index-two reduction, the separate bounds at zero and one, and the exact-deficit approximation finish the classification. The next comparison uses a narrower interval of deficits and a different normalization.

## The optimizer through a deficit of 71 percent

**Theorem.** The preceding classification extends to $0<d\le71/100$. In particular for $7/10<d\le71/100$ the unique maximizing law has two equal Bernoulli trials with the parameter $p(d)$ of the index-two calculation, together with an independent Poisson variable of mean $2p(d)(p(d)-d)/d$. The Poisson parameter is strictly positive. Finite sums alone approach this value at the prescribed deficit without attaining it.

**Proof.** The index-two comparison holds for all $3/5\le d<1$. To verify the higher-index exclusion on $[7/10,71/100]$ keep the same parameter $4/5$ in the lower comparison and take its chord on these new endpoints. It remains feasible since it exceeds $d$, and the argument for concavity is unchanged. The following details specify the finite rational certificate Circle-Checks.py.

Set $D=71/100$, $r=\sqrt{d/D}$, so $99/100\le r\le1$. For both the central polynomial and the reciprocal chart rescale each degree by $D^{(k-2)/2}$. For trial probabilities $p_i$ put $b_i=p_i/\sqrt{\lambda d}$ and assign probabilities $b_i^2$ to $Z=b_i$. Since $\sum p_i\le\lambda$ and $\sum p_i^2=\lambda d$, Cauchy-Schwarz gives $(\sum p_i^2)^2\le(\sum p_i)(\sum p_i^3)$. It follows that
$$
\mathbb E Z\ge\sqrt{7/(10\lambda_{\max})},\qquad
0\le Z\le\sqrt{10/(7\lambda_{\min})}.
$$
Use the floor of the lower bound at scale $10^9$ for the linear test. In the reciprocal chart set the lower bound and its multiplier to zero and use $\lambda_{\min}=16$. Intervals meeting a cutoff exactly are retained, and the 24 intervals already cover the entire possible range because $\sum b_i^2=1$.

The circle profiles depend on the squared radius and $z$, so they require no change. The squared ratio for the tail is bounded by $61D/60<(17/20)^2$. After extracting $r^5$, the coefficient tail is less than $1/250$, as follows by squaring the positive inequality
$$
3.3\sqrt{0.283}\sqrt{61}\,D^{59/2}<(1-17/20)/250.
$$
The expression tested is the same Bernstein upper bound as before, now with $1/250$ in place of $0.0024$. For each parameter box the pair of tangent parameters and the tilt are chosen once for all retained $z,r$ cells.

For the independent coefficient computation on the reciprocal chart put $x=1/\lambda$, $y=j-\lambda$. The polynomial before normalization is
$$
\sum_{h=0}^k(-1)^{k-h}\binom{k}{h}\prod_{a=0}^{h-1}(1+(y-a)x).
$$
The check cancels all powers below $\lceil k/2\rceil$ exactly before translating the remaining polynomial to the chart center. For a fixed integer $j$ it uses the finite falling factorial expansion directly. Both calculations compare the rounded lower and upper endpoints, including odd degrees at $x=0$. This test is separate from the sign of the final bound.

There are 635 accepted boxes at index three, 188 at four, 161 at indices five through sixteen combined, and 733 on the reciprocal chart. The total is 1,717. Both coefficient endpoints agree in all 101,303 comparisons for degrees two through sixty. The largest rounded upper bound on the excess over the chord is $-2262/10^9$. This excludes all higher indices strictly, including both endpoints of the deficit interval. The previous transfer and approximation arguments give the assertion. The intermediate region above $71/100$ is not classified by this certificate.

## A polynomial-size grid for the global constant

Use $K,C_0,Q$ from Section 90. Take integers $L\ge2$, $N\ge L$, $M\ge4N$. Set $w=2L^2/N$, $a=2N/M$. Let $B$ be the maximum of $K$, $\sqrt{e/2}$ and the individual index scores for $0\le j\le L$ of laws

$$
t+\operatorname{Bin}(m,x)+\operatorname{Bin}(h,y),\qquad
t+m+h\le2N,\quad x,y\in\{0,1/M,\ldots,1\}.
$$

The counts are nonnegative integers and the summands are independent. Ignore zero means and variances. Then

$$
B\le C_0\le\max\{K e^{2/L},\,e^a B+2e\sqrt L\,(w+a+\sqrt{w+a})\}.
$$

**Proof.** Section 90 covers the means outside $[1,L]$. In this interval sort the probabilities in nonincreasing order. Keep the largest $N$ and replace the tail, including the Poisson component, by $N$ equal Bernoulli trials with the same aggregate mean. This is feasible since $N\ge L$. Via a Poisson law the total variation error is at most $L^2/(N+1)+L^2/N\le w$. The variance changes by at most $w$ by the sum-of-squares formula. The mean is unchanged.

Fix the original maximizing central index $j$. Among $2N$ trials maximize its point mass at the new mean and variance. The cubic perturbation in Section 74 gives a maximizer with at most two interior probabilities. Round both down to the grid. Mean, variance and total variation each change by at most $a$ in this step. Writing $\lambda',v'$ for the rounded moments gives $\lambda'\ge1/2$ and

$$
\pi_{\lambda'}(j)/\pi_\lambda(j)\le e^a,\qquad
\sqrt{v/\lambda}\le\sqrt{v'/\lambda'}+\sqrt{w+a}.
$$

Combine with the point probability error and $\pi_\lambda(j)\ge1/(2e\sqrt L)$ from Section 90. A rounded law with zero variance contributes zero to the leading term. This proves the enclosure.

There are $O(LN^3 M^2)$ index and parameter tuples. For example, take $L=s$, $N=s^5$, $M=4s^8$ for integers $s\ge2$. Then $w+a=O(s^{-3})$ and the width is $O(s^{-1})$ by Section 73. This counts candidate evaluations. This alternative approximation does not count the bit cost of evaluating functions. The preceding proof establishes $C_0=K$ without taking the grid limit.

## Stability of the limiting law

Here is a consequence of the strict inequality and the expansion in Section 89. Write $\varepsilon=1-Q(X)/K$, $z=\arg\max h$, $k=\#\{i:p_i>1/2\}$, $\beta=\sum_{p_i>1/2}(1-p_i)$, $\alpha=a+\sum_{p_i\le1/2}p_i$. As $\varepsilon\downarrow0$,
$$
\lambda^{-1}+(v-z)^2+(\lambda-k)^2+\sum_i p_i^2(1-p_i)^2=O(\varepsilon).
$$
The total variation distance of $X-k$ from a difference of two independent $\operatorname{Poi}(z/2)$ variables is $O(\sqrt\varepsilon)$. Conversely, $\lambda\to\infty$, $\alpha,\beta\to z/2$ and $\max_i p_i(1-p_i)\to0$ suffice for $Q\to K$, with the maximum over an empty family taken as zero.

**Proof.** Bounded means would give an attaining law by the compactness argument of the theorem, so $\lambda\to\infty$. Put $W=\sum_i p_i^2(1-p_i)^2$. Section 89 gives $W\ge(z^2+o(1))/(4\lambda)$ and
$$
\varepsilon=\frac{(v-z)^2}{8z^2}+\frac{W}{2z^2}
+\frac{2z-1}{4z^2}(\lambda-k)^2-\frac1{12\lambda}
+o((v-z)^2+W+(\lambda-k)^2+\lambda^{-1}).
$$
The negative term consumes at most $(2/3+o(1))$ of the $W$ term and $z>1/2$. Absorption proves the bound along every such sequence. Since $\alpha-\beta=\lambda-k$ and $0\le\alpha+\beta-v=\sum_i\min(p_i,1-p_i)^2\le4W$, both means differ from $z/2$ by $O(\sqrt\varepsilon)$. Coupling each rare success or failure to a Poisson variable of the same mean costs at most the sum of these squared probabilities in total variation. Coupling the two resulting Poisson means to $z/2$ costs at most $|\alpha-z/2|+|\beta-z/2|$. For the converse, $W\le v\max_i p_i(1-p_i)\to0$ since $v\le\alpha+\beta$. Thus $v\to z$, the mass at $k$ tends to $H(z)$ and $\lambda-k\to0$. Stirling's formula and the sharp upper bound give the result.

## Appendix. An alternative computer-assisted proof for the remaining family

This appendix provides a second route after the one-type reduction. Its calculations and the estimates for the large-index tail have no role in the preceding analytic proof. We restate the notation to separate the two arguments.

It remains to consider $\operatorname{Bin}(m,p)+\operatorname{Poi}(a)$ with $m\ge1$, $0<p<1$ and $a\ge0$, independently summed. The first Dümbgen–Wellner bound gives $Q\le1/(1-p)$, so $p>1/7$ is necessary. The stationary identity above reduces to
$$
d=\tfrac12-ap/v,\qquad v=\lambda-mp^2,\qquad \lambda=a+mp.
$$
In particular $j\ge1$. For a candidate with $Q\ge K$ we must have
$$
h(v)\ge\eta\sqrt{2\pi\lambda}\,\pi_\lambda(j)
\ge\eta e^{-B(j,d)},\qquad
B(j,d)=\frac1{12j}+\frac{d^2+|d|}{2(j-|d|)}.
$$
Indeed $Q\ge K$ gives $\sqrt v\,P\ge\eta\sqrt{2\pi\lambda}\,\pi_\lambda(j)$ and $\sqrt v\,P\le h(v)$. For the last inequality use the upper Stirling bound $j!\le\sqrt{2\pi j}(j/e)^j e^{1/(12j)}$, then expand $d+(j+1/2)\log(1-d/j)$. The terms $j\log(1-d/j)+d$ are bounded below by $-d^2/[2(j-|d|)]$, and the remaining half-log by $-|d|/[2(j-|d|)]$.

We record the scalar comparisons used below. Put $e_0=0.46882$ and $B_j=B(j,1/2)$. All terminating decimals in this proof denote rationals. We have $h(0.79)>e_0$, $\sqrt{2\pi}\,e_0>47/40$ and
$$
\begin{aligned}
h(3)&< e_0(1-B_6),\qquad h(1.6)<e_0(1-B_{12}),\\
\max\{h(0.57),h(1.10)\}&< e_0(1-B_{50}),\\
\max\{h(0.68),h(0.93)\}&<e_0(1-0.108/50).
\end{aligned}
$$
These comparisons use the first thirty terms of the series for $I_0$ and bound the remainder by twice the first omitted term, since the successive term ratios are at most $9/3600$. The function $h$ is therefore smaller at both $0.57$ and $1.10$ than at $0.79$, justifying the maximum and monotonicity used above. The certificate implements all the scalar tests on squared quantities, using Machin's identity for the lower bound on $\pi$.

### Exclusion for every index at least fifty

For $j\ge50$ the comparisons and $e^{-B}\ge1-B$ imply $0.57<v<1.10$. Since $v\ge\lambda(1-p)$, we have $p>0.977$. Eliminating $a$ gives
$$
(m-j)p^2=d[v(1+p)-p^2]-v(1-p)/2 .
$$
The bracket is at least $2v-1>0$ because $(1-p)(1+p-v)\ge0$. The absolute value of the right side is at most $v-p^2/2<p^2$. Thus $m=j$ and
$$
0<d=\frac{v(1-p)}{2[v(1+p)-p^2]}
\le \frac{v}{2(2v-1)}(1-p)<0.046 .
$$
Here $1-p\le1.10/49.5$. Hence $jB(j,d)<0.108$, giving $0.68<v<0.93$ and $p>0.98$. Now $1-p=(v+d)/(j(1+p))$. Using the preceding bound once more gives $d<0.467/j$ and $jB(j,d)<0.089$.

Set $b=jp(1-p)=p(v+d)/(1+p)>0.494v$. We also have $b\le v<1$. For $u=1-\cos t$ put $z=2p(1-p)u$ and $\nu=j/2$. Then $0\le z<1$ and $\nu z=bu<2$, so
$$
(1-z)^\nu\le e^{-\nu z}(1-\nu z^2/2).
$$
Indeed the logarithm of the right side minus that of the left has derivative $\nu z[(1-z)^{-1}-(1-\nu z^2/2)^{-1}]\ge0$. Keep this improvement on the binomial part in the Fourier bound. It yields
$$
P\le H(v)-\frac{b^2}{j}H''(v).
$$
The series gives $I_0'(v)/I_0(v)\le v/2$. Thus $H''/H=2-(2+1/v)I_0'/I_0\ge1.5-v$. Since $v^2(1.5-v)$ increases up to one,
$$
b^2 H''(v)/H(v)>0.494^2\cdot0.68^2\cdot0.82>0.089 .
$$
It follows that $\sqrt v\,P<\eta(1-0.089/j)<\eta e^{-B(j,d)}$. This contradicts the required lower bound on the mass.

### Exact certificate for the remaining indices

Run **python -B verify.py --run P117** from this article's directory. The [certificate](code/P117.py) uses only integers and rational arithmetic. The calculation covers $1\le j\le49$ and $1\le m\le\lfloor7(j+1/2)\rfloor$, since $mp\le\lambda$ and $p>1/7$. In coordinates $u=mp$ and $\lambda$, start with
$$
m/7\le u\le m,\quad \max(1,j-1/2)\le\lambda\le j+1/2,\quad u\le\lambda.
$$
For $j\ge6$ we require $v<3$, and for $j\ge12$ we require $v<1.6$, by the scalar comparisons. A bound $v<C$ implies $u>\lambda-C$, $\lambda-m<C$ and $\lambda(1-\lambda/m)<C$ whenever the last bound is useful, since $v=\lambda-u^2/m$ and $u\le\min(m,\lambda)$. The code uses the initial mean interval $[L,H]$ for the lower bound $L(1-H/m)$ when $H<m$.

All boxes are closed and include split boundaries. On $[l,r]\times[b,c]$ trim $r$ to at most $c$ and raise $b$ to at least $l$. Bound $a$ by $[\max(0,b-r),c-l]$ and $mv$ by $[\max(0,mb-r^2),mc-l^2]$. Reject the box when these intervals exclude the variance range or the equation
$$
(\lambda-j+1/2)mv=ua.
$$
Next bound $v/\lambda$ by $1-l^2/(mc)$ and bound the Poisson denominator below by $\min(\pi_b(j),\pi_c(j))$. For the numerator use one or the sum over $0\le i\le\min(m,j)$ of
$$
\max_{l\le u\le r}\Pr(\operatorname{Bin}(m,u/m)=i)
\ \max_{\max(0,b-r)\le a\le c-l}\pi_a(j-i).
$$
The maxima occur at the respective projections of $i$ and $j-i$ onto the indicated intervals. Use the convention $0^0=1$. Reject if the squared score is strictly below $(47/40)^2$. Otherwise bisect the longer side at an interior grid point. If an unresolved box has both widths at most one grid unit, the program fails explicitly.

The coordinate unit is $2^{-24}$, with the lower bound on $u$ rounded down and the cap $1.6$ rounded up. For $0\le t\le50$ and $N=2^{48}$ the exponential bounds are $(1-t/N)^N\le e^{-t}\le(1+t/N)^{-N}$. The program rounds outward at scale $2^{180}$ before and after each of the 48 squarings and at scale $2^{80}$ for individual masses. All comparisons use cross multiplication. The scalar tests enclose off-grid exponential arguments by monotonicity.

The finite calculation excludes every candidate box. Together with the large-index argument this excludes a maximizer of value at least $K$ and completes the proof.

### Independent check by interpolation

The first certificate visits 932,071 closed boxes and uses 689,048 point-mass bounds after preliminary exclusions. Its deepest split has depth 25. The second program [P118](code/P118.py) repeats the finite exclusion on a decimal grid in different coordinates. Run **python -B verify.py --run P118**. The two programs share the analytic reduction and the scalar variance cutoffs. The second uses neither the binomial and Poisson mode bounds of P117 nor its exponential approximation.

Write $f=m(1-p)$ and retain the Poisson mean $a$. Then $\lambda=m-f+a$ and $v=a+f(1-f/m)$. If $v\le C$ we have $a\le C$ and $f\le7C$ since $p>1/7$. Without a tighter variance cutoff take $C=j+1/2$. Intersect these constraints with $0\le f\le6m/7$ and the mean interval, rounding outward. The quadratic variance term is concave, with maximum at the projection of $m/2$ onto the failure interval. Prune by the same stationary equation $(\lambda+1/2-j)v=ap$ and variance cutoffs.

As a function of $(f,a)$ the mass $P$ has both pure second derivatives bounded by two in absolute value. For $a$ the derivative of order two is the second backward difference of the mass. For $f$ it is $(m-1)/m$ times the second backward difference after deleting two trials, or zero for $m=1$. These follow by differentiating the generating function. Each such difference of probabilities lies between minus two and two. Linear interpolation on a segment of length $s$ therefore errs by at most $s^2/4$. Interpolating once per coordinate, using that linear interpolation is an average, gives
$$
P\le\max_{\rm corners}P+\frac{s_f^2+s_a^2}{4}.
$$
Here the corners and side lengths belong to the full rectangle after trimming. Also $\sqrt\lambda\,\pi_\lambda(j)$ increases up to $j+1/2$, so it suffices to evaluate this denominator at the lower endpoint of the feasible mean interval. The program compares the squared bound with $(47/40)^2$ using the largest variance on the rectangle.

The coordinate unit is $10^{-7}$. Direct polynomial convolution gives the four corner probabilities after multiplication by $e^{-a}$. To enclose $e^{-t}$ for $0\le t\le50$, enclose $e^{t/64}$ through Taylor degree 25. Add one extra copy of the last term on the upper side, which bounds the tail by the geometric ratio estimate. Invert the two endpoints in reverse order and square six times, rounding outwards at scale $10^{50}$ throughout. This calculation gives a separate test of the finite exclusion. Both computations leave the maximizer reduction to the analytic proof.

### A certificate on the entire central strip

Here is a stronger finite lemma. For $1\le j\le49$, $m\ge1$, $0\le p\le1$, $a\ge0$ and $\lambda=mp+a\ge1$ with $|\lambda-j|\le1$, put $P=\Pr(\operatorname{Bin}(m,p)+\operatorname{Poi}(a)=j)$ for independent summands. Then
$$
v P^2 < (47/40)^2 \lambda\pi_\lambda(j)^2 .
$$
In particular this calculation dispenses with the stationary equation, the half-unit bound on $d$ and the variance cutoffs of the first two programs. It still uses the reduction to one binomial type for its application to the theorem.

**Curvature.** Set $u=mp$, $v=a+u-u^2/m$ and take derivatives in $a$ or $u$ separately. On the whole rectangle $0\le u\le m$, $a\ge0$ the function
$$
G=v P^2-(47/40)^2 W,\qquad W=(u+a)\pi_{u+a}(j)^2
$$
has each pure second derivative bounded below by $-20$. Indeed $|v'|\le1$, $|v''|\le2$, $|P'|\le1$ and $|P''|\le2$ by differences of deletion laws. The modulus integral and $1-\cos t\ge2t^2/\pi^2$ on $[0,\pi]$ give $H(s)\le\sqrt{\pi/(8s)}$ for $s>0$. When $v\ge1$, deletion of at most two trials leaves variance at least $v-1/2$, so $|P''|\le2H(v-1/2)$, including the Poisson derivative. Hence $vP|P''|\le2$ for every $v$, by the trivial estimate for $v<1$. Thus
$$
(vP^2)''=v''P^2+4v'PP'+2v(P')^2+2vPP''\ge-10 .
$$
With $\lambda=u+a$ and $b=\pi_\lambda(j)$ we likewise have $|b'|\le H(\lambda)$ and $|b''|\le2H(\lambda)$. It follows that $W''\le4+6\pi/8$ by differentiating $\lambda b^2$, also at zero by continuity. This proves the curvature bound. Subtract the linear interpolant on each side and compare with a parabola of second derivative $-20$. Applying the one-dimensional bound twice gives
$$
G\le\max_{\rm corners}G+\tfrac52(s_u^2+s_a^2)
$$
on every rectangle of side lengths $s_u,s_a$. Corners outside the strip obey the same curvature estimate.

**Exhaustion.** Run **python -B verify.py --run P119**. The [program](code/P119.py) and [expected counts](code/P119.expected.txt) use units of $1/D$ with $D=2^{16}$. The first Dümbgen–Wellner theorem handles $p\le1/7$, so it suffices to use $m\le7(j+1)$ and $u\ge m/7$, rounding the latter down. Write $L=\max(1,j-1)$ and $U=j+1$. The minimum of $W$ on the strip is at one of these endpoints. The program checks $h(3/4)>h(1)$ and uses the differential equation to deduce that $h$ decreases beyond one. For each $j$ it searches a short list of rational $C\ge1$ for
$$
h(C)^2<(47/40)^2\min(W(L),W(U)).
$$
Such a comparison disposes of $v\ge C$. If there is no such comparison use $C=U$ and retain $v\le U$. Hence $a\le C$ and $u\ge L-C$. Intersect with $L\le u+a\le U$ by narrowing each coordinate interval. For a box $[l,r]\times[b,c]$ both
$$
b+\min\{l-l^2/m,r-r^2/m\},\qquad \max(L,l+b)-r^2/m
$$
are lower bounds on the feasible variance. Discard a box if either exceeds $C$. All other exclusions use the curvature test. Bisect the longer side, keeping the common edge in both closed children. An unresolved rectangle one grid unit wide or narrower in both directions triggers failure.

**Corner values.** Directly convolve the binomial and Poisson laws. At integer grid labels $U_0=Du$, $A_0=Da$ and $M=mD$, the numerator before multiplication by $e^{-a}$ and division by $M^m j!D^j$ is
$$
\sum_{i=0}^{\min(j,m)}
\binom mi\frac{j!}{(j-i)!}D^i U_0^i(M-U_0)^{m-i} A_0^{j-i}.
$$
The recurrence in the program evaluates this polynomial in $A_0$. At scale $E=10^{54}$ round $P$ up and $\pi_\lambda(j)$ down. With the resulting integer bounds $P_+,b_-$, an upper bound on $1600MD E^2 G$ is
$$
1600[M(U_0+A_0)-U_0^2]P_+^2-2209M(U_0+A_0)b_-^2 .
$$
The curvature allowance on this scale is $4000m E^2$ times the sum of the squared integer widths. For an exponential $e^{-t}$ the program brackets $e^{-t/64}$ by its alternating series through degrees 23 and 24, then squares six times with outward rounding. All arguments satisfy $0\le t\le100$. The series terms decrease from degree 23 on. The Bessel sum uses degrees indexed by zero through 35 and a geometric tail. The computation visits 511,912 rectangles across 696 surviving index pairs. These integers describe an exhaustive cover, with no sampling of interior values.

### Further checks on the extremal argument

The deterministic boundary test uses the derivative as the probability increases to one. With $j\ge t$ and $P>0$ its value is bounded above by the factor $(\lambda-t)/(j+1-t)<1$ times the required positive lower bound. At zero the permissible derivative has the opposite sign. In the finite two-type case, $c_0=R(0)>0$ and $c_{j-1}<0$ give $j\ge2$. From $b_j\le b_{j-1}$ one gets $b_j\le c_j<0$. Also $c_{j-1}\le c_j\le b_{j-1}$ implies $b_{j-2}\le b_{j-1}$ and $b_{j-2}\le c_{j-1}<0$. A positive middle coefficient would force four sign changes. The real-root inequality excludes a zero as well as a negative local maximum. For the singleton, $v(d-q-z)=-qx(1-x)$, so division by $q>0$ in the last elimination is legitimate.

As a check on the large-index arithmetic, the two successive bounds on $d$ use
$$
\frac{0.57}{2(1.14-1)}\frac{1.10}{49.5}<0.046,\qquad
\frac{0.68}{2(1.36-1)}\frac{0.93+0.046}{1.98}<0.467 .
$$
For each pass bound $j B(j,d)$ by $1/12+(s+s^2)/(2(1-s/50))$ with $s=0.046$ and then $s=0.467/50$. These give the strict bounds $0.108$ and $0.089$. No numerical localization of the maximizing Bessel argument is needed.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
