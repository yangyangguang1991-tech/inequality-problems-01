# Support budgets and jumps for independent sums

Yang-Guang Yang

## Question

How does the maximum probability that a scaled observation exceeds the sum of independent copies depend on support and scale?

## Result and approach

Take independent copies $X_0,\ldots,X_r$ of a nonnegative random variable. Write $S_r(c)$ for the supremum of $\Pr(X_1+\cdots+X_r<cX_0)$ over their common law. For $r\ge2$ and $1<c\le\sqrt2$ the proposed plateau is
$$
 S_r(c)=\max_{t>0}\frac{t(1+rt)}{(1+t)^{r+1}-1}.
$$
The strict comparison admits a finite poset reduction for specified supports. The support constraint changes the limiting problem. The golden-ratio calculation additionally imposes a ratio bound on the positive support, so its value cannot be read as the unrestricted $S_r$. Weak Perron numbers below the number of summands are precisely the positive finite feasibility thresholds in that range. Every genuine jump has a finite certificate involving two empirical optima. Polynomial labels suffice to witness the right limit.

## Scope and attribution

Bellec and Fritz posed the extremal question. Zaytsev and Bellec established specific values and jumps. Wu and Peng obtained the two-summand endpoint constant and studied one-scale jumps. Support restrictions and strict inequality matter.

## Effective continuity at algebraic parameters

The modulus in Section 85 extends to every real algebraic $c\in(0,r)$ that is not an algebraic integer or has a conjugate of modulus greater than $c$. This includes algebraic integers that could occur as nonleading eigenvalues.

**Proof.** Let $P$ be the primitive irreducible integer polynomial of $c$ with leading coefficient $a>0$, and roots $c=c_1,\ldots,c_d$. Set

$$
B=\max\{2,\ a\prod_{j=1}^d(r+|c_j|)\}.
$$

Each candidate threshold $\lambda$ in the empirical problem with $m$ labels is the spectral radius of a nonnegative integer matrix of size at most $m$ with row sums at most $r$. Its minimal polynomial $Q$ is monic of degree at most $m$, all its roots having modulus at most $\lambda$. By hypothesis $c$ cannot itself be a spectral radius of this kind. Nevertheless $Q$ can equal $P$. For example the eigenvalues of the symmetric two by two matrix with diagonal entries two and one and both off-diagonal entries one are the two roots of $X^2-3X+1$. Only the larger root is its spectral radius. Choose a computable rational $0<\eta<1$ below the distances from $c$ to its distinct conjugates, imposing only the unit cap in degree one. If $Q=P$, then $|c-\lambda|>\eta$. If $Q\ne P$, the nonzero integer resultant gives

$$
1\le a^{\deg Q}\prod_j |Q(c_j)|\le |c-\lambda|\,B^m
$$

since $r+c>1$. Thus $U_m$ is constant within radius $\min(\eta,B^{-m})$ about $c$ inside $(0,r)$. For sufficiently small $h>0$ take $m=\lfloor\log(1/h)/(2\log B)\rfloor\ge r+1$. The one-sided empirical error of Section 85 gives

$$
S_r(c+h)-S_r(c-h)\le \binom{r+1}{2}/m.
$$

