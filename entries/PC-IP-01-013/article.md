# A Nesbitt sum at fixed total variation

Yang-Guang Yang

## Question

What is the least excess of the normalized Nesbitt sum at a given distance from the uniform vector?

## Result and approach

Set $u=1/n$, $B=1-u$, and let $t$ be total variation from the uniform probability vector. For $0<t<B$ choose the feasible integer $k$ nearest to $n/2+t/B$, subject to $1\le k<n$, $n-k\ge nt$ and $Bk>t$. The minimum excess is
$$
 \min_y\left(\sum_i\frac{y_i}{1-y_i}-\frac n{n-1}\right)
 =\frac{nt^2}{B(Bk-t)(B(n-k)+t)} .
$$
Strict convexity allows averaging separately above the mean and on the remaining coordinates. The resulting entries are $u+t/k$ and $u-t/(n-k)$. The denominator is a concave quadratic in $k$, giving the nearest-integer rule including ties. The uniform law gives zero excess. A vertex gives a divergent sum.

## Scope and attribution

The feasibility restrictions and possible ties between adjacent integers matter. The singular vertex is interpreted separately.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
