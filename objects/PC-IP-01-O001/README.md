# Optimal discrete weight

PC-IP-01-O001 · Discrete analysis

Does the optimal Hardy–Rellich–Birman weight have a positive expansion at every admissible lattice point?

Put $b=1/p$, $s=1-b$ and $r=p-1$. For an integer $\ell\ge1$ and $p>1$, the generator is $g_n=\Gamma(n+s)/\Gamma(n-\ell+1)$. Write $(s)_\ell$ for the rising factorial. The proposed expansion, for $n\ge\ell$, is
$$
\rho_n=(s)_\ell^p n^{-\ell p}\sum_{k\ge0} A_k n^{-k},\qquad
A_0=1,\quad A_1=\ell[1+p(\ell-1)]/2,\quad A_k>0.
$$
One must take the finite difference before asserting positivity. Expand the logarithms of the shifted products in the basis of binomial polynomials in the difference variable. Products preserve positivity in that basis because the coefficient counts ordered pairs of subsets with specified union. The first nonzero difference occurs in degree $\ell$. The nearest singularity of the remaining series is $1/(\ell-1+b)$, strictly beyond $1/\ell$.

[Definition and assumptions](../../entries/PC-IP-01-001/proof.md#s001) · [Article](../../entries/PC-IP-01-001/article.md) · [Problem](../../entries/PC-IP-01-001/README.md)
