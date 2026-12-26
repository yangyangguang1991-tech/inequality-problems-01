# Dyadic spectral steps and stability

Yang-Guang Yang

## Question

When are all minimizers of a fixed-spectrum entropy related by local Clifford operations?

## Result and approach

Write a sorted spectrum as a positive combination of nested initial segments. A dyadic step occurs when the length of a segment is a power of two. The claimed minimizers for these spectra at integral orders are precisely the sorted computational state and its local Clifford orbit, allowing a global phase.
The distance bound at fixed spectrum uses the individual gaps. When gaps or positive amplitudes can vanish, the uniform statement uses a weaker exponent. The distinction is required even when the rank is fixed. Near a stabilizer state the coefficient for squared overlap loss is sharp at each real order above one. At fixed majority overlap with a stabilizer state the maximum moment and all equality cases are determined at every real order greater than one.

## Scope and attribution

Uniform exponents require the rank and entropy-order hypotheses in the proof. Bernstein coefficients are checked in the local polynomial normalization.

## A dimension-free comparison along arcs

For a unit vector $\psi$ on a qubit register of dimension $d$, write $a_P=\langle\psi,P\psi\rangle$ for Hermitian Pauli strings and $F_\alpha=d^{-1}\sum_P|a_P|^{2\alpha}$ for real $\alpha>1$. Then

$$
\left|\arcsin\sqrt{F_\alpha(\psi)}-\arcsin\sqrt{F_\alpha(\phi)}\right|
\le \sqrt2\,\alpha\arccos|\langle\psi,\phi\rangle|.
$$

**Proof.** Align the global phase and follow the unit-speed great circle between the two vectors. Its tangent is complex-orthogonal to the state. Apply Pauli orthogonality to the pure density matrix and its derivative. With normalized summation $E=d^{-1}\sum_P$ this gives $E a^2=1$, $E a a'=0$, $E(a')^2=2$. Put $F=F_\alpha$. Removing a multiple of $a$ before Cauchy–Schwarz gives

$$
|F'|=2\alpha |E[(a|a|^{2\alpha-2}-Fa)a']|
\le 2\alpha\sqrt{2(E|a|^{4\alpha-2}-F^2)}
\le 2\alpha\sqrt{2F(1-F)} .
$$

Integrate the derivative of $\arcsin\sqrt F$. To include the endpoints one may first integrate with denominator $2\sqrt{(F+\epsilon)(1-F+\epsilon)}$, then use dominated convergence for the primitive on $[0,1]$. Since the derivative of squared sine has modulus at most one, the same bound holds for differences of the moments.

### Passing a stability estimate to a perturbed spectrum

Let $u$ be an admissible dyadic spectrum at integral order $k$, with stability estimate $\operatorname{dist}(\psi_u,\mathcal O_u)\le C\,\Delta_u^\theta$ in terms of the moment deficit. For another unit spectrum $v$ in the same registers take the same Schmidt frames, adding zero labels if needed. Put $t=\arccos(u\cdot v)$ and let $\Delta_v$ be the sorted moment minus the competing moment at $v$. Then

$$
\operatorname{dist}(\psi_v,\mathcal O_v)\le 4\sin(t/2)+C(\Delta_v+2\sqrt2\,k t)^\theta .
$$

Indeed the arc estimate gives $0\le\Delta_u\le\Delta_v+2\sqrt2\,k t$. The two competing vectors differ by $2\sin(t/2)$ in norm, as do the two sorted vectors after applying the same local Clifford operators and phase. Apply the triangle inequality. The target $\mathcal O_v$ is the Clifford orbit of the sorted vector, regardless of optimality at $v$. Uniform constants can be used only for the anchor spectra covered by the uniform stability theorem.

## A sharp estimate near a stabilizer orbit

Suppose $\phi$ is any stabilizer state and $|\langle\phi,\psi\rangle|^2=1-\delta$. For every real $\alpha>1$,
$$
F_\alpha(\psi)\ge(1-\delta)^{2\alpha},\qquad
1-F_\alpha(\psi)\le2\alpha\delta .
$$
The linear coefficient in squared distance $\delta$ is sharp. In fact the signed stabilizer group of size $d$ averages to the projector onto $\phi$. Retain its terms in the Pauli sum and apply Jensen to $|t|^{2\alpha}$. For sharpness use one qubit with amplitudes $\sqrt{1-\delta},\sqrt\delta$ relative to $|0\rangle$. Its moment is $(1+|1-2\delta|^{2\alpha}+(4\delta(1-\delta))^\alpha)/2=1-2\alpha\delta+o(\delta)$. Tensoring with other stabilizer factors preserves the example.

In particular if the anchor is a normalized dyadic flat prefix $u$, its sorted state is a stabilizer state. A perturbation $v$ in the same ordered frame has moment at least $(u\cdot v)^{4\alpha}$. The excess of any competitor over the sorted value is at most $2\alpha(1-(u\cdot v)^2)$, independent of the ambient registers. This is a one-sided estimate for the optimum at the perturbed spectrum.

## Exact maximum at prescribed majority overlap