This excludes jumps at the stated parameters. It leaves open which admissible spectral radii yield genuine jumps. The two-summand endpoint coefficient is due to Peiwei Wu and Qian Peng. Their [one-scale paper](https://doi.org/10.5281/zenodo.24710718) treats laws on $[a,1]$ with $ca>1$. This is exactly the strict support-ratio restriction here after rescaling. Theorems 3 and 4 give the finite reduction and jump set. Corollaries 6 and 7 give the endpoint value, nonattainment and an unrestricted lower bound. We give a separate derivation and analyze the plateau heights and jump asymptotics.

## Exactly which thresholds can finite systems produce?

For the strict constraints of Section 85 with fixed $r\ge2$, the set of attainable positive thresholds below $r$ is exactly the set of weak Perron numbers in $[1,r)$. Equivalently these are the real algebraic integers in that interval whose conjugates all have modulus at most the number itself. This completely describes the finite feasibility thresholds. It gives necessary conditions only for jumps of the optimized probability.

**Proof.** The forward implication follows by taking a strongly connected component realizing the spectral radius in Section 85. A positive radius for an integer adjacency matrix implies a directed cycle, hence radius at least one. Conversely use [Lind's theorem](https://doi.org/10.1017/S0143385700002443), in the form of [Blanc and van Santen, Theorem 3.2.4](https://algebra.dmi.unibas.ch/blanc/articles/dyndegafftriang.pdf#page=19), to realize the number as the radius of a nonnegative integral matrix $B$. Its row sums need not be bounded by $r$.

Take a positive integer vector $h$ with $Bh<rh$. For example clear denominators in $(rI-B)^{-1}\mathbf1$, positive by its convergent geometric series. Replace state $i$ by $h_i$ copies. For each copy of state $j$ prescribe $B_{ij}$ incoming edges from the group of copies of $i$. For a fixed $i$ the number of prescribed edges out of this group is $(Bh)_i<rh_i$. Distribute these edges among its copies, with at most $r$ outgoing edges per copy. Parallel edges are allowed. If $C$ is the new adjacency matrix and $L$ sums coordinates over copies of each state, then $LC=BL$. The map $L$ is onto, so the spectrum of $B$ is included in that of $C$. For the reverse radius inequality apply $L$ to a nonnegative Perron vector of $C$. Its image is nonzero and is an eigenvector of $B$ with the same eigenvalue. This proves equality of radii.

Finally add a sink with an empty row and fill each other row to sum $r$ by edges to that sink. This adds only a zero eigenvalue. Each old label now has a single prescribed win, with the $r$ summand labels given by its outgoing edges with multiplicity. The strict threshold is the desired radius. A finite system need not be optimal among competing systems even in a neighborhood of its own threshold.

## A finite witness for every genuine jump

For $0<c<r$, set $J(c)=S_r(c+)-S_r(c)$ and $n=r+1$. Let $U_m^+(c)$ denote the best fraction of prescribed ordered wins with $\kappa\le c$, using the threshold of Section 85 and $m\ge n$ equally weighted labels. This is a test on thresholds. Replacing the strict inequalities individually by weak ones at $c$ could give spurious wins. Finiteness gives $U_m^+(c)=U_m(c+)$. Then
$$
J(c)>0\quad\Longleftrightarrow\quad
a_m U_m^+(c)>U_m(c)\ \text{ for some }m\ge n .
$$
Indeed the empirical inequalities at $c$ and in the right limit give
$$
U_m^+(c)-U_m(c)/a_m\le J(c)\le U_m^+(c)/a_m-U_m(c).
$$
Both bounds converge to $J(c)$. Also $|J(c)-(U_m^+(c)-U_m(c))|\le1-a_m$ since the two one-sided empirical errors lie in the same interval. Thus there is an enumeration without false positives of all genuine jump points. For increasing $m$ test all finite thresholds at that size by exact real algebraic comparison and output those passing the strict test, suppressing duplicates. Every positive jump passes for all sufficiently large sizes. This is a positive certificate criterion and need not terminate for a prescribed continuity point.

**Polynomial witnesses on the right.** A finite win system with threshold $\kappa\le c$ admits strictly positive labels for $c+h$ on a whole interval $0<h<h_0$, given by polynomials in $h$ of degree at most $m-1$. For fixed $h>0$ put $s=c+h$. For each permitted row selection $B$ form $x_B=(sI-B)^{-1}\mathbf1$. The inverse is nonnegative with diagonal at least $1/s$ by the geometric series. If a row can be improved, choose $C$ giving all row maxima at $x_B$. Then
$$
x_C-x_B=(sI-C)^{-1}(C-B)x_B
$$
is nonnegative with a strict increase in some coordinate. Finitely many policies ensure termination at $T(x_B)=Bx_B$. A single final policy occurs along a sequence $h\downarrow0$. Its row comparisons are rational functions and so hold for all sufficiently small positive $h$, by constancy of each sign near zero. Multiply $x_B$ by $\det(sI-B)>0$, positive for $s>\kappa$ by continuity from infinity. The adjugate gives the stated polynomials and the margin in every required strict inequality is at least the determinant. Conversely such witnesses imply $\kappa\le c$ by taking the threshold inequality for every small $h$. Thus the right side of a jump test can be checked by leading nonzero coefficients.

## Finite approximation of the entire jump profile

Write $J(c)=S_r(c+)-S_r(c)$ and $j_m(c)=U_m(c+)-U_m(c)$ on $(0,r)$. Let $\epsilon_m=1-a_m$ be the empirical error, at most $\binom{r+1}{2}/m$. For any fixed subset $I$ of this interval and any real $p>1$ the following estimates hold:
$$
\begin{aligned}
\left|\sup_{c\in I}J(c)-\sup_{c\in I}j_m(c)\right|&\le\epsilon_m,\\
\left|\sum_{c\in I}J(c)^p-\sum_{c\in I}j_m(c)^p\right|
&\le 2p\,\epsilon_m^{\min(1,p-1)} .
\end{aligned}
$$
An empty supremum is taken as zero. The sums involve countably many nonzero terms. In particular the quadratic jump sum on any rational interval is computable from a single finite empirical problem with a prescribed error. The same uniform error $\epsilon_m$ controls each ordered jump size after padding by zeros.

**Proof.** The pointwise error was proved above and is uniform including at points absent from the finite threshold list. This immediately controls the supremum. For the ordered lists, any $k$ points with jumps at least $h>\epsilon_m$ have empirical jumps at least $h-\epsilon_m$ and conversely. For the power sums put $x=\max(J(c),j_m(c))$. The error in a term is bounded by $p x^{p-1}\min(x,\epsilon_m)$. For $p\ge2$ this is at most $p x\epsilon_m$. For $1<p<2$ split at $x=\epsilon_m$ to obtain $p x\epsilon_m^{p-1}$. Finally $\sum x\le2$ by monotonicity and the unit range of both functions.

For a specified resolution $h>0$, choose $m$ with $\epsilon_m<h/2$. Output the finite thresholds with $j_m(c)>h/2$. Every output is a genuine jump, and all jumps of size at least $h$ occur on the list. Thus the search is bounded as soon as a positive lower scale is prescribed. This does not give an effective test for zero jump with no promised separation. Nor does the power-sum argument pass uniformly to $p=1$, where the total mass of the jumps would be needed.

## Two-sided control at every algebraic threshold

For any real algebraic $c$ in $(0,r)$, including a possible jump point, there are computable constants $C,h_0>0$ such that for $0<h<h_0$,
$$
0\le S_r(c+h)-S_r(c+)\le\frac{C}{\log(1/h)},\qquad
0\le S_r(c)-S_r(c-h)\le\frac{C}{\log(1/h)}.
$$
Consequently a symmetric difference at a finite displacement estimates the entire jump, with error from above bounded by $2C/\log(1/h)$. No continuity promise or prior knowledge of the jump size is required.

**Proof.** In the resultant estimate above omit just the thresholds equal to $c$. For thresholds with the same minimal polynomial a resultant gives no information. Instead compute any rational $\eta>0$ below the distances from $c$ to all its distinct conjugates, using $\eta=1$ for degree one. Then the permissible radius is $\min(\eta,B^{-m})$ with $B$ as in the resultant estimate. Thus $U_m$ is constant separately on both sides in this radius, with its value at $c$ equal to its left value by strictness. Since $0\le S_r-U_m\le1-a_m$ also in each one-sided limit, the variation on either side is at most $1-a_m$. Take $m=\lfloor\log(1/h)/(2\log B)\rfloor$ as before. This proves both estimates with effective constants.

For a jump at $c$ of algebraic degree $k>r+1$ there is also the global bound
$$
J(c)\le1-a_{k-1}\le\binom{r+1}{2}/(k-1).
$$
Indeed the empirical problem at $k-1$ has no threshold of degree $k$. More generally replace $k$ by any lower bound greater than $r+1$ on the number of labels required for a realizing system. This gives an exclusion test for large jumps independent of the sizes of neighboring gaps.

## Resolving the jump profile by a common displacement

Here is a way to estimate jump moments from the original function alone without locating the jumps. For every $p>1$, extend $S_r$ constantly outside $(0,r)$ using its inner endpoint limits. Then
$$
\frac1h\int_{\mathbb R}(S_r(x+h)-S_r(x))^p\,dx
=\sum_{0<c<r}J(c)^p+
O_{p,r}\big((\log(1/h))^{-\min(1,p-1)/2}\big).
$$
In addition, for any $m\ge r+1$ and $0<h<(2r)^{-m^2}$, every interval $[x,x+h)$ contains at most one jump larger than $\epsilon_m$. Its variation differs from the largest jump there by at most $2\epsilon_m$. The convention about endpoints in this statement follows from left continuity.

**Separation.** Distinct empirical thresholds for $m$ labels have distance at least $(2r)^{-m^2}$. For distinct monic minimal polynomials take their integer resultant, an absolute product of at most $m^2$ root differences. Every factor is at most $2r$ in modulus. When the minimal polynomials coincide take the absolute discriminant instead, with at most $m(m-1)$ factors. In both cases the product is at least one, and the desired difference occurs as a factor. This also treats equal-degree conjugates without using a zero resultant.

**Variation.** Extend $U_m$ by its inner limits as well. Its increments differ from those of $S_r$ by at most $\epsilon_m$, since the pointwise errors have one sign. For such $h$ its increment is either zero or exactly one empirical jump. Each true jump differs from its empirical counterpart by at most $\epsilon_m$. This proves both interval statements, taking a largest jump of zero if there are none. Left continuity follows by uniform approximation by the left-continuous empirical functions.

Write $u,v$ for the two nonnegative increments and $w=\max(u,v)$. Then
$$
|u^p-v^p|\le p w^{p-1}\min(w,\epsilon_m)
\le p w\epsilon_m^{\min(1,p-1)}.
$$
The integral of $w$ is at most $2h$ by monotonicity, bounded range and translation. The integral of $v^p$ divided by $h$ equals the empirical jump power sum, since the corresponding intervals are disjoint. Applying the earlier power-sum bound gives total error at most $4p\epsilon_m^{\min(1,p-1)}$. Take the integer part of $\sqrt{\log(1/h)/(2\log(2r))}$ for $m$ at small $h$. The positive exponent is essential. At $p=1$ the integral measures all variation, including any continuous part.

## Isolating the continuous variation at the first power

There is a diagonal limiting procedure at power one if a shrinking cutoff is used first. Let $\nu$ be the finite variation measure of the constantly extended $S_r$, with $\nu([a,b))=S_r(b)-S_r(a)$. Write $\nu_c$ for its nonatomic part, allowing singular continuous variation. Take $m\to\infty$, $h_m=(2r)^{-2m^2}$, and let $\tau_m$ be any positive sequence tending to zero with $\epsilon_m/\tau_m\to0$. For $D_m(x)=S_r(x+h_m)-S_r(x)$ the measures
$$
h_m^{-1}(D_m-\tau_m)_+\,dx,\qquad
h_m^{-1}\min(D_m,\tau_m)\,dx
$$
converge weakly to the atomic part of $\nu$ and to $\nu_c$, respectively. In particular one can recover the continuous mass on the whole interval by the second integral without any prior list of jumps.

**Proof.** Replace the increment by the corresponding empirical increment. For the first expression the cost in total variation is at most $2\epsilon_m/\tau_m$, since the pointwise error in the numerator is at most $\epsilon_m$ and the union of the two active sets has length at most $2h_m/\tau_m$ by the first moment. For the empirical function the intervals are disjoint by separation. The result is uniform mass $(j_m(c)-\tau_m)_+$ on the interval of length $h_m$ directly before each threshold, with endpoints immaterial. Replacing these masses by $(J(c)-\tau_m)_+$ costs again at most $2\epsilon_m/\tau_m$, by the uniform jump bound and at most $2/\tau_m$ active thresholds in the two lists combined. The same bound allows thresholds in just one list.

Against any test bounded by one with Lipschitz constant one, moving the masses to the thresholds costs at most $h_m$. Thus the error relative to the truncated atomic measure is at most $4\epsilon_m/\tau_m+h_m$. Monotone domination by the summable jump sizes gives convergence to the full atomic measure for any such sequence of cutoffs. The uncut increment divided by $h_m$ is a one-sided averaging of $\nu$, which converges weakly to $\nu$ by uniform continuity on a compact interval. Subtraction proves the second assertion. The limit does not itself decide whether the nonatomic measure vanishes.

**An effective one-sided test.** The total mass of $\nu$ is computable from the endpoint values of the finite problems with errors at most $2\epsilon_m$. Moreover the mass of $\nu_c$ is upper semicomputable. Subtract the finite sum of $(j_m(c)-\tau_m)_+$ from the total empirical variation and add $2\epsilon_m+2\epsilon_m/\tau_m$. For rational $\tau_m$ as above this gives computable upper bounds converging to the continuous mass. Running minima give a decreasing sequence. No reverse error estimate for the tail of small true jumps is assumed.

## A two-sided modulus outside a set of dimension zero

For every $\gamma>0$, outside a single set of Hausdorff dimension zero in $(0,r)$, one has
$$
S_r(c+h)-S_r(c-h)=
O_{c,r,\gamma}\left(\frac{(\log\log(1/h))^{1+\gamma}}{\log(1/h)}\right)
\quad(h\downarrow0).
$$
The same exceptional set works for every positive exponent. This assertion allows transcendental $c$. The effective algebraic estimates remain separate.

**Proof.** The number of empirical spectral thresholds at size $m$ is at most $m(m+1)^{rm}$ because a nonnegative integer matrix of order at most $m$ with row sums at most $r$ can be encoded by at most $r$ column choices per row, using a padding symbol. Around each threshold put an interval of radius
$$
\rho_m=\exp(-m(\log m)^{1+\gamma}).
$$
For every $s>0$ the sum over $m\ge2$ of $m(m+1)^{rm}(2\rho_m)^s$ converges. The points lying in infinitely many intervals therefore form a set of Hausdorff dimension zero by the definition of Hausdorff measure. Everywhere else, for all sufficiently large $m$, the empirical function is constant from $c-h$ to $c+h$ when $h<\rho_m$. The variation of $S_r$ is at most $\epsilon_m$ there. With $L=\log(1/h)$ take $m=\lfloor L/(2(\log L)^{1+\gamma})\rfloor$ and use $\epsilon_m=O_r(1/m)$. Finally take the countable union of exceptional sets over positive rational exponents and use a smaller rational exponent for any requested real one. This controls oscillation outside a small set. It does not exclude a singular continuous part of the variation.

## A stronger modulus from the total variation alone

There is a general estimate independent of the count of threshold matrices. For a nondecreasing function $S_r$ as here and any prescribed $\psi(L)=o(L)$ with $\psi$ nondecreasing, outside a set of Hausdorff dimension zero one has eventually
$$
S_r(c+h)-S_r(c-h)\le\exp(-\psi(\log(1/h))) .
$$
For instance one may take $\psi(L)=L/\log(2+L)$ for large $L$. The exceptional set may depend on the chosen function. Unlike the effective bounds for individual algebraic parameters, this conclusion gives no computable cutoff.

**Proof.** Work on a compact interior interval and a slightly larger one with variation $V$. At mesh $2^{-n}$ enlarge each closed dyadic cell meeting the smaller interval by one cell on each side. The sum of the oscillations over these enlarged cells is at most $3V$ for large $n$, by grouping the original indices modulo three and telescoping. Mark any original cell with enlarged oscillation greater than $\exp(-\psi((n+1)\log2))$. At most $3V\exp(o(n))$ cells are marked at level $n$. For every $s>0$ their lengths to power $s$ are summable over all levels. The limsup therefore has dimension zero. Outside it take $2^{-n-1}<h\le2^{-n}$ and use the enlargement of a cell containing $c$. A countable exhaustion gives the result. The same proof permits any fixed countable family of such functions by taking a union of exceptional sets. It provides no decomposition of the variation into atomic and continuous parts.

## Hausdorff gauges without a summability assumption

There is also an estimate at a specified gauge. Work on a compact interior interval, allowing total variation $V$ on a slightly larger interval. Write $g(h)>0$ for a nondecreasing rate tending to zero as $h$ decreases to zero. Let $H$ be a nondecreasing Hausdorff gauge tending to zero. For $b>0$ let $E_b$ be the set of points where
$$
S_r(c+h)-S_r(c-h)>b\,g(h)
$$
for arbitrarily small $h$. With the diameter convention for Hausdorff measure,
$$
\mathcal H^H(E_b)\le \frac Vb\limsup_{h\downarrow0}\frac{H(10h)}{g(h)}
$$
when the limsup is finite. In particular $H(10h)=o(g(h))$ gives measure zero, without summability over dyadic levels. If the limsup is finite, infinite upper oscillation relative to $g$ occurs on a set of zero $H$ measure.

**Proof.** Choose the witnessing intervals with radii below $\epsilon$ and inside the larger interval. Select disjoint closed intervals with the fivefold enlargements covering the centers. To see this, process successive radius classes $(2^{-j-1}\epsilon,2^{-j}\epsilon]$, choosing a maximal disjoint subfamily at each stage among intervals avoiding the previous choices. Only finitely many can fit at each stage. Any omitted interval meets one selected with radius at least half its own, so lies in the fivefold enlargement. Monotonicity gives $\sum b g(h_i)\le V$ on the selected intervals. Their enlargements have total gauge cost bounded by $V/b$ times the supremum of $H(10h)/g(h)$ for $0<h<\epsilon$. Send $\epsilon$ to zero, then let $b$ grow for the infinite oscillation assertion.

For example, taking $g(h)=(\log(1/h))^{-p}$ and $H(h)=(\log(1/h))^{-q}$ near zero works for every $q>p>0$. This estimates the exceptional set more finely than dimension alone and leaves the possible continuous variation undecided.

## Separating absolutely continuous and singular continuous variation

The continuous variation admits a further separation by finite empirical counts. Work on a bounded half-open interval $I$ with rational endpoints in the interior of the parameter range. Write $\nu=f\,dx+\nu_s$ for the Lebesgue decomposition of the variation measure there, and split $\nu_s$ into its atoms and a singular continuous part $\nu_{sc}$. No regularity of $f$ beyond integrability is required.

Divide $I$ into $2^j$ equal half-open cells $Q=[a,b)$. Choose empirical sizes $m_j$ so that $2^j\epsilon_{m_j}\to0$, for instance $m_j=4^j$ for sufficiently large $j$. For each fixed $L>0$,
$$
\lim_{j\to\infty}\sum_Q\min\{U_{m_j}(b)-U_{m_j}(a),L|Q|\}
=\int_I\min(f,L)\,dx .
$$
Sending $L$ to infinity afterwards gives the absolutely continuous mass. Subtract this limit and the atomic mass recovered by the shrinking-cutoff formula from $\nu(I)$ to obtain $\nu_{sc}(I)$. For an atom at an endpoint use the half-open convention in the finite jump sums.

**Proof.** Replacing all empirical increments by true increments has cost at most $2^{j+1}\epsilon_{m_j}$ since the truncation is Lipschitz. The cell averages of $f$ converge to $f$ in $L^1$. This follows first by uniform continuity for continuous functions on the closed interval and then by density and contraction of averaging. Their capped integrals therefore converge to the displayed integral.

For any $\eta>0$ take a compact null set carrying all but $\eta$ of the singular mass by regularity and singularity. Cover it by an open set of length below $\eta$. For sufficiently fine partitions the cells meeting the compact set lie inside the open set. Their extra contribution is at most $L\eta$, and the remaining cells see at most $\eta$ of extra mass. Taking $\eta$ to zero at fixed $L$ proves the formula. Monotone convergence handles the outer limit.

In particular the empirical tests distinguish a positive density component by a positive limit already at $L=1$. A zero limit at this cap permits singular continuous variation. The two limits are ordered, and the proof supplies no uniform effective rate for the first limit.

## Density tests with one empirical sequence

Using the same half-open interval, grid and empirical sizes, put
$$
h_j(x)=\frac{U_{m_j}(b)-U_{m_j}(a)}{b-a}\qquad(x\in Q=[a,b)).
$$
For every $p>1$ there is an extended limit
$$
\lim_j\int_I h_j^p\,dx=
\begin{cases}
\int_I f^p\,dx,&\nu=f\,dx,\ f\in L^p(I),\\
+\infty,&\text{otherwise}.
\end{cases}
$$
For $0<p<1$ the limit is $\int_I f^p\,dx$ even with arbitrary singular variation. These statements use a fixed $p$ with no choice of a cap. At $p=1$ the limit is the total mass. In particular the limiting function for $0<p<1$ tends at one to the absolutely continuous mass, and at zero to the length of the essential positivity set of $f$.

**Proof.** Let $g_j$ be the step function of actual cell densities $\nu(Q)/|Q|$. The uniform error between these two nonnegative functions is at most $2^{j+1}\epsilon_{m_j}/|I|=o(1)$. For $p>1$ their $L^p$ norms therefore differ by $o(1)$. If $\nu=f\,dx$ with $f\in L^p$, the same contraction and density proof as at power one gives convergence in $L^p$. Otherwise a bounded subsequence of norms would bound $\int_I v\,d\nu$ in modulus by $C\|v\|_{p/(p-1)}$ for continuous $v$ on the closed interval. Indeed $g_j\,dx$ converges weakly to $\nu$ there, since averaging such a test changes its integral by at most the modulus of continuity at the mesh size times the total mass. By density and $L^p$ duality this bound represents the measure by an $L^p$ density, a contradiction. Thus every fixed bound is eventually exceeded.

For $0<p<1$ the power changes by at most the $p$-th power of the change in its argument. It suffices to consider the true cell densities. The averaged absolutely continuous part converges in $L^1$ and hence in the integral of the $p$-th power of the absolute difference by concavity. For the singular part take the compact null set from the capped proof. Cells touching it occupy length at most $\eta$ for large $j$, while the mass in all other cells is at most $\eta$. Jensen's inequality bounds the integral of the singular averages to power $p$ by
$$
\eta^{1-p}\nu_s(I)^p+|I|^{1-p}\eta^p .
$$
Let $\eta$ decrease to zero. Finally $1+f$ dominates the powers of $f$ for $0<p<1$, giving the two endpoint limits. The tests detect regularity through limits. A large finite value alone cannot certify singularity.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
