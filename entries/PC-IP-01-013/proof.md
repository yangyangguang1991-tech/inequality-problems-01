# Supporting arguments

PC-IP-01-013 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

<a name="s007"></a>

## 7. A Nesbitt sum at fixed total variation

<a name="s007-02"></a>

### The exact deficit at fixed distance

For a probability vector $y$ of length $n\ge2$ set $u=1/n$, $B=1-u$ and $t=\tfrac12\sum_i |y_i-u|$. For $0<t<B$ the least possible value of $\sum_i y_i/(1-y_i)-n/(n-1)$ is
$$
\frac{n t^2}{B(Bk-t)(B(n-k)+t)} .
$$
Choose a nearest integer to $n/2+t/B$ among those satisfying $1\le k\le n-1$, $n-k\ge nt$ and $Bk>t$. Both feasible choices in a tie give equality.

**Proof.** Let $k$ count the entries greater than $u$. Their sum is $ku+t$ and the remaining sum is $(n-k)u-t$. By strict convexity of $x/(1-x)$, both groups must be constant at equality. The two values are $u+t/k$ and $u-t/(n-k)$, with feasibility exactly as stated. Substitution gives the displayed fraction. Its denominator is a concave quadratic in $k$ with maximum at the indicated real number. When $t=0$ the gap vanishes. At $t=B$ the vector is a point mass and the sum diverges. Compare [the earlier Nesbitt bound](references.md#r15).

The minimum reduces to a finite choice of the number of coordinates above the mean, with constant entries on either side.