For a fixed stabilizer state $\phi$, $A=|\langle\phi,\psi\rangle|^2=1-\delta\ge1/2$, and every real $s=2\alpha>2$, the largest possible moment in any register of at least one qubit is
$$
\frac{1+(1-2\delta)^s+(4A\delta)^{s/2}}2 .
$$
In a stabilizer basis containing $\phi$, equality for $\delta>0$ requires one other basis vector and relative phase a multiple of $\pi/2$ in the coordinates specified below. These conditions also suffice.

**Proof.** Use Clifford coordinates with $\phi=|0\cdots0\rangle$. They follow by reducing successive commuting Pauli generators to single-qubit $Z$ operators using local Clifford gates, controlled additions and sign corrections. Write $w_z$ for the squared computational amplitudes and set $D=\delta^2-\sum_{z\ne0}w_z^2$. On the diagonal Paulis the expectations $x$ lie in $[u,1]$ with $u=1-2\delta$, and their mean and mean square are $A$ and $A^2+\delta^2-D$ by Fourier orthogonality.

For $\delta>0$ the chord of $f(x)=x^s$ on $[u,1]$ exceeds $f(x)$ by $(1-x)(x-u) f[1,x,u]$, where the last factor is the second divided difference. It is at least $f[1,0,0]=1$, strictly larger for $u<x<1$, by integrating the increasing $f''$ on the simplex of barycentric combinations of the three nodes. This integral identity follows by two integrations of the fundamental theorem of calculus. The average of $(1-x)(x-u)$ is $D$. Hence diagonal Paulis contribute at most $(1+u^s)/2-D$, strictly less if $D>0$.

Every remaining Pauli has expectation zero on $\phi$. For expectation $y$ on $\psi$, projection onto its two eigenspaces gives $\sqrt A\le(\sqrt{1+y}+\sqrt{1-y})/2$. Squaring twice yields $|y|\le\sqrt{4A\delta}$. The normalized sum of their squares is $2A\delta+D$ by subtracting the diagonal terms from one. Thus the total is at most the proposed maximum minus
$$
[1-(4A\delta)^{(s-2)/2}]D .
$$
Strictness for $D>0$ still holds when $\delta=1/2$ by the diagonal argument. Equality therefore forces a single additional occupied label. Binary invertible operations move it to the first unit vector and fix zero. For relative phase $\beta$ the two off-diagonal single-qubit expectations are $2\sqrt{A\delta}\cos\beta$ and $2\sqrt{A\delta}\sin\beta$. Their absolute $s$-powers sum to $(4A\delta)^{s/2}$ exactly when $\beta$ is a multiple of $\pi/2$. The other qubits are stabilizer factors. This proves the equality characterization and supplies examples in every dimension. The case $\delta=0$ is immediate.

## Uniform control at half overlap

In the same majority-overlap problem let $E$ be the difference between the sharp upper envelope and the attained moment. Then
$$
E\ge[1-(4A\delta)^{(s-2)/2}]D+\min(1,s-2)D^2 .
$$
In particular $D\le\sqrt{E/\min(1,s-2)}$ even at $\delta=1/2$. For positive leakage the total weight off the zero label and the largest other label is at most $D/\delta$.

**Proof.** Retain more of the divided difference in the preceding diagonal estimate. For $0\le u\le x\le1$ the same monotonicity gives
$$
f[1,x,u]-1\ge f[1,x,0]-1
=x\frac{1-x^{s-2}}{1-x}\ge x\min(1,s-2)
$$
with continuous endpoint values. For $s-2\le1$ use the tangent at one, and otherwise use $x^{s-2}\le x$. The chord factor $g=(1-x)(x-u)$ satisfies $0\le g\le x$. Thus the extra gain is at least $\min(1,s-2)$ times the average of $g^2$, at least $\min(1,s-2)D^2$ by Cauchy-Schwarz. The off-diagonal bound is unchanged. Finally $\delta^2-D\le\delta\max_{z\ne0}w_z$ proves the weight assertion.

## Linear spread control and distance to an optimizer

In the majority-overlap problem one has the stronger estimate
$$
E\ge\tfrac34\min(1,(s-2)/2)D,\qquad s>2.
$$
In particular at each fixed $0<\delta\le1/2$ the distance to a maximizing vector with the same overlap is $O_{s,\delta}(\sqrt E)$, uniformly in register size.

For completeness specialize the fourth-moment counting argument for syndrome shifts to one-dimensional components. Use the notation $v_z$ for the scalar amplitudes, $w_z=|v_z|^2$, and $y$ for the vector obtained by deleting the zero coordinate. Put
$$
T=\sum_{a,b\ne0,\ a\ne b}w_aw_bw_{a+b},\qquad
U=\sum_{a,b,c\ {\rm independent}} w_aw_bw_c.
$$
Then $3T+U\le\delta D$. Indeed in $\delta D$ separate the third label according as it belongs to the binary span of the first two or lies outside it. For three nonzero labels in one plane of weights $p,q,r$ use $2(pq+pr+qr)(p+q+r)\ge18pqr$.

**Nonzero shifts at order two.** For a fixed nonzero shift $a$ the expectation, up to phase, is $\sum_z(-1)^{t\cdot z}\langle v_{z+a},Pv_z\rangle$. In the fourth power averaged over the modulation bits $t$, the four ordered indices have XOR zero. They are $z,z+b,z+c,z+b+c$ for unique $z,b,c$. Together with their translates by $a$ they form an affine binary cube. Here $P$ is the scalar identity. Each product has absolute value equal to the product of the eight amplitude moduli.

