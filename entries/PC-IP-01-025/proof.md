# Supporting arguments

PC-IP-01-025 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

<a name="s118"></a>

## 118. Interpolation with a noise stability deficit

<a name="s118-00"></a>

For $0\le u\le1$ put $t=\sqrt u$. Away from order one define

$$
K_q(u)=\frac{((1+t)/2)^q+((1-t)/2)^q-1}{q-1}.
$$

At $q=1$ use the continuous extension $p\ln p+(1-p)\ln(1-p)$, where $p=(1+t)/2$ and $0\ln0=0$. Let the sign-valued Boolean function $f$ on the uniform hypercube be balanced, and $T_\rho$ be a noise operator with an independent correlation coefficient of $\rho$ for each coordinate. Write $U=(T_\rho f)^2$ and $u_0=\rho^2$. Javanmard, Mirrokni, and Woodruff's endpoint theorems give $\mathbb E K_b(U)\le K_b(u_0)$, $b=1/2,9$, and also hold for bounded balanced functions. The original paper also establishes a non-deficit inequality for interior points via interval interpolation. The original theorem and its scope are given in [R191](references.md#r191)

<a name="s118-01"></a>

### Theorem · Quantitative theorem

For each $1/2<q<9$, there exists a $c_q>0$ that is independent of both dimension and noise intensity, such that

$$
K_q(u_0)-\mathbb E K_q(U)\ \ge\ c_q\bigl(u_0-\mathbb EU\bigr).
$$

In the lower half, only the endpoint constraints of $b=1/2$ are used. In the middle, only $\mathbb EU\le u_0$ is used. In the upper half, only the endpoint constraints of $b=9$ are used. The coefficients provided for each segment are the optimal coefficients that hold for any $[0,1]$ value scalar distribution and any $u_0\in[0,1]$ uniform configuration under the corresponding single constraint. If $U$ comes from a Boolean function, the feasible set is reduced, and its optimal coefficients are discussed separately.

If $1/2<q\le2$, take

$$
c_q=q2^{-q}\left[1-\frac{4(q-2)(q-3)}{15}\right].
$$

Use the absolutely convergent series $K_q(u)=K_q(0)+\sum_{j\ge1}A_{q,j}u^j$ for $0\le u<1$.

$$
A_{q,j}=\frac{2^{1-q}}{q-1}\binom q{2j},\qquad A_{q,1}=\frac q{2^q},\qquad \frac{A_{q,2}}{A_{q,1}}=\frac{(q-2)(q-3)}{12}.
$$

Take the limit of $q=1$. The coefficients in $1/2<q<2$ are all positive. Compared with the corresponding coefficients in $b=1/2$, the adjacent ratio in $A_{q,j}/A_{b,j}$ is

$$
\frac{(2j-q)(2j+1-q)}{(2j-b)(2j+1-b)}\le1.
$$

