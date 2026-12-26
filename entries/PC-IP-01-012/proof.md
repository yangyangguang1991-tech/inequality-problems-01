# Supporting arguments

PC-IP-01-012 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

<a name="s007"></a>

## 7. Power-mean ratios with prescribed weights

<a name="s007-01"></a>

### Extremal power-mean ratios at fixed weights

Let $n\ge2$, $w_i>0$, $\sum w_i=1$ and impose $\min x_i=1$, $\max x_i=h>1$. Write $S_t=\sum w_i x_i^t$, $P_t=S_t^{1/t}$, with $P_0=\exp(\sum w_i\log x_i)$. Fix real $r>s$.

For the minimum of $P_r/P_s$ take the two smallest weights at the two endpoints, testing both assignments. If the endpoint weights are $p,q$ in order, all remaining coordinates equal
$$
c=\left(\frac{p+qh^r}{p+qh^s}\right)^{1/(r-s)} .
$$
Take the smaller resulting ratio. Every minimizing assignment, including ties and permutations of equal weights, is obtained this way. For the maximum use endpoints only. Maximize $M_r(T)/M_s(T)$ over nonempty proper subsets $J$, with $T=\sum_{i\in J}w_i$, $M_t(T)=(1+T(h^t-1))^{1/t}$ and $M_0(T)=h^T$. The indices in $J$ take value $h$.

**Proof.** Fix one coordinate at each endpoint. For a free coordinate $z=x_i$ the derivative of $\log(P_r/P_s)$ has the sign of $z^{r-s} S_s^{(-i)}-S_r^{(-i)}$, where the superscript deletes that coordinate. The derivative is negative at one, positive at $h$ and changes sign once. Thus every maximum has only endpoint coordinates. At a minimum every free coordinate is interior and equals $(S_r/S_s)^{1/(r-s)}$. Cancellation of the common interior contribution gives the stated formula for $c$. If $n=2$, there are no free coordinates and only the two assignments need comparison.

To compare endpoint masses move weight from the interior value to one or the other endpoint, keeping the other endpoint mass fixed and reoptimizing $c$. The partial derivatives of the minimized log ratio are $V(1),V(h)$ where
$$
V(z)=\frac{z^r-c^r}{rS_r}-\frac{z^s-c^s}{sS_s}.
$$
Use the logarithmic limit at exponent zero. The implicit derivative through $c$ vanishes by stationarity. Since $V(c)=0$ and $V'(z)=z^{s-1}(z^{r-s}-c^{r-s})/S_r$, $V$ decreases up to $c$ and increases thereafter. In particular both endpoint values of $V$ are strictly positive. Replacing either endpoint mass by a smaller unused weight therefore lowers the optimum. This proves the assertion. See [Cargo and Shisha](references.md#r14) for background.

For the minimum, assign the two smallest weights to opposite endpoints in both possible orders. All remaining arguments take a common value. The maximum reduces to endpoint assignments.