Count cubes meeting zero. A line through zero has eight maps with first direction nonzero, since the other two directions and the translation each have two choices. For a plane there are $4(7\cdot6-3\cdot2)=144$ maps, subtracting surjections whose first direction vanishes. Divide by six ordered bases per plane. An independent triple gives eight translations. For this last sum use $\|v_{b+c}\|\le\sqrt\delta$ and Cauchy–Schwarz on the products for $(a,b,c)$ and $(a+b,a+c,a+b+c)$. The latter change of basis is invertible. These three ranks contribute at most
$$
8 A^2(\delta^2-D)+24 A T+8\sqrt{A\delta}\,U .
$$
Cubes avoiding zero contribute the nonzero shifts of $y$. All such expectations are at most $\delta$ in modulus. Their normalized sum of squares is $D$, since the total is $\delta^2$ and the zero shifts contribute $\sum_{z\ne0}w_z^2$. Using $\delta\le A$ and $3T+U\le\delta D$, the complete nonzero-shift fourth moment is at most
$$
8A^2\delta^2+(\delta^2+8A\delta-8A^2)D
\le 8A^2\delta^2+\delta^2 D .
$$

Write $b=4A\delta$. On the nonzero shifts the second moment is $b/2+D$ by Parseval and the modulus is at most $\sqrt b$ as proved above. For $s\ge4$ multiply the fourth-moment estimate by $b^{(s-4)/2}$ to obtain at most $b^{s/2}/2+\delta^2D$. For $2<s<4$ put $t=(s-2)/2$. Interpolate the second and fourth sums by Hölder, dividing the fourth by $b$ before the weighted arithmetic-geometric mean bound. This gives
$$
M_s\le b^t\left(b/2+(1-t+t\delta^2/b)D\right).
$$
Since $\delta^2/b=\delta/(4A)\le1/4$, this estimate gives a penalty of $3tD/4$. A uniform coefficient valid in both ranges is therefore
$$
E\ge\tfrac34\min(1,(s-2)/2)D
$$
by the diagonal loss of $D$. The case $\delta=0$ is immediate.

For the distance assertion let $R=\delta-\max_{z\ne0}w_z\le D/\delta$ and place that weight back at the largest other coordinate without changing its phase. The resulting vector differs by at most $\sqrt{2R}$. Its deficit is at most $E+(2s/\sqrt\delta+2s(2s-1))R$. Indeed the directional derivatives of first and second order in direction $h$ on the unit ball are bounded by $2s\|h\|$ and $2s(2s-1)\|h\|^2$ by Pauli orthogonality and Cauchy-Schwarz. The derivative at the two-coordinate vector vanishes off those coordinates, since every Pauli with nonzero expectation there preserves that pair. On the pair the change has norm at most $R/\sqrt\delta$. Apply Taylor's theorem along the segment.

For two coordinates with relative phase $\theta$ the deficit equals
$$
b^{s/2}(1-|\cos\theta|^s-|\sin\theta|^s)/2 .
$$
The parenthesis is at least $2\min(1,(s-2)/2)\sin^2\theta\cos^2\theta$ by the scalar inequality for $1-x^{(s-2)/2}$. The distance in angle to the nearest multiple of $\pi/2$ is thus bounded by a constant times the square root of this deficit, since $\sin(2t)\ge4t/\pi$ for $0\le t\le\pi/4$. Correcting the phase and adding the tail cost proves the result.

## Optimal dependence on the minority weight

Write $d_*$ for the Euclidean distance to a maximizing vector at the same prescribed overlap, including the choice of phases. Uniformly for $0<\delta\le1/2$,
$$
d_*^2\le C(s)\delta^{1-s/2} E .
$$
No smaller exponent of $1/\delta$ is possible for fixed $s>2$. The constant is independent of the number of qubits.

**Spread at small minority weight.** Write $b=4A\delta$ and retain the negative term from the fourth-power count for the nonzero shifts. With $D=\delta^2-\sum_{z\ne0}w_z^2$ and $M_j$ the normalized moment of the nonzero shifts,
$$
M_2=b/2+D,\qquad
M_4\le b^2/2+(\delta^2+8A\delta-8A^2)D .
$$
For $\delta\le1/8$ the last coefficient is at most $-4$. If $s\ge4$, use $M_s\le b^{(s-4)/2}M_4$. If $2<s<4$, put $q=(s-2)/2$. Interpolation and the weighted arithmetic-geometric mean give
$$
M_s\le b^q[(1-q)M_2+qM_4/b]
\le b^{s/2}/2+b^q(1-q-4q/b)D .
$$
For $b\le2q$ the last coefficient of $D$ is at most $-2q b^{q-1}$. In both cases the zero-shift gain is separately bounded by its two-coordinate benchmark, by the estimates above. Thus for sufficiently small $\delta$,
$$
E\ge b^{s/2}/2-M_s\ge c(s)\delta^{s/2-2}D .
$$
For larger $\delta$ up to $1/2$ the earlier positive spread penalty gives the last bound with a possibly smaller positive constant. Here $T_0$ denotes the weight off zero and the heaviest other coordinate. Since $D\ge\delta T_0$, we get $T_0\le C(s)\delta^{1-s/2} E$.

