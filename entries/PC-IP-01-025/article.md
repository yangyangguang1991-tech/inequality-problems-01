# A deficit in balanced Boolean information

Yang-Guang Yang

## Question

Does the stated coefficient give a universal lower bound on the balanced Boolean information deficit in terms of the noise-stability deficit?

## Result and approach

Let $f$ be balanced on the uniform sign cube. Pass the input $X$ through independent noise of common correlation $\rho$ to obtain $Y$. With natural logarithms and $0<|\rho|<1$, the proposed estimate is
$$
 I(X_i;Y)-I(f(X);Y)\ge C_*\bigl(\rho^2-\mathbb E(T_\rho f)^2\bigr),
\qquad 0.37507373594<C_*<0.37507373595 .
$$
Two endpoint moments constrain the law of $(T_\rho f)^2$. An optimal tangent inequality in that scalar problem yields the coefficient. Parseval then shows that equality requires all Fourier mass in degree one, and the Boolean range forces a single signed coordinate.

## Scope and attribution

The endpoint inequalities are due to Javanmard, Mirrokni and Woodruff. Optimality for a relaxed scalar problem need not imply optimality among Boolean functions.

## Integer-order deficits using a stronger endpoint

There is a further consequence of [Vu Khac Ky, Higher-Order Noise Stability on the Boolean Cube, Theorem 1.2](https://arxiv.org/pdf/2612.24787#page=2). We take the preprint's computer-assisted comparison as an external input only in this section. Its critical order $p_3$ lies between $9.86$ and $9.87$. Apply the asymmetric comparison to $(1+f)/2$ and $(1-f)/2$ and add. In the notation of the supporting proof this gives
$$
\mathbb E K_b(U)\le K_b(u_0),\qquad 9<b\le p_3,\quad U=(T_\rho f)^2,\quad u_0=\rho^2,
$$
for balanced sign functions. Here $K_b(u)=2^{-b}((1+\sqrt u)^b+(1-\sqrt u)^b)/(b-1)-1/(b-1)$. For a negative correlation reflect the input signs. The argument below is a scalar implication and does not require the stability constants in that paper.

**Proposition.** For each integer $4\le q\le9$ and $9<b<10$, the single displayed moment constraint at $b$ implies
$$
K_q(u_0)-\mathbb E K_q(U)\ge
\frac q{2^q}\left(1-\frac{(q-2)(q-3)}{(b-2)(b-3)}\right)(u_0-\mathbb E U).
$$
This coefficient is best possible for that scalar constraint alone. In particular $b=19/2$ gives a positive coefficient $81/33280$ at $q=9$ under the cited Boolean result. The choice $b=p_3$ gives a stronger one.

**Proof.** In the series $K_b(u)=K_b(0)+\sum_{j\ge1}A_{b,j}u^j$ all coefficients are positive. After the first ten factors the falling product for $\binom b{2j}$ acquires negative factors in pairs. At integer $q$ the series stops after $\lfloor q/2\rfloor$. Subtract the proposed coefficient times $u$ from $K_q$, calling the result $G$. The first two ratios of positive-degree coefficients of $G$ to those of $K_b$ agree, by $A_{b,2}/A_{b,1}=(b-2)(b-3)/12$. Up to the last nonzero coefficient of $G$ each subsequent ratio is obtained by multiplying by
$$
\frac{(q-2j)(q-2j-1)}{(b-2j)(b-2j-1)}\le1 .
$$
All later ratios vanish. Pairing opposite index orders in the derivative of $G'/K_b'$ shows that this ratio is nonnegative and nonincreasing. Hence $G\circ K_b^{-1}$ is increasing and concave, also at the endpoints by continuity. Jensen proves the result.

For sharpness take $U$ equally likely to be zero or $2t$, and choose $u_0$ by $K_b(u_0)=\mathbb E K_b(U)$. As $t$ decreases to zero,
$$
u_0=t+(A_{b,2}/A_{b,1})t^2+O(t^3).
$$
The quotient of deficits tends to $A_{q,1}-A_{q,2} A_{b,1}/A_{b,2}$, which is the displayed coefficient. Realization of these scalar laws by noisy Boolean functions is not asserted. The order-one information estimate in the main result retains its own original inputs.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
