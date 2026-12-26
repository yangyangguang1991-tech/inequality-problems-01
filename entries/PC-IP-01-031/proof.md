# Supporting arguments

Section numbers serve as locators within the volume. The following result and its proof appear in the [article](article.md) and [typeset paper](article.pdf).

At rank eight no multiplicity condition is necessary at order two, by the value theorem of Saturnboots proved in the companion. The interpolation problem at real orders has a four-atom extremal signed measure and a strict separation from actual Pauli data.

PC-IP-01-031 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

<a name="s197"></a>

## 197. Two high and one low amplitude in rank eight

<a name="s197-01"></a>

### Theorem 24.6 (Computer-Assisted)

On two registers of at least three qubits each, suppose the eight positive Schmidt amplitudes are proportional to

$$
(a,b,1,1,1,1,1,c),\qquad a\ge b\ge1\ge c>0.
$$

Any of the following conditions provides an upper bound for the second-order ordered computational basis.

- When $b\ge12$ and $c\le1/12$, it holds for all complex local unitaries.

- For all such $a,b,c$, if the frames on the two sides each satisfy $w_{\{x,y\}}\le2$ below, then the second moment is at most its ordered computational-basis value. It suffices that on each side the first two Schmidt vectors span a plane containing a stabilizer vector. The two directions may differ.

