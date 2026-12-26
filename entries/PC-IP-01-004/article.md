# Sign changes in the alternative Birman weight

Yang-Guang Yang

## Question

For which orders, exponents and lattice sites is the alternative weight positive or larger than the classical weight?

## Result and approach

The alternative generator is $f(x)=x^{1-1/p}\prod_{i=1}^{\ell-1}(x-i)$. The admissible integers begin at $n=\ell$. For every fixed $1<p<2$ the proposed result gives
$$
\widetilde\rho_{\ell+1}^{(\ell,p)}<0\qquad\text{for all sufficiently large }\ell.
$$
At $p=16385/16384$, fixing the same offset, the checks compare each order from 1 through 358 with the classical weight and give a strictly negative value at order 359. The comparison concerns a value of the discrete function. An obstruction to a Taylor expansion would be insufficient for that conclusion. Logarithmic equidistribution holds jointly at any finite set of distinct fixed exponents in this range. Local logarithmic windows have a critical length determined by the slowest exponent. At that scale the limiting law includes a uniform segment wrapped around the circle.

## Scope and attribution

A prior counterexample addresses a series expansion. Failure of an expansion alone does not imply a negative lattice value. The order 359 is conditional on the exponent and offset.

## Arithmetic of the moving sign boundary

Fix $1<p<2$. Write $m_\ell$ for the interpolated zero in Section 52 and $N_\ell$ for the number of strictly negative integer sites. Under Sections 52 and 58 the rounding error $m_\ell-N_\ell$ is uniformly distributed on the unit interval with logarithmic weights $1/\ell$. For any interval of positive length with closure inside $(0,1)$, the ordinary lower and upper densities of the orders with error in it are zero and one.

**Proof.** The negative sites have offsets $1\le m<m_\ell$ for large $\ell$. Thus $N_\ell=\lceil m_\ell\rceil-1$, including exact integer zeros. Write $m_\ell=c(\log\ell)^a+b+o(1)$ with $c>0$ and $0<a=2-p<1$. For a nonzero integer $h$, logarithmic averaging of the corresponding exponential reduces to

$$
\frac1T\int_1^T e^{2\pi i h(c t^a+b)}\,dt,\qquad T=\log X .
$$

The discarded error averages to zero. The derivative of $e^{2\pi i h(c(\log x)^a+b)}/x$ is absolutely integrable from two onward. Integration by parts against the phase derivative bounds the displayed average by $O_h(T^{-a})$. The Fourier criterion gives uniform distribution modulo one, so integer hits have logarithmic density zero. For ordinary densities choose successive real endpoints $X$ with fractional part of $c(\log X)^a+b$ fixed strictly inside the interval, or strictly outside its closure and away from zero. On $[\epsilon X,X]$ the variation tends to zero for any fixed $0<\epsilon<1$. Taking integer parts and then sending $\epsilon$ to zero proves both density assertions.

## Joint rounding for distinct exponents

Take any finite list of distinct fixed $p_i\in(1,2)$. Use the boundary and strict negative count above separately at each exponent. Their rounding errors are jointly uniformly distributed on the unit cube under logarithmic weights. For every box with nonempty interior and closure in the open cube the ordinary lower and upper densities are zero and one. Thus coincidence with an exact lattice zero in any coordinate contributes zero logarithmic density.

**Proof.** Put $a_i=2-p_i$. Each boundary is $c_i(\log\ell)^{a_i}+b_i+o(1)$ with $c_i>0$. For a nonzero integer frequency vector $h$, the derivative of the phase $\phi(t)=2\pi\sum h_i(c_it^{a_i}+b_i)$ is asymptotic to a nonzero constant times $t^{a-1}$, where $a$ is the largest exponent with $h_i\ne0$. Its derivative is eventually monotone by the analogous expansion of $\phi''$. Integration by parts past that point gives $\int_1^T e^{i\phi(t)}dt=O_h(1+T^{1-a})$. As in the scalar case the integral differs from the logarithmic sum for the leading phases by a bounded error. The vanishing remainders have vanishing normalized contribution. Apply the multidimensional Weyl criterion. For the ordinary densities choose smaller boxes strictly inside and strictly outside the given box, both bounded away from the cube boundary. Each receives visits at arbitrarily large integer orders. On the interval from a fixed positive fraction of such an order up to the order itself every leading phase varies by $o(1)$ and the remainders are uniformly small. Sending the fraction to zero proves both density assertions. The argument uses finitely many fixed exponents and gives no uniform control as they coalesce.

