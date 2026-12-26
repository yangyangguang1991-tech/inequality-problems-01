# Supporting arguments

Section numbers serve as locators within the volume. The following result and its proof appear in the [article](article.md) and [typeset paper](article.pdf).

A comparison at integer orders uses the largest rank in a pair of initial intervals to improve the count of binary translations. The comparison applies to unrestricted local unitaries. It does not imply exact optimality.

PC-IP-01-029 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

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

<a name="s165"></a>

## 165. Quotient compression and a second-order constraint

<a name="s165-00"></a>

To further tighten the probability upper limit in [Section 147](proof.md#s147), let $P$ be a rank $r$ projection in the $D=2^n$-dimensional space, and $f_x=\operatorname{tr}(PW_x)/r$, $L=D/r$, $\pi_P(x)=f_x^2/L$. Let $E(r)$ represent the XOR zero count when all four thresholds in [Section 151](proof.md#s151) equal $r$.

$$
\sum_x [\pi_P(x)-1/(2L)]_+\le E(r)/(2r^3).
$$

In fact, for the mixed state $P/r$, the two expectation squared sum bounds given by anticommutation still hold. Therefore, all terms of $f_x^2>1/2$ lie within a certain maximal commuting group $H$. In their common eigenbasis, $f_x$, after each term changing sign, is the Walsh transform of the probability vector $q=\operatorname{diag}(P)/r$. Using $(z-1/2)_+\le z^2/2$, the left-hand side is at most $\sum_{x\in H}f_x^4/(2L)$. This expression is convex with respect to $q$, $q_i\le1/r$, and has a total sum of 1. The poles are uniformly distributed on a subset of size $r$, as the two components that do not reach the endpoints can be perturbed oppositely. At this point, the fourth-order sum equals $D/r^4$ multiplied by the four-bit XOR zero count of that subset. This count is maximal in the initial phase, and can be obtained via the same-direction pairing sorting in [Section 147](proof.md#s147). The even checksum of the four hypercubes remains equal to the product of the sums of each pair plus the product of the differences between the pairs, divided by two. This can be substituted in. This additional constraint is not used to claim a smaller universal second-order constant than that in [Section 143](proof.md#s143).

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

<a name="s168"></a>

## 168. Minimal failure dimensions and numerical examples

<a name="s168-01"></a>

### Two examples in the smallest dimension of failure

[Section 159](proof.md#s159) proves all counterexamples are obtained via small parameters. To avoid the need for readers to choose infinitesimal values, Appendix T3 also provides the following specific amplitudes, which only require swapping the last two labels. Take $m=d$, $x=0,\ldots,2^{m-1}-1$. Let $h_0=r_0$, $h_x=1$ when $x$ is a power of two, $h_{2^{m-1}-1}=-1$, and the rest be zero. Arrange them in the order of $2x,2x+1$.

$$
2^B-3r_0 x+h_x,\qquad 2^B-3r_0 x-h_x.
$$

Finally, normalization is performed. The entropy in the original order is strictly less than the sorted entropy. Parameters:

| Rényi order | Number of qubits per side $d$ | $r_0$ | $B$ |
| --- | --- | --- | --- |
| $1$ | 4 | 8 | 26 |
| $3/2$ | 5 | 4 | 48 |
| $5/2$ | 7 | 6 | 48 |

The last two items directly compare the sums of integers with equal powers. The first item eliminates the normalization factor using equal quadratic moments, and only the $\sum z^2\ln z$ value of the Walsh modulus $z$ needs to be compared. The zero term is omitted. Write $z=2^j t$ and $1\le t<2$. For $t$ and the natural logarithm of 2, use $y=(t-1)/(t+1)$, and take $2\sum_{i=0}^{109}y^{2i+1}/(2i+1)$. Due to $y\le1/3$, the remainder multiplied by $2^{288}$ is less than 1. Each term of the series is rounded down individually, and 111 is added to the end to yield a strict upper bound. The program subtracts the lower bound in the original order from the sorted upper bound, and still obtains a positive number.

<a name="s168-02"></a>

### Verification Scope

Appendix T1 and T2 are the finite parts proven in [Sections 166](proof.md#s166)–167, which can be stored separately in order and run independently using Node.js. Together, they contain 359 certificates, checking 15,519 coordinates or constants. T3 also verifies the three states in [Section 157](proof.md#s157) and the above table. T4 directly expands the four Pauli matrices of a single bit at $m=4,6,8$, checks the phase, orthogonality, and self-orthogonality of (T6) item by item, compares 210 sets of thresholds, and uses nine weighted examples to contrast with the sum of codewords in (T2). T3 and T4 are additional verifications. The universal quantifiers in the analytical conclusions are provided by proofs in each section. [Sections 166](proof.md#s166)–167 use Sierant's Proposition 2 and equation (42) [R222](references.md#r222), Corollary 4 of Appendix C [R223](references.md#r223) and the projection constraints in [Section 134](proof.md#s134). The main results of [Sections 154](proof.md#s154)–165 require no external computer certificates.

<a name="s168-03"></a>

### Literature relationships

Liu–Cui [R241](references.md#r241)’s computational basis statement and Sierant [R242](references.md#r242)’s second-order conjecture provide the background for the problem. Donahue’s Part Three [R232](references.md#r232) discusses the main order and tensor product of two physical qubits, and points out the obstacles to cross-part joint rotation. [Section 156](proof.md#s156) retains the global rank two, allowing arbitrary registers and zero ancillary qubits. [Section 157](proof.md#s157) allows for three combined rotations, providing an example where no unified optimal state exists.

The symbol-removal method in [Sections 158](proof.md#s158)–159 belongs to the finite group case of the Hardy–Littlewood upper bound problem [R243](references.md#r243). The fixed-version [R244](references.md#r244) of the Nistal project has reported the actual Pauli model, full-dimensional order classification, explicit witnesses, and formalization. Here, the critical order is given per side length, and higher-order results are extended to all local unitary operators with fixed spectrum. [Section 160](proof.md#s160) uses the stabilizer code normal form. [Sections 166](proof.md#s166)–167 address cases highlighted in E27 [R230](references.md#r230), drawing on Kang's three-qubit versus three-qubit work [R237](references.md#r237), the operator constraints and the counterexamples to the relaxation.

<a name="s168-04"></a>

### The size of an embedding

A rank restriction counts nonzero Schmidt amplitudes. A restriction on the register also bounds the ambient dimension in which a competitor may choose its orthonormal frames. These are distinct hypotheses.

<a name="s168-05"></a>

### Dependence on the spectrum

The threshold in Theorem 22.1 depends on the given spectrum, and no fixed high-order threshold covering all spectra is provided. Theorem 22.2 only fully classifies synchronous permutations. The unrestricted order-two comparison at rank eight is due to [Saturnboots](https://github.com/Saturnboots/quantum-research-notes/tree/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight). The higher-order comparison for arbitrary spectra is a different question.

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

<a name="s151"></a>

## 151. Six ranks and fourteen planes on a common scale

<a name="s151-00"></a>

Now $H\le b\le c\le e<2H$. Points with a threshold less than $2H$ are called restricted points. The selected basis contains four restricted points, so the values of the remaining points are all less than $2H$.

<a name="s151-01"></a>

### Four or five points

When only four points are restricted, these four points form an affine basis, hence $N_{\rm CB}=abce$. Five restricted points must consist of one plane and one point outside the plane. In fact, the remaining three points determine a plane, and a parallel other surface is completely restricted. The three smallest points within the surface, according to rank, together with the restricted point outside the surface, form a basis. The fourth threshold within the surface is reduced to the third, and the resulting count is at least the product of three basis ranks as given by (21.10), i.e., $2/3$. The point outside the surface is independent. Therefore $B/N_{\rm CB}\le3/2$.

<a name="s151-02"></a>

### At least six points

In the counting upper bound, remove the two points with the highest rank, and pair them according to the difference between these two points. In the counting lower bound, reduce both thresholds to the sixth smallest rank, i.e., the maximum value of the six remaining ranks. Both operations are applied independently.

First, handle the exceptions with minimal rank $a<H$. All other thresholds lie between $H$ and $2H$. Fix the value at the minimum point $x<H$, and for the value at each point $f(v)$, denote it as $s(v)=\lfloor f(v)/H\rfloor$. This is an affine function taking values in $\mathbb F_2$. When $H=D$, the same counting applies within a larger binary group. By adding the affine function $(1+s(v))x$, the minimum point becomes 0, while the values with a high bit of 1 remain unchanged, and those with a high bit of 0 still remain in the lower half. The operation is reversible. Therefore, the reference lower bound is exactly $a/H$ times that of replacing $a$ with $H$. The upper bound in (21.5) also changes exactly by this ratio. According to the last paragraph of [Section 147](proof.md#s147), the upper bound of the triple sum containing $a$ multiplied by $(a/H)^2$ yields $a/H$ after geometric meaning. This is merely a comparison of numerical bounds. No actual projection needs to be changed.

Thus, the six positions to be retained can be denoted as $z_i=H+u_i$, $0\le u_0\le\cdots\le u_5\le H$. The remaining two thresholds are both $z_5$. The six positions form three pairs, totaling $5\cdot3\cdot1=15$ combinations. Write

$$
L(i,j,k)=z_i z_j z_k(H^3+u_i u_j u_k).
$$

Each pair selects one endpoint to form a triple $I$, and the other endpoint forms $I'$. Swapping the two triples does not produce a new boundary, hence there are four possibilities. From (21.6) and (21.7),

$$
B\le\min\left(p,\ \min_{I}\frac{\sqrt{L(I)L(I')}}{H^2}\right). \tag{21.11}
$$

Let $E(t_1,t_2,t_3,t_4)$ be the number of the four ordered non-negative integers that are each less than the threshold and have an XOR of zero. Let $u(v)$ be the portion of the new threshold exceeding $H$ at each vertex. Consider the highest-bit classification of the affine mapping $f$. All zeros yield $H^4$. There are exactly fourteen non-constant positions, and points with a 1 in the high bit form an affine plane $P$. The low positions within the plane are constrained by four tail segment thresholds and are XORed to zero. Any in-plane point has $H$ different low positions extensions. Ignoring the non-negative contributions of all ones, we obtain

$$
N_{\rm CB}\ge Hm,\qquad
 m=H^3+\sum_{P} E\big((u(v))_{v\in P}\big). \tag{21.12}
$$

Six of the fourteen planes contain two complete pairs of points, i.e., two pairs chosen from four pairs including the deleted point pairs. The other eight planes each contain one point per pair. In the direction quotient space, the three retained point pairs correspond to three distinct points. Thus, by specifying which endpoint of each of these three pairs is chosen, the fourth choice is uniquely determined. Since the two thresholds in the pair are equal, the counting depends solely on the retained pairs.

<a name="s151-03"></a>

### Finite coverage

At the upper end of each block, obtain $p,L$. At the lower end, obtain $m$. Just verify each pair.

$$
5p\le9Hm\qquad\text{ or there is a family  }I\text{  such that  }\quad
 25L(I)L(I')\le81(H^3m)^2. \tag{21.13}
$$

For each coordinate, both the upper and lower bounds expressions are monotonic. $E$ decreases by 8 under synchronous doubling, so the two comparisons are respectively homogeneous of fourth and twelfth degree. Appendix S2 starts from $H=1$, and all six tail segments begin at $[0,1]$. It is divided according to the relative width of the actual rank, using the same ordered truncation and binary scaling from [Section 150](proof.md#s150). Once the pairing is established in the parent block, all subblocks inherit this conclusion.

$E$ Bit-by-bit recursion. When the threshold is zero, the value returns to 0. When the threshold equals the current group size, its value is uniquely determined by the other three free parameters. In all other cases, the four highest bits are divided into eight patterns with an even number of 1s, and the lower threshold is recursively applied. The cache key in the appendix is the sum of four $2^{\text{ index }}$ values. Only the subscript 5 can be repeated. The lower five bits have no carry, thus no confusion between different multisets occurs.

The tree has $577\,726$ leaves, with the deepest level being 38, and the maximum value being $H=1024$. The first method clears $844\,246$ nodes in pairs, while the second method clears $5\,542\,185$ additional nodes. Each $E\le H^3$ and $m\le15H^3$... The program uses ordinary numerical operations. The integer product does not exceed $\max(5\cdot2048^4,135\cdot1024^4)<2^{53}$, and division is exact. All larger comparisons use BigInt. The two trees together contain $706\,660$ leaves, covering an infinite number of sets of integer ranks. Using (21.11)–(21.13), we obtain $5B\le9N_{\rm CB}$. Combining this with the previous two sections and [Section 144](proof.md#s144), both Theorem 21.2 and Theorem 21.1 are proven. $\square$

<a name="s151-04"></a>

### Manual verification of old ratios

Let $E(t)$ be the above count with four equal thresholds, and $N(t)$ be the reference count with eight equal thresholds. For the powers $h$ and $0\le t<h$, keeping the full one contribution, we obtain

$$
E(h+t)=h^3+6ht^2+E(t),\qquad N(h+t)=h^4+14hE(t)+N(t).
$$

From $E(1)=N(1)=1$, we obtain $E(3)=21,\ N(3)=45,\ E(11)=965,\ N(11)=6493$, and thus $N(43)=1\,487\,389$. The old ratio in this example is approximately $2.298525$. The larger old ratio reported by Donahue, [R233](references.md#r233), will only further limit the old method.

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

<a name="s150"></a>

## 150. Fifteen ranges across different scales

<a name="s150-00"></a>

Now let $0\le i,j\le3$ and $i+j>0$. By (21.9), if $a<H$, then in the ratio $abce/F_4$, it can be directly replaced by $H$. With $H$ as the unit, the four ranks are sequentially related.

$$
l=(1,1,2^i,2^{i+j})\quad\text{ and }\quad u=2l
$$

Between them, and non-decreasing. Each initial closed interval is used according to the following proof rules.

- If $5\prod u_k\le9 F_4(l)$, the current block passes. Since both the numerator and denominator are monotonically increasing with each coordinate, it is safe to take the upper endpoint for the numerator and the lower endpoint for the denominator. When the actual rank differs from the unit of the endpoints, both are expressed in a finer binary unit, and the common factor is eliminated using homogeneity in [Section 148](proof.md#s148).

- Otherwise bisect the coordinate of greatest relative width $(u_k-l_k)/l_k$, breaking ties by the largest index. If the midpoint is nonintegral, first double all endpoints. For the left child cap the upper endpoints through that coordinate at the midpoint. For the right child raise all lower endpoints from that coordinate on to at least the midpoint. This covers every ordered point.

- $F_4$ The computation directly reads in the eight binary linear forms of (21.8). The set of constraints where the prefix remains equal from high to low is recorded bit by bit. Each bit has sixteen base value options. If the selected bit exceeds the threshold bit, the constraint is discarded. If it is less, the equal set is exited. After the last bit, only the count with an empty set is taken to ensure all values are strictly less.

Appendix S1 operates in increasing order with $i$ as the outer layer and $j$ as the inner layer. There are fifteen leaflets.

$$
\begin{matrix}
 -&20985&2527&1378\\
 86587&4155&1596&1149\\
 3605&1494&822&667\\
 1761&1053&640&515
 \end{matrix}
$$

Total $128\,934$: the deepest layer is 24, and the maximum integer endpoint is 1024. The counts and final comparisons use integers with arbitrary precision. Here, $i=j=0$: the rough estimate of the product of the four ranks may indeed be insufficient.

<a name="s148"></a>

## 148. The four-point benchmark and elimination at minimum rank

<a name="s148-00"></a>

In the eight points of (21.3), select the three points with the smallest rank in order, and then select the point outside the plane with the smallest rank. Choose points with the same rank. Let these four ranks be $a\le b\le c\le e$. Any three distinct points are affine independent, thus an affine basis is obtained. The value $x,y,z,w$ on the basis determines the remaining four values. The rank of the fourth point on the original plane is at least $c$, and the ranks of the remaining three points are at least $e$. Therefore

$$
B\le abce,\qquad N_{\rm CB}\ge F_4(a,b,c,e),
$$

Here, $F_4$ is the number of ordered quadruples that satisfy all the following constraints.

$$
\begin{gathered}
 x<a,\quad y<b,\quad z<c,\quad w<e,\quad x\oplus y\oplus z<c,\\
 x\oplus y\oplus w<e,\qquad x\oplus z\oplus w<e,\qquad y\oplus z\oplus w<e .
 \end{gathered} \tag{21.8}
$$

Counting can be performed on any sufficiently large binary group, with all base values being restricted, and the high bits automatically becoming zero. All thresholds are multiplied by powers of two $s$, and the high bits satisfy the original constraints. Four base values each gain $s$ independent low bits, hence the counting is multiplied by $s^4$.

The following approach to elimination of the minimum rank stems from Donahue’s four-dimensional counting reduction [R232](references.md#r232). Let $H$ be the largest power of two not exceeding $b$. If $a\le H$, then

$$
F_4(a,b,c,e)=(a/H)F_4(H,b,c,e). \tag{21.9}
$$

For verification we give an explicit bijection. Fix $x<H$. Divide $y,z,w$ by $H$ to obtain quotients $Y,Z,W$ and the respective low-bit remainders. Denote the quotient of threshold $b,c,e$ by $\beta,\kappa,\epsilon$. Exclude a block whenever a value quotient exceeds the corresponding threshold quotient. A smaller quotient leaves the low bits free. Call the constraint tight in case of equality. All threshold quotients are positive.

Choose a binary linear functional $\lambda$ on $\langle Y,Z\rangle$. When $Y=\beta$ is required, $\lambda(Y)=1$ must be satisfied. When $\kappa\in\{Z,Y\oplus Z\}$ is required, $\lambda(\kappa)=1$ must be provided. At most two non-zero vectors can be specified, and if they are distinct, they are linearly independent, so a suitable choice always exists. Replace $x$ with 0, and XOR the lower bits of $y,z$ with $(1+\lambda(Y))x,(1+\lambda(Z))x$ respectively, using binary modulo operations for the coefficients. If some $e$ constraint is tight, then the lower bits of $w$ are XORed with $\lambda(\epsilon\oplus W)x$. Otherwise, nothing changes. In the former case, $\epsilon\oplus W$ must be present in $\{0,Y,Z,Y\oplus Z\}$.

Now, the tight $b,c$ constraint remains at a low position due to the specified functional value. Among the four expressions involving $e$, except for the change in $w$ itself, the changes at lower positions are in order of $0,\lambda(Y)x,\lambda(Z)x,\lambda(Y\oplus Z)x$, which cancel out the changes in $w$ in the tight constraint. The quotient remains unchanged, and block-by-block operations are reversible. This proves that each fixed $x<H$ has the same number of extensions, yielding (21.9).