**Restoring the second component.** Transfer the omitted weight to the heaviest nonzero coordinate to form $\psi_0$ as above. We compare only the nonzero shifts. On the straight segment from $\psi_0$ to $\psi$ the norm is at most one, the zero component is fixed, and the remaining norm is at most $\sqrt\delta$. Each nonzero-shift expectation $a$ has magnitude at most $2\sqrt\delta+\delta$, by expanding around the zero component. The normalized sum of $a^2$ over these labels is at most $3\delta$ by Parseval applied to the density matrix minus the rank-one matrix formed from the zero component. The squared Hilbert-Schmidt norm of this difference is at most $2A\delta+\delta^2$.

Consequently the first and second directional derivatives of $M_s$ in any unit direction are bounded by $C(s)\delta^{(s-1)/2}$ and $C(s)\delta^{(s-2)/2}$, respectively. Indeed factor out the supremum of $|a|^{s-2}$ and use Cauchy-Schwarz, with the normalized sums of squared first and second derivatives of $a$ each at most four by matrix orthogonality. At $\psi_0$ the first derivative vanishes in the omitted components. The change on the retained components has norm at most $T_0/\sqrt\delta$ and the full squared change is at most $2T_0$. Taylor's theorem yields
$$
|M_s(\psi)-M_s(\psi_0)|\le C(s)\delta^{s/2-1}T_0\le C(s)E .
$$
The zero-shift estimate for the original vector gives $b^{s/2}/2-M_s(\psi_0)\le C(s)E$. By the two-coordinate phase estimate the squared angular correction is at most $C(s)E/b^{s/2}$. It moves only the component of squared norm $\delta$. The squared cost is at most $C(s)\delta^{1-s/2} E$, as is the tail cost. The triangle inequality proves the assertion.

For sharpness choose a two-coordinate vector of relative phase $\pi/4$. Its deficit is $b^{s/2}(1-2^{1-s/2})/2$. A maximizing vector with a different secondary coordinate has squared distance at least $\delta$. For the same secondary coordinate the squared overlap is at most $1-2A\delta(1-1/\sqrt2)$ by the fourth-root phase constraint. Even after choosing the common phase the squared distance is at least one minus this squared overlap. This gives the matching order as $\delta$ tends to zero.

## The exact Shannon minimum at fixed majority overlap

Write $H(\psi)=-d^{-1}\sum_P a_P^2\log a_P^2$ for a unit vector, using natural logarithms, $a_P=\langle\psi,P\psi\rangle$ and $0\log0=0$. This is the Shannon entropy of its normalized Pauli probabilities minus $\log d$. For fixed stabilizer overlap $A=1-\delta\ge1/2$ the minimum is
$$
-\tfrac12\big((1-b)\log(1-b)+b\log b\big),\qquad b=4A\delta .
$$
The equality states are exactly those of the majority-overlap theorem, including the prescribed relative phases. The squared vector distance to an equality state, allowing a global phase, is at most an absolute constant times the Shannon excess $E_1$. This constant is independent of $\delta$ and the register size.

**Proof.** Differentiate the deficit for $\alpha=1+q$ on the right at $q=0$. It vanishes at zero and its derivative is $E_1$. Hence the uniform spread penalty gives $E_1\ge3D/4$. For $\delta>0$ put $L=M_2-M_4/b\ge0$ using the nonzero shifts. Interpolation as above gives $M_{2+2q}\le b^q(M_2-qL)$ for $0<q<1$. Together with the diagonal loss $D$ this bounds the deficit below by $(1-b^q)D+qb^qL$. Thus $E_1\ge L-D\log b\ge L$. The small-minority estimate gives $L\ge D/\delta$ for $\delta\le1/8$. In every case $T_0\le C E_1$ by $D\ge\delta T_0$ and the uniform spread inequality.

Transfer the omitted weight to the largest other coordinate as above. The nonzero-shift fourth-moment loss on the original vector is $b(L-D)$. On the two-coordinate vector the cost of the transfer is at most $C\delta T_0$ by the fourth-power derivative argument. Hence the phase loss at fourth power there is at most $C\delta E_1$. This loss equals $b^2\sin^2\theta\cos^2\theta$ for relative phase $\theta$. Since $b\ge2\delta$, moving the phase to the nearest multiple of $\pi/2$ costs at most $C E_1$ in squared distance after multiplication by the minority weight. The transfer itself costs at most $2T_0$ in squared distance. This proves stability and necessity of the equality description. The two-coordinate equality examples realize the value by direct evaluation, and zero leakage is immediate.

At phase $\pi/4$ the excess equals $b\log(2)/2$. The squared distance from every equality state is bounded below by a positive constant times $\delta$ by the same overlap test as before. No uniform factor tending to zero with $\delta$ can multiply the excess.

## Entropy of the distribution outside the prescribed basis vector

For $0<\delta\le1/2$ let $h$ be the ordinary Shannon entropy of the list $(w_z/\delta)_{z\ne0}$, with natural logarithms. Then the excess above the prescribed-overlap minimum satisfies
$$
E_1\ge 2A\delta h-4\sqrt{(2A\delta+D)D}-D\log b .
$$
In particular the error below $2A\delta h$ is at most $4\sqrt2\,\delta^{3/2}$ regardless of the number of syndromes. At each fixed positive $\delta$ the coefficient $2A\delta$ of $h$ cannot be increased with any additive error bounded independently of dimension.