## Local logarithmic windows and the critical scale

Consider the same finite list of distinct fixed exponents. Sample integers with $T\le\log\ell\le T+H$ with probabilities proportional to $1/\ell$, where $T,H\to\infty$ and $H=o(T)$. Work on the circle, so an exact integer error represents zero. Pass to any subsequence on which
$$
H T^{a_i-1}\to L_i\in[0,\infty],\qquad
c_iT^{a_i}+b_i\to\theta_i\pmod1 .
$$
The coordinates with infinite $L_i$ converge jointly to independent uniform variables. They are independent in the limit of all the other coordinates, whose joint limit is
$$
(\theta_i+a_i c_i L_i U\bmod 1)_{L_i<\infty},
\qquad U\ \text{uniform on }[0,1].
$$
At most one $L_i$ is positive and finite. In particular the slowest exponent $a_*=\min_i a_i$ gives the transition scale $T^{1-a_*}$. Above this scale the joint law is uniform. Below it the slowest coordinate is asymptotically constant along convergent subsequences. At a positive finite multiple of the transition scale, joint uniformity holds precisely when the limiting speed of the slowest coordinate is a positive integer.

**Proof.** Use any fixed integer Fourier frequency. The replacement by leading phases costs $o(1)$ uniformly on the window. The difference between logarithmic sum and integral for those phases is $O(e^{-T})$ before normalization, by bounding the derivative in the integer variable by a constant times its inverse square and including the two endpoint errors. For finite $L_i$, Taylor expansion at $T$ with $t=T+Hu$ gives a uniform remainder $O(H^2T^{a_i-2})=o(1)$. If any frequency on a fast coordinate is nonzero, the largest active exponent $a$ is fast. The first derivative of the phase in $t$ has monotone absolute value comparable to $T^{a-1}$ throughout the window. Integration by parts and division by $H$ give $O(T^{1-a}/H)=o(1)$. Otherwise integration of the limiting linear phases gives exactly the common variable $U$. Fourier uniqueness proves the assertion. A uniform segment wrapped around the circle is uniform exactly for a nonzero integral number of turns, as its first Fourier coefficient shows. For limits with atoms, the assertion concerns weak convergence on the circle.

## Correlations of the sign boundary at separated orders

There is an explicit joint law when several observations use the same exponent. Fix $p$ as above, $a=2-p$, $c>0$ and $b$ from the interpolated boundary expansion. Fix $0<\beta<1$ and real offsets $h_1,\ldots,h_m$. For $T=\log\ell$ sample the errors at the orders
$$
n_j=\lfloor\exp(T+h_jT^\beta)\rfloor .
$$
Ignore finitely many small orders. On the circle use logarithmic weights on the original index $\ell$. Put $d_k=a-k(1-\beta)$, $v_k=(h_j^k)_{j=1}^m$, with $v_0=\mathbf1$. The limiting distribution on the $m$-torus is uniform Haar measure on the translate
$$
b\mathbf1+c\sum_{d_k=0}\binom ak v_k+
\overline{\left\{\sum_{d_k>0} t_k v_k\bmod1:t_k\in\mathbb R\right\}} .
$$
All sums here use nonnegative integers $k$. For example two distinct offsets give independent uniform errors for $\beta>1-a$, a deterministic relative shift $ca(h_2-h_1)$ at $\beta=1-a$, and equal limiting errors for $\beta<1-a$. With distinct offsets the full law is independent uniform whenever $(m-1)(1-\beta)<a$, by the Vandermonde determinant. For fewer positive exponents the exact criterion is the absence of a nonzero integer vector orthogonal to every active $v_k$.

