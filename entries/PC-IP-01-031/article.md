# Repeated Schmidt amplitudes and equality cases

Yang-Guang Yang

## Question

How much multiplicity suffices for the sorted state to optimize the rank-eight fourth moment?

## Result and approach

Number the eight amplitudes from one in decreasing order. In addition to the case of five equal entries, the spectral conditions include a constant run in positions 1 through 4, 3 through 6 or 5 through 8. The remaining amplitudes may be distinct.
Boundary spectra can be reduced to higher multiplicities. In the interior the proof separates the four exceptional labels into configurations and checks their coefficient inequalities by rational duality. The polynomial certificates rely on the ordering inequalities imposed before the reduction. The moment error between two eligible multiplicity patterns has a quadratic estimate. Repeated-amplitude spectra can serve as anchors for a local real-order interpolation bound when their order-specific errors are known.

## Scope and attribution

The location of a repeated block in the sorted list is essential. A fourfold value at an arbitrary location with no other restriction is a different claim.

## A norm for integral moments

For integral $k\ge2$ on a qubit register of dimension $d$, put

$$
N_k(x)=\left(d^{-1}\sum_P|\langle x,Px\rangle|^{2k}\right)^{1/(4k)} .
$$

The sum ranges over Hermitian Pauli strings. This defines a norm on vectors, with $N_k(x)\le\|x\|_2$. For a proof put $R_x=(xx^*)^{\otimes k}$ and let $T$ be the uniform average of conjugation by $P^{\otimes k}$. It is a Hilbert–Schmidt orthogonal projection, since phases cancel and the conjugations form a finite group action. Therefore

$$
d^{-1}\sum_P|\langle x,Py\rangle|^{2k}
=d\,\langle T R_x,T R_y\rangle_{\rm HS}
\le N_k(x)^{2k}N_k(y)^{2k}.
$$

Expand the expectations for $x+y$ and apply the triangle inequality for the normalized list norm of order $2k$. The diagonal terms contribute $N_k(x)^2$ and $N_k(y)^2$, while each mixed term contributes at most $N_k(x)N_k(y)$. Taking square roots proves the triangle inequality. The identity Pauli gives definiteness. Homogeneity is immediate. The Euclidean bound follows from Pauli orthogonality and $|\langle x,Px\rangle|\le\|x\|_2^2$.

For fixed local dimensions let $G_k(u)$ maximize this norm over bipartite vectors with Schmidt amplitudes $|u_i|$. Equivalently take the supremum over fixed pairs of orthonormal frames of $N_k(\sum_i u_i e_i\otimes f_i)$. Hence $G_k$ is a permutation-invariant, sign-invariant norm and is bounded by the Euclidean norm. All these arguments permit unnormalized vectors.

### Testing a nearly repeated block

At order two, fix any contiguous block of a sorted unit spectrum $u$ and replace all its amplitudes by their arithmetic mean, giving $v$. This does not reverse the order. If $v$ satisfies a proved multiplicity pattern in this paper after normalization, write $C_2(v)$ for the norm of its unnormalized sorted state. Then

$$
G_2(u)\le C_2(v)+\sqrt{\sum_{i\ \mathrm{in\ block}}(u_i-\bar u)^2}.
$$

Indeed the normalized comparison passes to $v$ by homogeneity. Apply the triangle inequality to $v+(u-v)$. The arithmetic mean minimizes the Euclidean residual for this fixed block, by the sum-of-squares identity. Taking the minimum of the bounds for every eligible block is valid. A candidate counterexample exceeding the sorted eighth-root moment by $\epsilon$ must have residual at least $\epsilon/2$ for each such block, by applying the same norm inequality on fixed sorted labels. The eligibility check includes the position and all auxiliary hypotheses of the multiplicity theorem.

## A quadratic estimate from several known spectra

Let $k\ge2$ be an integer, $p=4k$, and take ordered amplitude lists $u_j$ in common registers, with weights $t_j\ge0$ summing to one. Put $w=\sum_j t_ju_j$ and $R=\max_j\|u_j\|_2$. Write $C_k(v)=N_k(\phi_v)$ for the sorted computational state with amplitudes $v$. If each endpoint satisfies $G_k(u_j)=C_k(u_j)$, then
$$
0\le G_k(w)^p-C_k(w)^p
\le \sum_j t_j C_k(u_j)^p-C_k(w)^p
\le \binom p2 R^{p-2}\sum_j t_j\|u_j-w\|_2^2 .
$$
The first estimate uses convexity of the power of a norm. For the last one work on the common sorted frame. In a second directional derivative of $C_k(v)^p$ in direction $h$, two of the $p$ vector positions in the product of $2k$ Pauli matrix elements are replaced by $h$. Each of the $p(p-1)$ terms has absolute value at most $\|v\|_2^{p-2}\|h\|_2^2$. Indeed apply Hölder with exponent $2k$ and use
$$
d^{-1}\sum_P|\langle x,Py\rangle|^{2k}
\le\|x\|_2^{2k}\|y\|_2^{2k}
$$
by orthogonality at the second power and the trivial maximum for the other factors. Integrate twice along each segment from $w$ to $u_j$. The first derivatives cancel after weighting. The vanishing list is allowed by homogeneity. For a unit target, divide the moment difference by $C_k(w)^{p-1}$ to obtain a valid, possibly weaker, norm difference bound.