**Proof.** For a nonzero shift $z$ write $f$ for the Pauli expectation, ignoring a common phase. It is the Walsh transform of the list of overlaps between components at $y$ and $y+z$, in the stabilizer coordinates above. Let $g$ retain only the terms $y=0,z$. Use brackets for the average over Walsh characters. By Walsh orthogonality,
$$
\begin{aligned}
\langle |g|^2\rangle &=2Aw_z,\qquad
\langle |f|^2\rangle=2Aw_z+\langle |f-g|^2\rangle,\\
\sum_{z\ne0}\langle |f-g|^2\rangle&=D .
\end{aligned}
$$
Indeed each ordered pair contributes its product of weights to the squared norm. Here $|g|\le r_z=2\sqrt{Aw_z}$ and $|f|\le\sqrt b$. Differentiating the zero-shift estimate as in the endpoint argument, but retaining the actual shifted expectations, gives
$$
E_1\ge \sum_{z\ne0}\langle |f|^2\log(b/|f|^2)\rangle-D\log b.
$$
The zero-shift deficit is at least $D$ up to an error of order $q^2D$ at order $1+q$, and the second moment of the shifted terms is $b/2+D$. This explains the last term and its sign.

For $w_z>0$ put $L_z=\log(b/r_z^2)$. Pointwise,
$$
|f|^2\log(b/|f|^2)\ge
L_z(|f|^2-|f-g|^2)-4|f||f-g|.
$$
For $|f|\le r_z$ this is immediate. Otherwise set $v=|f|/r_z>1$. Use $L_z\ge2\log v$ and $|f-g|\ge r_z(v-1)$. After division by $r_z^2$ the possible shortfall before the error term is at most
$(2v-1)2\log v\le4v(v-1)$.
Shifts with $w_z=0$ have nonnegative left side and can be discarded. Sum the pointwise inequalities and apply Cauchy-Schwarz to the error. Since $L_z=\log(\delta/w_z)$ this proves the bound.

**Sharp growth.** Fix the zero basis vector in dimension $d$, with amplitude $\sqrt A$ there and amplitude $\sqrt w$ at all other points, $w=\delta/(d-1)$. Then $h=\log(d-1)$. For each nonzero shift, the trivial character gives $2\sqrt{Aw}+(d-2)w$. Among the other characters, $d/2-1$ give $2\sqrt{Aw}-2w$ and the rest give zero by cancellation. The latter nonzero values therefore contribute $2A\delta\log(d-1)+O_\delta(1)$ after normalized summation over all nonzero shifts. The trivial-character terms and the zero-shift contribution are bounded for fixed $\delta$. Hence $E_1/h\to2A\delta$.

## Cancellation of the linear entropy error

There is a stronger dimension-free estimate under the same hypotheses:
$$
E\ge 2A\delta h-(3+\log b)D .
$$
Since $D\le\delta^2$, the negative error is at most $3\delta^2$. For $b\le\exp(-3)$ the estimate gives the full entropy term without any loss. A more local form uses
$$
d_z=\sum_{y\ne0,z}w_yw_{y+z},\qquad
m_z=\sum_y\sqrt{w_yw_{y+z}},
\qquad w_0=A.
$$
Then
$$
E\ge 2A\delta h-\sum_{z\ne0,\ d_z>0}(3+\log m_z^2)d_z .
$$
If no two distinct nonzero occupied syndromes have an occupied sum, one can omit the $3$ in every summand of this last estimate.

**Proof.** In the previous logarithmic estimate subtract $D\log b$ shift by shift. With $\varphi(v)=-|v|^2\log |v|^2$ continuously extended at zero this gives
$$
E\ge 2A\delta\log b+\sum_{z\ne0}\langle\varphi(f)\rangle .
$$
Fix a logical Pauli and a nonzero $z$, removing the common phase from the expectations. On each of the two classes of Walsh characters with prescribed value at $z$, the conditional average of $f$ is exactly $g$. Indeed only the frequencies $0,z$ survive this average. The squared distance from $f$ to $g$, averaged over characters and summed over logical Paulis with the prescribed normalization, is $d_z$. Moreover $|f|\le m_z$ by the triangle inequality and $|f|\le\sqrt b$ by the earlier cap. These bounds pass to $g$ by averaging.

On a disk of radius $M>0$ the function
$$
v\longmapsto\varphi(v)+(3+\log M^2)|v|^2
$$
is convex on the real plane. Away from zero the radial and tangential second derivatives of $\varphi$ in unit directions are $-6-2\log |v|^2$ and $-2-2\log |v|^2$. The gradient extends continuously across zero, so the line restrictions are convex there too. Conditional Jensen therefore gives
$$
\langle\varphi(f)\rangle\ge
\langle\varphi(g)\rangle-(3+\log M^2)d_z .
$$
Use $M=\sqrt b$ or $m_z$. A zero radius gives a zero shift contribution and needs no logarithm. Since $|g|\le2\sqrt{Aw_z}$, its contribution is at least $-2Aw_z\log(4Aw_z)$ with the zero convention. Summing proves both estimates. In the last case $d_z>0$ forces $w_z=0$, so $g=0$ there and the direct inequality $\varphi(f)\ge-|f|^2\log m_z^2$ suffices. This cancellation concerns the conditional average at each fixed logical Pauli. Orthogonality after summing over all labels alone would not justify it.

