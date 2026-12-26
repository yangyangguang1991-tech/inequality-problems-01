# Positive expansions of the optimal discrete weight

Yang-Guang Yang

## Question

Does the optimal Hardy–Rellich–Birman weight have a positive expansion at every admissible lattice point?

## Result and approach

Put $b=1/p$, $s=1-b$ and $r=p-1$. For an integer $\ell\ge1$ and $p>1$, the generator is $g_n=\Gamma(n+s)/\Gamma(n-\ell+1)$. Write $(s)_\ell$ for the rising factorial. The proposed expansion, for $n\ge\ell$, is
$$
\rho_n=(s)_\ell^p n^{-\ell p}\sum_{k\ge0} A_k n^{-k},\qquad
A_0=1,\quad A_1=\ell[1+p(\ell-1)]/2,\quad A_k>0.
$$
One must take the finite difference before asserting positivity. Expand the logarithms of the shifted products in the basis of binomial polynomials in the difference variable. Products preserve positivity in that basis because the coefficient counts ordered pairs of subsets with specified union. The first nonzero difference occurs in degree $\ell$. The nearest singularity of the remaining series is $1/(\ell-1+b)$, strictly beyond $1/\ell$.

## Scope and attribution

The optimality theorem is due to Štampach and Waclawek. Their alternative weight uses a different generator. Transferring positivity between the two changes the problem.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