For example suppose a single amplitude $z$ lies between two adjacent levels $a>b$, and moving it to either endpoint gives a proved multiplicity pattern in the same registers. The two interpolation weights are $(z-b)/(a-b)$ and $(a-z)/(a-b)$. The variance sum is exactly $(a-z)(z-b)$. Thus at order two the fourth-moment excess is at most $28R^6(a-z)(z-b)$. Both endpoint patterns must meet their position restrictions.

## Quadratic interpolation for arbitrary real orders

Fix real $s=2\alpha>2$. For a unit list $v$ of sorted nonnegative amplitudes in common registers let $\mathcal E(v)$ denote the maximum of $F_\alpha$ over the Schmidt frames minus the sorted computational moment, with $F_\alpha=d^{-1}\sum_P|\langle P\rangle|^s$ in total dimension $d$. This is a moment difference, without taking a root. Take finitely many unit sorted lists $u_j$ with known upper bounds $E_j$ for $\mathcal E(u_j)$. Suppose $v$ is the normalization of $\sum_j t_j u_j$, with nonnegative weights summing to one. Set
$$
\omega=\sqrt{2s},\qquad \theta_j=\arccos(v\cdot u_j),\qquad
d_j=t_j\frac{\omega\sin\theta_j}{\sin(\omega\theta_j)}
$$
with $d_j=t_j$ at zero angle. If every angle is less than $\pi/(2\omega)$, then
$$
\mathcal E(v)\le
\frac{\sum_j d_j\{E_j+s(1-\cos(\omega\theta_j))\}}
{\sum_j d_j\cos(\omega\theta_j)} .
$$
For exact anchors the small-angle coefficient is $s^2$ times the weighted mean squared angle, to leading order. For example at order two the coefficient is sixteen. This estimate requires no restriction on register sizes beyond those for the anchor bounds themselves.