**Proof.** Replacing $\log n_j$ by $T+h_jT^\beta$ has exponentially small cost. Taylor expansion of the fixed-exponent boundary gives the vector of phases
$$
b\mathbf1+c\sum_{d_k\ge0}\binom ak v_k T^{d_k}+o(1)
$$
since the next exponent is negative. No uniformity in $p$ is needed. Against an integer frequency annihilating all positive-power directions, only the constant phase remains. Otherwise the largest surviving power is strictly between zero and one. The log-sum comparison and integration by parts in the joint rounding proof give a vanishing Fourier average. These are precisely the Fourier coefficients of the stated translated Haar measure, by invariance under each generating line. Each marginal is uniform because $d_0>0$, so threshold tests away from a set of marginal measure zero have the same limits. In particular the law gives joint frequencies of strict sign changes relative to the integer parts of the leading boundaries, without ambiguity from exact zeros.

## Joint local windows for displaced observations

The local and displaced-order laws combine without any independence assumption. Fix finitely many exponents $p_j\in(1,2)$, allowing repetitions, and take
$$
n_j(\ell)=\left\lfloor\exp(t+h_jt^{\beta_j})\right\rfloor,\qquad
t=\log\ell,\quad 0<\beta_j<1 .
$$
Expand each leading boundary $c_j(t+h_jt^{\beta_j})^{a_j}+b_j$, $a_j=2-p_j$, down to the constant term. Collect equal powers across coordinates into the vector
$$
P(t)=v_0+\sum_{0<d<1} v_d t^d .
$$
There are only finitely many nonzero terms. Use logarithmic weights on $T\le\log\ell\le T+H$ with $H\to\infty$, $H=o(T)$. Pass to a subsequence on which $P(T)\bmod1\to\theta$ and $HT^{d-1}\to L_d$ in the extended half-line for every retained positive power.

The joint circle law along this subsequence is the law of
$$
\theta+Z+U\sum_{0<L_d<\infty}dL_d v_d\pmod1.
$$
Here $U$ is uniform on $[0,1]$ and independent of $Z$, which has Haar law on the closed subgroup generated by the real lines in the directions $v_d$ with $L_d=\infty$. In particular the two marginal errors can each be uniform while their difference is still at its local transition scale.

**Proof.** The rounding conventions agree on the circle. All omitted errors are uniformly $o(1)$ on the window by the fixed-exponent expansion. For any integer character, a nonzero projection on a fast direction makes the largest surviving power fast. The derivative of the projected polynomial in real powers then has constant sign and eventually monotone magnitude comparable to $T^{d-1}$ for this largest power. The logarithmic sum comparison and integration by parts give a vanishing coefficient as in the local window proof. In every other character the fast terms vanish identically. For the remaining powers,
$$
(T+Hu)^d-T^d=dHT^{d-1}u+O((H/T)HT^{d-1})
$$
uniformly for $0\le u\le1$. The limit is precisely the corresponding Fourier coefficient of the displayed law. This proves the claim by character uniqueness.

For example use the same exponent twice with distinct offsets and common $\beta>1-a$. Put $d=a+\beta-1$. On a window $H\sim L T^{1-d}$ with $L>0$ the common leading direction is fast and the difference has limiting increment $dLca(h_2-h_1)U$ modulo one after centering. Its distribution is uniform exactly for a nonzero integral increment coefficient. Each individual coordinate is uniform regardless of that coefficient.

## Power weights up to the logarithmic transition

