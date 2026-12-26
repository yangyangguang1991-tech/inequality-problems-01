# Signed covers of simplices and truncations

Yang-Guang Yang

## Question

What total absolute scale is forced if positive and negative homothets may be mixed?

## Result and approach

If $T$ is a nondegenerate $d$-simplex, a finite cover by $v_i+\tau_iT$ with $0<|\tau_i|<1$ satisfies the proposed sharp inequality
$$
\sum_i|\tau_i|\ge d .
$$
The sign changes the facet incidences in barycentric coordinates. The estimate keeps these incidences separate until the total is formed. A construction with only positive scales realizes equality. Reversing every copy changes the extremal problem, even in the plane. For all-negative fractional covers the excess over the edge bound has an explicit positive lower bound from dimension three on. Integrating the nested inner-edge bounds gives a logarithmic lower bound on the excess for exclusively reversed copies.

## Scope and attribution

The signed-cover question is due to G. Fejes Tóth. Ordinary covers, fractional covers and all-negative covers are treated separately.

## Exact signed fractional cost of a simplex

For a $d$-simplex with $d\ge2$ the signed fractional cost is $(d+1)/2$. A positive Borel family attains it. Every countably supported weighted cover has strictly greater cost. We describe all attaining Borel measures. More precisely, for weighted costs $P,N$ of positive and negative copies respectively,

$$
dP+N\ge\binom{d+1}{2}.
$$

**Proof.** Give every edge mass one, uniformly in its affine parameter. The negative-copy calculation of Section 59 bounds intercepted mass by the absolute scale. A positive copy of scale $r$ imposes lower bounds on the barycentric coordinates whose sum is $1-r$. In the intersection with the simplex replace negative bounds by zero. The sum is then at least $1-r$. If one bound is positive, at most the $d$ incident edges contribute, each by at most $r$. Two positive bounds allow only the joining edge, and more allow no length. Integration gives the inequality. Equality in the resulting cost bound forces $N=0$ and almost every contributing positive copy to be a vertex cap $x_i\ge t$ of scale $1-t$, since equality with one positive bound requires that none were negative.

Assign Lebesgue measure $dt$ on $0<t<1$ to the caps at each vertex. Total weight at $x$ is $\sum_i x_i=1$, with integrated cost $(d+1)/2$. For a finite approximation take thresholds $j/m$, $1\le j<m$, each of weight $1/m$ at every vertex. The weight anywhere is at least $1-(d+1)/m$. Renormalize by this factor for $m>d+1$ and let $m$ grow.

### Classification of all minimizers

At equality the measure is concentrated on the caps above. For vertex $i$ write $F_i(t)$ for the weight of its caps with threshold at most $t$. These functions are finite on $[0,1)$ since the scale there is bounded below by $1-t$. They are right-continuous, with $F_i(0)=0$. Equality of the edge integrals and pointwise coverage imply $F_i(t)+F_j(1-t)=1$ for almost every $0<t<1$ whenever $i\ne j$. Comparing with a third index shows that all $F_i$ agree almost everywhere and thus on $[0,1)$ by right continuity. The common function $F$ has limit one at the right endpoint by the edge equation. Set $F(1)=1$.

For $x,y\ge0$ with $x+y<1$, choose $t_n\downarrow x+y$ in $(x+y,1)$ where the edge equation holds. Three coordinates $x,t_n-x,1-t_n$ give
$$
F(x)+F(t_n-x)\ge 1-F(1-t_n)=F(t_n).
$$
Hence $F$ is subadditive for sums below one. For $0<h<x<1$ this gives $0\le F(x)-F(x-h)\le F(h)\to0$. Thus $F$ is continuous everywhere, the edge equation holds everywhere and subadditivity extends to sums equal to one. In particular no cap measure can have an atom. No countably supported measure attains the infimum.

Conversely, take any continuous nondecreasing function $F$ with $F(0)=0$, $F(1)=1$, $F(t)+F(1-t)=1$, and $F(x+y)\le F(x)+F(y)$ on $x,y\ge0$, $x+y\le1$. Use the same threshold measure $dF$ at every vertex. Iterated subadditivity gives $\sum_i F(x_i)\ge1$ on the simplex. The cost per vertex is $\int_0^1 F(t)\,dt=1/2$ by symmetry. Thus these measures give exactly all minimizers up to null sets.

For example $F(t)=t+c\sin(2\pi t)$ works for every $0\le c\le1/(2\pi)$. Its derivative is nonnegative and its subadditivity defect is $4c\sin(\pi x)\sin(\pi y)\sin(\pi(x+y))\ge0$. In particular the minimizing measure is not unique.

## A quantitative gap for exclusively reversed copies

Let $n=d+1\ge4$ and $H=\binom n2$. Any cover by reversed copies with scales at most one satisfies
$$
W\ge H+\frac{(H-n)^2}{2n(3H+n)}.
$$
This includes fractional Borel covers under the integrated scale cost $W$. Thus in dimension three the excess above six is at least $1/44$. The formula gives a lower bound and leaves the optimal value open.

**Proof.** Assume finite cost and write $E=W-H$. For a copy of scale $r>0$, denote its total intercepted edge length by $L$ and put $e=r-L\ge0$ by Section 59. Each edge is parametrized to have length one. Write $R$ for the integrated excess of coverage over one on the edges. Then $E=R+\int e$. For $0<u<1/n$ consider the smaller simplex $T_u$ given by $x_i\ge u$ for every $i$. It has scale $1-nu$. Write $L_u$ for the length intercepted on the original edges within parameter distance $u$ of their endpoints.

If the copy meets $T_u$, we claim $r\le L_u/(du)+e/u$. This is immediate when $L=0$ or $e\ge u$. Otherwise all barycentric upper bounds $b_i$ are at least $u$. Put $c_i=\min(1,b_i)$. A single intercepted edge misses at least one positive coordinate in the edge estimate, hence costs at least $u$ in deficit. The same holds for a triangle of intercepted edges since $n\ge4$ and $\sum c_i\le2$. A star missing an incident edge also loses at least $u$. More explicitly, for a star with $k$ positive edges at center $i$ the deficit is
$$
\sum_j(b_j-c_j)+(k-1)(1-c_i)+\sum_{j\ {\rm outside\ the\ star}} c_j .
$$
Thus only a full star remains. Then $1-c_i\le e/(d-1)$. On each incident edge the captured interval extends from distance $1-c_i$ to distance $c_j\ge u$ from the center. Hence $L_u\ge d(u-e/(d-1))$, proving the claim since $r\le1$.

For $0<u\le1/(2n)$ the length intercepted by a copy on the edges of $T_u$, in the original units, is at most $(1+nu)r$. Indeed put $s=1-nu$ and change coordinates by $x=u\mathbf1+sy$. If $r\le s$ use the ordinary edge estimate. If $r>s$, the rescaled copy has scale $r/s\le2$. Its clipped coordinate bounds belong to $[0,1]$ and sum to at most $1+r/s$. The function $\sum_{i<j}(c_i+c_j-1)_+$ is increasing in each coordinate and convex. Its maximum under this cap on the sum occurs at a permutation of $(1,1,r/s-1,0,\ldots,0)$, since we can increase to the full sum and each extreme point then has at most one fractional coordinate. The value is $2r/s-1$. Returning to the original units gives $2r-s\le(1+nu)r$ since $r\le1$.

Integrate the claim over all copies meeting $T_u$. The integral of $L_u$ over all copies is at most $2Hu+R$, since the endpoint intervals are disjoint along each edge. Using coverage on the inner edges gives
$$
\frac{H(1-nu)}{1+nu}\le \int_{\rm meeting\ } r
\le n+\frac{R}{du}+\frac{E-R}{u}\le n+\frac E u .
$$
The choice $u=(H-n)/(2n(H+n))$ gives the displayed bound. Each integration uses nonnegative measurable incidence functions. The argument applies to finite families and to measures with finite integrated scale.

## An integrated bound for reversed copies

The entire family of inner simplices gives a stronger estimate. With the same notation, for $0<b\le 1/(2n)$ we have
$$
E\ge\frac{2H}{n}\log(1+nb)-(H+n)b .
$$
The best choice in this range is $b=\min\{1/(2n),(H-n)/(n(H+n))\}$ by differentiation. For $d=3$ the excess is at least $3\log(6/5)-1/2>1/44$. The last comparison follows already from $\log(1+t)\ge 2t/(2+t)$.

**Proof.** Write $S(u)$ for the integrated scale of copies meeting $T_u$. For each copy let $a$ be the supremum of the positive $u\le b$ for which it meets $T_u$, taking zero for the empty set. The sets are nested. Thus the integral of its meeting indicator over the interval has length $a$. The preceding single-copy inequality gives
$$
a r\le L_b/d+e
$$
by monotonicity of the endpoint lengths, using $u$ increasing to $a$ if necessary. Integrate first in $u$ and then over the measure of copies. Tonelli's theorem and the bound on the integrated endpoint lengths give
$$
\int_0^b S(u)\,du\le (2Hb+R)/d+E-R\le nb+E .
$$
The earlier lower estimate $S(u)\ge H(1-nu)/(1+nu)$ integrates to $(2H/n)\log(1+nb)-Hb$. Subtraction proves the result. This argument charges each copy its edge deficit only once.

## Charging the full edge deficit

**Theorem.** With the same notation for reversed covers, define
$$
f(v)=\binom m2+m(1+v-m),\qquad m=\lfloor1+v\rfloor .
$$
For $0<b<1/n$,
$$
E\ge(n-2)\int_0^b \left[\frac{H}{f(1/(1-nu))}-n\right]\,du .
$$
In particular, for $b\le1/(2n)$ the preceding integrated bound is multiplied by $n-2$. In dimension three this gives $W\ge6+6\log(6/5)-1$. For $n>7$ the integrand at $1/(2n)$ is positive, so extending the integral a little farther improves this bound again.

