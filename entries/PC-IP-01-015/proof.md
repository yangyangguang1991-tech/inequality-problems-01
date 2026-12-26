# Supporting arguments

PC-IP-01-015 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

<a name="s060"></a>

## 60. A sharp correction to a distance quadratic form

<a name="s060-00"></a>

Peter Graham represents points in a class of polyhedra by pairs of probability distributions on the line with a common mean. His construction of an ellipsoid through the vertices uses a distance form $F$ and a correction $\epsilon H$ within groups of coordinates of the same sign at the same position. He takes $\epsilon=h_*/4$, where $h_*$ is the minimum gap. See [Graham, Section 3, equations (1) and (2)](references.md#r86) and [his description of the construction](references.md#r87). We determine the sharp range for this correction.

Let $s_1<\cdots<s_L$, with $L\ge2$, and put $h_i=s_{i+1}-s_i$. Write $\xi=(u,v)$ for two variations, each of total mass zero. Let $A_i,B_i$ be the respective cumulative variations through $s_i$, with $A_0=A_L=B_0=B_L=0$. Equality of the first moments is equivalent to $\sum_{i<L}h_i(A_i-B_i)=0$. Write $s(j)$ for the position of a coordinate. Define

$$
D(u,v)=\sum_{i,j}|s(i)-s(j)|u_i v_j,\qquad F=D(u,u)+D(v,v)-D(u,v).
$$

Within each distribution, group the coordinates at a common position. For a group $C$ write $m_C=|C|$ and $a_C=\sum_{i\in C}\xi_i$. Set $H=\sum_C\sum_{i<j\in C}\xi_i\xi_j$ and $\Phi_\epsilon=F+\epsilon H$.

<a name="s060-01"></a>

### Theorem 46

For fixed positive gaps define

$$
\gamma(h)=\min_{\substack{x\ne0\\x_0=x_L=0}}\frac{\sum_{i=1}^{L-1}h_i x_i^2}{\sum_{i=1}^L(x_i-x_{i-1})^2}.
$$

Suppose $m_C\le M$ for every group, with $M\ge2$ an integer. For every $\epsilon>0$ and every variation preserving both total masses and equality of means,

$$
-\Phi_\epsilon(\xi)\ge\min\{\epsilon/2,\ M\gamma(h)-(M-1)\epsilon/2\}\|\xi\|_2^2.
$$

The coefficient is sharp over all models satisfying the cap. Strict negative definiteness holds uniformly over these models exactly for $0<\epsilon<2M\gamma(h)/(M-1)$. The optimal choice is $\epsilon=2\gamma(h)$, with coefficient $\gamma(h)$. When $M=1$, the correction vanishes and the best uniform coefficient is still $\gamma(h)$.

**Proof.** Split each distance into the intervening gaps. The zero mass of both variations gives $D(u,v)=-2\sum_{i<L}h_i A_iB_i$. Let $S=\sum_C a_C^2$. Then $2H=S-\|\xi\|^2$ and $S\le M\|\xi\|^2$. Since the group sums are the successive differences of $A$ and $B$, with zero for an absent group, the two Dirichlet inequalities give

$$
-F=\sum_{i<L}h_i(A_i^2+B_i^2)+\sum_{i<L}h_i(A_i-B_i)^2\ge\gamma(h)S .
$$

It follows that $-\Phi_\epsilon\ge(\epsilon/2)\|\xi\|^2+(\gamma(h)-\epsilon/2)S$. Use $S\ge0$ for a nonnegative coefficient of $S$ and $S\le M\|\xi\|^2$ otherwise.

For sharpness place $M$ coordinates at every position in each distribution, with the uniform distribution on each list as the base point. The two lists have equal means. Vary two coordinates in one group by $+1,-1$. All group sums vanish, giving the coefficient $\epsilon/2$. Next take a minimizer $(x_0,\ldots,x_L)$ for the finite Dirichlet quotient, set $A=B=x$ and split each difference equally among the $M$ coordinates of the corresponding group. Then $S=M\|\xi\|^2$ and the second coefficient is attained. Both variations preserve the constraints and small multiples stay feasible. The second construction alone works for $M=1$. For $M\ge2$ the two affine bounds intersect at their optimal minimum.

<a name="s060-02"></a>

### When only a minimum spacing is given

The Dirichlet path matrix has eigenvectors $(\sin(ki\pi/L))_{1\le i<L}$ with eigenvalues $2-2\cos(k\pi/L)$ for $1\le k<L$. Its largest eigenvalue is $\lambda_L=2+2\cos(\pi/L)$. Hence $\gamma(h)\ge h_*/\lambda_L$, with equality for equal gaps. For $M\ge2$ the sharp upper threshold given only $h_*,L,M$ is $2Mh_*/[(M-1)(2+2\cos(\pi/L))]$. Every finite model admits $\epsilon=h_*/2$. As $L$ and $M$ tend to infinity the thresholds tend to $h_*/2$, proving that no larger multiple works for all finite models. For unequal gaps, multiply the path matrix on both sides by $\operatorname{diag}(h_i^{-1/2})$. The reciprocal of the largest eigenvalue is $\gamma(h)$.

<a name="s060-03"></a>

### The threshold for a fixed set of groups

Let $\mathcal L$ be the space of aggregate variations preserving both total masses and equality of first moments, with absent groups fixed at zero. Assume a strictly positive feasible base point on the retained coordinates. For fixed $a_C$, equal allocation in each group minimizes $\|\xi\|^2$ at $\sum_C a_C^2/m_C$. Since $\epsilon>0$, this also minimizes $-\Phi_\epsilon$. Thus the upper endpoint of strict negative definiteness is

$$
\inf_{\substack{a\in\mathcal L\\\sum_C(1-1/m_C)a_C^2>0}}
\frac{4\sum_{i<L}h_i(A_i^2+B_i^2-A_iB_i)}
{\sum_C(1-1/m_C)a_C^2}.
$$

The infimum of the empty set is $+\infty$. The numerator is positive definite in the aggregate variations. On its unit sphere the denominator attains a maximum by compactness. If this maximum is positive, an equally split maximizing vector gives a null direction at the finite threshold. For a nonzero variation with all group sums zero we have $-\Phi_\epsilon=(\epsilon/2)\|\xi\|^2>0$. This accounts for the directions lost in passing to group sums.

<a name="s061"></a>

## 61. Prior work on covering costs and distance forms

<a name="s061-01"></a>

### The distance identity

The distance identity and the original perturbation are due to [Peter Graham](references.md#r86). See also [the author’s description](references.md#r87). The perturbation range here is derived for the tangent variations specified in [Section 60](proof.md#s060).

<a name="s061-02"></a>

### Spacing and multiplicity

The minimum gap gives a lower estimate for the weighted Dirichlet numerator. The factor from the group size enters only when the aggregate norm is compared with the full norm.

<a name="s061-03"></a>

### Two extremal directions

A variation of zero sum in one nontrivial group tests the within-group term. Equal variations in the two lists, with equal distribution within each group, test the path quotient. The latter variation automatically respects the equal-mean constraint.

<a name="s061-04"></a>

### Fixed groups and the universal bound

The universal bound takes the worst case over group patterns satisfying the multiplicity restriction. The fixed-group quotient instead uses the given aggregate subspace, which can exclude the universal extremizing direction.
