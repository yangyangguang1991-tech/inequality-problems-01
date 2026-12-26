# Supporting arguments

PC-IP-01-011 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

<a name="s006"></a>

## 6. The information range determined by two moments

> Use natural logarithms. The scalar contrast lies in the closed unit interval.

<a name="s006-00"></a>

For probability measures $P,Q$ put $M=(P+Q)/2$, $X=|dP/dM-dQ/dM|/2$. Then $0\le X\le1$. Let $v=\mathbb E_M X$ be total variation, $s=\mathbb E_M X^2$ half the triangular discrimination, and
$$
h(x)=\tfrac12((1+x)\log(1+x)+(1-x)\log(1-x)).
$$
Use $0\log0=0$. The Jensen–Shannon divergence is $J=\mathbb E_M h(X)$. Conversely, given any law for $X$ on the unit interval, take an independent fair sign $S$ and use densities $1+SX,1-SX$ relative to their joint law. Both integrate to one. The feasible moments are exactly $0\le v\le1$, $v^2\le s\le v$, by Jensen, $X^2\le X$ and the constructions below.

**Exact range.** For $v^2<s<v$ put $b=s/v$ and $a=(v-s)/(1-v)$, so $0<a<v<b<1$. Then
$$
L=\frac vb h(b)\le J\le U=\frac{(1-v)h(a)+(v-a)\log2}{1-a}.
$$
The unique laws of the contrast at equality have supports $\{0,b\}$ for $L$ and $\{a,1\}$ for $U$. Their probabilities at $b$ and at one are $v/b$ and $(v-a)/(1-a)$, respectively. Mixing these laws realizes the closed interval. On the boundary $s=v^2$ the contrast is constant and $J=h(v)$. When $s=v$ it is binary and $J=v\log2$. These formulas agree at the corners.

**Interpolation and sharp remainders.** Let $q_-,q_+$ be the quadratic Hermite interpolants of $h$ at $0,b,b$ and $a,a,1$, respectively. Since $h'''(x)=2x/(1-x^2)^2>0$ on the open interval, $q_-\le h\le q_+$, strictly off the nodes. Only continuity at one is needed when it occurs as a simple endpoint node, by the repeated Rolle argument for the interpolation remainder. The expectation of a quadratic is fixed by $v,s$, so evaluation at the corresponding two-point laws gives the bounds. In fact,
$$
J-L\ge c_-\mathbb E[X(X-b)^2],\qquad
U-J\ge c_+\mathbb E[(1-X)(X-a)^2],
$$
where $c_-=(b h'(b)-2h(b))/b^3$ and $c_+=q_+(0)/a^2$. These positive coefficients are the third divided differences at $0,0,b,b$ and $0,a,a,1$, respectively. The cubic $q_-+c_-x(x-b)^2$ interpolates $h$ twice at zero and at $b$. The cubic $q_+-c_+(1-x)(x-a)^2$ interpolates it at $0,a,a,1$. The signs follow from $h''''(x)=2(1+3x^2)/(1-x^2)^3>0$ and the corresponding fourth-degree nodal products. In the upper inequality, equality of the cubic and $h$ restricts the support to $\{0,a,1\}$. The identity $\mathbb E[(1-X)(X-a)]=0$ then excludes positive mass at zero.

Neither coefficient can be increased at fixed interior moments. For the lower bound use the two-point law of mean $v$ on $\{t,(s-vt)/(v-t)\}$. Its second moment is $s$. As $t\downarrow0$ the corrected error is $O(t^2)$ by double contact, while $\mathbb E[X(X-b)^2]$ has a strictly positive linear term. For the upper bound assign mass $\eta$ at zero, mass $(1-\eta-v)/(1-d)$ at $d=(v-s)/(1-\eta-v)$, and the rest at one. All weights are positive for small $\eta>0$ and the moments are unchanged. The corrected error is $O(\eta^2)$ while the remainder factor is at least $\eta a^2$.

For a uniform contrast, $v=1/2$, $s=1/3$ and $J=\log2-1/2$. The interval is approximately $[0.18193948,0.21576155]$, narrowing to $[0.18674954,0.20514286]$ with the corrections.

**Binary prediction.** For prior $\pi$ use $X=|2\Pr(Y=1\mid Z)-1|$. The Bayes error and minimum squared prediction risk are $(1-v)/2$ and $(1-s)/4$. Feasibility requires $v\ge|2\pi-1|$. If $v>0$, an independent sign of mean $(2\pi-1)/v$ gives the posterior $(1+SX)/2$ with the correct prior. If $v=0$, take the constant posterior $1/2$. Mutual information is $H(\pi)-\log2+\mathbb E h(X)$, where $H$ denotes binary entropy. For related work see [multiple divergence constraints](references.md#r11), [total variation](references.md#r12) and [triangular discrimination](references.md#r13).

Two extremal laws for a scalar likelihood contrast give the exact interval, including all boundary points and all values between the endpoints.