**Proof.** For an individual copy meeting $T_u$, write $a_i$ for its upper coordinate bounds, $c_i=\min(1,a_i)$ and $e=r-L$ as before. We claim the sharper inequality
$$
ur\le L_u/d+e/(d-1).
$$
If no edge is intercepted in positive length then $e=r$ and $u<1/n$ suffices. Positive edges form a star or a triangle by $\sum c_i\le1+r\le2$. For a triangle the other $n-3$ coordinates are at least $u$, so $e\ge1-r+2(n-3)u\ge(d-1)u$. For a star with $k$ edges let $h=1-c_i$ at its center. The deficit formula gives $e\ge(k-1)h+(d-k)u$. Also $L_u\ge k(u-h)_+$ by the intervals starting at the center end of the edges. If $h\ge u$ the deficit suffices. Otherwise use $k/d\ge(k-1)/(d-1)$ to obtain $L_u/d+e/(d-1)\ge u$. This covers even a single edge.

Integrating by the last meeting parameter as before gives
$$
\int_0^b S(u)\,du\le nb+R/d+(E-R)/(d-1)\le nb+E/(d-1).
$$
For $s=1-nu$, the clipped rescaled bounds for a meeting copy have sum at most $1+r/s$. The maximum total rescaled intercepted length is bounded by $f(r/s)$ by filling the coordinates to one with at most one fraction as in the convexity argument above. If there are too few coordinates, the bound still holds by adding zero coordinates. The piecewise linear function $f$ is convex with $f(0)=0$. Hence $s f(r/s)\le r s f(1/s)$ since $r\le1$. Covering the inner edges of total length $Hs$ yields
$$
S(u)\ge Hs/[s f(1/s)]=H/f(1/s).
$$
Combining the bounds proves the result. For $1/2\le s\le1$ the formula is $f(1/s)=2/s-1$, recovering the same integral as before with the improved multiplier.

## Optimizing the nested-edge estimate in large dimension

The best stopping point in the full-deficit estimate is explicit. Let $s_n$ be the unique root in $(0,1)$ of $f(1/s_n)=(n-1)/2$, and define
$$
I=\int_0^1\frac{ds}{f(1/s)} .
$$
For $H=\binom n2$ the estimate gives
$$
\frac WH\ge1+\frac{n-2}{n}
\int_{s_n}^1\left(\frac1{f(1/s)}-\frac{2}{n-1}\right)ds
=1+I-\frac{2I+2}{n}+\frac4{3n^{3/2}}+O(n^{-2}).
$$
The expansion describes the lower bound. Sharpness for reversed covers is a separate question.

**Proof.** Substitute $s=1-nu$ and stop at the unique sign change of the integrand, which is strictly increasing in $s$. For $1/(k+1)\le s\le1/k$ one has $f(1/s)=(k+1)(1/s-k/2)$. Thus
$$
I=\sum_{k=1}^\infty\frac{1}{k+1}
\int_{1/(k+1)}^{1/k}\frac{s\,ds}{1-ks/2}.
$$
The tail after $K$ terms is at most $2/(3(K+1)^3)$, since $f(v)$ is the piecewise linear interpolant of $v(v+1)/2$ and dominates $v^2/2$. In particular $I>2\log(3/2)-1/2$ by the first interval alone. The interpolation error above the quadratic is at most $1/8$, giving $1/f(1/s)=2s^2+O(s^3)$ as $s$ tends to zero and $s_n=n^{-1/2}+O(n^{-1})$. The omitted interval therefore changes the untruncated integral by
$$
\frac{2s_n}{n-1}-\frac23s_n^3+O(s_n^4)
=\frac4{3n^{3/2}}+O(n^{-2}).
$$
Expanding the remaining prefactor proves the formula.

## Resolving the next two terms of the integrated bound

The right side of the optimized estimate, before its asymptotic expansion, equals
$$
1+I-\frac{2I+2}{n}+\frac4{3n^{3/2}}
+\frac5{2n^2}-\frac1{2n^{5/2}}+O(n^{-3}) .
$$
The fractional part in the interpolated edge bound enters already at this precision.

**Proof.** Put $t=(n-1)^{-1/2}$ and $q(u)=\{u\}(1-\{u\})$, where braces denote fractional part. Linear interpolation gives $2f(u)=u^2+u+q(u)$. The root equation gives $s_n=t+t^2/2+O(t^3)$ by solving the quadratic in $1/s_n$ with bounded last term. Uniformly for small $s$,
$$
1/f(1/s)=2s^2-2s^3+2s^4(1-q(1/s))+O(s^5).
$$
The mean of $q$ over a period is $1/6$. Its centered primitive is bounded. Substitution $u=1/s$ and integration by parts against $u^{-6}$ therefore give
$$
\int_0^b s^4(q(1/s)-1/6)\,ds=O(b^6).
$$
The contribution restored by stopping early is consequently
$$
\begin{aligned}
2t^2s_n-\int_0^{s_n}\frac{ds}{f(1/s)}
&=2t^2s_n-\tfrac23s_n^3+\tfrac12s_n^4-\tfrac13s_n^5+O(t^6)\\
&=\tfrac43t^3+\tfrac12t^4+\tfrac16t^5+O(t^6).
\end{aligned}
$$
The unknown cubic term in $s_n$ cancels because the first two terms on the right are stationary in $s_n$ at $t$. Add $I-2t^2$, multiply by $1-2/n$ and add one. This proves the claimed expansion of the lower estimate alone.

## The first oscillating coefficient of the integrated estimate

Let $Q(v)=v^2/2-v^3/3-v/6$ on $0\le v\le1$ and extend it periodically. In the expansion of the optimized lower estimate the remainder after order $n^{-5/2}$ is
$$
\frac{37/18-2Q(\sqrt{n-1}-1/2)}{n^3}+O(n^{-7/2}).
$$
Thus there is no constant sixth coefficient in the expansion in powers of $n^{-1/2}$. This refers to the integrated bound, without an assertion of attainment by a cover.

**Proof.** The function $Q$ has mean zero and derivative $q-1/6$. The expansion of the reciprocal above has next term $2s^5(2q(1/s)-1)$ with uniform error $O(s^6)$. Two integrations by parts, using a bounded primitive of $Q$, give
$$
\int_0^b s^4(q(1/s)-1/6)\,ds=-b^6Q(1/b)+O(b^7).
$$
In the term of degree five the mean suffices with error $O(b^7)$. The restored integral is therefore
$$
2t^2b-\tfrac23b^3+\tfrac12 b^4-\tfrac13 b^5+
(2/9-2Q(1/b))b^6+O(b^7),\qquad b=s_n.
$$
Replacing $b$ by $t+t^2/2$ costs $O(t^7)$. The derivative of the polynomial through degree five is $O(t^4)$ on the intervening segment and the omitted displacement is $O(t^3)$. The periodic primitive is Lipschitz, so its argument can be replaced by $1/t-1/2$ at cost $O(t)$ inside the coefficient. The resulting coefficient of $t^6$ is $1/18-2Q(1/t-1/2)$. Add $I-2t^2$ and use the same prefactor as before to obtain the claim. For each $0\le a<1$ choose $n=1+k^2+\lfloor 2ka\rfloor$. Then $\sqrt{n-1}-k\to a$, so all values of the continuous periodic coefficient occur as subsequential limits.

## Expansion of the lower estimate to arbitrary order

The integrated lower estimate has an expansion to every algebraic order in $n^{-1/2}$ with continuous periodic coefficient functions. A convenient exact phase is
$$
z=(\sqrt{4n-3}-1)/2,\qquad k=\lfloor z\rfloor,\qquad r=z-k .
$$
The phase $r$ should be kept unexpanded at higher orders because the periodized functions need not have matching derivatives at a seam.

**Proof and coefficient rule.** Since $z(z+1)=n-1$, the interpolated root satisfies
$$
s_n^{-1}=k+\omega,\qquad
\omega=\frac{r(2k+1+r)}{2k+2}.
$$
Changing variables to $1/s$ in the integral omitted at the stopping point gives the exact expression
$$
\int_0^{s_n}\frac{ds}{f(1/s)}
=\int_\omega^1 C(k,v)\,dv+
\sum_{j=k+1}^\infty\int_0^1 C(j,v)\,dv ,
\qquad C(j,v)=\frac1{(j+1)(j/2+v)(j+v)^2}.
$$
For the full intervals expand
$$
C(j,v)=2j^{-4}(1+1/j)^{-1}(1+2v/j)^{-1}(1+v/j)^{-2}.
$$
After terms through $j^{-m}$, $m\ge4$, the uniform error is $O_m(j^{-m-1})$ on the unit interval, hence $O_m(k^{-m})$ after summation. Each power sum from $j=k+1$ can be expanded by telescoping alone. For $p\ge4$ start with $k^{1-p}/(p-1)$, whose backward difference at $k$ is $k^{-p}+O(k^{-p-1})$. At each later power $k^{-l}$ cancel the residual by adding the required multiple of $k^{1-l}$ to the primitive. A final backward-difference error $O(k^{-m-1})$ sums to $O(k^{-m})$ because every primitive tends to zero.

The partial interval and $s_n$ have convergent expansions in $1/k$ uniform for $0\le r\le1$, since the denominator factors are uniformly nonzero near $1/k=0$ after scaling. Substitute in the exact lower estimate, first replacing $k$ by $z-r$ and then expanding $z$ in $n^{-1/2}$. This gives any prescribed order by choosing $m$ large enough. At $r=1$ the partial interval is empty, which is exactly the formula with $k$ increased by one and $r=0$. Uniqueness of the asymptotic coefficients at these common real endpoints proves agreement of the coefficient values there. This yields continuous periodic extensions. The construction concerns only the lower estimate.

## Averaging the oscillatory coefficients

Each periodic coefficient $P$ obtained by this rule satisfies
$$
\frac1N\sum_{n=1}^N P(\{(\sqrt{4n-3}-1)/2\})
=\int_0^1P(u)\,du+O_P(N^{-1/2}).
$$
The same holds for a Lipschitz function of any fixed finite list of coefficients. The coefficient formulas are smooth on the closed unit interval before periodization and have matching values at its ends, hence are Lipschitz on the circle.

