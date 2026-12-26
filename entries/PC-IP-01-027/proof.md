# Supporting arguments

Section numbers serve as locators within the volume. The following result and its proof appear in the [article](article.md) and [typeset paper](article.pdf).

The companion proof reconstructs the rank-eight value theorem of Saturnboots on arbitrary registers. We retain a positive defect, bound support leakage and classify all equality states up to local Clifford operations.

PC-IP-01-027 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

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

<a name="s141"></a>

## 141. Determinant sums and equality for complex frames

<a name="s141-00"></a>

[Section 140](proof.md#s140) defines a signed determinant sum. For complex frames we can bound its modulus using the triple marginals. For any complex isometry $V$ with eight columns, put $\tau=\sum_H\det V_H$. Then

$$
|\tau|^2\le \min_{\substack{S\subset\{0,\ldots,7\}\\|S|=5}}\sum_{\substack{A\subset S\\|A|=4}}m_A
\ \le\ 1-\frac{\delta}{14}\ \le\ 1.
$$

For the eight-form $\Theta=\sum_H e_H$ of Sierant, Appendix C, the flattening of $5$ against $3$, denoted by $K_\Theta$, satisfies $q K_\Theta=D_0 C_0^*$, where $C_0(v\otimes\psi)=v\wedge\psi$, $D_0(v\otimes\psi)=\iota_v\psi$ and $\psi\in\operatorname{ran}\Pi_{\rm F}$. Use bilinear contraction for $\iota$, with $D_0^*D_0=qI$. These are equation (181) and Proposition 6 of that work. For any five-form $\alpha$ and its complementary three-form $\beta$ of the frame, the volume expansion gives

$$
|\tau|^2=|\beta^t K_\Theta\alpha|^2
 \le\|K_\Theta\alpha\|^2=q^{-1}\|C_0^*\alpha\|^2=\sum_{A\subset S,\ |A|=4}m_A.
$$

There is no need to treat the bilinear pair as a Hermitian inner product. The absolute value inequality uses $\|\bar\beta\|=1$. By averaging all 56 $S$ elements, each four-element set appears exactly four times, yielding the aforementioned coefficients. The standard embedding ensures equality everywhere. In the complex case, this volume bound alone cannot replace the semidefinite congruence in [Section 140](proof.md#s140). The eight-form flattening and the five-plane bound [R223](references.md#r223)

Another equivalence theorem for cross-spectrum is provided. If the same eight-frame satisfies $\delta=R=0$, then no matter how large the positive amplitude ratio is, $b\le C(t)$ and $a-b\le14D$ hold. The first one comes from equation (R1). The second one directly follows from the hyperbolic function estimate in [Section 138](proof.md#s138). All error factors are zero, so $L$ does not need to be restricted. Thus, a pair frame that reaches its maximum value in Class 1 of [Section 133](proof.md#s133) cannot exceed the corresponding computational base value when placed in any other octuple spectrum. In particular, to find a strict counterexample in the unoccupied region, only the $\delta+R>0$ frame needs to be considered. Any counterexample on either side also yields a paired counterexample according to [Section 134](proof.md#s134).

<a name="s142"></a>

## 142. Evidence and limits of the support restrictions

<a name="s142-00"></a>

Kang’s [three-qubit comparison](references.md#r220) uses a dimension restriction. [Xiao’s result](references.md#r224) concerns rank seven on arbitrary registers. The unrestricted rank-eight value theorem is due to [Saturnboots](https://github.com/Saturnboots/quantum-research-notes/tree/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight). The [companion](Rank-Eight-Proof.md) supplies a derivation and separates the additional equality and rank-nine statements from that theorem.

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