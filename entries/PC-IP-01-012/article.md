# Power-mean ratios with prescribed weights

Yang-Guang Yang

## Question

Which data minimize and maximize a power-mean ratio at fixed weights and range?

## Result and approach

Fix positive weights summing to one, and require both endpoints of $[1,h]$ to occur, with $h>1$. For $r>s$ let $P_t$ denote the weighted power mean, with the geometric mean at zero. For each ordering $p,q$ of the two smallest weights, put those weights at $1,h$ and set every remaining argument to
$$
c=\left(\frac{p+qh^r}{p+qh^s}\right)^{1/(r-s)}.
$$
The smaller of the two ratios $P_r/P_s$ is the minimum. For the maximum it suffices to use endpoints and enumerate the attainable nonempty proper subset sums of the weights. Varying a single free coordinate gives a derivative with at most one sign change from negative to positive. Varying an endpoint weight then gives the ordering rule.

## Scope and attribution

The weights are fixed individually. A continuous optimization over the total endpoint weight would give a different discrete problem.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