For the joint polynomial of phases $P$ above, sample $1\le\ell\le X$ with probability proportional to $\ell^{-1+\eta}$, where $0<\eta=\eta_X\le1$, $T=\log X$ and $\eta T\to\infty$. Pass to any subsequence with $P(T)\bmod1\to\theta$ and $T^{d-1}/\eta\to L_d$ for each positive power. Then the joint limit on the torus is
$$
\theta+Z-V\sum_{0<L_d<\infty}dL_d v_d\pmod1 ,
$$
where $Z$ is Haar on the subgroup generated by the lines with $L_d=\infty$ and $V$ is an independent exponential random variable of mean one. Thus at the critical scale a finite nonzero increment on the circle has a wrapped exponential law. Its nonzero Fourier coefficients never vanish.

**Proof.** At any character, integrate in place of summing. The error for the polynomial phases away from bounded $\ell$ is at most a constant times $1+\int_1^X u^{\eta-2}du$, by the derivative bound. For $\eta\le1/2$ this is bounded, and otherwise it is $O(1+\log X)$. Both are negligible against $(X^\eta-1)/\eta$. The true phases differ by $o(1)$ at large $\ell$ and bounded initial segments have vanishing mass.

After the change of variable $v=\eta(T-\log u)$ the density is proportional to $\exp(-v)$ on $[0,\eta T]$. Restrict first to a fixed bounded interval. For a character seeing a fast direction, the largest surviving exponent gives phase derivative in $v$ of diverging magnitude and eventually constant sign, monotone by the second derivative. Integration by parts gives a vanishing contribution. Otherwise the Taylor formula gives the stated linear displacement uniformly on the interval since $1/(\eta T)\to0$. The omitted probability has an exponentially small bound as the interval grows. This proves the formula. A nonzero scalar increment $aV$ has Fourier coefficients $(1-2\pi i k a)^{-1}$ under the positive sign convention.

For ordinary counts all $L_d$ vanish. The complete set of subsequential laws consists of the point masses on the translate by $v_0$ of the closed subgroup generated by all positive-power lines. Containment follows from the formula. For the converse the global logarithmic law has full support on that translate, so each neighborhood is visited at arbitrarily large integer endpoints. A diagonal sequence realizes each point. All statements use circle values, with no choice of side at an integer boundary.

## The logarithmic transition and its two sides

Keep the joint displaced phases with polynomial part $P(t)=v_0+\sum_{d>0}v_dt^d$ and error tending to zero. Write $G$ for the closed subgroup generated by the lines through the positive-power coefficient vectors. For power weights $\ell^{-1+\eta}$ the limiting behavior at and below the logarithmic scale is as follows. Here $\eta$ may have either sign and may depend on $X$.

If $\eta T\to a\in\mathbb R$, the pair consisting of $\log\ell/T$ and the phase on the torus converges to independent variables. The first has density proportional to $\exp(au)$ on $0\le u\le1$. The second is uniform on $v_0+G$. If $\eta=-\epsilon$ with $\epsilon\to0$ and $\epsilon T\to\infty$, replace $\log\ell/T$ by $\epsilon\log\ell$. Its limit is an exponential of mean one, again independent of the same uniform phase. In particular, approaching logarithmic weights from the summable side still permits joint uniform rounding for distinct fixed exponents. A fixed strictly negative $\eta$ instead retains an atomic law on the original discrete observations.

**Proof.** For a continuous test of the rescaled logarithm it suffices to take smooth tests on compact intervals by uniform approximation. The sum-to-integral error for a fixed Fourier character of the polynomial part times such a test is bounded independently of $X$. Indeed after discarding a fixed initial interval the derivative is bounded by a constant times $x^{-3/2}$ for large $X$, since all powers of the phase are less than one. The normalizers are asymptotic respectively to $T\int_0^1\exp(au)\,du$ and $1/\epsilon$. Both diverge, so the original phase errors have vanishing effect. In the second regime the probability of a rescaled value above $M$ is bounded by $\exp(-M)+o(1)$ by integral comparison.

On a compact interval bounded away from zero in the new variable, a character nontrivial on $G$ sees a highest power $d>0$. Its derivative has magnitude bounded below by a positive multiple of $T^d$ or $\epsilon^{-d}$, respectively, and is eventually monotone. Integration by parts kills that character against each test. The omitted interval at zero has arbitrarily small limiting mass. Characters trivial on $G$ give just their value at $v_0$ times the limiting scalar integral. This proves independence by Fourier approximation. For fixed negative $\eta$ use absolute summability directly.