The computational basis satisfies the constraint of the second term, hence the maximum purity and minimum entropy within the corresponding range are given by the formula in [Section 133](proof.md#s133). The condition of the second term applies only to the competitive state, and it cannot be universally extended to all spectra without further assumptions.

<a name="s197-02"></a>

### Symbols

Same as [Section 179](proof.md#s179), with $U=\{x,y,r\}$ as the special position and the mask being $1,2,4$. $S$ represents the five other equal-amplitude directions. $I$ denotes the intersection of the quaternary set and $U$, and $Y_I=TP_I T^*$ and $w_I=\operatorname{tr}Y_I,\ d_{IJ}=\operatorname{tr}(Y_IY_J)$ represent other values. In [Section 134](proof.md#s134), $T=q^{-1/2}\Pi_{\rm F}\Lambda^4V$, $q=4/d_{\rm amb}$, and $d_{\rm amb}$ represent the complemented local dimensions. Each type has $Y_I\preceq I_{\rm op}$. Let $v=\{x,y\}$, $\mathcal N=\{\{x\},\{y\},U\}$, $Y_{\mathcal N}=\sum_{I\in\mathcal N}Y_I$. Divide the product of the four terms by $ab$ to obtain

$$
z_I=\prod_{j\in I\triangle v}t_j,\qquad
 (t_1,t_2,t_4)=(1/a,1/b,c).
$$

Canceling the common factor leaves exactly (M1) of [Section 179](proof.md#s179), namely

$$
4\sum_{I,J}d_{IJ}z_I z_J+3\sum_I w_I z_I^2
 \le7\sum_I M_I z_I^2+56z_\varnothing z_U,\quad
 M_\varnothing=M_U=1,\quad M_I=2\ \text{ for the other six types }. \tag{V13}
$$

<a name="s197-03"></a>

### Joint bounds for binary types

Let $w=w_v$, $d_2=d_{vv}$. Compress $T^*T$ into $x\wedge y\wedge\Lambda^2 S$, and identify it as $H$ on $\Lambda^2 S$ based on the remaining two factors. There is $0\preceq H\preceq I,\operatorname{tr}H=w,\operatorname{tr}H^2=d_2$. In any standard orthonormal basis of $S$, place

$$
\rho=\sum_i a_i H a_i^\dagger,\qquad E=I_S-\rho,\qquad
 \mathcal U H=\sum_i a_i^\dagger H a_i .
$$

$a_i$ is an internal contraction. The triple marginal bound in [Section 134](proof.md#s134) holds under any basis, hence $\rho\preceq I_S,\ \operatorname{tr}\rho=2w$. By Proposition 9, equation (207) in Sierant Appendix C, [R223](references.md#r223), $\mathcal U H\preceq I_{\Lambda^3 S}$. Specifically, set $A_2=a_y a_x|_{W_{\rm F}}$ on $\{x,y\}^\perp$. $H$ is a compression of $A_2 A_2^\dagger/q$, so $\mathcal U H$ is a compression of $C_2 C_2^\dagger/q$ in this paper. When the basis vector is taken outside $S$, the internal contraction for $\Lambda^3 S$ is zero.

Taking the complement $J:\Lambda^2 S\to\Lambda^3 S$ of the anti-linear Hodge of the five-dimensional $S$ yields

$$
J^{-1}(\mathcal U H)J=wI-d\Gamma_2(\rho)+H .
$$

Here $d\Gamma_2(A)(u\wedge v)=Au\wedge v+u\wedge Av$. It can be verified at $H=|\xi\rangle\langle\xi|$. Write $L_\xi$ as the outer product $\xi$. Then $\mathcal U H=L_\xi L_\xi^\dagger$ acts on ternary forms. After taking the complement, it becomes $L_\xi^\dagger L_\xi$ acting on binary forms. Using the anticommutator relation, the two contractions are moved through the two outer products. The double paired term is $\|\xi\|^2 I$, the single paired term is $-d\Gamma_2(\rho)$, and the unpaired term is $H$. The spectral decomposition gives the general case.

Therefore $H\preceq(3-w)I-d\Gamma_2(E)$. Tested with $H$ and taking the trace, we obtain

$$
d_2\le w(3-w)-\operatorname{tr}(E\rho).
$$

If $w=2+t,\ 0\le t\le1/2$, then $\operatorname{tr}E=1-2t$, hence $\operatorname{tr}(E\rho)\ge2t(1-2t)$. Therefore

$$
d_2\le2-3t+3t^2\le 2-\tfrac32t.
$$

If $w\le2$, then $d_2\le w$. Both cases are given.

$$
3w+2d_2\le10,\qquad R=4-w-d_2\ge0. \tag{V14}
$$

The same applies to the other two binary types. For different special tags $i,j$, it can also be used

$$
2w_{\{i\}}+3w_{\{i,j\}}\le10.
$$

In $S\cup\{i,j\}$, remove one $S$ direction at a time, and use the upper bound of 2 for six frames containing $i$ each. The multiplicities of the two types of four-element sets are 2 and 3, respectively, yielding this formula.

<a name="s198"></a>

## 198. A common missing direction near saturation

<a name="s198-00"></a>

It is necessary to prove the following two sets of estimates, denoted as $R'=2-d_2$. Unconditionally, use $(L,\Delta)=(32,R)$. When $w\le2$ is known, $(15,R')$ can be used.

$$
\operatorname{tr}(Y_I Y_{\mathcal N})\le w_I+L\Delta,\qquad
 \operatorname{tr}(Y_{\mathcal N}^2)\le\operatorname{tr}Y_{\mathcal N}+2L\Delta .
 \tag{V15}
$$

The three projection bounds containing $x$, $y$, and avoiding $r$ are added together, with each adjacent type appearing twice, thus $Y_{\mathcal N}\preceq(3/2)I$. Also $w_I\le5/2,\operatorname{tr}Y_{\mathcal N}\le5$. Therefore, when $R\ge1/25$ or under condition $R'\ge1/10$, they hold directly respectively.

Take the top two eigenvalues $Y_v$, $\lambda_1,\lambda_2$, and its orthonormal eigenvectors $f_1,f_2$. If the next largest eigenvalue is zero, then $d_2\le1$, as already shown in the above direct case. Set

$$
s=2-\lambda_1-\lambda_2,\qquad
 \eta=\sum_{i=1}^2(\lambda_i^{-1}-1)\le s/(1-s)
$$

Use the last expression when $s<1$. If $w\le2,\ R'<1/10$, the proof of (M4) in [Section 180](proof.md#s180) gives $s<0.053,\ \eta<0.056,\ R'\ge2(1-s)s$.

In the unconditional case, let $R<1/25$, and still let $t=w-2$, with a negative sign allowed. If $t\ge0$, the derivation of (V14) gives $R\ge2t-3t^2$, thus $t<0.021$. This uses the fact that the quadratic function has both endpoints at $[0.021,1/2]$ greater than $1/25$. If $t<0$, $d_2\le w$ give $t\ge-R/2$. Since

$$
d_2\le\lambda_1^2+(w-\lambda_1)\lambda_2\le1+(w-1)\lambda_2,
$$

Obtain $s\le2(2t+R)/(1+t)<0.164$. Also $\lambda_i\le1-t$, thus $t\le s/2$. The sum of the eigenvalues at the tail is $s+t$. From now on

$$
R\ge2s-t-s^2-(s+t)^2\ge1.5s-3.25s^2.
$$

First, substitute $s<0.164$ to get $s<0.042$. Then, substitute it again to get $s<0.03$. Thus, $s\le0.75R,\ \eta<0.031$.

<a name="s198-01"></a>

### The second form replaces the third form

Put $F_x=q^{-1/2}a_x|_{W_{\rm F}}$ and apply the exchange identity (M3) of [Section 180](proof.md#s180). Decompose $F_x f_i/\sqrt{\lambda_i}$ as $y\wedge\alpha_i+u_i$, where the first term is the orthogonal projection onto $y\wedge\Lambda^2 S$. The two-forms $\alpha_i$ are orthonormal and $\sum\|u_i\|^2=\eta$. If $Z_i$ are the skew-symmetric coefficient matrices of $\alpha_i$, then $K=\sum Z_i Z_i^*$ satisfies

$$
\operatorname{tr}K=4,\qquad K\preceq(1+\eta)I .
$$

Since $H$ contains two spectral terms, $\sum_i\lambda_i|\alpha_i\rangle\langle\alpha_i|$ and $\lambda_2 K\preceq\rho\preceq I$, and $1/\lambda_2\le1+\eta$.

For the unit combination $\alpha$ use the integration over the complex sphere following (M5) in [Section 180](proof.md#s180). Specifically the squared singular values of $Z$ are $\gamma,\gamma,\beta,\beta,0$ with $\gamma\ge\beta,\ \gamma+\beta=1$. The spherical average satisfies $\mathbb E\operatorname{tr}((Z^*Z)^2)=\operatorname{tr}(K^2)/3$, so $\mathbb E\beta\ge(1-\sqrt{(1+4\eta)/3})/2$. The error combination $u$ has mean squared norm $\eta/2$. We may choose $\beta>0$ with

$$
\epsilon/\beta\le\eta/(1-\sqrt{(1+4\eta)/3}),\qquad \epsilon=\|u\|^2 .
$$

Let $z\in S$ be the unit missing direction of $\alpha$, that is $a_z\alpha=0$. Take the orthogonal unit combination $\alpha'$ and the error $u'$, and let $\rho_0=\|a_z\alpha'\|^2$.

For every unit $h\in S\ominus\mathbb C z$, (M3) gives

$$
|\langle a_h\alpha,a_z\alpha'\rangle|
 \le \sqrt{\epsilon}\left(\sqrt{1+\eta}+\sqrt\eta\right).
$$

In fact, after replacing the two vectors with $y\wedge\alpha+u,y\wedge\alpha'+u'$, the contraction along $S$ makes the cross term zero, and the error term is at most $\sqrt{\epsilon\eta}$. After the exchange, the first factor contracts along $\bar z$, and its norm is equal to the norm of the first vector before the exchange, which contracts along $z$, at most $\sqrt\epsilon$. The norm of the second factor is at most $\sqrt{1+\eta}$. Take the supremum of $h$. The left side is at least $\sqrt{\beta\rho_0}$. Therefore

$$
\rho_0\le
 \frac{(\sqrt{1+\eta}+\sqrt\eta)^2\eta}
      {1-\sqrt{(1+4\eta)/3}} .
$$

The unconditional branch is represented by $\eta<0.031$. The three square roots can be controlled by $1.016,0.177,0.613$ respectively, yielding $\rho_0\le4s$. The conditional branch is estimated using rational numbers in [Section 181](proof.md#s181), resulting in $\rho_0\le4.682s$.

<a name="s198-02"></a>

### Convert to the projection boundary

Let $H_0=S\ominus\mathbb C z$. Define $m$ as the sum of all four-element sets containing $x,y$ and two additional elements in $H_0$. Only the first two spectral terms remain, which is $m\ge2-s-\rho_0$. In $Y_{\mathcal N}$, the terms that do not contain $z$ are denoted as $E_0$, while the remaining terms contain point boundaries at most up to $I$. Among the four basis vectors in $H_0$, three are selected each time to form a five-element set with $x,y$. The sum of the four five-element sets includes the $x,y$ term twice. Therefore, the total weight consists only of $x$ or only of $y$ without $z,r$, and the maximum value is $4-2m$. Then, by summing the four $\{x,y,h_i\}$ triple marginal bounds, the part containing $x,y,r$ and excluding $z$ is also at most $4-2m$. Thus

$$
\operatorname{tr}E_0\le4(s+\rho_0)\le L\Delta .
$$

It can be obtained by testing with $Y_I\preceq I$ and $Y_{\mathcal N}\preceq(3/2)I$ (V15).

<a name="s199"></a>

## 199. Two geometric branches and exact certificates

<a name="s199-01"></a>

### A stabilizer direction in the support

A orthonormal basis can be chosen in the plane of $x,y$ without changing the trace of $H$ or $w$. If the plane contains a stabilizer direction, take it as $x$. Using Clifford, $x$ can be transformed into a computational label 0 without affecting $m_A$, since $\sum_P P^{\otimes4}$ remains invariant under simultaneous Clifford operations. Now $F_x F_x^\dagger$ is the coordinate projection of $\Lambda^3(x^\perp)$. Select all trios whose XOR is zero. This is directly obtained from the plane expansion in [Section 134](proof.md#s134): each linear plane direction passes through the point 0 exactly once. Exactly one such trio appears for every pair of non-zero distinct points.

Let $P_S$ and $P_T$ project onto $S$ and $T=S+\mathbb Cy$ respectively. Since $\Lambda^3 T$ has $y\wedge\Lambda^2 S$ more than $\Lambda^3 S$, there is

$$
w=\sum_{J:\,|J|=3,\ \oplus J=0}
       \left(\det P_T[J,J]-\det P_S[J,J]\right). \tag{V16}
$$

For any $k$-dimensional subspace $W$, the probability is distributed according to the squared norm of the volume wedge $\omega_W$ on a $k$-element subset $A$ per unit volume. By Cauchy–Binet, the probability involving the fixed subset $J$ is exactly $\det P_W[J,J]$. Equivalently, it is the square of the norm after contraction with the volume wedge along $J$.

Couple the two samples so that the five-element set is contained in the six-element set. For a family $\mathcal B$ of five-element sets write $\mathcal C$ for its upper shadow. Contracting along $y$ sends $\omega_T$ to $\omega_S$ up to phase. Only coordinates in $\mathcal C$ contribute to the contraction into $\mathcal B$. The contraction has norm at most one, giving $\Pr_S(\mathcal B)\le\Pr_T(\mathcal C)$. The max-flow min-cut theorem on a finite bipartite graph supplies the required coupling. Each draw adds a single point. Each new zero-XOR triple uses a pair of old points, and these pairs are disjoint. Thus (V16) is at most $\lfloor5/2\rfloor=2$. The same argument for any $m$-dimensional $S$ gives $\lfloor m/2\rfloor$. This verifies the stabilizer sufficient condition in Theorem 24.6.

<a name="s199-02"></a>

### Complete specifications of the finite part

Use the eight $w_I$ and the 36 upper triangular entries of $d_{IJ}$ as nonnegative variables. Both branches start with the 80 linear inequalities of [Section 167](proof.md#s167). Append the three individual bounds and six aggregate two-type bounds of [Section 179](proof.md#s179), followed by the three inequalities (V14) and six inequalities $2w_i+3w_{ij}\le10$ from [Section 197](proof.md#s197). In the conditional branch add $w_v\le2$. Finally add the nine inequalities (V15). Therefore, there are 107 unconditional branches and 108 conditional branches. The dual check uses only these constraints.

$z_I$ is homogeneousized to degree three, and the unused factors are replaced by the scale coordinate $h$. Using the cone segmentation from [Section 181](proof.md#s181), they are classified according to the relative position in $t_4$ among three parameters, and the other two can be interchanged. In the unconditional branch, only $0\le t_j\le h/12$ needs to be covered. For ascending coordinates, use $O=(0,0,0,1)$ and $A_1(12),A_2(12),A_3(12)$, where $A_i(l)$ has the last $i$ parameters equal to 1, and all others are zero. The scale coordinates are vectors of $l$. The conditional branches use all intervals in [Section 181](proof.md#s181). Each cone contains $\binom93=84$ sextic monomials, and the verification results are as follows.

| branches | cone | Coefficient position | Number of certificates | Integer Comparison | Maximum denominator |
| --- | --- | --- | --- | --- | --- |
| Unconditional strong separation | 3 | 252 | 196 | 8,820 | 37,888 |
| $w_v\le2$ | 48 | 4,032 | 2,296 | 103,320 | 145,152 |

Appendix V3 only reuses the certificate when all $z_Iz_J$ coefficient tables are identical. All input coordinates do not exceed 12, the expansion coefficients are at most $48^6$, and multiplying by the fixed integer of the target and summing still remains less than $2^{53}$. For each coefficient of the target $c^T z\le t$, the constraint $Az\le b$. The program verifies each term with any precision integer.

$$
D_0>0,\quad y\ge0,\quad A^{\mathsf T} y\ge D_0c,\quad b^{\mathsf T}y=D_0t .
$$

Here, $z$ denotes a column consisting of 44 non-negative variables. By summing the non-negative weights on each cone, we obtain (V13). Finally, through pairing reduction, two local frames are estimated separately, which proves Theorem 24.6. $\square$

<a name="s199-03"></a>

### Uncovered cases

The complement method provides the joint constraints for $d_2$ and $w$, but still allows $2<w\le5/2$. This section neither proves that such a range can be achieved by a quantum frame, nor excludes it. In the general case of two large and one small, a certificate using conditional branches cannot be used, and assumptions are omitted.

<a name="s200"></a>

## 200. Sources on real orders and high ranks

<a name="s200-01"></a>

### Quantifiers for Public Issues

[Open Quantum Problems E27](references.md#r230) distinguishes the order-two comparison at Schmidt ranks eight and nine on larger registers from higher integral orders $\alpha\ge3$. The local register dimensions are independent parameters. A rank-eight Schmidt subspace need not be the coordinate span of a three-qubit register after a Clifford change of basis.

Nistal's study on synchronous re-labeling [R236](references.md#r236) and the counterexamples described on the title page exclude a unified conclusion for all ranks at each non-integer order. For a fixed non-integer $\alpha\ge20\,000$, Theorem 24.1 excludes counterexamples with ranks at most four, including those allowing arbitrary complex local unitary transformations. For ranks at most three, this exclusion begins with $\alpha=6$. Here, the fixed value is the upper bound of the rank. These thresholds are uniform in the spectral gaps. [Study 029, Section 162](https://github.com/yangyangguang1991-tech/inequality-problems-01/blob/v1.0.0/entries/PC-IP-01-029/proof.md#s162) presents the conclusion for a single fixed spectrum at a sufficiently large order. The comparison of an infinite number of integer points alone cannot yield a comparison between two adjacent real orders. The difference quotient in [Study 030, Section 187](https://github.com/yangyangguang1991-tech/inequality-problems-01/blob/v1.0.0/entries/PC-IP-01-030/proof.md#s187) and the root cluster estimates in [Study 030, Sections 188–191](https://github.com/yangyangguang1991-tech/inequality-problems-01/blob/v1.0.0/entries/PC-IP-01-030/proof.md#s188) are precisely introduced for this purpose.

<a name="s200-02"></a>

### Prior results and the present argument

Sierant's second-order paper [R222](references.md#r222) presents the pairing reduction, sector decomposition, and the order-two comparison for Schmidt rank at most six. The exterior norm estimate in [Study 030, Section 192](https://github.com/yangyangguang1991-tech/inequality-problems-01/blob/v1.0.0/entries/PC-IP-01-030/proof.md#s192) uses the method of Theorem 19 in Appendix C [R223](references.md#r223), with the normalized derivation presented in the paper. The projection relations give $R_U\preceq 2I$ as requested in [Study 030, Section 183](https://github.com/yangyangguang1991-tech/inequality-problems-01/blob/v1.0.0/entries/PC-IP-01-030/proof.md#s183), and derive the sharp high-threshold truncation bound and (V10). This is a result for a single-sided operator with five columns. Even if the input is a positive spectrum, each compression matrix in the bilateral reduction does not necessarily maintain the same modulus as the four eigenvalues. Thus, it cannot be used directly to claim the higher-order optimality of the general rank-five case.

The eighth rank retains the external inputs listed in [Sections 134](proof.md#s134), 166–167, and 179–181, including Sierant’s theorem 2 and the exterior power and six-frame estimates in Appendix C. [Section 197](proof.md#s197) also uses equation (207) from Theorem 9 in that appendix. $C_2^\dagger C_2\preceq qI$ first derives $C_2 C_2^\dagger\preceq qI$, which is then compressed into the third exterior power in five-dimensional space. Taking complements gives (V14), to be combined with the common missing-direction estimate (V15) near equality. In the case of two large and one small exceptional value, an affine bijection takes any ordered triple of distinct cube points carrying the special labels to any other. The plane count $M_I$ in [Section 179](proof.md#s179) therefore still applies.

Kang’s manuscript and certificate [R237](references.md#r237) describe the second-order general spectrum when at most three qubits are processed on both sides. Xiao’s rank-seven project [R224](references.md#r224) involves larger registers. The authors report the use of GPT-6.2 Codex agents and Lean, and present the reconstruction records, while noting that the project states the extent of its checks. The rank-seven entry at Left to Solve [R205](references.md#r205) specifies acceptance criteria for a formal statement. Project acceptance, public mathematical results and publication priority require separate checks. We make no claim to a new solution of rank seven.

<a name="s200-03"></a>

### Integer and real orders

Expanding a positive integral power gives a finite collection of mixed moments. Interpolation for noninteger orders requires an additional argument about the remainder.

<a name="s200-04"></a>

### Reusable verification

Appendix V contains three independent Node.js programs. The code blocks can be extracted in sequence to run each one individually. The integer certificates used in computer-assisted proofs are also stored separately. Reviewing them requires only standard Python, without the need for linear programming solvers.

| Appendix | Check during operation | Used in the argumentation |
| --- | --- | --- |
| V1 | The program checks 3,465 identities, 6,336 symbolic expansions and five rows of integrated polynomial coefficients. It also estimates the numerical margin for the real-order threshold. | Regression checks for scalar calculations, and the conclusions of continuous real-order results depend on analytic proofs |
| V2 | 8 frame instances, 128 Gram rows, 224 truncations, 256 integer-order instances of real power formulas | Detection normalization, symbols and equilibrium direction |
| V3 | There are 4,284 coefficient positions on 51 cones, resulting in 2,492 unique certificates and 112,140 integer comparisons. | Theorem 24.6 The finite part in the proof |

The independent checker reconstructs both constraint systems from inclusion, complements and symmetric differences. It multiplies polynomials by exponent vectors and checks the target sets, denominators, nonnegativity and columnwise domination of all dual certificates without running V3. The analytic justification of the constraints, cone coverage and reduction must be checked mathematically.

<a name="s200-05"></a>

### Scope of the conclusions

The five-column estimate holds under its stated assumptions. The argument leaves open general spectra in E27, the optimal threshold for the low-rank real-order test, and unrestricted rank five at higher orders. The binary-spectrum estimate discussed here allows arbitrary auxiliary registers under its small-gap hypothesis.

<a name="s201"></a>

## 201. Five equal amplitudes in rank eight

<a name="s201-01"></a>

### Abstract

Fix a Schmidt spectrum across two qubit registers with at least five equal entries among its eight positive amplitudes. We determine the minimum order-two stabilizer entropy over all complex local unitaries, characterize the optimizers and prove a stability estimate independent of the number of ancillary qubits. The case requiring special care has two amplitudes above the common value and one below it. The proof shows that in five-dimensional space, the cross term between two and three forms is controlled by the same deficit estimate for three adjacent types, and the comparison is completed using precise rational certificates. The stability part transforms Pauli anti-commutation errors into distances in the exchange algebra. Finally, an example demonstrating fourth-power optimality is provided.

Let $d_A=2^{n_A},d_B=2^{n_B}$, $n_A,n_B\ge3$ be the local Hermitian Pauli representations, respectively, and $\mathcal P_A,\mathcal P_B$ be the tensor product of $I,X,Y,Z$. Define it for the unit vector $\psi$.

$$
F(\psi)=\frac{1}{d_A d_B}\sum_{P\in\mathcal P_A,Q\in\mathcal P_B}
 |\langle\psi,(P\otimes Q)\psi\rangle|^4,\qquad M_2(\psi)=-\log_2 F(\psi).
$$

Set $\mu_0\ge\cdots\ge\mu_7>0$, $\sum_i\mu_i^2=1$, $t_i=\mu_i^2$, $\lambda=\mu_7$ and $D=\prod_i\mu_i$. Let $C(t)$ denote the sum over the fourteen affine planes of $\mathbb F_2^3$, writing each plane as $A$ and the summand as $\sum_A\prod_{i\in A}t_i$ with binary labels. Define

$$
\phi_\mu=\sum_{i=0}^7\mu_i|i\rangle_A|i\rangle_B,\qquad
 F_* =7\left(\sum_i t_i^2\right)^2-6\sum_i t_i^4+168 C(t)+1344D.
 \tag{W1}
$$

High-order zero filling. Define $\mathcal O_\mu$ as the orbit of $\phi_\mu$ under the local Clifford group on both sides and the global phase. The Clifford unitary maps the Pauli group onto itself under conjugation.

<a name="s201-02"></a>

### Theorem 25.1 (Including computer-assisted parts)

If at least five of the $\mu_i$ coincide, every bipartite pure state with positive Schmidt amplitudes $\mu$ satisfies

- $F(\psi)\le F_*=F(\phi_\mu)$. The corresponding minimum entropy equals $-\log_2 F_*$.

- Equality holds if and only if $\psi\in\mathcal O_\mu$.

- Under the Euclidean distance of vectors,

$$
\operatorname{dist}(\psi,\mathcal O_\mu)
 \le 2\cdot10^9\,\lambda^{-9}\,[F_*-F(\psi)]^{1/4}.
 \tag{W2}
$$

The constants and powers of the minimum amplitude are only sufficiently estimated. Even if only three qubits on each side are required, $\lambda\ge1/4$, it is not possible to replace the exponent $1/4$ with a larger exponent while maintaining a unified finite constant.

This solves the optimization and selection problems in the above spectral family of Open Quantum Problems E27 [R230](references.md#r230). The environment can be arbitrarily large or unequal, and five equal values are counted only in the positive amplitude. Studying stronger stability indices for fixed spectra separately is another issue. Below, we first prove the first term and a strengthened form that retains the deficit, and then prove the latter two terms.

<a name="s202"></a>

## 202. Decomposition with three exceptions

<a name="s202-00"></a>

The pure state $\sum_{i,j}Z_{ij}|i,j\rangle$ is represented by the matrix $Z$. The same notation as in $F$ is used for the matrix. Write $Z=U\Lambda V^\dagger$, where $\Lambda=\operatorname{diag}(\mu)$. Each of the two frames $U,V$ has eight columns. The second frame on the physical side is $\bar V$. The pairing matrices are denoted as $U\Lambda U^\dagger$ and $V\Lambda V^\dagger$ respectively. [Section 210](proof.md#s210) will directly prove that the original value is no greater than the arithmetic mean of these two quantities.

Take either side below. The dimension is $d$, the frame is denoted as $V$, $N=V\Lambda V^\dagger$. Use the pairing decomposition of Sierant's Second Edition Proposition 2 and Appendix B [R222](references.md#r222). Let $q=4/d$ and $\Pi_{\rm F}=d^{-2}\sum_P\Lambda^4(P)$ be the orthogonal projections on the fourth exterior power, $W_{\rm F}$ be its image, and $\Lambda^4$ represent the fourth exterior power functor. Use the normalization in [Section 134](proof.md#s134).

$$
T=q^{-1/2}\Pi_{\rm F}\Lambda^4 V,\qquad M=T^\dagger T,\quad
 m_A=M_{AA},\quad x_A=\prod_{i\in A}\mu_i .
$$

The four-element indicator is taken from eight frame columns. Set $\mathcal I=7(\sum t_i^2)^2-6\sum t_i^4$, then

$$
F(N)+\mathcal D(N)
 =\mathcal I+96\sum_{A,B}|M_{AB}|^2 x_Ax_B+72\sum_A m_Ax_A^2 .
 \tag{W3}
$$

Here $\mathcal D(N)\ge0$, which is zero on the diagonal matrix. [Section 208](proof.md#s208) uses its specific lower bound. The reference calculation is given in [Section 134](proof.md#s134). The strengthened formula we prove is

$$
F(N)+\mathcal D(N)\le F_* . \tag{W4}
$$

Select five columns of equal amplitude to form a five-dimensional space $S$. The remaining three columns are denoted as $x,y,r$, also labeled as $1,2,4$ and $U_0=\{x,y,r\}$. For now, $I$ represents the intersection of the quaternary set and $U_0$, using bit-level labels or codes. The empty set is 0, and the full set is 7. Let $P_I$ be the projection onto the wedge coordinates of this type.

$$
Y_I=TP_I T^\dagger,\qquad w_I=\operatorname{tr}Y_I,\qquad d_{IJ}=\operatorname{tr}(Y_IY_J).
$$

The type operators do not change with the orthonormalization basis transformation within $S$. According to the point-containing and point-avoiding bounds in [Section 134](proof.md#s134), $0\preceq Y_I\preceq I_{\rm op}$. Each type contains $M_0=M_7=1$ computational basis planes, and the remaining $M_I=2$ planes. This is because three distinct labels precisely define one plane, each pair of labels falls into three planes, and the complement operation preserves the planes.

If all exceptions lie on the same side of the common value, the proof in [Section 167](proof.md#s167) is directly given (W4). If one is large and the other small, [Sections 179](proof.md#s179)–181 provide (W4). These proofs first retain the right-hand side of (W3) for comparison. The above cases include equal endpoints. The remaining cases of two large and one small are written proportionally.

$$
(a,b,1,1,1,1,1,c),\qquad a\ge b\ge1\ge c>0 .
$$

Take $x,y$ as the two larger directions, and $r$ as the smaller directions. Let $v=\{x,y\}=3$, $s_x=1/a,s_y=1/b,s_r=c$, and $z_I=\prod_{j\in I\triangle v}s_j$ be defined. Dividing $x_A$ by the fourth power of the common amplitude and then by $ab$ yields $z_I$. $D$ divided by the square of the same total factor gives $z_0 z_7$. Thus, (W4) is equivalent to

$$
4\sum_{I,J}d_{IJ}z_Iz_J+3\sum_I w_I z_I^2
 \le 7\sum_I M_I z_I^2+56 z_0 z_7 . \tag{W5}
$$

<a name="s202-01"></a>

### Public constraints

Below, we use the 80 lines from [Section 167](proof.md#s167), the 9 lines from [Section 179](proof.md#s179), and the 9 new lines from [Section 197](proof.md#s197). To facilitate verification, write out all these linear inequalities. For each $I$, each $j\in U_0$, there is an $\sum_J d_{IJ}\le w_I$ on $J$ with or without $j$. With $p=|I|$ we have

$$
(4-p)w_I+\sum_{j\notin I}w_{I\cup\{j\}}\le\binom5{3-p},\qquad
 (1+p)w_I+\sum_{j\in I}w_{I\setminus\{j\}}\le\binom5{5-p},
$$

The summation range is within $U_0$. Also, there is $B=0,7$.

$$
\sum_{j\in U_0}d_{I,B\triangle\{j\}}\le w_I+4(1-d_{BB}).
$$

The third group uses marginal bounds, compression to five-dimensional subspaces and exterior products. For different $i,j\in U_0$, abbreviated as $ij=\{i,j\}$.

$$
w_i\le2,\quad w_i+w_{ij}\le4,\quad
 3w_{ij}+2d_{ij,ij}\le10,\quad 2w_i+3w_{ij}\le10.
$$

The third item is counted only once for each unordered pair. Items 1, 2, and 4 derive from the six-column bound in Sierant’s Appendix C, Proposition 10 [R223](references.md#r223). The third item can also be derived directly in [Section 204](proof.md#s204). The following new evidence does not require $w_v\le2$.

<a name="s203"></a>

## 203. A rectangular contraction identity in dimension five

<a name="s203-00"></a>

An ordered orthonormal basis is chosen for the five-dimensional complex Hilbert space $S$. Let $C:\Lambda^3 S\longrightarrow\Lambda^2 S$, define the $10\times10$ matrix $C_0$, and the contraction from $\Lambda^2 S$ to $S$.

$$
(C_0)_{P,Q}=\epsilon(Q^c,Q)C_{P,Q^c},\qquad
 (\mathcal L C)_{i,jk}=\sum_p C_{pi,pjk}.
$$

Here, $P,Q$ is an increasing binary indicator, and $\epsilon$ represents the sign relative to the oriented basis after concatenation. Non-increasing indicators are extended in alternation. The index $\mathrm F$ in all matrix norms denotes the Frobenius norm. The following identity uses ordinary transposition.

$$
\|\mathcal L C\|_{\rm F}^2
 =\|C_0\|_{\rm F}^2-\langle C_0,C_0^{\mathsf T}\rangle_{\rm F}
 +\sum_j\left|\sum_{P\sqcup Q=S_{\rm ind}\setminus\{j\}}
               \epsilon(P,Q,j)(C_0)_{P,Q}\right|^2 . \tag{W6}
$$

Here, $S_{\rm ind}$ is a set of five basis indicators, with inner products taken over ordered two-element sets, $\langle A,B\rangle_{\rm F}=\operatorname{tr}A^\dagger B$. The inner product in the middle is a real number.

If $i\notin\{j,k\}$, exactly two $p$ remain. They correspond to a pair of binary sets $P,Q$ at the common point $i$. The two items have opposite signs in the normalization, thus contributing to $|(C_0)_{P,Q}-(C_0)_{Q,P}|^2$. Each unordered pair at a common point appears exactly once. If $i\in\{j,k\}$, write the binary indicators as $ij$, and consider the remaining four points for a fixed $j$. Place $b_P=\epsilon(P,Q,j)(C_0)_{P,Q}$ on the six edges of these four points, and $Q$ are the complementary opposite edges. The corresponding four contractions are exactly the sum of $b_P$ passing through each point, at most with an overall sign change. The inner product of the association sequences of two edges is $2,1,0$ in the cases of same edge, intersection, and complementarity. Therefore, the sum of the four square modules is

$$
\left|\sum_P b_P\right|^2+
 \sum_{\{P,Q\}\ \text{ complementary }}|b_P-b_Q|^2 .
$$

Swapping both sides does not change the orientation factor. The diagonal terms cancel out in the first two terms on the right side of (W6). This proves the identity. Appendix W1 checks each of the ten thousand matrix elements of this quadratic form individually.

<a name="s204"></a>

## 204. Cross terms between adjacent types

<a name="s204-00"></a>

Abbreviated as $w=w_v,\ d_2=d_{vv}$. We prove

$$
d_2+d_{v,i}\le w(3-w),\qquad i=1,2 .
 \tag{W7}
$$

In particular, $d_2+d_{v,i}+w\le4$. This boundary also involves the use of two outer products in the same frame.

Take $i=1$ first. Let $a_u$ be the adjoint of left wedge multiplication by $u$. According to Theorems 17 and 18 in Sierant’s Appendix C, and formula (205) [R223](references.md#r223), $F_x=q^{-1/2}a_x|_{W_{\rm F}}$ is an isometry into $\Lambda^3 x^\perp$. Write $A,B$ for the two components of the map in $y\wedge\Lambda^2 S$ and $\Lambda^3 S$, after removing from the first component its leading factor $y$. In the corresponding basis,

$$
Y_v=A^\dagger A,\quad Y_1=B^\dagger B,\quad
 H=AA^\dagger,\quad G=BB^\dagger,\quad C=AB^\dagger .
$$

Therefore $w=\operatorname{tr}H,\ d_2=\operatorname{tr}H^2,\ d_{v,1}=\|C\|_{\rm F}^2$. Let $\rho=\sum_{j\in S_{\rm ind}}a_j H a_j^\dagger$, $E=I_S-\rho$, $\mathcal U H=\sum_j a_j^\dagger H a_j$.

<a name="s204-01"></a>

### The first type of contraction

$F_xF_x^\dagger$ Full contraction on a position equals the identity matrix on $\Lambda^2 x^\perp$. Indeed, the corresponding matrix elements on the two dual forms $\xi,\zeta$ are

$$
q^{-1}\sum_p\langle e_p\wedge x\wedge\xi,\Pi_{\rm F}
                      (e_p\wedge x\wedge\zeta)\rangle
 =\langle\xi,\zeta\rangle ,
$$

Obtained from the triple contraction identity in [Section 134](proof.md#s134). Compressing the three-form to $\Lambda^3(\mathbb C y+S)$ and then contracting in that space is equivalent to discarding the positive semidefinite contributions in other directions from the matrix elements of the two-form. Hence, the new contraction matrix $K$ satisfies $0\preceq K\preceq I$. In the blocks of $y\wedge S$ and $\Lambda^2 S$, the upper left corner is $\rho$, and the upper right corner is $-\mathcal L C$. The negative sign arises from moving $y$ to the front. By $K^2\preceq K$,

$$
0\preceq\rho\preceq I,\qquad
 \|\mathcal L C\|_{\rm F}^2\le\operatorname{tr}(E\rho).
 \tag{W8}
$$

<a name="s204-02"></a>

### The second type of contraction

There is

$$
G+\mathcal U H\preceq I_{\Lambda^3 S}.
 \tag{W9}
$$

To clarify the normalization of external input, consider the mapping $\sum_j e_j\otimes f_j\mapsto\sum_j e_j\wedge F_x f_j$ from $x^\perp\otimes W_{\rm F}$ to $\Lambda^4 x^\perp$. Its norm is at most 1. Expanding the squared norm according to the anticommutator relation yields $\sum_j\|f_j\|^2$ minus

We have $\sum_{j,k}\langle a_{e_k}F_x f_j,a_{e_j}F_x f_k\rangle$. By (M3) of [Section 180](proof.md#s180) the latter is $\|\sum_j a_{\bar e_j}F_{\bar x} f_j\|^2$. This explains the use of equation (205). Compress the output to $y\wedge\Lambda^3 S$. Choosing $y$ as the first input factor gives $B$, choosing $e_j\in S$ gives $-a_j^\dagger A$ and the remaining orthogonal directions give zero. Multiplying the compressed map by its adjoint proves (W9).

Let $J:\Lambda^2 S\to\Lambda^3 S$ be the inverse linear Hodge complement. By the anticommutative identity in [Section 197](proof.md#s197),

$$
J^{-1}(\mathcal U H)J=wI-d\Gamma_2(\rho)+H,\qquad
 d\Gamma_2(R)(u\wedge z)=Ru\wedge z+u\wedge Rz .
$$

$H$ can also be written as a sum of rank terms. For each $|\xi\rangle\langle\xi|$, swap the outer multiplication $\xi$ with its adjoint. The double contraction, single contraction, and non-contraction terms are precisely the three terms in the above formula. Let $G^\#=J^{-1}GJ$. From (W9)

$$
H+G^\#\preceq (3-w)I-d\Gamma_2(E).
$$

Tested with $H$, due to $\operatorname{tr}(H d\Gamma_2(E))=\operatorname{tr}(E\rho)$, the result is

$$
d_2+\operatorname{tr}(H G^\#)+\operatorname{tr}(E\rho)\le w(3-w).
 \tag{W10}
$$

<a name="s204-03"></a>

### Connect the two contractions

Let $B_0$ be the matrix obtained by taking $J^{-1}$ for each column of $B$. Then $G^\#=B_0 B_0^\dagger$, $C_0=AB_0^{\mathsf T}$. Expand the cross terms and denote them as $L=A^\dagger B_0$.

$$
\langle C_0,C_0^{\mathsf T}\rangle_{\rm F}
 =\sum_{f,g}L_{fg}\overline{L_{gf}}
 \le\|L\|_{\rm F}^2=\operatorname{tr}(H G^\#).
$$

From (W6), (W8), $d_{v,1}\le\operatorname{tr}(E\rho)+\operatorname{tr}(HG^\#)$. Substituting into (W10) yields (W7). Swapping $x,y$ gives another term.

The following still uses $t=w-2$, separated from the spectral probability $t_i$. By $\operatorname{tr}E=5-2w=1-2t$, we obtain $t\le1/2$. When $t\ge0$, then $\operatorname{tr}(E\rho)\ge2t(1-2t)$. Therefore

$$
d_2\le 2-3t+3t^2,\qquad \|Y_v\|_{\rm op}\le1-t .
 \tag{W11}
$$

The second one comes from the complement of (W9) operator bound. When $t<0$, then $d_2\le w$. Hence, there is $3w+2d_2\le10$ over the whole domain. Let $R=4-w-d_2\ge0$.

<a name="s205"></a>

## 205. One deficit for three adjacent types

<a name="s205-00"></a>

Let $\mathcal N=\{1,2,7\}$, $Y_{\mathcal N}=\sum_{J\in\mathcal N}Y_J$. The following nine linear bounds hold for any frame.

$$
\operatorname{tr}(Y_IY_{\mathcal N})\le w_I+4R,\qquad
 \operatorname{tr}(Y_{\mathcal N}^2)\le\operatorname{tr}Y_{\mathcal N}+8R.
 \tag{W12}
$$

[Section 198](proof.md#s198) uses coefficients 32 and 64. The new coefficients are derived from the largest eigenvalue of the five-dimensional edge matrix $E$.

By summing the upper bounds on $x$, $y$, and avoiding $r$ across three projections, we obtain $Y_{\mathcal N}\preceq(3/2)I$. Meanwhile, $w_I\le5/2$ and $\operatorname{tr}Y_{\mathcal N}\le5$. When $R\ge5/16$, it can be substituted directly. If $2/5\le t\le1/2$, then $R\ge2t-3t^2\ge1/4$. Also, $w_1,w_2\le2-3t/2$ and $w_7\le1-2t$, thus $\operatorname{tr}Y_{\mathcal N}\le5(1-t)\le3$. Let $Z_+$ be the positive part of the self-adjoint operator, then

$$
\operatorname{tr}\big(Y_I(Y_{\mathcal N}-I)\big)
 \le\operatorname{tr}(Y_{\mathcal N}-I)_+
 \le\tfrac13\operatorname{tr}Y_{\mathcal N}\le1.
$$

The excess of the second item is at most $\operatorname{tr}Y_{\mathcal N}/2\le3/2$, which is also sufficient.

There are $R<5/16$ and $t<2/5$ in the remainder. If $t\ge0$, then $t<1/4$, because $2t-3t^2$ is at least $5/16$ on $[1/4,2/5]$. Hence $R\ge t$. If $t<0$, then $R\ge-2t$. Both contain $|t|\le R$. Let $R'=2-d_2=R+t$. We assert

$$
\lambda_{\max}(E)\ge1-R'.
 \tag{W13}
$$

If $R=0$, then $t=0$. From (W10), we obtain $\operatorname{tr}(E-E^2)=0$, and $\operatorname{tr}E=1$. The assertion holds. Suppose instead that $R>0$ and all eigenvalues are at most $1-R'$. The sum of their squares is at most $(1-R')^2+(R'-2t)^2$. Indeed, $1-R'$ and $R'-2t=R-t$ are nonnegative and sum to $1-2t$. Sorted and padded with zeros they majorize the eigenvalue list, since their maximum is at least the assumed cap and their first two entries already exhaust the trace. Thus

$$
2R-2R^2-2t^2\le\operatorname{tr}(E\rho)
 \le w(3-w)-d_2=R-t^2 .
$$

The left bound exceeds the right by $R-2R^2-t^2\ge R-3R^2>0$, a contradiction.

Choose a unit eigenvector $z$ of $E$ for its largest eigenvalue and extend it to an orthonormal basis of $S$. Write $H_0=S\ominus\mathbb C z$. Let $m$ be the sum of all $m_A$ elements that include $x,y$ and the remaining two points are in $H_0$. Due to $m=w-\langle z,\rho z\rangle$, we obtain $2-m\le R$. Within $Y_{\mathcal N}$ write $z$ for the excluded label and denote the part avoiding it by $E_0$. Choose three of the four basis vectors of $H_0$ and combine them with $x,y$ to get a five-element set. The terms containing $x,y$ occur twice in the four bounds. Thus in types 1 and 2 the total weight avoiding $z$ is at most $4-2m$. Summing the basis vectors $h$ in $H_0$ and the triple marginal bound $\{x,y,h\}$, the total weight in type 7 without $z$ is at most $4-2m$. Thus $\operatorname{tr}E_0\le4(2-m)\le4R$. The remaining part consists of a boundary containing points that is at most an identity matrix. Using $Y_I$ and $Y_{\mathcal N}$, we obtain (W12). The second equation can even be expressed using $6R$ here.

<a name="s206"></a>

## 206. Linear constraints in three parameter regions

<a name="s206-00"></a>

On three intervals, take integer endpoints $(m,n)=(0,1),(1,2),(2,4)$, and set $\ell=m/8,\ u=n/8$. Process $-2\le t\le1/8,\ 1/8\le t\le1/4,\ 1/4\le t\le1/2$ separately. Add them to the corresponding intervals.

$$
\begin{aligned}
 d_2 &\le 2-3(1-\ell-u)t-3\ell u,\\
 d_{v,7}&\le(1-\ell)w_7,\\
 d_2+2d_{v,7}+d_{77}&\le 3-(2-\ell-u)t-\ell u .
 \end{aligned}\tag{W14}
$$

For $t\ge0$, the first term uses the chord on $[\ell,u]$ with (W11), and the second term directly uses (W11). For $Y_v+Y_7\preceq I$, the trace is at most $w+1-2t=3-t$. Its eigenvalues lie in $[0,1]$. For $0\le t\le1/2$, the vector $(1,1,1-t,0,\ldots)$ weakly majorizes their decreasing rearrangement by the trace bound. Thus the sum of their squares is at most $2+(1-t)^2$. Taking the chord for this convex function proves the last term. For the $t<0$ part of the first interval, $d_2\le2$, $Y_v\preceq I$, and $\operatorname{tr}(Y_v+Y_7)\le w+1\le3$ can be used respectively. The program only uses three rows of (W14), so no additional interval constraints are required.

In each interval, there are 98 lines in [Section 202](proof.md#s202), 9 lines in (W12), 2 lines in (W7), and 3 lines in (W14), totaling 112 lines. Denoted as $Az\le b$, $z$ is a non-negative variable column composed of eight $w_I$ s and thirty-six upper triangular $d_{IJ}$ s, and is separated from $z_I$, the subscripted monomial in (W5). The last three lines are multiplied by $64,8,64$ in order, and substituted with $t=w-2$. In the program, (W12) appears before (W7).

To cover the amplitude parameters, replace $z_I$ in (W5) with

$$
h^{3-|I\triangle v|}\prod_{j\in I\triangle v}s_j,\qquad 0\le s_j\le h.
$$

Due to $s_x\le s_y$, three possible orders are sufficient. For each order, the three numbers arranged in order are denoted as $a'\le b'\le c'$. Let

$$
O=(0,0,0,1),\qquad A_1(l)=(0,0,1,l),\quad A_2(l)=(0,1,1,l),\quad A_3(l)=(1,1,1,l).
$$

Finally, restore the first three coordinates to the label order. If $8c'\le h$, use $O,A_1(8),A_2(8),A_3(8)$. The rest take $(l,r)=(8,5),(5,4),(4,3),(3,2),(2,1)$ in sequence, resulting in $rc'\le h\le lc'$. Each segment uses three generating elements.

$$
A_1(l),\ldots,A_j(l),A_j(r),\ldots,A_3(r),\quad j=1,2,3.
$$

Indeed, take the weight $c'-b',b'-a',a'$ and multiply it by $A_i(r)$. Then transfer the mass to the corresponding $A_i(l)$ in sequence, until the final coordinate reaches $h$. At most one weight needs to be split. Thus, three orders each give sixteen cones, totaling forty-eight. Taking $h=1$ returns to the full parameter range of the problem.

<a name="s207"></a>

## 207. Certificates for the optimal value

<a name="s207-00"></a>

In each cone, four non-negative numbers are multiplied by their respective generators and then added together. Each $z_I z_J$ becomes a sixth-degree homogeneous polynomial, with $\binom93=84$ coefficient positions. The comparison of each position in (W5) is written as $c_0^{\mathsf T}z\le t_0$. After providing the integer $D_0>0$ and the non-negative integer vector $y$, only verification is required.

$$
A^{\mathsf T}y\ge D_0 c_0,\qquad b^{\mathsf T}y\le D_0t_0 .
 \tag{W15}
$$

According to $z\ge0$, the required comparison is immediately derived. The comparisons in each segment allow for a strict margin on the right-hand side.

| $t$ Interval | Rows | Coefficient position | Different objectives | Strict certificates on the right side | Maximum denominator |
| --- | --- | --- | --- | --- | --- |
| $[-2,1/8]$ | 112 | 4,032 | 2,296 | 0 | 28,180,480 |
| $[1/8,1/4]$ | 112 | 4,032 | 2,296 | 1,175 | 4,816,896 |
| $[1/4,1/2]$ | 112 | 4,032 | 2,296 | 1,175 | 20,447,232 |

Appendix W3 provides the generation and substitution programs. Each input coordinate has at most 8 values, so each expansion coefficient is at most $32^6$. The sum of small integers in the target plus up to 64 terms is still less than $2^{53}$. Both the generation multiplier and the final substitution use arbitrary-precision integers. The program only combines positions with identical $z_Iz_J$ coefficients. When using multipliers across intervals, the new matrix and right-hand side must be rechecked (W15). Independent Python verifier generates all comparisons using sets and exponential vectors, and reconstructs the last three rows from the rational tangent line of quadratic functions to verify all certificates. There are 6,888 documents in three intervals. Calculated based on 44 items per document and the right endpoint, there are 309,960 integer comparisons, along with checks for denominators and non-negativity.

Summing up each monomial, covering all intervals and all cones, proves (W5). (W4) is obtained from [Section 202](proof.md#s202), and then theorem 25.1, item 1, is derived through paired comparisons. In particular, this step does not assume that any quantum frame satisfies $w_v\le2$. This separate geometric problem can still be further studied. $\square$

<a name="s208"></a>

## 208. From anticommutation error to a commuting Pauli algebra

<a name="s208-00"></a>

These estimates hold at arbitrary rank. Consider a density matrix $C$ of rank at most $r$ on a qubit system of dimension $d$. View the Pauli labels modulo phases as a binary vector space. Write $P\perp_{\rm a}Q$ for anticommutation and define

$$
p_P=\frac{|\operatorname{tr}(CP)|^2}{d},\quad
 s(P)=\sum_{Q\perp_{\rm a}P}p_Q,\quad
 \epsilon=2\sum_P p_P s(P).
$$

Here $\sum_Pp_P=\operatorname{tr}C^2=:u\ge1/r$, $p_P\le1/d$. When $C=N^2$, by Theorem 14 in Appendix B of version two of Sierant’s preprint, equations (104) and (175) [R254](references.md#r254)

$$
\epsilon=\frac4{d^2}\sum_{\{P,Q\}:\ P\perp_{\rm a}Q}
        |\operatorname{tr}(CP)\operatorname{tr}(CQ)|^2
 \le\frac{\Delta_d(C)}d\le\mathcal D(N).
 \tag{W16}
$$

The intermediate sum counts each unordered pair once.

<a name="s208-01"></a>

### Lemma 25.2

Let $L=16r^2$ and $\sqrt\epsilon\le1/(4rL)$. Then there exists $C_0$ with the same spectrum as $C$ and diagonal in a stabilizer basis, satisfying

$$
\|C-C_0\|_{\rm F}\le2\sqrt{2L}\,\epsilon^{1/4}. \tag{W17}
$$

If $\epsilon=0$, the labels corresponding to all non-zero coefficients commute pairwise, the conclusion holds directly. Let $\epsilon>0$, take $\tau=\sqrt\epsilon/(2L)$, $S=\{P:s(P)\le\tau\}$. Then

$$
\sum_{P\notin S}p_P\le L\sqrt\epsilon,\qquad |S|\ge d/(2r).
$$

In the modular phase group, denote $H=\langle S\rangle$. We do not assume that $H$ is exchanged in the sense of Pauli operators. Due to Pauli orthogonality,

$$
\|C-PCP\|_{\rm F}^2=4s(P),\qquad
 \operatorname{tr}(CPCP)=u-2s(P).
$$

By the triangle inequality, the product of lengths up to $L$ satisfies $s(P)\le L^2\tau\le1/(8r)$, hence corresponding to $\operatorname{tr}(CPCP)\ge1/(2r)$. On the other hand, all such traces are non-negative, and the sum over all Pauli operators equals $d$, because $\sum_P PCP=dI$. Therefore, the sphere of radius $L$ has at most $2rd$ labels.

If the shortest word length is at least $L$, select a vertex at a distance $0,3,6,\ldots,12r^2$ along this shortest path, and translate each vertex by $S$. The copies are disjoint and still lie within the radius $L$. They contain at least $(4r^2+1)d/(2r)>2rd$ items, which is a contradiction. Therefore, all $h\in H$ satisfy $s(h)\le L^2\tau$.

Let $H^\perp$ be the set of labels that are complementary to each label in $H$. For $Q\notin H^\perp$, exactly half of the labels in $h\in H$ and $Q$ are complementary. Therefore

$$
\sum_{Q\notin H^\perp}p_Q=2\mathbb E_{h\in H}s(h)\le L\sqrt\epsilon .
$$

According to $S\subset H$, the mass outside $H\cap H^\perp$ is at most $2L\sqrt\epsilon$. This intersection is mutually anti-commuting, and can be simultaneously transformed into a $Z$-type label using Clifford. For example, the first non-identity label is converted into the first position using a single-bit Clifford and a controlled non-inverter $Z$. The remaining labels can only be $I$ or $Z$ in the first position. These are then eliminated and the process is repeated. $\widetilde C$ denotes the matrix with non-diagonal elements removed from the resulting basis, and Pauli orthogonality yields $\|C-\widetilde C\|_{\rm F}^2\le2L\sqrt\epsilon$. The ordered eigenvalues of $C$ arranged in the order of the diagonal elements of $\widetilde C$ yield $C_0$. From the perturbation bound of the square sum of the Hermitian eigenvalues, $\|\widetilde C-C_0\|_{\rm F}\le\|C-\widetilde C\|_{\rm F}$. This proves (W17). $\square$

<a name="s209"></a>

## 209. When eight support labels must be affine

<a name="s209-00"></a>

First, prove a computational basis fact for any eight positive numbers. Let $N_0$ be a non-negative computational diagonal matrix, with non-zero amplitudes given by $\mu_i$, which fall on eight different binary labels. Let $C_{\rm lab}(t)$ denote the probability product of the sum of four-element sets that are zero in XOR only for those labels.

$$
C_{\rm lab}(t)\le C(t).
 \tag{W18}
$$

Indeed, let $f$ be a function taking values in $t_i$ and being zero elsewhere. The sum of $\prod f$ for ordered quadruples satisfying $a+b+c+d=0$ yields $3(\sum t_i^2)^2-2\sum t_i^4+24 C_{\rm lab}(t)$. Fix any non-zero direction $v$. Move the maximum value of each pair $\{x,x+v\}$ to the position with the smaller integer label. These positions correspond precisely to the hyperplane where the highest non-zero bit of $v$ is zero. Fix four quotient labels with sum zero. Their lifts have sum zero exactly when the four direction bits have even parity. The corresponding contribution is half the sum of the products of the four pairs and the products of the differences between the four pairs. By replacing the latter product with its absolute value, the total sum remains unchanged. This also applies to the case where the quotient labels are repeated. As long as there are still reverse orders, directions that strictly reduce the weighted sum of the labels $\sum_x x f(x)$ can be selected, and the arrangement is a finite ordered initial segment. This proves (W18).

A distinct and XOR-zero quadruple set is precisely an affine plane. Two different parallel planes do not intersect, and they form an affine three-space. According to the plane expansion in [Section 134](proof.md#s134), if the support of the eight labels is not an affine three-space, only the term corresponding to the same plane itself exists in (W3). Thus

$$
F(N_0)=\mathcal I+168 C_{\rm lab}(t)
 \le F_*-1344D\le F_*-1344\lambda^8 .
 \tag{W19}
$$

If the eight labels are indeed an affine three-space, an affine invertible transformation can move them to the first three logical positions, while the remaining positions remain zero. This transformation is implemented by bit flipping, exchange, and controlled-NOT gates, and belongs to the Clifford group. When at least five amplitudes are equal, at most three positions need to be specified. Any ordered set of three distinct points in $\mathbb F_2^3$ can be transformed by the affine transformation into another ordered set of three points, because the two differences relative to the first point are linearly independent. Therefore, the amplitudes can be arranged in the order specified in (W1) simultaneously. These conclusions also apply to the diagonal matrix in the stabilizer basis, since $N\mapsto LNL^\dagger$ corresponds to a locally defined Clifford $L\otimes\bar L$ in the matrix state.

<a name="s210"></a>

## 210. An exact gap in two-sided pairing

<a name="s210-00"></a>

The system equation for $d$-dimensional space

$$
K_d=d^{-1}\sum_{P\in\mathcal P}P^{\otimes4},\qquad
 K(U)=(U^{\otimes4})^\dagger K_{d_A}U^{\otimes4},
 \qquad A_U=(\Lambda^{\otimes4})^{1/2} K(U)(\Lambda^{\otimes4})^{1/2}.
$$

$K_d$ is a real self-adjoint matrix, as the signs caused by the transpose disappear at the fourth power. $V$ is defined identically on its own side. Through matrix vectorization, $Z=U\Lambda V^\dagger$

$$
F(Z)=\operatorname{tr}\big(K_{d_A} Z^{\otimes4} K_{d_B}(Z^\dagger)^{\otimes4}\big)
 =\langle A_U,A_V\rangle_{\rm F}.
$$

Write $N_U=U\Lambda U^\dagger$, $N_V=V\Lambda V^\dagger$. Let $g=F_*-F(Z)$, then

$$
2g=F_*-F(N_U)+F_*-F(N_V)+\|A_U-A_V\|_{\rm F}^2.
 \tag{W20}
$$

Due to (W4), each term is non-negative, and $\mathcal D$ on each side is at most $2g$. This also completes the aforementioned pairing reduction. The two registers do not need to be equal in size.

Both of the following Lipschitz bounds are independent of the environment dimension. For any two unit vectors $\xi,\zeta$ of the same system,

$$
|F(\xi)-F(\zeta)|\le8\|\xi-\zeta\|_2 .
 \tag{W21}
$$

Under the normalization of the Pauli matrix operation for the entire system, the two expectation arrays have a two-norm of 1. The difference two-norm is the Frobenius norm of the difference between the two density matrices, which is at most $2\|\xi-\zeta\|_2$. The two-norms of the four cubic products after the fourth-power difference decomposition are each at most 1, as proven by Cauchy–Schwarz.

For two eight-column isometric frames on the same side.

$$
\|K(U)-K(U_0)\|_{\rm F}\le 8^5\|U-U_0\|_{\rm F}.
 \tag{W22}
$$

Each matrix element is the normalization-sum of the product of four Pauli matrix elements. Any two of them can be expressed using Cauchy–Schwarz and $d^{-1}\sum_P|\langle x,Py\rangle|^2=\|x\|^2\|y\|^2$, while the other two use the operator norm. Therefore, the modulus of the multilinear expression is at most the product of up to eight input norms. By subtracting vectors individually, the difference between each matrix element is at most $8\|U-U_0\|_{\rm F}$, and the side length of the matrix is $8^4$. Hence, (W22) holds.

<a name="s211"></a>

## 211. A Clifford criterion on three qubits

<a name="s211-01"></a>

### Lemma 25.3

If $W$ is an eight-dimensional unitary matrix,

$$
b=\|K_8-W^{\otimes4} K_8(W^{\otimes4})^\dagger\|_{\rm F}\le1 ,
$$

Then there exists a three-qubit Clifford unitary $L$ that allows a global phase, such that $\|W-L\|_{\rm F}\le b/2$.

Take the real orthogonal matrix $R_{PQ}=\operatorname{tr}(PWQW^\dagger)/8$. The matrices $P/\sqrt8$ form a Frobenius-orthonormal basis. Hence

$$
b^2=128\left(64-\sum_{P,Q}R_{PQ}^4\right).
$$

Each column has squared norm one. Its largest squared entry is at least its fourth-power sum, which is at least $1-b^2/128$ since the column deficits are nonnegative and sum to $b^2/128$. Choose the sign of the corresponding Pauli $\sigma(Q)$ to make the overlap positive. The squared distance from $WQW^\dagger$ in the norm $\|A\|_\circ=\|A\|_{\rm F}/\sqrt8$ is at most $2(1-\sqrt{1-b^2/128})\le b^2/64$. Distinct columns select distinct unsigned labels by the unit row norms. Extend $\sigma$ by the Pauli phases. Then $\sigma(QQ')$ and $\sigma(Q)\sigma(Q')$ are within $3b/8$ by the triangle inequality and unitary invariance. Distinct phased Paulis are separated by at least $\sqrt2$, so these two products agree.

The images $\sigma(Z_i)$ are three independent commuting reflections. Multiplicativity preserves the Pauli relations, and the label permutation sends no nonidentity label to the identity. The projection $\prod_{i=1}^3(I+\sigma(Z_i))/2$ has trace one, since only the identity contributes. Choose a unit vector $v$ in its range. For each bit string $x$, put $L|x\rangle=\prod_i\sigma(X_i)^{x_i}v$. These vectors have distinct joint eigenvalue lists $((-1)^{x_i})_i$ for the three reflections. They form an orthonormal basis. Each $\sigma(X_i)$ flips exactly bit $i$ with no extra phase because the images of the $X_i$ commute and square to $I$. Thus $L$ implements $\sigma$ on the generators and is Clifford. For $B=L^\dagger W$, there is $\|B-QBQ\|_\circ\le b/8$. Averaging over the Hermitian Pauli strings $Q$ gives $\|B-\operatorname{tr}(B)I/8\|_\circ\le b/8$. Replacing the scalar by its phase increases the value by at most $\sqrt2$ times, due to $2(1-|z|)\le2(1-|z|^2)$. Restoring the Frobenius norm and absorbing the overall phase proves the result. $\square$

<a name="s212"></a>

## 212. Optimal states and dimension-independent stability

<a name="s212-00"></a>

Write $\eta=g^{1/4}$. If $\eta>\lambda^9/10^9$ then (W2) follows because unit vectors have distance at most 2. We now assume $\eta\le\lambda^9/10^9$ and allow $\eta=0$. Applying (W16) and (W20) on the two sides gives $\epsilon\le2g$, allowing the choice $r=8,L=1024$ in Lemma 25.2. Hence $C=N^2$ admits an isospectral approximation $C_0$ diagonal in a stabilizer basis,

$$
\|C-C_0\|_{\rm F}\le128\eta,\qquad
 \|N-N_0\|_{\rm F}\le128\eta/\lambda,\quad N_0=\sqrt{C_0}.
 \tag{W23}
$$

The latter estimate can be obtained term by term between the two sets of eigenbases in $C,C_0$ using $|\sqrt a-\sqrt b|\le |a-b|/\lambda$, since all non-zero eigenvalues are at least $\lambda^2$, and contribute nothing when they are zero.

By (W20), (W21), $F_*-F(N_0)\le2g+1024\eta/\lambda<1344\lambda^8$. [Section 209](proof.md#s209) proves that both supports must be affine three-spaces. Now, local Clifford transformations are applied separately, such that $N_0$ on both sides equals the sorted $\Lambda$ on the standard eight-dimensional support, and is zero in the remaining positions. The matrix state $Z$ transforms into $Z\mapsto L_A Z L_B^\dagger$, corresponding to the physical transformation $L_A\otimes\bar L_B$. Here, $U,V$ refers to the transformed frame, and $J_A,J_B$ is the eight-dimensional support standard embedding.

Let $P_0=J_A J_A^\dagger$. Since $C=U\Lambda^2 U^\dagger$, by (W23),

$$
\|(I-P_0)U\|_{\rm F}\le128\eta/\lambda^2 .
$$

Replace each singular value of $J_A^\dagger U$ with 1 to obtain the unitary matrix $U'$. Let $U_0=J_A U'$ be it.

$$
\|U-U_0\|_{\rm F}\le \sqrt2\|(I-P_0)U\|_{\rm F}
 \le192\eta/\lambda^2 ,
$$

$1-s\le1-s^2$ holds for $s\in[0,1]$. Similarly, $V_0=J_B V'$ yields the same bound.

By (W20), $\|K(U)-K(V)\|_{\rm F}\le\sqrt{2g}/\lambda^4$, since the product of the left and right weights on a matrix element is at least $\lambda^4$. By (W22) and the triangle inequality,

$$
\|K(U_0)-K(V_0)\|_{\rm F}
 \le 2\cdot 8^5\cdot192\eta/\lambda^2+\sqrt{2g}/\lambda^4
 \le 2^{24}\eta/\lambda^4\le1 .
$$

On the standard eight-dimensional support, the auxiliary zero state retains only $I,Z$ two Pauli states, and their counts cancel out completely with the dimension factor. Thus $K(U_0)$ is obtained by pulling $K_8$ back by $(U')^{\otimes4}$, and $V_0$ is the same. For $W=U'(V')^\dagger$, using Lemma 25.3 yields

$$
\|W-L\|_{\rm F}\le 2^{23}\eta/\lambda^4
$$

Here, $L$ represents a three-qubit Clifford operator. Compare $Z$ and $J_A\Lambda L J_B^\dagger$. First, replace the two frames with $U_0,V_0$, resulting in a loss of at most $384\eta/\lambda^2$. At this point, the intermediate matrix is $U'\Lambda (U')^\dagger W$. Using (W23) twice for frame error, the distance from $U'\Lambda (U')^\dagger$ to $\Lambda$ is at most $384\eta/\lambda^2+128\eta/\lambda$. Finally, replace $W$ with $L$. Due to $\|\Lambda\|_{\rm op}\le1$, the total distance of the above three steps is less than or equal to $10^7\eta/\lambda^4$. The transposed Clifford is still Clifford, so the target matrix indeed lies within $\mathcal O_\mu$. Reversing the local transformation yields (W2).

When $g=0$, all approximation errors are zero. The reverse inclusion is directly given by the signed permutation of Clifford on Pauli labels, hence the optimal states precisely form the described orbit. The second term and the stability bound of Theorem 25.1 are established. $\square$

<a name="s213"></a>

## 213. Sharpness of the quarter-power exponent

<a name="s213-00"></a>

In the eight-dimensional command $v=(e_0+e_1+e_2)/\sqrt3$, $P_v=vv^\dagger$, $P_0=e_0e_0^\dagger$. Take two normalized coefficient matrices

$$
Z_s=\frac{I+sP_v}{\sqrt{8+2s+s^2}},\qquad
 Z_{s,\rm ref}=\frac{I+sP_0}{\sqrt{8+2s+s^2}}\qquad (0<s\le1).
$$

Their Schmidt amplitudes are equal, and the minimum amplitude is at least $1/\sqrt{11}>1/4$. There are seven equalities.

For any unit vector $u$, expand $\operatorname{tr}(P(I+sP_u)Q(I+sP_u))$ to the fourth power. If $P\ne Q$, the constant term is zero, so start from $s^4$. If $P=Q$, the quantity to be raised to a power is $8+2s+s^2|\langle u,Pu\rangle|^2$, and only $\sum_P|\langle u,Pu\rangle|^2=8$ is used up to the third term in the summation. Therefore, the purity difference is $O(s^4)$. Appendix W2 is calculated directly using integers, yielding

$$
F(Z_{s,\rm ref})-F(Z_s)=
 \frac{20901888s^4+10450944s^5+7257600s^6+2322432s^7+290304s^8}
 {64\cdot3^8(8+2s+s^2)^4}.
 \tag{W24}
$$

Integer calculations multiply two unnormalized matrices by 3 first. Ignoring the phase of the four roots of unity in the Hermitian Pauli matrix does not affect the fourth power.

On the other hand, the Clifford group is finite modulo global phase. Indeed, its conjugate action is given by a finite number of signed permutations, and the actions of two identical unitary operators differ by a scalar. For any fixed local Clifford pair, it can be expressed in matrix language as $Z\mapsto A Z B^\dagger$. If $AB^\dagger$ is not a scalar, then at $s=0$ its reference image has a positive distance from the phase orbit of $I/\sqrt8$. By finiteness and continuity such distances have a uniform positive lower bound for small $s$. If $AB^\dagger$ is scalar, the reference image can be written up to phase as $(I+sP_w)/\sqrt{8+2s+s^2}$ with $w$ a stabilizer vector. The vector $v$ is not a stabilizer vector. Its expectation of $Z$ on the lowest qubit is $1/3$, while Pauli expectations of stabilizer vectors belong to $0,1,-1$. The inner product between two positive matrices is positive, so the optimal phase is 1, and the distance is

$$
s\|P_v-P_w\|_{\rm F}/\sqrt{8+2s+s^2}.
$$

Minimizing over the finitely many stabilizer rays bounds the orbit distance below by a positive constant times $s$. In view of (W24) this rules out every uniform exponent strictly greater than $1/4$ and proves Theorem 25.1. $\square$

<a name="s214"></a>

## 214. An obstruction to a linear relaxation

<a name="s214-00"></a>

[Section 199](proof.md#s199): The 107 lines of original constraints without frame conditions consist of 98 lines in [Section 202](proof.md#s202), plus nine lines after replacing $4R,8R$ in (W12) with $32R,64R$. In this linear system, take

$$
w_1=5/4,\quad w_3=5/2,\quad
 d_{33}=d_{13}=d_{31}=5/4
$$

Set all other variables to zero to obtain a feasible point. At $(s_x,s_y,s_r)=(0,1/2,0)$ the only nonzero monomials are $z_3=1,z_1=1/2$. The left side of (W5) is $295/16$ and the right side is $35/2$, an excess of $15/16$. The strict violation persists if the two zero parameters are replaced by sufficiently small positive numbers. This point violates a linear consequence of (W7) because $d_{33}+d_{13}+w_3=5>4$. It also violates positive semidefiniteness of the Gram matrix because $d_{13}^2>d_{11}d_{33}$. This refutes the idea of directly proving the full-parameter conclusion using old linear constraints. The verifier multiplies the variables by 4 and by 2, checks each line of the 107 lines, and verifies the above differences with integers.

<a name="s215"></a>

## 215. Dependencies of the stability argument

<a name="s215-01"></a>

### Relation to the original problem

[Open Quantum Problems E27](references.md#r230) distinguishes arbitrary embeddings from small registers. At order two the rank-eight theorem is credited to Saturnboots. General rank nine remains open. Kang’s work [R237](references.md#r237) covers general spectra with at most three qubits on each side. Xiao’s rank-7 project [R224](references.md#r224) deals with arbitrary registers. The author discloses that Codex agents are involved, and provides instructions for Lean construction. The physical problem items in Left to Solve [R205](references.md#r205) include specified formal propositions and acceptance procedures. The status of project items cannot alone determine research priority.

The optimal value formula in this paper derives from Sierant’s sector decomposition [R222](references.md#r222) and the planar counting of sorting computation bases. This paper relies on the exterior power, contraction, and six-frame estimates in Appendix C [R223](references.md#r223), as well as the deficit square sum in Appendix B [R254](references.md#r254). [Section 209](proof.md#s209) presents a binary direction sorting scheme. Relevant prior results can be found in Nistal’s work [R236](references.md#r236) and Section 159. The main steps presented in this paper are (W6)–(W15), which jointly resolve the two major and one minor branches left earlier. Subsequently, by eliminating errors and bilateral deficits, the fully optimal state and unified stability are derived, and the sharpness of the exponent is proved. No priority claim is made.

<a name="s215-02"></a>

### Finite and unrestricted spectra

A proof for a fixed family of multiplicities applies to spectra in that family, including its stated endpoints. The unrestricted rank-eight comparison is the separate [value theorem](Rank-Eight-Proof.md).

<a name="s215-03"></a>

### Limits of the comparison

Appendix W1 contains all matrix elements for the check (W6). W2 precisely expands each of the 4,096 Pauli pairs of the two matrices. W3 provides a finite proof for the two-large-two-small branch. It can be executed independently using Node.js, and with the export option, certificates can be provided line by line. For the three exceptional amplitudes on the same side, use [Section 167](proof.md#s167) and Appendix T2. For two-large-two-small, use [Sections 179](proof.md#s179)–181 and Appendix U3. The two programs substitute 336 and 2,296 certificates, respectively. Read these checks together with the external inputs, the signs in (W6), the operator bound (W10), the partition in (W12) and the covering of the nonnegative cone.

The unrestricted rank-eight comparison is credited to Saturnboots. These particular estimates concern special spectral families. This paper also does not determine whether $w_v\le2$ holds for all frames. The bound on the stability constant can deteriorate as amplitudes tend to zero.

<a name="s216"></a>

## 216. Three rank-eight families and a support criterion

<a name="s216-01"></a>

### Abstract

Fix the Schmidt spectrum and minimize the order-two stabilizer entropy over local unitaries. For arbitrary register sizes we determine the minimum and all optimizers when the four largest, middle four or four smallest amplitudes are equal. The other four may be distinct, with arbitrary ratios. The proof partitions the four exceptional labels into sixteen classes. It uses the fivefold theorem on the boundary and integer coefficient certificates in the interior. Furthermore, for any eight positive amplitudes, this paper excludes a class of schemes that improve the optimal value using auxiliary qubits. A stability theorem is then established, and the dependence of the constant on the minimum positive amplitude is bounded by its inverse fourth power. These two latter conclusions do not require multiple frequencies in the spectrum, but they make clear assumptions regarding the support and pairing values respectively.

<a name="s216-02"></a>

### Problem

Let $\psi$ be a unit vector on two registers of qubits, with local dimension $d_A=2^{n_A},d_B=2^{n_B}$ and $n_A,n_B\ge3$. $\mathcal P$ denotes the Hermitian Pauli representation set composed of the tensor product of $I,X,Y,Z$. Let

$$
F(\psi)=\frac1{d_Ad_B}\sum_{P\in\mathcal P_A,Q\in\mathcal P_B}
   |\langle\psi,(P\otimes Q)\psi\rangle|^4,\qquad
 M_2(\psi)=-\log_2 F(\psi).
$$

Given $\mu_0\ge\cdots\ge\mu_7>0$, $\sum_i\mu_i^2=1$. Let $t_i=\mu_i^2$, $\lambda=\mu_7$, $D=\prod_i\mu_i$. On three binary bits, four distinct labels have XOR zero if and only if they form an affine plane. Summing up these fourteen planes, denote as

$$
C(t)=\sum_{A\ {\rm  plane }}\prod_{i\in A}t_i,\quad
 \mathcal I=7\left(\sum_i t_i^2\right)^2-6\sum_i t_i^4,\qquad
 F_*=\mathcal I+168C(t)+1344D. \tag{X1}
$$

Let $\phi_\mu=\sum_{i=0}^7\mu_i|i,i\rangle$ be the zero-padding at the high positions, and $\mathcal O_\mu$ be its orbit under local Clifford unitaries and global phases. The Clifford unitary maps the Pauli group onto itself via conjugation. According to [Section 134](proof.md#s134), $F(\phi_\mu)=F_*$. Open Quantum Problems E27 [R230](references.md#r230) asks whether the sorted computational-basis state always yields the minimum value of $M_2$ under more general ranks and spectra.

<a name="s216-03"></a>

### Theorem 26.1 (Any local unitary, proof involves finite computations)

If

$$
\mu_k=\mu_{k+1}=\mu_{k+2}=\mu_{k+3}
 \quad\text{ for some  }k\in\{0,2,4\},\tag{X2}
$$

Then, for each $\psi$ with these Schmidt amplitudes, we have $F(\psi)\le F_*$. The minimum entropy is $-\log_2F_*$, and all optimal states form precisely $\mathcal O_\mu$. Moreover,

$$
\operatorname{dist}_2(\psi,\mathcal O_\mu)
 \le 2\cdot10^9\lambda^{-4}[F_*-F(\psi)]^{1/4}.\tag{X3}
$$

The distance is calculated using the Euclidean norm of the unit vector. The unified exponent $1/4$ cannot be increased. See [Section 213](proof.md#s213). No claim is made that the exponent or numerical constant of $\lambda$ is optimal.

In one-based numbering, the three positions correspond to items 1–4, 3–6, and 5–8. Every run of at least five equal values contains such a block. A new example includes $(9,6,3,3,3,3,2,1)$ before normalization. The fourfold-block argument alone does not cover positions 2–5 or 4–7. [Section 220](proof.md#s220) describes the difficulty of directly applying the constraints below.

<a name="s216-04"></a>

### Theorem 26.2 (Any rank-8 positive spectrum, restricted support)

The Schmidt supports on both sides are formed by eight vectors of a certain stabilizer basis. The bases on both sides may be different, and any complex unitary mixture is allowed within the supports. In such states, the optimal values, equality cases and stability conclusions of Theorem 26.1 hold for any positive spectrum. If the eight labels on either side do not form an affine three-space, there is even $F_*-F(\psi)\ge672D$. Here, the stabilizer basis refers to the orthogonal basis obtained by applying a Clifford unitary operator to the entire computational basis. This conclusion restricts the actual support in comparisons. An arbitrary change of basis can make the support coordinate, but it can also change the Pauli moment. This support argument alone does not yield the unrestricted result.

<a name="s216-05"></a>

### Lemma 26.3 (From pairing upper bound to stability)

Write the coefficient matrix of $\psi$ as $Z=U\Lambda V^\dagger$, $\Lambda=\operatorname{diag}(\mu_i)$, and $U,V$ are isometries with eight columns each. The columns on the second physical side are the columns of $\bar V$. Write $F(Z)$ for the moment. Assume the following bound for both $N_U=U\Lambda U^\dagger$ and $N_V=V\Lambda V^\dagger$,

$$
F(N)+\mathcal D(N)\le F_*,\tag{X4}
$$

Here $\mathcal D$ denotes the nonnegative deficit in [Sections 202](proof.md#s202) and 208, so $F(Z)\le F_*$ and (X3) follow. The lemma allows all multiplicities and requires (X4) only for the two given frames. It is particularly applicable to any positive spectrum with three qubits on each side.

Below, we first prove that (X2) implies (X4), and then prove the conclusions on coordinate supports and Lemma 26.3. The relevant proofs and codes are reproduced at the end of the independent special paper.

<a name="s217"></a>

## 217. Sixteen classes of exterior coordinates

<a name="s217-00"></a>

Only look at one side. Choose any eight frames $V$, and let the ambient dimension be $d$. According to [Section 134](proof.md#s134) and Sierant's second edition proposition 2 [R222](references.md#r222), write on the fourth exterior power.

$$
\Pi_{\rm F}=d^{-2}\sum_{P\in\mathcal P}\Lambda^4(P),\quad
 T=\sqrt{d/4}\,\Pi_{\rm F}\Lambda^4 V,\quad M=T^\dagger T,\quad
 m_A=M_{AA},\quad x_A=\prod_{i\in A}\mu_i .
$$

Here, $\Lambda^4$ denotes the exterior power functor, and $A$ refers to a four-element subset of the frame column. Let it be

$$
a=\sum_{A,B}|M_{AB}|^2 x_Ax_B,\qquad b=\sum_A m_Ax_A^2 .
$$

By (W3), $F(N)+\mathcal D(N)=\mathcal I+96a+72b$. Thus, (X4) is equivalent to $4a+3b\le7C(t)+56D$.

In (X2), select four columns with equal amplitudes $\nu$ and form a basis $S$. The remaining four columns have a label set $E$, called exceptional labels, and their values can also be equal to $\nu$. The first $k$ larger exceptional labels are denoted as the set $v$. Take

$$
s_i=\begin{cases}\nu/\mu_i,&i\in v,\\ \mu_i/\nu,& i\in E\setminus v,\end{cases}
 \qquad z_I=\prod_{i\in I\triangle v}s_i\quad(I\subseteq E).
$$

Then $0<s_i\le1$. Let $c=\nu^{4-k}\prod_{i\in v}\mu_i$, and there are $x_A=c z_{A\cap E}$, $D=c^2 z_\varnothing z_E$. Project with $P_I$ onto the wedge coordinates of $A\cap E=I$, and set

$$
Y_I=TP_I T^\dagger,\qquad w_I=\operatorname{tr}Y_I,\qquad
 d_{IJ}=\operatorname{tr}(Y_IY_J).
$$

These sixteen operators are invariant under the basis transformation in $S$. $w_I,d_{IJ}$ is non-negative, $d_{IJ}=d_{JI}$. If $M_I$ is the planar number of this type for the sorted computation basis, the comparisons required are

$$
4\sum_{I,J}d_{IJ}z_Iz_J+3\sum_I w_I z_I^2
 \le 7\sum_I M_I z_I^2+56 z_\varnothing z_E . \tag{X5}
$$

<a name="s217-01"></a>

### The plane position determines the count

For each of the three even starting positions the four equal entries have labels with XOR zero, so their complement $E$ is also a plane. Except for these two planes, the remaining twelve intersect $E$ at two points. Each pair of points lies on three planes, one of which is $E$. Thus $M_I$ takes the values $1,0,2,0,1$ for $|I|=0,1,2,3,4$, respectively. For either odd starting position, $E$ consists of four affinely independent points. Every triple spans one plane. Of the three planes through a pair, two contain a third exceptional point, leaving one with precisely that pair. Of the seven planes through a point, three meet the exceptional set in a triple and three in a pair, leaving one singleton intersection. These four triples, six pairs and four singletons account for all fourteen planes. Each nonempty proper subset therefore occurs exactly once. Appendix X1 also enumerates the five configurations.

<a name="s218"></a>

## 218. Constraints after forgetting a label

<a name="s218-00"></a>

A non-negative column vector $u$ is formed by sixteen $w_I$ followed by a triangular arrangement of 136 $d_{IJ}$. This section presents all 426 rows of $Au\le b_0$. The set is encoded in the program using the sum of four bits of $1,2,4,8$, and is enumerated in increasing order of encoding.

<a name="s218-01"></a>

### Direct constraints, 170 lines in total

For each $I$ and each $i\in E$, there is $\sum_Jd_{IJ}\le w_I$ on the two types of $J$ that contain $i$ and avoid $i$. The two projection bounds in [Section 134](proof.md#s134) are each tested using $Y_I$. There is $p=|I|$

$$
\begin{aligned}
 (4-p)w_I+\sum_{i\notin I}w_{I\cup\{i\}}&\le\binom4{3-p} &&(p<4),\\
 p w_I+\sum_{i\in I}w_{I\setminus\{i\}}&\le\binom4{5-p} &&(p>0).
 \end{aligned}\tag{X6}
$$

The first one is taken in $E$. For the ternary set that intersects $I$ exactly at $E$, sum the masses of all its four-element extensions to obtain the first formula. For the five-element set under the same conditions, sum the masses of all its four-element subsets to obtain the second formula. The five-element boundary and the next six-element boundary are described in Sierant’s Appendix C, Proposition 10 [R223](references.md#r223). Finally, for $|I|=2$ and $i\in I$, a six-frame single-point bound is applied to the four basis vectors of $S$ and $I$, yielding $w_{\{i\}}+w_I\le2$. There are a total of $128+30+12$ rows.

<a name="s218-02"></a>

### Merge constraints, each forgotten tag: 64 rows

Fix $a_0\in E$, set $B=E\setminus\{a_0\}$. For $I\subseteq B$, set

$$
Y'_I=Y_I+Y_{I\cup\{a_0\}},\qquad
 w'_I=\operatorname{tr}Y'_I,\qquad d'_{IJ}=\operatorname{tr}(Y'_IY'_J).
$$

This is the classification after expanding $S$ into a five-dimensional space. Although the combined columns may not be equal in amplitude with the remaining four, the geometric constraints involve only the frame and do not involve amplitude at all. After combination, each $d'$ becomes four terms, including the multiplicity of symmetric positions.

- For $I\subseteq B$ and $L=\varnothing,B$, use the endpoint bound of equation (4) in [Section 167](proof.md#s167).

$$
\sum_{j\in B}d'_{I,L\triangle\{j\}}\le w'_I+4(1-d'_{LL}) .
$$

- For $i,j\in B,\ i\ne j$, it is abbreviated as $ij=\{i,j\}$. Using the common constraints in [Section 202](proof.md#s202) and the inferences of (W7) and (W11),

$$
\begin{aligned}
 w'_i+w'_{ij}&\le4,&2w'_i+3w'_{ij}&\le10,\\
 3w'_{ij}+2d'_{ij,ij}&\le10,&
 w'_{ij}+d'_{ij,ij}+d'_{ij,i}&\le4 .
 \end{aligned}
$$

The third item is taken only once per unordered pair. To illustrate the origin of the second item, in the seven columns $S'$ and $i,j$, one label different from $i$ is removed, and for the five deletions that retain $j$, a six-frame single-point bound containing $i$ is obtained. The four-element sets containing $i$ but avoiding $j$ appear twice, while those containing both appear three times.

- For each $|L|=2$ of $L\subset B$, let $\mathcal N=\{L\triangle\{i\}:i\in B\}$ and $R=4-w'_L-d'_{LL}$ be defined. According to [Section 205](proof.md#s205) (W12),

$$
\sum_{J\in\mathcal N}d'_{IJ}\le w'_I+4R\quad(I\subseteq B),
 \qquad \sum_{I,J\in\mathcal N}d'_{IJ}\le\sum_{I\in\mathcal N}w'_I+8R.
$$

Each $a_0$ produces $16+21+27=64$ rows. All variables are shifted to the right, forming the system in the above order. The specific enumeration order is fully described in Appendix X2 and the verifier.

<a name="s219"></a>

## 219. A partition preserving boundary values

<a name="s219-00"></a>

Transform $z_I$ into $h^{4-|I\triangle v|}\prod_{i\in I\triangle v}s_i$ and $0\le s_i\le h$. Finally, take $h=1$. In $v$ and $E\setminus v$, name them in descending order according to $s_i$. If $k=0,4$, there is only one order. If $k=2$, there are six orders for interweaving two already sorted binary pairs. The program corresponds $v=0,15,3$ with $k=0,4,2$. The generating elements are written on the four ordered coordinates and the final coordinate $h$, and the original labeling order is restored when substituted.

Let $O=(0,0,0,0,1)$, the first four coordinates of $A_i$ be $4-i$ zeros followed by $i$ ones, and the last coordinate be 1. Abbreviate as $A=A_1,B=A_2,C=A_3,E'=A_4$. Also define $H=O+B,\ K=A+C$. The ordered parameter cone is generated by $O,A,B,C,E'$, with weights being $h-s_{(4)},s_{(4)}-s_{(3)},s_{(3)}-s_{(2)},s_{(2)}-s_{(1)},s_{(1)}$. Parentheses indicate the ordered positions. When dividing along two rays $u_1,u_2$, the smaller value of the two variables is assigned to $u_1+u_2$ each time, and the remainder remains on the larger variable side. Therefore, the following table covers the closed parameter domain.

| $k$ | The five-element generating sets used in each order |
| --- | --- |
| $0,4$ | $(O,A,H,C,E')$, $(H,A,B,C,E')$ |
| $2$ | $(O,A,B,K,E')$, $(O,K,H,C,E')$, $(H,K,B,C,E')$ |

The first row is divided along $O,B$. The last row is first divided along $A,C$, and then the portion remaining after $C$ is divided along $O,B$.

<a name="s219-01"></a>

### How to use the boundary

In each generating group, the right and left sides of the five non-negative weights expansion (X5) are subtracted from each other. $h-s_{(4)}$ is precisely the sum of the weights assigned to both $O,H$. The absent generating elements are set to zero. The entire octal polynomial is divided into two parts based on the presence or absence of these two types of weights.

- The sum of the monomials that contain neither of these two powers equals the boundary value where both are set to zero. If $h>0$, then there is at least one $s_i=h$, so at least five amplitudes are equal. For the positive parameter, remove the homogeneous factor and directly use (W4) proven in [Sections 201](proof.md#s201)–207. When there is a zero parameter, the smaller parameter can be approached from positive values toward zero, while keeping the largest parameter as $h$, and then use polynomial continuity. When $h=0$, the entire expression is zero. Here, only the boundary values of the entire term are controlled, and no individual coefficients are asserted to be non-negative.

- Any monomial containing $O$ or $H$ should be compared term by term. If there is only one such generating element in the pentagon, the $\binom{12}4-\binom{11}3=330$ term is retained. If both appear, the $\binom{12}4-\binom{10}2=450$ term is retained.

Each retained position is denoted by $c_0^{\mathsf T}u\le t_0$. All 153 integers are divided by the greatest common divisor, and only the identically simplified results are combined for comparison. For each comparison, the attachment provides the positive integer $L$ and non-zero terms of the 426-dimensional non-negative integer multiplier $y$. The validation condition is

$$
A^{\mathsf T}y\ge Lc_0,\qquad b_0^{\mathsf T}y\le Lt_0 .\tag{X7}
$$

Due to $u\ge0$, multiplying by the left side and adding yields the required comparison. This is similar to the certificate form in [Section 207](proof.md#s207), but the parameter domain is handled differently.

| Location of the common value | Cone Number | Positions retained | Different comparisons | Integer comparisons including right sides | Maximum denominator |
| --- | --- | --- | --- | --- | --- |
| Items 1–4 | 2 | 780 | 660 | 100,980 | 379,288,104 |
| Items 5–8 | 2 | 780 | 660 | 100,980 | 426,346,046 |
| Items 3–6 | 18 | 6,660 | 4,512 | 690,336 | 5,911,038,693 |
| Total | 22 | 8,220 | 5,832 | 892,296 |  |

The certificate data is grouped by masks, with 153 target integers, a denominator, and sparse multipliers numbered from zero within each group. Initially, candidates are found using floating-point linear programming, and the multipliers are recovered via rational operations. The proof relies solely on the integer substitution of (X7). Appendix X2 records five exponents and eight linear factors in non-adjacent bases, with each value at the full-one input being at most 10. Thus, the coefficients are at most $10^8$. Additionally, the summation of at most 256 terms and the factor of at most 56 still remain within the safe integer range. The input integers are also checked item by item, and arbitrary-precision integers are used for multiplication. An independent Python program reconstructs all positions using sets, five-exponent indices, and direct counting. Both verification methods ensure no duplicates, no omissions, and non-negativity. All certificates have equal values at the right end.

The sum of the two parts proves (X5). Therefore, there is (X4) under (X2). The matching identity (W20) yields the global optimal value. The equality and stability are proved in [Sections 223](proof.md#s223)–225. $\square$

<a name="s220"></a>

## 220. A counterexample for the semidefinite relaxation

<a name="s220-00"></a>

Line 426 in [Section 218](proof.md#s218) plus $d=(d_{IJ})\succeq0$ is still insufficient to derive (X5) for the three large and one small branches. Taking $v=7$, then $M_I=1$ corresponds to $1\le I\le14$, with both ends being zero. Only non-zero weights are taken for the three masks in $5,7,13$, arranged in this order

$$
w=(6/5,1,3/5),\qquad
 d=H_0\begin{pmatrix}17/10&23/50\\23/50&7/50\end{pmatrix}H_0^{\mathsf T},
 \qquad H_0=\begin{pmatrix}6/11&0\\5/11&0\\0&1\end{pmatrix}.
$$

The remaining rows and columns are filled with zeros. The determinant of the intermediate matrix is $66/2500>0$. After multiplying by 6,050, all values become integers; Appendix X2 applies this to all 426 rows directly. When $s=(0,1,0,2/5)$, the left side minus the right side equals $81/625$. Taking the true internal point $s=(1,999,2,400)/1000$, the same difference is

$$
\frac{24212198059713005653}{189062500000000000000}>\frac18 .
$$

Therefore, even when dividing the parameter domain into subdomains, the direct proof relying solely on the above linear and semidefinite constraints encounters obstacles. This relaxation point is not a quantum frame. For example, by ignoring mask 2, $w'_5=11/5$ and $d'_{55}=17/10$ are involved, while [Section 204](proof.md#s204) (W11) gives $d'_{55}\le2-3/5+3/25=38/25$. This indicates an additional constraint that can be utilized. The above positive difference cannot refute E27.

<a name="s221"></a>

## 221. Strict loss on nonaffine supports

<a name="s221-00"></a>

Consider one side. Suppose that the eight columns lie in the span of the computational vectors indexed by $B$. Under either of the two conditions listed below we claim

$$
F(N)+\mathcal D(N)\ \le\ F_*-1344D. \tag{X8}
$$

- $B$ has exactly eight points and is not an affine three-space.

- For each non-zero binary vector $h$, $|B\cap(B+h)|\le6$. This allows $B$ to have more than eight points.

<a name="s221-01"></a>

### Control $a$ first

In both cases, there are no two distinct parallel planes in $B$. Two such planes would form an eight-point affine three-space. Every nonzero direction in that space would give at least eight points in the intersection of $B$ with its translate. According to the plane formula in [Section 134](proof.md#s134), after applying the fourth exterior power of $B$ to $(d/4)\Pi_{\rm F}$, we obtain the diagonal projection of the plane coordinates. Thus, $0\preceq M\preceq I$. Denoted as $X=\operatorname{diag}(x_A)$, there is

$$
a=\operatorname{tr}(M X M X)\le\operatorname{tr}(X M X)=b .
$$

<a name="s221-02"></a>

### Bounding the individual pair sums in seven columns

Choose any seven columns and fix two of them $x,y$. Here, letters denote unit orthogonal column vectors. Let $p_{xy}$ be the sum of all $m_A$ elements that lie within these seven columns. Define $\xi=x\wedge y$. For each unordered pair $e$ in $B$, let $k_e$ represent the number of planes that contain it and are located within $B$. Complete the seven columns into a basis $\mathbb C^B$, use the plane projection formula, and sum the other two positions to obtain

$$
p_{xy}\le\sum_{e\subset B,\ |e|=2}k_e|\xi_e|^2.\tag{X9}
$$

Specifically, for a single plane $A$, when its unit wedge vector is sequentially contracted along $x,y$, the squared norm in the second form is $\sum_{e\subset A}|\xi_e|^2$, since the corresponding complement pairs are distinct. Reading the same squared norm in the complement basis yields the contribution of this plane to all four-dimensional outer products containing $x,y$.

If $e=\{u,u+h\}$, and every other pair in the same direction uniquely yields a plane passing through $e$, then $k_e=|B\cap(B+h)|/2-1$. Under the second condition (X9), $p_{xy}\le2$ is directly obtained. The eight-point non-affine set has only one aspect that may need to be handled, namely the existence of $h\ne0$ such that $B+h=B$.

At this point, $B$ is the union of four $h$ pairs. The four pairs give affinely independent points in the quotient by the span of $h$. Otherwise their preimage would be an affine three-space. Each plane must be the union of two complete $h$ pairs, since the four distinct quotient labels cannot have XOR zero. Thus, $h$ pairs consist of $k_e=3$, and cross-pairs consist of $k_e=1$. The eighth column, supplemented by $z$, is paired with $\zeta=x\wedge y\wedge z$. Remove all terms containing $z$ from the right end of (X9). Each ternary label can fall on a single plane, and when it contains a complete $h$ pair, it falls on a single plane. Write $\mathcal E_h$ as a set of four $h$ pairs, resulting in

$$
p_{xy}=1+2\sum_{e\in\mathcal E_h}|\xi_e|^2
 -\sum_{e\in\mathcal E_h}\ \sum_{J\supset e,\ |J|=3}|\zeta_J|^2
 \le1+\sum_{e\in\mathcal E_h}|\xi_e|^2\le2 .
$$

The intermediate inequality is denoted by $a_z\zeta=\xi$, and on the fixed complement $e$, Cauchy–Schwarz inequality applies. Here, $a_z$ represents interior contraction, and the same holds for complex frames.

<a name="s221-03"></a>

### Return from seven columns to eight columns

In $b=\sum_A m_A\prod_{i\in A}t_i$, write $t_i=t_7+s_i$. Terms containing a positive power of $t_7$ involve only marginals of order at most three. For a fixed triple, pair or singleton the sum of the weights of the incident four-sets is at most 1, 3 or 7, respectively. The total weight is at most 14. See [Sections 134](proof.md#s134)–135. The standard eight columns attain all four bounds. Indeed each triple lies in one affine plane. Counting incidences gives three planes per pair, seven per point and fourteen in total. Thus every term containing a positive power of $t_7$ has nonnegative coefficient in the difference $C(t)-b$ expressed in $s_i$ and $t_7$. The remaining part consists only of the quartic terms in the first seven columns with $s_i$ as the variable. The 105 basic constraints in [Section 131](proof.md#s131) are given by ternary, penta-, and hexaframe bounds, and the additional 21 binary constraints have just been proved. Thus, the 210 rational certificates in [Section 131](proof.md#s131) yield $b\le C(t)$. Combined with $a\le b$, we obtain (X8).

Apply the stabilizer-basis conclusion after the corresponding Clifford change of basis. The complex conjugate of the second side also retains Clifford properties. No assumption of basis alignment of computational bases within the support is made here. Appendix X1 enumerates 12,870 eight-element sets over four binary bits, among which 12,000 have no non-zero translation period, 840 have exactly one non-zero period, and 30 are affine three-spaces. The argument for any dimension does not depend on this sampling.

<a name="s222"></a>

## 222. Full-dimensional comparison and affine ordering

<a name="s222-00"></a>

Now, assume that the coordinates of one side of the frame are those of an eight-point affine three-space. By using the Clifford transformation and removing the fixed zero point, it can be transformed into a unitary matrix $W$ of $d=8$. For all positive spectra,

$$
F_*-F(N)\ \ge\ \mathcal D(N)+168\big(C(t)-b_W(t)\big),\qquad
 b_W(t)=\sum_A m_A(W)\prod_{i\in A}t_i . \tag{X10}
$$

Moreover, by expanding $C-b_W$ using $e_j=t_j-t_{j+1}$ ($0\le j\le6$) and $t_7$, each coefficient is non-negative, and all coefficients containing $t_7$ are zero.

<a name="s222-01"></a>

### The three-qubit comparison

These are two comparisons from Kang’s three-qubit results [R237](references.md#r237) in the form used under normalization in this paper. A derivation is provided to illustrate the required corrections. All three-edge values are exactly 1, so the binary sum in the seven columns is exactly $3-1=2$. The expansion in [Section 221](proof.md#s221) transforms the problem into a per-coefficient comparison with [Section 131](proof.md#s131) and procedure Q4. This also proves the coefficient assertion.

Write $\xi_{AB}=|M_{AB}|^2$. Here $M^2=2M$, and simultaneously take the complement to maintain $\xi_{AB}$ and $m_A$. In fact, the complementary planes on the standard frame form a whole block, and the anti-linear Hodge operator preserves its image. The fourth exterior power of the unitary basis transformation commutes with the Hodge operator to a determinant factor of modulus one, so the conjugate projection still retains this property. According to [Section 134](proof.md#s134), for each label $i$, the sum of the weights in row $A$ and excluding $i$ is at most $m_A$, and the total is $2m_A$. Hence, they are respectively $m_A$. Let $z_A=\log(x_A/\sqrt D)$, then $z_{A^c}=-z_A$, $\sum_B\xi_{AB}z_B=0$. By taking the complement,

$$
(a-b)/D=\sum_{A,B}\xi_{AB}\cosh(z_A+z_B)-\sum_A m_A\cosh(2z_A).
$$

Using the scalar inequality at the beginning of [Section 138](proof.md#s138), take $f(x)=\sinh(x)/x$ and $f(0)=1$.

$$
2\cosh(x+y)\le\cosh^2x+\cosh^2y+xy\big(f(x)^2+f(y)^2\big).
$$

The row mean is zero, eliminating the cross terms. Thus, the above equation gives $(a-b)/D\le\sum_A m_A=14$. There is no restriction on the magnitude of $z_A$. Substituting into the pairing decomposition yields (X10). For affine support, the planar compression, pairing values, and deficit in the environment are all the same as the values after removing the fixed zero position. Combining (X8) and (W20), the strict difference in Theorem 26.2 is established.

<a name="s222-02"></a>

### Lemma · Affine Order Lemma

Assign any eight non-negative real numbers to the eight binary labels, allowing repetitions. If the sum of plane products equals its value for the nonincreasing arrangement along the integer labels, an invertible affine transformation puts the values in that order.

According to [Section 209](proof.md#s209), fix the non-zero direction $h$, and move the larger number in each of the four direction pairs to the smaller end of the labels. Planes containing the direction are unchanged in weight. Every other plane selects one point in each direction pair with even parity relative to a linear section. The total from these planes is half the sum of two products, the product of the four pair sums and the product of the four directed differences. Sorting replaces only the latter product by its absolute value. Therefore, if there are no equal pairs, swapping odd-numbered pairs will strictly increase the planar product sum. Since the maximum value is already achieved, only even-numbered pairs need to be swapped. If there are equal pairs, they can be used to adjust the parity of the number of exchanges.

Use the four-point hyperplane with the highest non-zero bit of $h$ equal to zero as the cross-section of the quotient. The indicator function of any even subset of the four points is an affine function, since it is a constant or an indicator function of a two-point line. Thus, this step is precisely implemented by $x\mapsto x+\ell(\bar x)h$, $\ell$ is this affine function, and $\bar x$ is the quotient label. If there is still a strict reverse order, the difference between the corresponding two labels is taken as $h$, and the sum of the integer labels multiplied by the value strictly decreases. Ending after a finite number of steps, the combination of all operations remains affine. Appendix X1 checks this conclusion using 30 plane systems and 128 adjacent equal patterns. $\square$

<a name="s223"></a>

## 223. Mass outside the support and the anticommutation deficit

<a name="s223-00"></a>

Proof of Lemma 26.3. Let $g=F_*-F(Z)$. By (W20),

$$
2g=F_*-F(N_U)+F_*-F(N_V)+\|A_U-A_V\|_{\rm F}^2.
$$

Assume (X4) ensures that the three terms are non-negative and $\mathcal D(N)\le2g$ on both sides. Write $\eta=g^{1/4}$. If $\eta>10^{-9}\lambda^4$, the distance between unit vectors is at most 2, which is given by (X3). Here, set $\eta\le10^{-9}\lambda^4$, including $\eta=0$.

Discussed separately for each side; $U$ refers to the current frame, $N=U\Lambda U^\dagger$, $\rho=N^2$. According to [Section 208](proof.md#s208) (W16) and Lemma 25.2.

$$
\epsilon=2\sum_P p_P s(P)\le2g,\qquad
 p_P=d^{-1}|\operatorname{tr}(\rho P)|^2,\quad
 s(P)=\sum_{Q:\,PQ=-QP}p_Q .
$$

Here $r=8,L=1024$, $\sqrt{\epsilon}\le\sqrt2\,\eta^2$ satisfy the smallness conditions of this lemma. After applying a Clifford transformation on one side, the diagonal matrix $\rho_0$ with the same spectrum is obtained, and let $N_0=\sqrt{\rho_0}$ be given by (W23).

$$
\|\rho-\rho_0\|_{\rm F}\le128\eta,\qquad
 \|N-N_0\|_{\rm F}\le128\eta/\lambda .\tag{X11}
$$

Let $B$ consist of the eight occupied labels of $\rho_0$, let $P$ project onto their span, and $P^\perp=I-P$. We do not assume that $B$ is affine for now.

<a name="s223-01"></a>

### The interior and exterior are distinguished by translation

Let $c_x=\rho_{xx}$. If $B+h\ne B$, there exists $x\in B$, and $x+h\notin B$. Hence $|c_x-c_{x+h}|\ge\lambda^2-256\eta\ge\lambda^2/2$. A Pauli operator $Q$ with displacement $h$ anticommutes with $Z^z$ satisfying $z\cdot h=1$. The binary Fourier orthogonality implies

$$
s(Q)\ge\sum_{z:\,z\cdot h=1}p_{Z^z}
       =\tfrac14\sum_x|c_x-c_{x+h}|^2\ge\lambda^4/16.
$$

According to the definition of $\epsilon$, the total Pauli mass at displacements that do not preserve $B$ is at most $8\epsilon/\lambda^4$. On each diagonal of the matrix with a fixed displacement, the Pauli expansion again yields the Parseval identity. All matrix elements of $P^\perp\rho P$ occur at these displacements, therefore

$$
\|P^\perp\rho P\|_{\rm F}\le4\eta^2/\lambda^2.
$$

Let $\alpha=\|P^\perp U\|_{\rm F}$. First, from (X11), we obtain $\alpha\le128\eta/\lambda^2<1/2$, and then

$\|P^\perp\rho P^\perp\|_{\rm F}\le\alpha\|P^\perp\rho\|_{\rm F}$, which is the result of inserting the support projection using $UU^\dagger$ on the right side. Therefore

$$
\|P^\perp\rho\|_{\rm F}\le8\eta^2/\lambda^2,\qquad
 \alpha\le8\eta^2/\lambda^4,\qquad
 \beta:=\|P^\perp U\Lambda\|_{\rm F}\le8\eta^2/\lambda^3 .\tag{X12}
$$

<a name="s223-02"></a>

### Orthogonalization and purity cost

Let $J$ be the isometric mapping that embeds the eight-dimensional space into the environment according to $B$. Decompose $J^\dagger U$ into $W H$, $W$ is unitary, $H=(I-U^\dagger P^\perp U)^{1/2}$. Take $\widehat U=JW$, $\widehat N=\widehat U\Lambda\widehat U^\dagger$. Since $(I-H)^2\preceq I-H^2$ and $\|I-H\|_{\rm F}\le\operatorname{tr}(I-H^2)=\alpha^2$, there

$$
\begin{aligned}
 \|U-\widehat U\|_{\rm F}&\le\sqrt2\,\alpha,&
 \|(U-\widehat U)\Lambda\|_{\rm F}&\le\sqrt2\,\beta,\\
 \|\Delta\|_{\rm F}&\le2\sqrt2\,\beta\le24\eta^2/\lambda^3,&
 \|\widehat N-N_0\|_{\rm F}&\le129\eta/\lambda ,
 \end{aligned}\tag{X13}
$$

Here $\Delta=N-\widehat N$. The same decomposition yields $\|P\Delta P\|_{\rm F}\le2\alpha^2$, $\|P^\perp\Delta P^\perp\|_{\rm F}\le\alpha^2$.

$F$ is regarded as the value of a real multilinear function of eight arguments composed of four inner products on the same vector. Each inner product uses the same Pauli matrix. Two pairs of inputs are handled via Pauli orthogonality and Cauchy–Schwarz, while the other two pairs are directly treated using operator norms. Therefore, the modulus of the mixed terms is at most the product of the norms of the eight inputs. Starting from $\widehat N$, $F(N)$ is expanded, and the sum of terms containing at least two factors $\Delta$ does not exceed $247\|\Delta\|_{\rm F}^2$, due to $\|\Delta\|_{\rm F}\le1$. The two diagonal blocks in the linear term sum up to $24\alpha^2$.

The next term of the remainder contains only the cross-block part of $\Delta$. If the other seven inputs are all $N_0$, this part is zero. Indeed, for the Pauli matrix to have a non-zero expectation on $N_0$, the two displacements must be equal. Thus, it sends the diagonal labels to the diagonal labels, and it is impossible for only one side to leave $B$. The seven additional inputs are transferred one by one from $\widehat N$ to $N_0$, and the resulting upper bound is $56\|\Delta\|_{\rm F}\|\widehat N-N_0\|_{\rm F}$. If $B$ is an affine three-space, this part can be eliminated directly on $\widehat N$, because any Pauli pair with a non-zero expectation for $\widehat N$ will keep both sides at $B$. In summary,

$$
|F(N)-F(\widehat N)|\le
 2^{18}\big(\eta^4/\lambda^8+
  \mathbf1_{\{B\ {\rm  nonaffine }\}}\eta^3/\lambda^4\big).\tag{X14}
$$

If $B$ is not affine, [Section 221](proof.md#s221) gives $F_*-F(\widehat N)\ge1344D\ge1344\lambda^8$. On the other hand, (X14) plus $2g$ is strictly less than this number at the current threshold, which is a contradiction. Therefore, both sides have $B$ as an affine three-space, and on each side there is

$$
F_*-F(\widehat N)\le2^{19}\eta^4/\lambda^8.\tag{X15}
$$

This proof takes into account a detail. The linear term across blocks on non-affine supports disappears automatically at the diagonal reference matrix, so the cubic error is retained first in (X14).

<a name="s224"></a>

## 224. Clustering close eigenvalues and testing equality

<a name="s224-00"></a>

First, use an affine transformation to move $B$ into a standard three-digit support. At most three exception labels can be assigned in [Section 209](proof.md#s209). Now, there can be four or more exception labels, and the loss caused by misplacement must be controlled.

Let $\eta>0$, take $\theta=2^{25}\eta/\lambda^2$. Group the probability $t_i$ according to whether the adjacent difference is strictly greater than $\theta$. Cut at places where the difference is large, and the total span within each group is at most $7\theta$. Write $t_{\pi(a)}$ for diagonal entry $a$ of $\rho_0$. From (X11)–(X13), on the standard support

$$
\|W\Lambda^2 W^\dagger-J^\dagger\rho_0J\|_{\rm F}
 \le128\eta+2\sqrt2\,\alpha\le129\eta .
$$

Expanding the square between the two eigenbases gives $\sum_{a,i}|W_{ai}|^2(t_i-t_{\pi(a)})^2$. The sum of $|W_{ai}|^2$ over cross-group terms is at most $(129\eta/\theta)^2$. Take the polar decomposition of each diagonal block, replace its singular values by one and set the off-block entries to zero. This gives a unitary $R$. Since $(1-s)^2\le1-s^2$ holds for $0\le s\le1$,

$$
\|W-R\|_{\rm F}\le\sqrt2\cdot129\eta/\theta<192\eta/\theta .
$$

In the coefficient polynomial of [Section 222](proof.md#s222), the adjacent differences within groups are set to zero, and only the differences between groups are retained. For $R$, the remaining polynomial is the planar product sum of the standard permutation minus the planar product sum of the $\pi$ permutation. The reason is that when the eigenvalues within a group are identical, rotation no longer affects $b_R$. These remaining coefficients are non-negative integers.

For $W$ and $R$, the difference of the coefficients at the same position is at most

$$
70\cdot 24\cdot16\,\|W-R\|_{\rm F}<1/2 .
$$

In fact, the norm difference of the fourth exterior power is at most $4\|W-R\|_{\rm F}$, as can be seen by subtracting each term of the fourth tensor power. The norm of the intermediate operator is 2, and the coefficients are 16 when the basis is changed on both sides. The degree of any monomial in the expansion of each four-element set is at most $4!$. Finally, it is given by $\eta/\theta=\lambda^2/2^{25}\le2^{-25}$.

If a surviving coefficient for $R$ is nonzero, the corresponding coefficient for $W$ is at least $1/2$. Every surviving factor is at least $\theta$, including $t_7=\lambda^2$ since $2^{25}10^{-9}<1$. Given that all other coefficients are non-negative and (X10), $F_*-F(\widehat N)\ge84\theta^4$, and (X15) are contradictory. Hence, all residual coefficients are zero. Each group is assigned the same value, while the values between different groups are strictly decreasing. In this case, the arrangement of $\pi$ is optimal, and the affine ordering lemma in [Section 222](proof.md#s222) provides an affine transformation that orders all groups simultaneously. The probability error of placing the original $\rho_0$ into each label is at most $7\theta$. In the transformed basis,

$$
\|J^\dagger N_0J-\Lambda\|_{\rm F}\le\sqrt8\cdot7\theta/(2\lambda)
 \le10\theta/\lambda .\tag{X16}
$$

If $\eta=0$, (X11) yields $N=N_0$, and given (X10) and zero deficit, this arrangement is precisely optimal. This can be established directly using the affine ordering lemma; (X16) remains valid in $\theta=0$, without division by $\theta$.

<a name="s225"></a>

## 225. Two-sided Clifford alignment

<a name="s225-00"></a>

Perform the above support and labeling transformations on both sides. $U',V'$ represents the eight-dimensional unitary factors of each transformed state, $\widehat U=J_A U',\widehat V=J_B V'$. $K(U)$ in [Section 210](proof.md#s210) is obtained by normalizing the four-order Pauli tensor to an eight-frame representation. From (W20), after removing the matrix element weights

$\|K(U)-K(V)\|_{\rm F}\le\sqrt{2g}/\lambda^4$. Derived from (W22) and (X12)–(X13),

$$
\|K(\widehat U)-K(\widehat V)\|_{\rm F}
 \le\left(2\cdot8^5\cdot12+\sqrt2\right)\eta^2/\lambda^4
 \le2^{20}\eta^2/\lambda^4\le1 .
$$

After the affine support is transformed into the standard support, the $I,Z$ count on the additional zero position cancels out the normalization factor. By Lemma 25.3, there is a three-qubit Clifford unitary $L$, including a global phase, such that

$$
\|U'(V')^\dagger-L\|_{\rm F}\le2^{19}\eta^2/\lambda^4 .
$$

Replace $Z$’s two frames with $\widehat U,\widehat V$, then replace the central positive matrix $U'\Lambda(U')^\dagger$ with $\Lambda$, and finally replace the relative unitary matrix with $L$. From (X13), (X16) and the above formula, the total distance in three steps does not exceed

$$
24\eta^2/\lambda^4+129\eta/\lambda+10\theta/\lambda+
 2^{19}\eta^2/\lambda^4\le 10^9\eta/\lambda^4 .
$$

The obtained $J_A\Lambda L J_B^\dagger$ belongs to $\mathcal O_\mu$, since the transpose of a Clifford unitary is Clifford. The trivial upper bound when combining with the large $\eta$ is proved for (X3). In particular, if $g=0$, the errors on both sides are zero. Conversely each state in the orbit attains the same value because Clifford conjugation permutes the Pauli operators up to signs.

Lemma 26.3 is proved. [Section 219](proof.md#s219) verifies the two (X4) required for Theorem 26.1. [Sections 221](proof.md#s221)–222 verify the two (X4) required for Theorem 26.2, and both the ordered computational-basis state and its local Clifford image belong to the support class of Theorem 26.2. The seven-valued example in [Section 213](proof.md#s213) also applies to both theorems, demonstrating the sharpness of the unified exponent. $\square$

<a name="s226"></a>

## 226. Evidence on positive rank-eight spectra

<a name="s226-01"></a>

### Public status

The cited materials include a review of page E27 and its solution records [R230](references.md#r230). The companion includes an independent verification of the order-two comparison through rank eight. Xiao’s work [R224](references.md#r224) covers rank seven for registers of any size, providing explanations of human-machine collaboration and Lean engineering. The rank seven page in Left to Solve [R205](references.md#r205) can be used for verifying propositions and acceptance criteria. Kang’s version archive [R210](references.md#r210) handles spectra with at most three qubits on each side. The full-dimensional comparison in [Section 222](proof.md#s222) follows this prior work. The two-point rearrangement used in [Section 209](proof.md#s209) can also be referenced in Nistal’s public discussion [R236](references.md#r236).

This paper directly uses version two of Sierant’s preprint of the pairing decomposition [R222](references.md#r222), the antisymmetric sum of squares in Appendix B [R254](references.md#r254), and the exterior power and matching constraints in Appendix C [R223](references.md#r223). The boundary of the five-valued case is retained as a whole, while the non-negative coefficients within the four-valued case are processed. The support analysis also employs translation pairs, three-column contraction, and the integer nature of inter-group coefficients. The search did not establish priority for these statements.

<a name="s226-02"></a>

### Contribution of the equality conditions

The value comparison alone does not describe all optimizers. For the equality conditions see the positive defect and commutation argument in the [companion](Rank-Eight-Proof.md).

<a name="s226-03"></a>

### Integer certificates and analytic reductions

[Section 219](proof.md#s219) provides a finite proof of the 5,832 integer certificates required by the manuscript. The Python verifier only requires the standard library. Appendix X2 is executed by Node.js in the local code directory, or the certificate path can be passed as the first parameter to the script. Both implementations reconstruct individually the coefficients of 426 rows and 22 cones, as well as the relaxation counterexample in [Section 220](proof.md#s220). The labeling of X1 is used for cross-checking. The finite checks used here are the coefficientwise rank-seven comparison Q4, the fivefold boundary checks T2, U3 and W3, and the algebraic checks W1 and W2. No numerical solver is required. The geometric reduction is proved in Sections 221 and 222. The deficit decomposition and the projection, clustering and alignment estimates in Sections 223 to 225 supply the stability bound.

<a name="s226-04"></a>

### Scope of the support argument

The multiplicity proof alone does not cover arbitrary distinct amplitudes in larger ambient spaces. The separate rank-eight theorem in the companion paper covers the value for all such spectra. For a fourfold block starting at an odd index, [Section 220](proof.md#s220) rules out only a particular relaxation. Theorem 26.2 cannot transform an arbitrary eight-dimensional subspace into coordinate support in a stabilizer basis. [Section 225](proof.md#s225) does not optimize the dependence on $\lambda$.

<a name="s133"></a>

## 133. Nonlocal stabilizer entropy in rank eight

<a name="s133-01"></a>

### Problem and conventions

Let the two registers contain $n_A,n_B\ge3$ qubits. Fix a normalized bipartite pure state of Schmidt rank eight and denote its positive Schmidt amplitudes in order by $\mu_0\ge\cdots\ge\mu_7>0$, $\sum\mu_i^2=1$. Set $t_i=\mu_i^2$ and $D=\prod_{i=0}^7\mu_i$. For a state $\psi$ on $n=n_A+n_B$ qubits use

$$
F_2(\psi)=2^{-n}\sum_{P\in\{I,X,Y,Z\}^{\otimes n}}|\langle\psi,P\psi\rangle|^4,\qquad
M_2(\psi)=-\log_2 F_2(\psi).
$$

Consider the optimization that allows any complex unitary transformation and can shift the Schmidt directions beyond the original support. For the order-two comparison, Saturnboots gives an argument through rank eight on arbitrary registers. The remaining general case begins at rank nine. See the E27 survey in [R219](references.md#r219)

<a name="s133-02"></a>

### Theorem A

Any of the following two conditions is sufficient to ensure that the optimal states at all register sizes can be achieved.

$$
\psi_{\rm CB}=\sum_{i=0}^7\mu_i |i\rangle_A|i\rangle_B.
$$

- The product of the first four amplitudes is at most $9/4$ times the product of the last four amplitudes.

$$
4\mu_0\mu_1\mu_2\mu_3\le9\mu_4\mu_5\mu_6\mu_7.
$$

- At least six of the eight positive amplitudes are equal. The remaining two amplitudes can be located on either side of this common value, with any ratio allowed.

Let $\mathcal P$ be the fourteen quadruples in $\{0,\ldots,7\}$ such that the bitwise XOR is zero, $C(t)=\sum_{A\in\mathcal P}\prod_{i\in A}t_i$. Both of the above categories have exact values.

$$
\max_{U_A,U_B}F_2((U_A\otimes U_B)\psi_{\rm CB})
 =7\Big(\sum_i t_i^2\Big)^2-6\sum_i t_i^4+168 C(t)+1344 D.
$$

The corresponding minimum entropy is the negative binary logarithm of this expression. The first type contains a relative open set within the seven-dimensional simplex of the normalized spectrum, for example, eight distinct amplitudes proportional to $108,107,\ldots,101$. The second type allows the spectrum to approach the rank-decrease boundary arbitrarily, for example, proportional to $K,1,1,1,1,1,1,\epsilon$, $K\ge1\ge\epsilon>0$. Neither condition depends on the number of zero-amplitude elements in the environment.

<a name="s133-03"></a>

### Theorem B

If the optimal value is only taken among the real orthogonal transformations on both sides, then as long as

$$
t_7\ \ge\ \frac{t_5t_6}{t_5+t_6},
$$

The same optimal value formula holds. The real structure here is fixed as the computational basis of each register. Both types of applications in Theorem A utilize complex unitary transformations.

When three bits are paired with three bits, Kang’s results cover every eight-term spectrum. The determinant correction and Hodge method form the starting point for the following discussion. Singh’s leading research deals with full-dimensional spectra in equally sized containers, where all spectra are equal except for two terms, and zero amplitudes also participate in the counting of equal terms. The second type in this section counts only eight non-zero amplitudes, thus another family of results is obtained for larger containers. [Sections 134](proof.md#s134)–140 provide the proof, using Sierant’s original reduction and six-dimensional restriction, and with the integer certificates from [Section 131](proof.md#s131). The entire rank eight problem also includes more unbalanced and non-repetitive complex spectra. Kang manuscript v0.3 [R220](references.md#r220) · Singh-led research [R207](references.md#r207) · Sierant’s original text [R209](references.md#r209)

<a name="s134"></a>

## 134. Normalized exterior powers and two marginal inequalities

<a name="s134-00"></a>

Along Section III of Sierant, the smaller register is supplemented with pure zero states to the common local dimension $d=2^{\max(n_A,n_B)}$. The purity factor for the single-bit pure zero states is 1. The original local unitary can be a tensor identity matrix, so only an upper bound on the larger allowed set is required. The Cauchy–Schwarz reduction in Lemma 1 confines the values of the two unitaries to below the geometric mean of the two paired values, with one pair being the unitary on one side and its complex conjugate on the other. In the case of real orthogonality, this step still uses a real orthogonal frame. Take any such eight-column isometric frame $V=(v_0,\ldots,v_7)$, $N=V\,{\rm diag}(\mu_i)V^*$. According to Proposition 2 and Equations (39)–(43) in this paper, the pairing values are

$$
\mathcal I+6d^2Q+18d\,c_{\rm F}(N^2)-\mathcal D(N),\qquad
\mathcal I=7(\sum_i t_i^2)^2-6\sum_i t_i^4,
$$

Where $\mathcal D(N)\ge0$ and $Q=\|\Pi_{\rm F}(\Lambda^4N)\Pi_{\rm F}\|_{\rm HS}^2$, $c_{\rm F}(N^2)=\operatorname{tr}[\Pi_{\rm F}\Lambda^4(N^2)]$ are zero on the diagonal matrix. This paper takes this decomposition and the six-frame constraint of proposition 10 in that paper as external mathematical inputs. Zero-padding, pairing, and sector decomposition [R221](references.md#r221) · proposition 2 and antisymmetric sectors [R222](references.md#r222)

Let $q=4/d$, $E=\mathbb C^8$. On the 70 standard wedge coordinates of $\Lambda^4E$, set

$$
T=q^{-1/2}\Pi_{\rm F}\Lambda^4 V,\quad M=T^*T,\quad m_A=M_{AA},\quad \xi_{AB}=|M_{AB}|^2,\quad x_A=\prod_{i\in A}\mu_i.
$$

The subscripts $A,B$ all represent a four-element set. Due to the cyclicity of the trace,

$$
b:=c_{\rm F}(N^2)/q=\sum_A m_A x_A^2,\qquad
a:=Q/q^2=\sum_{A,B}\xi_{AB}x_Ax_B.
$$

The pairing value is therefore $\mathcal I+96a+72b-\mathcal D(N)$. On the standard frame, $M$ occupies a full 2×2 block in the coordinates of each complementary affine plane, with the rest being zero. Thus, $b=C(t)$, $a=C(t)+14D$. This yields the target values and reachability.

To establish an upper bound in any environment, treat $d$ computational labels as $\mathbb F_2^{\log_2 d}$. Let $w_L$ be the sum of the increasing coordinate wedges of all affine planes corresponding to a fixed two-dimensional linear direction $L$. Sierant’s plane formula is $q^{-1}\Pi_{\rm F}=\sum_L w_Lw_L^*$. Perform internal contraction of $w_L$ along each computational direction, resulting in one occurrence of each signed all-triple exterior product, since each triple set has a unique fourth complement point. Thus

$$
\sum_j a_j(q^{-1}\Pi_{\rm F})a_j^\dagger=I_{\Lambda^3\mathbb C^d}.
$$

Here, $a_j$ is contraction by the basis vector indexed by $j$, and $a_j^\dagger$ is left wedge multiplication by that vector. The equation remains unchanged when the orthonormal basis is replaced. Extend the eight columns of $V$ to an orthonormal basis. Keep the eight corresponding positive contraction terms and compress to $\Lambda^3E$. This gives

$$
G=I-\mathcal L_4 M\succeq0,\qquad \mathcal L_k X=\sum_{i=0}^7 a_i X a_i^\dagger\quad\text{ on  } \Lambda^kE\text{  operators }.
$$

Let $g_U=G_{UU}=1-\sum_{A\supset U}m_A$, $|U|=3$, and $\delta=14-\operatorname{tr}M$ be defined. Then $\operatorname{tr}G=\sum_U g_U=4\delta\ge0$. For $d=8$ no terms were discarded, so $G=0$. A larger register may have a nonzero contraction deficit.

For each $i$, let $P_i$ project onto the span of the basis four-wedges containing $i$. We claim

$$
T P_iT^*\preceq I,\qquad T(I-P_i)T^*\preceq I.
$$

The first equation comes from the above contraction identity, and only the $i$ term is kept separately. The second equation is the rank-7 compression inequality. Below is a direct proof, as well as a signed estimate for the real frame in [Section 140](proof.md#s140).

Let $B=q^{-1}\Pi_{\rm F}$. For each affine three-space $H$, define $B_H$ by the plane formula restricted to $H$, and let $I_H$ project onto the fourth exterior power of its coordinate subspace. We have the entrywise identity

$$
B-I=\sum_H(B_H-I_H).
$$

A nonplanar four-set spans a unique affine three-space. On a plane the diagonal difference is zero. Distinct parallel planes span a unique affine three-space, which accounts for every off-diagonal term. In $H$ the seven sums of complementary plane wedges, divided by $\sqrt{2}$, form an orthonormal basis of the range of $B_H$, and $B_H$ is twice its range projection. Contract these seven vectors with the eight coordinate vectors. The resulting $56$ vectors are distinct signed basis triples divided by $\sqrt{2}$, since each triple belongs to exactly one plane. Consequently for every unit vector $u$ in the coordinate space of $H$ and every $w$ in this range, $\|a_u w\|^2=\|w\|^2/2$. Projection onto $\Lambda^4(u^\perp)$ therefore has norm $1/\sqrt{2}$ on the range. Taking adjoints shows that the compression of $B_H$ to $\Lambda^4(u^\perp)$ is at most the identity. The projection of any seven-frame into the coordinate space of $H$ lies in such a hyperplane. Pull back each $B_H-I_H$ by the fourth exterior power of that frame and sum. Every term is nonpositive, giving the second bound over either field. Sierant’s Appendix C contains the single-contraction identity and the rank-seven compression [R223](references.md#r223).

It follows that $0\preceq M\preceq2I$. Put

$$
r_A=2m_A-\sum_B\xi_{AB}\ge0,\qquad R=\sum_A r_A.
$$

In the two projection inequalities, $T e_A$ is used as the test vector, yielding $\sum_{B\ni i}\xi_{AB}\le m_A$ and $\sum_{B\not\ni i}\xi_{AB}\le m_A$. Therefore, the absolute difference in mass on both sides of each row at position $i$ is at most $r_A$. Later on, both $\delta$ on the triple set and $R$ on the rows are used simultaneously.

<a name="s179"></a>

## 179. One high and two low amplitudes in rank eight

<a name="s179-01"></a>

### Theorem 23.4

In any register with at least three qubits on each side, the eight positive Schmidt amplitudes are proportional to

$$
(a,1,1,1,1,1,b,c),\qquad a\ge1\ge b\ge c>0
$$

under these hypotheses the ordered computational-basis state minimizes the order-two stabilizer entropy over all complex local unitaries. [Section 133](proof.md#s133) gives its value. The parameter $a$ may be arbitrarily large and $c$ arbitrarily close to zero. Together with the theorem for five equal extremal values, this leaves the case in which two of the three exceptions lie above the common value and one below it.

<a name="s179-02"></a>

### Grouping and Objectives

Three exceptions are recorded using $U$. These three labels are denoted by the single-bit mask $1,2,4$. It is agreed that $1$ corresponds to the position of $a$ with large amplitude. The remaining five labels and the five-dimensional space they form are denoted as $S$. The four-element set $A$ is classified using $I=A\cap U$, and its type is represented by binary AND masks. According to the notations in [Sections 134](proof.md#s134) and 167, let $Y_I=TP_IT^*$ be the various types of positive operators, $w_I=\operatorname{tr}Y_I$, $d_{IJ}=\operatorname{tr}(Y_IY_J)$. Here, $P_I$ projects onto all wedge coordinates of type $I$. Each $Y_I\preceq I_{\rm op}$ indicates whether a special label appears or not for each type. Set $t_1=1/a,\ t_2=b,\ t_4=c$, and divide the unnormalized four-term product by $a$. Thus,

$$
z_I=\prod_{j\in I\triangle\{1\}} t_j.
$$

Each $M_I$ represents the number of computational base affine planes of this type. It is 1 for the empty set and the whole set, and 2 for the rest. The reduction in [Section 134](proof.md#s134) transforms the problem into a proof.

$$
4\sum_{I,J} d_{IJ} z_I z_J+3\sum_I w_I z_I^2
 \ \le\ 7\sum_I M_I z_I^2+56z_\varnothing z_U .\tag{M1}
$$

Keep the 80 lines of linear bounds from [Section 167](proof.md#s167): 24 lines for point inclusion and point exclusion, 8 lines for each three-term and five-term edge, and 8 lines for the neighborhood estimates arising from empty set and full set. They depend solely on $U,S$ and have nothing to do with amplitude ordering. For any two distinct special labels $i,j$, further

$$
w_{\{i\}}\le2,\qquad w_{\{i\}}+w_{\{i,j\}}\le4 .
$$

The first formula is the six-frame single-point bound on $S\cup\{i\}$, which is the third inequality of Sierant’s theorem 10 [R223](references.md#r223). The second formula involves taking all six-element subsets containing $i$ within $S\cup\{i,j\}$, and summing the corresponding single-point bounds for the first formula. Each four-element set containing $i$ appears three times. A total of 9 rows are added.

<a name="s179-03"></a>

### Additional inequalities for mixed groups

Let $v=\{1\}$, $\mathcal N=\{\varnothing,\{1,2\},\{1,4\}\}$, $Y_{\mathcal N}=\sum_{J\in\mathcal N}Y_J$, and $R=2-d_{vv}\ge0$ be denoted. The following 9 lines are crucial in this section.

$$
\operatorname{tr}(Y_I Y_{\mathcal N})\le w_I+15R\quad(\forall I),\qquad
 \operatorname{tr}(Y_{\mathcal N}^2)\le \operatorname{tr}Y_{\mathcal N}+30R .
 \tag{M2}
$$

Add the three projection bounds from [Section 134](proof.md#s134) requiring label 1 to be present, label 2 absent and label 4 absent, respectively. Each neighboring type occurs twice, giving $Y_{\mathcal N}\preceq\tfrac32 I_{\rm op}$. Also $w_\varnothing\le1$. The pair types $w_I\le5/2$ follow from the corresponding triple marginal bound, and $w_U\le1$. Consequently for every $w_I\le5/2$ we have $\operatorname{tr}Y_{\mathcal N}\le6$. For $R\ge1/10$ this already gives (M2).

<a name="s180"></a>

## 180. A common direction from two near-extremal three-forms

<a name="s180-00"></a>

Assume $R<1/10$. Denote by $x$ the unit vector for the first exceptional label. Use the embedded ambient vectors also for local exterior coordinates. By Theorems 17 and 18 in Appendix C of Sierant [R223](references.md#r223), $W_{\rm F}$ is an antisymmetric stabilizer subspace and $q=4/d$. If $a_x$ denotes interior contraction along $x$, the adjoint of exterior multiplication by $x$, then

$$
F_x:W_{\rm F}\longrightarrow\Lambda^3\mathbb C^d,\qquad F_x f=q^{-1/2}a_x f
$$

It is a equidistant mapping. For the vector $u,w$, there is an exchange property.

$$
\langle a_u F_x f,a_w F_x g\rangle
   =\langle a_{\bar w}F_{\bar x} f,a_{\bar u}F_{\bar x} g\rangle .
 \tag{M3}
$$

All conjugates are taken in the ambient computational basis. This formula directly derives from $b_\alpha^\dagger b_\beta=b_{\bar\beta}^\dagger b_{\bar\alpha}$ in that paper, where $\alpha=\bar x\wedge\bar u,\ \beta=\bar x\wedge\bar w$ also applies. When exchanging the two contraction labels, $x$ must be replaced by $\bar x$, while $f,g$ remains unchanged.

Write $P$ as the projection to $\Lambda^3 S$, then $Y_v=F_x^* P F_x$. Denote its eigenvalues in a non-increasing order as $\lambda_1,\lambda_2,\ldots\in[0,1]$, and take the first two corresponding orthonormal eigenvectors as $f_1,f_2$. Let

$$
s=2-\lambda_1-\lambda_2,\qquad \eta=\sum_{i=1}^2(1/\lambda_i-1).
$$

By $w_v\le2$, $2-R=\sum_i\lambda_i^2\le\lambda_1^2+(2-\lambda_1)\lambda_2\le1+\lambda_2$, hence $\lambda_2\ge1-R$, $s\le2R<1/5$. Also, at most $s$, hence $R\ge2s-2s^2$, thus

$$
s<53/1000,\qquad \eta\le s/(1-s)<56/1000. \tag{M4}
$$

Decompose $F_x f_i/\sqrt{\lambda_i}$ into $\Phi_i+u_i$, where the former is a projection on $\Lambda^3 S$, and the latter is orthogonal to it. $\Phi_1,\Phi_2$ is orthonormal, $\sum_i\|u_i\|^2=\eta$. Under an orthonormal basis $e_1,\ldots,e_5$ in $S$, a fifth-order complex antisymmetric matrix is defined

$$
(Z_i)_{p q}=\operatorname{sgn}(p,q,T)(\Phi_i)_T,\quad
 T=\{1,\ldots,5\}\setminus\{p,q\},\quad p\ne q,
$$

Where $T$ is arranged in increasing order, with zeros on the diagonal. The coefficients are not taken as conjugates here. Taking the complement and contraction yields

$$
\langle a_{e_q}\Phi_i,a_{e_p}\Phi_j\rangle
 =\delta_{ij}\delta_{pq}-(Z_i^*Z_j)_{pq}.
$$

In the diagonal case, the term lacking the specified label is subtracted from all coefficients. In the off-diagonal case, two wedges differ only in one label. Taking the complement and swapping them results in a negative sign $p,q$.

Let $K=\sum_i Z_iZ_i^*$, then

$$
0\preceq K\preceq(1+\eta)I_5,\qquad \operatorname{tr}K=4. \tag{M5}
$$

In fact, using $(i,p),(j,q)$ as the matrix indicator

$\langle a_{e_q}(\Phi_i+u_i),a_{e_p}(\Phi_j+u_j)\rangle$

By (M3) this is a Gram matrix and hence positive semidefinite. The cross terms vanish because each exterior product in $u_i$ has at least one factor outside $S$ that contraction along $S$ cannot remove. The part on $\Phi$ is $I-[Z_1\ Z_2]^*[Z_1\ Z_2]$. For the two sets of test coefficients $h_1,h_2\in\mathbb C^5$ the absolute value of the error quadratic form is at most

$$
\sum_{i,j}\|u_i\|\|h_j\|\|u_j\|\|h_i\|
 \le \eta\sum_i\|h_i\|^2.
$$

This proves the operator bound, and the square of the Hilbert–Schmidt norm of each $Z_i$ is 2.

On the unit sphere of $\mathbb C^2$, take $a=(a_1,a_2)$ uniformly. Set $Z=\sum a_i Z_i$, $\Phi=\sum a_i\Phi_i$, $u=\sum a_i u_i$, $\epsilon=\|u\|^2$. From the unitary canonical form of the complex antisymmetric matrix, the squares of the singular values of $Z$ are $\alpha,\alpha,\beta,\beta,0$, where $\alpha\ge\beta\ge0,\ \alpha+\beta=1$. The fourth moment on the uniform sphere

$\mathbb E[\bar a_i a_j\bar a_k a_l]=(\delta_{ij}\delta_{kl}+\delta_{il}\delta_{jk})/6$

Given

$$
\mathbb E[2-4\alpha\beta]=\mathbb E\operatorname{tr}[(Z^*Z)^2]
 =\tfrac13\operatorname{tr}(K^2)\le\tfrac43(1+\eta).
$$

The traces produced by the two pairs are the same, because $\sum_i Z_i^*Z_i=K^{\mathsf T}$. Therefore $\mathbb E[\beta(1-\beta)]\ge(1-2\eta)/6$. From the concavity, we get $\mathbb E\beta\ge(1-\sqrt{(1+4\eta)/3})/2$. Also $\mathbb E\epsilon=\eta/2$, so a combination of $\beta>0$ can be selected.

$$
\frac{\epsilon}{\beta}
 \le\frac{\eta}{1-\sqrt{(1+4\eta)/3}}.
$$

For such $\Phi$, it can be written in a unitary basis in $S$, and $\Phi=y\wedge\theta$, $H=S\ominus\mathbb Cy$, $\theta=\sqrt\alpha\, e'_1\wedge e'_2+\sqrt\beta\, e'_3\wedge e'_4$, $e'_i$ are the orthonormal bases of $H$. This represents the expression of the same antisymmetric standard form as the complementary outer product, and the overall phase can be absorbed. Take another orthogonal unit combination, denoted as $\Psi+u'$, $\|u'\|^2=\epsilon'\le\eta$. Write $\xi=P_{\Lambda^3 H}\Psi$, $\rho=\|\xi\|^2$. The proof follows below

$$
\rho\le(\sqrt{1+\eta}+\sqrt\eta)^2
         \frac{\eta}{1-\sqrt{(1+4\eta)/3}}. \tag{M6}
$$

For any unit $z\in H$ we have $\langle a_y\Phi,a_z\Psi\rangle=\langle\theta,a_z\xi\rangle$. Replacing $\Phi,\Psi$ by the two combinations with errors adds terms of absolute value at most $\sqrt{\epsilon\epsilon'}$. By (M3) the perturbed inner product is $\langle a_{\bar z}\widetilde\Phi,a_{\bar y}\widetilde\Psi\rangle$, where a tilde indicates replacement of $F_x$ by $F_{\bar x}$ in the same linear combination. $\|\widetilde\Phi\|^2=1+\epsilon$, $\|a_{\bar y}\widetilde\Phi\|^2=\|a_y(\Phi+u)\|^2\ge1$, thus the partial norm of $\bar y$ is at most $\sqrt\epsilon$. The contraction directions $\bar z$ and $\bar y$ are orthogonal, and the second vector $a_{\bar y}\widetilde\Psi$ does not contain $\bar y$. Hence the absolute value of the inner product is at most $\sqrt{\epsilon(1+\epsilon')}$. Finally $\sup_{\|z\|=1,z\in H}|\langle\theta,a_z\xi\rangle|^2\ge\beta\|\xi\|^2$ since the four squared singular values of $z\mapsto z\wedge\theta$ are $\alpha,\alpha,\beta,\beta$. Combining the estimates proves (M6).

<a name="s181"></a>

## 181. A mixed inequality from a common direction

<a name="s181-00"></a>

Let $m$ be the sum of $m_A$ over all four-element sets containing $x,y$ with the other two elements in $H$. The normalized three-forms associated with the first two eigenvectors in type $v$ are $\Phi_1,\Phi_2$. The sum of squared norms of their components avoiding $y$ is $\rho$. Hence

$$
m\ge2-s-\rho .
$$

Compress $T^*T$ on $x\wedge y\wedge\Lambda^2 H$. Its second largest eigenvalue is at least $1-s-\rho$. In fact, by retaining only the terms corresponding to the two leading eigenvectors above, the projection yields a positive operator of rank at most 2, with a trace of at least $2-s-\rho$, and an operator norm at most 1. Consider the span of two orthonormal eigenvectors for the largest two eigenvalues of the compression. There must be a non-zero decomposable element in the corresponding two-dimensional 2-form space, because a two-form in four dimensions is decomposable precisely when its exterior square vanishes, and the binary homogeneous quadratic form must have a zero on the complex projective line. Therefore, the orthonormal basis $h_1,\ldots,h_4$ of $H$ can be re-selected.

$$
A=m_{\{x,y,h_1,h_2\}}\ge1-s-\rho .
$$

Let $B=m_{\{x,y,h_3,h_4\}}$. By summing the three-edge components containing $x,y,h_1$ or $x,y,h_2$, the total weight of the four cross pairs is at most $2-2A$. Hence $A+B\ge m-2+2A$.

In $Y_{\mathcal N}$, the part containing $y$ is denoted as $E$. The term containing $y$ in the empty type must include a complete pair from $h_1,h_2$ or $h_3,h_4$. After subtracting the two specified weights, the triple bounds for $\{y,h_1,h_2\}$ and $\{y,h_3,h_4\}$ leave a total mass of at most $2-A-B\le3(s+\rho)$. In the remaining two types, the terms containing $y$ must include $x,y$ and $h_i$. By summing the four triple marginal bounds of $\{x,y,h_i\}$, the total mass is at most $4-2m\le2(s+\rho)$. Therefore

$$
Y_{\mathcal N}-E\preceq I_{\rm op},\qquad
 \operatorname{tr}E\le5(s+\rho)\le 15R.
$$

The first inequality uses the bound for avoiding a point. To check the final numerical estimate, (M4) gives $\sqrt{1+\eta}\le1.028$, $\sqrt{\eta}\le0.237$ and $\sqrt{(1+4\eta)/3}\le0.639$. Hence by (M6)

$$
\rho\le \frac{1.265^2}{0.361\cdot0.947}s
   \le (6\cdot0.947-1)s,\qquad R\ge2(1-s)s\ge2\cdot0.947s.
$$

All terminating decimals are exact rational numbers. Testing with $Y_I\preceq I_{\rm op}$ and $Y_{\mathcal N}\preceq(3/2)I_{\rm op}$ gives the first and second inequalities of (M2), respectively. In this case even the coefficient $45/2$ suffices for the second.

<a name="s181-01"></a>

### Integer certificates

Appendix U3 has 98 constraint rows and 44 nonnegative variables. To check (M1), use $h$ to homogenize each $z_I$ to degree three by multiplying by $h$ for each exceptional label outside $I\triangle\{1\}$. All three parameters lie in $[0,h]$. Since the two smaller labels can be interchanged, it suffices to distinguish the three positions of $t_1$ in increasing order. Consider first three ordered coordinates, take $O=(0,0,0,1)$, and $A_1(r)=(0,0,1,r), A_2(r)=(0,1,1,r), A_3(r)=(1,1,1,r)$. The permutation that returns the first special label to its corresponding coordinate acts on each generator simultaneously.

Each sorting interval is divided into sixteen cones. When the maximum coordinate does not exceed $h/8$, use $O$ and all three $A_i(8)$. For the rest, use $(l,r)=(8,5),(5,4),(4,3),(3,2),(2,1)$ in turn, with the maximum coordinate located at $[h/l,h/r]$. The generating elements for each segment of three cones are

$$
A_1(l),\ldots,A_j(l),A_j(r),\ldots,A_3(r),\qquad j=1,2,3.
$$

Indeed, if the ordered coordinates are $a\le b\le c$, then first multiply by the weight $(c-b,b-a,a)$ and then by three $A_i(r)$. These weights are sequentially assigned to the corresponding $A_i(l)$, until the last coordinate increases from $rc$ to $h$. At most one weight needs to be split. This proves that the used cone covers the entire domain.

Each cone combines four generators in a non-negative linear combination, resulting in 84 sextic monomials. The appendix program generates the coefficient matrix for each of the $48\cdot84=4032$ monomials individually. Verification is performed only when two monomials have exactly the same coefficient table for all $z_Iz_J$ terms. Like the related sections, for each target $c_0^T z\le t_0$, with constraint $Az\le b$ as input, non-negative integer multipliers $y$ and positive integer denominators $D_0$ are generated. These are then substituted back item by item to verify $A^Ty\ge D_0 c_0$ and $b^Ty=D_0t_0$. The number of coordinates is at most 8, and each product coefficient in the expansion is at most $32^6$. All ordinary integer operations during formation of the target are less than $2^{53}$. The simplex tableau and back substitution use arbitrary-precision integers. The calculation verifies 2,296 integer certificates and 103,320 comparisons of coordinates and right sides. The largest common denominator is 82,320. All comparisons pass, giving (M1) and completing the proof. $\square$

<a name="s167"></a>

## 167. Three exceptional amplitudes on the same side

<a name="s167-01"></a>

### Theorem

Let the maximum or minimum value among the eight positive Schmidt amplitudes appear at least five times. Then no restrictions are required on the ratios between the remaining three amplitudes. The ordering calculation of the ground state remains perfectly optimal for all complex local unitary transformations. The purity and entropy are given by the formulas in [Section 133](proof.md#s133). This conclusion allows for four different positive amplitudes.

<a name="s167-02"></a>

### Grouping

Select five identical extreme amplitudes $\nu$, denote their corresponding label set as $S$, and the remaining label set as $U$. Continue using the notation from [Section 134](proof.md#s134). If $\nu$ is the maximum value, let the type of the four-element set $A$ be $I=A\cap U$, and take $t_j=\mu_j/\nu$ and $c=\nu^4$. If $\nu$ is the minimum value, let $I=U\setminus A$, take $t_j=\nu/\mu_j$, $c=\nu\prod_{j\in U}\mu_j$. Name the three elements of $U$ appropriately, so that $0<t_1\le t_2\le t_3\le 1$. In both cases

$$
x_A=c\,x_I',\qquad x_I'=\prod_{j\in I}t_j,\qquad D=c^2t_1t_2t_3.
$$

For each $I\subseteq U$ let $P_I$ be the coordinate projection of this type, with $Y_I=TP_IT^*$, $w_I=\operatorname{tr}Y_I$ and $d_{IJ}=\operatorname{tr}(Y_IY_J)$. Each $Y_I\preceq I_{\rm op}$ because the four-element sets of that type all agree on whether a specified element of $U$ is present. The computational-basis plane count $M_I$ is one when $I=\varnothing,U$ and two otherwise. In fact, three points determine a unique plane, while there are three planes determined by two points. Therefore, there are two planes containing exactly two specified points, and the remaining ones use complementation. According to [Section 134](proof.md#s134), only verification is required.

$$
4\sum_{I,J}d_{IJ}x_I'x_J'+3\sum_Iw_I(x_I')^2
 \le7\sum_I M_I(x_I')^2+56x'_\varnothing x'_U. \tag{3}
$$

<a name="s167-03"></a>

### The complete 80-line constraints

There are a total of 44 variables, namely 8 $w_I$ and 36 upper triangular $d_{IJ}$, all of which are non-negative. For each $I$ and each $j\in U$, there is

$$
\sum_{J\ni j}d_{IJ}\le w_I,\qquad
 \sum_{J\not\ni j}d_{IJ}\le w_I.
$$

These 48 lines come from the point-containing and point-avoiding projection bounds. Another $p=|I|$, there are 16 lines as follows:

$$
\begin{aligned}
 (4-p)w_I+\sum_{j\in U\setminus I}w_{I\cup\{j\}}&\le\binom5{3-p},\\
 (1+p)w_I+\sum_{j\in I}w_{I\setminus\{j\}}&\le\binom5{5-p}.
 \end{aligned}
$$

In cases where the maximum value occurs five times, the first row applies the upper bound to all triples that exactly intersect $U$ at $I$, and the second row applies the five-plane bound to five-element sets under the same conditions. In cases where the minimum value occurs five times, swap the two rows according to $I\mapsto U\setminus I$. The complement symmetry of the binomial yields the same formula.

Each $I$, $V=\varnothing$, or $U$ should also be subject to a cross-type inequality.

$$
\sum_{j\in U}d_{I,V\triangle\{j\}}
       \le w_I+4(1-d_{VV}). \tag{4}
$$

Here, $\triangle$ denotes the symmetric difference. Fix $V$, and set $\lambda=\|Y_V\|_{\mathrm{op}}$. The types at both ends each satisfy $w_V\le1$, hence $d_{VV}\le\lambda\le1$. The operators corresponding to the three adjacent types are added together. According to the same decomposition used in proving (2) in the previous section, this sum is written as $B+E$, where $0\preceq B\preceq I_{\rm op}$, $E\succeq0$, and $\operatorname{tr}E\le4(1-\lambda)$ appear. Indeed, if the endpoint is $\Lambda^4 S$, then in $S$ the missing direction of the maximum outer product of features is taken $y$. The part that does not contain $y$ in adjacent types is included in $E$. If the endpoint is $(\Lambda^3 U)\wedge S$, then the direction of the maximum outer product of features in $S$ is taken $y$, and the part containing $y$ is included in $E$. It only rotates within $S$, so each type remains unchanged. $\operatorname{tr}[Y_I(B+E)]\le w_I+\operatorname{tr}E$ can be obtained from $Y_I\preceq I_{\rm op}$. The remaining 16 lines are proven. There is no need to average the three exceptional amplitudes here.

<a name="s167-04"></a>

### Parameter domain and precise verification

Homogenize $x'_I$ into $\prod_{j\in I}t_j\cdot h^{3-|I|}$, and verify (3) on $0\le t_1\le t_2\le t_3\le h$. The homogeneous coordinates are written as $(t_1,t_2,t_3,h)$. Take

$$
O=(0,0,0,1),\quad A_1=(0,0,1,1),\quad A_2=(0,1,1,1),\quad
 A_3=(1,1,1,1),\quad B_i=A_i+O.
$$

Divided into the following four cones formed by non-negative combinations.

$$
(O,B_1,B_2,B_3),\quad(B_1,A_1,A_2,A_3),\quad
 (B_1,B_2,A_2,A_3),\quad(B_1,B_2,B_3,A_3).
$$

Indeed, the combination coefficient $a_0=h-t_3,\ a_1=t_3-t_2,\ a_2=t_2-t_1,\ a_3=t_1$ of the original four columns corresponds to $O,A_1,A_2,A_3$. The mass of $a_0$ is paired with $a_1,a_2,a_3$ in turn, and each pair is replaced by a $B_i$. If $a_0$ is exhausted on the $i$ th time, the remaining generator is $B_1,\ldots,B_i,A_i,\ldots,A_3$. If there is still a remainder, only the first cone is needed.

Each cone substitutes four non-negative coefficients, and equation (3) becomes a sixth-degree homogeneous polynomial comparison involving $\binom93=84$ monomials. The 80 rows are written as $Az\le b$, and $z$ represents the aforementioned 44 variables. If a particular monomial has the target $c_0^T z\le t_0$, only positive integers $D_0$ and non-negative integer vectors $y$ need to be found, and each coordinate must be verified individually.

$$
A^T y\ge D_0 c_0,\qquad b^T y=D_0t_0.
$$

The appendix assigns the three elements the numbers 1, 2, and 4 in one-bit form, and 0 and 7 represent the two endpoints. The integer simplex table is expressed with a common denominator, and divisibility is checked during each division. All obtained multipliers are independently substituted back into the above formula, and the proof depends solely on these substitutions. During expansion, each input coordinate is at most 2, and each monomial coefficient is at most $8^6$. Subsequent linear combinations are also strictly below $2^{53}$. The simplex table and substitution checks use integers of arbitrary precision. Four cones contain 336 coefficient certificates. The maximum common denominator is 4320. There are $336\cdot45=15\,120$ coefficients and right-hand comparisons, all of which pass. Summing the non-negative coefficients proves (3). Then setting $h=1$, the theorem is established. $\square$

<a name="s131"></a>

## 131. A rank-seven comparison with 210 rational certificates

> The all-register rank-seven statement has prior work by Heming Xiao. The certificate below serves as an alternative check.

<a name="s131-00"></a>

Prior work already covers rank seven. Left to Solve solicited solutions, while Open Quantum Problems records Heming Xiao's proof for arbitrary register sizes and Daegeon Kang's rank-eight result for two three-qubit registers. The project points to Xiao's preprint. A separate rank-seven manuscript is also available. Xiao describes an interval-covering formalization and credits assistance from Codex. A project description or a link to a formalization does not constitute a local replay of it. We give a separate finite inequality certificate for the indicated reduction. No priority claim is made for the rank-seven theorem. Original title [R205](references.md#r205) · Xiao's version fixed archive [R206](references.md#r206) · manuscript [R207](references.md#r207) · Contribution records and verification scope [R208](references.md#r208)

Let $S=\{0,\ldots,6\}$. Each four-element subset $A$ is assigned a non-negative value $x_A$. Write $x(\mathcal F)=\sum_{A\in\mathcal F}x_A$. Sierant’s six-dimensional restriction yields the following 105 conditions. Each three-element set $T$ has $x(A\supseteq T)\le1$. Each five-element set $V$ has $x(A\subseteq V)\le1$. Each six-element set $W$ has $x(A\subseteq W)\le3$, and each $i\in W$ has $x(i\in A\subseteq W)\le2$. These are respectively 35, 21, 7, and 42 constraints. In addition, there are 21 binary conditions

$$
x(A\supseteq\{i,j\})\le2\qquad(i\ne j).
$$

They contain $x(A\ni i)\le4$, since after fixing $i$ the six binary conditions are added together. On the left side, each four-element set containing $i$ is counted three times. Consequently, the total is at most 7.

<a name="s131-01"></a>

### Finite Spectrum Inequality

For any $t_0\ge\cdots\ge t_6\ge0$,

$$
\sum_{|A|=4}x_A\prod_{i\in A}t_i\ \le\
\sum_{\substack{|A|=4\\\bigoplus_{i\in A} i=0}}\ \prod_{i\in A}t_i.
$$

Here, $\oplus$ represents the bitwise XOR of three binary numbers. The affine plane on the right indicates that the vectors satisfy all constraints, thus reaching the upper bound. $t_i=\sum_{j\ge i}\delta_j$, $\delta_j=t_j-t_{j+1}\ge0$, and $t_7=0$ are also involved. There are a total of $\binom{10}4=210$ non-decreasing quadruples of quadratic monomials. Q4 provides non-negative rational numbers $y$ for each indicator, and directly verifies $A_{\rm LP}^{t}y\ge w$ and $b^t y=w^t x_{\rm plane}$. Here, $w$ represents the integer coefficients of this monomial over 35 quadruples. The sum confirms this result. For 205 indicators, only the old 105 rows are needed. The remaining five correspond to $(0,1,6,6),(0,2,5,6),(0,2,6,6),(1,1,6,6),(1,2,6,6)$. For each of them, Q4 also provides original rational feasible points that satisfy the old rows but exceed the respective coefficient targets. These five obstacles specifically refer to coefficient-by-coefficient proofs. The obstacles associated with a single monomial alone cannot imply the existence of physical states that violate the complete spectrum inequality.

In the geometric application, $x_A=q^{-1}\|\Pi_{\rm F}e_A\|^2$, where $e_A$ is the unit wedge on the indicated four of the seven orthogonal directions, $\Pi_{\rm F}$ is the antisymmetric stabilizer projection of Sierant, and $q=4/d$. In any ambient dimension $d=2^n$, the six-dimensional restriction has been established by the matching polyhedron argument. At $d=8$, the above additional 21 rows are always true. Choose any eighth orthogonal direction $h$ complement basis, and by Sierant’s contraction mapping identity $DD^*=qI_{\wedge^3}$, the sum of the four-element weights with three indices fixed in the entire eight-element frame equals 1 (weights have been divided by $q$). Fix two of the indices, and sum the six possible values for the third index. Each four-element set containing this pair is counted twice, hence the total binary sum over the whole space is 3. The terms containing $h$ are removed exactly once, subtracting the triple sum by 1, leaving a binary sum of 2. This yields an independent proof for the rank-seven corresponding spectrum proposition in an eight-dimensional environment. In general environments, if any seven frame can be directly proven to have at most 2 for the same binary sum, the above coefficient proof can be used directly. This reduction in this paper is applicable only to the eight-dimensional environment. The full-size original argument is provided in the document cited in this section. Sierant's original paper and Appendix C [R209](references.md#r209) · Kang's three-qubit register manuscript [R210](references.md#r210)

<a name="s135"></a>

## 135. Paying for overlap in dimension seven

<a name="s135-00"></a>

Let $c=t_7$, $s_i=t_i-c$, $s_7=0$. Take $S=\{0,\ldots,6\}$, $p_{ij}=\sum_{\{i,j\}\subset A\subset S}m_A$. By the triple edge summation,

$$
p_{ij}=2+\frac12\left(g_{\{i,j,7\}}-\sum_{k\in S\setminus\{i,j\}} g_{\{i,j,k\}}\right).
$$

Indeed, summing over the six choices of the third label in the eight-frame and dividing by two gives the pair sum $3-\tfrac12\sum_{k\ne i,j}g_{ijk}$ of the full frame. Subtracting the triple sum $1-g_{ij7}$ involving label 7 gives the formula. The subscript $ijk$ denotes an unordered set. For the standard frame all $g$ vanish. For the full eight-frame the singleton sum is $7-\sum_{U\ni i} g_U/3$ and the total is $14-\delta$.

Expand $b-C(t)$ according to $t_i=s_i+c$. The cubic, quadratic, linear, and constant terms are non-positive due to the above formulas, and the quadratic term is

$$
-\frac{c^2}{2}\sum_{0\le i<j\le6}s_is_j\sum_{k\ne i,j}g_{ijk}.
$$

The remaining four parts represent the overlap differences on seven frames with $s$ as the spectrum, and the allowed old constraints are provided in line 105 of [Section 131](proof.md#s131). Here, only the original dual certificates of 205 coefficients are used, without assuming that the seven frames satisfy the additional 21-line binary boundaries.

Write $e_i=s_i-s_{i+1}$, $0\le i\le6$. [Section 131](proof.md#s131), Q4: 205 of all non-decreasing quadruples give a non-positive difference. The coefficients of the remaining five monomials in the current seven frames are respectively

- $(0,1,6,6)$ and $(1,1,6,6)$ are both $p_{01}$.

- $(0,2,6,6)$ is equal to $p_{01}+p_{02}$.

- $(1,2,6,6)$ is equal to $2p_{01}+p_{02}+p_{12}$.

- $(0,2,5,6)$ is equal to $p_{01}+p_{02}+p_{01}^{(6)}+p_{02}^{(6)}$, and the superscript indicates that only the first six labels are considered.

The sum of the last two six-frame binary sums is at most 3. When each item is counted as a quaternary set, the maximum number of duplicates is the count of indicators containing 0 plus the count of indicators containing $\{0,1,2\}$. The sum of the former is at most 2, and the sum of the latter is at most 1. The standard frame exactly reaches 3. Five formulas can be expanded from $s_i=\sum_{k\ge i}e_k$, or can be checked column by column in Appendix R3. Each standard seven-frame $p_{ij}$ equals 2.

Let $u_i=t_i-t_3$, $i=0,1,2$. Collect the coefficients of each pair $ij$ in the four groups with $e_6^2$. After removing $e_6^2$, they become respectively

$$
e_0e_1+e_1^2+e_0e_2+2e_1e_2,\quad e_0e_2+e_1e_2,\quad e_1e_2,
$$

As shown in $u_i=\sum_{k=i}^2 e_k$, they are at most $u_0u_1,u_0u_2,u_1u_2$ respectively. The additional contribution with $e_5e_6$ occurs only in the first two pairs, and the multiplier $e_0e_2$ is also at most the corresponding $u_i u_j$. Using $p_{ij}-2\le g_{ij7}/2$, plus the above negative quadratic term, and $s_i\ge u_i$, we obtain

$$
b-C(t)\le\frac12\sum_{0\le i<j\le2}g_{ij7}u_i u_j
\bigl[(t_6-c)(t_5-c)-c^2\bigr].
$$

Therefore, as long as $c(t_5+t_6)\ge t_5t_6$, then $b\le C(t)$ follows. For any spectrum, this also holds.

$$
b-C(t)\le 2\delta(t_0-t_3)(t_1-t_3)\,[t_5t_6-c(t_5+t_6)]_+ .\tag{R1}
$$

When at least six of the eight positive amplitudes are equal, the positive $e_i$ can only fall into one of the groups $\{0,1\}$, $\{0,6\}$, or $\{5,6\}$. All five missing monomials are zero, so there is also $b\le C(t)$. Here, $e_6=t_6-t_7$ represents the minimal eigenvalue, which has been deducted.

<a name="s138"></a>

## 138. A determinant correction with inexact triple marginals

<a name="s138-00"></a>

Continue within the first range of Theorem A. Let $z_A=\ln(x_A/\sqrt D)$, there are $z_{A^c}=-z_A$, $|z_A|\le L$. Choose $\lambda$ between $\ln\mu_4$ and $\ln\mu_3$, and let $h_i=(\ln\mu_i-\lambda)/2$, $\sigma_i(A)=2\mathbf1_{i\in A}-1$. Then

$$
z_A=\sum_i h_i\sigma_i(A),\qquad\sum_i|h_i|=L,\qquad
\left|\sum_B\xi_{AB}z_B\right|\le Lr_A.
$$

The final formula comes from the two row constraints in [Section 134](proof.md#s134). This section proves

$$
a-b\ \le\ D\left(14-\tfrac15\delta-\tfrac1{20}R\right).\tag{R4}
$$

This provides a quantitative estimate independent of the ambient dimension.

Expand $(a-b)/D=\sum_{A,B}\xi_{AB}e^{z_A+z_B}-\sum_A m_Ae^{2z_A}$, and decompose it into $F_{\rm ev}+F_{\rm od}$ according to $\cosh$ and $\sinh$. Let $f(x)=\sinh(x)/x$ and $f(0)=1$ be defined. Using Kang’s scalar lemma,

$$
(\cosh x-\cosh y)^2+xy(f(x)-f(y))^2\ge0.
$$

The claim is immediate if $xy\ge0$. Otherwise, take $a_0=\max(|x|,|y|),b_0=\min(|x|,|y|)$. $f$ increases along the positive axis, and

$$
\cosh a_0-\cosh b_0-a_0(f(a_0)-f(b_0))
=e^{-a_0}-e^{-b_0}+(a_0-b_0)f(b_0)\ge0.
$$

This proves the required estimation. Kang’s centered compression lemma [R220](references.md#r220)

Rewrite the lemma as $\cosh(x+y)\le(\cosh^2x+\cosh^2y+xy[f(x)^2+f(y)^2])/2$, and sum over the symmetric weights $\xi_{AB}$. Use $\sum_B \xi_{AB}=2m_A-r_A$ and the above row estimates.

$$
F_{\rm ev}\le\operatorname{tr} M-\sum_A r_A\,[\cosh^2 z_A-L|z_A|f(z_A)^2]
\le 14-\delta-\bigl(1-\tfrac14\sinh^2 L\bigr)R.
$$

The last step uses $x^2-L|x|\ge-L^2/4$ and $f(z_A)\le f(L)$.

The linear term of the odd part is $\sum_{A,B}\xi_{AB}z_B-\sum_A r_Az_A$, and its absolute value is at most $2LR$. The cubic term can be expanded directly as

$$
-\tfrac23\sum_A m_A z_A^3-\tfrac13\sum_A r_A z_A^3
+\sum_{A,B}\xi_{AB}z_A^2 z_B.
$$

The sum of the absolute values of the last two items is at most $\tfrac43 L^3R$. The first item must utilize the symbols of the three-term edge. For a single indicator, it can be obtained from a single point and the formula as $|\sum_A m_A\sigma_i(A)|\le(5/3)\delta$. For a $U$ composed of three distinct indicators, multiply the three symbols together, and use the full eight-frame edge formula in [Section 135](proof.md#s135).

$$
\sum_A m_A\prod_{i\in U}\sigma_i(A)
=\sum_{|T'|=3}g_{T'}\left[-8\mathbf1_{j=3}+2\binom j2-\tfrac23j+\tfrac14\right],\qquad j=|T'\cap U|.
$$

The absolute value inside parentheses is at most $15/4$, and thus the absolute value of the total is at most $15\delta$. If there are repetitions among the three indicators, the product has only a single sign. When $L>0$, after three independent draws according to $|h_i|/L$, the probability that the first two draws are the same indicator is at least $1/8$. Expand $z_A^3$ and take the absolute value of the coefficients, resulting in

$$
\left|\sum_A m_A z_A^3\right|\le L^3\delta\left(\tfrac18\cdot\tfrac53+\tfrac78\cdot15\right)=\tfrac{40}3 L^3\delta.
$$

If $L=0$, the left side vanishes.

Finally, let $H_5(x)=\sinh x-x-x^3/6$. It is an odd function and non-decreasing on the non-negative axis. For the remaining two terms, the original and complement indices are averaged. According to the consequences of (R3), the total absolute value is at most $(60+48)H_5(2L)\delta/2$. Therefore

$$
\frac{a-b}{D}\le14-\Big[1-\tfrac14\sinh^2 L-2L-\tfrac43L^3\Big]R
-\Big[1-\tfrac{80}{9}L^3-54H_5(2L)\Big]\delta.
$$

On $0\le L\le203/500$ the two bracketed terms exceed $1/20$ and $1/5$, respectively. This proves (R4). For the upper bound in Appendix R2 truncate $\sinh$ at order 23. For $0\le x<1$ twice the first omitted term of the exponential series bounds the entire tail.

By combining (R2), (R4) and the purity identity in [Section 134](proof.md#s134), the explicit deficit of the pairing strategy is obtained.

$$
F_2(\psi_{\rm CB})-G_{\boldsymbol\mu}(V)
\ \ge\ D\left(\tfrac{12}5\delta+\tfrac{24}5 R\right)+\mathcal D(N).
$$

Here, $G_{\boldsymbol\mu}(V)$ denotes Sierant’s pairing purity, distinct from the third-order operator $G$. At equality, $D>0$ and all three losses are nonnegative, so $\delta=R=0$. Since $G\succeq0$ and $\operatorname{tr}G=4\delta$, all triple marginals are saturated. The previously proved bound $0\preceq M\preceq2I$ gives $2M-M^2\succeq0$ by spectral calculus. Its trace is $R=0$, hence $M^2=2M$. For the general two-sided strategy, pairing reduction yields the first term of Theorem A.

<a name="s136"></a>

## 136. Explicit constants in the full-dimensional regime

<a name="s136-00"></a>

Let $L=\tfrac12\ln(\mu_0\mu_1\mu_2\mu_3/(\mu_4\mu_5\mu_6\mu_7))$. Theorem A, the first sentence, guarantees $0\le L\le\ln(3/2)<203/500$. Transform equation (R1) into the scale of the product $D$, and prove below

$$
b\le C(t)+\tfrac1{10}\delta D.\tag{R2}
$$

Let $B=\ln(t_0t_1/t_3^2)$ and $v=\ln(t_5/t_7)$ be non-negative, and $B+v\le4L$ because of $t_2 t_3^3\ge t_4 t_5^2t_6$. First, use the difference formulas of $t_2\ge t_3$ and $\cosh$.

$$
\frac{(t_0-t_3)(t_1-t_3)}{\sqrt{t_0t_1t_2t_3}}
 \le4\sinh\left(\tfrac12\ln(t_0/t_3)\right)\sinh\left(\tfrac12\ln(t_1/t_3)\right)
 \le4\sinh^2(B/4).
$$

For the other half, if the positive part is non-zero, then $v>\ln 2$. Using $t_4\ge t_5\ge t_6$,

$$
\frac{[t_5t_6-c(t_5+t_6)]_+}{\sqrt{t_4t_5t_6c}}
 \le e^{v/2}(1-2e^{-v})=2\sqrt2\sinh((v-\ln2)/2).
$$

Let $w=v-\ln 2>0$. At this point, $B+w<4(203/500)-69/100=0.934$. There is $\sinh x\le(26/25)x$ on $0\le x\le0.4671$. Then use $B^2w\le4(B+w)^3/27$. The coefficient of $\delta D$ on the right side of equation (R1) is removed, resulting in at most

$$
2\cdot\frac{\sqrt2}{4}\left(\frac{26}{25}\right)^3\frac4{27}\,(0.934)^3<\frac1{10}.
$$

This proves (R2). All decimals are taken as exact rational values. Appendix R2 provides the remainder of the positive series of hyperbolic functions and integer comparisons.

<a name="s137"></a>

## 137. A Hodge symmetry error in arbitrary ambient dimension

<a name="s137-00"></a>

The conjugate-linear Hodge star $J$ on $\Lambda^4 E$ sends a basis wedge to its complementary wedge with the orientation sign. Let $M^\#=J M J^{-1}$. When the entire local space has only eight dimensions, Kang’s proof uses $M^\#=M$. For eight columns in a larger register, we control the failure of this identity by the triple marginal deficit defined in [Section 134](proof.md#s134) as follows.

$$
\|M-M^\#\|_{\rm HS}\le4\sqrt2\,\delta.\tag{R3}
$$

Note that $\mathcal U_k=\mathcal L_{k+1}^*$ is the raising map for the Hilbert–Schmidt inner product. By the anticommutation relations in exterior algebra,

$$
\mathcal L_{k+1}\mathcal U_k-\mathcal U_{k-1}\mathcal L_k=(8-2k){\rm Id}.
$$

In the first term, the $a_i a_j^\dagger=\mathbf1_{i=j}-a_j^\dagger a_i$ and the adjoint on its right give a constant term of $8X$. The two linear terms are $-kX$, and the quadratic term is $\mathcal U_{k-1}\mathcal L_k X$. Thus $\mathcal L_4\mathcal U_3=\mathcal L_4\mathcal L_4^*\succeq 2\,{\rm Id}$, so every nonzero singular value of $\mathcal L_4$ is at least $\sqrt2$.

We next show that any self-adjoint operator $Z\in\ker\mathcal L_4$ must satisfy $Z^\#=Z$. Fix disjoint sets $P,Q$ with $4-r$ elements each. The remaining $2r$ indices form $\Omega$. For the $r$ element set $R'\subset\Omega$, write

$$
f(R')=\langle e_P\wedge e_{R'},Z(e_Q\wedge e_{R'})\rangle.
$$

The sum of $f$ over all one-point extensions of a set of size $r-1$ vanishes by the corresponding contraction identity. The reordering signs on the two sides cancel. Summing repeatedly, with the same multiplicity for each extension, shows that the sum over all sets of size $r$ containing a fixed set of size less than $r$ also vanishes. For a fixed $R'$, inclusion-exclusion leaves just the unique disjoint set of size $r$, giving $f(\Omega\setminus R')=(-1)^r f(R')$. The case $r=0$ is immediate. The product of the two Hodge signs equals the $(-1)^{(4-r)^2}=(-1)^r$ carried by $P,Q$, with the two permutation signs across $R'$ canceling each other out. The symmetry eliminates the conjugate of the complement matrix element and exchanges the elements on both sides, which precisely yields $Z^\#=Z$.

Finally, let $Z=M-I/5$, with $\mathcal L_4 Z=-G$. $Z$ is orthogonally decomposed into a contraction kernel and its orthogonal complement. Both components are self-adjoint, since the contraction and taking the adjoint are compatible. The former is fixed by $\#$, and the norm of the latter is at most $\|G\|_{\rm HS}/\sqrt2$. Using $G\succeq0$ and $\|G\|_{\rm HS}\le\operatorname{tr}G=4\delta$, we obtain (R3). Appendix R1 provides a verification of the symbols and the finite identities for the contraction blocks.

Let $A^c$ be the complement among eight labels. By $\|M\|_{\rm HS}^2\le2\operatorname{tr}M\le28$ and Cauchy–Schwarz,

$$
\sum_{A,B}|\xi_{AB}-\xi_{A^cB^c}|\le2\sqrt{28}\cdot4\sqrt2\,\delta<60\delta\quad(\delta>0),\qquad
\sum_A|m_A-m_{A^c}|\le\sqrt{70}\cdot4\sqrt2\,\delta\le48\delta.
$$

If $\delta=0$, the sum of the two terms is zero. These two estimates control the higher-order remainder of the odd function in [Section 138](proof.md#s138).

<a name="s139"></a>

## 139. Two exceptional amplitudes

<a name="s139-00"></a>

Choose two labels so that the six remaining amplitudes coincide. Partition the four-sets by their two membership bits $\alpha\in\{00,01,10,11\}$. Within a class $x_A=x_\alpha$, and $x_{00}x_{11}=x_{01}x_{10}=D$. Let $E_\alpha$ project onto that class and set $Y_\alpha=T E_\alpha T^*$. The endpoints of each edge of the square fix one membership bit. The two projection inequalities therefore bound the sum of their operators by $I$.

Choose an orthonormal eigenbasis of $Y=\sum_\alpha x_\alpha Y_\alpha$. For each basis vector $u$ put $v_\alpha=\langle u,Y_\alpha u\rangle$. These numbers are nonnegative and adjacent entries sum to at most one. Draw a single uniform $z\in[0,1]$. Select a vertex $\alpha$ in $\{00,11\}$ if $z<v_\alpha$ and one in $\{01,10\}$ if $z>1-v_\alpha$, testing every vertex. The resulting set has no adjacent vertices, and its indicator has mean $v$.

The convex function $f(v)=(\sum_\alpha x_\alpha v_\alpha)^2-\sum_\alpha x_\alpha^2 v_\alpha$ vanishes on the empty set and on singletons. On either opposite pair it equals $2D$. Jensen gives $f(v)\le D\sum_\alpha v_\alpha$. Since $\sum_\alpha x_\alpha v_\alpha$ is the eigenvalue of $Y$ at $u$, summing over this basis gives

$$
a-b=\operatorname{tr}(Y^2)-\sum_\alpha x_\alpha^2\operatorname{tr}Y_\alpha
\le D\,\operatorname{tr}M=(14-\delta)D.
$$

Only $Y$ was diagonalized. The trace terms use diagonal entries of the $Y_\alpha$ in that basis, so these operators need not commute. Using $b\le C(t)$ proven in [Section 135](proof.md#s135), a pairing deficit of at least $96\delta D+\mathcal D(N)$ is obtained. The second item of Theorem A follows immediately.

<a name="s140"></a>

## 140. Signed affine decompositions for real frames

<a name="s140-00"></a>

Use the real Hodge star $J_0$ on the fourth exterior power of the ordered eight-dimensional space. For any affine three-space $H$ of [Section 134](proof.md#s134), $J_H$ is also defined in its increasing order. $H$, when arranged in binary numbers, yields an eight-point order given by an affine isomorphism from the order of $0,\ldots,7$. Choose a reduced row-echelon basis of the direction space, ordering pivot bits from high to low, and take the coset representative whose pivot bits all vanish. The first differing pivot bit determines the order. Planes thus still correspond to four-element sets with zero bitwise XOR in this ordering, and the complement signs are positive.

The seven sums of complementary plane wedges lie in the $+1$ eigenspace of $J_H$. Since $B_H$ is twice the projection onto their span, $B_H\preceq I_H+J_H$. Let $V_H$ be the real frame $V$ corresponding to the eight-row matrix in $H$. The exterior product pairing gives $(\Lambda^4 V_H)^t J_H(\Lambda^4 V_H)=\det(V_H)J_0$, and the same holds for singular matrices. For the decomposition and summation in [Section 134](proof.md#s134),

$$
0\preceq M\preceq I+\tau J_0,\qquad \tau=\sum_H\det(V_H).
$$

Since $J_0$ has both eigenvalues $+1$ and $-1$, positivity of $I+\tau J_0$ forces $|\tau|\le1$. This also independently yields a real exterior algebra inequality. It holds for all real $2^n\times8$ isometric matrices, and the standard eight-coordinate embedding yields equality.

Let $X={\rm diag}(x_A)$, then $XJ_0X=DJ_0$. Use $XMX\succeq0$ to test $M-I\preceq\tau J_0$, and obtain

$$
a-b=\operatorname{tr}[(M-I)XMX]\le\tau D\operatorname{tr}(J_0M)\le D\operatorname{tr}M.
$$

By combining the spectral conditions in [Section 135](proof.md#s135), Theorem B is obtained. The volume pairing uses transposition. When both sides are real frames, it can be used as a semidefinite congruence. The corresponding steps on the complex frame require conjugate transposition and cannot be directly applied. Vanishing of the exterior square alone does not give the rank-seven bound for complex four-forms. In dimension eight choose two orthonormal real vectors $\eta_1,\eta_2$ in the range of $B$. Both are self-dual. Thus $\eta=\eta_1+i\eta_2$ has $\eta\wedge\eta=0$ by bilinearity, yet $B\eta=2\eta$, so $\langle\eta,(B-I)\eta\rangle=\|\eta\|^2>0$.
