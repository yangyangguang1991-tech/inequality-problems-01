# Integrality and parity of a discrete weight

Yang-Guang Yang

## Question

What denominator clears the quadratic coefficients in Remark 6 of the earlier expansion problem?

## Result and approach

Use the convention of the cited expansion for the signed Stirling numbers of the first kind. For $\ell\ge2$ and $k\ge2\ell$, the proposed arithmetic refinement is
$$
4^{k-\ell}r_k\in\mathbb Z_{>0},\qquad
4^{k-\ell}r_k\equiv[t^k]\left(\sum_{h\ge1}t^{2^h}\right)^\ell\pmod 2 .
$$
The half-integer binomial series excludes odd primes from the denominators. The coefficient of degree $2j$ in $\sinh^2t$ has 2-adic valuation $s_2(2j)-1$, where $s_2$ is binary digit sum. After scaling, only the highest summation index can contribute to parity. In particular the leading rescaled coefficient is odd.

## Scope and attribution

The expansion and positivity are inputs from the source. The arithmetic statement concerns only its specified normalization.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