## Coalescing observation offsets

The displacement parameters need not be fixed or separated. For a fixed boundary exponent $0<a<1$ and a fixed $0<\beta<1$, allow the offsets $h_j=h_j(X)$ in the displaced orders to vary in a bounded set. Use the weights $\ell^{-1+\eta}$ with $\eta T\to A\in\mathbb R$ and $T=\log X$. The following test describes the joint law along any convergent coefficient subsequence, including resonances.

Keep the finite list of powers $d_k=a-k(1-\beta)\ge0$ and set
$$
C_k(X)=c\binom ak T^{d_k}(h_j(X)^k)_j ,
$$
using the all-ones vector at $k=0$. For an integer frequency $m$, if the vector of positive-power coefficients $(m\cdot C_k)_{d_k>0}$ diverges in norm, its limiting Fourier coefficient is zero. Otherwise take a subsequence where all $m\cdot C_k$ converge to finite $L_k$, including the possible constant term. Then the limit is
$$
\exp(2\pi i b\textstyle\sum_j m_j)
\frac{\int_0^1\exp(Au+2\pi i\sum_k L_k u^{d_k})\,du}
{\int_0^1\exp(Au)\,du}.
$$
A common subsequence exists by diagonal selection over the countable frequencies. The same test with a continuous factor of $u$ describes the joint limit with $\log\ell/T$.

**Proof.** Restrict to $\epsilon\le u=\log\ell/T\le1$. The boundary expansion and binomial remainder are uniform for bounded offsets here, since the least displaced order tends to infinity and the exponent is fixed. The sum-to-integral error is uniform by the derivative estimate for bounded polynomial coefficients in the unscaled logarithm. The discarded mass is $O_A(\epsilon)$ in the limit. Finite coefficients now give the integral by uniform convergence. In the divergent case divide the positive-power vector by its norm and take a further subsequence with a unit limit. The resulting sum of distinct powers is nonconstant by linear independence, and its derivative is real analytic with only finitely many zeros on the compact interval. Remove arbitrarily short neighborhoods of those zeros. On the remainder the normalized derivatives stay away from zero and the second derivatives are bounded. Integration by parts gives decay inversely proportional to the original norm for smooth tests. Approximation handles continuous tests. Since every subsequence admits this argument, the full divergent case follows.

For example if $d_1>0$ and $h_2-h_1=L T^{-d_1}$, the common phase is uniform and independent of $u$ and the relative phase tends to $caL u^{d_1}$ modulo one. Higher displacement differences vanish because the offsets are bounded and each remaining power is smaller. Thus a collapsing offset can give a nonconstant relative law even while the two marginal laws remain uniform.

## A displacement exponent crossing a resonance

Keep $a$ fixed but let the common displacement exponent $\beta=\beta(X)$ tend to $\beta_0\in(0,1)$. There is no rate assumption. Keep the bounded moving offsets and logarithmic weights of the preceding result. For $d_k=a-k(1-\beta)$ retain just the terms whose limiting exponents $e_k=a-k(1-\beta_0)$ are nonnegative. In a fixed Fourier direction put $q_k=m\cdot C_k(X)$ using the actual exponents, including a slightly negative one if $e_k=0$.

For the possible index $k_*$ with $e_{k_*}=0$, record $q_{k_*}$ modulo one and $d_{k_*}q_{k_*}$ in the real line. For $e_k>0$ record the original $q_k$. If the vector of real entries diverges in norm the limiting coefficient vanishes. Otherwise take any subsequence on which they converge and the residue converges modulo one. In the preceding integral replace the phase sum by
$$
\sum_{e_k>0}L_k u^{e_k}+\theta+H\log u ,
$$
where $\theta$ is the limiting residue and $H$ the limit of $d_{k_*}q_{k_*}$. Omit the last two terms when there is no such index. This also describes the joint law with $u$.

