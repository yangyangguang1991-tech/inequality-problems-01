# Supporting arguments

Section numbers serve as locators within the volume. The following result and its proof appear in the [article](article.md) and [typeset paper](article.pdf).

The small-rank comparison has specific assumptions on the order. At all integral orders at least two, the largest initial interval gives an additional bound on the possible entropy gap for arbitrary local unitaries.

PC-IP-01-030 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

<a name="s169"></a>

## 169. Schmidt rank at most four at integral orders

<a name="s169-01"></a>

### Abstract

Consider the higher-order question in Open Quantum Problems E27 [R230](references.md#r230). For Schmidt rank at most four, arbitrary register sizes and all complex local unitaries, the ordered computational basis simultaneously minimizes stabilizer Rényi entropy at all integer orders $\alpha\ge2$. The main ingredients are a one-sided Pauli moment inequality and partial-sum comparisons on three exterior powers. The four amplitudes are unrestricted subject to normalization. Each register need only contain its Schmidt support. This paper also provides real-order results for flat rank three and a family of integer-order results for high-rank spectra with two distinct values. In these proofs, the one-sided rank-four comparison uses the five-dimensional subspace inequality [R223](references.md#r223) in Sierant’s Appendix C.

Let the dimensions of the left and right registers be $D_A=2^{n_A},D_B=2^{n_B}$, $\mathcal P_n=\{I,X,Y,Z\}^{\otimes n}$.

$$
F_\alpha(\psi)=\frac{1}{D_A D_B}\sum_{P,Q}
 |\langle\psi|P\otimes Q|\psi\rangle|^{2\alpha},\qquad
 M_\alpha(\psi)=-\frac{\log_2 F_\alpha(\psi)}{\alpha-1}\quad(\alpha>1),
$$

Here $P,Q$ range over Hermitian Pauli operators on the two registers. For fixed normalized amplitudes $\mu_1\ge\mu_2\ge\mu_3\ge\mu_4\ge0$ each register needs space only for the positive terms. The binary labels $00,01,10,11$ correspond to $1,2,3,4$ in order, and $\mu(x)$ represents the amplitude of the label $x$. The CB places these values in order on $|x\rangle|x\rangle$, and zeros are added at higher positions when the registers have unequal sizes.

<a name="s169-02"></a>

### Theorem 23.1

For each integer $\alpha\ge2$,

$$
\max_{\psi:\,\mathrm{Schmidt}(\psi)=\mu} F_\alpha(\psi)
 =F_\alpha(\mathrm{CB}_\mu)
 =\frac14\sum_{v,z\in\mathbb F_2^2}
 \left|\sum_{x\in\mathbb F_2^2}(-1)^{z\cdot x}\mu(x)\mu(x+v)\right|^{2\alpha}. \tag{U1}
$$

Substituting back into the definition yields the minimum entropy over the entire orbit. When the support is less than four, pure zero positions can be added on both sides to ensure at least two such positions per side. The moments of the state before augmentation and its CB remain unchanged, while the local unitary set after augmentation contains the original strategy. Therefore, two four-column complex isometric frames can be used in all cases below. The right-hand side is directly obtained by the Walsh sum of common translations.

[Sections 154](proof.md#s154)–162 allow any rank, with threshold-dependent spectra. This theorem covers all spectra with a rank of at most four simultaneously for every integer order, starting from the second order. The second-order conclusion already follows from Sierant's Theorem 2 [R242](references.md#r242). The extension here concerns $\alpha=3,4,\ldots$.

<a name="s170"></a>

## 170. Cubic principal minors for four-column Pauli compressions

<a name="s170-00"></a>

Write $D=2^n\ge4$ on one side, take the four-column isometry $V=(v_1,\ldots,v_4)$, and let $A_P=V^\dagger P V$. It is a Hermitian contraction. Use $\widehat i$ to denote the triple set after removing position $i$, denoted as

$$
a_i(P)=(A_P)_{ii},\qquad c_i(P)=\det A_P[\widehat i,\widehat i],\qquad
 \mathbb S_P g=D^{-1}\sum_{P\in\mathcal P_n} g(P).
$$

Note $\mathbb S_P 1=D$. We will use the following three real matrix relations:

$$
\mathbb S_P aa^{\mathsf T}=I_4,\qquad
 \mathbb S_P ac^{\mathsf T}=\rho I_4,\qquad
 \mathbb S_P cc^{\mathsf T}\preceq I_4,\qquad 0\le\rho\le1 . \tag{U2}
$$

The first formula is the Pauli orthogonality. To prove the latter two formulas, embed the exterior power in the antisymmetric tensor space, with the wedge of orthogonal unit vectors having a norm of 1. Let it be

$$
J=D^{-2}\sum_P P^{\otimes4},\qquad B=(D/4)\,J|_{\Lambda^4\mathbb C^D}.
$$

$J$ is an orthogonal projection. By bitwise XOR, $J_{x,y}$ equals $1/D$ if and only if the quadruple $x$ has a zero XOR value and $y$ is a global translation of $x$. Otherwise, it is zero. This is obtained by first fixing the Pauli translation and then summing the phase characters. The double transpositions at four positions only cause a global translation of the XOR-zero tetramatrix. Thus, any single double transposition at the input end does not change $J$. Combining $J$ with the simultaneous permutation of the four tensor factors is commutative, and it acts on $u\otimes\omega$ and $\omega\in\Lambda^3$ by reading only the completely antisymmetric part. Specifically, the double transpositions and the permutation fixing the first position generate all permutations. The former is an even permutation, while the latter acts according to the signs in the last three positions. Therefore

$$
J(u\otimes\omega)=\tfrac12 J(u\wedge\omega).
$$

The coefficient $1/2$ comes from the normalized quartic antisymmetrization.

For any outer product $\omega$ of an orthonormal basis, define

$$
d_\omega(P)=\langle\omega,P^{\otimes3}\omega\rangle,\qquad
 \Omega_\omega=\mathbb S_P\,d_\omega(P)P .
$$

The former is the third-order determinant of compression. From the above formula

$$
\langle u,\Omega_\omega u\rangle
 =\langle u\wedge\omega,B(u\wedge\omega)\rangle .
$$

Therefore $\Omega_\omega\succeq0$, by the identity Pauli term, we obtain $\operatorname{tr}\Omega_\omega=1$, and thus $\mathbb S_P d_\omega(P)^2=\operatorname{tr}\Omega_\omega^2\le1$.

Take $\omega_i$ as the wedge of the columns of $V$ after removing column $i$, and write it as $\Omega_i=\Omega_{\omega_i}$. When tested with $u=v_j$, $j\ne i$ yields duplicate vectors, and $j=i$ always gives the same number $\rho=\langle\wedge V,B\,\wedge V\rangle$, here $\wedge V=v_1\wedge\cdots\wedge v_4$. This proves the formula and range of (U2).

Take any unit vector $u$, and let $E=\operatorname{ran}V,\ Y=E+\mathbb C u$. The mapping $\omega\mapsto u\wedge\omega$ from $\Lambda^3 E$ to $\Lambda^4Y$ is a contraction, hence

$$
\sum_i\langle u,\Omega_i u\rangle
 \le\operatorname{tr}(\Pi_{\Lambda^4Y} B)\le1.
$$

If $\dim Y=4$, the last term is $\rho$. If $\dim Y=5$, the final step is Sierant's theorem 4, equation (186) [R223](references.md#r223). Its antisymmetric projection is the restriction of $J$ to the fourth exterior power, and the constant $q=4/D$ is already included in the normalization of $B$. Thus $\sum_i\Omega_i\preceq I$. The elements $\operatorname{tr}(\Omega_i\Omega_j)$ of the matrix $\mathbb S_P cc^{\mathsf T}$ are non-negative, symmetric, and the sum of each row is at most 1. Hence, the operator norm is at most 1. (U2) is proved.

<a name="s171"></a>

## 171. A capped-square inequality on one register

<a name="s171-00"></a>

Let $X=V\operatorname{diag}(x_i)V^\dagger$ be an arbitrary operator of rank at most four that is Hermitian and allows negative eigenvalues. Let $\mathbb E_+$ and $\mathbb E_-$ represent the uniform averaging of two types of four-dimensional sign vectors whose product is $+1,-1$: eight vectors per type, with four vectors after removing the overall negation. For all $p\ge3$,

$$
\mathbb S_P|\operatorname{tr}(XP)|^p
 \le\frac{1+\rho}{2}\mathbb E_+|s\cdot x|^p+
       \frac{1-\rho}{2}\mathbb E_-|s\cdot x|^p . \tag{U3}
$$

To obtain this formula, it is first proved that for each threshold $t\ge0$, replacing $|z|^p$ on both sides with $(|z|-t)_+^2$ still holds.

In $\{\pm1\}^4$, remove the overall negative sign, and fix the eight elements to form the set $\mathcal S$. Let $\sigma_s=\prod_i s_i$, define

$$
w_s(P)=\frac{s\cdot a(P)+\sigma_s s\cdot c(P)}8 .
$$

There is $\sum_s|w_s(P)|\le1$. In fact

$$
\pi_P(s)=2^{-4}\det(I+\operatorname{diag}(s)A_P)
$$

The probability distribution holds for all sixteen symbols. Expanding the principal submatrices shows that the sum equals 1 and each value is a real number. Substituting $A_P$ with $rA_P$ and $0\le r<1$, the determinant is non-zero due to contraction properties, thus it is non-negative starting from positive values and remains non-negative at $r=1$. Expanding the odd-order principal submatrices yields $\pi_P(s)-\pi_P(-s)=w_s(P)$. Meanwhile

$\sum_{s\in\mathcal S}(s\cdot x)w_s(P)=\operatorname{tr}(XP)$.

Through the congruence transformation taken by (U2), we can obtain

$$
\mathbb S_P w w^{\mathsf T}\preceq
 \operatorname{diag}_{s\in\mathcal S}\frac{1+\rho\sigma_s}{8}.
$$

Specifically, by raising the lower-right block of the joint quadratic matrix $a,c$ to $I_4$, the resulting element is

$(1+\sigma_s\sigma_{s'}+\rho(\sigma_s+\sigma_{s'}))s\cdot s'/64$. The coefficients are zero for different parity classes. Within the same class, the difference between representatives is exactly two signs, and the inner product is zero.

Let $v_s=s\cdot x$, $b_s=\operatorname{sgn}(v_s)(|v_s|-t)_+$. By $|v_s-b_s|\le t$ and $\sum |w_s|\le1$,

$$
(|\operatorname{tr}(XP)|-t)_+^2\le \big|\sum_s b_s w_s(P)\big|^2.
$$

Sum up and substitute the matrix inequality just mentioned to obtain the truncated version. Finally, use

$$
|z|^p=\tfrac12p(p-1)(p-2)\int_0^\infty t^{p-3}(|z|-t)_+^2\,dt
$$

Proof (U3). If one eigenvalue is zero and the two signs are equally likely, no five-dimensional subspace bound is required for rank three. This can be done directly using four representatives of $(s\cdot a+\sigma_s\det A_P)/4$ on three columns, along with $\mathbb S_P a_i\det A_P=0$ and $\mathbb S_P(\det A_P)^2\le1$.

<a name="s171-01"></a>

### The one-sided optimum at real orders

In dimension $D\ge4$ fix the signed eigenvalues above. If $\prod_i x_i\ge0$ or $D=4$, the maximum on the left is $\mathbb E_+|s\cdot x|^p$, attained by placing all four values on an affine plane. If $\prod_i x_i<0$ and $D\ge8$, the maximum is the arithmetic mean of the two sign averages, attained at the four affinely independent labels $0,1,2,4$.

To prove this, first take $y_i=|x_i|$. When $p>3$, the difference between the two averages at $y$ is

$$

\frac18\int_{\prod_i[-y_i,y_i]} f^{(4)}(u_1+u_2+u_3+u_4)\,du,\qquad f(z)=|z|^p.

$$

This is the integral expression for the fourfold central difference, $f^{(4)}$ being locally integrable and non-negative. $p=3$ uses continuous limits. When restoring the signs, if the product is negative, the two averages are exchanged. If there are zero terms, they are equal. Thus, (U3) provides the corresponding upper bound. When $D=4$, for each Pauli matrix in $\Lambda^4\mathbb C^4$, the determinant is 1, hence $\rho=1$. The diagonal operator only receives the contribution of zero translations. When the four points are coplanar, the phase characters modulo inversion yield all even classes. When they are affine independently, all eight classes are traversed, establishing reachability.

<a name="s172"></a>

## 172. Positive combinations of elementary symmetric polynomials

<a name="s172-00"></a>

For the fourth-order Hermitian matrix $Z$, let $e_j(Z^2)$ denote the $j$ nd elementary symmetric form of the squares of the four eigenvalues. Let $p=2\alpha$ be a positive even number. If $x$ is an eigenvalue of $Z$, then

$$
\mathbb E_+\left|\sum_i s_i|x_i|\right|^p
 = p!\,[z^p]\left(\prod_i\cosh(z x_i)+\prod_i\sinh(z|x_i|)\right). \tag{U4}
$$

On the left side, there is the signed operation and absolute power of the non-negative vector $(|x_i|)_i$. When $x$ is directly substituted, the sign of the second term is determined by the sign of the determinant. When $\mathbb E_-$ is used, the second term is negated again. Therefore, (U4) controls the right-hand side of (U3).

<a name="s172-01"></a>

### Key properties

(U4) can be written as a polynomial with non-negative coefficients $e_1,e_2,e_3,e_4,|\det Z|$. A proof without infinite product formulas is provided. For the integer $n\ge1$, take

$$
C_n(z)=\frac{(1+z/(2n))^{2n}+(1-z/(2n))^{2n}}2,\qquad
 S_n(z)=\frac{(1+z/(2n))^{2n}-(1-z/(2n))^{2n}}{2z}.
$$

All constant terms are 1, tending to $\cosh z$ and $\sinh z/z$ respectively with each coefficient. The ratio of the two terms is $-1$ or 1, indicating that the non-zero roots are respectively

$\pm 2ni\tan((2j-1)\pi/(4n))$, $1\le j\le n$, and $\pm 2ni\tan(j\pi/(2n))$, $1\le j<n$. Therefore, both can be decomposed into the product of $1+c z^2$ and $c>0$. For each such factor, there is

$$
\prod_i(1+c z^2 x_i^2)=1+\sum_{j=1}^4 c^j z^{2j}e_j(Z^2).
$$

The second product is given by $z^4|\det Z|$. Therefore, all finite approximations possess a necessary positivity. Taking the coefficient limit yields the required comparison. If one wishes to directly determine the limit of the polynomial representation, the two parts can be separated. For a fixed degree, there are only a finite number of monomials. By using $x_i=1$, a consistent upper bound for all non-negative coefficients can be obtained, and a convergent subsequence can then be used.

<a name="s173"></a>

## 173. Principal compressions and a Bell basis

<a name="s173-00"></a>

Let $A=A_P$ be a matrix in which the rows and columns maintain the given order. If for any $k$ and non-negative set $f(P)$, the sum of the first $k$ largest terms does not exceed the sum of the first $k$ largest terms of $g(P)$, then denote this by $f\prec_w g$. The superscript $\mathrm{CB}$ indicates that the frame takes the first four computational basis vectors. In this case, the compression is non-zero only when the translation preserves the four-label plane. All non-zero compressions are phase-containing permutation matrices, divided into four groups in the following order, with $D$ elements in each group.

$$
\mathrm{id},\quad(12)(34),\quad(13)(24),\quad(14)(23).
$$

All remaining terms are zero. For $q_{ij}(A)=\sum_{r\le i,s\le j}|A_{rs}|^2$, there is

$$
q_{ij}(A)\prec_w q_{ij}(A^{\rm CB}), \tag{U5}
$$

The following table lists four sets of reference values, $i>j$ is obtained from symmetry.

| $(i,j)$ | Identity | $(12)(34)$ | $(13)(24)$ | $(14)(23)$ |
| --- | --- | --- | --- | --- |
| $(1,1)$ | 1 | 0 | 0 | 0 |
| $(1,2)$ | 1 | 1 | 0 | 0 |
| $(1,3)$ | 1 | 1 | 1 | 0 |
| $(2,2)$ | 2 | 2 | 0 | 0 |
| $(2,3)$ | 2 | 2 | 1 | 1 |
| $(3,3)$ | 3 | 2 | 2 | 2 |
| $(i,4)$ | $i$ | $i$ | $i$ | $i$ |

Contractivity bounds each term by $i$, and Pauli orthogonality gives $\sum_P q_{ij}=ijD$. Except for $(2,3),(3,3)$, all prefix inequalities have been proved. For $(3,3)$, let the leading principal block of order three be $A_0$, and the squares of the three singular values belong to $[0,1]$. Therefore

$$
(q_{33}-2)_+\le|\det A_0|^2,\qquad
 \sum_P(q_{33}-2)_+\le D .
$$

The latter form uses [Section 170](proof.md#s170). Thus, the sum of any $k$ terms is at most $\min(3k,2k+D,9D)$, which is exactly the reference prefix sum.

<a name="s173-01"></a>

### Lemma on minors of order two

$A[I,J]$ denotes the submatrix on the two-element row and column sets. Let $\mathcal T=(12,13,23)$, $\mathcal L=(12,13,14)$ be defined. For any two-element row set $I$ and $\mathcal F=\mathcal T$ or $\mathcal L$, there is

$$
\sum_P\sum_{J\in\mathcal F}|\det A[I,J]|^2\le 2D. \tag{U6}
$$

Let $V_I$ be the unit wedge of the corresponding two columns. In the quadratic tensor space, an orthonormal Bell basis $b_y=\operatorname{vec}(W_y)/\sqrt D$ is chosen, where $W_y$ spans the Hermitian Pauli matrices, and vectors are arranged in two indices. $P\otimes P$ transforms $W_y$ into $P W_y P^{\mathsf T}$, so the eigenvalues are the common symbols of $P^{\mathsf T}=\pm P$ multiplied by commutation characters. The characters of different $y$ are orthogonal, so the left end equals

$$
D^2\sum_y|\langle b_y,V_I\rangle|^2
          \sum_{J\in\mathcal F}|\langle b_y,V_J\rangle|^2 .
$$

A symmetric $W_y$ contributes zero. In the skew case, $K=V^\dagger W_y\bar V$ is an antisymmetric contraction, and the inner product modulus square corresponding to the binary set $rs$ is $2|K_{rs}|^2/D$. For $\mathcal L$, the first-row norm is at most 1. For $\mathcal T$, the third-order antisymmetric principal block rank is at most 2, and the Frobenius norm square is at most 2. Both the inner and outer norms are at most $2/D$. Proofed further using $\|V_I\|=1$.

Finally, the squares of the two singular values of $2\times3$ for the angular block $x,y$ satisfy $(x+y-1)_+\le xy$. By Cauchy–Binet, $xy$ is precisely the sum of three terms corresponding to $I=12,\mathcal F=\mathcal T$ in (U6). Thus, any $k$ term of $(2,3)$ is at most $\min(2k,k+2D,6D)$. This completes (U5).

<a name="s174"></a>

## 174. Triangular parts of the second and third exterior powers

<a name="s174-00"></a>

The rows and columns of $\Lambda^3 A$ are sequentially assigned as $123,124,134,234$. Table (U5) and all prefix upper bounds still hold for $\Lambda^3 A$. The reference permutation acts on missing labels, and reversing the order does not change the above four types of permutations. The contractibility is also preserved. It is necessary to revalidate the sum and the two special corner blocks.

For any unit trivector $\omega,\eta$, there is

$$
\mathbb S_P|\langle\omega,P^{\otimes3}\eta\rangle|^2\le1 .
$$

The computational basis is remarked reversibly $(a,b,c)\mapsto(a+b+c,a+b,a+c)$, and addition occurs in a binary field. Here $P^{\otimes3}$ becomes $\pm P\otimes I_{D^2}$, since the translation affects only the first coordinate, and the symbol characters also refer to the first coordinate only. The remarked $|\eta\rangle\langle\omega|$ performs a trace operation on the last two coordinates, and the trace norm of the resulting matrix is at most 1—this reflects the duality between the trace norm and the operator norm. Pauli orthogonality transforms the left-hand side into the square of the Hilbert–Schmidt norm of the matrix, thus providing an upper bound. Taking the tensor product of the three columns yields a sum of angular blocks at most $ijD$.

The third-order exterior power is a signed and reversed-order cofactor matrix. By the Jacobi complementary cofactor identity, the determinant of the upper-left third-order principal block is of the form $|\det A|^4 |A_{11}|^2$. Therefore, the sum of the parts beyond 2 is at most $D$. Similarly, in the first two rows and first three columns, the sum of the squares of the three second-order cofactors is

$$
|\det A|^2\sum_{J\in\mathcal L}|\det A[12,J]|^2.
$$

In fact, the two rows correspond to the missing labels $4,3$. They are complemented to $12$. For the two columns, two elements are selected from $4,3,2$ and then complemented. The exchange of rows and columns does not affect the modulus square. Both formulas are first applied to the inverse matrix using the inverse matrix formula, and then generalized through continuity. Using $|\det A|\le1$ and (U6), the excess bound required by $(2,3)$ can be obtained.

<a name="s174-01"></a>

### Second exterior power

Take $\Lambda^2 A$ and restrict it to the main block $B_0=\Lambda^2 A_0$ of $\mathcal T$, and write $r_{ij}=q_{ij}(B_0)$. For $i\le j\le3$, the four corresponding reference values are

$$
\begin{array}{c|cccc}
 i=1&1&1&0&0\\
 i=2&2&1&1&0\\
 i=3&3&1&1&1
 \end{array} \tag{U7}
$$

A nonidentity translation preserves only one edge of a triangle. Each term is at most $i$, so (U6) bounds their sum by $2iD$. If $x\ge y\ge z$ are the squared singular values of $A_0$, those of $B_0$ are $xy,xz,yz$. The squared norm of a corner block is at most the sum of the first $i$ squared singular values. For $i=2,3$ we obtain respectively

$$
xy+xz\le1+xyz,\qquad xy+xz+yz\le1+2xyz .
$$

These two multiple affine inequalities hold directly at the vertices of a unit cube. Therefore $\sum_P(r_{ij}-1)_+\le(i-1)D$. Combining the upper bounds yields the full prefix comparison of (U7).

<a name="s175"></a>

## 175. Simultaneous comparison of four symmetric polynomials

<a name="s175-00"></a>

Set $\Lambda=\operatorname{diag}(\mu_i)$, $t_i=\mu_i^2$, $Z_P=\Lambda A_P\Lambda$. For $j=1,2,3,4$

$$
e_j(Z_P^2)=\sum_{|I|=|J|=j}t_I t_J|\det A_P[I,J]|^2,
 \qquad t_I=\prod_{i\in I}t_i . \tag{U8}
$$

This is the square formula for the Hilbert–Schmidt norm of $\Lambda^j Z_P$. We prove that each array (U8) and $|\det Z_P|$ are weakly ordered by the corresponding CB array, and the latter decreases along the same ordering.

If $b,c$ is a non-negative decreasing weight, then $\sum b_i c_j |A_{ij}|^2$ is a non-negative linear combination of $q_{ij}$, with coefficients $(b_i-b_{i+1})(c_j-c_{j+1})$, and zeros are appended at the end. The sum of any $k$ terms can be computed, and the first $k$ largest terms are taken for each corner block. Since the reference array is in the same order, their maximum sums can be achieved simultaneously. By applying the method with weights $t_i$ and $t_{123},t_{124},t_{134},t_{234}$ respectively, the conclusion $e_1,e_3$ is obtained. The mean-square estimate of the four singular values is $|\det A|\le(\operatorname{tr}A^2/4)^2\le\operatorname{tr}A^2/4$. Therefore, both $|\det A|$ and $|\det A|^2$ are at most 1 term by term, and their sum is at most $4D$. This completes the comparison between $|\det Z_P|$ and $e_4$.

<a name="s175-01"></a>

### Decomposition of second-order coefficients

For each two-element set write

$$
t_i t_j=w_{ij}+b_i+b_j,\qquad
 w_{ij}=(t_i-t_4)(t_j-t_4),\qquad b_i=t_4(t_i-t_4)+t_4^2/2.
$$

The weights $w$ are supported by $\mathcal T$ and decrease sequentially. Taking both sides as $w$ yields (U7). If the right is exercised as $b_i+b_j$, and the rights $v$ are equal to $w$ or $b_i+b_j$, then $d_i(v)=\sum_{j\ne i}v_{ij}$ is defined.

$$
\sum_{I,J}\Big(\sum_{p\in I} b_p\Big)v_J|\det A[I,J]|^2
 \le \sum_{p,i} b_p d_i(v)|A_{pi}|^2 . \tag{U9}
$$

Indeed, for $J=ij$, by contracting $Ae_i\wedge Ae_j$ along the coordinate indexed by $p$, the resulting vector is $A(A_{pi}e_j-A_{pj}e_i)$, and the norm squared is at most $|A_{pi}|^2+|A_{pj}|^2$. The left side is precisely the weighted sum of these contracted norm squares. When the reference is compressed to zero or a unitary matrix, each term holds with equality. On the other hand, when addition weights are used, the Hermitian property exchanges the two sides. If the trigonometric weights are $x\ge y\ge z$, then $d(v)=(x+y,x+z,y+z,0)$. When using addition weights, it is $2b_i+\sum b_j$. Both decrease. Therefore, the right side is controlled by (U5). Combining the four terms completes the proof of $e_2$.

Finally, if the non-negative groups $f_l\prec_w g_l$ and $g_l$ decrease in the same order, then

$$
\sum_P\prod_l f_l(P)\le\sum_P\prod_l g_l(P). \tag{U10}
$$

First, rearrange each factor in a non-increasing order. Each factor is expressed as the integral of the indicator of a superlevel set, and the intersection size does not exceed the size of the minimum set, so this step is non-decreasing. Subsequently, replace each rearranged factor with $g_l$, and the product of the remaining factors is a non-negative decreasing weight. Summation by parts preserves the upper bound at each step. Factor repetitions are allowed.

<a name="s176"></a>

## 176. Combining the two sides and recovering equality

<a name="s176-00"></a>

Write $\psi=\sum_i\mu_i u_i\otimes v_i$, with the frames on both sides being $U,V$. Fix the first side $P$, take $A_P=U^\dagger P U$, set $Z_P=\Lambda A_P^{\mathsf T}\Lambda$, then

$$
\langle\psi|P\otimes Q|\psi\rangle=\operatorname{tr}(VZ_P V^\dagger Q).
$$

First, diagonalize $Z_P$. On the second side, use (U3) and (U4) to obtain the conditional moment upper bound $H_p(Z_P)$, which is the left endpoint of (U4). The transpose does not change the spectral quantity in [Section 175](proof.md#s175). Due to the non-negative coefficient properties of (U4) and (U10),

$$
F_\alpha(\psi)\le\mathbb S_P H_p(Z_P)
 \le\mathbb S_P H_p(Z_P^{\rm CB}),\qquad p=2\alpha .
$$

If the non-zero reference compression on the first side is shifted to $v$, then the singular values of $Z_P^{\rm CB}$ are exactly four $\mu(x)\mu(x+v)$. The four characters $((-1)^{z\cdot x})_x$ and their overall opposite value precisely exhaust the eight even-symbol vectors. Therefore, the average contribution of each group of $D_A$ terms is exactly the average of the four terms in $v$ fixed in (U1). This upper bound equals the value of CB itself, as proven by Theorem 23.1. $\square$

<a name="s177"></a>

## 177. Real orders for flat rank-three spectra

<a name="s177-01"></a>

### Theorem 23.2

When all three non-zero Schmidt amplitudes are $1/\sqrt3$, for any real number $\alpha\ge3/2$ on arbitrary registers we have

$$
\max F_\alpha=\frac{h_3+3h_2}{3^p},\qquad
 p=2\alpha,\quad h_2=2^{p-1},\quad h_3=(3^p+3)/4.
$$

Take the three columns of the frame on the first side, and denote the squares of the three singular values that are compressed as $x_i$. From the second side rank-3 version (U3), the conditional moment fixed at $P$ multiplied by $3^p$ at most

$$
H(x)=\mathbb E_{\epsilon}\left|\sum_{i=1}^3\epsilon_i\sqrt{x_i}\right|^p
$$

Three of the symbols are independently uniform. The function is convex for each coordinate separately. In fact, let $f(z)=|z|^p$, fix the remaining signed terms, and $z$, for $u>0$.

$$
\frac{d}{du}\frac{f(z+\sqrt u)+f(z-\sqrt u)}2
 =\frac14\int_{-1}^1 f''(z+t\sqrt u)\,dt .
$$

Since $f''$ is convex, the integral is an even convex function with respect to $\sqrt u$, and increases with $u$. Continuity handles the zero endpoint. Each coordinate is controlled by a chord, which is equivalent to replacing each $x_i$ with independent Bernoulli variables with the same mean and taking the expectation. When the number of vertices with value 1 is $0,1,2,3$, the function values are respectively $0,1,h_2,h_3$.

$$
H(x)\le(h_2/2)\sum_i x_i+(h_3-3h_2/2)\prod_i x_i .
$$

Both coefficients are non-negative, since $h_2\ge2$, and $3^p\ge3\cdot2^p$ holds for $p\ge3$. When finding $\mathbb S_P$ on the first side, the original factor contributed by the sum term is 9, and the maximum product term is 1, which is obtained in [Section 170](proof.md#s170). In CB, the identity translation retains three labels, and each of the three non-zero translations retains two, hence the upper bound is taken to be equal. $\square$

<a name="s178"></a>

## 178. High-rank two-level spectra in equal registers

<a name="s178-01"></a>

### Theorem 23.3

Let the dimensions on both sides be $D=2^n$. $q$ is a power of two and $1\le q\le D/4$. Let $0\le b\le1$. Take the unnormalized amplitudes as $D-q$ term 1 and $q$ term $1-b$. Denote

$$
C=2-b,\quad h_0=bCq,\quad h_1=2bq,\quad N=D-h_0,\quad L=D/q .
$$

The actual amplitude divided by $\sqrt N$. For all integers $\alpha\ge2$, let $p=2\alpha$.

$$
\begin{aligned}
 \max F_\alpha
 &=\frac qD\left[1+(L-1)(h_0/N)^p\right]\\
 &\quad+\left(1-\frac qD\right)
 \left[((D-h_1)/N)^p+(L/2-1)(h_1/N)^p\right]. \tag{U11}
 \end{aligned}
$$

Including $b=1$, the rank is $D-q$ for the flat spectrum. This theorem fixes the ambient dimension.

Let $M_0=I-bQ_0$ be the above diagonal matrix, $Q_0$ be the last $q$ coordinates. For the left and right unitary $U,V$ and Pauli $W_x,W_y$, denote

$$
B_x=M_0^{1/2}U^\dagger W_xUM_0^{1/2},\qquad
 C_y=M_0^{1/2}(V^\dagger W_yV)^{\mathsf T}M_0^{1/2}.
$$

Then $D^2 N^p F_\alpha$ is the Hilbert–Schmidt inner product of $\sum_x B_x^{\otimes p}$ and $\sum_y C_y^{\otimes p}$. Using Cauchy–Schwarz, only the squares of the respective norms need to be unified. The cyclicity of the trace and the orthogonality to transposition allow both to be expressed in the same form

$$
\sum_{x,y}|T_{xy}|^p,\qquad
 T_{xy}=\operatorname{tr}(M W_x M W_y),\qquad M=I-bQ,
$$

Here, $Q$ is the orthogonal projection of rank $q$.

Set $u_x=\operatorname{tr}(QW_xQW_x)$, $h(x)=D-T_{xx}=2bq-b^2u_x$. There are $0\le u_x\le q$ and $\sum_x u_x=Dq^2$, because $\sum_x W_x QW_x=DqI$. Thus $h_0\le h(x)\le h_1$, and the average is $(q/D)h_0+(1-q/D)h_1$. In the Hilbert–Schmidt space, $X\mapsto MXM$ is a positive contraction, hence $DI-T\succeq0$, and therefore $x\ne y$ implies $|T_{xy}|^2\le h(x)h(y)$. by $M^2=I-bCQ$ and Parseval,

$$
\begin{aligned}
 \sum_{y\ne x}|T_{xy}|^2
 &= D\operatorname{tr}(M^2W_xM^2 W_x)-(D-h(x))^2\\
 &= D(2-C^2)h(x)+2DbC(C-1)q-h(x)^2 .
 \end{aligned}
$$

Using $|T_{xy}|^{p-2}\le(h(x)^{p-2}+h(y)^{p-2})/2$ and symmetry, the total is at most $\sum_x g(h(x))$, where

$$
g(h)=(D-h)^p-h^p+D(2-C^2)h^{p-1}+2DbC(C-1)q h^{p-2}.
$$

In $0\le h\le h_1\le D/2$, when $C^2\le2$, $g''\ge0$ directly holds. When $C^2>2$, it is used.

$(D-h)^{p-2}-h^{p-2}\ge D(D-2h)h^{p-4}$, this can be derived from $h^{p-4}$. Therefore

$$
g''(h)\ge(p-1)Dh^{p-4}\left[p(D-C^2h)+2(C^2-2)h\right]\ge0,
$$

Because $C^2h\le Db(2-b)^2/2\le16D/27$. Using the chord line with two endpoints as an upper bound, the average value gives the endpoint weights $q/D$ and $1-q/D$.

On CB, $Q_0$ is the conjugacy class index of a subgroup of size $q$. The translation-preserving $qD$ rows of this conjugacy class satisfy $h(x)=h_0$, while the rest satisfy $h(x)=h_1$. When $b>0$, the first type of rows contains $L-1$ non-diagonal non-zero terms with modulus $h_0$, and the second type contains $L/2-1$ non-diagonal non-zero terms with modulus $h_1$. Specifically, the non-zero trace requires the same two translations, and the sum of the remaining phases is a Walsh transform of the product of two diagonal weights. After subtracting the constant during preservation, only one conjugacy class index is left multiplied by $-bC$. During non-preservation, it is the sum of two different conjugacy class indices multiplied by $-b$. The zeroizing subgroup contains $L$ characters. In the second case, half of them cancel each other, and the diagonal characters are subtracted to obtain the count. Each non-zero term connects rows with the same $h$ value, and the two tensors in CB are identical, so all upper bounds are equal. $b=0$ holds directly. Normalized according to $D^2N^p$ to obtain (U11). $\square$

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

<a name="s182"></a>

## 182. Saturation in the other mixed direction

<a name="s182-00"></a>

If two of the three special amplitudes are larger than the common value, the heaviest type becomes a binary set. Here, a precise endpoint constraint is recorded. Using the space described in [Sections 179](proof.md#s179)–181, take $U=\{x,y,r\}$, $v=\{x,y\}$, and $\mathcal N=\{\{x\},\{y\},U\}$. Assume that $Y_v$ has at least two eigenvalues equal to 1.

$$
w_v=d_{vv}=2,\qquad Y_{\mathcal N}\preceq I_{\rm op}. \tag{M7}
$$

Take the corresponding orthonormal eigenvectors $f_1,f_2$. It can be expressed via the isometry of $F_x$ and the projection of $Y_v$ as $F_x f_i=y\wedge\alpha_i$, where $\alpha_i$ are orthonormal two-forms in $\Lambda^2 S$. For any unit $h\in S$, the triple marginal bound $\{x,y,h\}$ yields $\sum_i\|a_h\alpha_i\|^2\le1$. Indeed, among the weights in all fourth directions of this ternary set, only the projection on $f_1,f_2$ yields the left endpoint.

Let $Z_i$ be the skew-symmetric coefficient matrices of the two two-forms. Then $K=\sum_i Z_iZ_i^*\preceq I$ and $\operatorname{tr}K=4$. By the spherical average in [Section 180](proof.md#s180), the two pairs of squared singular values $\lambda,\mu$ of a random unit combination satisfy $\mathbb E\lambda\mu\ge1/6$. Thus there exists a rank-four combination $\alpha$. Denote its missing direction by $z\in S$. Choose an orthogonal unit combination $\gamma$. On $f_1,f_2$ denote the corresponding combination by $f,g$. By $a_zF_x f=0$ and (M3) we have $a_{\bar z}F_{\bar x} f=0$. Applying (M3) again gives, for each $h\in S$,

$$
0=\langle a_hF_x f,a_zF_x g\rangle
   =\langle a_h\alpha,a_z\gamma\rangle .
$$

Since $\alpha$ contracts to form $H=S\ominus\mathbb Cz$, and $a_z\gamma\in H$, then $a_z\gamma=0$.

On the four basis vectors of $H$, the square of the two-dimensional contraction norm sums to 4, utilizing all four corresponding triple bounds. The coordinates of each type $v$ contain at least one $H$ direction, so its $T$ image has all components outside $f,g$ equal to zero. This proves that $Y_v$ is precisely a rank-two projection. As also in [Section 181](proof.md#s181), within these two two-form spanned spaces, a decomposable unit element $h_1\wedge h_2$ can be taken. The contractions in the corresponding two directions are saturated, and another orthogonal unit element can only be $h_3\wedge h_4$ multiplied by a phase. Therefore, the weight of the four-element set $xyh_1h_2,xyh_3h_4$ is 1.

In adjacent types that contain only $x$ or only $y$, if $z$ is absent, the other three directions must contain a complete pair of $h_1,h_2$ or $h_3,h_4$, touching the saturated triple marginal bound, thus the weight is zero. For types containing $U$ but without $z$, they also touch the saturated $\{x,y,h_i\}$. Hence all contributing adjacent coordinates contain $z$. The projection bound for containing a point gives (M7). A quantitative estimate away from saturation is still needed before the method of [Section 181](proof.md#s181) can be applied to two large and one small amplitude.

<a name="s183"></a>

## 183. An operator constraint for five columns

<a name="s183-00"></a>

Let $U$ be an isometry from $\mathbb C^5$ into $\mathbb C^D$, where $D=2^n\ge8$. Put $A_P=U^\dagger P U$ and define

$$
R_U=\mathbb S_P r(P)P,\qquad
 r(P)=\frac{\det(I+A_P)-\det(I-A_P)}{2}.
$$

We have $R_U\succeq0$ and $\operatorname{tr}R_U=16$. Expanding the determinants expresses $r(P)$ as the sum of all principal minors of orders $k=1,3,5$. Each minor is the expectation of $P^{\otimes k}$ in the unit wedge of the selected columns. Relabel the computational coordinates by the bitwise sum of all $x_i$ and the differences $x_1+x_j$ for $2\le j\le k$. This map is invertible since $k$ is odd. A simultaneous bit flip changes only the sum coordinate, and the product of the sign characters depends only on that coordinate. Thus the relabelled operator is $P\otimes I$ for $k\equiv1\pmod4$ and $P^{\mathsf T}\otimes I$ for $k\equiv3\pmod4$, with the phase of each $Y$ factor accounting for the transpose. Pauli inversion now gives a reduced density matrix or its transpose for each minor. All $5+10+1=16$ terms are positive semidefinite with unit trace.

For $D=8$, each nonidentity Hermitian Pauli string $P$ has two eigenspaces of dimension four. Each meets $\operatorname{ran}U$ in dimension at least $5+4-8=1$. Pulling these eigenvectors back by $U^\dagger$ gives both eigenvalues $+1$ and $-1$ for $A_P$. Both determinants therefore vanish. Only $r(I)=16$ remains, giving $R_U=2I_8$. For higher dimensions, it remains to be determined whether $R_U\preceq2I_D$ always holds. If so, $\mathbb S_P r(P)^2=\operatorname{tr}(R_U^2)\le32$ results, which is a verifiable joint constraint in the five-column version. Here, only the eight-dimensional equality and general positivity are proved. The comparison of other truncation thresholds and non-equally weighted spectra still requires demonstration.

<a name="s184"></a>

## 184. References and unproved extensions

<a name="s184-01"></a>

### Scope of Public Issues

The E27 problem record [R230](references.md#r230) lists all integer-order $\alpha\ge3$ optimality as an intermediate goal. At order two the companion proof covers rank eight on arbitrary registers. Sierant’s preprint [R242](references.md#r242) presents a second-order theorem for systems with ranks up to six. Liu–Cui [R249](references.md#r249)’s local extrema differ from Nistal’s synchronous permutation classification [R236](references.md#r236) in their quantifiers. [Sections 169](proof.md#s169)–176 present all complex local-rui unitary global bounds up to rank four, without the need for a threshold on the order of the spectrum. [Section 177](proof.md#s177) is restricted to flat rank three, while [Section 178](proof.md#s178) requires a specified equal-sum register and quadratic weight.

The rank-7 problem in Left to Solve [R205](references.md#r205) requires verification of a specified Lean proposition. Xiao’s rank-7 project [R224](references.md#r224) already has independent public solutions, and the status of the project directory is insufficient to determine the priority of the reference. Kang’s work [R237](references.md#r237) covers general spectra when each register has at most three qubits. [Sections 179](proof.md#s179)–181 allow larger ambient registers and constrain the multiplicities and order of the spectrum. [Section 170](proof.md#s170) uses Corollary 4 of Sierant's Appendix C [R223](references.md#r223). The mixed rank-eight argument also uses the decomposition in Proposition 2 [R222](references.md#r222), Theorems 17 and 18 and Proposition 10 in Appendix C, and the projection and marginal estimates of [Sections 134](proof.md#s134) and 166–167.

<a name="s184-02"></a>

### Ancillary registers

An isometry into a larger register may change the available Pauli coefficients. A result proved in the smaller space transfers only when the argument controls these additional directions.

<a name="s184-03"></a>

### Finite and analytic arguments

The three JavaScript code blocks in Appendix U can be saved as separate files and run using Node.js, with only the built-in assertion library used.

| Program | Review content | The Role of Proofs |
| --- | --- | --- |
| U1 | The tests cover 1,008 compressions of nine frames in dimensions 4, 8 and 16, 135 principal Gram minors, 40,320 prefix comparisons, 81 two-sided moment comparisons and the rational constants in (M4)–(M6). | Regression testing. Finite instances do not require rank four full proof. |
| U2 | 75 binary spectra and projections, 6,720 rows, 21,504 string comparisons, 120 CB moments and 180 complex projection moments | Reference (U11) and row summation identities |
| U3 | 48 cones, 4,032 coefficient positions, 2,296 integer certificates, 103,320 back substitution comparisons | The finite part of the proof in [Section 181](proof.md#s181) |

After clearing common denominators, U1 and U2 use Gaussian integers or ordinary integers. U3 uses exact small integers to expand the input and arbitrary-precision integers to check the certificate. All three calculations can be reconstructed from the argument. The program catalog provides the corresponding source and output digests.

<a name="s184-04"></a>

### Limits of the comparison

Sections 169–178 give analytic arguments. The additional reductions in Sections 179–181 use finite calculations. The separate order-two result of [Saturnboots](https://github.com/Saturnboots/quantum-research-notes/tree/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight) covers arbitrary registers through rank eight. It does not imply the same statement at every higher order.

<a name="s185"></a>

## 185. Real orders without a spectral gap

<a name="s185-01"></a>

### Abstract

For the higher-order problem of Open Quantum Problems E27 [R230](references.md#r230) we obtain a common interval of real orders on which the ordered computational basis is globally optimal under complex local unitaries for every spectrum of Schmidt rank at most four. Neither register size is bounded above. The proof realizes four squared signed sums as the roots of a quartic and compares spectral quantities by weak majorization. Since non-real roots may occur in the intermediate steps, we construct an extension and provide a consistent estimate for the combined roots. Further sections also resolve the five-column operator conjecture proposed in [Section 183](proof.md#s183), and study the auxiliary bit effects in high-rank regimes and the inverse mixed spectrum of rank eight.

Let $D_A,D_B$ be two powers of two, and $\psi$ be the unit vector on two corresponding registers. Using $\mathcal P_n=\{I,X,Y,Z\}^{\otimes n}$ for the set of Hermitian Pauli strings, take $P$ and $Q$ on the respective registers. Define

$$
F_\alpha(\psi)=\frac{\sum_{P,Q}|\langle\psi,(P\otimes Q)\psi\rangle|^{2\alpha}}{D_A D_B},
 \qquad M_\alpha(\psi)=-\frac{\log_2 F_\alpha(\psi)}{\alpha-1}\quad(\alpha>1).
$$

Given the non-increasing order Schmidt amplitudes $\mu_i\ge0$, $\sum_i\mu_i^2=1$, let $\mathrm{CB}_\mu=\sum_i\mu_i|i-1\rangle|i-1\rangle$ be the short label, and zeros are padded at higher positions.

<a name="s185-02"></a>

### Theorem 24.1

For any of the above registers, the following two cases apply:

$$
\max_{\mathrm{Schmidt}(\psi)=\mu} F_\alpha(\psi)
 =F_\alpha(\mathrm{CB}_\mu),\qquad
 \min_{\mathrm{Schmidt}(\psi)=\mu}M_\alpha(\psi)=M_\alpha(\mathrm{CB}_\mu).
$$

- The rank is at most three, $\alpha\ge6$ is any real number.

- The rank is at most four, $\alpha\ge20\,000$ is any real number.

[Section 162](proof.md#s162) provides sufficient conditions that include the positive spectral gap, minimum positive amplitude, and multiplicity. The thresholds here are independent of all these quantities, including the boundaries of repeated roots and spectral degradation. Both thresholds are sufficient conditions, and no optimality is claimed. [Sections 169](proof.md#s169)–176 have established all integer orders $\alpha\ge2$ for these two rank ranges, and [Section 177](proof.md#s177) also deals with the real orders of flat rank three $\alpha\ge3/2$.

<a name="s185-03"></a>

### The relevant part lemma used

Let $r=\alpha$, $D=D_A$, $\mathbb S_P=D^{-1}\sum_P$. If necessary, fill in pure zeros on both sides to at least four dimensions, thereby maintaining the original shape and reference moments. Take the first side Schmidt frame $U$, and place it

$$
Z_P=\Lambda U^\dagger P U\Lambda,\qquad \Lambda=\operatorname{diag}(\mu_i).
$$

When the rank is at most three, three columns can be used. Let $x(P)$ be the singular value vector of $Z_P$. Zeros are added at the end when using three columns. Define

$$
H_r(x)=\tfrac14\sum_{\epsilon\in\mathcal E}|\epsilon\cdot x|^{2r},\qquad
 \mathcal E=\{++++,++--,+-+-,+--+\}.
$$

Let $s,u,v$ be the first three elementary symmetric sums of $x_i^2$, and $d=\prod_i x_i$. The following fact comes from [Sections 170](proof.md#s170)–176.

- For $2r\ge3$, $F_r(\psi)\le\mathbb S_P H_r(x(P))$. Indeed, the unilateral sign average and four-fold central difference in [Section 171](proof.md#s171) indicate that the average of even signs provides an upper bound on the spectrum after taking absolute values. There is an equal sign for CB. The four characters correspond exactly to the four lines in $\mathcal E$. No integer-order expansion is required here.

- For $s,u,v,d$, one has weak majorization, that is, the sum of any $k$ term is at most the sum of the $k$ largest terms in the corresponding reference array. The four reference arrays decrease in the same order. The rank three can be represented by the four columns after zero-padding.

- Write $t_i=\mu_i^2$ on the four labels $00,01,10,11$. The reference four sets of singular values are $x_i=\sqrt{t_i t_{i+h}}$, where $h=00,01,10,11$, and the subscript addition denotes label XOR. Each set contains $D$ terms, and the rest are zero. For each $P$, the product of the first $k$ large terms of the actual $x(P)$ is at most $t_1\cdots t_k$, which is derived from the multi-polygonality of the operator norm at $k$.

<a name="s186"></a>

## 186. A polynomial of four signs and an ordering argument

<a name="s186-00"></a>

Let $Y$ be the multiset $\{(\epsilon\cdot x)^2:\epsilon\in\mathcal E\}$, $w=z-s$. There

$$
\mathcal P(z)=\prod_{y\in Y}(z-y)
 =\left[w^2-4(u-2d)\right]^2-64z(v+d w). \tag{V1}
$$

Specifically, let $a=x_1x_2+x_3x_4,\ b=x_1x_3+x_2x_4,\ c'=x_1x_4+x_2x_3$, then $y-s$ is the sum of four even symbols from $2a,2b,2c'$. Using $a^2+b^2+(c')^2=u+6d$, $abc'=v+sd$, and the product $s^2-4u+8d$ of four non-square symbols, by comparing with $z$ raised to the power, we obtain (V1).

<a name="s186-01"></a>

### Lemma · Equivalence Comparison Lemma

Let several non-negative coordinates each satisfy the weak majorization in [Section 185](proof.md#s185). The row vectors of the reference column lie on a path starting from the origin, which is piecewise linear and non-decreasing in each coordinate $b(t)$, and each actual row $a$ does not exceed the endpoint of the path in each coordinate. Let $\vee$ denote the maximum value taken in each coordinate. Assume that $\Phi$ satisfies the chain rule along the used path, its derivative $\Phi_j$ is non-negative and non-decreasing along the path, and $\Phi_j(b(t)\vee a)\ge\Phi_j(b(t))$. Then the sum of all actual rows $\Phi$ does not exceed the sum of reference rows.

To prove this, integrate along $b(t)$ and $b(t)\vee a$ respectively. Since the endpoints of both paths are the same,

$$
\Phi(a)-\Phi(0)\le
 \sum_j\int_{\{t:b_j(t)<a_j\}}\Phi_j(b(t))\,db_j(t). \tag{V2}
$$

The equivalent platform has a zero integral over this coordinate. Equality is maintained for the rows along the path itself. The items on the right are convex non-decreasing functions of $a_j$, since their slope is non-decreasing as the coordinate increases. For each column, a weak majorization is sufficient. Specifically, the convex non-decreasing functions can be expressed as constant, non-negative linear terms, or non-negative sums of $(x-c)_+$. If all first and second order partial derivatives are non-negative, and all required non-decreasing connection curves between the points are within the domain, the lemma conditions are satisfied.

<a name="s187"></a>

## 187. A remainder and a real threshold at rank three

<a name="s187-00"></a>

Now $d=0$. Let it be

$$
q_\pm=s\pm2\sqrt u,\quad Q=(z-q_+)(z-q_-),\quad
 f(z)=(z_+)^r,\quad B(s,u)=\tfrac12\left[f(q_+)+f(q_-)\right].
$$

Even $q_-<0$ still uses this definition. For $r\ge6$, $B$ has non-negative first and second partial derivatives in the non-negative quadrant. The derivative of $s$ is directly observable. The derivative of $u$ is $\int_{-1}^1 f''(s+2t\sqrt u)\,dt$. $f''$ is convex and non-decreasing with $u$, and non-decreasing with $s$. It can be continuously valued at the zero boundary. The sum can be compared using (V2).

For the real node column $L$, let $f[L]$ be the difference quotient. The order is determined by one less than the number of nodes. Repeated nodes take the value of the derivative. The following identity expresses the remaining terms as a single factor $v$ multiplied by a non-negative function.

$$
\begin{split}
 H_r(x)&=B(s,u)+v\,J_r(x),\\
 J_r(x)&=32s\big(f[Y,q_+]+f[Y,q_-]\big)
         +256u f[Y,q_+,q_-]+48 f[Y]. \tag{V3}
 \end{split}
$$

To verify the coefficients, denote $\mathcal L_f(1/\prod_{\ell\in L}(z-\ell))=f[L]$. The true rational functions are linearly extended in partial fractions. This is equivalent to evaluating the Laurent principal part of each pole using Taylor coefficients. First, select distinct and non-zero nodes, and then handle degeneracy through continuity. Due to $\mathcal P=Q^2-64vz$,

$$
\tfrac14\left(\frac{\mathcal P'}{\mathcal P}-\frac{2Q'}Q\right)
 =\frac{16v(4z(z-s)-Q)}{\mathcal P Q}
 =\frac{48v}{\mathcal P}+\frac{64vs(z-s)+256vu}{\mathcal P Q}.
$$

Apply $\mathcal L_f$, and obtain $(z-s)/Q=\tfrac12\sum_\pm (z-q_\pm)^{-1}$ (V3).

$J_r(x)$'s maximum value is given by the identity translation $x=t$. To illustrate this, the $k$ th difference quotient is the simplex integral of $f^{(k)}$ on convex combinations of nodes, with the integration domain being a standard $k$-dimensional simplex, and the volume being $1/k!$. This is the Hermite–Genocchi formula, which can also be derived recursively from first-order calculus formulas. Here $k=3,4,5$, all these derivatives are non-negative, convex, and non-decreasing on the real axis. Therefore, the difference quotient is a symmetric convex non-decreasing function for the nodes. A weak majorization for a set of nodes is sufficient to ensure the non-decreasing nature of the difference quotient, which can be obtained through the weak majorization decomposition of the reduction in each coordinate and the average of two coordinates.

Take logarithms of the three positive entries. According to [Section 185](proof.md#s185), $\log x$ weak majorization is controlled by $\log t$. $s,u$ is a symmetric convex non-decreasing function in the logarithmic coordinate, hence it is also controlled. The sum of the first $k$ terms of each $Y$ is the maximum of several squares in the original ternary variables. It is convex and symmetric, with sign unchanged for each coordinate, thus it is non-decreasing per coordinate in the positive quadrant. After the composite exponent, it remains symmetric, convex, and non-decreasing, hence $Y(x)\prec_w Y(t)$. Similarly, $q_+$ and $q_++q_-$ are controlled, and both nodes also exhibit a weak majorization. The two difference quotients in the first term of equation (V3) must be considered together, as their sum yields symmetry for both $q$. This proves $0\le J_r(x)\le J_r(t)$. When there are zero singular values, $v=0$ can directly omit the remainder term.

According to the bound of the third-order determinant in [Section 170](proof.md#s170), $\mathbb S_P v(x(P))\le v(t)$. In the reference, except for identity translation, there are at most two non-zero singular values, so the remainder is exactly zero. Thus

$$
\mathbb S_P H_r(x(P))
 \le\mathbb S_P B(s_{\rm CB},u_{\rm CB})+v(t)J_r(t)
 =F_r(\mathrm{CB}_\mu).
$$

This proves the first term of Theorem 24.1. $\square$

<a name="s188"></a>

## 188. Extending the range of a quartic comparison

<a name="s188-00"></a>

For rank four, the residual term of (V3) cannot be concentrated on a single translation. Instead, use another form of (V1).

$$
p(w)=(w^2-c)^2-hw-k,\quad
 c=4u+24d,\quad h=64(v+sd),\quad k=256ud+512d^2+64sv . \tag{V4}
$$

Here $p(z-s)=\mathcal P(z)$. $c,h,k$ are non-negative coefficient polynomials of the original coordinates. We allow

$$
s\ge0,\quad 0\le u\le3s^2/8,\quad
 0\le v\le s^3/16,\quad 0\le d\le s^2/16 . \tag{V5}
$$

This includes all actual rows, as known from the basic symmetric average inequality. This region is closed for the maximum value per coordinate, and when the two points are ordered per coordinate, $s$ can be increased first, followed by the other coordinates separately. Therefore, if $H_r$ can be extended to (V5), and all first and second-order partial derivatives are non-negative, then (V2) can be used. By the chain rule, this property only needs to be proven for the independent variable $s,c,h,k$. The required region is contained in

$$
s\ge0,\qquad 0\le c\le3s^2,\quad 0\le h\le8s^3,\quad 0\le k\le12s^4 .
 \tag{V6}
$$

<a name="s188-01"></a>

### The position of the root

Let $\tau$ be the largest real root of $p$, $\tau\ge\sqrt c$. Except for $c=h=k=0$, $\tau>0$. From $(\tau^2-c)^2=h\tau+k$, we have $h\le\tau^3,\ k\le\tau^4$. For $w>\sqrt c$ and $(w^2-c)^2/w$, they increase strictly, while $h+k/w$ is non-increasing. Thus there is at most one root in this interval, and (V6) gives $\tau\le3s$. A root with modulus exceeding $\tau$ would give $(|w|^2-c)^2\le h|w|+k$, a contradiction.

Every non-real root has non-positive real parts. If $w=a+ib$ and $a>0,b\ne0$, then there is $h=4a(a^2-b^2-c)$ in the imaginary part. Writing $l=a^2-b^2-c\ge0$ gives $k=l^2-4a^2 b^2-4a^2l<0$, which is a contradiction. Since there exist real roots, there can be at most one pair of non-real roots, both being simple roots.

<a name="s188-02"></a>

### Extension Selection

In what follows $r\ge20\,000$. Choose a $C^2$ real function $\chi(t)$ that vanishes for $t\le0$, equals one for $t\ge1/2$ and is given by $10(2t)^3-15(2t)^4+6(2t)^5$ in between. On the complex plane define

$$
F(z)=
 \begin{cases}
 \chi(\operatorname{Re} z/|z|)\operatorname{Re}(z^r),&\operatorname{Re} z>0,\\
 0,&\operatorname{Re}z\le0 ,
 \end{cases}
 \qquad
 \Phi(s,c,h,k)=\tfrac14\sum_{p(w)=0} F(s+w). \tag{V7}
$$

Using the main branch of the power function in the right half-plane, the root count is considered. For physical data, $s+w$ are all non-negative real numbers, hence $\Phi=H_r$. Only non-real-valued nodes are used in the proof of derivative comparisons.

First, compute for $s>0$, where the roots are distinct, and when $p(-s)\ne0$. If the $z=s+w$ of a set of roots lies in $|\arg z|\le\pi/3$, summing the real parts is equivalent to taking the real part of an analytic power function. For the summation formula $4\Phi$ of this set, differentiate using the residue formula $p'/p$ and perform partial integration to obtain the following table. Let $Q=w^2-c$ and $G(z)=z^r$ represent them. Each row represents the sum of the residues of the corresponding product in a cluster. It is sufficient for the entire cluster to be enclosed together, and there is no need to divide by the spacing between adjacent roots.

| The required derivative | The power factor | Rational factors |
| --- | --- | --- |
| $s,ss$ | $G',G''$ | $p'/p$ |
| $i=c,h,k$ | $G'$ | $K_c=2Q/p,\ K_h=w/p,\ K_k=1/p$ |
| $si$ | $G''$ | $K_i$ |
| $ij$, $i,j\in\{c,h,k\}$ | $G'$ | $K_i K_j$, where $cc$ is replaced by $2/p+4(hw+k)/p^2$ |

The last line comes from $K_i=-\partial_i\log p$, and in particular $4Q^2/p^2-2/p=2/p+4(hw+k)/p^2$. For roots that are not within this sector, the derivative with respect to (V7) is taken directly in the following text.

<a name="s189"></a>

## 189. Positive coefficients and grouping of roots

<a name="s189-01"></a>

### Small root region

If $\tau\le s/4$, then by homogeneity, the current point is scaled to $s=1$. The scaling here and below is fixed as a constant before differentiation, since the weight is $1,2,3,4$, and each derivative multiplies only a positive factor. When $|w|\le1/4$ and $1+w$ fall within the aforementioned sector, the coefficients of each rational factor $K$ in the expansion $\sum_{j\ge1}a_j w^{-j}$ at infinity are all non-negative. In fact

$$
\frac1p=\sum_{m\ge0}\frac{(hw+k)^m}{Q^{2m+2}},\qquad
 \frac{Q}{p}=\sum_{m\ge0}\frac{(hw+k)^m}{Q^{2m+1}}.
$$

For $p'/p$, it can be derived by differentiating the non-negative expansion of $-\log(p/w^4)=-2\log(1-c/w^2)-\log(1-(hw+k)/Q^2)$. The first non-zero $a_j$ in each row corresponds to $j\le8$, and this coefficient is at least 1. Substituting into $w=1/2$ yields $Q\ge3/16$ and $p\ge3/128$. As can be seen from the table, $K(1/2)\le10^4$ also appears.

By removing the leading factors of $G'$ or $G''$, the sum of the residues of the entire column is

$$
\sum_{j\ge1}a_j\binom{r-l}{j-1},\qquad l=1\ \text{ or }\ 2.
$$

It can be integrated term by term in $|w|=1/2$. The first non-zero contribution is at least 1. When the generalized binomial coefficient takes a negative sign in $j>r-l+1$, its absolute value is at most 1, because starting from index $\lceil r-l\rceil$, the absolute value is at most 1, and subsequent absolute ratios are less than 1. Therefore, the total of all possible negative contributions is at most $10^4 2^{-(r-2)}$. The conclusion for the small root region holds.

<a name="s189-02"></a>

### Big root region

When $\tau>s/4$, it scales to $\tau=1$. Thus

$$
1/3\le s<4,\qquad R=1+s,\qquad 0\le c\le1,\quad h+k=(1-c)^2 .
$$

The two following categories define the principal root and the inner circle respectively, with the center at $z=0$.

- If $c\le3/4$, the principal root is taken as $w=1$, and the radius of the circle is $R_0=s+0.94$. The remaining positive real roots are at most $\sqrt{3/4}$, and the non-positive real roots satisfy $|s+w|\le\sqrt{s^2+1}\le s+0.73$.

- If $c>3/4$, the principal root is taken as $1$ and $t\in[0.7,1]$, and the radius of the circle is $R_0=s+0.6$. Indeed, $p(0.7)>0$ and $p(\sqrt c)\le0$ decrease on $[0.7,\sqrt c]$. There is no other possibility for non-negative real roots. When there is a double root, it follows the limit convention. If the other two roots are not real, their real part is $-(1+t)/2\le-0.85$, hence $|s+w|\le\sqrt{s^2-1.7s+1}\le s+0.5$. If they are real, they lie on $[-1,0]$, and there is also $|s+w|\le s+0.5$.

Both types contain $R_0\le0.988 R$, and the distance from the circle to all roots is at least $0.06$. The strict positive lower bound for each derivative provided by the principal root cannot be offset by the inner region, which includes possible non-real roots.

<a name="s190"></a>

## 190. A lower bound on the dominant residue

<a name="s190-00"></a>

We prove that for any $4\Phi$ first-order and second-order derivative, its principal root contribution is at least $10^{-20}R^r$.

When $c\le3/4$, $3/4\le p'(1)=4(1-c)-h\le4$. This holds directly for $s,ss$. For $K_i$ and $2/p$, the numerator is at least $1/2$ at 1. All terms of the double pole can be written as $N(w)/p(w)^2$. The numerator is $w^j$, $2Qw^j$, or $4(hw+k)$, and is non-negative and having a non-negative derivative at 1. The residue at the double pole is

$$
\left.\frac{d}{dw}\left[G'(s+w)N(w)\prod_{\xi\ne 1}(w-\xi)^{-2}\right]\right|_{w=1}
$$

Here, $\xi$ enumerates the other roots. The final product is at least $1/16$ at 1, and its logarithmic derivative is bounded by at most $6/(1-\sqrt{3/4})<46$. Moreover, $G''(R)/G'(R)=(r-1)/R>3000$. Therefore, the double pole terms are non-negative. Except for the lower bound of the single pole already present in $cc$, the required values for the other double pole terms are at least $1/2$ at 1, yielding the so-called lower bound.

When $c>3/4$ and $s,ss$ hold directly. Use the identity for $K_c$.

$$
K_c=\frac2Q+\frac{2(hw+k)}{Qp} . \tag{V8}
$$

This replacement is also applied in the product $K_c K_h,K_c K_k$. The new positive pole $\sqrt c$ is summed with the two main roots, while the negative pole $-\sqrt c$ lies within the loop. Since no new poles are added to the original formula, the separate summation does not change the contribution of the main roots. For $cc$, use the expression provided in the table directly.

Thus, the sum of the residues on one side of each element’s main root is the $j$ th order difference quotient of the following function.

$$
g(w)=A\,G^{(l)}(s+w)\,w^i\,H(w),\qquad
 H(w)=\prod_{\xi\ {\rm  interior }}(w-\xi)^{-1}.
$$

Here $A\ge0$, $i=0,1,2$, $l=1,2$. The difference quotient nodes are all the poles on the side of the principal root in the denominator. Counting by the number of factors, thus $0\le j\le4$. In other words, each denominator is one of $Q,p,p^2,Qp,Qp^2$. The number of positive nodes is at most five, and the number of inner factors is also at most five. All positive nodes are located in $[0.7,1]$. Within this interval, $H$ is a positive real number. $H\ge 2^{-5}$. The distance from each inner pole to the interval is at least $0.7$. For $1\le m\le4$,

$$
\frac{|H^{(m)}|}{H}\le m!\binom{4+m}{m}0.7^{-m}.
$$

This is obtained by differentiating term by term. Set $B(w)=G^{(l)}(s+w) w^i$, whose zero to fourth derivatives are all positive. Due to $s+w\le5$,

$$
B^{(j-m)}(w)\le [5/(r-6)]^m B^{(j)}(w)\quad(0\le m\le j).
$$

For each order, the first-order new derivative can be applied term by term to the power factor using the product rule. Thus

$$
g^{(j)}\ge\tfrac12 A\,H B^{(j)}\ge0,
$$

Because $\sum_{m=1}^j\binom jm m!\binom{4+m}{m}(5/(0.7(r-6)))^m<1/2$. By the simplex integral formula, each difference quotient is non-negative.

We also need a term containing node 1 with a coefficient of at least 1. This holds for the basic term with $p$ in the denominator. $K_c$ and its mixed terms can be replaced by the first term of (V8), where the individual $2/Q$ contains only the positive node $\sqrt c$. For this exception, if $1-\sqrt c\le1/r$ is present, the same node can also be used. If $1-\sqrt c>1/r$, at least one coefficient of the two monomials in the second term is not less than $(1-c)^2>1/r^2$, then the power increase should be retained.

Specifically, when the maximum value of a node is 1, the weight of that node in the difference quotient simplex must be limited to at least $1-1/r$. The volume associated with this part is $r^{-j}/j!$, and $s+w\ge R-1/r$. Therefore, it is at least

$$
\frac{A}{64}\cdot0.49\cdot\frac{r^{-j}}{j!}
   (r-6)^{l+j} R^{r-l-j}(1-1/r)^r . \tag{V9}
$$

If there are only positive nodes $\sqrt c$ and the distance from 1 is no more than $1/r$, then use $j=0$. When $A\ge1$ occurs, (V9) is much larger than the required lower bound. The exception for $K_c$ is then added to avoid assuming consistency positivity with a zeroing coefficient.

If $1-\sqrt c>1/r$, for the difference quotient of the second term of (V8), the three nodes are $1,t,\sqrt c$. From $(c-t^2)^2=ht+k\le(1-c)^2$, we obtain $1-t\le2(1-c)$. By changing the constraint to ensure the total weight outside node 1 does not exceed $1/(2r(1-c))$, and the volume increases by $1/[4(1-c)^2]$ times, it still holds $s+w\ge R-1/r$. Therefore, (V9) can be expressed using at least $1/4$ valid coefficients. In all cases, $l+j\le6$, $(1-1/r)^r\ge1/4$, $R\le5$, and thus the required lower bound holds.

<a name="s191"></a>

## 191. Interior errors and multiple roots

<a name="s191-00"></a>

First, estimate the point where the roots are distinct and $p(-s)\ne0$. Select $\theta\in\{\pi/4,\pi/3\}$ such that the angular intervals $\pm\theta$ of the two rays differ by at least $\pi/24$ from the angular intervals $z$ corresponding to non-real roots. Since there is at most a pair of conjugate roots, it must be chosen. The real nodes also have the same angular separation with these rays.

<a name="s191-01"></a>

### Inside the sector

In $|z|<R_0,\,|\arg z|<\theta$, use the residue integration of the table. The boundary consists of two radii and an arc. First, remove a small circle at the origin, then make its radius approach zero. On the radii, there is $|z-z_j|\ge |z|/10$ for each root $z_j$, and $|z-z_j|\ge0.06$ on the arc. Here, (V8) is not required. Simply use the original table. Due to $|w|\le10$, the denominator has at most eight linear factors, and the numerator modulo $10^6$. Therefore, the rational factor modulo on the arc is at most $10^6(0.06)^{-8}$, and on the two radii it is at most $10^{14}\max(1,|z|^{-8})$. The power factor modulo is at most $r^2|z|^{r-l}$ and $l=1,2$. By integrating segment by segment, using $1/2<R_0<5$, the contribution of the interior of the sector to any derivative is modulo no more than $10^{22} r^2 R_0^r$.

<a name="s191-02"></a>

### Except for the sector

The negative real node contribution is zero. If there is a non-real $z$ outside and $\operatorname{Re}z\ge0$, then $|\operatorname{Im}z|\ge |z|/\sqrt2$. The corresponding $w$ is at least $|z|/\sqrt2$ from the other three roots, thus $|p'(w)|\ge |z|^3/3$. For the parameter $i,j\in\{s,c,h,k\}$, due to $w_i=-p_i/p'$ and

$$
w_{ij}=-(p_{ij}+p_{wi}w_j+p_{wj}w_i+p_{ww}w_iw_j)/p'
$$

Take $|z_i|\le10^3|z|^{-3}$, $|z_{ij}|\le10^7 |z|^{-9}$. In fact, $|w|\le1,\ |p_i|\le4,\ |p_{wi}|\le4,\ |p_{ww}|\le16,\ |p_{ij}|\le2$, $s$ only add a linear term to $z$. For the real two-dimensional derivative of (V7), directly differentiating $\chi$ and $z^r$ yields $\|D^mF(z)\|\le10^6 r^m |z|^{r-m}$, $m=1,2$. Thus, the total derivative contribution of the two terms is at most $10^{22}r^2 R_0^r$. When the real part is strictly negative, it is directly zero.

Thus the total interior error is at most

$$
10^{24}r^2(0.988)^r R^r<10^{-20}R^r,\qquad r\ge20\,000 .
$$

The final formula is derived from the monotonicity of $(1-0.012)^r\le e^{-0.012r}$ multiplied by $r^2$ on the right side. The main root estimate provides the required positivity.

<a name="s191-03"></a>

### Through degenerate points

Here, it is sufficient that the first derivative of the functions is continuous, as well as their monotonicity along ordered line segments in each coordinate. For any real double root corresponding to $z$, if it is positive, the nearby cluster can take residues of analytic power functions on the same fixed small circle. If it is negative, the nearby cluster is always zero. Non-real roots are always simple roots. The cluster at $z=0$ also needs to be considered. If the cluster contains $j$ zero roots at a point, then when the coefficients are changed by $O(\varepsilon)$, the modulus of the roots within the cluster is at most $O(\varepsilon^{1/j})$, since the remaining factors have a consistent positive lower bound. Thus, their sum is $O(\varepsilon^{r/j})$, and the first-order contribution is zero.

The first derivative is also continuously approaching zero. Indeed, taking the current maximum root modulus within the cluster $a>0$, using the above sector integral with radius $2a$ only for that cluster, the distance from the arc to each root within the cluster is at least $a$, and the distance to outside the cluster has a fixed positive lower bound. The rays can still be selected according to the same rule. The denominator of the first derivative in the above table has at most four factors. Thus, the two rays and the arc yield $O(a^{r-4})$, and the first-order estimate for non-real roots outside the sector is also $O(a^{r-4})$. If some roots remain exactly zero, their first-order contribution is zero as well. Thus, a continuous first derivative is obtained within the non-negative parameter domain, and the origin can be treated in the same way.

For strict interior points, the partial derivatives are compared using coordinate-wise line segments. For line segments that do not always lie on the discriminant or $p(-s)=0$, there are only a limited number of exceptional points. Integration and continuity suffice. Any given family of ordered line segments can first be slightly shifted inward and avoided constant degradation, and then taken as a limit. Specifically, within (V6), first give $s$ a positive increment, and then give $c,h,k$ a smaller positive increment, which are both less than the minimum increment required by the new $s$ to achieve the three upper bounds. The zero set of finite non-zero polynomials can be avoided in this open box. In (V5), first add $s$ and then the remaining coordinates. After mapping into (V6), the coordinates remain in order, or $s$ can be added first when directly connecting the two image points. The chain rule and the non-negative coefficients in (V4) ensure that the derivatives in the original coordinates are also non-negative and non-decreasing. From (V2) and [Section 185](proof.md#s185), we obtain

$$
F_r(\psi)\le\mathbb S_P H_r(x(P))\le F_r(\mathrm{CB}_\mu).
$$

Theorem 24.1 is proved. $\square$

<a name="s192"></a>

## 192. Odd principal minors for five columns

<a name="s192-00"></a>

Let $V=\mathbb C^D$, $D=2^n\ge8$, $\mathbb S_P=D^{-1}\sum_{P\in\{I,X,Y,Z\}^{\otimes n}}$. [Section 183](proof.md#s183) defines a five-column isometry $U$.

$$
A_P=U^\dagger P U,\qquad
 r(P)=\frac{\det(I+A_P)-\det(I-A_P)}2,\qquad
 R_U=\mathbb S_P r(P)P.
$$

<a name="s192-01"></a>

### Theorem 24.2

For any five-column complex frame,

$$
0\preceq R_U\preceq2I_V,\qquad \operatorname{tr}R_U=16,\qquad
 \mathbb S_P r(P)^2=\operatorname{tr}(R_U^2)\le32.
$$

Both the upper-bound constants 2 and 32 can be achieved using the initial five computational basis vectors. Below, an even stronger operator inequality acting on the fifth exterior power is proved.

<a name="s192-02"></a>

### Projections at an odd number of positions

Take the unit vector $v\in V$, and apply it to the odd subset $T$ of the five tensor positions.

$$
E_T(v)=\mathbb S_P\langle v,Pv\rangle P^{\otimes T},
$$

Here, $T$ is an external identity operator, and the inner product is linear in the second variable. For odd $k=|T|$, it is denoted as a total difference relative to $k-1$ minus $x_1+x_j$; $P^{\otimes k}$ is transformed into $P\otimes I$ or $P^{\mathsf T}\otimes I$, corresponding to $k\equiv1,3\pmod4$. By the Pauli orthogonal expansion, $E_T(v)$ represents an orthogonal projection. The following three sums commute with the permutation of five positions, hence they can be restricted to $\Lambda^5V$.

$$
A=\sum_{|T|=1}E_T(v),\qquad
 B=\sum_{|T|=3}E_T(v),\qquad C=E_{\{1,2,3,4,5\}}(v).
$$

Here, $A$ occupies the projection $n_v$, as there is at most one position in the alternating tensor along $v$. We want to prove

$$
0\preceq A+B+C\preceq2I_{\Lambda^5 V}. \tag{V5.1}
$$

If $\Omega=u_1\wedge\cdots\wedge u_5$ is the unit wedge of a five-column frame, then

$\langle\Omega,(A+B+C)\Omega\rangle=\langle v,R_U v\rangle$. Indeed, the expectation of $(I+tP)^{\otimes5}$ on $\Omega$ is $\det(I+tA_P)$. Simply take the sum of odd-order coefficients. Thus, (V5.1) implies the required operator bound. The trace comes from $r(I)=16$, and the square sum arises from Pauli orthogonality.

<a name="s192-03"></a>

### Three positions on the Bell basis

For each Hermitian Pauli $Q$, let $|Q\rangle=D^{-1/2}\operatorname{vec}(Q)$ be defined, and the vectorization is carried out as the matrix element $Q_{ij}$ multiplied by $|i,j\rangle$. These vectors form an orthonormal basis. Let $P^{\mathsf T}=\sigma_P P$ and $PQP=\chi(P,Q)Q$ be such that $P\otimes P$ has an eigenvalue $\sigma_P\chi(P,Q)$ on $|Q\rangle$. At the antisymmetric pair positions, only the label $Q^{\mathsf T}=-Q$ appears, which is referred to as the antisymmetric label.

Relabel the first three positions according to

$$
z\otimes f\longmapsto\sum_Q f_Q |Q\rangle\otimes Qz
$$

using a unitary map, initially letting $Q$ run over all labels. Then $P^{\otimes3}$ becomes $P^{\mathsf T}\otimes I$. The projection onto the third exterior power commutes with these operators and $P^{\mathsf T}$ spans the full matrix algebra. Thus the third exterior power in this representation is exactly $V\otimes W$, where $W$ is supported on the antisymmetric labels. It follows that $E_{123}(v)$ acts on the third exterior power as $F_vF_v^\dagger$, where

$$
F_v f=\sum_Q f_Q |Q\rangle\otimes Q\bar v,\qquad f\in W.
$$

$F_v$ is an equivariant map, and for any two standard orthonormal bases $(e),(f_j)$ of $V,W$, all $F_e f_j$ form an orthonormal basis for $\Lambda^3V$. Let $a_u$ denote the inward contraction along $u$, that is, the adjoint of the left wedge multiplication $u$. By the last position contraction,

$$
a_u F_v f=\sqrt3\sum_Q f_Q(u^\dagger Q\bar v)|Q\rangle=-a_v F_u f. \tag{V5.2}
$$

Therefore $F_v f\in\Lambda^3v^\perp$.

<a name="s192-04"></a>

### Relations between projections

It is proved $BC=0$. Fix the first three positions as a ternary set and re-label them in the above manner. For the remaining two positions, use the antisymmetric Bell labels $Q$. At this point, $E_{123}(v)$ selects $\bar v$ in the first logical position, while $C$ selects $Qv$, due to $P^{\mathsf T}\sigma_P\chi(P,Q)=QPQ$. These are orthogonal, as indicated by $v^{\mathsf T}Qv=0$. The same applies to each ternary set, hence $BC=CB=0$.

Let $H=v^\perp$. On the fifth-order exterior power, $B$ is the sum of the three-body operator $F_vF_v^\dagger$ over all three-body positions. If $J(\alpha\otimes h)=\alpha\wedge h$ is the external multiplication map from $\Lambda^2V\otimes\Lambda^3V$ to $\Lambda^5V$, then

$$
B=J(I\otimes F_vF_v^\dagger)J^\dagger .
$$

No further combination coefficients are required here, since $J^\dagger$ expands the outer product of the unit coordinate five into ten signed terms with two-plus-three partitioning. Equivalently, the normalization factor when embedding into the tensor space in the first two and third positions is $1/\sqrt{10}$, which cancels out ten identical matrix elements in the summation. According to (V5.2), $B$ maintains two subspaces containing $v$ and excluding $v$, thus exchanging with $A$.

On $v\wedge\Lambda^4 H$, after removing the first $v$, $B$ becomes the sum of all three-term projections at the four remaining positions. This is also obtained via the exterior power formula, since the three-body image space lacks $v$. For two distinct projections, take the Bell label $Q$ at the two common positions. At this point, $Q\bar v$ is chosen for each projection at its unique positions, eliminating the alternating tensor. For each alternating four-tensor the images under the four projections are pairwise orthogonal. The restriction of their sum to this space is therefore idempotent. For the $A=1$ part we obtain $B\preceq I$.

<a name="s192-05"></a>

### The part without $v$

On $\Lambda^5H$, there is $B=TT^\dagger$, where

$$
T:\Lambda^2H\otimes W\longrightarrow\Lambda^5H,\qquad
 T(\alpha\otimes f)=\alpha\wedge F_v f .
$$

The required $\|T\|^2\le2$ corresponds to Theorem 19 in Appendix C.2 of version two of Sierant’s preprint, equations (183)–(184). The proof is provided in C.6, propositions 4 and 5 [R223](references.md#r223). This theorem applies to $D=2^n,n\ge2$ and any complex unit vector, where the original mapping uses an unnormalized inner contraction, with an upper bound of $2q$ and $q=4/D$. Following the idea of the anti-expansion and exchange operators in this paper, we directly prove the normalized estimate in the above Bell representation.

Choose an orthonormal basis $(r_a)$ of $H$, and write the input as

$\Psi=\sum_{a<b}r_a\wedge r_b\otimes f_{ab}$, extend to $f_{ba}=-f_{ab}$, $f_{aa}=0$. Let $h_{ab}=F_v f_{ab}$, $a_b=a_{r_b}$. If $\alpha=r_a\wedge r_b$, $a<b$, write $a_\alpha=a_b a_a$, and denote $h_{ab}$ as $h_\alpha$.

$T\Psi=\tfrac12\sum_{a,b}a_a^\dagger a_b^\dagger h_{ab}$ and $a_b a_c^\dagger+a_c^\dagger a_b=\delta_{bc}I$, obtained

$$
\|T\Psi\|^2=\|\Psi\|^2
 -\sum_{a,b,c}\langle a_b h_{ac},a_c h_{ab}\rangle
 +\sum_{\alpha,\beta}\langle a_\beta h_\alpha,a_\alpha h_\beta\rangle . \tag{V5.3}
$$

Specifically, when expanding $a_b a_a a_c^\dagger a_d^\dagger$, the double Kronecker term is $\delta_{ac}\delta_{bd}-\delta_{ad}\delta_{bc}$. The four single Kronecker terms are combined into intermediate terms via the antisymmetry of $h$. Finally, $a_c^\dagger a_d^\dagger a_b a_a$ combines to form the last term on the disordered edge.

Let $\kappa_{bQ}=r_b^\dagger Q\bar v$. By (V5.2), the subtracted sum equals

$$
3\sum_{a,Q}\left|\sum_b\overline{\kappa_{bQ}}\,(f_{ab})_Q\right|^2\ge0 .
$$

To estimate the last term, use orthonormal bases $(e)$ and $(f_j)$ of $V$ and $W$, respectively. For each coordinate edge $\alpha$ and each $e,j$, denote it as

$$
w_{\alpha,e,j}=\langle e,a_\alpha F_v f_j\rangle
 =\langle\alpha,a_e F_v f_j\rangle=-\langle v\wedge\alpha,F_e f_j\rangle .
$$

Because $F_e f_j$ is the orthonormal basis of the entire third exterior power, the mapping

$L\alpha=\sum_{e,j}\overline{w_{\alpha,e,j}}\,e\otimes f_j$ is an equivariant map. Expand $h_\alpha$ according to $F_v f_j$. The last term in (V5.3) is exactly

$$
\big\langle (L\otimes I_W)\Psi,\
 (I_V\otimes\operatorname{Swap}_{W,W})(L\otimes I_W)\Psi\big\rangle
 \le \|\Psi\|^2.
$$

This proves $\|T\|^2\le2$.

Up to here $A+B\preceq2I$, and $A$ and $B$ are exchanged. Decomposed according to $\operatorname{ran}B\oplus\ker B$, on the former there is $C=0$, and on the latter there is $A+C$, which is the sum of two self-adjoint projections with a norm at most 2. Neither of them requires to be orthogonal to the other. This proves (V5.1) and the boundedness of the five operators.

<a name="s193"></a>

## 193. Large thresholds for five nonzero eigenvalues

<a name="s193-00"></a>

Let $X=U\operatorname{diag}(t_1,\ldots,t_5)U^\dagger$ and $t_i$ be non-zero real numbers, and $L=\sum_i|t_i|$ and $b=\min_i|t_i|$. Regardless of the signs of each term, there exists a sharp boundary

$$
\mathbb S_P \bigl(|\operatorname{tr}(XP)|-s\bigr)_+^2
 \le\frac18 (L-s)_+^2,\qquad s\ge L-2b. \tag{V5.4}
$$

First consider $t_i>0$. Fix $P$ and take a probability in the five-dimensional symbol cube.

$$
\nu(\varepsilon)=2^{-5}\det(I+\operatorname{diag}(\varepsilon)A_P).
$$

This is a real non-negative number. Indeed, $A_P$ is a Hermitian contraction, and the leading principal minor of the determinant is a real number. Substituting $A_P$ with $\tau A_P$ does not make $0\le\tau<1$ zero, and it equals 1 at 0. The average of the signs yields a total probability of 1, and the first-order sign moment gives $\mathbb E_\nu\varepsilon_i=(A_P)_{ii}$. Except for the two points where both signs are positive and negative, $|\sum_i t_i\varepsilon_i|\le L-2b$ is... Take $L-2b\le s<L$. Change the value $L,-L$ to $s,-s$ at both endpoints, and leave the rest unchanged. Thus, we obtain

$$
(|\operatorname{tr}(XP)|-s)_+
 \le (L-s)|\nu(+,\ldots,+)-\nu(-,\ldots,-)|
 = (L-s)|r(P)|/16 .
$$

After squaring and using the joint upper bound, we obtain (V5.4). $s\ge L$ implies that both sides are zero.

If $\sigma_i=\operatorname{sgn}(t_i)$ contains a negative sign, the same argument is truncated at two points in $\sigma,-\sigma$, and $r(P)$ becomes

$$
r_\sigma(P)=\sum_{|J|\ {\rm odd}}\Big(\prod_{i\in J}\sigma_i\Big)\det A_P[J,J].
$$

Let $S_J=\mathbb S_P\det A_P[J,J]P$. It is semidefinite for every odd-element set, because the expectation over any unit vector $v$ is the expectation of the corresponding outer product over the projection $E_J(v)$. Thus $\operatorname{tr}(S_JS_K)\ge0$, due to Pauli orthogonality,

$$
\mathbb S_P r_\sigma(P)^2\le\sum_{J,K\ {\rm odd}}\operatorname{tr}(S_JS_K)
 =\operatorname{tr}(R_U^2)\le32 .
$$

This gives the same boundary.

Among the five symbols, four must have a positive product. Only one symbol equal to the product of five needs to be removed. These four eigenvalues are assigned to the calculation label $0,1,2,3$, while the remaining one is assigned to 4. There are no non-zero displacements with diagonal elements. When the displacement is zero, exactly $D/8$ characters on these five labels take the value $\pm\sigma$. In fact, the overall symbol can be multiplied first to make 0 positive, and the label $1,2,4$ identifies the characters on the three-dimensional subspace, while the value at 3 is ensured by the product of four symbols. The weights and modulo of the remaining characters are at most $L-2b$, so each allowed $s$ takes equal value. This also proves that the square sum of the joint upper bound constant 32 can be achieved. When the modulo is equal, the threshold range is $s\ge3|t_1|$, which only covers the high-threshold part of the five-column truncation comparison.

<a name="s194"></a>

## 194. Four equal moduli among five eigenvalues

<a name="s194-01"></a>

### Theorem 24.3

In $D=2^n\ge8$, let $X$ be a Hermitian matrix. Except for zero eigenvalues, the absolute values of its eigenvalues follow the ratios $(1,1,1,1,t)$ and $0\le t\le1$. The proportionality factor in the following equation is 1. For any real number $p\ge8$,

$$
\mathbb S_P|\operatorname{tr}(XP)|^p\le
 \frac{(4+t)^p+(4-t)^p+6t^p}{8}. \tag{V10}
$$

When the product of the signs of the four unit modulus eigenvalues is positive, it can be attained on the right-hand side. Therefore, a precise maximum value is given for the semidefinite spectrum. In the case of congruent moduli $t=1$, any sign is allowed by the four-sign selection method in [Section 193](proof.md#s193). This theorem is a conclusion for a single register.

<a name="s194-02"></a>

### The five coefficients after truncation

Let $z\ge0$, $\ell_j\in\{4+t,4-t,2+t,2-t,t\}$ be arranged in the order listed, $u_j=(\ell_j-z)_+$. On the five independent symbols,

$$
y=\varepsilon_1+\cdots+\varepsilon_4+t\varepsilon_5,\qquad
 f_z(y)=\operatorname{sgn}(y)(|y|-z)_+
$$

In the Walsh expansion, only odd-order terms exist. Grouped by single points $i\le4$, single point 5, front ternary type (without 5), rear ternary type (with 5), and all five points. Each group contains a single coefficient, denoted as $A,B,C,D_0,E$. The sum of the number of negative signs among the first four symbols gives

$$
16\begin{pmatrix} A\\B\\C\\D_0\\E\end{pmatrix}
 =
 \begin{pmatrix}
 1&1&2&2&0\\
 1&-1&4&-4&6\\
 1&1&-2&-2&0\\
 1&-1&0&0&-2\\
 1&-1&-4&4&6
 \end{pmatrix}u . \tag{V11}
$$

By substituting point by point in $z=0,t,2-t,2+t,4-t,4+t$ and performing linear interpolation, we obtain

$$
A\ge B\ge D_0\ge0,\qquad A\ge C\ge D_0\ge E .
$$

When $t>0$ and $E$ become non-positive in $z=2+t/2$, and eventually become zero.

$[FG]$ denotes integration with respect to $\tfrac12p(p-1)(p-2)z^{p-3}\,dz$. The integrals of the products of the above five coefficients pairwise are non-negative, and this is $[2BE-E^2]\ge0$. It suffices to prove $[LE]\ge0$, where $L=A,B,C,D_0,2B-E$ is non-negative at each point. Based on the sign change order, only $p=8$ needs to be checked, as increasing the exponent is equivalent to multiplying by a non-negative weight that increases with $z$. For $\ell\ge m\ge0$,

$$
[(\ell-z)_+(m-z)_+]=m^{p-1}\big(m+\tfrac p2(\ell-m)\big).
$$

Hence, (V11) gives the coefficient table for $256[LE]$ when $p=8$ is applied, with column numbers corresponding to the multiplicity of $t$, and all constant terms are zero.

| $L$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $A$ | 184320 | 0 | 50176 | 0 | 8960 | 0 | 1152 | −108 |
| $B$ | 0 | 344064 | −114688 | 0 | 28672 | −16128 | 2688 | −108 |
| $C$ | 208896 | 0 | 64512 | 0 | 5376 | 0 | 384 | 36 |
| $D_0$ | 0 | 430080 | −229376 | 107520 | −28672 | 0 | −384 | 36 |
| $2B-E$ | 0 | 172032 | 114688 | −215040 | 143360 | −48384 | 8832 | −108 |

The part and the whole on the left side of each row are non-negative, hence they are indeed non-negative on $[0,1]$.

<a name="s194-03"></a>

### A quadratic form bound from the joint operator estimate

Following $S_J$ in [Section 193](proof.md#s193), let $G_{IJ}=\operatorname{tr}(S_I S_J)$ and the odd-element set $I,J$ traverse five points. Each $S_I$ is semidefinite and has trace 1, hence $G$ is non-negative term by term. As in [Section 192](proof.md#s192)

$$
\sum_JG_{IJ}=\operatorname{tr}(S_I R_U)\le2.
$$

Let $a_I(z)$ be the corresponding coefficient in (V11). The distribution $\nu$ in [Section 193](proof.md#s193) satisfies $\mathbb E_\nu\prod_{i\in I}\varepsilon_i=\det A_P[I,I]$. Due to $|y-f_z(y)|\le z$, taking this expectation yields $(|\operatorname{tr}(XP)|-z)_+$ is at most the modulus of the corresponding signed truncated expectation. Squaring $\mathbb S_P$ and integrating it, using the truncated square integral formula in [Section 171](proof.md#s171), gives

$$
\mathbb S_P|\operatorname{tr}(XP)|^p\le
 \sum_{I,J}G_{IJ}[a_Ia_J].
$$

If $X$ contains negative eigenvalues, each term in the original expansion has an additional sign product. The just-proven nonnegativity of the integral allows these signs to be removed simultaneously.

Let $m_i$ be the expectation of the wedge of the four columns after removing $i$ on the operator $(D/4)J|_{\Lambda^4}$ at row 170. Let $m=m_5,\ n=\sum_{i\le4}m_i,\ M=m+n\le1$ be the last step, which is the bound on the five-dimensional subspace. $G$ between distinct points is the identity matrix. According to the exterior power formula in [Section 170](proof.md#s170), $G$ for the singleton $j$ and the triple set $I$ is zero at $j\in I$, otherwise it equals $m_i$, where $i$ is the unique element not present in $\{j\}\cup I$. Also, let $g_j=G_{\{j\},[5]}$, $g=\sum_{j\le4}g_j$, and $h=g_5$ be defined. For $S_{[5]}$, use the trace boundary, and for the singleton, use the row and boundary, resulting in

$$
g+h\le1,\quad g_j\le1-M+m_j,\qquad g\le4(1-M)+n .
$$

For parts where both ends are not single points, use $2a_Ia_J\le a_I^2+a_J^2$, and then substitute into the row and column bounds. $L(X,Y)=2XY-Y^2$ denotes the scalar form, where the upper bound for the pointwise quadratic form is

$$
\begin{split}
 &4A^2+B^2+2(4C^2+6D_0^2+E^2)\\
 &\quad+4mL(A,C)+n\big(L(B,C)+3L(A,D_0)\big)
       +gL(A,E)+hL(B,E). \tag{V12}
 \end{split}
$$

<a name="s194-04"></a>

### Comparison and Equivalence Conditions

We prove that after integration, $(m,n,g,h)$ can be replaced by $(1,0,0,1)$. From $[L(B,E)]\ge0$, the final two relative increments are at most $g[2(A-B)E]$. For the first ternary type, there exists a pointwise relationship.

$$
\begin{aligned}
 L(A,C)&\ge\max\{0,2(A-B)E\},\\
 4L(A,C)-L(B,C)-3L(A,D_0)&\ge\max\{0,2(A-B)E\}.
 \end{aligned}
$$

The first formula uses $E\le B$ and $E\le C\le A$ in $E>0$, thus $2(A-B)E\le L(A,E)\le L(A,C)$. The left-hand side of the second formula is exactly $2(A-B)C+3(C-D_0)(2A-C-D_0)$. Therefore, the losses of the first two terms are at least $(4(1-M)+n)[\max\{0,2(A-B)E\}]$, which is sufficient to cover the increment.

When the five positive numbers are arranged in order at $0,1,2,3,4$, each $S_I$ is the single-point projection of the XOR of the points labeled $I$. Each XOR value corresponds to exactly two odd element sets, and the pairing rule is the symmetric difference with the first four points. The pairings that involve neither endpoint are only related to two identical $D_0$. Hence, (V12) is equal, and the parameters are precisely the chosen reference. At zero translation, the sign distribution is concentrated at a single point. For non-zero translations, all odd-order principal submatrices are zero, so the truncation also equals the point value. Finally, the eight characters at zero translation yield (V10). If the product of the first four symbols is positive, the characters and the overall negation can be absorbed, and the maximum value remains unchanged. $\square$

<a name="s195"></a>

## 195. High-rank binary spectra with auxiliary registers

<a name="s195-01"></a>

### Theorem 24.4

Let $q=2^j$, $D=4q$ and $0\le b\le10^{-9}$. On any two qubit registers of dimensions at least $D$, take the positive Schmidt amplitudes to be $3q$ copies of $1/\sqrt N$ and $q$ copies of $(1-b)/\sqrt N$, where $N=D-b(2-b)q$. Then all integers $\alpha\ge2$ are simultaneously globally optimal with respect to the ordered computational basis, and the exact values are provided in [Section 178](proof.md#s178) (U11). Here, $10^{-9}$ is merely a sufficient constant.

<a name="s195-02"></a>

### Symmetrization and Parameters

In this and the next section, $F_\alpha$ is abbreviated as $F$. The following $b>0$ refers to the stable case otherwise. Put $m=2\alpha$ and define

$$
a=\sqrt{q/N},\quad c=(1-b)a,\quad
 u=(a,a,a,c),\quad \beta=(a-c)^2.
$$

By (U11), $F_{\rm CB}\ge[1+3(1-\beta)^m]/4$, and $\beta\le10^{-18}$. Zero-padding is applied to the short register, and the new dimensions on both sides are denoted as $R$ and $G=R^2$. The pairing reduction in [Section 163](proof.md#s163) only requires proving the upper bound when the coefficient matrix is a semidefinite matrix $M$. Thus, $\operatorname{tr}M^2=1$ and $\|M\|=1/\sqrt N$. Only the pairing states of $F(\psi)\ge F_{\rm CB}$ are considered.

<a name="s195-03"></a>

### Near-stable groups

Take the threshold $\epsilon\le 3\cdot10^{-5}$.

We have $S=\{P:|\langle P\rangle|>1-\epsilon\}$. Set $|S|>G/8$ and let $H$ denote the commuting group it generates modulo phases, with $g=|H|/G\in\{1/4,1/2,1\}$. By the shortest-path argument of [Section 161](proof.md#s161) every group element is a sum of fewer than 24 terms. Thus the largest probability $1-e$ in the joint eigenmeasurement satisfies $e\le48\epsilon$. Write $\psi_0$ for the unnormalized projection onto that principal subspace. The moment contribution associated with $H$ satisfies

$$
F_H\le \frac g2 [1+(1-2e)^m].
 \tag{A}
$$

In fact, after fixing the principal mass, the distribution of the average power with respect to the remaining mass is convex. Thus, it can be entirely placed on another characteristic. The ratio of the two characteristics on exactly half of the elements is $-1$. If $H$ is trivial, then $e=0$. The external contribution of the group is at most $(1-\epsilon)^{m-2}$, as derived by Parseval. We will use

$$
1-(1-2e)^m\ge(1-\exp(-2))\min(me,1)\ge\tfrac45\min(me,1)
$$

According to [Section 160](proof.md#s160) of the standard form, the projection vector has a $B$-dimensional Bell factor, $d$ shared label bits, and $v,w$ free bits on each side. Thus, $g=2^{-d-v-w}$. The projection rank is at most $B\,2^{d+\min(v,w)}$, and the multiplicity of each positive singular value is a multiple of $B$. Due to $e<0.002$, its upper bound on rank cannot be less than $D$. Otherwise, at most $D/2$, which contradicts the tail square sum of the original singular value. Therefore, $B\ge Dg$. As long as $B\ge2q$, the projection error satisfies

$$
e\ge\beta/2. \tag{B}
$$

This is because the projection spectrum is equal for each $2q$ term in a non-increasing order (with zero padding), and the last $2q$ positive terms of the original spectrum are at a distance of $\beta/2$ from the square of the constant vector. Here and below, the Hoffman–Wielandt type inequality for ordered singular values will be used.

<a name="s195-04"></a>

### Auxiliary bit elimination in full group cases

Assume $g=1$ and

$$
\begin{cases}
 e\le48\cdot10^{-12},& m\le10^9,\\
 me\le1\,440\,000,&m>10^9.
 \end{cases}
 \tag{C}
$$

At this point, the projection is a single stabilizer direction. The Bell dimension of this direction can only be $D$, since the inner product of amplitudes of $B\ge2D$ and $\psi$ is at most $\sqrt{D/B}$. Assume that the left and right support projections of the coefficient matrix in this direction are $P,Q$, both being stabilizer codes of dimension $D$. Since $M$ is positive semidefinite,

$\operatorname{tr}((P+Q)M^2)\ge2(1-e)$. Distinct codes satisfy $\operatorname{tr}PQ\le D/2$. Indeed, expand the projections as averages over the stabilizer groups. If the signs disagree on common labels, the trace vanishes. When they agree, a proper intersection has at most half the size. Thus

$$
2(1-e)\le\sqrt{\operatorname{tr}[(P+Q)^2]\operatorname{tr}M^4}
 \le\sqrt{3D/N},
$$

Contradiction. Therefore $P=Q$, it can be transformed into a fixed auxiliary zero position using a pair of conjugate local Clifford operators, without altering semipositivity.

Write $X=PMP$ as a matrix within the $D$-dimensional support, $\delta=1-\operatorname{tr}X^2\le e$. Its ordered eigenvalues are $\nu_i\le\mu_i$, where $\mu_i$ is the original spectrum. Keeping the eigenvectors, the eigenvalues of $X$ are increased to $\mu_i$ to obtain $Y$. Let

$$
t_{xy}=\operatorname{tr}(XW_x XW_y),\quad
 T_{xy}=\operatorname{tr}(YW_x YW_y).
$$

All the following $W_x,W_y$ are in the $D$-dimensional logic system, and the second side uses the transposed Pauli notation. Since

$\sum(\mu_i-\nu_i)\le\delta\sqrt N/(1-b)$, with $|t_{xy}-T_{xy}|\le 3\delta$. The diagonal terms also satisfy

$$
t_{xx}+\delta\le T_{xx}+3b\delta,\qquad
 1-\beta\le T_{xx}\le1,\qquad |T_{xy}|\le 2b\quad(x\ne y).
 \tag{D}
$$

The first formula uses the same expressions for $1-T_{xx}=\frac12\sum_{ij}(\mu_i-\mu_j)^2|(W_x)_{ij}|^2$ and $1-\delta-t_{xx}$. When subtracting, the difference between each pair of squared differences is at most

$2(b/\sqrt N)(\mu_i-\nu_i+\mu_j-\nu_j)$, this is the tangent boundary of the square function at $\mu_i-\mu_j$. The latter two formulas refer to the diagonal deficit and non-diagonal upper bound in [Section 178](proof.md#s178), divided by $N$.

For the Pauli matrix that does not flip the auxiliary bit, with $x,y$ fixed, the auxiliary $Z$ frequencies on both sides are uniformly averaged. Its expectation is $t_{xy}+r$, where $|r|\le\delta$ and $\mathbb E r=0$ also participate. The first equation arises because the residual state is separated from the main code by these operators, while the second equation arises because the averaging of auxiliary frequencies exactly corresponds to the projection of the main code. The normalized weight of all non-flipping terms is thus denoted by $D^{-2}\sum_{x,y}\mathbb E$. The remaining terms are bounded by the inverse exchange boundary of auxiliary zero positions, with an expectation modulo at most $2\sqrt\delta$, and a normalized square sum at most $2\delta$ (the non-flipping terms contribute at least $(1-\delta)^2$). Their $m$ th contribution is at most $8\delta^2$.

Let $z=m\delta$. The total increment of the non-diagonal terms in the unrotated part is at most $Y$.

$$
8z(2b+4\delta)^{m-3}.
$$

Indeed, the power differences per term are at most $4z(2b+4\delta)^{m-3}(|t_{xy}+r|^2+|T_{xy}|^2)$, and Parseval is applied twice. The diagonal terms are bounded by the chord boundary in $r$ and (D).

$$
\mathbb E|t_{xx}+r|^m
 \le \tfrac12[(t_{xx}+\delta)^m+(t_{xx}-\delta)^m]
 \le T_{xx}^m[1-\tfrac25\min(z,1)]+4bz .
$$

In the second step, first replace the two bases with $T_{xx}$ and $T_{xx}-2\delta$. Then, from (D), obtain $3bm\delta$, since both the original and target bases are within $[0,1]$. Finally, use $T_{xx}-2\delta\le T_{xx}(1-2\delta)$.

Under (C), $8\delta^2+8z(2b+4\delta)^{m-3}+4bz\le 0.01\min(z,1)$. For small $m$, directly use $\delta\le48\cdot10^{-12}$ and $z\le0.048$. For large $m$, use $\delta\le0.00144$, $2b+4\delta<0.006$, and $z\le1\,440\,000$. Moreover, the non-diagonal total contribution of $Y$ is at most $(2b)^{m-2}$. Therefore, if $D^{-2}\sum_x T_{xx}^m<1/8$, then $F(\psi)<1/4$. Otherwise, the diagonal loss exceeds the above increment, yielding $F(\psi)\le F(Y)\le F_{\rm CB}$. The final step is exactly [Section 178](proof.md#s178). Thus, the full group case under (C) is proven.

<a name="s195-05"></a>

### Two-level threshold

Take $\epsilon=10^{-12}$ for $m\le10^9$.

$$
1-F(\psi)\ge(1-|S|/G)\big[1-(1-\epsilon)^{m-2}\big],\qquad
 1-F_{\rm CB}\le m\beta ,
$$

Obtain $|S|>G/2$, since the square brackets are at least $(m-2)\epsilon/2$. Therefore $g=1$ satisfies (C).

For $m>10^9$, first take $\epsilon=100/m$. The set $S$ contributes at most $\exp(-99)$, hence $|S|>G/8$, $me\le4800$. The complete group has been proved. As for $g=1/2$, from (B) we obtain $m\beta\le9600$. Increasing the threshold to $30000/m$ still satisfies $g'\ge1/2$, $me'\le1\,440\,000$ for the new group. If $g'=1/2$, then from (A) and (B) we get

$$
F(\psi)\le [1+(1-\beta)^m]/4+\exp(-29999)<F_{\rm CB},
$$

Because $(1-\beta)^m\ge\exp(-2m\beta)\ge\exp(-19200)$. Therefore, it can only be a full group that satisfies (C).

<a name="s195-06"></a>

### Quarter group

Finally, let the first major threshold be denoted as $g=1/4$. From (A) and the group environment,

$$
\tfrac1{10}\min(me,1)+\tfrac34(1-\beta)^m\le\exp(-99).
$$

Thus $me<10^{-40}$, $m\beta>45$, $e<10^{-40}\beta$. From (B), $B=q$, and further $d=2,v=w=0$. The projection state is the product of a fixed factor, $q$-dimensional Bell pairs, and four common labels' amplitudes. Let the ordered module of the last four amplitudes be $s=(s_1,s_2,s_3,s_4)$, then $\|s-u\|_2^2\le e$. The projection is the average of a signed local unitary tensor product on $H$, so the nuclear norm does not increase, $\sum s_i\le\sum u_i$. Write $r_i=a-s_i$ ( $1\le i\le3$), $r=\sum_{i=1}^3 r_i$, $h=s_4-c$. The operator norm cannot increase either, so each $r_i\ge0$, and $r\ge h$. Thus

$$
2[(a-c)r+c(r-h)]=e+\|s-u\|_2^2\le 2e,\qquad
 \|s-u\|_1\le 4e/\sqrt\beta.
$$

Terms that anticommute with some element of $H$ sum up to at most $8e^2$, similar to the auxiliary bit flip terms. The expected modulus on the centralizer differs from the projection state by at most $e$. After removing $H$ from the centralizer, the total normalized count is less than $4$. The expected modulus of the projection state here is at most $1-\beta/2$. In fact, after removing the fixed factor, only the four-label related states need to be checked. Different left and right translations yield zero. The same non-zero translation $x$ yields at most

$$
B_x(s)=\sum_i s_i s_{i+x}
 =1-e-\sum_{\{i,j\}:j=i+x}(s_i-s_j)^2 ,
$$

The last sum counts each unordered pair once. Compared with $B_x(u)=1-\beta$, the change in the pairwise squared difference is at most $(2\sqrt\beta+2\sqrt e)\|s-u\|_1\le 10e$. The non-trivial character values under zero translation are at most $2b+2\sqrt e$, as derived from the comparison with the two-norm of $u$. Label ordering is irrelevant, and any permutation of four points is affine. Therefore, the total contribution of the original state at this point is at most the sum of the contribution of the projected state and $4me(1-\beta/3)^{m-1}$.

In the projected state, the expectation of any Pauli outside the centralizer vanishes. By phase removal in [Section 159](proof.md#s159), the contribution of the projected state on the centralizer after removing $H$ is at most the contribution corresponding to $\mathrm{CB}_s$, since the modulus values on $H$ are all $1-e$. When $s$ is replaced by $u$, the preceding estimate bounds the change for the trivial character at any nonzero translation by $11e$. The remaining non-trivial characters, regardless of translation, have a modulus value at $u$ at most $2b$, a change amount at most $2\|s-u\|_2\le 2\sqrt e$, and at most $2\|s-u\|_1\le8e/\sqrt\beta$. Due to $\sqrt\beta\ge b/2$, the total error caused by these comparisons is at most

$$
44me(1-\beta/2)^{m-1}+64me(3b)^{m-1}/b .
$$

The sum of the above non-primary group errors $8e^2$ and $4me(1-\beta/3)^{m-1}$ is less than $me/10$ (when $e>0$), as known from $m\beta>45,\ m>10^9$. The loss of the primary group relative to $\mathrm{CB}_u$ is at least (A) $me/10$. If $e=0$ occurs, then all errors are zero. This completes the proof. $\square$

<a name="s196"></a>

## 196. Removal of ancillary qubits at dyadic multiples

<a name="s196-01"></a>

### Theorem 24.5

Let $D=Lq$, $L\ge4$ and $q$ be powers of two. The amplitude in the previous section becomes $D-q$ term, $1/\sqrt N$ and $q$ terms, and $(1-b)/\sqrt N$, $N=D-b(2-b)q$. If

$$
0\le b\le10^{-13}L^{-8},
$$

Then, when the dimensions on both sides are arbitrary and each is at least $D$, the sorting calculation basis still achieves the global optimal value (U11) for all integers $\alpha\ge2$. In the previous section, a larger parameter range was considered at $L=4$. This section presents all the steps that need to be modified in the proof.

Let $f=1/L$, $a=\sqrt{q/N}$, $c=(1-b)a$, $\beta=(a-c)^2$, and $u=(a,\ldots,a,c)$ be a total of $L$ items. Let $b>0$ be defined. The benchmark satisfies

$$
F_{\rm CB}\ge f+(1-f)(1-\beta)^m .
$$

We still adopt the positive semidefinite pairing strategy and the same near-stable group $H$. As long as $|S|>G/(2L)$, then $g\ge f$. The short-circuit length is less than $6L$, $e\le12L\epsilon$. Equation (A) remains unchanged. All of the following involve $e<0.002$, thus $Dg\le B\le D$ still holds, and $B$ divides $D$. Here, when $B>D$, the maximum singular value of any unit vector in the projection space is at most $1/\sqrt{B}$, and the norm of the original inner product is at most $\sqrt{D/B}$, so it cannot occur. As long as $g>f$ or $B>q$, (B) still holds.

<a name="s196-02"></a>

### Threshold and full group

When $m\le10^{12}L^6$, take $\epsilon=10^{-16}L^{-7}$. By the small-step estimate from the previous section, $|S|>G/2$. Thus, $g=1$ and $e\le12\cdot10^{-16}L^{-6}$. When $m>10^{12}L^6$, first take $\epsilon=100L/m$. From $S$ with an external contribution of at most $\exp(-99L)$, we get $g\ge f$ and $me\le1200L^2$. Later, the threshold will be increased to $10000L^2/m$, at that time $me\le120000L^3$.

Any of the above complete groups follow the proof in the previous section. (D) and all item-by-item estimates remain unchanged. Specifically, the auxiliary bit loss $\delta\le e$, $z=m\delta$ now exists.

$$
8\delta^2+8z(2b+4\delta)^{m-3}+4bz\le \frac{0.01}{L}\min(z,1).
$$

Small steps are denoted by $z\le0.0012$, while large steps are denoted by $\delta\le 1.2\cdot10^{-7} L^{-3}$, $z\le120000 L^3$, and $2b+4\delta<10^{-6}L^{-3}$. If $\sum_x T_{xx}^m/D^2<f/2$, then the total moment is less than $f$. Otherwise, the diagonal loss is at least $f\min(z,1)/5$, and the ancillary qubits are eliminated.

<a name="s196-03"></a>

### Minimum group

When the first-order threshold is reached $g=f$, as derived from (A).

$$
\tfrac25 f\min(me,1)+(1-f)(1-\beta)^m\le\exp(-99L).
$$

Thus $me\le3L\exp(-99L)$, $m\beta>40L$, $e<10^{-40}\beta$ still force $B=q,\ v=w=0,\ 2^d=L$. Replace $r$ in the previous section with the sum of $L-1$ non-negative deficits, $h=s_L-c$, to obtain $\|s-u\|_1\le4e/\sqrt\beta$. For the upper bound on the expectation modulus of the projection state, simply shift the labels so that the minimal term appears at the end, since all other terms are equal, $u$. Every nonzero translation still pairs unequal reference amplitudes only once, so $B_x(u)=1-\beta$ and $|B_x(s)-B_x(u)|\le11e$ remain valid. For the centralizer moments apply the phase removal and simultaneous ordering of [Section 159](proof.md#s159). The ordering preserves the designated common-label stabilizer group. Nontrivial characters at $u$ are bounded by $2b$ and at $s$ by $3b$, with change at most $8\sqrt L e/b$. The centered sub-normalized count equals $L$, hence the total error of the non-primary group is at most

$$
8e^2+ L me\big[(1-\beta/3)^{m-1}
 +11(1-\beta/2)^{m-1}+8\sqrt L (3b)^{m-1}/b\big]
 \le \tfrac1{10} fme .
$$

Here, $m\beta>40L$ and $m>10^{12}L^6$ are used. Therefore, the conclusion still follows from (A).

<a name="s196-04"></a>

### The intermediate subgroup

If the first large threshold is reached $f<g<1$, then (B) gives $m\beta\le2400L^2$. When the threshold is increased to $10000L^2/m$, the new group data is denoted as $H,g,B,e$. If the new group is a complete group, this has been proven. Otherwise

$$
f<g\le\tfrac12,\quad
 \tfrac14<m\beta\le2400 L^2,\quad
 e\le480000 L^3\beta .
 \tag{E}
$$

The lower bound is obtained from $F_{\rm CB}\ge1-m\beta$ and at most $\exp(-9999L^2)$ outside the group. Let $r=g/f$ be a square of at least 2. The new group is arranged in a non-increasing order of its characteristic probabilities as $p_j$, with the principal exponent being 1. Proof

$$
\sum_{j=1}^k p_j\le1-(1-k/r)\beta+2\cdot10^7 L^5 b\beta
 \qquad (1\le k<r).
 \tag{F}
$$

Let $M=(P-bQ)/\sqrt N$ and $P,Q$ be orthogonal projections of rank $D,q$, with $Q\preceq P$. In the principal eigenspace the singular values of the coefficient matrix have multiplicities divisible by $B$. For the coefficient matrix of $\sqrt N\psi_0$ a nearest rank-$D$ partial isometry $U$ in Frobenius norm can be chosen in the same eigenspace. Indeed, select all the $D/B$ largest singular values on the free matrix of the canonical form over the common label blocks, set them to 1, and the rest to 0, then tensor $I_B$. If the positive singular values are insufficient, fill the corresponding blocks with zero singular directions, as the maximum rank of this space is at least $D$. By the singular value trace inequality, this constitutes a nearest point. Comparing with $P$ using the triangle inequality,

$$
\|U-P\|_2\le2(\sqrt{Ne}+b\sqrt q)\le2000L^2 b\sqrt q ,
$$

Here, the subscript $2,1,\infty$ represents Frobenius, kernel, and operator norm, respectively. Write $E=UU^\dagger$ to define a real linear contraction.

$$
\mathcal R(X)=\operatorname{Re}(EXU^\dagger),\qquad
 \operatorname{Re}Y=(Y+Y^\dagger)/2.
$$

The action of group elements allows the fixation of $X\mapsto A_h X B_h^\dagger$ on $U$. Thus $A_h$ remains fixed on $E$, and $\mathcal R$ sends the original character space onto a conjugate character space by $A_h$ on $E$. Let $\Pi_j$ be the orthogonal projection of the latter, which equals the signed conjugate average. Hence it is an operator norm contraction. If $Z$ is supported on $E$ and belongs to this subspace, $ZU$ lies in the original corresponding eigenspace, and has the same non-zero singular values as $Z$. All non-empty eigenspaces can be obtained from the principal space via Pauli translations, thus the conclusion on the number of singular value repetitions applies to all of them. Therefore $\|Z\|_\infty\le\|Z\|_2/\sqrt B$. By duality,

$$
Q_E=EQE,\qquad
 \|\Pi_j Q_E\|_2\le q/\sqrt B,\qquad
 \|Q_E\|_2^2\ge q-8\cdot10^6L^4 b^2 q .
$$

The final form is denoted by $q-\operatorname{tr}Q_E^2\le2\operatorname{tr}Q(I-E)\le2\|P-U\|_2^2$.

The residual term of $\mathcal R(P-bQ)=E-bQ_E+\Delta$ also needs to be estimated. Since

$E-\operatorname{Re}(EPU^\dagger)\succeq0$, its trace is $\|U-P\|_2^2/2$. And

$$
\|EQU^\dagger-EQE\|_1
 =\|EQ(U^\dagger-P)E\|_1\le\sqrt q\|U-P\|_2 .
$$

Thus $\|\Delta\|_1\le3\cdot10^6 L^4 b^2q$. Let $\Pi=\sum_{j\le k}\Pi_j$, then $(I-\Pi)E=0$. Let $W=(I-\Pi)Q_E$, and there is $\|W\|_\infty\le k+1$. Here, use $U^\dagger=U^\dagger E$ and $QP=Q$. By the interleaving property, contraction property, and kernel norm pairing,

$$
\begin{aligned}
 N\Big(1-\sum_{j\le k}p_j\Big)
 &\ge\|(I-\Pi)\mathcal R(P-bQ)\|_2^2\\
 &\ge b^2\|W\|_2^2-2b(k+1)\|\Delta\|_1\\
 &\ge b^2q\big(1-kq/B-2\cdot10^7 L^5 b\big).
 \end{aligned}
$$

From $B\ge Dg=rq$, we obtain (F).

<a name="s196-05"></a>

### Returning from probability order to group moments

Let $t=\beta/r-2\cdot10^7L^5 b\beta>0$. From (F), $p$ is

$(1-(r-1)t,t,\ldots,t,0,\ldots)$ Majorization, in which $t$ occurs $r-1$ times. The normalized group moment is the $p$ th power average of the Walsh transform of $m$, multiplied by $g$. It is convex with respect to $p$. Therefore, only an upper bound needs to be taken over any permutation of this vector. Each permutation is a mixture of single-point masses and $r$ points with a uniform distribution, where the latter has a weight of $rt$. By character orthogonality the power average is the probability that the product of characters from $m$ independent draws is the identity. Condition on the choice of mixture components. If one draw is uniform, then after fixing the others the probability that this draw completes the identity is at most $1/r$. Thus

$$
F_H\le f+(g-f)(1-rt)^m .
$$

Depending on the values of (E) and $b$,

$$
\frac{(1-rt)^m}{(1-\beta)^m}
 \le \exp(2m r\cdot 2\cdot10^7 L^5 b\beta)
 \le\exp(0.0096)<1.01.
$$

The relative shortfall from the benchmark is therefore at least $0.49(1-\beta)^m\ge0.49\exp(-4800L^2)$, while the contributions outside the group are at most $\exp(-9999L^2)$. This contradicts the competitive assumption. The proof is complete. $\square$

<a name="s200"></a>

## 200. Sources on real orders and high ranks

<a name="s200-01"></a>

### Quantifiers for Public Issues

[Open Quantum Problems E27](references.md#r230) distinguishes the order-two comparison at Schmidt ranks eight and nine on larger registers from higher integral orders $\alpha\ge3$. The local register dimensions are independent parameters. A rank-eight Schmidt subspace need not be the coordinate span of a three-qubit register after a Clifford change of basis.

Nistal's study on synchronous re-labeling [R236](references.md#r236) and the counterexamples described on the title page exclude a unified conclusion for all ranks at each non-integer order. For a fixed non-integer $\alpha\ge20\,000$, Theorem 24.1 excludes counterexamples with ranks at most four, including those allowing arbitrary complex local unitary transformations. For ranks at most three, this exclusion begins with $\alpha=6$. Here, the fixed value is the upper bound of the rank. The threshold does not need to tend to infinity as the amplitude separation degree increases. [Section 162](proof.md#s162) presents the conclusion for a single fixed spectrum at a sufficiently large order. The comparison of an infinite number of integer points alone cannot yield a comparison between two adjacent real orders. The difference quotient in [Section 187](proof.md#s187) and the root cluster estimates in [Sections 188](proof.md#s188)–191 are precisely introduced for this purpose.

<a name="s200-02"></a>

### Prior results and the present argument

Sierant's second-order paper [R222](references.md#r222) presents the pairing reduction, sector decomposition, and the theorem that the Schmidt rank is at most six. The exterior norm estimate in [Section 192](proof.md#s192) uses the inverse exponential expansion and exchange operator method from Theorem 19 in Appendix C [R223](references.md#r223), with the normalized derivation presented in the paper. By applying it to the orthogonal and blockwise relationships of the first, third, and fifth position projections, we obtain $R_U\preceq 2I$ as requested in [Section 183](proof.md#s183), and derive the sharp high-threshold truncation bound and (V10). This is a result for a single-sided operator with five columns. Even if the input is a positive spectrum, each compression matrix in the bilateral reduction does not necessarily maintain the same modulus as the four eigenvalues. Thus, it cannot be used directly to claim the higher-order optimality of the general rank-five case.

The eighth rank retains the external inputs listed in [Sections 134](proof.md#s134), 166–167, and 179–181, including Sierant’s theorem 2 and the exterior power and six-frame estimates in Appendix C. The auxiliary exceptional-amplitude argument also uses equation (207) from Theorem 9 in that appendix. $C_2^\dagger C_2\preceq qI$ first derives $C_2 C_2^\dagger\preceq qI$, which is then compressed into the third exterior power in five-dimensional space. Taking complements gives (V14), to be combined with the common missing-direction estimate (V15) near equality. In the case of two large and one small exceptional value, an affine bijection takes any ordered triple of distinct cube points carrying the special labels to any other. The plane count $M_I$ in [Section 179](proof.md#s179) therefore still applies.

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

The five-column estimate holds under its stated assumptions. The argument leaves open general spectra in E27, the optimal threshold for the low-rank real-order test, and unrestricted rank five at higher orders. The binary spectrum in [Sections 195](proof.md#s195)–196 covers any auxiliary register only within the very small amplitude difference mentioned.

<a name="s154"></a>

## 154. Optimality at high orders and a dimension threshold

<a name="s154-00"></a>

We consider two questions related to Open Quantum Problems E27 [R230](references.md#r230). For fixed Schmidt amplitudes, how large must the order be for the ordered computational basis to be optimal under arbitrary complex local unitaries? For two registers of $d$ qubits each, which orders work for every spectrum under simultaneous relabeling? We also return to the second order, and from [Section 166](proof.md#s166), we consider the rank-8 spectrum in the larger register.

Let $N=n_A+n_B$ and let $G=2^N$ be the total Hilbert space dimension. Let $P$ range over the Hermitian Pauli representatives with phases omitted. Put $s_P=|\langle\psi,P\psi\rangle|^2$. Pure states are normalized unless specified otherwise. Orthogonality of the Pauli basis gives $\sum_P s_P=G$. We use

$$
F_\alpha(\psi)=G^{-1}\sum_P s_P^\alpha,\qquad
 M_\alpha(\psi)=\frac{\log_2 F_\alpha(\psi)}{1-\alpha},\qquad
 M_1(\psi)=-G^{-1}\sum_P s_P\log_2 s_P .
$$

Take $0\log 0=0$. $M_{\alpha,\rm NL}$ is the minimum value on the entire complex unitary orbit. CB refers to states with decreasing non-negative Schmidt amplitudes assigned by binary labels $0,1,\ldots$. Both the pure zero state and the Bell pair have $F_\alpha$ equal to 1, and the tensor product results in $F_\alpha$ being multiplied. The following distinguishes the order of the two quantifiers.

<a name="s154-01"></a>

### Theorem 22.1

For each fixed finite positive Schmidt amplitude table $\mu$, under a given exact weight and certified spectral gap, there exists a computable $\alpha_0(\mu)$ such that all registers capable of holding it also satisfy the condition.

$$
M_{\alpha,\rm NL}(\mu)=M_\alpha(\mathrm{CB}_\mu)
 \qquad\text{ for each real  }\alpha\ge\alpha_0(\mu).
$$

[Sections 160](proof.md#s160)–162 provide the proofs and thresholds. For integer $\alpha\ge2$, even though the spectrum and registers vary with the order, the entropy difference converges to zero. For the specific bound, see [Section 164](proof.md#s164).

<a name="s154-02"></a>

### Theorem 22.2

Fix $d$ qubits on each side. Consider only simultaneous permutations of the labels in $\sum_x a_x|xx\rangle$, with $a_x\ge0$. Sorting minimizes the entropy for every spectrum exactly at the following orders.

| Number of qubits on each side | All valid real-order $\alpha>0$ |
| --- | --- |
| $d\le2$ | All of them |
| $d=3$ | $\alpha\ge1/2$ |
| $d\ge4$ | Integers $\alpha\ge2$ or $\alpha\ge(d-1)/2$ |

For orders excluded by the table there are strictly positive, full-rank counterexamples. The first failure at $\alpha=5/2$ occurs with seven qubits on each side. For the Shannon entropy it occurs with four on each side. [Sections 158](proof.md#s158)–159 prove this table. Nistal’s earlier results [R236](references.md#r236) classify the orders that work simultaneously in every dimension and give explicit counterexamples. The table gives necessary and sufficient conditions in each fixed dimension. The spectrum witnessing failure may depend on the order.

<a name="s155"></a>

## 155. Pauli partial sums from stabilizer fidelity

<a name="s155-00"></a>

Let $F$ be the maximum squared overlap between $\psi$ and any pure stabilizer state, and let

$\lambda=\max\{1/2,[2F-1]_+^2\}$. When $N\ge1$, the following majorization inequality holds. The symbol $v^{[k]}$ denotes $k$ consecutive values $v$.

$$
(s_P)_P\ \prec\
 \left(1^{[G/2]},\lambda^{[G/2]},(1-\lambda)^{[G/2]},0,\ldots,0\right). \tag{T1}
$$

That is, after the two sides are arranged in a non-increasing order, any left prefix sum does not exceed the right one, and the sums are equal.

<a name="s155-01"></a>

### Proof

The squared expectations of two anticommuting Paulis sum to at most one. Indeed a real linear combination with coefficients $a,b$ has square $(a^2+b^2)I$. Therefore, the labels with $s_P>1/2$ commute pairwise. Treating the Pauli labels as a binary space with a standard symplectic form, commutation is equivalent to a zero symplectic inner product. The commuting set can be extended to a maximal commuting subgroup $H$ with $G$ labels. The phase of the group element multiplication has no effect on the modulus square.

Select $k$ tags, write $x=k/G$. Only $1/2\le x\le3/2$ needs to be processed. The prefix on the right divided by $G$ is

$$
g_\lambda(x)=
 \begin{cases}
 1/2+(x-1/2)\lambda,&x\le1,\\
 (1+\lambda)/2+(x-1)(1-\lambda),&x\ge1 .
 \end{cases}
$$

It is at least $1/4+x/2$. If $1/2$ values are selected, at most $G/2$ of them, then estimate directly based on this baseline. Therefore, assuming strict violations, the selected high values exceed $G/2$. Take $H$ as the set containing all high values. Select $hG$ within the group and $tG$ outside the group, thus $h>1/2$, $h+t=x$. All values outside the group are at most $1/2$.

Let the measurement probabilities of the joint eigenspaces of $H$ be $p_i$, and the maximum value be $p$. Each eigenspace vector is a stabilizer state, hence $p\le F$. Orthogonality of characters is established.

$Q=G^{-1}\sum_{P\in H}s_P=\sum p_i^2\le p$. Due to strict violations,

$Q>g_\lambda(x)-t/2\ge1/4+h/2>1/2$. Therefore $p>1/2$. Let $u=(2p-1)^2\le\lambda$, and there is $Q\le p^2+(1-p)^2=(1+u)/2$. The absolute value of an element within each group is expected to be at least $2p-1$. Every element outside the group is anticommutation with some element within the group, so its value is at most $1-u$. After excluding the unselected group elements, the sum of the selected elements divided by $G$ is at most

$$
\tfrac12+(h-\tfrac12)u+t\min(1/2,1-u).
$$

When $u\le1/2$, it does not exceed the baseline. When $u\ge1/2$, use $h\le\min(x,1)$, resulting in at most $g_u(x)\le g_\lambda(x)$. Contradiction. $\square$

<a name="s155-02"></a>

### Sharpness and equality

When $F\ge(1+1/\sqrt2)/2$, taking $\sqrt F|0\rangle+\sqrt{1-F}|1\rangle$ plus a pure zero state yields exactly the above fidelity, and equality is achieved. For a single bit, only comparison with six Pauli eigenstates is required. Adding a zero state does not change the fidelity, because projecting several bits of the stabilizer state to zero yields a zero vector or a subnormal stabilizer state. This latter fact can also be obtained by eliminating terms one by one using the generators of the stabilizer state. When $F\le(1+1/\sqrt2)/2$, (T1) gives

$$
M_\alpha\ge\frac1{1-\alpha}\log_2\frac{1+2^{1-\alpha}}2 .
$$

The Shannon limit is $1/2$ and the order-two value is $\log_2(4/3)$. For a strictly convex or strictly concave separable sum, equality requires identical vectors in decreasing order. When $\lambda<1$ exactly $G/2$ entries equal 1. A Clifford operation maps the $N-1$ independent stabilizers to $Z$ on the first $N-1$ qubits. The squared Bloch coordinates of the remaining qubit must be a permutation of $\lambda,1-\lambda,0$, and conversely. Thus in the second range equality holds precisely on the Clifford orbit of a one-qubit $T$ state with stabilizer ancillas.

Every pure nonstabilizer state has at least $3G/2$ nonzero Pauli expectations. If equality holds and there are at most $G/2$ high values, the total forces $G/2$ ones. If the number of high values exceeds $G/2$, select every nonzero term. Then $Q\ge1-t/2>1/2$ still holds. In this case $u>0$, all of $H$ is selected and $t=1/2$. By $1\le Q+(1-u)/2\le1$ the measurement distribution has exactly one nonzero term besides its largest one. Mapping $H$ to the computational basis and permuting affinely again leaves a single nontrivial qubit. Thus equality in the support bound holds precisely when one logical qubit has two nonzero Bloch components and the remaining qubits are stabilizer factors, up to a global Clifford operation.

<a name="s156"></a>

## 156. Rank two at every order

<a name="s156-00"></a>

Let $a\ge b>0$, $a^2+b^2=1$. More generally, the amplitude $a/\sqrt L,b/\sqrt L$ may appear $L=2^\ell$ times. On arbitrary registers the squared Pauli expectations of the ordered computational-basis state majorize those of every state in the local unitary orbit. In particular, let

$$
\lambda_0=\max\{(a^2-b^2)^2,4a^2b^2\}.
$$

Then the minimum entropy of all $\alpha>0$ is

$$
\frac1{1-\alpha}\log_2\left(\frac{1+\lambda_0^\alpha+(1-\lambda_0)^\alpha}{2}\right)
$$

and the continuous limit at one. The order-zero statement in terms of support size holds as well.

Indeed, the Schmidt amplitude of a stabilizer state must be a constant of length equal to a power of two, which can be obtained from the canonical form in [Section 160](proof.md#s160) or the stabilizer state fidelity formula [R238](references.md#r238). For this state of rank $q$, by the singular value inequality of the trace, the overlap modulus square does not exceed $(\sum_{i<q}\mu_i)^2/q$, and the spectrum ends with zeros. For the power of two $q$, the maximum is merely compared to $q=L,2L$, yielding $F\le\max(a^2,(a+b)^2/2)=(1+\sqrt{\lambda_0})/2$. Meanwhile $(a^2-b^2)^2+4a^2b^2=1$. Substituting (T1), the right-hand side becomes more concentrated when the parameter is increased to $\lambda_0$. The computational ground state is a tensor product of $\ell$ Bell pairs, one $a|00\rangle+b|11\rangle$, and zero, and the resulting ordering vector exactly equals this upper bound. The Karamata inequality is proven.

Conversely, consider a pure nonstabilizer state attaining equality in the strictly convex sum of (T1). Across every bipartition its positive Schmidt amplitudes either have the two equal-multiplicity values above or form a flat spectrum of power-of-two rank. Write the state as $a'|S\rangle+b'P|S\rangle$ with $S$ a stabilizer state and with orthogonal summands. Under local Clifford operations $S$ is a product of a maximally entangled state of dimension $L$ and qubits fixed at zero. If both sides of $P$ are flipped, the coefficient matrix has two orthogonal blocks, each containing $L$ equal singular values. If only one side is flipped, the other side remains flat in the reducible state. When neither side is flipped, the matrix is proportional to $a'I+b'\omega Q$; $Q$ is a non-identity Hermitian Pauli matrix; $\omega$ represents the phase. Each eigenvalue pair occupies $L/2$ dimensions, and the zero singular values are directly removed. This also indicates what kind of spectrum may cause the majorization bound to be saturated.

<a name="s157"></a>

## 157. Three copies without a universal optimizer

<a name="s157-00"></a>

The one-copy rank-two conclusion does not extend to arbitrary collective processing. Consider $(a|00\rangle+b|11\rangle)^{\otimes3}$, $a>b>0$, with three elements on each side, allowing three copies of the transformation to be combined on each side. Let $A=a^2$, $x=b^2/a^2$. The Hamming weight of the original eight labels is $(0,1,1,2,1,2,2,3)$. Meanwhile, swapping 3 and 4 on both sides results in sorting. For the fourteen planes, adding the weights of four elements each yields two generating polynomials.

$$
3x^4+8x^6+3x^8,\qquad x^3+3x^5+6x^6+3x^7+x^9 .
$$

According to the computed diagonal formula in [Sections 133](proof.md#s133)–134, the sorted $F_2$ increment is

$168A^{12}x^3(1-x)^3(1-x^3)>0$.

<a name="s157-01"></a>

### Proposition

Take $b/a=1/4$. This orbit lacks the Pauli modulus components that dominate all states in the majorization, and even lacks the states that are optimal for all finite real-order $\alpha>0$.

<a name="s157-02"></a>

### Proof

If such a common optimal state exists, let $\alpha\to\infty$ compare with $F_\alpha$, then the number of Pauli modules with value 1 is at least 8, which is equal to that of the original state. Let $\alpha\downarrow0$, since $F_\alpha$ needs to be minimized at low orders, $6^3=216$ can support at most the original state. The dominant order maximal element also satisfies these two necessary conditions.

Any $P\otimes Q$ stabilizing the state up to a phase preserves the reduced density matrix on each side. Full Schmidt rank makes the projection of the stabilizer label group onto either side injective. Since the largest Schmidt amplitude is simple, the projected Paulis have a common eigenvector on each side and hence commute pairwise. Each side has at most eight labels. So there are exactly 8. Applying the Clifford transformation on each side respectively turns the corresponding generator into $Z_i\otimes Z_i$, and local flipping is used to correct the sign. The state becomes $\sum_x c_x|xx\rangle$, with any phase retained.

With the modulus fixed, phase removal does not reduce $F_2$. This is evident from [Section 159](proof.md#s159) or the fourth Walsh moment expansion. If weight 0 and three weight 1 labels do not form a plane, then the total weight of each plane is at least 4. The corresponding polynomial is at most $14x^4<x^3$, and cannot reach the $F_2$ state of ordering. Therefore, the first four points must be coplanar. An affine isomorphism can be used to move this plane to the first half, with the weight 0 point sent to 0 and the weight 3 point sent to 7. This type of transformation is implemented by Clifford, so the sorting positions can be retained.

Let $r=b/a$. For the displacement $v$, the Pauli expectation modulus is the Walsh coefficient modulus of $x\mapsto\bar c_x c_{x\oplus v}$. Each frequency has 8 upward transitions on both sides. When the displacement is 0, the largest term exceeds the sum of the remaining terms, so all 8 frequencies are non-zero. Non-zero displacements pair up into four pairs. For $v=1,2,3$, the moduli of the four pairs, after removing the common factor, yield $r,r^2,r^4,r^5$. For $v=4,5,6$, $r^2,r^3,r^3,r^4$. The ratio of the sum of the three smallest terms to the largest term in each group is $r+r^3+r^4$ and $2r+r^2$, both being less than $1/\sqrt2$. The modulus of the real or imaginary part of the largest term is at least $1/\sqrt2$ of its modulus. Depending on whether the character is positive or negative at $v$, the four pairs are added or subtracted, resulting in twice the real or imaginary part. Therefore, at least one class has all four frequencies non-zero. Displacement 7 has at least one non-zero frequency. The total support is at least $8(8+6\cdot4+1)=264$, which is contradictory. $\square$

This resolves the issue of whether the general primary order conclusion holds when entanglement between copies is allowed. It does not deny the primary order theorem that the tensor product is obtained by locally rotating each copy separately, nor does it rule out the possibility that a strategy is optimal for all integer orders $\alpha\ge2$.

<a name="s158"></a>

## 158. A critical exponent for unsigned Walsh coefficients

<a name="s158-00"></a>

For $V=\mathbb F_2^k$, write $\chi_y(x)=(-1)^{y\cdot x}$, $\widehat a(y)=\sum_x a_x\chi_y(x)$, $L_p(a)=\sum_y|\widehat a(y)|^p$. We first isolate the underlying Walsh inequality.

<a name="s158-01"></a>

### Theorem 22.3

If $k\ge2$, for all real vectors $a$, the positive exponents of $L_p(a)\le L_p(|a|)$ are exactly positive even integers or $p\ge k$. If $k\le1$, all positive exponents yield equalities. Here, the absolute values are taken per coordinate.

<a name="s158-02"></a>

### Preservation of nonnegative Fourier coefficients

If $f$ is a real function at $\mathbb F_2^m$ and has non-negative Fourier coefficients, then for $s>0,\ s\ge m-1$, both of the following functions have non-negative Fourier coefficients.

$$
|f|^s,\qquad \operatorname{sgn}(f)|f|^s.
$$

The same conclusion applies to $(f_+)^s$. By induction over dimensions. In one dimension, it is immediately obtained from $f(0)\ge|f(1)|$. Constants 1 and the sign function at exponent 0 are also allowed, as stipulated in $\operatorname{sgn}(0)=0$. When the dimension is fixed, induction over the number of positive Fourier coefficients follows, with at most one term being obvious. Otherwise, write $f=\sum a_j\chi_j$, select two positive terms $g,h$, set $b=\min(a_g,a_h)$, and combine them.

$f_t=f-(b-t)(\chi_g+\chi_h)$, $0\le t\le b$. The starting point has one or more missing positive terms. For any function to be proved, taking the derivative with respect to $t$ yields a result almost everywhere.

$$
2s\,\mathbf1_K\chi_g\,\Phi_{s-1}(f_t|_K),\qquad
 K=\ker\chi_{g+h},
$$

Here, the absolute power and signed power are exchanged in $\Phi$. By restricting to subgroups, only the original coefficients are added, hence the dimension induction holds. After complementing the subgroup function to zero, each Fourier coefficient is a positive multiple of the corresponding restricted character coefficient. Multiplying by $\chi_g$ merely rearranges the coefficients. Thus, all coefficients of the derivative are non-negative. The function is absolutely continuous on the interval at each point, and integration follows. Averaging the two powers yields the power of the positive part.

$\widehat{|a|}$ and $\widehat a$ are placed in the two layers of the $k+1$-dimensional group. Their Fourier coefficients are given by $(|a_x|\pm a_x)/2$. After taking absolute powers, the character coefficient of the last digit is read, leading to the conclusion of $p\ge k$. Positive even powers are directly preserved by convolution.

<a name="s158-03"></a>

### Necessity

For $0<p<2$ take $(1,1,1,-1)$ on the two-bit group and compare $4\cdot2^p$ with $4^p$. In higher dimensions append zeros. Suppose $2<p<k$ and $p$ is not even. Take $m=\lfloor p\rfloor+2\le k+1$ and on the group of dimension $m$ use

$$
f=1+\delta\sum_{i=1}^m\chi_{e_i},\qquad w=e_1+\cdots+e_m .
$$

If $p$ is not an integer, a sufficiently small $\delta>0$ makes $f>0$. $|f|^p$ has a normalized Fourier coefficient at the character $w$ with a first term of $p(p-1)\cdots(p-m+1)\delta^m<0$. If $p$ is an odd integer, take $1/m<\delta<1/(m-2)$. Only the point where every coordinate character is negative has $f<0$. The polynomial $f^p$ has no $w$ term. Taking the absolute power increases the value at that single point, where that character is negative since $m$ is odd.

Choosing the appropriate dual basis makes $w$ the last axis. In the original support $\{0,e_1,\ldots,e_m\}$, no two points differ by $w$, and no collision occurs when placed at $m-1$. Therefore, the two-layer values are precisely $\widehat{|a|}$ and $\widehat a$ of a real vector, and the proven negative coefficients yield a strict failure. Extending by zero to higher dimensions preserves the strict sign. $\square$

<a name="s158-04"></a>

### Low-dimensional reverse bounds

When $k=2$ and $1\le p\le2$, there is $L_p(|a|)\le L_p(a)$. If the negative signs in the four terms are an even number, the sign difference is only one character different from the overall sign. Otherwise, let the modulus be $a,b,c,d$ and define $D_a f(t)=f(t+a)-f(t-a)$. Then the difference between the two moments equals half of $D_aD_bD_cD_d|t|^p(0)$. For $1<p<2$, first perform two differences to obtain two symmetric interval indicator functions, which are convolved with $p(p-1)|t|^{p-2}$. This function is an even function and decreases on the positive half-axis. The latter point allows the decreasing function to be decomposed into positive sums over symmetric intervals, verified by the intersection length of the two intervals. Further two-point differences are non-positive at 0. The endpoints are obtained from continuity.

<a name="s159"></a>

## 159. Two-point sorting and complex phases

<a name="s159-01"></a>

### Exact moment formula

Let there be $d$ qubits on each side, $a=(a_x)_{x\in\mathbb F_2^d}$. For $|a\rangle_{\rm corr}=\sum a_x|xx\rangle$, let $p=2\alpha$, then

$$
F_\alpha(|a\rangle_{\rm corr})=2^{-d}\sum_v L_p\big((\bar a_x a_{x+v})_x\big). \tag{T2}
$$

The translation on both sides of Pauli must be identical, and the sum of the phase characters on both sides gives the Walsh frequency. Each frequency occurs with multiplicity $2^d$. This formula also applies to unnormalized vectors. For the normalized state divide by $\|a\|_2^{2p}$.

<a name="s159-02"></a>

### Positive ordering

Assume first that $a$ is non-negative. Pair the labels along any nonzero direction. As representatives take the subspace where the highest set bit of that direction is zero. Denote these two values as $g_x+h_x,g_x-h_x$, where $x$ represents the $d-1$-dimensional representation group, and $g_x\ge|h_x|$. Sorting this direction transforms $h$ into $|h|$. Fix the representative component $u$ of the displacement. Sum over the remaining displacement bit and the characters of the representative group. Taking positive or negative values for each character in the pairing direction, the two parts are respectively $L_p$ multiplied by $2^p$ of the following arrays.

$$
A=(g_xg_{x+u},h_xh_{x+u}),\qquad
 B=(h_xg_{x+u},g_xh_{x+u}).
$$

Parentheses indicate a two-dimensional array. In fact, for the last element of the displacement $\tau$, the real products are added together at this point to obtain $2(g_xg_{x+u}+(-1)^\tau h_xh_{x+u})$, and the difference yields $2(h_xg_{x+u}+(-1)^\tau g_xh_{x+u})$.

$B$ remains unchanged under translation $(u,1)$. $A$ remains unchanged under translation $(u,0)$ when $u\ne0$, and $u=0$ is non-negative. Arrays that are invariant under translation can be subjected to Walsh transform in the quotient group. Only the trivial characters in that direction contribute, and their value is twice the quotient group transformation. Therefore, only the $d-1$-dimensional real sign-free inequality is required. According to [Section 158](proof.md#s158), when $p>2$ and ($p$ is even or $p\ge d-1$), the ordering ensures non-decreasing moments. If $d=3$ and $1\le p<2$, the moments are non-increasing. In both cases, the entropy does not increase, and the Shannon boundary is determined by continuity. By repeatedly applying the difference of reverse labels, the sum of labels multiplied by amplitudes strictly decreases. There are finitely many arrangements, so the process terminates in nonincreasing order. For $d\le2$ all permutations of labels are affine and preserve the moments.

<a name="s159-03"></a>

### Counterexample · Failure of the proposed extension

Let $k=d-1$. In $\mathbb F_2^k$, take the real vectors $h$, $\|h\|_\infty\le1$, and form points based on the least significant bit.

$$
a_{x,0}=g_x+\epsilon h_x,\qquad a_{x,1}=g_x-\epsilon h_x,\qquad
 g_x=1-3\epsilon\,\mathrm{index}(x),
$$

Here, $\mathrm{index}$ is a binary integer starting from 0. For a sufficiently small positive $\epsilon$, all values are strictly positive, and the order across pairs is arranged properly. The complete sorting involves replacing $h$ with $|h|$. In the above two arrays, $h$ should be replaced by $\epsilon h$. Each $u$’s $B$ divided by $\epsilon$ tends to $(h_x,h_{x+u})$. Its $L_p$ equals $2^p L_p(h)$, as each representative group frequency retains only one term in the two last characters. Therefore, common positive constants are ignored. The sorted moment minus the original moment has a dominant term proportional to

$\epsilon^p[L_p(|h|)-L_p(h)]$. Now, verify the error of $A$.

When $2<p<k$ and $p$ is not an even integer, construct $h$ using $m=\lfloor p\rfloor+2$ from [Section 158](proof.md#s158). If $m\ge5$, its support has no four distinct points where XOR equals zero. Since the sum of the four points in the original support is neither zero nor equal to the weight $m$ for $w$, the kernel of the projection is precisely $\{0,w\}$. Therefore, at $u\ne0$, $h_xh_{x+u}$ is at most non-zero on a pair. Removing the sign can only exchange the contributions of the two last bit frequencies, and the moments of $A$ remain completely unchanged.

In the case $m=4$ with exponent above two, we have $p<3$. The frequency contribution of $A$ is expressed as $|z+v|^p+|z-v|^p$, where $z$ comes from $g_xg_{x+u}$ and $v=O(\epsilon^2)$. At the trivial frequency, $z$ stays bounded away from zero. The symmetric perturbation has size $O(\epsilon^4)$. At every other frequency $z=O(\epsilon)$. For $p\ge1$, the change is $O(\epsilon^{p+1})$. When $p<1$, it yields $O(\epsilon^{2p})$ via Hölder continuity. This also applies to $m=3$ below. The total error is $o(\epsilon^p)$. Therefore, when $p>2$, if replacing the real vector by its absolute values decreases the Walsh moment, the entropy increases strictly.

For $0<p<1,\ d\ge3$, take $m=3$. For $1<p<2,\ d\ge4$, take $m=4$. Both use the two-layer construction described in [Section 158](proof.md#s158). At this point, the leading coefficient is positive, and the sign removal yields a strictly increasing moment, thus increasing entropy. For $p=1$, take $m=4$ and $1/4<\delta<1/2$. At the point where all four characters are negative, the product character is positive. Passing to absolute values gives a positive coefficient. For the Shannon case, use $m=4$ and a sufficiently small $\delta$. Differentiating the coefficient at $w$ with respect to the exponent at $p=2$ gives leading term $-2\delta^4$. The logarithmic term arising from differentiating $\epsilon^p$ in $B$ cancels out strictly according to the Parseval identity, and the remaining coefficients converge to a positive multiple of the above negative difference through continuity at zero via $|z|^2\log|z|$. For $A$ the derivative error at the trivial frequency is $O(\epsilon^4)$, while other frequencies are $O(\epsilon^3(1+|\log\epsilon|))$, derived from the first derivative boundary of $|z|^2\log|z|$. The normalized derivative term also vanishes due to identical quadratic moments. Entropy is equal to the normalized moment derivative at $p=2$ multiplied by $-2/\ln2$, thus strictly increasing. All counterexamples can be filled with the remaining dimensions, and the positive $g_x$ in the above formula ensures full rank of the spectrum. Theorem 22.2 is proved.

<a name="s159-04"></a>

### Lemma · Complex Phase Lemma

If $p>2$ and $p\ge d$, or $p$ is a positive even number, then removing all phases and sorting (T2) does not reduce the moment. For odd integers, expand the Walsh even moment, sum the characters, and keep only the product of zero XOR terms. Simply take the absolute value of each term. In general cases, non-zero displacements pair $\bar a_xa_{x+v}$ into conjugate pairs. Take the real part $b$ and the imaginary part $c$ of the wavefunction space. This displacement yields $2^p(L_p(b)+L_p(c))$, and the zero displacement is independent of phase.

Write $k=d-1$. Define $\Phi(y)=L_p(y^{1/p})$ in the non-negative orthogonal quadrant, and take the powers term by term. It is homogeneous of degree one, non-decreasing per coordinate, and concave. Indeed, the interior value is $z=y^{1/p}$. The sign of the first-order partial derivative is determined by the corresponding Walsh coefficients in $\operatorname{sgn}(\widehat z)|\widehat z|^{p-1}$, while the sign of the non-diagonal second-order partial derivative is determined by the coefficient at the sum of the two labels in $|\widehat z|^{p-2}$. Due to $p-2\ge k-1$, the positive preservation lemma ensures that both are non-negative. Homogeneity gives $\nabla^2\Phi(y)y=0$. Hence, the row sum of $\mathrm{diag}(y)\nabla^2\Phi(y)\mathrm{diag}(y)$ is zero, and the off-diagonal elements are non-negative. The quadratic form is a non-positive weighted sum of the squares of the coordinates. Continuity handles the boundary. $k=0$ holds directly.

Therefore, due to the real negative sign boundary, concavity, and first-order homogeneity,

$$
L_p(b)+L_p(c)
 \le \Phi(|b|^p)+\Phi(|c|^p)
 \le\Phi(|b|^p+|c|^p)
 \le L_p\big((b^2+c^2)^{1/2}\big).
$$

This yields phase cancellation, followed by the application of two-point ordering. In fact, there is another implication for the same concavity. For a general $k$-dimensional complex array $z$, there is also $L_p(z)\le L_p(|z|)$ at $p>2,\ p\ge k+1$. By averaging $\Re(e^{i\theta}z)$ over uniform angles, first using the real part with a sign change, then applying the Jensen inequality of $\Phi$, and finally eliminating the common $\mathbb E|\cos\theta|^p$ at both ends.

<a name="s160"></a>

## 160. Perfect Pauli correlations at fixed Schmidt spectrum

<a name="s160-00"></a>

Write $r$ for the rank and let $U=2^{\lceil\log_2 r\rceil}$. Take the greatest common divisor of the multiplicities of all distinct positive amplitudes. Let $L$ be the largest power of two dividing this integer. Set

$$
f=L/U,\qquad d_0=\log_2(U/L).
$$

<a name="s160-01"></a>

### Proposition

In fixed-spectrum orbits, the number of Pauli labels satisfying $|\langle P\rangle|=1$ is at most $fG$, which is the maximum for CB. Any state reaching this number can be locally transformed into a pure zero state, a $\log_2L$ Bell pair, and a tensor product of a $d_0$ qubit pair and a $d_0$ qubit state $\sum_z c_z|zz\rangle$.

First, review the local standard form of the binary stabilizer code. See Wilde–Fattal Section 3 [R239](references.md#r239) and Audenaert–Plenio [R240](references.md#r240). Given the alternating label subgroup $H$ and a joint eigenspace, the independent generators are adjustable symbols. First localize generators supported on one side to single-site $Z$ and multiply other rows by these rows to clear the corresponding components. The span of the remaining rows projects injectively onto each side. The two restricted symplectic forms coincide. Symplectic elimination gives $c$ hyperbolic pairs and $d$ basis vectors for the radical. On each side extend this partial basis to a full symplectic basis and implement the change by a Clifford operation. Specifically, for any group cyclic alkyl, starting from the common primitive vector of the corresponding $Z$ type generator, the paired $X$ type generators are sequentially flipped, and the resulting orthogonal basis transforms accordingly to conjugate Pauli operators. Thus, the hyperbolic pair becomes $XX,ZZ$, and the root space row becomes $ZZ$. After the local Pauli flip adjusts the eigen symbol, the entire eigen space consists of fixed zero positions, $c$ fixed Bell pairs, $d$ pairs of free positions with common labels, and $u,v$ free positions on each side.

So

$$
q:=|H|/G=2^{-d-u-v}.
$$

After removing the fixed factors, every eigenvector has the form $\sum_z|zz\rangle|\phi_z\rangle$, where $|\phi_z\rangle$ belong to two registers of $u,v$ qubits each. Including the Bell factors, the coefficient matrix has rank at most $2^{c+d+\min(u,v)}$ and all positive singular values have multiplicities divisible by $2^c$. Thus the original spectrum satisfies

$$
2^c\le L,\qquad U\le 2^{c+d+\min(u,v)}
 =\frac{2^c}{q\,2^{\max(u,v)}}. \tag{T3}
$$

The exact stabilizer labels form a commuting subgroup, so this formula gives $q\le f$. CB splits each positive amplitude into equal-length blocks on the low $\log_2L$ bits, factoring out these Bell pairs and padding the high bits with zeros. The remaining $d_0$ pairs have common labels, giving $q\ge f$. Equality forces $u=v=0,\ 2^c=L,\ d=d_0$. In particular, only the rank and multiplicities determine the maximum number of stabilizers, independently of amplitude ratios.

<a name="s161"></a>

## 161. From nearly fixed labels to a code

<a name="s161-00"></a>

All the following use $p=2\alpha>2$. If $f=1$, then the spectrum is a flat dyadic spectrum, and CB is a stabilizer state. All orders are optimal. Let $f<1$. Take the minimum distance between two distinct numbers in the finite set $\{0\}\cup\{\pm\mu_i:0\le i<r\}$ as $\gamma>0$. In [Section 160](proof.md#s160), the standard subgroup of CB is denoted as $H_0$. Let $\rho<1$ be the maximum expected absolute value of CB outside $H_0$. It suffices to compute this quantity on the remaining $d_0$ pairs of qubits because fixed stabilizer factors only repeat absolute values or contribute zeros. Take

$$
\eta=\min\{1/64,\gamma^2/64,(1-\rho)\gamma/(16\sqrt U)\},\qquad
 \epsilon=f\eta/12.
$$

Assume that a same-spectrum state satisfies $F_\alpha(\psi)\ge F_\alpha(\mathrm{CB})\ge f$ and $(1-\epsilon)^{p-2}<f/2$. Let

$S=\{P:|\langle P\rangle|>1-\epsilon\}$. By Parseval the contribution of all terms outside the set to the normalized moment is at most $(1-\epsilon)^{p-2}$, giving $|S|>fG/2$. These Pauli operators commute pairwise and generate the label group $H$, with $|H|\le G$.

Each $h\in H$ is a sum of fewer than $6/f$ elements of $S$. Along a shortest path mark every third vertex from the starting point. The translates of $S$ by these vertices are disjoint. Otherwise at least three steps could be replaced by at most two. If the length is $j$, then $(\lfloor j/3\rfloor+1)|S|\le|H|$. In joint eigen measurements, the probability that each $S$ element deviates from its most likely eigenvalue is less than $\epsilon/2$. Using the union bound for the short representation, the expected modulus of each $h$ is at least $1-6\epsilon/f$, and the multiplicative phase disappears after modulo operation.

Let the mass of each combined eigenspace be $p_\omega$. By the Parseval identity of the commuting group,

$$
\max_\omega p_\omega\ge\sum_\omega p_\omega^2
 =|H|^{-1}\sum_{h\in H}|\langle h\rangle|^2
 \ge 1-12\epsilon/f=1-\eta .
$$

Take the projection vector of the maximum mass space $\psi_0$, and denote it as $e=\|\psi-\psi_0\|^2\le\eta$. $\|\psi_0\|^2=1-e$ is retained here.

The Frobenius norm that changes the coefficient matrix due to the projection is $\sqrt e$, and the change in each ordered singular value does not exceed $\sqrt e\le\gamma/8$. Therefore, the rank of the projection is at least $r$, and the number of new singular values in the interval of radius $\gamma/4$ around each original positive singular value equals the original multiplicity. According to the canonical form in [Section 160](proof.md#s160), each such number is a multiple of $2^c$, so (T3) remains true. Now $q>f/2$ and $q,f$ are both powers of two, forcing $q=f$. Thus $\psi_0$ factors as a fixed state times a correlated state, with no additional free qubits. This argument does not assume that approximate stabilizers are exact.

<a name="s162"></a>

## 162. Quadratic projection error and high real orders

<a name="s162-01"></a>

### Quadratic Error

Apply $\psi,\psi_0$ to the above local Clifford transformation, with the coefficient matrix being $T,T_0$. Let the singular values in the projected order be $\nu_i$, and the two spectra be padded to $U$ positions.

$$
|\nu_i-\mu_i|\le4e/\gamma,\qquad
 \|\nu-\mu\|_2\le4\sqrt U\,e/\gamma. \tag{T4}
$$

Here, the transition from the general $\sqrt e$ improvement to $e$ is the step required to control all adjacent strategies.

In the block of each common label $z$ the matrix $T_0$ is a complex multiple of the identity of order $L$. Orthogonal projection makes the trace of $T-T_0$ in that block zero. This controls only the sum of the diagonal entries, so we average over the whole block. For the singular value $\nu_i$ of this block, take $L$ for the left and right coordinate vectors $u_j,v_j$, absorb the phase of the absorption vector, resulting in $T_0v_j=\nu_i u_j$ and $T_0^\dagger u_j=\nu_i v_j$. The zero block can arbitrarily adopt the same phase. Thus, $\sum_j u_j^\dagger(T-T_0)v_j=0$.

Let $\mathscr H(T)=\left(\begin{smallmatrix}0&T\\ T^\dagger&0\end{smallmatrix}\right)$. With equal probability, select $w_j=(u_j,v_j)/\sqrt2$ and measure $\mathscr H(T)$. The mean of the obtained spectral distribution is $\nu_i$. Since each $w_j$ is an $\nu_i$ eigenvector of $\mathscr H(T_0)$, and $\|\mathscr H(T)-\mathscr H(T_0)\|_{\rm op}\le\sqrt e$, the variance around this mean does not exceed $e$. Its spectrum belongs to $\{0,\pm\mu_j\}$. The spectral values other than $\mu_i$ are at least $\gamma/2$ away from $\nu_i$, hence the sum of corresponding weights is at most $4e/\gamma^2$, and the contribution to the absolute first-order deviation is at most $2e/\gamma$. The mean deviation is zero, therefore

$(1-4e/\gamma^2)|\nu_i-\mu_i|\le2e/\gamma$, that is (T4).

<a name="s162-02"></a>

### Threshold

Take $p_0$ large enough so that each $p\ge p_0$ satisfies the condition.

$$
\begin{gathered}
 p\ge\max(6,d_0),\qquad (1-\epsilon)^{p-2}<f/2,\\
 \frac p f\left[(1-\epsilon/2)^{p-1}
 +\frac{8\sqrt U}{\gamma}\left(\frac{1+\rho}2\right)^{p-1}\right]
 +4(2\sqrt\eta)^{p-4}< f .
 \end{gathered} \tag{T5}
$$

For each base $0<b<1$, $p b^{p-1}$ decreases after $p>1/|\ln b|$ and approaches zero. Therefore, these inflection points can be passed first, and then the value is doubled successively until it passes through. Take $\alpha_0=p_0/2$.

<a name="s162-03"></a>

### Compare each part individually

For the competitive state in [Section 161](proof.md#s161), on $H$, all items in $H_0$ corresponding to CB are equal to 1, while the normalized contribution of the competitive state is at most $f\sum p_\omega^2\le f(1-e)$. The following proof shows that the remaining parts compensate for amounts strictly less than $fe$, unless $e=0$.

- For a Pauli operator failing to commute with all of $H$, choose an anticommuting $h$. The mass $1-e$ in the principal subspace gives $|\langle h\rangle|\ge1-2e$, so the absolute expectations are at most $2\sqrt e$. Since the sum of squared moduli is $G$, their normalized contribution is at most $4e(2\sqrt\eta)^{p-4}$.

- For the centralized sub $H^\perp$, excluding the $H$ part, there are at most $G/f$ terms. The original expectation norm is at most $1-\epsilon$. Since these operators preserve the principal space, the difference between the original expectation and the unnormalized projection expectation is at most $e$. The projection expectation norm is also at most $1-e$, thus at most $\min(1-e,1-\epsilon+e)\le1-\epsilon/2$. Replacing this part with the projection expectation, the error in the normalized moment is at most $pe(1-\epsilon/2)^{p-1}/f$.

- The projected state has zero expectations outside the centralizer. By the complex-phase lemma of [Section 159](proof.md#s159) its moment is at most that of the equally unnormalized $\mathrm{CB}_\nu$. On their respective designated stabilizer groups the absolute expectations are all $1-e$. The comparison survives deletion of these terms.

- $\mathrm{CB}_\nu$ and $\mathrm{CB}_\mu$ can use the same $H_0$, as $\nu$ is arranged in blocks according to $L$. The expectation modulus outside the group is at most $1-e$, and also at most $\rho+8\sqrt U\,e/\gamma$. Here, (T4) and the norm of the two vectors are at most 1. Due to the choice of $\eta$, both modulus values do not exceed $(1+\rho)/2$. Only $H_0^\perp$ up to $G/f$ terms need to be compared, and the normalization error is at most $(8\sqrt U/\gamma)pe((1+\rho)/2)^{p-1}/f$.

Combining the four terms, (T5) forces $e=0$ for every competitive state. [Section 159](proof.md#s159) now proves optimality of CB. In fact every optimizer has $fG$ exact stabilizer labels, hence the normal form of [Section 160](proof.md#s160) with the maximum stabilizer count. This proves Theorem 22.1. $\square$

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

<a name="s163"></a>

## 163. Binary self-dual codes at integral orders

<a name="s163-00"></a>

In this section and the next assume that $\alpha\ge2$ is an integer, and put $m=2\alpha$. First, fill in the missing zeros on the shorter side. Assume both sides have $n$ digits, $D=2^n$. Use the Pauli notation from [Section 144](proof.md#s144), and let

$$
K=D^{-1}\sum_{\gamma}W_\gamma^{\otimes m}.
$$

Its matrix entries satisfy

$$
K_{x,y}=\mathbf1\{\exists v,\ y_i=x_i+v\ \text{ for all  }i,\quad
             \textstyle\sum_i x_i=(\alpha\bmod2)v\}. \tag{T6}
$$

Here $x_i,y_i,v\in\mathbb F_2^n$, the sum within the group is computed using XOR. $v$ is determined by Pauli translation; $m$ raised to the power of phases yields $(-1)^{\alpha v\cdot\eta}$, and the character sum results in (T6). In particular, $K$ is real symmetric, and for odd orders, it is not required to be semipositive.

For the coefficient matrix $T=U\Lambda V^{\mathsf T}$, the purity is

$\operatorname{tr}(K T^{\otimes m}K(T^\dagger)^{\otimes m})$. [Section 144](proof.md#s144): The Cauchy–Schwarz step only requires the self-adjointness of the two rotated operators, so it can still be reduced to paired values. Expanded in terms of the adjacent difference of amplitudes, all coefficients are non-negative. Each term to be compared is

$$
\operatorname{tr}\big(K(\otimes_{i=1}^m P_i)K(\otimes_{i=1}^m Q_i)\big)
 =\langle C_n|\bigotimes_{i=1}^{2m}L_i|C_n\rangle ,
$$

Here the list $L$ consists of the $P_i$ and the $Q_i^{\mathsf T}$, and $|C_n\rangle$ is the sum of all valid $(x,y)$ basis vectors of (T6), without normalization. The equation is derived from expanding the trace or vectorization.

At each position, a valid word constitutes a binary-length $2m$ and dimension-$m$ self-dual linear code $C$. The dimension is determined by $m+1$ variables and one equation. The inner product of the two codewords $(x,x+v)$ and $(z,z+w)$ is $w\sum x_i+v\sum z_i+mvw=0$, hence they are self-dual. Any $m$ coordinates that uniquely determine the codeword form an information set $I$, and its complement is also an information set. Otherwise, non-zero codewords are supported only on $I$, but are orthogonal to any value on $I$. Hence, the unnormalized reduction matrix of $|C_n\rangle$ on $I$ is the identity matrix. By replacing the remaining projections with the identity matrix, we obtain

$$
B\le\prod_{i\in I}r_i,\qquad r_i=\operatorname{rank}L_i .
$$

The computational base reference $N_{\rm CB}$ equals the number of valid words with every coordinate below the corresponding rank.

<a name="s163-01"></a>

### Conclusion

If the prefix length corresponding to each strictly decreasing position of the ordering amplitude is a perfect square, including the position where the last positive term decreases to zero, then any complex local unitary optimal solution of all integer orders $\alpha\ge2$ can be taken as CB. In fact, all ranks of non-zero terms in the expansion are perfect squares. By traversing the coordinates from smallest to largest rank, the information set is included only when they are linearly independent. The omitted coordinates are the XOR of previously selected coordinates. Labels less than a dyadic form a subspace, so the valid values of each selected coordinate group automatically satisfy the omitted thresholds. The benchmarks reach the upper bounds term by term. This conclusion applies to Sierant’s second-order ladder spectrum case [R209](references.md#r209), and there is no need to interpret odd-order operators as projections.

<a name="s164"></a>

## 164. A uniform entropy gap estimate at integral orders

<a name="s164-01"></a>

### Theorem 22.4

For every integer $\alpha\ge2$ and any spectrum, and any register,

$$
0\le M_\alpha(\mathrm{CB})-M_{\alpha,\rm NL}
 \le\frac{\log_2(8(2\alpha-1))}{\alpha-1}.
$$

The second-order case uses the $0.848$ bit bound in [Section 143](proof.md#s143), which is stronger. The estimate gives uniform convergence as the order increases, without imposing a lower bound on amplitudes or spectral gaps.

<a name="s164-02"></a>

### Proof

For each pair of coordinates of (T6), let the smaller threshold come first, denoted as $a_i\le b_i$, and then arranged according to $a_1\le\cdots\le a_m=A$. Swapping the labels in a pair only toggles the coefficient on the right of the parity equation. Thus

$y_i=x_i+v,\ \sum x_i=\sigma v,\ \sigma\in\{0,1\}$. Let

$$
C_*=\min\big(\min_{i<m}b_i,\ \text{ if  }\sigma=1\text{  take  }A,\ \text{ otherwise take  }b_m\big).
$$

After selecting the first $m-1$ $x_i$, then any $y_i$ ( $i<m$) can be chosen to determine $v$. Also, $x_m$ can be selected at $\sigma=1$, and $y_m$ at $\sigma=0$. This yields

$B\le C_*\prod_{i<m}a_i$. All $b_i\ge C_*$.

Let $k$ be the smallest power of two not less than $(m-1)/2$. If $C_*\ge k$, let $h$ be the largest power of two not greater than $C_*/k$. Only $v<h$ is considered. For $i<m$, select independently.

$$
x_i\in S_i(v)=[0,a_i)\cap(v+[0,b_i)),\qquad f_i(v)=|S_i(v)|.
$$

Let $M$ be the largest power of two not exceeding $A$. When $h\le M$, within each $S_i(v)$, the numbers less than $M$ are at least as many as those equal to or greater than $M$. This is immediate for $a_i\le M$. For $a_i>M$ the full lower block is available. The bit at this power of two is biased towards zero or fair. Independent bits with this property have an XOR with the same property because the expected signs multiply. Therefore, the forced value of $x_m=\sum_{i<m}x_i+\sigma v$ has probability at least one half of lying below $M$. In this case, $y_m<M$ can also be taken. When $h>M$, we necessarily have $\sigma=0$, since otherwise the last smaller rank would constrain the translation. We also have $a_i\le A<2M\le h\le b_i$, so each $S_i(v)=[0,a_i)$. There is still at least half a probability for $x_m<M$, and then $y_m<h\le b_m$. Hence

$$
N_{\rm CB}\ge\tfrac12\sum_{v<h}\prod_{i<m}f_i(v).
$$

Due to the convolution monotonicity in [Section 147](proof.md#s147), $f_i$ decreases monotonically. For nonnegative sequences ordered in the same direction, the mean of their pointwise product is at least the product of their means. For two sequences this follows by summing the products of paired differences over all pairs of indices. Induct by noting that the product of two nonnegative decreasing sequences is decreasing. If $a_i<kh$, then $v<h$ retains the initial segment $[0,kh)$, hence $f_i=a_i$. Otherwise, write $a_i=h(l+t)$, $l\ge k$ is an integer, $0\le t<1$. Reduce $b_i$ to $a_i$, intersect with a complete $h$ block and a tail block, and the average is at least $h(l+t^2)$. Therefore

$$
\frac{\mathbb E f_i}{a_i}\ge1-\frac{t(1-t)}{l+t}\ge1-\frac1{4k}.
$$

Thus $N_{\rm CB}\ge(h/2)(1-1/(4k))^{m-1}\prod_{i<m}a_i\ge(h/4)\prod_{i<m}a_i$, the final step uses Bernoulli’s inequality. From $C_*<2kh$, we obtain $B/N_{\rm CB}\le8k$. If $C_*<k$, simply take $v=0$. The same highest-bit argument yields a ratio at most $2C_*$. Finally $k\le m-1$. Summing the term-by-term estimates with non-negative coefficients and taking the logarithm proves the result. $\square$

<a name="s166"></a>

## 166. Rank-eight spectra with two amplitudes

<a name="s166-01"></a>

### Theorem

The two registers may each have any number of at least three qubits. If the eight non-zero Schmidt amplitudes of the pure state have at most two distinct values, then the ordering calculation of the ground state achieves the minimum order-two stabilizer entropy for all complex local unitary transformations, and the exact value is given by the formula in [Section 133](proof.md#s133). The following proof uses the projection and edge inequalities in [Section 134](proof.md#s134), as well as the five-plane bound in [Section 131](proof.md#s131) and Sierant Appendix C.

[Section 139](proof.md#s139) covers at least six cases with equal amplitudes, which are also directly covered by the next section. The remaining two types of amplitudes have counts of $5+3$ or $4+4$. Let $U$ be the group with the lower count, and $n=|U|=3$ or $4$ be the group with equal counts. In case of equal counts, the group with the smaller amplitude is chosen. $S$ represents the other group, and these two letters also denote the corresponding orthogonal subspaces. Let $t$ be the ratio of small amplitude to large amplitude, $0<t<1$. Define $x_A=\prod_{j\in A}\mu_j$ and $D=\prod_j\mu_j$ according to [Section 134](proof.md#s134). Take the four-element set $A$, and define the layer numbers.

$$
k(A)=
 \begin{cases}
 |U\cap A|,&U\text{  has smaller amplitude in the pair },\\
 n-|U\cap A|,&U\text{  has larger amplitude in the pair }.
 \end{cases}
$$

The first is called forward, and the second is called reverse. If the large amplitude is $a_0$, then $x_A=c\,t^{k(A)}$. In the forward direction, $c=a_0^4$, and in the reverse direction, $c=a_0^4 t$. Both cases have $D=c^2 t^n$.

Let $P_i$ be the projection on the coordinate of the layer number $i$ quadrivector set, and denote as

$$
Y_i=TP_iT^*,\qquad w_i=\operatorname{tr}Y_i,\qquad d_{ij}=\operatorname{tr}(Y_iY_j),\qquad 0\le i,j\le n .
$$

Here, $T$ is the normalized exterior power mapping in [Section 134](proof.md#s134). $w_i,d_{ij}$ is non-negative, and $d_{ij}=d_{ji}$. The fourteen affine planes under the ordering computational basis are counted by layers as

$$
(M_i)_{i=0}^n=
 \begin{cases}
 (1,6,6,1),&n=3,\\
 (1,0,12,0,1),&n=4 .
 \end{cases}
$$

Three specified points uniquely determine a plane. Using complement symmetry, the first row is obtained. In the second row, the ordering makes the two sets respectively parallel affine planes, with two points taken from each plane. According to the decomposition in [Section 134](proof.md#s134), after removing the non-positive terms $-\mathcal D(N)$ and canceling out $24c^2$, only the proof remains.

$$
F_n(t)=7\sum_i M_i t^{2i}+56t^n-3\sum_i w_i t^{2i}-4\sum_{i,j} d_{ij}t^{i+j}\ \ge\ 0. \tag{1}
$$

<a name="s166-02"></a>

### General linear constraints

First $w_0,w_n\le1$. For $n=3$, one side consists of sums over a fixed three-element set, and the other side consists of sums within a fixed five-element set. For $n=4$, each side contains exactly one four-element set, as determined by the three-element edges. There are also the following constraints, as stipulated in $w_{n+1}=0$: the binomial coefficients for out-of-range indices are zero.

$$
\begin{aligned}
 L_i&:\quad \sum_j(n-j)d_{ij}\le n w_i,\qquad
 R_i:\quad \sum_j j d_{ij}\le n w_i,\\
 T_i&:\quad(4-i)w_i+(i+1)w_{i+1}
        \le \binom{n}{i}\binom{8-n}{3-i}.
 \end{aligned}
$$

In [Section 134](proof.md#s134), the point-inclusion and point-avoidance projection bounds respectively sum the coordinates in $U$, yielding $\sum_j jY_j\preceq nI$ and $\sum_j(n-j)Y_j\preceq nI$. Using $Y_i$ for testing, the first two formulas are obtained. For a ternary set containing $i$ elements of $U$, the sum gives $T_i$. For a pentagonal set containing $n-i$ elements of $U$, the pentagonal plane bound is used for summation. The number of ways for a $i$-layer quinary set to add an element from $S$ is $4-i$. The number of ways for a $i+1$-layer quinary set to add an element from $U$ is $i+1$. The total number of quinary sets equals the same right-hand side when taking the complement.

<a name="s166-03"></a>

### Additional cross-layer constraints

If $n=3$, then

$$
K:\qquad d_{11}+6d_{00}\ \le\ w_1+6. \tag{2}
$$

Let $\lambda=\|Y_0\|_{\mathrm{op}}$. Then $d_{00}\le\lambda w_0\le\lambda\le1$. And $P_0T^*TP_0$ is restricted such that the largest eigenvalue of the zero layer is exactly $\lambda$. Every non-zero vector in the zero layer is a decomposable wedge. In the forward direction, this is because the layer has a fifth-dimensional $S$ fourth exterior power, and in the reverse direction, because the layer is $(\Lambda^3 U)\wedge S$. Therefore, an orthonormal basis can be chosen in $S$ so that a certain four-element set $A_*$ satisfies $m_{A_*}=\lambda$. Such rotation does not change $Y_i$, as each layer is a whole subspace defined by the particle number in $U,S$.

In the forward direction, $A_*$ is composed of four basis vectors in $S$, and $y$ is the residual. $Y_1$ is divided into a part containing $y$, $B$, and a part excluding $y$, $E$. By using the point-inclusion projection bound, $B\preceq I$. The first layer of the four-element set without $y$ contains three elements from $A_*$ and one element from $U$. Apply the marginal bound to each of the four triples in $A_*$. After removing $m_{A_*}$, $\operatorname{tr}E\le4(1-\lambda)$ is obtained.

During the reverse process, $A_*=U\cup\{y\}$. Now, the part excluding $y$ is denoted as $B$, while the part including $y$ is denoted as $E$. The point-avoiding projection bound still gives $B\preceq I$. The first layer of quadruples containing $y$ consists of $y$, two elements of $U$, and another element of $S$. Applying the same reasoning to a triple containing $y$ and two $U$ elements yields $\operatorname{tr}E\le3(1-\lambda)$.

In both cases, $Y_1\preceq(3/2)I$ is obtained from $\sum_j(3-j)Y_j\preceq3I$. Thus

$$
d_{11}=\operatorname{tr}(Y_1B)+\operatorname{tr}(Y_1E)
 \le w_1+\tfrac32\operatorname{tr}E\le w_1+6(1-\lambda)\le w_1+6(1-d_{00}).
$$

This step avoids the relaxation counterexample in [Section 152](proof.md#s152). There, the array has $d_{00}=1,\ d_{11}=9,\ w_1=6$ under forward grouping, violating (2).

<a name="s166-04"></a>

### Integer certificates

When $n=3$, take $(l,r)=(0,1),(1,2)$. When $n=4$, take $(l,r)=(0,2)$. Substitute $t=(l+rs)/(2+2s)$ and $s\ge0$ in each segment, and consider the polynomial.

$$
(2+2s)^{2n}F_n\!\left(\frac{l+rs}{2+2s}\right).
$$

Each segment, together with the upper boundary limits, covers the entire $[0,1]$. Each coefficient is a constant, a linear combination of $w_i$ and upper triangular $d_{ij}$. The appendix program provides, item by item, a positive integer denominator and a non-negative integer multiplier. By multiplying the denominator by the coefficient and subtracting the right-hand side minus the left-hand side corresponding to each constraint indicated by the multiplier, the constant term of the remainder is zero, and the coefficients of each variable are non-negative. The program then sets the homogeneousized constants and variables into unit vectors to verify this conclusion. In the list of multipliers, w0, w3 and w4 denote the unit upper bounds at the ends. The other names are as above. There are $2\cdot7+9=23$ coefficient certificates and $14\cdot15+9\cdot21=399$ integer checks. This proves (1), and the paired reduction in [Section 134](proof.md#s134) gives the theorem. $\square$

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

<a name="s144"></a>

## 144. From complex local unitaries to eight projections

<a name="s144-00"></a>

Add several $|0\rangle$ to the smaller side at a higher position. Both sides can have $n$ elements, with a dimension of $D=2^n$. Tensor product results in $F_2$ multiplication, and each augmentation factor is 1. After augmentation, the reference remains unchanged, and the optimization domain includes the old domain. The trivial one-dimensional case holds directly. Let $G=\mathbb F_2^n$, sort by binary values, and group addition is written as $\oplus$. For $\gamma=(\xi,\eta)\in\Gamma=G^2$, denote

$$
W_\gamma=i^{\sum_j \xi_j\eta_j}X^\xi Z^\eta,\qquad
 J=D^{-2}\sum_{\gamma\in\Gamma}W_\gamma^{\otimes4}.
$$

Here, the exponents are first added within integers. The four-fold tensor eliminates the Pauli multiplication phase, so $J$ is an orthogonal projection. For $x,y\in G^4$,

$$
J_{x,y}=D^{-1}\mathbf 1_{\oplus_i x_i=0}\,
 \mathbf 1_{\exists v\in G,\ \forall i,\ y_i=x_i\oplus v}.
 \tag{21.1}
$$

In fact, the translation part determines $\xi$, and the sum over all $\eta$ yields the first condition. Therefore, $J$ is symmetric.

Let $\Lambda=\operatorname{diag}(\mu_0,\ldots,\mu_{D-1})$ be the spectrum-end zero-padding, and $T=U\Lambda V^{\mathsf T}$ be the coefficient matrix of the states. From $\langle P\otimes Q\rangle=\operatorname{tr}(T^\dagger P T Q^{\mathsf T})$ and $J^{\mathsf T}=J$, we obtain

$$
F_2=D^2\operatorname{tr}\!\left(J T^{\otimes4}J(T^\dagger)^{\otimes4}\right)
 =D^2\operatorname{tr}(J_U H_0 J_{\bar V}H_0),
$$

Where $H_0=\Lambda^{\otimes4}$, $J_U=(U^\dagger)^{\otimes4}JU^{\otimes4}$. For $H_0^{1/2}J_U H_0^{1/2}$ and $H_0^{1/2}J_{\bar V}H_0^{1/2}$, apply the Hilbert–Schmidt inequality. The right-hand side is at most the geometric mean of the two paired strategy values. Any such value has the form

$$
D^2\operatorname{tr}(J M^{\otimes4}J M^{\otimes4}),\qquad M=U\Lambda U^\dagger.
$$

Write $\mu_D=0$, $P_s$ is the projection onto the column indexed by $s$ of $U$ in the span space. Expanding $M=\sum_{s=1}^D(\mu_{s-1}-\mu_s)P_s$, all coefficients are non-negative. Therefore, we only need to handle each term individually.

$$
B=D^2\operatorname{tr}\!\left[J(P_1\otimes\cdots\otimes P_4)
                 J(Q_1\otimes\cdots\otimes Q_4)\right]. \tag{21.2}
$$

From now on, the subscripts only indicate position, and the eight projections can be completely independent. The value obtained by replacing each projection with the initial coordinate projection of the same rank is denoted as $N_{\rm CB}$. A stronger Theorem 21.2 , namely $5B\le 9N_{\rm CB}$, will be proved. As long as it holds, the summation yields Theorem 21.1. When the rank is zero, both sides are zero. Later on, assume the rank is positive throughout.

<a name="s143"></a>

## 143. An error bound for arbitrary Schmidt spectra

<a name="s143-00"></a>

Let $|\psi\rangle$ be a normalized pure state on $N=n_A+n_B$ qubits. Let $\mathcal P_n=\{I,X,Y,Z\}^{\otimes n}$ be only these $4^n$ Hermitian representatives. Write

$$
F_2(\psi)=2^{-N}\sum_{P\in\mathcal P_N}|\langle\psi|P|\psi\rangle|^4,\qquad
\mathcal M_2(\psi)=-\log_2 F_2(\psi).
$$

Arrange the Schmidt amplitudes in $\mu_0\ge\cdots\ge\mu_{r-1}>0$ order, let

$|\psi_{\rm CB}\rangle=\sum_{i<r}\mu_i |i\rangle_A|i\rangle_B$, the integer labels are padded with zeros in the high bits of binary on both sides. Let $F_{\rm CB}=F_2(\psi_{\rm CB})$, $F_*$ be the largest $F_2$, $\mathcal M_{\rm NL}=-\log_2 F_*$ on the local unitary orbit. Any complex local unitary operator is allowed throughout the text.

<a name="s143-01"></a>

### Theorem 21.1 (Computer-Assisted)

For every state above and every bipartition,

$$
F_{\rm CB}\ \le\ F_*\ \le\ \frac95 F_{\rm CB},\qquad
 0\le\mathcal M_2(\psi_{\rm CB})-\mathcal M_{\rm NL}(\psi)
 \le \log_2\frac95=0.8479969065\ldots<1.
$$

Therefore, by calculating the Pauli fourth moment at a fixed state, the original continuous optimization value can be confined to an explicit interval of length less than one bit. The left endpoint can be set equal, such as the product state. This does not imply $9/5$ optimality. Sierant’s conjecture 1 [R209](references.md#r209) requires reducing the factor to 1.

Open Quantum Problems E27 [R230](references.md#r230) sets improving $\log_2(7/3)$ as an intermediate goal, and records the exact computational upper bound of $\log_2(2.2992)$. If the minimum value of the twenty rank upper bounds $B_{20}$ is used, and when all eight ranks equal 43, the value is $43^4$. The reference count is only $1\,487\,389$, resulting in a ratio exceeding 2. Appendix S1 verifies this integer. This example limits the use of $B_{20}$ alone, and no positive lower bound on the physical entropy difference is provided. Before obtaining an upper bound on the rank of the projection, the three sets of Pauli-related quantities are retained.

<a name="s147"></a>

## 147. Rearrangement and complementation in binary groups

<a name="s147-01"></a>

### Lemma 21.3

Let $h$ be a power of two at most $D$, with $h\le r_i\le 2h$. If the three projections have ranks $r_1,r_2,r_3$, then

$$
T\le h r_1r_2r_3\left(1+\prod_{i=1}^3(r_i/h-1)\right). \tag{21.7}
$$

<a name="s147-02"></a>

### Proof

Fix a binary bit order on $\Gamma$. Denote three non-negative functions.

$\mathcal C(f,g,k)=\sum_{x\oplus y\oplus z=0}f(x)g(y)k(z)$. First, it is noted that arranging the three function values in decreasing order of their numerical labels will not cause $\mathcal C$ to decrease. This is a special case of the function rearrangement theorem on binary groups [R231](references.md#r231).

Fix a non-zero direction $u$. Move the larger function value in each pair $x,x\oplus u$ to the smaller label. The smaller labels of each pair precisely form a subspace, i.e., set the highest non-zero bit in $u$ to 0. When the sum of the three cosets in the quotient group is zero, the XOR of these three smaller representatives must be zero. For each pair, take the function value $a_i,b_i$. The contribution of this group of three cosets to the sum is exactly

$$
\tfrac12\left(\prod_i(a_i+b_i)+\prod_i(a_i-b_i)\right).
$$

The exchange turns the second product into an absolute value. As long as a function still has an inverse, perform the above operation along the difference between these two labels. The sum of the label and function value for three functions strictly decreases, and the total number of arrangements is finite, so ultimately all three functions decrease.

The XOR convolution of two decreasing non-negative functions is also decreasing. If $x<x\oplus u$, and the smaller value $y$ is used for summation, then the difference between the convolution at these two points is

$$
\sum_y (f(y)-f(y\oplus u))(g(x\oplus y)-g(x\oplus y\oplus u))\ge0 ,
$$

Since $x,y$ all belong to the representative subspace just mentioned. Thus, when the other two functions are fixed, the third function with a total mass of 1 and subject to a pointwise upper bound can be filled sequentially from the first cell, at most partially filled, with zero in the remaining areas. This only increases or maintains the triple sum, and the new function remains decreasing. Treat the three functions one by one.

Take $m=D/h$, $c_i=r_i/D$. Due to $m c_i\ge1$, the three probability functions $f_i$ filled in are all supported by the subgroup $K$ composed of the first $m$ labels. Place $g_i=c_i-f_i\ge0$ on $K$. When a factor is always 1, the triple sum is the product of the total mass of the other two factors. Therefore, the expansion is

$$
0\le\mathcal C(g_1,g_2,g_3)
 =m^2c_1c_2c_3-m\sum_{i<j}c_ic_j+\sum_i c_i-\mathcal C(f_1,f_2,f_3)
 =\frac{1+\prod_i(mc_i-1)}m-\mathcal C(f_1,f_2,f_3).
$$

Restoring the factors in (21.6) proves the estimate. Only the probability cap and total mass were used. The rearranged probabilities need not be realized by projections. If one rank is $a<h$ and the other two satisfy $b,c\in[h,2h]$, apply $T\le a^2bc$ directly. This gives, after replacing that rank by $h$, exactly $(a/h)^2$ times the right side of (21.7). $\square$

<a name="s152"></a>

## 152. A counterexample to a rank-eight marginal relaxation

<a name="s152-00"></a>

This section is independent of the proof of Theorem 21.1. To determine whether the exterior power method for relevant parts can be advanced solely through row-by-row constraints, the scalar relaxation under examination is explicitly given below. The example only denies the sufficiency of this relaxation.

Divide the eight labels into the first five and the last three. Take the unnormalized amplitudes $(1,1,1,1,1,t,t,t)$, $0<t<1$. The following quantities are homogeneous octuples with respect to the amplitude. Normalization does not affect comparison. Using the four-element subset $A$ as a index, let $k(A)$ be the number of the last three labels, $x_A=t^{k(A)}$, given by $m_A=1/5$. Consider the row-wise restriction of the non-negative symmetric matrix $\xi$. For each label $i$, it is required.

$$
\sum_{B\ni i}\xi_{AB}\le m_A,\qquad
 \sum_{B\not\ni i}\xi_{AB}\le m_A.
 \tag{21.14}
$$

The sum of these $m_A$ is 14. The upper sum of each triple is 1, the total sum of each five-element set is 1, the total sum of each six-element set is 3, the sum passing through a specified point is 2, and the sum passing through a specified point in each seven-element set is 2. They are obtained by direct counting.

Grouped according to $k=0,1,2,3$, the total mass of $m$ in each group is $w=(1,6,6,1)$, and the group size is $n_k=5w_k$. Take

$$
R=\begin{pmatrix}
 1&0&0&1\\
 0&9&0&0\\
 0&0&9&0\\
 1&0&0&1
 \end{pmatrix},\qquad
 \xi_{AB}=\frac{R_{k(A),k(B)}}{n_{k(A)}n_{k(B)}} .
$$

Let $r_k=\sum_j R_{kj}$, $s_k=\sum_j jR_{kj}$. Due to the homogeneity within the group, (21.14) is equivalent to

$s_k,3r_k-s_k\le3w_k$ and $4r_k-s_k,r_k+s_k\le5w_k$. Substituting $r=(2,9,9,2),\ s=(3,9,18,3)$ results in the equality for each term.

The fourteen affine planes are grouped into $k$ groups, totaling $1,6,6,1$ planes. The last three points lie in the same plane, which uniquely defines that plane. Each pair belongs to three planes, and each point lies in seven planes. Thus, $\sum_A m_A x_A^2$ equals the plane weights of the computational basis. However

$$
x^{\mathsf T}\xi x-\sum_A m_Ax_A^2-14t^3
 =3t^2(1-4t+t^2)>0\qquad(0<t<2-\sqrt3).
$$

At $t=1/5$, it exceeds $18/625$. In particular, even when the linear sum reaches the calculated base value, (21.14) is still insufficient to derive the required quadratic form comparison. It has not been proven that this matrix can be generated by any quantum projection. The constraints retained here even allow $\sum_{A,B}\xi_{AB}=22$ to differ from $2\sum_A m_A=28$. If we follow this approach in the future, cross-row compatibility or additional operator relations are required. This example does not affect the spectral conclusions obtained by using other operator constraints on related parts.