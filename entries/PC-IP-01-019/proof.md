# Supporting arguments

Section numbers serve as locators within the volume. The following result and its proof appear in the [article](article.md) and [typeset paper](article.pdf).

For weak added edges over a connected core the optimal connected lifts trivial over the core use one cyclic type. In separating fields two distinct added edges tie identically precisely when they are parallel and equally coupled. For arbitrary allowed fields at most one value of a single varying coupling can produce identity with a fixed competitor.

PC-IP-01-019 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

<a name="s091"></a>

## 91. Lee-Yang zeros of Ising covers

<a name="s091-00"></a>

Yusuke Watanabe conjectured that any finite cover $H$ of a ferromagnetic Ising graph $G$ satisfies $t_H\le t_G$ for the first positive zero in a uniform imaginary magnetic field. His results cover double covers and their towers and base graphs of cycle rank at most four. Proposition 3.5 proves strict monotonicity for a connected cyclic cover obtained by splitting one vertex. We use the transfer matrix to locate the passband zeros, analyze the first band edge and allow nonzero nonnegative field directions. See [Watanabe](references.md#r138) and the [one-dimensional spectral theory](references.md#r139).

<a name="s091-01"></a>

### Theorem 73

Let $G$ be a finite connected loopless graph with strictly positive ferromagnetic couplings $J_e$. Split the incident edges at one vertex into two groups with new terminals $u,v$, keeping the cell $D$ connected. Arrange $k$ copies in a ring by identifying $v$ of each cell with $u$ of the next. Denote the cover by $G_k$, so $G_1=G$. Pull back the couplings and field $it\lambda_y$ from $G$, with $\lambda_y\ge0$ and at least one weight positive. Divide the original vertex weight equally between the terminals. Let $M_{sr}(t)$ be the cell partition function with the two spins fixed to $s,r\in\{-1,1\}$, including the terminal fields. Put

$$
D_0(t)=\det M(t),\qquad f(t)=\frac{\operatorname{tr}M(t)}{2\sqrt{D_0(t)}}.
$$

For real $t$ one has $D_0(t)>0$. The value $t_*=\min\{t>0:f(t)=1\}$ exists and $g=-f'(t_*)>0$. Write $f_1^{-1}$ for the inverse of $f$ on the first band, the component of $\{|f|<1\}$ immediately to the right of $t_*$. That band contains exactly $k$ simple zeros of the partition function of $G_k$, in increasing order

$$
t_{k,j}=f_1^{-1}\!\left(\cos\frac{(2j-1)\pi}{2k}\right),\qquad 1\le j\le k.
$$

These are the first $k$ positive zeros. The first zero satisfies

$$
t_{k,1}=t_*+\frac{\pi^2}{8g k^2}+O(k^{-4}).
$$

More generally, set $\vartheta=(2j-1)\pi/(2k)$. Uniformly as $\vartheta\to0$, one has

$$
t_{k,j}=t_*+\frac{\vartheta^2}{2g}
+\left(\frac{f''(t_*)}{8g^3}-\frac1{24g}\right)\vartheta^4+O(\vartheta^6).
$$

The constants can depend on the weighted base graph, cuts, and the chosen field direction. In each passband, the zeros of layers $k$ and $k+1$ are strictly alternating. For any single-cycle connected base graph, selecting a cut on the cycle yields its entire finite connected cover. For disconnected covers that can be decomposed into these connected covers, the earliest zero is given by the longest cyclic component.

<a name="s091-02"></a>

### Trace formulas and positive determinants

Spin reversal for real $t$ gives $M_{--}=\overline{M_{++}}$ and $M_{-+}=\overline{M_{+-}}$. Pin $v$ to the negative spin by setting its activity to zero, and multiply the unit-modulus activity at $u$ by a variable $\zeta$. All other activities have modulus one. By the [boundary Lee–Yang theorem](references.md#r140) for connected graphs with positive couplings, the multiaffine partition function is nonzero for $|\zeta|\le1$, since at least one activity has modulus strictly below one. Removing a nonzero common factor gives $M_{--}+\zeta M_{+-}$. Hence $|M_{--}|>|M_{+-}|$ and $D_0(t)>0$. Summing over spins at successive junctions gives $Z_{G_k}(it\lambda)=\operatorname{tr}(M(t)^k)$. The Cayley–Hamilton identity in dimension two yields

$$
Z_{G_k}(it\lambda)=2D_0(t)^{k/2}\,\mathrm T_k(f(t)),
$$

where $\mathrm T_k(\cos\theta)=\cos(k\theta)$. The formula extends to a complex neighborhood of every real point by choosing the local square root positive at that point. Every cyclic cover here is connected. For nonreal $t$ the activities have moduli all at most one or all at least one, with at least one strict inequality. Spin reversal and the boundary theorem therefore force all zeros of $t\mapsto Z_{G_k}(it\lambda)$ to be real. For a uniform field the determinant and trace identities are those of [Watanabe, Proposition 3.5](references.md#r138).

<a name="s091-03"></a>

### Simplicity at the first band edge

We have $f(0)>1$ because the zero-field matrix has equal diagonal entries, strictly positive off-diagonal entries and positive determinant. As a function of $t$ the partition function of the base graph is an even entire function of exponential type. The all-positive spin configuration has nonzero value on $\sum_y\lambda_y\sigma_y$, so the second derivative at zero is strictly negative. A zero-free function of this type would have the Hadamard factorization $e^{a+bt}$, which by evenness would make it constant. Therefore, there exists a positive real root at point $f=0$. Thus, there must have been the first $f=1$ point $t_*$ earlier.

At point $-1<f(t_0)<1$, assume that the order of vanishing of $f-f(t_0)$ is $m\ge2$. The real analytic inversion can be written as $f-f(t_0)=a\,w^m$ in a complex neighborhood, where $a$ is real and non-zero, $w$ is an analytic local coordinate that maps the real axis to the real axis, and $w(t_0)=0$, $w'(t_0)=1$. For this coordinate take the analytic $m$th root of the Taylor factor whose constant term is one. The Chebyshev roots $\cos((2j-1)\pi/(2k))$ over all $k$ form a dense subset of $(-1,1)$. If $m=2$, there always exists a neighboring horizontal line on one side that yields a non-real root. If $m\ge3$, non-real roots occur on either side. By the trace formula, this would be a non-real root of some $Z_{G_k}$, which is contradictory. Therefore, $f'$ is non-zero everywhere within the passband. At the first $f=1$ point, $f>1$ approaches from the left. If $m=2$, it can only be a local minimum. In this case, the Chebyshev root approaching 1 from below yields non-real roots. $m\ge3$ is also contradictory. Therefore, $m=1$ and the derivative is strictly negative.

Simultaneous approximation brings the finitely many phases $e^{it\lambda_y/2}$ arbitrarily close to one for arbitrarily large positive $t$. Apply the pigeonhole principle to integer multiples on the torus, taking multiples of a period if there is an exact return. Thus $f(t)>1$ recurs arbitrarily far out. Each positive component of $\{|f|<1\}$ is a bounded interval. The derivative is nonzero in its interior, so the two endpoint values must be different and equal to $1$ and $-1$ in some order. On the first band $f$ decreases from $1$ to $-1$ and no zero precedes it. On every band the zeros of successive Chebyshev polynomials interlace, and inversion preserves interlacing. The fraction of first-band zeros up to $t$ differs from $\arccos f(t)/\pi$ by at most $1/(2k)$, by rounding $k\arccos f(t)/\pi$ to the nearest integer. Substitution of the Taylor series of $\cos\vartheta$ into the analytic inverse at $f(t_*)=1$ gives the two stated coefficients with remainder $O(\vartheta^6)$.

Deleting a cycle edge from a connected unicyclic graph leaves a tree. A finite cover of that tree is a union of disjoint copies. Restoring the edge specifies a permutation of the copies whose cycles are precisely the components described above.