**Proof.** On $[\epsilon,1]$ the discarded powers have a uniform strictly negative exponent bound starting with the first omitted term. The binomial remainder is uniform since $\beta$ stays away from one. The leading boundary error is uniform by the fixed value of $a$ and the uniform divergence of the displaced orders. The sum-to-integral estimate still applies, since on the truncated range the derivative in the unscaled logarithm is bounded uniformly. Write the nearly constant term exactly as
$$
q_{k_*}+(d_{k_*}q_{k_*})\,\frac{u^{d_{k_*}}-1}{d_{k_*}},
$$
using the logarithm at exponent zero. The last factor converges with its first two derivatives to $\log u$. The other shape functions converge with two derivatives to distinct positive powers. Their derivatives together with $1/u$ are linearly independent by multiplying by $u$ and putting $v=\log u$. Thus a unit limiting direction has nonconstant phase and the same excision and integration by parts work as before. For bounded coefficients use ordinary convergence away from zero and let $\epsilon$ tend to zero. In particular, reducing a nearly constant term modulo one without keeping its logarithmic slope could lose a nonconstant phase.

## Several displacement exponents approaching one another

Keep the boundary exponent $a$ fixed. Each displaced observation may now use its own exponent $\beta_i(X)$ with limit in $(0,1)$, with the same bounded offsets and logarithmic weights as above. In particular several exponents may approach a resonance at different rates. The following coefficient rule includes logarithmic powers of higher degree.

In a fixed Fourier direction expand each observation as above, discarding only terms with strictly negative limiting exponent. Include the constant shape $u^0$ even if its coefficient is zero. Group the resulting finite list of functions $u^d$ by their limiting exponent $e$. In each group list the actual exponents as $d_0,\ldots,d_j$, using zero first in the group with limit zero. The new basis consists of successive divided differences in the exponent.
$$
B_k(u)=[d_0,\ldots,d_k]\,u^v,\qquad 0\le k\le j .
$$
Use the continuous extension when nodes coincide. Replace each old shape at node $d_l$ by
$$
u^{d_l}=\sum_{k=0}^l B_k(u)\prod_{i<k}(d_l-d_i).
$$
This is Newton interpolation at a node, including coincident nodes by continuity. Multiply by the original coefficients and collect. Reduce only the coefficient of the actual constant modulo one.

If the norm of the remaining real coefficients tends to infinity, the Fourier integral tends to zero. Along any subsequence with finite coefficient limits and convergent constant residue, use those limits in the preceding integral with each $B_k$ replaced by
$$
u^e(\log u)^k/k! .
$$
Both statements allow a continuous test of $u$. This is a rule for subsequential laws, with no rate condition on the coalescence.

**Proof.** On $[\epsilon,1]$ the fixed finite collection of Taylor truncations has uniform remainder tending to zero. The original unscaled derivative bound is unchanged, since each displacement exponent stays in a compact subinterval of $(0,1)$. No bound on the transformed coefficients is needed in passing from sums to integrals. To see convergence of the shapes with two derivatives in $u$, integrate $u^v/\prod_{i=0}^k(v-d_i)$ on a small fixed circle about $e$ and divide by $2\pi\mathrm i$. Residues give the divided difference for distinct nodes. The integral extends to coincident nodes and converges with the stated derivatives to the Cauchy derivative formula at $e$.

With $s=\log u$ the limiting shapes are exponential polynomials. They are linearly independent on every interval. Indeed analyticity extends an identity to all real $s$, and division by the largest exponential followed by $s\to+\infty$ forces its polynomial to vanish. Repeat in decreasing order. Thus normalizing an unbounded vector and taking a unit limit cannot give a constant phase. Excision of the finitely many derivative zeros and integration by parts now give the claimed decay. Finite limits use uniform convergence. In either case the omitted mass tends to zero with $\epsilon$. The proof uses no uniform expansion as the boundary exponent itself varies.

## A uniform rate for the Fourier integral at coalescing exponents