By removing $c_q$ from $A_{q,1}$, the relative coefficients of the first and second terms become equal, and then they decrease. Therefore, $(K_q'-c_q)/K_b'$ is non-negative and does not increase. A direct verification involves differentiating and combining the ratios of two positive power series, and merging the $i,j$ pair with the $j,i$ pair, where the sign of each pair is determined by the order of the ratio of the two coefficients. At $q=2$, the numerator is always zero. Thus $(K_q-c_q u)\circ K_b^{-1}$ is an increasing (including constant) concave function. Using Jensen’s inequality and endpoint constraints for $K_b(U)$ leads to a conclusion. Continuity implies the case of $u=1$.

If $2\le q\le3$, take $c_q=q/[4(q-1)]$. Here $K_q$ is concave, because all coefficients of $j\ge2$ in the open interval are non-positive, and both ends degenerate into affine functions. The minimum value of $K_q'$ is $K_q'(1)=q/[4(q-1)]$. The required bounds can be established using Jensen and $\mathbb EU\le u_0$. For Boolean noise, the latter condition is derived from Parseval and balance properties. For any scalar distribution, taking $U=u_0-\epsilon$ as a constant and setting $u_0\to1$, yields the optimality of these coefficients.

The uniformity test for the other two paragraphs is as follows. $K_b$ is strictly increasing and strictly convex on $0<u<1$. Taking points $u_0-\epsilon$ and $u_0+\epsilon$, the unique selection probability yields $\mathbb EK_b(U)=K_b(u_0)$. The Taylor expansion gives

$$
u_0-\mathbb EU=\frac{K_b''(u_0)}{2K_b'(u_0)}\,\epsilon^2+o(\epsilon^2),\qquad
\frac{K_q(u_0)-\mathbb EK_q(U)}{u_0-\mathbb EU}\ \longrightarrow\
F_{q,b}(u_0)=K_q'(u_0)-\frac{K_b'(u_0)K_q''(u_0)}{K_b''(u_0)}.
$$

For $b=1/2$, let $u_0\downarrow0$. Using the first two coefficients, we obtain $c_q$ as described above. This also describes the origin of the constant.

<a name="s119"></a>

## 119. A sharp scalar coefficient for large exponents

<a name="s119-00"></a>

If $3<q<9$, take $b=9$. The accurate coefficient is given by the minimum value on a compact interval.

$$
c_q=\min_{0\le u\le1}\left(K_q'(u)-K_9'(u)\frac{K_q''(u)}{K_9''(u)}\right)>0.
$$

$K_9''$ is strictly positive on the closed interval. For $q>3$, $K_q'$ is proportional to $\int_{-1}^1(1+\sqrt u\,v)^{q-2}\,dv$. Pairing $v$ with $-v$, the strict convexity implies that $K_q'$ is strictly increasing, and $K_q''(u)>0$ also appears in the quadratic term at the zero point. The second derivative at $u=1$ is continuous.

To prove positivity, it is required that the derivative of $K_q'/K_9'$ is strictly negative. Let $t=\tanh s=\sqrt u$, $p=q-1$, and $D_p(t)=(1+t)^p-(1-t)^p=2\sinh(ps)/\cosh^p s$. The above derivative ratio is proportional to $D_p/D_8$. $\partial_s\ln D_p=p(\coth(ps)-\tanh s)$. Differentiating this equation with respect to $p$ yields $g(ps)-\tanh s$, where $g(x)=\coth x-x\,\mathrm{csch}^2x$. Since $g'(x)=2\,\mathrm{csch}^2x\,(x\coth x-1)>0$, there is also

$$
g(2s)-\tanh s=\frac{\sinh(2s)-2s}{\sinh^2(2s)}>0,
$$

Therefore, at $2<p<8$, $\partial_s\ln(D_p/D_8)<0$ holds. At $u=0,1$, the single-side values of $\partial_u\ln(K_q'/K_9')$ are $[(q-2)(q-3)-42]/6$ and $(q-9)/4$, which are also strictly negative. Hence, $F_{q,9}$ is positive everywhere on the closed interval.

After taking the minimum value $c_q$, the derivative of $(K_q'-c_q)/K_9'$ is non-positive everywhere. This is the original form after normalizing $c_q\le F_{q,9}$. Due to $K_q''\ge0$, $c_q\le F_{q,9}\le K_q'$ is also obtained. As in the previous section, by performing concave combination and using Jensen, an inequality is derived. Using a two-point scalar distribution to approximate the position of the minimum value, if it approaches the interior from the endpoints, a sharpness is obtained. For integer values $q=4,5,6,7,8$, there is a simpler closed form.

$$
c_q=q2^{-q}\left[1-\frac{(q-2)(q-3)}{42}\right].
$$

At this point, $K_q,K_9$ are all finite polynomials. By subtracting $A_{q,1}$ from the right-hand side, the ratio of the first two terms relative to $K_9$ is equal. Thereafter, the binomial coefficient decreases monotonically until the numerator coefficient becomes zero. In $u=0$, there is $F_{q,9}(0)=c_q$, completing the proof in both directions.

<a name="s120"></a>

## 120. Balanced mutual information and unequal coordinate noise

<a name="s120-00"></a>

Let $X$ be uniform on the hypercube, and $Y$ be obtained independently from each coordinate via the same binary symmetric channel. Let $X_i$ be any single coordinate, with information measured in natural logarithms. [Section 118](proof.md#s118) presents $q=1$.

$$
I(X_i;Y)-I(f(X);Y)
\ \ge\ \frac7{30}\left[\rho^2-\mathbb E(T_\rho f)^2\right]
\ \ge\ \frac7{30}\rho^2(1-\rho^2)\sum_{|S|\ge2}\widehat f(S)^2.
$$

This bound holds for every balanced sign-valued Boolean function in every dimension and for all $-1\le\rho\le1$. To express the bound in bits, divide the right-hand side by $\ln2$. The left side of the first inequality is equal to $K_1(\rho^2)-\mathbb EK_1((T_\rho f)^2)$, because the prior entropy is $\ln2$ and the posterior probability is $(1+T_\rho f(Y))/2$. The second inequality uses $\widehat f(\varnothing)=0$, $\sum_S\widehat f(S)^2=1$, and $\|T_\rho f\|_2^2=\sum_S\rho^{2|S|}\widehat f(S)^2$. If $0<|\rho|<1$, the mutual information is close to optimal, then the total Fourier mass of second and higher orders becomes small. According to the Friedgut–Kalai–Naor theorem, and in contrast to a recent $\pm X_i$, the probability of inconsistency is at most an absolute constant multiplied by the mutual information deficit divided by $(7/30)\rho^2(1-\rho^2)$. If the theorem yields a constant function, the balance condition gives a distance $1/2$. Amplifying the universal constant includes this case. Friedgut, Kalai, Naor original theorem [R192](references.md#r192)

The noise correlation coefficients for the coordinate indexed by $i$ are $\rho_i\in[-1,1]$, $r=\max_i|\rho_i|$. For $r>0$, there is $T_{\boldsymbol\rho}=T_r T_{\boldsymbol\rho/r}$. The subsequent operator maintains balance and keeps the values at $[-1,1]$, so the original paper still applies to the two endpoints of bounded inputs. All quantitative results in [Sections 118](proof.md#s118)–119 also hold, where $u_0=r^2$, and

$$
\mathbb EU=\sum_{S\ne\varnothing}\left(\prod_{i\in S}\rho_i^2\right)\widehat f(S)^2.
$$

For mutual information, a reference coordinate satisfying $|\rho_i|=r$ is used, and the loss-control method also explicitly penalizes placing first-order mass at coordinates with greater noise. $r=0$ yields zero values on both sides. Appendix P5 uses integer numerator and denominator. For all 78 balanced Boolean truth tables in one to three dimensions, along with 310 function and channel combinations, 2,170 inequalities from integer orders $2$ to $8$ are verified. The general dimension, non-integer order, and $7/30$ conclusions are derived from analytic proofs. An example of scalar optimality uses only a constraint based on an endpoint moment. Whether $7/30$ can be further improved on real Boolean signals remains to be determined.

<a name="s127"></a>

## 127. A sharp two-moment information deficit

<a name="s127-00"></a>

For $0\le u\le1$ put $w=\sqrt{1-u}$, $z=\sqrt{(1+w)/2}$ and $p=(1+\sqrt u)/2$. Using natural logarithms, define

$$
K(u)=p\ln p+(1-p)\ln(1-p),\qquad L(u)=8(1-z),\qquad H(u)=u+\tfrac72u^2+\tfrac73u^3+\tfrac14u^4.
$$

The functions $L,H$ are positive affine transforms of $K_{1/2},K_9$ in [Section 118](proof.md#s118), respectively. Given $u_0\in[0,1]$, let $U$ be any $[0,1]$-valued random variable subject to $\mathbb EL(U)\le L(u_0)$ and $\mathbb EH(U)\le H(u_0)$. Both functions are strictly increasing and strictly convex, so $\mathbb EU\le u_0$.

<a name="s127-01"></a>

### Joint optimal constant

Let $s\in(0,1)$ be the unique solution of $L''(s)/L'(s)=H''(s)/H'(s)$, and denote the common value as $\kappa$. Then, for all the above $U,u_0$,

$$
K(u_0)-\mathbb EK(U)\ \ge\ C_*(u_0-\mathbb EU),\qquad
C_*=K'(s)-\frac{K''(s)}{\kappa}.
$$

The certified intervals are $0.69059045879668<s<0.69059045879670$ and $0.37507373594<C_*<0.37507373595$. The coefficient is optimal under the two moment constraints. Equality holds exactly when $U=u_0$ almost surely. Among distributions with positive deficit the optimal ratio is an unattained infimum.

In fact $L'=1/(wz)$ and $L''/L'=1/(2w^2)+1/[4w(1+w)]$ are strictly increasing. Moreover $H'=(1+u)(1+6u+u^2)$, thus $H''/H'$ is the sum of the reciprocals of $1+u,3-\sqrt8+u,3+\sqrt8+u$, and is strictly decreasing. The relative sizes at both ends are opposite, so there is a unique intersection point. Appendix Q3 verifies the opposite signs for the two rational endpoints listed.

We first show that the constant cannot be increased. Take $U=s\pm\epsilon$. For $B=L,H$, write the probability of the upper endpoint that enforces $\mathbb EB(U)=B(s)$ as

$$
p_B=\frac{B(s)-B(s-\epsilon)}{B(s+\epsilon)-B(s-\epsilon)}.
$$

We take $p=\min(p_L,p_H)$, so both constraints are satisfied simultaneously. Since the logarithmic derivative curvatures of the two functions are equal at $s$, their respective $p_B=1/2-\kappa\epsilon/4+O(\epsilon^2)$. Therefore, $s-\mathbb EU=\kappa\epsilon^2/2+O(\epsilon^3)>0$. Expanding for $K$, the loss ratio tends to $K'(s)-K''(s)/\kappa=C_*$. The two-point law only proves the optimality of the scalar problem. A unified lower bound requires the following argument connecting the two endpoints.

<a name="s128"></a>

## 128. Tangents and an interval certificate

<a name="s128-00"></a>

Let $G=K-C_*u$, $B_a=aL+(1-a)H$, $D_a=G'/B_a'$, and

$$
N_a=(K'-C_*)B_a''-K''B_a',\qquad D_a'=-N_a/(B_a')^2.
$$

For each $0<u_0<1$ we will choose $a\in[0,1]$ so that $u<u_0$ implies $D_a(u)\ge D_a(u_0)$ and $u>u_0$ implies $D_a(u)\le D_a(u_0)$. Integrating these two comparisons gives

$$
G(u)\le G(u_0)+D_a(u_0)(B_a(u)-B_a(u_0)).
$$

The slope is positive since $K'\ge1/2>C_*$. Take expectations and use the two moment constraints. The comparisons below make the integrated inequality strict when $u\ne u_0$. At $u_0=0$ the constraints force $U=0$. At $u_0=1$ the conclusion follows from strict increase of $G$.

For $u_0\le0.35$ use $a_0=21/25$. The precise interval certificates indicate that $N_{a_0}>0$ occurs at $[0,0.5]$ and $[0.9,1)$, and $D_{a_0}(0.35)>0.11$ and $D_{a_0}<0.11$ at $[0.5,0.9]$. Thus, the required tangent slope order is established, including the one-sided limit of $u\to1$.

For $u_0\ge0.35$, take $a_*$ to obtain $N'_{a_*}(s)=0$. Specifically, write $J_B=(K'(s)-C_*)B'''(s)-K'''(s)B'(s)$, then $a_*=J_H/(J_H-J_L)$. The certificate provides $0.90144490<a_*<0.90144491$. The intersection definition ensures that any $a$ yields $N_a(s)=0$. The certificate gives $N_{a_*}>0$ on $[0.2,0.64]$, $[0.74,0.9]$, and $[0.9,1)$, and $N_{a_*}''>0$ on $[0.64,0.74]$. Therefore, the only zero point of $N_{a_*}$ in the intermediate interval is a double contact point $s$, and $D_{a_*}$ is strictly decreasing on $[0.2,1)$. The remaining slopes are ordered since $D_{a_*}>0.1246$ on $[0,0.2]$ and $D_{a_*}(0.35)<0.1246$. All the above finite decimals represent exact rational numbers.

To facilitate the review of the interval proof, let $A(u)=\operatorname{arctanh}(\sqrt u)/\sqrt u$ be continuously extended at the zero point. $K'=A/2$, $K''=(1/(1-u)-A)/(4u)$. In $u\le0.9$, perform outward rounding for $K'=\frac12\sum_{j\ge0}u^j/(2j+1)$ and its first three derivatives. Keep up to $j=560$. The subsequent ratios of the remaining terms are at most $0.92$, and the total remainder is less than $10^{-15}$. The derivatives of $B_a$ are computed using the Taylor coefficients of square roots, products, and reciprocals.

At the odd end of $u\ge0.9$, set $w=\sqrt{1-u}$, $P=H'$, $Q=H''$. Multiply $N_a$ by $4u w^3 z$ to get

$$
2u(A-2C_*)\left[a\left(\tfrac12+\frac{w}{4(1+w)}\right)+(1-a)w^3zQ\right]
 -(1-w^2A)\left[a+(1-a)wzP\right].
$$

Its $A$ coefficient is positive, so a lower bound can be obtained by replacing it with $\sum_{j=0}^{80}u^j/(2j+1)$. Both $a$ yield a strictly positive lower bound at $0\le w\le317/1000$, covering the required range near the singular endpoint. Appendix Q3 is rounded outward on the $10^{-24}$ integer lattice. The square root takes the integer square root upper and lower bounds. If the lower bound within the box cannot be proven positive, it is divided at the midpoint. In the eight sets of tests, 11, 38, 70, 155, 31, 93, 8, and 4 terminal intervals cover all original intervals respectively. Each assertion is valid over the entire closed interval.

<a name="s129"></a>

## 129. Two-sided constants and equality for balanced Boolean functions

<a name="s129-00"></a>

Let $X$ be the uniform sign input, and let $Y$ be the noisy observation with independent coordinates and common correlation $\rho$. For balanced $f:\{-1,1\}^n\to\{-1,1\}$ put $U=(T_\rho f)^2$ and $u_0=\rho^2$. The two endpoint theorems of Javanmard, Mirrokni and Woodruff give both constraints of [Section 127](proof.md#s127). Thus for any coordinate $i$,

$$
I(X_i;Y)-I(f(X);Y)\ \ge\ C_*\bigl(\rho^2-\mathbb E(T_\rho f)^2\bigr)
 \ \ge\ C_*\rho^2(1-\rho^2)\sum_{|S|\ge2}\widehat f(S)^2.
$$

For $0<|\rho|<1$, equality in the first inequality holds exactly for $f=\pm X_j$. From the scalar equality, $U=\rho^2$ holds almost everywhere, and Parseval forces all Fourier coefficients to be of first order. Write $f=\sum_j a_j X_j$. Comparing mixed coefficients in $f^2=1$ forces $a_i a_j=0$ ($i\ne j$). Thus the function is a signed coordinate. When $\rho=0,\pm1$, every balanced Boolean function satisfies the equality. When the coordinate noise intensities vary, let $r=\max_i|\rho_i|$. According to the noise decomposition in [Section 120](proof.md#s120), taking the reference point in the first inequality as $r^2$ and the strongest coordinate, the same $C_*$ is obtained. If the information unit is in bits, the coefficient is divided by $\ln2$. See [the endpoint theorem and its bounded-input form](references.md#r203) and [the authors' proof repository](references.md#r196).

In this normalization the optimal uniform coefficient $C_{\rm Bool}$ for the true Boolean function satisfies

$$
0.37507373594<C_*\le C_{\rm Bool}<0.48851333.
$$

The upper bound is given by the three-bit majority functions $f=(X_1+X_2+X_3-X_1X_2X_3)/2$ and $\rho=473/1000$. Here, $|T_\rho f|$ corresponds to $(3\rho-\rho^3)/2$ and $(\rho+\rho^3)/2$, with a probability of $1/4,3/4$. Appendix Q3 uses the sum of the first 48 terms of $K(u)-K(0)=\sum_{j\ge1}u^j/[2j(2j-1)]$ and the geometric tail bound to place this true deficit ratio between $0.48851332$ and $0.48851333$. Thus, the question in [Section 120](proof.md#s120) regarding "whether it can exceed $7/30$" receives a positive answer. The precise $C_{\rm Bool}$ still has a gap.

Two endpoint noise inequalities yield an explicit multiple of the noise-stability deficit and a Fourier-tail bound. For nontrivial correlation, equality in the first bound forces a signed coordinate.