**Proof.** A full block with $k\le z<k+1$ consists of $2k+2$ consecutive integers starting at $k(k+1)+1$. The number with $r<u$ is $\lceil(2k+1)u+u^2\rceil$ for $0\le u\le1$. Its difference from $(2k+2)u$ has magnitude at most one. Integration against the almost everywhere derivative of a Lipschitz test bounds the unnormalized error by its total variation per full block. There are $O(\sqrt N)$ full blocks and at most $O(\sqrt N)$ remaining integers. This proves the formula. The rate need not improve for the phase distribution itself. At $u=1/2$ the deviation in each full block is zero, but stopping after the first half of the next block gives an unnormalized deviation of order $\sqrt N$.

## The first discrepancy term at a variable stopping point

Write $N=K(K+1)+J$ with $0\le J<2K+2$. Along any sequence on which $J/(2K+2)\to\rho$, let $F_N(u)$ be the fraction of the first $N$ phases strictly below $u$. Then at every $0\le u\le1$,
$$
\sqrt N(F_N(u)-u)\longrightarrow
u^2-u+R(u)+2(\min(\rho,u)-\rho u).
$$
For irrational $u$ put $R(u)=1/2$. For rational $u$ let $b$ be the denominator of $2u$ in lowest terms and set
$$
R(u)=\frac1b\sum_{j=0}^{b-1}
\big(\lceil(2j+1)u+u^2\rceil-(2j+1)u-u^2\big).
$$

**Proof.** The complete blocks contribute $K(u^2-u)$ plus the sum of the rounding errors in the ceiling formula. For rational $u$ the errors have period dividing $b$. For irrational $u$ the linear sequence of arguments is uniformly distributed modulo one by the geometric sum formula and Weyl's criterion. The rounding error is Riemann integrable over a period and has mean $1/2$. The incomplete count is exactly the smaller of $J$ and $\lceil(2K+1)u+u^2\rceil$. Now $K/\sqrt N\to1$, proving the assertion including endpoints.

For any Lipschitz test $P$ the leading correction to its empirical average, after subtracting its integral and multiplying by $\sqrt N$, is therefore
$$
-\int_0^1 P'(u)
\big[u^2-u+1/2+2(\min(\rho,u)-\rho u)\big]\,du .
$$
Indeed the scaled discrepancies are bounded uniformly by the complete block estimate and the length of the final block. Integrate against the almost everywhere derivative and apply dominated convergence. Rational discontinuities contribute nothing here, though they matter for individual threshold counts. This gives a stopping point correction to averages of the expansion coefficients.

## The sharp uniform discrepancy constant

For the strict counting convention of the preceding result the full sequence satisfies
$$
\lim_{N\to\infty}\sqrt N\sup_{0\le u\le1}|F_N(u)-u|=1 .
$$
In particular, allowing the threshold to depend on the stopping point changes the question from convergence at a single threshold to a uniform extremum.

**Proof.** Use $K,J$ as above and $\rho_N=J/(2K+2)$. For $e(x)=\lceil x\rceil-x$, the exact block count gives, uniformly in $u$,
$$
\begin{aligned}
\sqrt N(F_N(u)-u)={}&u^2-u+2(\min(\rho_N,u)-\rho_N u)\\
&+K^{-1}\sum_{j=0}^{K-1}e((2j+1)u+u^2)+O(K^{-1}).
\end{aligned}
$$
Indeed the incomplete count differs from $\min(J,(2K+2)u)$ by a bounded amount. The first line is between $-u(1-u)$ and $u(1-u)$. Along any subsequence of thresholds take a further one with $u\to v$. If $v$ is zero or one the assertion about the upper limit follows from $0\le e\le1$.

For irrational $2v$ every fixed nonzero Fourier mode of the arguments has mean tending to zero by the geometric sum formula with denominator bounded away from zero. Hence the rounding mean tends to $1/2$, by uniform distribution or continuous upper and lower approximations to $e$. If $2v$ has denominator $b\ge2$, group the arguments into consecutive runs of $b$. Within each run they are a translate of the equally spaced grid, up to errors of size at most $2b|u-v|$. Replacing $e$ at integers by its upper limit one, the grid mean is at most $(b+1)/(2b)\le3/4$. This is also a uniform upper limit for the perturbed runs. Otherwise a convergent subsequence of the starting phases would contradict upper semicontinuity of the modified function. The final incomplete run has negligible weight.

It remains to consider $v=1/2$. Write $\eta=2u-1$ and $a=u+u^2\to3/4$. The error mean is the average of $e(a+j\eta)$. If $K|\eta|\to\infty$, every fixed nonzero Fourier mode tends to zero since its geometric denominator is of order $|\eta|$. Otherwise pass to a limit $K\eta\to c$. For $c=0$ the mean tends to $1/4$. For $c\ne0$ it tends by Riemann summation to the average on the interval joining $3/4$ and $3/4+c$. The finitely many discontinuities can be surrounded by intervals of arbitrarily small total length.

These interval averages are at most $3/4$. Remove any full periods, each of mean $1/2$. Going left the first segment of length at most $3/4$ has mean at most $5/8$ and the remainder of length at most $1/4$ has values at most $1/4$. Going right an initial segment up to one has values at most $1/4$. If it crosses one, the integral deficit from $3/4$ over that first quarter is $5/32$, while the positive part of $e-3/4$ over an entire period integrates to only $1/32$.

These cases prove the uniform upper limit. For the lower bound let $u$ decrease to zero through positive values at each fixed $N$. Each complete block contributes exactly one zero phase. Hence the supremum is at least $K/N$, proving the limit.

## Eventual exact discrepancy

In fact, for all sufficiently large $N$ the strict distribution function satisfies
$$
\sup_{0\le u\le1}|F_N(u)-u|=\frac{K+\mathbf1_{\{J>0\}}}{N}.
$$
No positive threshold attains the supremum for such $N$. The threshold tends to zero from the right. The limiting argument here gives no numerical onset. The next proof covers all sample sizes directly.

**Proof.** The numerator counts the zero phases, one in each block that has started. This proves the lower bound. Suppose along an unbounded sequence positive thresholds give at least this absolute discrepancy. The preceding limit forces their scaled absolute discrepancies to tend to one. The discrepancy must eventually be positive, since the lower side of the block formula is at least $-1/4+O(K^{-1})$ on that scale.

Take a subsequential limit $v$ of the thresholds. Irrational $2v$ gives an upper limit at most $3/4$. A denominator of at least three gives at most $1/4+2/3$. At denominator two, $v=1/4$ or $3/4$ and the bound improves to $3/16+3/4$. At $v=1/2$ all the rounding means in the preceding proof are strictly less than $3/4$ after a further subsequence. In particular a rightward interval crossing one has a strict integral loss since $5/32>1/32$. This excludes every interior limit.

At either endpoint set $\eta=2(u-v)$. If $K|\eta|$ tends to infinity the same geometric sums give mean $1/2$. If $K\eta$ tends to a finite nonzero limit, Riemann summation gives an average of the rounding function over a positive length starting at an integer, again strictly less than one. Hence $K|\eta|\to0$. At $v=1$ the arguments approach their integers uniformly from below or at equality, so the errors tend to zero. At $v=0$ one has $0<(2K+1)u+u^2<1$ eventually. Every nonempty block therefore contributes just its zero phase. Subtracting the positive $u$ makes the discrepancy strictly smaller than the asserted lower bound. This final contradiction also rules out attainment.

## Exact discrepancy from the first sample

For the phases $\{(\sqrt{4n-3}-1)/2\}$, with $F_N$ defined by strict comparison, the formula holds for **every** $N\ge1$. More precisely, if $N=K(K+1)+J$ with $0\le J<2K+2$, then
$$
\sup_{0\le u\le1}|F_N(u)-u|=\frac{K+\mathbf1_{\{J>0\}}}{N}.
$$
The supremum is never attained. We prove this directly, including stops inside a block.

For $0<u<1$ write $t=u(1-u)$, $a_j=(2j+1)u+u^2$ and $f_j=1+a_j-\lceil a_j\rceil$. Thus $f_j$ is the residue of $a_j$ in $(0,1]$, with an integer assigned one. The complete blocks contribute
$$
K(1-t)-\sum_{j=0}^{K-1} f_j
$$
to the count minus $Nu$. This is at least $-Kt$ and less than $K$ if $K>0$. For $J>0$ the final contribution is nonnegative since $a_K\ge Ju$, and
$$
\min(J,\lceil a_K\rceil)-Ju
\le (1-u)\lceil a_K\rceil <(1-u)(a_K+1).
$$
The upper bound on the whole difference is therefore strictly below
$$
K+1+Kt-u^3-\sum_{j<K}f_j .
$$
It remains to show $\sum_{j<K}(t-f_j)\le u^3$. The empty sum is harmless.

**Descending residues.** For $u<1/2$ subtract $\delta=1-2u$ at each step, adding one whenever the result is nonpositive. Every descending run after the first starts above $1-\delta$ or at one, so its mean is at least $u\ge t$ even if truncated. The initial run starts at $f_0=u+u^2$. If it has one term this already exceeds $t$. If it has at least three terms, $u+u^2>2\delta$ implies $u>1/3$, giving mean at least $f_0/2\ge t$. For two terms use
$$
2f_0-\delta-2t+u^3=(u+1)(u^2+3u-1)>0 ,
$$
where the second factor is $f_1$ in this run. At $u=1/2$ every residue is $3/4$.

**Ascending residues.** For $u>1/2$ add $\delta=2u-1$ and wrap only when the result exceeds one. Each run followed by a wrap has last term greater than $1-\delta$, so its mean is at least $1-u\ge t$. The final run of length $h$ has deficit at most
$$
ht-\delta h(h-1)/2 .
$$
If $u^2+u\ge1$, then $\delta\ge t$ and $t\le u^3$. The displayed bound is maximized at $h=1$ among positive integers, allowing a tie.