There is a quantitative version of the divergent-coefficient conclusion on every fixed interval $I=[\epsilon,1]$, $0<\epsilon<1$. Count the actual constant once among the limiting divided-difference shapes, and let $m\ge1$ be the number of remaining shapes, with multiplicities. If the vector of their coefficients has Euclidean norm $R\ge1$, the corresponding integral against a continuously differentiable amplitude $a$ is bounded in modulus by
$$
C_I R^{-1/m}\left(\|a\|_\infty+\int_I|a'|\right).
$$
The constant can be chosen uniformly for all nodes sufficiently close to the fixed limiting groups. This applies to the truncated phase. The approximation and the missing short interval have their own errors.

**Proof.** Pass to $s=\log u$ and absorb the Jacobian in the amplitude. The limiting list including the constant consists of exponential polynomials $s^k e^{es}/k!$ with consecutive powers starting at zero in each group. If the multiplicity at $e$ is $n_e$, the product of the differential operators $(\partial_s-e)^{n_e}$ annihilates every shape. Thus the matrix of derivatives of orders zero through $m$ is invertible at every point. Otherwise uniqueness for the constant-coefficient equation with zero initial data would contradict linear independence. Expansion along the constant column gives invertibility of the remaining derivative matrix of orders one through $m$.

The contour argument for divided differences gives convergence with $m+1$ derivatives as well. By compactness, for any normalized coefficient vector at each point some derivative of order one through $m$ has modulus at least a fixed $c>0$. All these derivatives are uniformly Lipschitz. A partition of fixed sufficiently small mesh therefore gives one such derivative bounded away from zero on each piece, with the order allowed to vary by piece.

For completeness, on a piece with the first derivative bounded below in modulus, integration by parts costs $O(R^{-1})$ since the second derivative is bounded. If the derivative of order $j\ge2$ is bounded below by $c/2$ in modulus, the set where the derivative of order $j-1$ has modulus at most $\eta$ is an interval of length at most $4\eta/c$. On the two remaining intervals apply the derivative estimate of order $j-1$ with lower bound $\eta$. At order one in this induction the derivative is monotone, so integration by parts costs $O((R\eta)^{-1})$. More generally with lower bound $b$ at order $j$, the two costs are $O(\eta/b)$ and $O((R\eta)^{-1/(j-1)})$. Taking $\eta=b^{(j-1)/j}R^{-1/j}$ gives $O((Rb)^{-1/j})$. This argument holds on every subinterval. Integration against the amplitude by parts proves the stated bound. It quantifies the loss caused by coincident nodes without a lower bound on their separation.

## Optimality of the decay rate for freely chosen phases

Keep the truncated interval and the amplitude norm in the preceding estimate. Within that class neither the power of the coefficient norm nor its uniformity over the nodes permits a better exponent. This assertion allows arbitrary real coefficients. It imposes no additional conclusion on a family with coefficients prescribed by an arithmetic model.

Fix an interior logarithmic coordinate $s_0$. By the invertible derivative matrix choose a unit real vector of coefficients giving a phase $P$ with its first $m-1$ derivatives zero at $s_0$. Its derivative of order $m$ is nonzero. This works also for any one sufficiently close set of actual nodes by continuity of the determinant. On $|s-s_0|\le h$, Taylor's theorem gives $|P(s)-P(s_0)|\le C h^m$. Use a fixed nonnegative smooth function $b$ supported in $(-1,1)$ with positive integral. For a phase multiplied by $R$ take
$$
a_R(u)=u^{-1}b((\log u-s_0)/h),\qquad h=cR^{-1/m}.
$$
The norms $\|a_R\|_\infty+\int|a_R'|$ are bounded independently of $R$, by a change of variable on the derivative term. Choose $c>0$ small enough that the change of argument in the exponential, including any fixed Fourier normalization, stays below $\pi/3$. After removing the central phase the real part of the integral is at least $h\int b/2$. This proves optimality, including $m=1$, for the precise uniform estimate above.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
