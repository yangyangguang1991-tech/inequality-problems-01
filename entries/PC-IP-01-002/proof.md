# Supporting arguments

PC-IP-01-002 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

<a name="s003"></a>

## 3. Integrality of a rescaled weight

<a name="s003-00"></a>

Theorem 5 and Remark 6(b) of the earlier preprint [R3](references.md#r3) concern a different quadratic weight. Set $X_m=\sum_{j=-\ell}^{\ell}(-1)^j\binom{2\ell}{\ell+j}j^m$ and let $s_1(\ell,J)$ denote a signed Stirling number of the first kind. Equation (24) there gives $r_k=\sum_{m=2\ell}^k\binom{J-1/2}{m}s_1(\ell,J)X_m$, where $J=\ell+m-k$. It suffices to sum over even $m$ with $1\le J\le\ell$. The cited paper proves $r_k>0$ ( $\ell\ge2,\ k\ge2\ell$).

<a name="s003-01"></a>

### Theorem 2

In the above range, $4^{k-\ell}r_k$ is a positive integer. The proof is as follows. $4^m\binom{J-1/2}{m}$ is the coefficient of $(1+4z)^J(1+4z)^{-1/2}$, and the coefficient of the latter factor is the signed central binomial coefficient. Therefore, the denominator contains at most the prime factor 2. On the other hand, $[t^m](-1)^\ell(\sinh t)^{2\ell}=2^{m-2\ell}X_m/m!$. By $\sinh^2t=(\cosh(2t)-1)/2$, the 2-adic valuation of the $t^{2j}$ term is $2j-1-v_2((2j)!)=s_2(2j)-1\ge0$, and $s_2$ is the binary digit sum. Thus every coefficient is a 2-adic integer. Multiplying the indicated coefficient by the odd integer $\prod_{v=0}^{m-1}(2J-1-2v)$, we obtain $4^{m-\ell}\binom{J-1/2}{m}X_m$. Thus the number is integral at every prime, hence is an integer. Summation after multiplying by $4^{k-m}s_1(\ell,J)$ yields the result.

The same proof also gives $4^{k-\ell}r_k\equiv[t^k](\sum_{h\ge1}t^{2^h})^\ell\pmod2$. Only the term with $m=k$ can be odd, while the coefficient of $\sinh^2 t$ is a 2-adic unit precisely when the positive degree is $2^h,\ h\ge1$. In particular, $k=2\ell$ always yields an odd number. The cited source supplies the expansion, its positivity and optimality of the weight. The argument here treats the denominator and parity in that normalization.

Scaling coefficient k by four to the power k minus the order gives an integer. Its parity is determined by a binary generating series.