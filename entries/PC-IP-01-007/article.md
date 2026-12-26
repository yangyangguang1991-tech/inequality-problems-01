# Common scales for covers of a simplex

Yang-Guang Yang

## Question

What scale is optimal with D + k copies of a simplex on D vertices when D is at least k squared or at least 4k minus 4, and with seven or eight copies of a tetrahedron?

## Result and approach

Put $D=n+1$. For $D\ge2$, $k\ge1$ and $D\ge k^2$, take $k$ positive integers $h_j$ differing by at most one and summing to $D$. For the standard simplex the proposed value is
$$
 \Gamma_{D+k}(\Delta_{D-1})=1-\frac1{D-k+\sum_{j=1}^k h_j^{-1}}.
$$
A barycentric description assigns mandatory copies to vertices. The remaining copies determine a finite optimization. For $D=4$ and three or four extra copies the quadratic range does not apply. The proof treats those cases separately.

## Scope and attribution

The copies have a common positive scale and fixed orientation. Optimizing their total cost with variable scales gives a different problem.

## Related results and attribution

The cases of $n+3$ copies in dimension $n$ and of seven copies of a tetrahedron overlap with results reported by [Matteo Fischetti](https://doi.org/10.5281/zenodo.25008484). The first corresponds to $k=2$, and the second has scale $7/11$. See also the [problem listing](https://aiproofwatch.com/problems/simplex-covering-scale). We make no priority claim for these cases. The arguments here stand independently of any external formalization. The partitions with general $k$ and the eight-copy case require their own proofs.

The general rationality and attainment results for rational polytopes of [Liu, He and Wu](https://doi.org/10.3390/math14234364) provide background for this covering problem. The exact numerical comparisons here require additional geometric arguments.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