## The best disk bound at a prescribed conditional mean

A local improvement retains the size of the constant term on each character class. For $0<t<1$ define
$$
C(t)=\frac{-(2t-t^2)\log t^2-2t(1-t)}{(1-t)^2},
\qquad C(0)=0,\quad C(1)=3 .
$$
In the preceding entropy bound, for each $z$ with $d_z>0$ put
$$
M_z=\min(m_z,\sqrt b),\qquad t_z=2\sqrt{Aw_z}/M_z .
$$
Then $M_z>0$, $0\le t_z\le1$ by the two leading summands of $m_z$ and the cap $4Aw_z\le b$, and
$$
E\ge 2A\delta h-\sum_{z\ne0,\ d_z>0}
\big(\log M_z^2+C(t_z)\big)d_z .
$$
This recovers the zero-mean improvement and reduces the curvature cost strictly whenever $t_z<1$.

**Proof.** For a random vector $X$ in the complex disk of radius $M>0$ with mean $g$ and $t=|g|/M$, one has
$$
\mathbb E\varphi(X)\ge\varphi(g)-
\big(\log M^2+C(t)\big)\mathbb E|X-g|^2 .
$$
Indeed on the segment from $g$ to $X$ the radius at fraction $s$ is at most $M(t+(1-t)s)$. The smaller Hessian eigenvalue from the previous calculation gives the stated lower Taylor bound after averaging the linear term to zero, with
$$
C(t)=\int_0^1(1-s)\big(6+4\log(t+(1-t)s)\big)\,ds .
$$
The logarithmic singularity on a nonconstant line through zero is integrable and the first derivative is continuous there. Constant segments need no Taylor bound. Integration gives the formula and shows strict increase. Equivalently, for $M=1$ the integral is the tangent deficit at the point one divided by $(1-t)^2$, using the real tangent at $t$.

For each $0<t<1$ this constant cannot decrease for general disk laws of that mean. Normalize to $M=1$ and put the mean at $t$ on the real axis. Use values $1,t-\epsilon$ with probabilities $\epsilon/(1-t+\epsilon)$ and $(1-t)/(1-t+\epsilon)$. In the ratio of the tangent deficit to the variance the contribution of the second point is of order $\epsilon^2$ before division, whereas the first is of order $\epsilon$. The limit is $C(t)$. At zero take the two opposite unit points. At one the law is constant and the endpoint value is a continuous convention.

Apply the disk estimate conditionally as in the cancellation proof. Each conditional mean has modulus at most $2\sqrt{Aw_z}$. Monotonicity permits the common cost $C(t_z)$, and the normalized sum of conditional variances is exactly $d_z$. This proves the claim. Optimality for unrestricted disk laws does not imply optimality among Pauli data.

## The sharp scalar bound with both conditional moments fixed

The disk estimate admits a further improvement when the second moment on a character class is retained. This also gives an exact scalar optimization problem with a two-point solution in the interior.

For a complex random variable $X$ in the unit disk put $t=|\mathbb E X|$ and $s=\mathbb E|X|^2$. On $t^2\le s\le1$ the least possible value of $\mathbb E\varphi(X)$ is
$$
J(t,s)=
\begin{cases}
(1-t)\varphi(u)/(1-u),\quad u=(t-s)/(1-t),&s<t,\\
0,&s\ge t.
\end{cases}
$$
Here $\varphi(v)=-|v|^2\log |v|^2$ with its continuous value at zero. When $s<t$, the optimizing law is unique at a fixed complex mean. It is supported on the ray of the mean, at radii $u$ and one. When $s\ge t$, all optimizing laws are supported at zero and on the unit circle, subject to the stated moments.

