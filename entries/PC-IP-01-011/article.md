# The information interval at two fixed distances

Yang-Guang Yang

## Question

What Jensen–Shannon divergences are possible when total variation and half the triangular discrimination are fixed?

## Result and approach

Let $M=(P+Q)/2$ and $X=|dP/dM-dQ/dM|/2$. Write $v=\mathbb EX$ and $s=\mathbb EX^2$. For $v^2<s<v$ put $b=s/v$, $a=(v-s)/(1-v)$ and $h(x)=((1+x)\log(1+x)+(1-x)\log(1-x))/2$. Then
$$
 \frac{v}{b}h(b)\le J(P,Q)\le
 \frac{(1-v)h(a)+(v-a)\log2}{1-a}.
$$
Quadratic Hermite interpolation at $0,b,b$ and at $a,a,1$ bounds $h$ because its third derivative is positive in the interior. The two endpoint laws have supports $\{0,b\}$ and $\{a,1\}$. Their mixtures preserve both moments. Every such law is realized using an independent fair sign $S$ and densities $1\pm SX$. The boundary cases give $h(v)$ and $v\log 2$.

## Scope and attribution

All logarithms in this comparison are natural. The construction uses a symmetric sign to realize a scalar law by two probability measures.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
