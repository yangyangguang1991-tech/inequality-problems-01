# Nesbitt excess

PC-IP-01-O013 · Inequalities

What is the least excess of the normalized Nesbitt sum at a given distance from the uniform vector?

Set $u=1/n$, $B=1-u$, and let $t$ be total variation from the uniform probability vector. For $0<t<B$ choose the feasible integer $k$ nearest to $n/2+t/B$, subject to $1\le k<n$, $n-k\ge nt$ and $Bk>t$. The minimum excess is
$$
 \min_y\left(\sum_i\frac{y_i}{1-y_i}-\frac n{n-1}\right)
 =\frac{nt^2}{B(Bk-t)(B(n-k)+t)} .
$$
Strict convexity allows averaging separately above the mean and on the remaining coordinates. The resulting entries are $u+t/k$ and $u-t/(n-k)$. The denominator is a concave quadratic in $k$, giving the nearest-integer rule including ties. The uniform law gives zero excess. A vertex gives a divergent sum.

[Definition and assumptions](../../entries/PC-IP-01-013/proof.md#s007) · [Article](../../entries/PC-IP-01-013/article.md) · [Problem](../../entries/PC-IP-01-013/README.md)