**Proof.** On the positive real interval let $G(y)=\varphi(y)/(1-y)$ with continuous endpoint values. It is strictly convex. Indeed
$$
G(y)=-\int_0^1\varphi'(y+(1-y)v)\,dv,\qquad
\varphi'''(x)=-4/x
$$
in the interior. Thus $G''(y)\ge4/3$. Also $G(0)=0$. Write $R=|X|$ and $a=\mathbb E R$. Unless $a=1$, tilt the probability measure by $(1-R)/(1-a)$. Jensen gives
$$
\mathbb E\varphi(X)\ge(1-a)G((a-s)/(1-a)).
$$
Here $a\ge\max(t,s)$ and $a^2\le s$. At fixed $s<1$ the right side increases strictly for $a>s$. Its derivative is $(1+u)G'(u)-G(u)>0$ at $u=(a-s)/(1-a)>0$, by convexity and positivity. The case $a=1$ has $s=1$.

When $s<t$, equality requires $a=t$, so all nonzero values have the same argument. Strict convexity forces a single radius below one. Give it probability $(1-t)/(1-u)$ and put the rest at one. This realizes both moments, including the constant case. For $s\ge t$ take mass $1-s$ at zero and masses $(s+t)/2,(s-t)/2$ at opposite unit points in the direction of the mean, choosing any direction at zero mean. Necessity of the support condition follows from the zero set of $\varphi$.

### Consequence for the entropy comparison

For each nonzero shift with $M=M_z>0$ work on each character class at each fixed logical Pauli. Set $t=|g|/M$ and $s=\mathbb E(|f|^2\mid\text{class})/M^2$ there. Replace the lower estimate of the conditional contribution of $\varphi(f)$ by
$$
M^2\big(J(t,s)-s\log M^2\big).
$$
Sum with exactly the same weights as in the cancellation argument and keep $2A\delta\log b$. A class of radius zero contributes zero. This follows by scaling $X=f/M$. The estimate dominates the preceding mean-only disk inequality because the scalar minimum is attained. In particular it does not require estimating a conditional second moment by a global maximum.

More explicitly, when $t^2\le s\le t<1$, the gain over the bound using the actual mean and $C(t)$ is at least
$$
\frac{2M^2(s-t^2)^2}{3(1-t)} .
$$
Indeed $G'(t)=C(t)$ by differentiation. At fixed $t$, the derivative of $J$ from the formula below $s=t$ is $-G'(u)$ and the second derivative is at least $4/(3(1-t))$. Expand at $s=t^2$ and use continuity at $s=t$. Above this threshold $J$ is zero. Optimality here is over scalar disk laws. The finite Pauli data can impose additional restrictions.

For $s\le t$ the excess over the mean-only estimate therefore controls the square of each conditional variance, even before summing. In particular equality in that earlier estimate for such a class forces $s=t^2$ and hence a constant on the class. This is a local equality test and uses no lower bound on a Schmidt gap.

## The exact minimum on an equally weighted character class

The two-moment disk problem can also be solved at a prescribed finite class size. Keep the normalization $|X|\le1$ and use natural logarithms. Write $S=Ns$, $T=Nt$ for a uniform law on $N$ samples, allowing repeated samples. We determine the exact minimum of the sum of their costs. Divide by $N$ for the expectation. This conclusion is sharp over disk samples. Character classes can have further algebraic constraints.

Let $f(r)=-r^2\log(r^2)$ with $f(0)=0$. If $N=1$, take the unique radius $\sqrt S=T$. For $N\ge2$ assume $0\le S\le N$ and $0\le T\le\sqrt{NS}$. Every such pair is feasible by taking equal radii and varying the phases. A list of radii with sum $L$ and largest radius $x$ gives exactly the resultant lengths
$$
[\max(0,2x-L),L].
$$
This follows by adding segments successively. If the old interval is $[l,h]$, adding length $b$ gives lower endpoint $\max(0,l-b,b-h)$ and upper endpoint $h+b$. There are no gaps by connectedness of the phase torus. A common rotation gives any specified direction.

**First test.** Put $j=\lfloor S\rfloor$. Form a list with $j$ ones, one entry $\sqrt{S-j}$ if $S>j$, and zeros to complete the list. Write $L_0,x_0$ for its sum and maximum. If $T$ is in its interval the answer is $f(\sqrt{S-j})$. These are the only optimal radii up to permutation. Indeed the cost is strictly concave in the squared radius and this list of squares majorizes every other feasible one by the unit cap. This also follows by successively moving mass between two fractional squares toward the more unequal endpoint.

### Large resultant

For $T>L_0$ use the following finite list. For each possible number $j$ of ones take $n=N-j\ge2$, $A=T-j$, $B=S-j$ and form
$$
b=\frac{A+\sqrt{(n-1)(nB-A^2)}}{n},
\qquad c=\frac{A-b}{n-1}.
$$
Keep only real values with $0<c\le b<1$. The answer is the minimum of $f(b)+(n-1)f(c)$ over these tests. The samples are aligned. The rule also describes the auxiliary optimization with fixed sum of radii $T$ whenever $T>L_0$.

**Proof.** Since $L_0\ge\sqrt S$, the lower resultant bound is automatic. An optimum must have $L=T$. Otherwise one may separate two interior squared radii slightly at fixed sum of squares and strictly decrease the cost while retaining feasibility. There are at least two interior radii since otherwise this is the first list.

On the free positive radii the method of multipliers gives $f'(r)=\alpha+\beta r$ unless all are equal. The constraint gradients are independent at two unequal radii. Since $f'''(r)=-4/r<0$, at most two distinct interior values occur. At the larger of two values $b>c$ one has $f''(b)<\beta$. Two copies of $b$ are impossible by the second-order necessary condition applied to the tangent vector increasing one copy and decreasing the other. The constraint map has full rank there, so this vector is tangent to an actual smooth constraint curve.

