# Boolean noise deficit

PC-IP-01-O025 · Boolean analysis

Does the stated coefficient give a universal lower bound on the balanced Boolean information deficit in terms of the noise-stability deficit?

Let $f$ be balanced on the uniform sign cube. Pass the input $X$ through independent noise of common correlation $\rho$ to obtain $Y$. With natural logarithms and $0<|\rho|<1$, the proposed estimate is
$$
 I(X_i;Y)-I(f(X);Y)\ge C_*\bigl(\rho^2-\mathbb E(T_\rho f)^2\bigr),
\qquad 0.37507373594<C_*<0.37507373595 .
$$
Two endpoint moments constrain the law of $(T_\rho f)^2$. An optimal tangent inequality in that scalar problem yields the coefficient. Parseval then shows that equality requires all Fourier mass in degree one, and the Boolean range forces a single signed coordinate.

[Definition and assumptions](../../entries/PC-IP-01-025/proof.md#s118) · [Article](../../entries/PC-IP-01-025/article.md) · [Problem](../../entries/PC-IP-01-025/README.md)