**Proof.** Fix an arbitrary competing pair of frames at $v$ and transport it along the great circle from $v$ to each anchor. Do the same in the computational frames. In either case write $\psi$ for the state, $\xi$ for its unit tangent and $a,b$ for the expectations of a Hermitian Pauli on these two vectors. With $E=d^{-1}\sum_P$, orthogonality of the Pauli basis and $\langle\psi,\xi\rangle=0$ give
$$
Ea^2=Eb^2=1,\qquad Eab=0,\qquad E(a')^2=2,\qquad a''=2b-2a .
$$
The derivative identity at power two follows by taking the squared Hilbert-Schmidt norm of $|\xi\rangle\langle\psi|+|\psi\rangle\langle\xi|$. For $F=E|a|^s$,
$$
F''+2sF=s(s-1)E|a|^{s-2}(a')^2+2s E(a|a|^{s-2}b).
$$
The absolute value of the last average is at most $\sqrt{E|a|^{2s-2}-F^2}\le\sqrt{F-F^2}\le1/2$, by subtracting $Fa$ inside the pairing with $b$. Thus $-s\le F''+2sF\le 2s^2-s$. Differentiation is valid at zero since $s>2$.

Write $f$ for the moment of the competitor minus that of the computational frame on the arc. We have $f''+\omega^2 f\ge-2s^2$. Integration against $\sin(\omega(\theta_j-t))/\omega$ from zero to $\theta_j$ gives
$$
E_j\ge f(\theta_j)\ge f(0)\cos(\omega\theta_j)
+f'(0)\sin(\omega\theta_j)/\omega-s(1-\cos(\omega\theta_j)).
$$
The kernel is nonnegative. Multiply by $d_j$ and sum. The initial derivatives cancel because they are values of the same differential on tangents whose weighted sum with coefficients $t_j\sin\theta_j$ is $\sum_j t_j(u_j-v\cos\theta_j)=0$. A zero angle contributes no derivative. Divide by the positive denominator and maximize over the fixed frames. Expanding the elementary functions yields the stated local coefficient.

At order two the proved runs of repeated amplitudes supply exact anchors. The target may have all amplitudes distinct, provided the positive combination and angle conditions hold. The estimate gives an error bound at that target.

## Interpolation without an angular cutoff

Use the same fixed frames, sorted amplitudes, moment exponent $s>2$, anchors $u_j$ and positive mixture as above. A bound valid for every such mixture is
$$
\mathcal E(v)\le
\frac{\sum_j w_j(E_j+s(s-1+\sqrt2)\theta_j^2)}
{\sum_j w_j},\qquad
w_j=t_j\frac{\sin\theta_j}{\theta_j}.
$$
Use continuous values at zero and omit weights $t_j=0$. All angles are below $\pi/2$ since nonnegative sorted unit lists share a positive first coordinate. The bound is applicable even when some anchors are outside the preceding short-arc range.

More generally choose $0<\nu\le\sqrt{2s}$ with $\nu\theta_j<\pi$ for every active anchor. Put
$$
C_\nu=2s(s-1)+2\sqrt{s^2+(s-\nu^2/2)^2},\qquad
w_j=t_j\nu\sin\theta_j/\sin(\nu\theta_j).
$$
If $\sum_j w_j\cos(\nu\theta_j)>0$, then
$$
\mathcal E(v)\le
\frac{\sum_j w_j[E_j+C_\nu(1-\cos(\nu\theta_j))/\nu^2]}
{\sum_j w_j\cos(\nu\theta_j)} .
$$
Individual cosines may be negative.

**Proof.** In the preceding second-derivative computation keep $\sqrt{F(1-F)}$ in place of its upper bound $1/2$. Write $h=2s-\nu^2$. The terms in $F''+\nu^2 F$ other than the nonnegative derivative-square term lie between $-hF\pm2s\sqrt{F(1-F)}$. Their full range is contained in
$$
[-h/2-\sqrt{s^2+h^2/4},-h/2+\sqrt{s^2+h^2/4}]
$$
by the unit circle identity $(2F-1)^2+4F(1-F)=1$. The remaining term ranges from zero to $2s(s-1)$. Thus the difference of the two moments satisfies $f''+\nu^2 f\ge-C_\nu$. The same positive integration kernel and cancellation of the initial derivatives prove the formula. Only the final weighted sum of cosines must be positive. Sending $\nu$ to zero proves the unrestricted estimate.

For a fixed finite list of available anchors the best bound of either displayed form at a fixed frequency can be sought on mixtures with at most $\dim\operatorname{span}\{u_j\}$ active terms. Indeed write $v=\sum_j c_j u_j$ with $c_j\ge0$ by absorbing the normalization. The feasible set is compact by positivity of $v\cdot u_j$. Both numerator and denominator are linear in $c$. The numerators are nonnegative because the sorted frame itself is a competitor. In any convex decomposition into extreme points, removing summands with nonpositive denominator can only improve the ratio. Among the rest some extreme point is at least as good. Its active columns are independent, since a linear dependence would permit a small variation in both directions.

## A one-sided estimate using odd Pauli powers

There is another way to use the anchor data, retaining the exact values of the computational moment. Write $B(u)$ for that moment at the sorted unit amplitude list $u$. For $s>2$ choose a positive integer $k$ and define
$$
\rho=\max_{0\le x\le1}|x^{(s-2)/2}-x^k|.
$$
For $s$ even choose $k=(s-2)/2$, giving $\rho=0$. Otherwise one may minimize over the two nearest positive integers bracketing $(s-2)/2$, or use $k=1$ if this exponent is below one. For distinct positive exponents $p<q$ the maximum difference on the unit interval is $(1-p/q)(p/q)^{p/(q-p)}$ by differentiation.

Use the preceding weights $w_j=t_j\nu\sin\theta_j/\sin(\nu\theta_j)$ and hypotheses on angles and denominator for $0<\nu\le\sqrt{2s}$. Then
$$
\begin{aligned}
\mathcal E(v)&\le
\frac{\sum_j w_j[B(u_j)+E_j+
C(1-\cos(\nu\theta_j))/\nu^2]}
{\sum_j w_j\cos(\nu\theta_j)}-B(v),\\
C&=2s-\nu^2+s\rho .
\end{aligned}
$$
At $\nu=0$ take the continuous limit, with the quotient of trigonometric functions in the numerator replaced by $\theta_j^2/2$. This case has no angle restriction for sorted nonnegative lists. In particular at order two and $\nu=\sqrt8$ the additive term inside the numerator vanishes. The proof works with any collection of certified anchors on the same registers.

**Proof.** For the arc notation above, the normalized Pauli average satisfies
$$
E(a^{2k+1}b)\ge0 .
$$
Indeed for positive semidefinite $X,Y,Z$ in dimension $d$ the matrix
$$
\frac1d\sum_P\operatorname{tr}(XPYP)\,PZP
$$
is positive semidefinite. Its trace against $Q$ is the product of the three input traces against $Q$. To see this, expand $Y$ in Hermitian Paulis, write $PQP$ as $Q$ times the commutation sign, and use orthogonality of these signs as functions of $P$. Distinct columns of signs are orthogonal because some Pauli anticommutes with the nonidentity product of the two labels. Start with the pure state of the vector on the arc, and use two copies of that state as the next inputs $k$ times. The output has coefficients $a^{2k+1}$. Testing on the pure state of the tangent proves the inequality. This is the odd convolution operation in the framework of [Bu, Gu and Jaffe](https://arxiv.org/abs/2306.09292), written here directly in the Hermitian basis.

The difference $x^{(s-2)/2}-x^k$ has one sign and range of length $\rho$. Subtract the midpoint of this range inside its pairing with $ab$, since $Eab=0$. By $E|ab|\le1$ this gives
$$
E(a|a|^{s-2}b)\ge-\rho/2.
$$
Dropping the nonnegative square term therefore gives $F''+\nu^2F\ge-C$ since $F\le1$. Apply the positive sine kernel to the competing moment alone, and cancel its initial derivatives with the same mixture. At each endpoint its moment is at most $B(u_j)+E_j$. Divide by the positive denominator and subtract the exact $B(v)$. The argument controls the unrestricted excess without requiring that a single frame be optimal along any arc.

There is also a bound depending only on the anchor errors. At $\nu=\sqrt{2s}$ use $F''+2sF\le 2s(s-1)+s$ on the computational arc and the preceding lower bound on the competitor. Thus in the error-only numerator at this frequency the coefficient $2s^2$ can be replaced by $2s^2-s+s\rho$. At order two this reduces the leading local coefficient from sixteen to fourteen.

## A sharper curvature bound at order two

At $s=4$ the preceding error-only interpolation bound at frequency $\sqrt8$ holds with $28/\sqrt3$ in place of $28$ in the numerator, multiplying $(1-\cos(\sqrt8\,\theta_j))/8$. In particular its leading local coefficient is at most $14/\sqrt3$. There is also an estimate without angle restrictions. With $w_j=t_j\sin(\theta_j)/\theta_j$,
$$
\mathcal E(v)\le
\frac{\sum_j w_j[E_j+(4+14/\sqrt3)\theta_j^2]}
{\sum_j w_j}.
$$

**Proof.** Along a unit-speed great circle write $u$ for the current vector, $v_1$ for its unit tangent, and for each Hermitian Pauli $P$ set
$$
a=\langle u,Pu\rangle,\quad b=\langle v_1,Pv_1\rangle,\quad
c=\langle u,Pv_1\rangle,\quad t=\operatorname{Re}c .
$$
Write $E$ for summation over all Pauli labels divided by the Hilbert space dimension. Orthogonality gives $Ea^2=Eb^2=1$, $Eab=0$ and $Et^2=1/2$, the last by expanding the Hermitian part of the matrix $v_1u^*$. Put
$$
F=Ea^4,\qquad S=E(a^2t^2),\qquad R=E(a^3b).
$$
The threefold convolution identity just proved, with three copies of $uu^*$ tested against $v_1v_1^*$, gives $R=E(a^2|c|^2)\ge S$. By Bessel's inequality on the orthonormal pair, $1-a^2\ge |c|^2$. Subtract the projection onto $a$ in the coefficient space to obtain
$$
\begin{aligned}
R^2&=(E[(a^3-Fa)b])^2\le Ea^6-F^2,\\
F-Ea^6&\ge E(a^4t^2)\ge 2S^2 .
\end{aligned}
$$
The second line uses Cauchy-Schwarz with weight $t^2$. Thus $R^2+2S^2\le F(1-F)\le1/4$. Since $a'=2t$ and $a''=2(b-a)$,
$$
0\le F''+8F=48S+8R\le28/\sqrt3 .
$$
Indeed $6S+R\le7(2S+R)/3$ by $R\ge S$, and $2S+R\le\sqrt{3(2S^2+R^2)}$. This argument applies to both frames at each point of their respective arcs.

The difference of competitor and sorted moments therefore satisfies $f''+8f\ge-28/\sqrt3$ and $f''\ge-8-28/\sqrt3$ since $f\le1$. Integrate the first inequality with the sine kernel under the same angle and denominator hypotheses. Integrate the second with the linear kernel on arbitrary arcs. Cancellation of the weighted initial derivatives gives the stated bounds. The argument estimates the gap between tested spectra and does not imply that the gap vanishes there.

## The sharp bound for a single fourth-moment arc

In the preceding interpolation the constant $28/\sqrt3$ can be replaced by $14$. The leading quadratic coefficient consequently drops to $7$. For arbitrary angles the coefficient $4+14/\sqrt3$ can be replaced by $11$. The underlying inequality
$$
0\le F''+8F\le14
$$
has both constants sharp on single arcs. This sharpness statement does not require that two prescribed Schmidt frames attain the opposite extremes on the same arc.

**Proof.** Keep $a,b,c,t,S,R,E$ from the preceding argument. Write $w=|c|^2$. We claim the pointwise inequality
$$
a^2(1-ab)+2t^2\ \ge\ 6a^2t^2+a^2 w .
$$
After multiplying the Pauli by a sign take $0\le a\le1$. Compression to the span of the vector and its tangent gives a Hermitian contraction. Hence $0\le w\le1-a^2$ and $w\le(1-a)(1-b)$ by positivity of identity minus that compression. At $a=1$ the assertion follows immediately. Otherwise the worst allowed upper bound on $b$ is $1-w/(1-a)$. Substitute this value into the left side. The resulting difference is affine on the triangle $0\le t^2\le w\le1-a^2$. At the three vertices $(w,t^2)=(0,0),(1-a^2,0),(1-a^2,1-a^2)$ it equals, respectively,
$$
a^2(1-a),\qquad 2a^4,\qquad 2(1-2a^2)^2 .
$$
All are nonnegative.

Summation uses $Ea^2=1$, $Et^2=1/2$ and the convolution identity $E(a^3b)=E(a^2w)=R$. It yields $6S+2R\le2$. Since $R\ge S$, we have $6S+R\le7/4$. Multiplication by eight proves the upper bound. For the real single-qubit arc $(\cos\theta,\sin\theta)$ the moment is $1-\sin^2(4\theta)/4$. At $\theta=0$ the expression $F''+8F$ vanishes and at $\theta=\pi/8$ it equals fourteen. This also verifies the normalization of the frequency.

For the difference of two arcs the upper bound for one and the lower bound for the other give $f''+8f\ge-14$. The same sine-kernel argument applies with the original positivity hypotheses. On arbitrary arcs $f\le1$ gives $f''\ge-22$, leading to the coefficient eleven by two integrations. These inequalities apply to every permissible anchor family in this study.

## Curvature at higher orders

Let $F_s=E|a|^s$ on a unit-speed arc, $s\ge4$. Define
$$
h_s=\max_{0\le x\le1}x^{(s-4)/2}(1-x),\qquad
m_s=\min(1/4,h_s)
$$
using $h_4=1$. Take any integer $k\ge1$ and let $\rho_k$ be the maximum on $[0,1]$ of $|x^{(s-2)/2}-x^k|$. Then
$$
-s\rho_k\le F_s''+2sF_s
\le U_s=\min\{s^2-s/2+s\rho_1,\ s+4s(s-1)m_s\}.
$$
In particular the error-only estimate at frequency $\sqrt{2s}$ may use the coefficient $U_s+s\rho_k$. The unrestricted quadratic coefficient is $(2s+U_s+s\rho_k)/2$. At even $s$ choose $k=(s-2)/2$ so that $\rho_k=0$. The upper bound is then linear in $s$ for large $s$.

**Proof.** The exact expression is
$$
4s(s-1)E(|a|^{s-2}t^2)+2sE(|a|^{s-2}ab).
$$
The first average is at most $S\le1/4$ by the triangle argument, and at most $h_s Ea^2=h_s$ by $t^2\le1-a^2$. For the second average, subtract the midpoint of the range of $|a|^{s-2}$ before pairing with $ab$. This gives an upper bound $1/2$ since $Eab=0$ and $E|ab|\le1$. The same reasoning compares it with $E(a^{2k+1}b)\ge0$ to within $\rho_k/2$, since the difference of the two powers has constant sign. Taking $k=1$ gives the upper bound $R+\rho_1/2$. Now $6S+2R\le2$ gives
$$
4s(s-1)S+2sR\le 2s+(4s^2-10s)S\le s^2-s/2 .
$$
This proves both bounds. Subtract the two arc estimates and use the same kernel with the stated positivity conditions, or integrate the ordinary second derivative twice using that the difference of moments is at most one. Finally $h_s\le2/(s-2)$ by maximizing the scalar function. The large-order improvement needs no restriction on the ambient register dimensions beyond the hypotheses on the anchors.

## A factor of two from the compressed Pauli matrix

In the higher-order estimate one may replace $m_s$ by
$$
\widetilde m_s=\min(1/4,h_s/2).
$$
In particular one may take the minimum of the preceding upper curvature bound and $s+2s(s-1)h_s$. At $s=6$ the underlying estimate $E(a^4t^2)\le1/8$ is sharp on a single arc.

**Proof.** Again change the Pauli sign so $0\le a\le1$, set $w=|c|^2$ and use $w\le1-a^2$ and $w\le(1-a)(1-b)$. We claim
$$
2w\le (1-a^2)(1-ab+w).
$$
When $a=1$ this holds since $w=0$. Otherwise substitute the upper bound $b\le1-w/(1-a)$. The right side minus the left is at least
$(1-a)(1-a^2-w)\ge0$. Consequently
$$
2|a|^{s-2}t^2\le h_s\,a^2(1-ab+w).
$$
The average of the factor $a^2(1-ab+w)$ is exactly one by the identity $E(a^3b)=E(a^2w)$ and $Ea^2=1$. This proves the improvement. At angle $\pi/8$ on the real single-qubit arc the two real nonconstant Pauli expectations have squares $1/2$ and their squared tangent matrix elements are $1/2$. The identity and the remaining Pauli contribute zero to the weighted average. Thus $E(a^4t^2)=1/8$, as claimed. This is sharpness of the weighted derivative term only. The same comparison of two arcs and integration apply without changing the angle or denominator conditions.

## Interpolating adjacent positive moments

The lower curvature error can be made of order $1/s$ even at nonintegral orders. Set $q=(s-2)/2$, $k=\lfloor q\rfloor\ge1$ and $\theta=q-k$. Define
$$
D_s=\max_{0\le x\le1}
\big((1-\theta)x^k+\theta x^{k+1}-x^q\big).
$$
In the lower bound and the resulting two-arc estimates one may replace $\rho_k$ by the smaller of $\rho_k$ and $D_s$, where
$$
0\le D_s\le\frac{2\theta(1-\theta)}{\exp(2)k^2}.
$$
The upper curvature estimate and the requirements on the arc and on its endpoints are unchanged.

**Proof.** Both neighboring odd mixed moments $E(a^{2k+1}b)$ and $E(a^{2k+3}b)$ are nonnegative by the positive moment argument above. The convexity of $v\mapsto x^v$ puts the interpolation error in $[0,D_s]$. Center it by subtracting $D_s/2$ and use $Eab=0$, $E|ab|\le1$. With $x=a^2$ the mixed term therefore satisfies
$$
E(|a|^{s-2}ab)\ge-D_s/2 .
$$
The nonnegative squared tangent term now gives $F_s''+2sF_s\ge-sD_s$. For $0<x<1$ the scalar second derivative on the interpolation interval is at most $x^k(\log x)^2$, whose maximum occurs at $x=\exp(-2/k)$ and equals $4/(\exp(2)k^2)$. The error of linear interpolation is at most half this bound times $\theta(1-\theta)$, by subtracting a quadratic of that constant second derivative and using concavity. The endpoints follow by continuity.

The explicit bound even gives the leading scale of this particular error. For $0<\theta<1$, evaluate at $x=\exp(-2/k)$. The minimum second derivative on the interpolation interval there is $\exp(-2/k)$ times the maximum just used. The same quadratic comparison from below gives
$$
\frac{2\theta(1-\theta)}{\exp(2)k^2}\exp(-2/k)\le D_s .
$$
This is an estimate of the scalar approximation error. The mixed moments need not attain it.

## Optimal uniform approximation using all the positive mixed moments

In the interpolation argument take $q=k+\theta$, $k\ge1$ an integer and $0<\theta<1$. The constant $D_s$ can be replaced by a strictly smaller number $D_*$. It is optimal for the relaxation that uses only the positive integer moments of a signed measure of total mass zero and total variation at most one.

Set
$$
L(x)=x^k(1-\theta+\theta x-x^\theta).
$$
There is a unique critical point $r$ in $(0,1)$, and $L(r)=D_s$. Indeed the sign of $L'$ is that of
$$
k(1-\theta)+(k+1)\theta x-(k+\theta)x^\theta .
$$
This function is strictly convex, positive at zero and zero at one with positive derivative there. It has precisely one other zero, and is positive beyond one. There is a unique $v\in(0,1)$ satisfying
$$
(1-\theta)v^\theta+\theta v^{\theta-1}-1=v^qD_s.
$$
The left side decreases strictly from infinity to zero and the right side increases. Put $D_*=v^qD_s$, $u=vr$. Then
$$
\begin{aligned}
P(x)&=(1-\theta)v^\theta x^k+\theta v^{\theta-1}x^{k+1},\\
P(x)-x^q&=v^qL(x/v)\in[0,D_*]\qquad(0\le x\le1).
\end{aligned}
$$
The extrema alternate at $0,u,v,1$. Centering the error and using $Eab=0$, $E|ab|\le1$ gives $E(|a|^{s-2}ab)\ge-D_*/2$ and hence $F_s''+2sF_s\ge-sD_*$. At integral $q$ the error is zero.

**A matching dual measure.** Put
$$
A=(1-v)/u^k,\qquad B=(1-u)/v^k,\qquad C=v-u.
$$
Form the signed measure
$$
\sigma=A\delta_u-B\delta_v+C\delta_1-(A-B+C)\delta_0 .
$$
The coefficient $A-B+C$ is positive by strict convexity of $x^{-k}$ on the three positive nodes. In fact for any real $j>0$ the moment is
$$
(1-v)u^{j-k}-(1-u)v^{j-k}+(v-u).
$$
It is nonnegative for every positive integer $j$, since the power with exponent $j-k$ is then convex or affine. It vanishes at $k$ and $k+1$. The moment at $q$ is negative. Normalize $\sigma$ by $2(A+C)$, its total variation. The normalized measure integrates $P$ to zero and $P-x^q$ to $D_*/2$ by the four extremal values. Thus it attains the lower bound in the relaxation.

Consequently no finite nonnegative linear combination of any positive integer powers, even with an arbitrary constant, approximates $x^q$ on $[0,1]$ with uniform error less than $D_*/2$. The centered polynomial above attains that error. The signed measure used in the curvature estimate is obtained by pushing the weights $ab$ in the normalized sum onto $a^2$. Whether such Pauli weights can realize the scalar dual measure is a separate question.

For a path between two certified multiplicity patterns the substitution is legitimate separately on both arcs. Their mixed signed measures need not have the same support. The endpoint hypotheses for the two patterns must still hold at the order used.

## A uniform gap between Pauli data and the scalar extremum

The four-point measure in the approximation theorem cannot even be approached by the Pauli data as the number of qubits grows. We give a quantitative proof. Fix a nonintegral $q=k+\theta>1$ as in that theorem. Write $c=D_*/2$, let $P$ be its uncentered approximant and let $p_k,p_{k+1}>0$ be the two coefficients. Then there is $\delta_q>0$, independent of the register, such that
$$
E(|a|^{2q}ab)\ge -c+\delta_q,\qquad
F_s''+2sF_s\ge -sD_*+2s\delta_q,\quad s=2q+2.
$$
The second conclusion uses only nonnegativity of the other term in the curvature identity. This gives a strict improvement at fixed nonintegral exponent. It does not assert that the improved coefficient is optimal.

### Incompatibility of the two endpoints

Use a qubit space of dimension $d$, two orthogonal unit vectors $\psi,\phi$, their real Pauli expectations $a_T,b_T$, and $E=d^{-1}\sum_T$. Put $x_T=a_T^2$. We show that if the weight $E(|ab|\mathbf 1_{x\ge1-\epsilon})$ is at least $m>0$, with $0<\epsilon<1/2$, then
$$
E(|ab|\mathbf 1_{x\le\epsilon})\le (4/m+2)\sqrt\epsilon .
$$

The set $S$ of labels in the first region has at least $md$ elements since $|ab|\le1$. They commute pairwise, because squared expectations of two anticommuting Paulis sum to at most one, as follows by squaring their real linear combinations. Extend their labels to a maximal commuting space over the binary field, by adjoining orthogonal labels until the space equals its symplectic orthogonal. It has $d$ elements. The binary generator signs label a joint orthonormal basis, since the projection onto each sign choice has trace one by expansion in the independent generators.

Sample two basis coordinates independently from the squared moduli of $\psi$. The expected fraction of labels in $S$ where their signs disagree is at most $\epsilon/2$, by the formula $(1-a_T^2)/2$ for each label. Thus there is a reference coordinate such that all but mass at most $2\epsilon$ of the coordinates disagree with it on fewer than a quarter of $S$. These good coordinates are at most $4d/|S|$ in number. Indeed the sign products are the binary characters evaluated at the coordinate difference. The mean character on $S$ exceeds $1/2$ for each good difference, and the sum of its squared values over all differences is $d/|S|$ by character orthogonality.

Truncate $\psi$ to these coordinates and normalize. Its pure projection changes by at most $2\sqrt{\epsilon}$ in Frobenius norm. By Pauli orthogonality this is also the change in the expectation list in the norm $(E|a|^2)^{1/2}$. The truncated list is supported on at most $(4/m)^2d$ labels. Each Pauli acts by a fixed binary displacement in the joint basis, there are $d$ labels per displacement, and a contributing displacement must be a difference of two retained coordinates. On this support the original list restricted to $x\le\epsilon$ has norm at most $(4/m)\sqrt\epsilon$. Off the support use the truncation error. Cauchy-Schwarz with $Eb^2=1$ proves the bound.

### An explicit choice of the gap

Let $(x_i)=(0,u,v,1)$ be the alternating nodes, $(\sigma_i)=(-1,1,-1,1)$ the signs, and $w_i>0$ the absolute masses of the normalized dual measure. Write $B$ for the matrix with columns
$$
(1,\sigma_i,\sigma_i x_i^k,\sigma_i x_i^{k+1})^\top .
$$
It is invertible. After multiplying columns by their signs, its last three rows span the evaluations of $1,x^k,x^{k+1}$. A nonzero linear combination has at most two distinct zeros by Rolle's theorem. Thus they are independent and their span cannot contain the alternating first row. Put $L=\|B^{-1}\|_\infty$ in the maximum row-sum norm and $m=\min(w_0,w_3)/2$, using indices from zero.

Choose $\epsilon$ as above so that the four closed $\epsilon$-neighborhoods in the unit interval are disjoint,
$$
L(k+1)\epsilon<m/2,\qquad (4/m+2)\sqrt\epsilon<m .
$$
Put $g=P-x^q-c$. Define $\gamma$ as the minimum of $c-\sigma g(x)$ over $x\in[0,1]$, $\sigma=\pm1$ with distance at least $\epsilon$ from every node of sign $\sigma$. It is positive by the exact extremal set. If necessary shrink $\epsilon$ first so this set is nonempty for either sign. Set
$$
J=c^{-1}+\gamma^{-1}+p_k^{-1}+p_{k+1}^{-1},
\qquad \delta_q=m/(2LJ).
$$

Indeed write $M_j=E(x^jab)$, so that $M_0=0$ and $M_k,M_{k+1}\ge0$. The difference $\Delta=M_q+c$ is exactly
$$
p_k M_k+p_{k+1}M_{k+1}+c(1-E|ab|)
+E\big[|ab|(c-\operatorname{sign}(ab)g(x))\big].
$$
All terms are nonnegative. Assign the weight $|ab|/d$ to a node if the sign agrees and the distance is less than $\epsilon$, obtaining masses $w'_i$. Terms of weight zero are immaterial. The unassigned weight is at most $\Delta/\gamma$. Since $Bw=(1,0,0,0)^\top$, each entry of $B(w'-w)$ has modulus at most $J\Delta+(k+1)\epsilon$ by the derivative bounds for the two integer powers. If $\Delta<\delta_q$, both endpoint masses must therefore exceed $m$. The endpoint estimate makes this impossible. This proves the uniform gap without assuming that individual mixed terms in a grouped comparison have a sign.

## An external rank-eight theorem and its scope

The [rank-eight preprint by Saturnboots](https://github.com/Saturnboots/quantum-research-notes/blob/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight/paper.pdf) states optimality at order two on arbitrary qubit registers for Schmidt rank at most eight. In its notation $p_i=\mu_i^2$, padding the amplitudes to eight, the optimal fourth moment is
$$
7\left(\sum_i p_i^2\right)^2-6\sum_i p_i^4+
168\sum_{I\in\mathcal P}\prod_{i\in I}p_i+
1344\prod_i\mu_i ,
$$
where $\mathcal P$ consists of the fourteen four-subsets of the first eight binary labels with sum zero. This statement includes arbitrary zero padding of the local registers. It subsumes the value comparison for rank eight under additional support or spectral assumptions. It gives neither a general rank-nine theorem nor a comparison at noninteger orders.

The [E27 catalogue](https://openquantumproblems.com/p/E27) distinguishes this AI-written preprint from Kang's two-register result in local dimensions at most eight. The preprint uses Sierant's sector and occupation bounds and Xiao's two-probe method. Its Sections 3 and 4–16 address different inequalities. The determinant correction alone is insufficient because the weighted plane term may have a positive excess. The companion Rank-Eight-Proof.pdf reconstructs the complete value argument and gives a separate proof of the equality orbit. The restricted comparisons retain their own hypotheses.

## Consequences of the unrestricted rank-eight comparison

No repeated entry is required at rank eight. The restricted arguments give alternative proofs on their stated families. For the general statement the determinant correction and the two probes are both needed in the proof presented here.

The accompanying [proof and equality cases](Rank-Eight-Proof.md) give a self-contained verification of the order-two theorem of [Saturnboots](https://github.com/Saturnboots/quantum-research-notes/blob/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight/paper.pdf). The file Rank-Eight-Proof.pdf also contains the quantitative comparison, the equality argument and a separate rank-nine result. The rank-nine condition uses amplitudes proportional to a unit eight-vector followed by a positive entry at most $10^{-7}$ times the product of its eight coordinates. General rank nine remains open.

## The two smallest amplitudes at rank nine

Sections 15 to 45 of the [companion proof](Rank-Eight-Proof.md) give a stronger sufficient condition independent of the size of the first seven amplitudes. Let $t$ be the ninth amplitude and $\nu_7$ the eighth, in decreasing order. The ordered state maximizes the order-two moment if $3342t^2\le1907\nu_7^2$. Section 45 proves this uniform bound. The same comparison holds at every last ratio when amplitudes two through eight coincide. There is no gap requirement if each support contains an eight-dimensional stabilizer code. In these cases the maximizing states form one local Clifford orbit up to phase. Arbitrary rank nine is unresolved here.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