Otherwise $u^2+u<1$. The first term exceeds $3/4$ and the initial run has surplus at least $1/2$ per term. If there is no wrap the result follows. If there is a wrap its length is at least $(1-u-u^2)/\delta$. For the final run use the maximum over real lengths,
$$
\frac{(t+\delta/2)^2}{2\delta}\le \frac{(1+2\delta)^2}{32\delta}.
$$
When $\delta\ge1/6$ the latter is at most $1/3$ since $\delta<1/2$ and the bound decreases up to $1/2$. The initial surplus suffices. When $0<\delta<1/6$, subtract this upper bound from the sum of the initial surplus and $u^3$, using $u^3\ge1/8$. The result is at least
$$
\frac{1-u-u^2}{2\delta}+\frac18-\frac{(1+2\delta)^2}{32\delta}
=\frac{3-16\delta-8\delta^2}{32\delta}>0 .
$$
This proves the required estimate.

At the two endpoints the discrepancy is zero. At a threshold tending to zero from above, exactly one zero phase per started block contributes eventually. This proves the formula and nonattainment. The calculation determines the distributional error of the phase in the lower bound. It makes no claim that a geometric cover attains that bound.

## The leading fractional cost of reversed simplex covers

Let $\Delta$ be the simplex $x_i\ge0$, $\sum_{i=1}^n x_i=1$, with $n=d+1$. Fix $0<R\le1$. Write $W_d(R)$ for the infimum of the sum of scales in a finite cover by translates of $-r\Delta$ with $0<r\le R$. Write $W_d^*(R)$ for the fractional infimum, where the cost is the integral of $r$ against a positive measure on copies and the mass covering each point is at least one. The conclusions are the same with the strict cap $r<R$, or with the fractional infimum restricted to finite weighted covers.

**Theorem.** For each fixed $R$, as $d$ tends to infinity,
$$
W_d^*(R)=(1+o(1))R(1+1/R)^d,\qquad
\lim_{d\to\infty}W_d(R)^{1/d}=1+1/R.
$$
In particular the fractional cost at cap one is asymptotic to $2^d$. The expansion and discrepancy estimates above describe a different lower bound. They do not give the leading asymptotic of the optimum. The result here uses points on many different faces. It leaves the cost at individual dimensions and the leading factor for ordinary covers undetermined.

### Upper bounds