There are no zeros. If two unequal interior values occur then
$$
\alpha=4bc\log(b/c)/(b-c)>0 .
$$
Increase a zero to $h>0$ and adjust those two values smoothly to preserve both sums. The derivative of the cost at zero from the right is $-\alpha<0$. If all interior values are equal to $r$, change two of them to
$$
r-h/2\ \pm\sqrt{rh-3h^2/4}
$$
while raising a zero to $h$. The sums are preserved and the first-order cost change is $(rf''(r)-f'(r))h+o(h)=-4rh+o(h)$. Thus all nonunit entries are positive, with at most one larger value. Solving the two constraints gives the list above.

### Small resultant

Suppose $T<2x_0-L_0$. Then $0<S<2$ and $T<\sqrt S$. Put $m=N-2$ and let
$$
x_-=\frac{T+\sqrt{2S-T^2}}2 .
$$
For $N=2$ the optimal radii are $x_-,x_- - T$. For $N\ge3$ define $x_+$ as the lesser of one and the root above $T$ of
$$
x^2+(x-T)^2/(N-1)=S .
$$
For $x\in[x_-,x_+]$ put $A=x-T$, $B=S-x^2$ and use the preceding formulas with $n=N-1$ to define $b,c$, now allowing zero and boundary values. The answer is the least value of
$$
f(x)+f(b)+m f(c)
$$
at the two endpoints and at all interior roots of
$$
\frac{c(x+b)}{x(b-c)}\log(b/c)-\log(x/b)=0 .
$$
This set is finite. At a minimizing list the smaller radii point opposite the largest. Zero radii have no phase condition.

**Proof.** The upper resultant bound is automatic. If $2x-L<T$ strictly, separating two fractional squares would again improve the objective. Thus the remaining radii sum to $x-T$. Their squared sum must satisfy
$$
(x-T)^2/(N-1)\le S-x^2\le(x-T)^2.
$$
These inequalities give exactly the interval stated, collapsing to one point at $N=2$. The smaller radii are automatically at most $x$ by their sum. For $x>x_-$ their sum exceeds the square root of their squared sum and is at most one. Thus the fixed-sum argument above applies, with no unit entry in the interior. At $x_-$ the remaining squared sum is concentrated on one entry. The displayed lists extend continuously to both endpoints and are feasible, proving the reduction.

In the open interval $0<c<b$. Differentiation of $b+mc=x-T$ and $b^2+mc^2=S-x^2$ gives derivative of the objective equal to $f'(x)+\alpha-\beta x$, with the multipliers from the large-resultant proof. Division by $4x$ gives the stated equation. Near $x_-$, $c$ tends to zero. For $T>0$ the expression tends to $-\log(x_-/(x_- - T))<0$. For $T=0$, write $z=c/b$. Then $\log(x/b)=\log(1+mz)\le mz$, whereas the first term is at least $z\log(1/z)$, which dominates for small $z$. There is no accumulation of roots at this endpoint. At the other endpoint the logarithmic divided difference extends analytically for positive arguments, including equal ones. The radii extend analytically in $\sqrt{x_+-x}$ there since any vanishing discriminant has a simple zero. The expression is analytic on the interior and not identically zero by the first endpoint. Hence the root set is finite.

For a class scaled by a radius $M>0$ the normalized answer contributes $M^2$ times its average, minus $M^2s\log M^2$ for the unnormalized entropy. The formulas are exact variational characterizations. Root isolation for inexact input data is a separate numerical task.

## An external rank-eight theorem and its scope

The [rank-eight preprint by Saturnboots](https://github.com/Saturnboots/quantum-research-notes/blob/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight/paper.pdf) states optimality at order two on arbitrary qubit registers for Schmidt rank at most eight. In its notation $p_i=\mu_i^2$, padding the amplitudes to eight, the optimal fourth moment is
$$
7\left(\sum_i p_i^2\right)^2-6\sum_i p_i^4+
168\sum_{I\in\mathcal P}\prod_{i\in I}p_i+
1344\prod_i\mu_i ,
$$
where $\mathcal P$ consists of the fourteen four-subsets of the first eight binary labels with sum zero. This statement includes arbitrary zero padding of the local registers. It subsumes the value comparison for rank eight under additional support or spectral assumptions. It gives neither a general rank-nine theorem nor a comparison at noninteger orders.

The [E27 catalogue](https://openquantumproblems.com/p/E27) distinguishes this AI-written preprint from Kang's two-register result in local dimensions at most eight. The preprint uses Sierant's sector and occupation bounds and Xiao's two-probe method. Its Sections 3 and 4–16 address different inequalities. The determinant correction alone is insufficient because the weighted plane term may have a positive excess. The companion Rank-Eight-Proof.pdf reconstructs the complete value argument and gives a separate proof of the equality orbit. The restricted comparisons retain their own hypotheses.

## Consequences of the unrestricted rank-eight comparison

The equality conclusion at order two extends to arbitrary drops through rank eight, and to a neighborhood in rank nine. Even when the marginal eigenvalues have multiplicities, the residual unitary on the occupied labels must preserve a compressed Pauli tensor. Section 11 of the companion proves the resulting extension to a Clifford.

The accompanying [proof and equality cases](Rank-Eight-Proof.md) give a self-contained verification of the order-two theorem of [Saturnboots](https://github.com/Saturnboots/quantum-research-notes/blob/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight/paper.pdf). The file Rank-Eight-Proof.pdf also contains the quantitative comparison, the equality argument and a separate rank-nine result. The rank-nine condition uses amplitudes proportional to a unit eight-vector followed by a positive entry at most $10^{-7}$ times the product of its eight coordinates. General rank nine remains open.

## The two smallest amplitudes at rank nine

Sections 15 to 45 of the [companion proof](Rank-Eight-Proof.md) give a stronger sufficient condition independent of the size of the first seven amplitudes. Let $t$ be the ninth amplitude and $\nu_7$ the eighth, in decreasing order. The ordered state maximizes the order-two moment if $3342t^2\le1907\nu_7^2$. Section 45 proves this uniform bound. The same comparison holds at every last ratio when amplitudes two through eight coincide. There is no gap requirement if each support contains an eight-dimensional stabilizer code. In these cases the maximizing states form one local Clifford orbit up to phase. Arbitrary rank nine is unresolved here.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