We include the volume and discretization arguments for completeness. The ordinary upper rate also follows from the general covering estimate of [Rogers and Zong](https://doi.org/10.1112/S0025579300012079). A copy meeting $\Delta$ has a vector $a\ge0$ with $\sum_i a_i=1+r$ and covers exactly those $x$ with $x_i\le a_i$ for all $i$. Choose $a$ uniformly in $(1+r)\Delta$. The probability of covering a given $x$ is $(r/(1+r))^d$, by translation and scaling. This gives the fractional upper bound by taking $r$ up to $R$.

For a finite version round every coordinate of $x$ upwards to a multiple of $1/m$. There are at most $(m+1)^n$ rounded points. Each has coordinate sum at most $1+n/m$, and the probability that $a$ dominates it is at least
$$
p_m=\left(\frac{r-n/m}{1+r}\right)^d\qquad (n/m<r).
$$
For fixed $n,m$ and $0<\epsilon<p_m$, sufficiently many independent samples can simultaneously dominate each rounded point with empirical frequency at least $p_m-\epsilon$, by the law of large numbers on a finite set. Divide the empirical measure by $p_m-\epsilon$ and take limits in $\epsilon,m,r$ in that order. For ordinary covers, $\lceil(1+n\log(m+1))/p_m\rceil$ samples suffice by the union bound. Take $m=n^3$, $r=R(1-1/n)$ for large $n$. This gives the asserted upper exponential rate.

### A measure on faces

Set
$$
p=\frac1{1+R},\qquad c_0=\frac{np}{R},\qquad
Z=\frac nR(1+1/R)^{n-1}.
$$
For a nonempty subset $I$ of size $k$, let $dx_I$ be Lebesgue measure on the corresponding face using any $k-1$ of its active coordinates. Its total mass is $1/(k-1)!$, with unit point mass at a vertex. On this face use the measure $k!R^{-k}dx_I$. The sum over all faces has mass $Z$, since
$$
\sum_{k=1}^n\binom nk k R^{-k}=Z.
$$
After normalization the random size is one plus a binomial variable with parameters $n-1,p$, and the conditional point is uniform on the chosen face.

Retain only the points satisfying
$$
\left|k/n-p\right|\le n^{-1/4},\qquad
\left|\frac1n\sum_{i\in I}e^{-c_0 x_i}-p(1-p)\right|\le n^{-1/4}. \tag{1}
$$
Denote the resulting unnormalized measure by $\nu$. It has mass $(1-o(1))Z$. Indeed $k=np+O_{\mathbb P}(\sqrt n)$, where the notation denotes boundedness in probability after division by $\sqrt n$. A uniform point on a face is obtained by normalizing $k$ independent mean-one exponentials by their sum, as follows by changing variables to the sum and proportions. That sum is $np+O_{\mathbb P}(\sqrt n)$. Replacing $c_0$ divided by the sum by $1/R$ changes the displayed average by $O_{\mathbb P}(n^{-1/2})$ by the Lipschitz bound for $e^{-t}$ on $t\ge0$. For a mean-one exponential $E$, $\mathbb E e^{-E/R}=R/(1+R)=1-p$. Conditional variance of the sample average with divisor $n$ is at most $1/n$ before normalizing the exponentials. These estimates give (1) with probability tending to one.

### An exact identity for a single copy

Fix $a$ and $r$ as above. Take independent mean-one exponentials $E_i$ and choose $c>0$ by
$$
\sum_i\min(a_i,E_i/c)=r.
$$
The sum decreases continuously from $1+r$ to zero and is strictly decreasing once below $1+r$. Put $x_i=(a_i-E_i/c)_+$ and $I=\{i:x_i>0\}$. This random point lies in the copy. For a given $I$ put
$$
h_I=r-\sum_{i\notin I}a_i=\sum_{i\in I}a_i-1 .
$$
On the event of that active set, $h_I>0$. For a measurable subset $A$ of the covered part of this face the law is
$$
\Pr(I,\ x\in A)=\frac{h_I(k-1)!}{r^k}\int_A dx_I. \tag{2}
$$
Here and below faces are taken with their relative interiors. To verify (2), set $y_i=a_i-x_i$ on $I$. Their sum is $h_I$. The substitution $E_i=cy_i$ on these coordinates has Jacobian $h_I c^{k-1}$ using the first $k-1$ values of $y_i$ and $c$. The remaining variables must exceed $ca_i$ and contribute their exponential tails. The joint density becomes $h_I c^{k-1}e^{-cr}$. Integration gives (2). Equality at a switching threshold has probability zero by conditioning on the other exponentials, or directly by this change of variables. Given $I$, the random $c$ has the gamma distribution of shape $k$ and rate $r$, independently of the proportions on that covered face. For $h_I\le0$ the geometric intersection has zero face measure for $k\ge2$. Only such dimensions occur in (1) for large $n$.

We prove uniformly over all copies with $0<r\le R$ that
$$
\nu\{x:x\le a\}\le(1+o(1))\frac{nr}{R^2}. \tag{3}
$$
First discard the faces with $0<h_I<r/16$. The covered face volume is at most $h_I^{k-1}/(k-1)!$ by using the $y_i$ coordinates. Since $k\ge n/3$ on (1) for large $n$, the total contribution divided by $nr/R^2$ is at most
$$
2^n16^{1-n/3}=o(1),
$$
using $(r/R)^{k-2}\le1$. This step controls arbitrarily small copies. For all other contributing faces use (2). After the same division the remaining mass is the expectation on the event (1) and $h_I\ge r/16$ of
$$
\frac{k}{n}\frac{r}{h_I}\left(\frac rR\right)^{k-2}. \tag{4}
$$
This integrand is at most sixteen, and tends uniformly to zero when $r/R\le1-n^{-1/4}$.

### Concentration under the covering law

Suppose $1-n^{-1/4}<r/R\le1$. On the size range in (1) the conditional gamma means $k/r$ and variances $k/r^2$ imply $c/c_0=1+o(1)$ outside events of probability $o(1)$. This assertion concerns the probability of the joint failure and the indicated size range. It does not require a lower bound on the probability of that range.

For deterministic $b\ge0$ and a mean-one exponential $E$ the identity
$$
\mathbb E\big[e^{-(b-E)}\mathbf1_{\{E<b\}}\big]=b e^{-b}
=\mathbb E\big[b\mathbf1_{\{E\ge b\}}\big]
$$
follows by integration. Apply it independently at $b_i=c_0a_i$. The difference of the two empirical averages tends to zero in probability uniformly in the $b_i$, since the second moments are bounded by one and $\sup_{b\ge0} b^2e^{-b}$ respectively.

These averages can be replaced by
$$
\frac1n\sum_{i\in I}e^{-c_0 x_i},\qquad
\frac1n\sum_{i\notin I}b_i .
$$
Indeed on $|c/c_0-1|\le\eta<1/2$ a change of indicator requires $E_i$ between $(1-\eta)b_i$ and $(1+\eta)b_i$. The expected average cost of these possible changes, with weights $1+b_i$, is at most
$$
2\eta\sup_{b\ge0}(1+b)b e^{-b/2}.
$$
On unchanged active coordinates the exponent changes by at most $2\eta E_i$ and both arguments of the decreasing exponential are nonnegative. Markov's inequality and the gamma estimate, first for fixed $\eta$ and then as $\eta$ tends to zero, justify both replacements without any independence assumption on $c$ and the indicators.

Consequently, on the retained event except for probability $o(1)$,
$$
\frac{c_0}{n}\sum_{i\notin I}a_i=p(1-p)+o(1),
\qquad h_I/r=p+o(1).
$$
More precisely the probability of the retained event intersected with any fixed positive deviation goes to zero uniformly in the copy. Thus (4) is at most $1+o(1)$ in this same sense. Its uniform bound of sixteen gives (3) by taking expectations. Finally integrate (3) against any fractional covering measure. Tonelli's theorem gives
$$
(1-o(1))Z\le(1+o(1))\frac n{R^2}W,
$$
where $W$ is its cost. Since $ZR^2/n=R(1+1/R)^d$, this proves the fractional asymptotic. Every ordinary cover is fractional, giving the remaining lower bound as well.

## Uniform bounds for moving caps

The preceding fractional asymptotic is uniform even when the cap tends to zero arbitrarily fast. Write $n=d+1$, $\delta=\sqrt{\log n/n}$ and $B=R(1+1/R)^d$. There is a numerical constant $C$ such that for all sufficiently large $n$, simultaneously for $0<R\le1$,
$$
(1-C\delta)B\le W_d^*(R)\le B,\qquad
W_d^*(R)\le W_d(R)\le Cn\log n\, B .
$$
Both statements allow a strict cap. The fractional result also holds for finite weighted covers. In particular $(W_d(R)/B)^{1/d}$ tends uniformly to one. For a moving cap the factor $R$ inside $B$ matters even after taking roots.

### Uniform concentration

We give the changes to the proof above to specify the error. Independent variables $X_i$ with $\mathbb E\exp(b|X_i|)\le M$ for fixed positive $b,M$ have centered sums of at most $n$ terms bounded by $C_1 n\delta$ except on a set of probability at most $2n^{-3}$. Here and below constants in concentration estimates may be enlarged. Indeed for sufficiently small $|t|$ the centered exponential moment is at most $\exp(C_2t^2)$, by Taylor expansion with the remainder bounded using the exponential moment. Apply the exponential Markov bound with $t$ of either sign and magnitude proportional to $\delta$. Choosing $C_1$ sufficiently large proves the assertion.

In (1) replace the two tolerances by $C_3\delta$ for a large absolute constant. Apply the estimate to the Bernoulli variables giving $k$, the exponentials on the selected face and the bounded variables $e^{-E_i/R}$, conditioning on $k$ for the last two sums. Since $p\ge1/2$, the ratio of the exponential sum to $np$ is $1+O(\delta)$ outside probability $O(n^{-3})$. To change the exponential argument by this relative factor use
$$
|e^{-a u}-e^{-u}|\le|\log a|/e\qquad(a>0,\ u\ge0),
$$
by differentiation in $\log a$. This is independent of $1/R$. Thus $\nu$ has mass at least $(1-O(n^{-3}))Z$.

The small-face estimate preceding (4) is unchanged. For $r/R\le1-\delta$, (4) is at most $16\exp(-(n/3-2)\delta)$. Otherwise, conditionally on any contributing active set in the size window, $cr$ in (2) is a sum of $k$ mean-one exponentials. Except on joint failure probability $O(n^{-3})$ we have $|c/c_0-1|\le\eta=C_4\delta$. Use the concentration estimate at the deterministic thresholds $b_i=c_0a_i$ for the two averages in the exponential identity and the indicator errors. In fact
$$
b_i\mathbf1_{\{E_i\ge b_i\}}\le E_i,\qquad
(1+b_i)\mathbf1_{\{|E_i-b_i|\le\eta b_i\}}\le1+2E_i
$$
for $\eta<1/2$. These bounds supply uniform exponential moments. The latter expectation is $O(\eta)$ by the interval estimate above. On unchanged active coordinates the total change divided by $n$ is at most $2\eta\sum E_i/n$. All these bounds use the original independent variables, without conditioning on a random threshold. Taking a union bound with the gamma failure, the retained event therefore gives
$$
h_I/r=1-\frac R{pr}\big(p(1-p)+O(\delta)\big)=p+O(\delta)
$$
except with probability $O(n^{-3})$. Equation (4) is at most $1+O(\delta)$ there and always at most sixteen on the part under consideration. This proves (3) with relative error $O(\delta)$. Integration gives the asserted lower bound. The preceding fractional upper proof works for each $n,R$ without an error.

### Repairing a finite random cover

Here is a direct proof of the ordinary estimate. Take $r=R(1-1/n)$ and $m=\lceil n^2/r\rceil$. The upper rounding of the first $d$ coordinates has at most $(m+1)^d$ possibilities. Given those coordinates the total rounded sum is a multiple of $1/m$ in $[1,1+n/m]$. Thus there are at most $N=(n+1)(m+1)^d$ relevant grid points. Write $p_m$ as in the upper bound above. We have
$$
p_m^{-1}\le C_5(1+1/R)^d,\qquad Np_m\le(n+1)(n^2+2)^d.
$$
The first uses $1-n/(mr)\ge1-1/n$ and $(1-1/n)^{-2d}\le e^2$. Draw $\lceil\log(1+Np_m)/p_m\rceil$ independent centers. The expected number of missed grid points is at most $N/(1+Np_m)\le1/p_m$. Cover each missed point by extending its coordinates to sum $1+r$, possible because $n/m<r$. Some realization has cost at most the resulting expected bound. Since $\log(1+Np_m)=O(n\log n)$ independently of $R$, the proof is complete.

## A fractional error of order one over the dimension

**Theorem.** With an absolute constant $C$, uniformly for $0<R\le1$ and all sufficiently large $n=d+1$,
$$
(1-C/n)R(1+1/R)^d\ \le\ W_d^*(R)\ \le\ R(1+1/R)^d .
$$
This also holds for the strict cap and for the finite fractional infimum. We give a different choice of density. The point is to account for the changes of the active set in (2).

### The weight and its total mass

On each face of size $k\ge n/3$ multiply the measure $k!R^{-k}dx_I$ by
$$
w(x)=\frac nk\left(1-\frac1k\sum_{i\in I}(1+x_i/R)^{-k}\right)
$$
and put zero weight on smaller faces. For a uniform point on this face each summand has expectation
$$
(k-1)\int_0^1(1-y)^{k-2}(1+y/R)^{-k}\,dy=\frac{R}{1+R}.
$$
Use $(1-y)/(1+y/R)$ as the new variable. Thus the expected multiplier is $np/k$. Since the original size has law $1+\operatorname{Bin}(n-1,p)$, the new mass divided by $Z$ is exactly
$\Pr\{\operatorname{Bin}(n,p)\ge n/3\}$. The deficit is exponentially small uniformly in $p\ge1/2$, for instance by applying Markov's inequality to $2^{-X}$ for $X$ with that binomial law.

### A bounded multiplier for the covering law

Fix a copy of scale $0<r\le R$. Use (2), writing $h=h_I$, and set
$$
A=\sum_{i\in I} e^{-cx_i},\quad b_i=c a_i,\quad
g_0=\frac{r}{\max(h,r/16)\max(k,n/3)},\quad
g=g_0\min(6cr/n,1).
$$
Now the $b_i$ vary with the exponential observations. In the normalization of (3) the part with $h<r/16$ is exponentially small by the volume argument there, since $0\le w\le3$. On $k\ge n/3$, $h\ge r/16$ the product $w$ times (4) is at most
$$
\frac r{kh}\left(k-\sum_{i\in I}(1+x_i/r)^{-k}\right).
$$
This uses $r\le R$ in both the power and the summands. Conditional on $I,x$, $cr$ has the gamma law of shape $k$ and rate one, so the last display is the conditional expectation of $g_0(k-A)$. Replacing $g_0$ by $g$ costs exponentially little on this event. Indeed $g_0 k\le16$ and $\Pr(cr<n/6\mid I,x)\le e^{n/6}2^{-k}$. Since $k-A\ge0$, we can now include all other active sets and all $h>0$ in the expectation.

Define
$$
F_i=e^{E_i-b_i}\mathbf1_{\{E_i<b_i\}}
-b_i\mathbf1_{\{E_i\ge b_i\}} .
$$
Then $\sum_i F_i=A-c(r-h)$. We claim
$$
\mathbb E[g(k-A)]\le 1-\sum_i\mathbb E[gF_i].
$$
Given $I$, write $S=cr$, $\lambda=1-h/r$ and $l(S)=\min(6S/n,1)$. The covariance of $S$ and $l(S)$ is nonnegative, as is seen by taking two independent copies and multiplying their differences. Thus
$$
\mathbb E[g(k-c(r-h))\mid I]
=g_0\mathbb E[l(S)(k-\lambda S)\mid I]
\le g_0 k(1-\lambda)\mathbb E[l(S)\mid I]\le1 .
$$
This proves the claim at every size using the identity for the sum of the $F_i$.

### Integration at switching points

We show $\sum_i\mathbb E[gF_i]\ge-C/n$. Fix the other exponential variables and vary $u=E_i>0$. Away from changes of the active set the function $c$ is constant when $i$ is inactive and has derivative $1/h$ when $i$ is active, by $ch=\sum_{j\in I} E_j$. It is continuous and nondecreasing by the defining equation $\sum_j\min(E_j/c,a_j)=r$.

For $a_i>0$, index $i$ is inactive precisely when the equation on the remaining indices with right side $r-a_i$ admits a positive solution $c_*$ with $u\ge c_*a_i$. This follows by substitution and uniqueness. If $a_i\ge r$, such a solution is impossible. If it exists with $a_i>0$, there is just one switch of $i$, from active to inactive. Every other index can switch only from inactive to active because $c$ is nondecreasing. There are finitely many intervals. A zero capacity contributes nothing to $F_i$.

Use the continuous function
$$
f(u,b)=\min(u,b)\exp(-(b-u)_+).
$$
For fixed $b$ its partial derivative in $u$ minus $f$ equals the expression defining $F_i$ away from $u=b$. On active intervals $\partial_b f=-f$ and $b_i'=a_i/h\ge0$. On inactive intervals $b_i'=0$. Integration by parts with density $e^{-u}$ on each interval therefore gives
$$
\mathbb E[g F_i\mid E_{-i}]
\ge-\int_0^\infty e^{-u} f(u,b_i) g'(u)\,du
-\sum_{v>0} e^{-v}f(v,b_i(v))\big(g(v+)-g(v-)\big),
$$
where the derivative is on the smooth pieces and the sum is over switches. The endpoints contribute zero since $f\le u$ and $g\le48/n$. The omitted integral of $-g\partial_b f\, b_i'$ is nonnegative.

For the integral, at a common sample sum over $i$ the contributions with the corresponding partial derivatives. Only active indices with $cr<n/6$ can contribute. Their sum before expectation is at most
$$
g_0\frac{6r}{nh}\sum_{i\in I} E_i
=g_0\frac{6cr}{n}\le 48/n .
$$
When an index other than $i$ becomes active, $h$ and $k$ increase and $g$ cannot jump upwards. When $i$ leaves at $v=c_*a_i$, the drop of $k$ by one changes the reciprocal of the truncated size by at most $9/n^2$. The drop of $h$ by $a_i$ changes $r/\max(h,r/16)$ by at most $256a_i/r$. Hence the positive jump of $g$ is bounded by
$$
144/n^2+(768/n)(a_i/r)\min(6c_*r/n,1)
\le (144+4608v)/n^2 .
$$
Any simultaneous entries only reduce that increase. As $f(v,v)=v$, the conditional cost is at most $\sup_{v\ge0}e^{-v}v(144+4608v)/n^2$. Summing over the $n$ indices proves the claim. All estimates are independent of the copy.

The mass inside every copy is now at most $(1+O(1/n))nr/R^2$. Integrate against a fractional cover and use $ZR^2/n=R(1+1/R)^d$. This proves the lower bound. The upper bound follows from the same finite approximation as before.

## An alternative estimate by a linear weight

This independent argument gives a weaker rate without integration by parts. In the uniform fractional estimate one may use $n^{-1/2}$ in place of $\sqrt{\log n/n}$. This holds also for the strict cap and the finite fractional infimum. We keep $B=R(1+1/R)^d$ and the ordinary estimate above.

Use the same measure on all nonempty faces, multiplying its density on each relative interior by
$$
w=\mathbf1_{\{k\ge n/3\}}(1-MD)_+,\qquad
D=|k/n-p|+\left|n^{-1}\sum_{i\in I}e^{-c_0 x_i}-p(1-p)\right|.
$$
Here $M$ is an absolute constant to be chosen. Under the normalized original face law, $\mathbb E D=O(n^{-1/2})$. In fact the binomial size gives this bound on the first term, and the sum $S$ of the $k$ exponentials has $\mathbb E|S/(np)-1|=O(n^{-1/2})$ by its conditional moments. Where this deviation is at most one half the logarithmic estimate above permits replacing the arguments by $E_i/R$ with error bounded by twice the deviation. The complement has probability $O(n^{-1/2})$. The new summands are bounded, independent given $k$, with mean $1-p$. The mass retained is therefore at least $(1-O_M(n^{-1/2}))Z$, since $p\ge1/2$.

### Uniform control of a random threshold

Now take the covering law (2) for any one copy. For its deterministic $b_i=c_0a_i$ put
$$
U(s)=n^{-1}\sum_i(1+b_i)\mathbf1_{\{|E_i-b_i|\le s b_i\}} .
$$
There is a nonnegative random variable $T$ with $\mathbb E T=O(n^{-1/2})$ such that, simultaneously for $0\le s\le1/2$,
$$
U(s)\le C s+T .
$$
Indeed the first and second moments of each summand before division by $n$ are at most a constant times $s$, by bounding the probability by $2sb_i e^{-b_i/2}$. Independence gives standard deviation at most $C\sqrt{s/n}$ for the average. Use
$$
T=\sum_{j\ge1}|U(2^{-j})-\mathbb E U(2^{-j})|.
$$
The series of expected values converges with the stated bound. Round $s>0$ upwards to the next such grid value and use monotonicity. The assertion at zero follows by a limit.

### Estimating the cost of a copy

The small-face contribution with $h_I<r/16$ remains exponentially small in the normalization of (3). For $r/R\le1-n^{-1/2}$ the remaining contribution is also $O(n^{-1/2})$ by (4). Otherwise put
$$
T_1=|cr-k|/n,\qquad \eta=|c/c_0-1|.
$$
The conditional gamma law gives $\mathbb E T_1\le n^{-1/2}$ and
$\eta\le C(D+T_1+n^{-1/2})$ by $p\ge1/2$. On $w>0$, take $M$ sufficiently large. Then $\eta>1/2$ on this event has probability $O(n^{-1/2})$ by Markov's inequality. There use the bound sixteen.

On the remaining event the difference of the two empirical averages at deterministic thresholds in the exponential identity above has expected absolute value at most $C/\sqrt n$ before restriction. The errors in passing to the random active set sum to at most
$$
U(\eta)+2\eta n^{-1}\sum_i E_i
\le C\eta+T+\left|n^{-1}\sum_i E_i-1\right|.
$$
This bound does not condition on the threshold. Consequently on this event
$$
\left|n^{-1}\sum_{i\notin I} b_i-p(1-p)\right|\le C D+T_2
$$
where $T_2$ is nonnegative with expectation $O(n^{-1/2})$. It suffices to sum the absolute empirical difference, the last two random errors, and a fixed multiple of $T_1+n^{-1/2}$. All constants here are independent of $M$ once the lower requirement on $M$ holds. Since $h_I/r=1-(R/(pr))n^{-1}\sum_{i\notin I}b_i$, its distance from $p$ satisfies the same type of bound. For $h_I\ge r/16$, (4) is thus at most $1+C' D+T_3$ with $\mathbb E T_3=O(n^{-1/2})$. Taking $M\ge C'$ gives
$$
(1-MD)_+(1+C'D+T_3)\le1+T_3 .
$$
Integration as in (3) proves $W_d^*(R)\ge(1-O(n^{-1/2}))B$ with an absolute constant. The upper estimate was exact.

## Cancellation of the leading switching error

**Theorem.** With $n=d+1$ and $B=R(1+1/R)^d$, the fractional cost satisfies
$$
0\le 1-W_d^*(R)/B\le C\sqrt{\log n}/n^{3/2}
$$
for all sufficiently large $n$, uniformly in $0<R\le1$. This holds also for finite fractional covers and for strict caps. The logarithm is natural. The estimate concerns fractional covers only.

We retain the face weight $w$ and the clipped multiplier $g$ from the section on the fractional error of order one over the dimension. Two features matter. At a change of face the other coordinates have switching terms of the opposite sign. After retaining those terms, a positive integral on the open faces cancels the leading boundary contribution.

### A restriction on the dual measure

Put $\eta=\sqrt{\log n/n}$, $p=1/(1+R)$, $c_0=np/R$. Retain only faces and points satisfying
$$
\left|k/n-p\right|\le C_0\eta,\qquad
\left|n^{-1}\sum_{i\in I}(c_0x_i)^j e^{-c_0x_i}
      -j!\,p^{j+1}(1-p)\right|\le C_0\eta
\quad (0\le j\le2).
$$
Here $C_0$ is a sufficiently large absolute constant. The weighted mass is still at least $(1-O(n^{-3}))Z$. Indeed under the unweighted face law the binomial size has the required concentration. Conditional on $k$, generate the point from independent mean-one exponentials by division by their sum. Except with probability $O(n^{-4})$ the sum differs from $np$ by $O(n\eta)$. Replacing $c_0x_i$ by $E_i/R$ changes each summand by $O(\eta)$ since the derivative with respect to the logarithm of its argument is bounded. The mean of $(E_i/R)^j e^{-E_i/R}$ is $j!p^j(1-p)$. Concentration of the bounded independent summands proves the claim, since $w\le3$ and smaller faces have exponentially small mass.

For clarity, the concentration estimates here and below use the following elementary rule. For at most $n$ independent variables with uniformly bounded second moments, bounded in absolute value by $O(\log^3 n)$, their sum differs from its mean by $O(n\eta)$ except on a set of probability $O(n^{-5})$. For a centered variable $X$ take $s=\eta$ or $-\eta$. The Taylor bound for $|sX|\le1$ gives $\mathbb E e^{sX}\le\exp(2s^2\mathbb E X^2)$. Multiply and apply Markov's inequality with a sufficiently large constant in the deviation. Exponentials and functions bounded by $C(1+E_i^3)$ can be truncated at $E_i=30\log n$, with the discarded probabilities and means negligible by integration. The constants are uniform also for sums with nonidentical distributions.

### Exact boundary contribution

Fix a copy and use its exponential law (2). As before $S=cr$, $b_i=ca_i$ and $A=\sum_{i\in I}e^{-cx_i}$. Put
$$
H=ch=\sum_{i\in I}E_i,\quad
M_l=\sum_{i\notin I}b_i^l,\qquad
N_{jl}=\sum_{i\in I}(cx_i)^j E_i^l e^{-cx_i}.
$$
Zero powers have value one. In particular $S=H+M_1$ and $A=N_{00}$. For an inactive $j$ let $\Delta_j$ be $g$ at $(k,h,c)$ minus $g$ at $(k+1,h+a_j,c)$, so $\Delta_j\ge0$. Define
$$
P=\frac gH(N_{11}+N_{02}),\quad
D=\left(1-\frac{N_{01}}H\right)\sum_{j\notin I}b_j\Delta_j,\quad
U=g_0\frac{6r}{nh}\mathbf1_{\{S<n/6\}}N_{01}.
$$
All three quantities are nonnegative. Integration by parts gives
$$
\sum_i\mathbb E[gF_i]=\mathbb E[P-D-U].
$$

Here are the details for the switching term. On open intervals $-\partial_b f\,b_i'$ contributes $g E_i e^{-cx_i}a_i/h$ when $i$ is active, giving $P$ after summation. The derivative of the cutoff gives $-U$. At a boundary where $j$ leaves, parametrize by all variables except $E_j$. The graph is $E_j=v=a_j c_*$, where the equation for the remaining variables has right side $r-a_j$. As in the preceding proof we need consider only $0<a_j<r$. On each piece with fixed remaining active set the derivatives of $v$ are $a_j/h$ on that set and zero elsewhere, with $h$ taken on the inactive side for $j$. The jump of $g$ for increasing $E_j$ is $\Delta_j$. For each other active variable increasing through this graph it is $-\Delta_j$, and converting its boundary integral to the same parameters multiplies by $a_j/h$. Indeed on a piece with positive slope the substitution of $E_j=v$ for that variable has exactly this Jacobian. Pieces with zero slope contribute nothing in that direction. Distinct switches coincide only on lower-dimensional boundaries, as on the inactive side their independent threshold coordinates are fixed by the other active variables. Zero capacities can be omitted.

Thus the net cost at the graph is $\Delta_j$ times
$$
v-\frac{a_j}h\sum_{i\in I} E_i e^{-cx_i}
=v(1-N_{01}/H).
$$
The factor from the exponential density in the missing coordinate is $e^{-v}$. All remaining quantities are constant as $E_j$ ranges from $v$ to infinity, and the integral of the density there is exactly $e^{-v}$. This converts the graph contribution into the inactive expectation defining $D$. This argument also justifies the sign. Integrability follows from $N_{01}\le H$, $g\le48/n$, $b_j\le E_j$ on inactive coordinates and $P\le g\max_i b_i$ for the fixed copy, with $c\le\sum E_i/r$.

### Uniform concentration for the moving threshold

The mass covered, divided by $nr/R^2$, is exponentially small in $n$ on $h<r/16$ by the volume estimate following (3). For $r/R<1-\eta$ the rest is $O(n^{-4})$ by (4), since $k\ge n/3$. Assume $r/R\ge1-\eta$. On the retained points, except on an event of covering probability $O(n^{-4})$, we have
$$
S=np+O(n\eta),\qquad c/c_0=1+O(\eta).
$$
Indeed conditional on $I,x$, $S$ is a sum of $k$ mean-one exponentials. All probability statements concerning the retained points bound the probability of the intersection with an exception, without dividing by the chance of retention.

For $j,l\ge0$, $j+l\le2$, the following estimates hold on this event with a further exception of probability $O(n^{-4})$:
$$
N_{jl}=\frac{j!\,l!}{(j+l+1)!}\,M_{j+l+1}+O(n\eta).
$$
First replace $c$ by $c_0$ everywhere in these sums, including the active set, defined now by $E_i<c_0 a_i$. With $b=c_0 a_i$ the two expectations per index are related by
$$
\int_0^b(b-u)^j u^l e^{-b}\,du
=\frac{j!\,l!}{(j+l+1)!}b^{j+l+1}e^{-b}.
$$
The sums concentrate by the elementary rule, since an inactive power is bounded by the same power of $E_i$ and the active summand is bounded by a constant times $1+E_i^2$.

For a relative change at most $K\eta$ of the threshold, a switch requires $|E_i-b|\le K\eta b$. On this band the change is bounded by $C(1+E_i^3)$. The mean of this bound restricted to the band is $O_K(\eta)$ uniformly in $b$, by bounding the probability by $2K\eta b e^{-b/2}$ and the polynomial by $C'(1+b^3)$. The sum on all bands is $O_K(n\eta)$ by the same concentration rule. Elsewhere the derivatives with respect to the logarithm of the threshold are bounded by $C(1+E_i^3)$. For the active term use $b_i=(b_i-E_i)+E_i$ and boundedness of a polynomial times a decaying exponential on the positive axis. The sum of the derivative bounds is $O(n)$ with the required probability. These estimates are simultaneous in the indicated interval of thresholds. This avoids conditioning independent summands on a value of the moving threshold.

Call the retained event with these estimates the good event. There, by the defining restrictions on the points, changing $c_0 x_i$ to $cx_i$ also gives
$$
\begin{aligned}
M_1&=np(1-p)+O(n\eta),&
M_2&=2np^2(1-p)+O(n\eta),\\
M_3&=6np^3(1-p)+O(n\eta),&
H&=np^2+O(n\eta),\\
N_{01}&=M_2/2+O(n\eta),&
N_{11}+N_{02}&=M_3/2+O(n\eta).
\end{aligned}
$$
In particular $h/r=H/S=p+O(\eta)$. No estimate requires division by $1-p$.

### Cancellation and the exceptional event

On the good event none of the cutoffs in $g$ is active and $U=0$. Hence
$$
\frac Pg=3p(1-p)+O(\eta),\qquad
\frac{\Delta_j}g=1-\frac1{(1+1/k)(1+b_j/H)} .
$$
The last expression differs from $1/k+b_j/H$ by at most $(1/k+b_j/H)^2$. Thus
$$
\sum_{j\notin I} b_j\Delta_j/g
=M_1/k+M_2/H+O(1/n)=3(1-p)+O(\eta)
$$
using the three moment bounds. Since $1-N_{01}/H=p+O(\eta)$, this proves $D-P=O(\eta/n)$ there.

Write $L$ for the normalized covered mass of the restricted measure. We may suppose $L>1$. On the good event its integrand in (4) multiplied by $w$ is at most $1+O(\eta)$. To verify this, drop $(r/R)^{k-2}$ and replace $(1+x_i/R)^{-k}$ by $e^{-cx_i}$ with uniform error $O(\eta)$. In fact $cR/k=1+O(\eta)$ and $(1+v/k)^{-k}-e^{-v}=O(1/k)$ for $v\ge0$. For $v\le k$ use $v-v^2/(2k)\le k\log(1+v/k)\le v$ and for $v>k$ use $2^{-k}$. Now $(r/h)(1-A/k)=1+O(\eta)$. Outside the good event retained points with $h\ge r/16$ have bounded integrand and exceptional probability $O(n^{-4})$. The small-$h$ contribution was estimated by volume. Thus $L>1$ implies the good event has probability at least $1-O(\eta)$ under the full covering law.

Finally the jump estimate from that integration by parts gives everywhere
$$
0\le D\le n^{-2}\sum_i(144E_i+4608 E_i^2),\qquad 0\le U\le48/n .
$$
The sum is $O(n)$ outside a set of probability $O(n^{-5})$ by truncation and concentration. On this last set use Cauchy-Schwarz and its second moment $O(n^2)$. It follows that $\mathbb E[D+U-P]\le O(\eta/n)$ since $P\ge0$. The upper estimate by $\mathbb E[g(k-A)]$ still holds for the restricted measure, as the discarded integrand was nonnegative. The integration identity and the same conditional covariance bound now give $L\le1+O(\eta/n)$. Integrating against a fractional cover proves the theorem. This leaves open both the exact fractional cost and the optimal leading factor for ordinary covers.

## A second-order uniform relative error

**Theorem.** For $n=d+1$ and $B=R(1+1/R)^d$ the fractional cost satisfies
$$
0\le 1-W_d^*(R)/B\le C/n^2
$$
for sufficiently large $n$, uniformly over $0<R\le1$. This includes the finite fractional infimum and the strict cap. We prove a bound on the error, without asserting a sharp second coefficient.

We use the switching identity of the preceding section. Two additional steps are needed. First one can compare active moments to inactive moments in expectation to order $1/n$ after normalization. Then a signed correction of mean $O(1/n)$ can be used in the multiplier. It is the resulting density that must be nonnegative.

### The correction

Use the same retained points as in the cancellation proof. Keep $p=1/(1+R)$, $c_0=np/R$ and write
$$
u=k/n,\quad s=S/n,\qquad
T_j(v)=n^{-1}\sum_{i\in I}(v x_i)^j e^{-v x_i},\quad 0\le j\le2 .
$$
Write $T(v)$ for the triple of these statistics. Define
$$
\begin{aligned}
h'&=s-m,\\
F(u,s,m,l,z,v)
 &=\frac{s}{u h'}\left[
  (1-z/h')\left(\frac m u+\frac l{h'}\right)-\frac v{h'}\right],\\
f(u,s,T)&=F(u,s,T_0,2T_1,T_1,3T_2/2),\\
\psi(I,x)&=f(u,u,T(k/R)).
\end{aligned}
$$
Throughout, rational functions used on random arguments can be cut off smoothly outside a fixed neighborhood of their target values. More precisely, keep the formulas where $u\ge 2/5$, $h'\ge1/6$ and the absolute values of the arguments are at most four. Use bounded smooth extensions with bounded first two derivatives on the full space by truncating the arguments beyond this box and keeping both denominators bounded away from zero. For $f$ use the corresponding extension of $F$. All target values lie strictly inside these bounds, uniformly even as $p$ tends to one.

Use weight $w(1-\psi/n)$ on retained points and zero elsewhere, where $w$ is the weight from the order $1/n$ proof. It is nonnegative for large $n$. At $u=s=p$ and $T_j=j!p^{j+1}(1-p)$, the bracket in $F$ vanishes. Under the original face law $\mathbb E[w\psi]=O(1/n)$. Here are details to justify this uniform estimate.

Conditional on $k\ge n/3$, generate the face by normalizing $k$ independent standard exponentials $E_i$. For $T_j(k/R)$ one replaces $E_i/R$ by $kE_i/(R\sum E_i)$. The function $y^j e^{-y}$ has bounded first and second derivatives with respect to the logarithm of its argument. Taylor expansion in $\sum E_i/k$ about one, on $[1/2,2]$, gives expected error $O(1/k)$ and mean square error $O(1/k)$ for the average. Indeed the linear coefficient has variance $O(1/k)$ as an average of bounded independent variables and the displacement is centered with variance $1/k$. The excluded probability is exponentially small by the exponential moment bounds. The same argument includes $j=0$. Thus each statistic differs from its target by $O(1/n)$ in signed mean and $O(1/n)$ in mean square, since the average before the replacement has mean $j!p^j(1-p)$, the normalization contributes $k/n$, and $\mathbb E u=p+O(1/n)$ with variance $O(1/n)$. The same estimates give $\mathbb E(w-1)^2=O(1/n)$, using the uniform $O(1/k)$ approximation to the reciprocal power established above and $w=u^{-1}(1-T_0(k/R)/u)+O(1/k)$. Smaller faces have exponentially small probability. Taylor expansion of $f$ and Cauchy-Schwarz now prove the estimate for $w\psi$. Discarding the other points costs $O(n^{-3})$ in normalized mass. The corrected total is therefore at least $(1-O(n^{-2}))Z$.

### Locating a copy that requires a bound

It suffices to treat a copy whose corrected mass in units of $nr/R^2$ exceeds one. The small-$h$ bound and (4), with bounded weights and $k\ge n/3$, then force $1-r/R=O(1/n)$, by the factor $(r/R)^{k-2}$. Under the full covering law the retained event with $h\ge r/16$ has probability bounded below by a positive constant, since the remaining integrand is bounded. All expectations below refer to this full covering law, including points outside the retained set.

For a deterministic threshold $v$ let $S(v)=\sum_i\min(E_i,v a_i)$, $H(v)=\sum_{E_i<v a_i} E_i$, and define all the active and inactive sums at this threshold by using $v a_i-E_i$ for $c x_i$ on active indices. In particular $S(c)=cr$. Let $c_*$ be the unique positive solution of
$$
\mathbb E S(c_*)=r c_* .
$$
Indeed $\mathbb E S(v)=\sum_i(1-e^{-v a_i})$, and the quotient by $v$ decreases from $\sum_i a_i>r$ to zero. We show that $c_*/c_0=1+O(\eta)$ with $\eta=\sqrt{\log n/n}$ and that the deterministic means at $c_*$ of
$$
\mathcal V=(u,s,M_1/n,M_2/n,N_{01}/n,(N_{11}+N_{02})/n,T(c))
$$
are within $O(\eta)$ of
$$
(p,p,p(1-p),2p^2(1-p),p^2(1-p),3p^3(1-p),
                 (j!p^{j+1}(1-p))_{j=0}^2).
$$
Here at a fixed threshold $s$ means $S(v)/n$, and $T$ uses the active prescription just given.

To see this, take the intersection of the retained event above with the high probability comparisons of the preceding proof, also imposing concentration of the fixed-$c_0$ sums. This intersection is nonempty. The threshold band and derivative estimates there imply the claimed proximity of the means at $c_0$. In particular $\mathbb E H(c_0)/n=p^2+O(\eta)$ and $|\mathbb E S(c_0)-r c_0|=O(n\eta)$. The logarithmic derivative of $\mathbb E S(v)/v$ is understood here as the derivative with respect to $\log v$ and equals $-\mathbb E H(v)/v$. Throughout $[c_0/2,2c_0]$ its magnitude is bounded below by a positive constant times $n/c_0$, since $\int_0^{b/2} t e^{-t}\,dt\ge\frac14\int_0^b t e^{-t}\,dt$. This locates the root. The same band bounds in mean give the assertion at $c_*$.

### Second moments and signed errors

Each coordinate of $\mathcal V$ at $c$ differs from its fixed-$c_*$ mean by $O(1/n)$ in mean square. We include details because merely integrating a high probability estimate could lose a logarithm. With probability $1-O(n^{-6})$, $H(c_*/2)$ is bounded below by a positive constant times $n$, and $|S(c_*)-r c_*|=O(n\eta)$. The concentration rule above allows any fixed polynomial tail by increasing its constants. Now $S(v)/v$ is continuous and has derivative $-H(v)/v$ with respect to $\log v$ off its switches. Consequently $c\in[c_*/2,2c_*]$ and
$$
|\log(c/c_*)|\le C|S(c_*)-r c_*|/n
$$
on this event. The right side has eighth moment $O(n^{-4})$ by independence, centering and bounded eighth moments, since a term in the expansion with an index occurring once vanishes. This controls the smooth parts of changes in $\mathcal V$ by the derivative bounds of the preceding proof and Cauchy-Schwarz.

For switches use the bands $|\log(E_i/(c_*a_i))|\le t$ omitting zero capacities. For $n^{-1/2}\le t\le 2$, the sum of $(1+E_i^3)$ over these bands, divided by $n$ with zero contributions off the bands, has fourth moment $O(t^4)$. Each of its unnormalized summands has moments of orders one to four bounded by $C t$ by integration. Expand the fourth power and group by the number of distinct indices. For a displacement at most $1/\sqrt n$ use the first band. For a displacement between $t/2$ and $t$ with $t=2^j/\sqrt n$, $j\ge1$, Cauchy-Schwarz bounds the mean square contribution by $O(t^2)(\sqrt n t)^{-4}$. Summing gives $O(1/n)$. On the exceptional event use the bounded fourth moments of all the averages, from the pointwise bounds by polynomials in $E_i$. At the deterministic threshold independence supplies variance $O(1/n)$. This proves the mean square claim.

In addition, in signed expectation we have
$$
\mathbb E\left(N_{jl}-\frac{j!l!}{(j+l+1)!}M_{j+l+1}\right)=O(1),
\qquad j+l\le2 .
$$
For each index with $0<a_i<r$ use the independent threshold $c_i$ solving the equation on the other indices with right side $r-a_i$. As in the switching argument, the active decision at $i$ is exactly $E_i<c_i a_i$. On the inactive event $c=c_i$. At $c_i$ the displayed difference has mean zero index by index by the beta integral. For $a_i\ge r$ the index is always active and the inactive term is zero. Its active contribution is exponentially small in expectation on $c\ge c_*/2$ since $c_*r$ is of order $n$, by splitting at $E_i=c_*a_i/4$. The same estimate works for $a_i\ge r/32$ on the active event at both thresholds, since $c_i\ge c$ there.

For $0<a_i<r/32$ we may work on $c\ge c_*/2$, $c\le2c_*$ and $h\ge r/16$. These conditions fail with probability $O(n^{-6})$ by the same fixed-threshold concentration and band argument at width $C\eta$ (giving $H/n=p^2+O(\eta)$ and $S/n=p+O(\eta)$). On the active event
$$
0\le c_i-c\le c a_i/(h-a_i).
$$
Indeed the active indices at $c$ other than $i$ remain active when increasing the threshold. At $c$ the excess for the equation on those other coordinates, in the form $S_{-i}(v)-(r-a_i)v$, is $ca_i-E_i$ and the subsequent slope is at most $-(h-a_i)$. Write $b=c_*a_i$. The change in $ca_i$ is at most $C b^2/n$. When $E_i\le b/4$ the derivative of the active summand throughout this change is bounded by a polynomial in $b$ times $e^{-b/4}$. When $E_i>b/4$ it is at most $C(1+E_i^2)$ and the exponential tail gives the same uniform $O(1/n)$ bound in expectation after multiplication by the change. Zero capacities contribute nothing. All exceptional contributions sum to $O(1)$ by Cauchy-Schwarz and the polynomial envelopes. This proves the signed estimate.

### Integration of the correction

On the same high probability event the jump expansion, now retaining its actual moments, gives
$$
D-P=\frac1n F(u,s,M_1/n,M_2/n,N_{01}/n,(N_{11}+N_{02})/n)+O(n^{-2})
$$
in mean absolute error. The quadratic jump remainder is bounded after division by $g$ by a constant times $(M_1+M_2+M_3)/n^2$. The cutoff term $U$ has negligible mean. For exceptional sets use the bounds for $D,U$ and the inequality $P\le (48/n)(\max_i E_i+1)$ since $x e^{-x}\le1$.

Taylor-expand the smooth functions at the deterministic mean vector at $c_*$. The mean square estimate bounds every expected remainder by $O(1/n)$. At this center the beta identities are exact. The signed estimate bounds the expected difference of the linear terms by $O(1/n)$. Thus
$$
\mathbb E(D+U-P)=n^{-1}\mathbb E f(u,s,T(c))+O(n^{-2}).
$$
The same replacement in $g(k-A)=s(u-T_0)/(u(s-M_1/n))$ on the good region gives
$$
\mathbb E[\psi g(k-A)]
=\mathbb E\!\left[\psi\,\frac{s(u-T_0(c))}{u(s-T_0(c))}\right]+O(1/n).
$$
Here and below fractions in expectations have the same smooth cutoffs. To handle the multiplier in this replacement, its mean square deviation from a deterministic value is $O(1/n)$. Indeed $T(k/R)-T(c)$ has that mean square bound by bounded derivatives with respect to log scale, $1-r/R=O(1/n)$ and the conditional gamma law of $S$ with mean $k$ and variance $k$. We can therefore separate the deterministic part and apply Cauchy-Schwarz to the rest.

Finally, conditional on $I,x$, replace $s$ by $u$ and $c$ by $k/R$ in both expectations. Each replacement together costs $O(1/n)$ in signed mean. Taylor-expand in $S/k$ at one for $k\ge n/3$ using its conditional moments. The first two derivatives are uniformly bounded on $[1/2,2]$ and the tails are exponentially small. The change from $k/r$ to $k/R$ costs $O(1/n)$. The omitted small sizes and any departure from the uncut neighborhood at the new arguments have probability $O(1/n)$ by the mean square estimates and the fixed margin in the cutoff. The fraction now equals one, and $f$ is exactly $\psi$. Thus the two expectations agree to order $O(1/n)$.

By the conditional comparison with $g(k-A)$, multiply by the nonnegative factor $1-\psi/n$ and extend to discarded points. The covariance and switching identities bound the resulting mass in the chosen units by
$$
1+\mathbb E(D+U-P)-n^{-1}\mathbb E[\psi g(k-A)]+O(n^{-2})
\le1+O(n^{-2}).
$$
Integration against the cover proves the claimed bound. The argument uses fractional weights and gives no discrete rounding theorem.

## The effect of a small reduction in the cap

For a bounded nonnegative $h$ set $R'=R e^{-h/d}$ and $p=1/(1+R)$. Uniformly even when $R$ decreases to zero, the fractional infimum satisfies
$$
\frac{W_d^*(R')}{W_d^*(R)}
=e^{ph}\left(1+\frac{p(1-p)h^2/2-h}{d}+O(d^{-2})\right).
$$
This follows by dividing the two uniform estimates. In the logarithm of the main term the change is $-h/d+d\log(1-p+p e^{h/d})$. On a bounded interval the third derivative of the logarithm is bounded independently of $p\in[1/2,1]$. Taylor expansion and exponentiation give the formula. The same comparison applies to finite fractional infima and strict caps. It concerns the ratio of two infima and does not assume a differentiable dependence of the optimizer on the cap.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
