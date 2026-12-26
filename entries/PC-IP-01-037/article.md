# Threefold quantum convolution and mixed moments

Yang-Guang Yang

## Question

How concentrated can threefold convolution be under eigenvalue caps on its inputs?

## Result and approach

For positive contractions $A,B$ in dimension $d$, let $\operatorname{tr}A=p$ be a power of two, $2p\le d$, and $\operatorname{tr}B=r$ with $p\le r\le2p$. With one representative of each Pauli label, the proposed sharp bound is
$$
 d^{-1}\sum_W\operatorname{tr}(AW)^2\operatorname{tr}(BW)^2\le p\bigl(p^2+(r-p)^2\bigr).
$$
For example, let $A$ select a stabilizer code of rank $p$ and let $B$ be its projection plus $(r-p)/p$ times a parallel orthogonal projection. Character orthogonality gives equality. The convolution arguments treat related constraints on density operators and distinguish a largest-eigenvalue bound from a sum of leading eigenvalues. For four unequal traces a dyadic packing condition suffices to attain the product of the three smaller traces. If the fourth trace is below the next integer after the ceiling of the third trace, a divisibility criterion is necessary and sufficient for product saturation. Through three qubits we find the maximum and classify equality for all four prescribed spectra. For simple top eigenvalues the stability exponents are sharp even with arbitrary lower multiplicities. A joint condition on the spectral drops applies in every dimension.

## Scope and attribution

The repeated-input assumptions, normalization of the convolution and allowed output ranks vary between results. They are stated separately.

## Four independently chosen contractions

Let $p\le d$ be a power of two and $0\le r\le d$. Write $r=mp+u$ with $0\le u<p$. For positive contractions $A_1,A_2$ of trace $p$ and $B_1,B_2$ of trace $r$ on the same register of dimension $d$, the exact maximum is

$$
\max \Phi_d(A_1,A_2,B_1,B_2)=p(mp^2+u^2).
$$

No common eigenbasis is imposed. Apply Cauchy–Schwarz to the real Pauli coefficient lists with entries $\operatorname{tr}(A_jW)\operatorname{tr}(B_jW)$. Each normalized squared norm is $\Phi_d(A_j,A_j,B_j,B_j)$. By (AL2) in Section 374 with $\sigma=A_j/p$ this is at most the displayed value.

For equality take the first two inputs to be the diagonal projection on a binary subgroup $H$ of size $p$. Choose the other two equal and diagonal with $m$ full cosets and mass $u$ in one remaining coset when $u>0$, with entries between zero and one. The diagonal XOR formula gives $p$ times the sum of squares of the coset masses. This proves attainment for every real $r$. For $r>0$ equality requires both squared norms to be maximal and the coefficient lists to agree since their identity entries are both $pr>0$. These conditions also suffice.

Write $v_j$ for the coefficient list divided by $\sqrt d$ and $M=p(mp^2+u^2)$. The loss is exactly

$$
M-\Phi_d(A_1,A_2,B_1,B_2)=
\tfrac12[(M-\|v_1\|^2)+(M-\|v_2\|^2)+\|v_1-v_2\|^2].
$$

This extension uses two matching trace pairs. A sharp estimate for four arbitrary traces would require another argument.

## A sharp range with four unequal traces

Let $0\le a\le b\le c\le e\le d$ be the traces of four independently chosen positive contractions on the same register. If there is a power of two $p\le d$ with
$$
\left(\lceil a/p\rceil+\lceil b/p\rceil+\lceil c/p\rceil-2\right)p\le e ,
$$
then the exact maximum of the four-linear moment is $abc$. In particular it suffices that $b\le p$ and $p\lceil c/p\rceil\le e$. There is no matching requirement on the traces. We first give a special case of necessity. The Pauli support argument below establishes necessity at all traces.

**Proof.** Replacing the fourth input by identity bounds the value by $abc$ by positivity in Section 374. Zero traces are immediate. If the left side would require more than $d$ labels the sufficient condition cannot apply. Otherwise use diagonal lists filling initial binary labels with ones, then a possible fractional value, for each of the first three traces. Partition the labels into cosets of size $p$ by their high bits. The three occupied coset indices are nonnegative integers strictly below the three ceilings. Their bitwise XOR is at most their ordinary sum, hence is at most the sum of the ceilings minus three. The low bits are unrestricted. Thus every triple XOR lies among the first $(\lceil a/p\rceil+\lceil b/p\rceil+\lceil c/p\rceil-2)p$ labels. Put ones there in the fourth input and fill any remaining trace arbitrarily within the cap. The diagonal XOR sum is exactly $abc$.

More generally, for any fixed positive first three inputs, the dependence on the fourth is $\operatorname{tr}(KB)$ for a positive matrix $K$ of trace $abc$, by the same positivity. Attainment of $abc$ is equivalent to the fourth input acting as identity on the range of $K$, since $\operatorname{tr}(K(I-B))=0$ is equivalent to $(I-B)^{1/2}K^{1/2}=0$. Thus the least fourth trace allowing equality for those inputs is $\operatorname{rank}K$.

## A necessary and sufficient condition up to the next integer rank

Let $0<a\le b\le c\le e\le d$ and $n=\lceil c\rceil$. If $e<n+1$, the product $abc$ is attainable exactly when
$$
e\ge n\quad\text{and there is a power of two }p
\text{ with } b\le p,\quad p\mid n .
$$
In particular if $n$ is odd this requires $b\le1$. Failure of the criterion gives a strict gap by compactness. If $a=0$ the product is always attained.

**Proof.** Sufficiency follows from the preceding packing construction since $p\lceil c/p\rceil=n$ for $p\mid n$. For necessity write $A,B,C,E$ for the four positive contractions and $U,V,W$ for the ranges of the first three. With one Hermitian representative $T$ per Pauli label the matrix paired with $E$ is
$$
K=\frac1d\sum_T \operatorname{tr}(ATBT)\,TCT.
$$
Indeed expand in the Pauli basis. Conjugation by $T$ multiplies each label by its commutation sign with $T$ and summing the products of two such signs gives $d^2$ for equal labels and zero otherwise. This gives the stated normalized four-linear moment. The weights are nonnegative since $\operatorname{tr}(ATBT)=\|A^{1/2}TB^{1/2}\|_F^2$, and their sum before division by $d$ is $dab>0$.

For equality $E$ must be identity on the range of $K$. That range is the span of $TW$ for labels of positive weight, since all summands are positive. In particular
$$
n\le\dim W\le\operatorname{rank}K\le e<n+1 .
$$
Thus $e\ge n$, and all these images coincide. Fix a positive label $T_0$. In the binary Pauli label space modulo scalar phases let $H$ be the subspace generated by the differences of positive labels from $T_0$. Then $W$ is invariant under every representative of $H$, by equality of the images.

For $u\in U$ and $v\in V$ the rank-one operator $uv^*$ has Pauli coefficients supported on the coset $T_0+H$. Indeed zero weight implies $U\perp TV$. Consequently $T_0uv^*$ belongs to the complex span of the representatives of $H$. Every representative in the symplectic orthogonal $L=H^\perp$ commutes with all these rank-one maps. A Hermitian Pauli commuting with $xy^*$ for nonzero $x,y$ must have both vectors as eigenvectors of the same sign, by comparing ranges for the map and its adjoint and then the commutation equation. Fixing one variable at a time shows that each such Pauli acts by a common sign on $T_0U$ and $V$. In particular all representatives of $L$ commute with one another since anticommuting Paulis cannot have a common eigenvector.

Take independent generators of $L$. Their joint sign spaces all have dimension $p=d/|L|$, by expanding the product of their sign projectors and taking traces. Every nonempty generator product has nonzero label and trace zero. Thus $p$ is a power of two and $\dim V\ge b$ gives $p\ge b$. Finally the orthogonal projector onto $W$ commutes with $H$ by invariance under its unitary representatives. Its Pauli expansion is therefore supported on $L$, since conjugating by each element of $H$ fixes exactly the commuting labels. It is scalar on every joint sign space and has rank a multiple of $p$. This rank is $n$, as required. The proof uses coincidence of the images and does not assume it when the fourth trace can afford another full dimension.

## Complementary traces and a fractional interval

Let $M(a,b,c,e)$ denote the maximum of the four-linear moment with the indicated traces in fixed register dimension $d$. By symmetry the traces may be permuted. For $0<a\le b\le c\le e\le d$ put $u=d-e$ and $v=d-c$. Then
$$
M(a,b,c,e)=ab(c-u)+M(a,b,u,v).
$$
In particular if the four numbers $a,b,u,v$, placed in increasing order, satisfy either product-saturation criterion above, the maximum is $ab(c-u)$ plus the product of the three smallest of these numbers. If $v<b$ and $u>0$ the product $abc$ is impossible, since $M(a,b,u,v)\le auv<abu$. Whenever $a,u,v\le p\le b$ for a power of two $p$, the sharp deficit is $au(b-v)$.

**Proof.** Replace the last two inputs by their complements and expand. An identity input leaves just the trace product of the other three, since only the identity Pauli survives. Complementation is a bijection of the respective feasible sets. This proves the identity and all consequences using the previous packing construction. Zero complementary traces give a zero residual maximum.

There is also an exact expression whenever $0<a\le b\le1$ and $b\le c\le e$. Let $k=\lfloor c\rfloor$. Then
$$
M(a,b,c,e)=ab\big(k+(c-k)\min(1,e-k)\big).
$$
Indeed the positive Pauli expansion with the first two inputs fixed expresses the output as a weighted sum of $TCT$ with total weight $ab$. For each term $\operatorname{tr}(TCT E)$ is at most the scalar product of the decreasing eigenvalue lists of $C$ and $E$ by trace rearrangement. The largest scalar product under the two trace caps is obtained by filling both lists from the first index, first holding one list fixed and then the other. This gives the stated upper bound. For equality put $A,B$ on the same computational basis vector with respective masses $a,b$, and use the filled diagonal lists for $C,E$. In the XOR formula the first two indices cancel. This includes the range $c\le e<\lceil c\rceil$ where fractional traces give a strictly positive deficit.

## Exact support and product saturation at all traces

Consider positive contractions $A,B,C,E$ on a register of dimension $d=2^s$, with the four respective traces $a,b,c,e$. One Hermitian Pauli $T$ for each of the $d^2$ labels is obtained from tensor products of the identity and the three single-qubit Pauli matrices. On a computational basis vector indexed by a binary string $j$, a label $(u,v)$ acts, up to a unit phase, by the sign $(-1)^{v\cdot j}$ and translation $j\mapsto j\oplus u$. Write
$$
\Phi(A,B,C,E)=\frac1d\sum_T
\operatorname{tr}(AT)\operatorname{tr}(BT)\operatorname{tr}(CT)\operatorname{tr}(ET).
$$
The normalization uses ordinary traces. The threefold convolution $K$ is defined by the equations
$$
\operatorname{tr}(KT)=\operatorname{tr}(AT)\operatorname{tr}(BT)\operatorname{tr}(CT).
$$
Thus $\Phi=\operatorname{tr}(KE)$ by orthogonality. To see its positive representation, let $\chi_T(P)$ be the sign in $TPT=\chi_T(P)P$. As functions of the label of $T$ these are the distinct binary characters, since a nonidentity Pauli anticommutes with some Pauli. Expansion in the orthogonal Pauli basis gives
$$
\operatorname{tr}(ATBT)=d^{-1}\sum_P\chi_T(P)\operatorname{tr}(AP)\operatorname{tr}(BP).
$$
Multiplying by $TCT/d$ and summing over $T$ gives the expression for $K$ used below. For diagonal inputs it is ordinary binary convolution of the three lists of diagonal entries. This follows either by Fourier inversion on the diagonal labels or by summing first over the modulation bits.

For the quantum convolution framework see [Bu, Gu and Jaffe](https://arxiv.org/abs/2306.09292). For the classical binary sumset formula see [Eliahou and Kervaire on the Hopf-Stiefel function](https://www.sciencedirect.com/science/article/pii/S072308690500006X). The proof below treats the passage to supports of arbitrary complex subspaces.

**Theorem.** Fix a qubit register of dimension $d=2^s$. Let $0<a\le b\le c\le e\le d$. The maximum of the four-linear moment over independently chosen positive contractions with these traces equals $abc$ if and only if
$$
e\ge\min_{p\in\{1,2,4,\ldots,d\}}
p\big(\lceil a/p\rceil+\lceil b/p\rceil+\lceil c/p\rceil-2\big).
$$
If this fails the maximum is strictly smaller. The minimum on the right is also the smallest possible rank of the positive threefold convolution of the first three matrices. The result decides product saturation for all real traces. The numerical value of the maximum below the product still requires a separate optimization.

We prove a support bound for Pauli coefficients of rectangular families of rank-one operators. It accounts for cancellations between the two blocks of a qubit. The proof uses the elementary polynomial method for binary sumsets, in the spirit of [Alon's Combinatorial Nullstellensatz](https://doi.org/10.1017/S0963548398003411). We give all details of the required finite-set argument.

### Binary initial intervals

Identify the integers $0,\ldots,d-1$ with binary vectors, using leading zeros when needed. Write $\oplus$ for bitwise addition modulo two, $I_a=\{0,\ldots,a-1\}$ for integral lengths, and $\mu(a_1,\ldots,a_j)$ for the size of the sum of the $j$ initial intervals. A zero length gives zero. For positive lengths their sum is itself an initial interval and
$$
\mu(a_1,\ldots,a_j)
=\min_{p\in\{1,2,4,\ldots,d\}}
p\left(\sum_{i=1}^j\lceil a_i/p\rceil-j+1\right).
$$
Indeed, from a representation of a number, any smaller number can be obtained by looking at the highest changed bit. Clear that bit in one summand having a one there and vary its lower bits arbitrarily. The summand decreases. For each dyadic $p$ the high bits of any sum are at most $\sum_i\lfloor(a_i-1)/p\rfloor$ in ordinary integer order after division by $p$. If the integers $a_i-1$ have disjoint sets of one bits, their sum attains the bound from $p=1$. Otherwise choose the highest bit with at least two ones among the summands, and let $p$ be twice its place value. Keep all higher bits, leave exactly one of these ones, and use a summand whose bit was cleared to realize every desired lower bit. The maximum attains the bound for this $p$.

For any two binary sets $A,B$ of sizes $a,b$ their sum has size at least $\mu(a,b)$. For nonempty sets choose $i<a,j<b$ realizing the largest initial-interval sum. By clearing common one bits in both we may take them disjoint in bits, so $i+j=\mu(a,b)-1$. Regard the binary space as the additive group of the field of $d$ elements when $d\ge2$. If the sumset has size at most $i+j$, choose a monic polynomial of degree $i+j$ vanishing on it. After substitution of $X+Y$, the coefficient of $X^iY^j$ is one in the field, since in characteristic two $(1+t)^{i+j}$ factors into the terms $1+t^{2^k}$ for the one bits. But on a subgrid of $A\times B$ of size $(i+1)\times(j+1)$ this polynomial vanishes. The coefficient must be zero. Indeed the tensor product of the two leading-coefficient Lagrange functionals kills every monomial of total degree at most $i+j$ other than $X^iY^j$, which it sends to one. This proves the claim. The singleton space is immediate.

### A Pauli support inequality

For complex subspaces $U,V$ of the register define
$$
S(U,V)=\{P:\langle u,Pv\rangle\ne0\text{ for some }u\in U,\ v\in V\},
$$
using one Hermitian representative of each Pauli label. If $a=\dim U,b=\dim V$, then
$$
|S(U,V)|\ge d\,\mu(a,b).
$$
Equality is possible for all dimensions. For the two initial coordinate spaces the allowed translation bits are the binary sumset, and every choice of modulation bits is allowed.

**Proof by induction.** The one-dimensional case and the empty cases are immediate. Split off one qubit and write $d=2D$. For $i=0,1$ write $U_i$ for the projection of $U$ onto block $i$ as a subspace in dimension $D$, and $U_i^0$ for the vectors in that block which, extended by zero in the other block, belong to $U$. Define $V_i,V_i^0$ likewise. With $a_i=\dim U_i$ and $b_i=\dim V_i$,
$$
\dim U_i^0=a-a_{1-i},\qquad \dim V_i^0=b-b_{1-i}.
$$

For a translation bit $t\in\{0,1\}$ and a Pauli $P$ in dimension $D$, consider the two forms on $U\times V$
$$
L_i(u,v)=\langle u_i,Pv_{i\oplus t}\rangle .
$$
Up to phases the two modulation choices give $L_0+L_1$ and $L_0-L_1$. Count $P$ once in $M_t$ if at least one of these forms is nonzero, and once in $N_t$ if both are nonzero. Then
$$
|S(U,V)|=M_0+N_0+M_1+N_1 .
$$
Here $M_t$ is at least the support size for any one projected pair $U_i,V_{i\oplus t}$, since a nonzero form cannot disappear in both combinations over the complex numbers. Also $N_t$ is at least the support size for any such pair with either of its spaces replaced by the corresponding zero-extended space. Indeed a witness supported entirely in one block on either side makes the other summand vanish, and both modulation choices then survive.

Fix $j=0$ or $1$. Split an auxiliary binary set into halves of lengths $a_0,a-a_0$ and another into halves of lengths $b_j,b-b_j$. In each half use an initial interval of the indicated length in dimension $D$. The two halves of their binary sum have sizes
$$
\begin{aligned}
H_0&=\max\{\mu(a_0,b_j),\mu(a-a_0,b-b_j)\},\\
H_1&=\max\{\mu(a_0,b-b_j),\mu(a-a_0,b_j)\}.
\end{aligned}
$$
This uses nesting of initial intervals. The set bound gives $H_0+H_1\ge\mu(a,b)$. By induction $M_j\ge D H_0$, using the projected pairs $(U_0,V_j)$ and $(U_1,V_{1-j})$ and monotonicity in dimension. Also $N_{1-j}\ge D H_1$, using $(U_0,V^0_{1-j})$ and $(U_1^0,V_j)$. Thus $M_j+N_{1-j}\ge D\mu(a,b)$. Summing over $j$ proves the claim. The opposite translation in the second count is essential.

### From support to rank

Let $A,B,C$ be positive semidefinite matrices with ranges $U,V,W$ of dimensions $a',b',c'$. Set
$$
K=\frac1d\sum_T\operatorname{tr}(ATBT)\,TCT.
$$
The weight of $T$ is positive precisely for $T\in S(U,V)$ by the squared Hilbert-Schmidt norm of $A^{1/2}TB^{1/2}$. Thus $\operatorname{ran}K$ is the span of $TW$ over these labels. Write $r=\operatorname{rank}K$ and $X=(\operatorname{ran}K)^\perp$. The supports $S(U,V)$ and $S(X,W)$ are disjoint. There are $d^2$ labels, so the support inequality gives
$$
\mu(a',b')+\mu(d-r,c')\le d.
$$
To see the consequence directly, reflect $I_{d-r}$ by adding the all-ones label, obtaining $\{r,\ldots,d-1\}$. The sum of this last set with $I_{c'}$ is a terminal interval of length $\mu(d-r,c')$. It misses $I_{\mu(a',b')}$ by the displayed inequality. Since every label is its own inverse, the sum of $I_{\mu(a',b')}$ and $I_{c'}$ must miss $\{r,\ldots,d-1\}$. Hence
$$
r\ge\mu(a',b',c').
$$
For initial coordinate supports equality holds by the diagonal binary convolution formula. Fractional traces are realized by filling each initial list with ones up to its last occupied index and the remaining positive fraction there. The ranks are then the ceilings of the traces. Every positive contraction of trace $a$ has rank at least $\lceil a\rceil$, and similarly for the other two. Monotonicity and $\lceil\lceil a\rceil/p\rceil=\lceil a/p\rceil$ now give the claimed minimum rank.

Finally the trace of $K$ is $abc$. The fourth contraction can give $\operatorname{tr}(KE)=abc$ precisely when it is identity on the range of $K$. This is feasible at trace $e$ exactly when $e\ge r$. Compactness gives strict inequality if the criterion fails. If any trace is zero the moment vanishes.

**Further consequence.** For any odd number of positive inputs the matrix whose Pauli coefficients are the products of the respective coefficients is positive and has rank at least the size of the binary sum of the corresponding initial rank intervals. Indeed the three-input formula has these coefficients by character orthogonality. Iterate that formula and use monotonicity and associativity of the initial-interval sums. Initial coordinate supports attain the bound at every step.

## A quantitative form of the support bound

The strict loss below the product bound admits an explicit lower estimate. The constants below are small, but the estimates require no choice of minimizing subspaces. Put
$$
\gamma_1=1,\qquad
\gamma_{2D}=\frac{\gamma_D}{4}
\left(\frac{\gamma_D}{8}\right)^{4D}.
$$
For complex subspaces $U,V$ of dimensions $a,b$ in dimension $d$, at least $d\mu(a,b)$ Pauli labels satisfy
$$
\|\Pi_U P\Pi_V\|_{\rm op}\ge\gamma_d ,
$$
where $\Pi_U,\Pi_V$ denote orthogonal projections.

**Proof.** In dimension one the assertion follows directly. Repeat the block argument in dimension $2D$ for each translation bit $j$, with the following choice of large and small singular values. Consider the two coordinate maps from $U$ to block zero and from $V$ to block $j$. Each has at most $D$ positive singular values. With $\rho=\gamma_D/8$, one of the $2D+1$ disjoint intervals
$$
[\rho^{k+1},\rho^k),\qquad 0\le k\le 2D ,
$$
contains none of those values. Fix that $k$ and let $t=\rho^k$. On each domain take the spectral splitting for the squared coordinate map (its adjoint times itself). Call the subspace of singular values at least $t$ the large part and its orthogonal complement the small part. The zero singular values belong to the small part. A unit vector in the small part has designated coordinate norm below $\rho t$ and opposite coordinate norm at least $1/2$.

Use the designated projections of the large parts and the opposite projections of the small parts as four subspaces in dimension $D$. Their dimensions are $a_0,a-a_0$ and $b_j,b-b_j$ in the notation of the auxiliary binary sets, now with $a_0,b_j$ counting the large singular values. Projection is injective on the corresponding parts. A unit witness in a projected large part lifts to a unit vector with the designated coordinate in that direction of length at least $t$, by normalizing the inverse image. A unit witness in the projected small part lifts in the same way, with opposite coordinate of length at least $1/2$.

Count $M_j,N_j$ and $M_{1-j},N_{1-j}$ as in the qualitative argument, now requiring operator norm at least $\gamma_{2D}$. At translation $j$, use either two large or two small parts. For each lower-dimensional witness given by induction, one summand of the two-block form has magnitude at least $\gamma_D t^2$ or $\gamma_D/4$, respectively. At least one of the two signed combinations has magnitude at least as large. Thus $M_j\ge D H_0$ with the same formula for $H_0$.

At translation $1-j$ use a large part and a small part, in either order. One summand has magnitude at least $\gamma_D t/2$. The other is bounded by $\rho t$ by the small coordinate on one side. Both combinations therefore have magnitude at least $3\gamma_D t/8\ge\gamma_{2D}$. This gives $N_{1-j}\ge D H_1$. The choice of the empty interval may differ for the two values of $j$. The counted norms and their common lower threshold do not. The binary argument and the sum over the two translations give the result.

### A lower bound on the loss for arbitrary traces

For $0\le s\le d$ let $R_s$ be the random integer that is $\lfloor s\rfloor$ or $\lceil s\rceil$ with mean $s$, deterministic at integers. Take independent draws for the different arguments, even for equal traces. Use $\mu(i,j)=0$ when either rank is zero. For the sorted positive traces in the product theorem,
$$
abc-\Phi(A,B,C,E)\ \ge\
\gamma_d^4\,\mathbb E\left[
\big(\mu(R_a,R_b)+\mu(R_c,R_{d-e})-d\big)_+\right].
$$
The bound also holds after any permutation of the four arguments $a,b,c,d-e$ on the right with the same pairwise grouping convention. It can be maximized over the three pairings.

**Proof.** The left side is the positive four-linear moment with inputs $A,B,C,I-E$. Any positive contraction of trace $s$ is a convex combination of projections with the rank law $R_s$. To see this, perturb two fractional eigenvalues in opposite directions, keeping the trace fixed, and express the original list as a convex combination of the two endpoints. Continue until only one fractional entry is possible and then split it between zero and one. The integer rank probabilities are forced by the mean. This operation is applied to each matrix independently.

For fixed projections with ranks $i,j,k,l$ at least $d(\mu(i,j)+\mu(k,l)-d)_+$ labels pass the quantitative norm test on both pairs, by inclusion-exclusion among $d^2$ labels. Each contributes at least $\gamma_d^4/d$ in the positive Pauli expansion, since the trace on each pair is a squared Hilbert-Schmidt norm. Average over the four projection choices. The bound is positive whenever the product is unattainable. Indeed all four ceilings occur simultaneously with positive probability. For those ranks, put $r=\lfloor e\rfloor$. The disjoint-interval argument in the support proof shows that $\mu(\lceil a\rceil,\lceil b\rceil)+\mu(d-r,\lceil c\rceil)\le d$ would imply $\mu(\lceil a\rceil,\lceil b\rceil,\lceil c\rceil)\le r$, a contradiction.

## Exact maxima near the ends of the trace interval

### A trace estimate for odd ranks

Let $C,E$ be positive contractions of the same odd integer trace $r$. For arbitrary positive semidefinite $A,B$ of traces $a,b$,
$$
\Phi(A,B,C,E)\le (r-1)ab+
\max_T\operatorname{tr}(ATBT)
\le (r-1)ab+\sum_i\lambda_i(A)\lambda_i(B),
$$
where eigenvalues are in decreasing order. The proof permits independently chosen inputs. The last comparison is the trace rearrangement inequality.

**Proof.** By the projection decomposition it suffices to take $C=UU^*$ and $E=VV^*$ for isometries from dimension $r$. Let $x_i$ be the squared singular values of $U^*TV$. Since $0\le x_i\le1$, the inequality $1-\prod x_i\le\sum(1-x_i)$ gives
$$
\operatorname{tr}(CTET)\le r-1+|\det(U^*TV)|^2 .
$$
The determinant is a matrix coefficient between two unit vectors of the $r$th exterior power of $T$, namely the exterior products of the columns of the isometries. Embed these vectors as normalized alternating tensors in the full tensor power.

We claim that for any unit vectors $u,v$ in that tensor power,
$$
\sum_T |\langle u,T^{\otimes r}v\rangle|^2\le d.
$$
Label the computational coordinates by binary strings. Replace the tuple of strings $(x_1,\ldots,x_r)$ by their binary sum and the $r-1$ differences $x_i\oplus x_1$ for $i>1$. This is a bijection since $r$ is odd. A simultaneous translation translates the sum by the same label and fixes the differences. A simultaneous modulation depends only on the sum. In these coordinates each tensor Pauli is $T\otimes I$ up to a phase. Write the two vectors as lists $u_j,v_j$ of vectors in dimension $d$, indexed by the difference strings. By Pauli orthogonality the sum is
$$
d\left\|\sum_j v_j u_j^*\right\|_F^2
\le d\left(\sum_j\|v_j\|\|u_j\|\right)^2\le d.
$$
This argument also explains the parity restriction. For even $r$ a common translation would leave the sum fixed.

Multiply the determinant bound by $\operatorname{tr}(ATBT)/d$ and sum, using nonnegativity, total weight $ab$ and the tensor estimate. This proves both assertions. The estimate contains no computer-assisted step.

For rank-$r$ projections $C,E$ one can read off equality in the first bound when $A,B$ are nonzero. The determinant squares must sum to $d$, each nonzero determinant must occur at a maximum of $\operatorname{tr}(ATBT)$, and at every label of positive weight at most one singular value may be below one. These conditions are also sufficient. The last condition is the equality case of the scalar product inequality, obtained by adding its factors one at a time.

**Spectral consequence.** Let $Y$ be the three-input convolution of $A,C,E$. Then
$$
\operatorname{tr}\big(Y-(r-1)aI\big)_+\le a,
$$
where the positive part is taken before the trace. Indeed maximize the trace against a positive contraction $B$ after subtracting $(r-1)aI$, and use $\operatorname{tr}(ATBT)\le a$. This controls the total excess of the eigenvalues above one common threshold.

### The explicit maximum

Write $f_s(j)=\min(1,\max(0,s-j))$ for $j=0,\ldots,d-1$. Define the explicit symmetric function
$$
L(a,b,c,e)=\sum_{i,j,k=0}^{d-1}
 f_a(i)f_b(j)f_c(k)f_e(i\oplus j\oplus k).
$$
If **at least two** of the four traces belong to $[0,2]\cup[d-2,d]$, the exact maximum is $L(a,b,c,e)$, with no restriction on the other two traces or on the size of the register. A single choice of ordered computational basis gives the maximizers for every trace tuple in this class.

**Integer traces with two small inputs.** Sort the traces. A zero makes the conclusion immediate. For $b=1$ also $a=1$, and the two singleton intervals translate $I_c$ by zero, attaining $abc$. Suppose $b=2$. When $e\ge2\lceil c/2\rceil$, the product bound is attained by the initial lists. Otherwise $c=e$ is odd. In this case the answer is
$$
a(2c-1).
$$
In the odd case use the preceding bound with $r=c$ and $\operatorname{tr}(ATBT)\le a$. To check equality directly, translation by zero leaves $I_c$ unchanged and translation by one preserves exactly $c-1$ of its points since $c$ is odd. For each first index in $I_a$ the two second indices give precisely these two translations. The total is $a(2c-1)$.

**Real traces.** Decompose all four inputs independently as in the quantitative proof. In every outcome at least two ranks remain at most two whenever the two designated traces are at most two. Reordering the integer ranks is allowed separately in each outcome. In every ordering the four initial lists attain the maximum. Moreover the expectation of the initial list at random rank $R_s$ is exactly $f_s$. Independence and multilinearity therefore give the upper bound $L$ without a convexity assumption on the optimum. The four diagonal lists $f_s$ give equality.

**Endpoints at the other end.** Complementing two inputs changes the moment by an expression depending only on the traces, by multilinearity and the identity-input formula. The same relation holds for $L$. Indeed $1-f_s$ is $f_{d-s}$ reflected by the all-ones label, and two such reflections cancel in the binary sum. If two designated traces are near $d$, complement those two. If one is near zero and the other near $d$, complement the latter and a third input. This reduces every case in the statement to two small traces and proves equality at the original initial lists.

### Further exact intervals far from the endpoints

Denote the maximum by $M$. Take any dyadic $p\le d$ with $a,b\le p$ and write $m$ for a multiple of $p$ in $[0,d]$. For $p\ge2$ and $0\le u,v\le1$ within the trace range, the exact values are
$$
\begin{aligned}
M(a,b,m+u,m+v)&=mab+uv J(a,b),\\
M(a,b,m-u,m-v)&=(m-u-v)ab+uv J(a,b),\\
J(a,b)&=\sum_{i=0}^{d-1} f_a(i) f_b(i).
\end{aligned}
$$
Here no ordering between the four traces is required. The subtracted arguments must be nonnegative and the augmented ones at most $d$.

For the first formula split the last two inputs independently between ranks $m$ and $m+1$. When either rank is $m$, positivity and replacement of the other by the identity give at most $mab$. For two ranks $m+1$ the odd-rank bound gives at most $mab+J(a,b)$ by filling the two decreasing eigenvalue lists under their trace caps. At $m=d$ no larger rank is needed. On diagonal initial lists every translation from the first two inputs is less than $p$ and preserves $I_m$. The extra two entries meet only at translation zero. This proves the matching lower bound. Complementing the last two inputs proves the second formula with base $d-m$. In particular the odd-rank spectral estimate can be sharp at many interior ranks.

These formulas and the support criterion settle different questions. The support criterion decides exactly when the product is attained for every trace tuple. The value below the product is now determined on the ranges just proved, while the unrestricted value below it is left open.

## The complete maximum on at most three qubits

For **every** four real traces in dimension $d\le8$, the exact answer is $L(a,b,c,e)$. Thus in these dimensions the four ordered diagonal lists also maximize the moment for arbitrary prescribed spectra, with no eigenvalue cap except positivity. We first prove the trace assertion and then give the spectral deduction.

**A second trace range.** In every dimension $d\ge4$ the formula $M=L$ holds whenever two designated traces lie in $[d/2-1,d/2+1]$. Put $m=d/2$. Complement whichever of the other two inputs have trace greater than $m$. If the number of changes is odd, also complement one of the designated inputs. This keeps the designated traces in the same interval, and even complementation preserves the difference between the optimum and $L$. Thus the two other traces are at most $m$. Use the preceding block formulas with $p=m$ if the designated traces are on the same side of $m$. If they straddle $m$, say $c\le m\le e$, replace the fourth input by the identity to get the upper bound $abc$. On the initial lists the first three inputs are supported in $I_m$, a subgroup, and the last list is one there. This gives equality.

**Dimension eight.** For integer ranks each rank is in $\{0,1,2,6,7,8\}$ or in $\{3,4,5\}$. Of four ranks at least two are in the same set. The endpoint theorem covers the first possibility and the second trace range covers the other. The optimal lists are the same initial intervals in every case. Thus independent rounding of the four real traces to adjacent integers gives exactly $L$ by multilinearity. Dimensions at most four are already covered by the endpoint theorem.

**Prescribed spectra.** For a positive matrix with decreasing eigenvalues $\lambda_1,\ldots,\lambda_d$ write
$$
A=\sum_{j=1}^d(\lambda_j-\lambda_{j+1})\Pi_j,\qquad\lambda_{d+1}=0 ,
$$
where $\Pi_j$ projects onto the first $j$ eigenvectors. Expand all four inputs this way. Each coefficient is nonnegative, and the proved integer maximum applies to every term. All terms simultaneously attain their bounds in the same ordered computational basis. Consequently the maximum for the four spectra is the binary sum formula for $L$ with the four initial lists replaced by the four decreasing eigenvalue lists. Repeated eigenvalues cause no ambiguity. The same argument works in any dimension whenever each tuple of prefix ranks with nonzero coefficient is covered by the earlier exact cases.

In particular on at most three qubits fix the spectra of three inputs. The eigenvalue list of their threefold convolution is majorized by the list from ordered diagonal inputs. For the first $j$ eigenvalues, maximize against a projection of rank $j$. The trace is bounded by the initial-list expression and attained for the diagonal example, whose largest $j$ entries consequently have that sum. The total trace is fixed. This proves every partial-sum inequality at once.

These statements concern a four-linear Pauli moment on one register. They do not assert that all terms in a bipartite pure-state moment reduce to four positive inputs. In higher dimensions the rounding and prefix arguments remain sufficient tests. The two trace ranges alone no longer partition the possible ranks into two classes.

## Equality and stability for simple spectra

Assume first that $d\le8$, $d\ge2$ and that all four positive semidefinite spectra are strictly decreasing. Label the entries from zero in decreasing order. Every maximizing quadruple is diagonal in a common joint eigenbasis of a maximal commuting group of Pauli labels. Number its one-dimensional eigenspaces by the binary signs of independent generators. Then the location of eigenvalue number $j$ on side $i$ has the form
$$
f_i(j)=L_0 j\oplus b_i,\qquad
b_1\oplus b_2\oplus b_3\oplus b_4=0 ,
$$
where $L_0$ is the same invertible binary linear map for all four sides. Conversely all these choices attain the maximum. Eigenvector phases are unrestricted.

There is a quantitative version. Subtract the smallest eigenvalue times the identity from each matrix. Let $g>0$ be the least consecutive eigenvalue gap across the four original lists. Write $G$ for the ordered diagonal value minus the actual value and $u=G/g^4$. If $u<1/160$, the four lists of eigenvectors can be matched to a basis with the displayed labeling so that every squared overlap is at least $1-20u$. The estimates apply whenever all prefix-rank inequalities hold in the ambient dimension.

**Proof.** Subtracting scalar identities preserves the deficit since any term with an identity depends only on traces. Each prefix deficit is nonnegative. If no rank is $d$, its coefficient in the spectral expansion is at least $g^4$. Deficits with a zero or full prefix vanish. Hence every prefix deficit is between zero and $u$. Taking one forward difference in each of the four ranks bounds the error for any tuple of individual eigenprojections by $16u$. The ordered diagonal value for such a tuple is the indicator that the four indices sum to zero under XOR.

We record a fact valid in every dimension. For four pure projections $P_i$, put $a_{iT}=\operatorname{tr}(P_iT)$, $m_T=\sum_i a_{iT}^2/4$ and $\delta=1-\Phi(P_1,P_2,P_3,P_4)$. Pauli orthogonality and the arithmetic-geometric mean give
$$
\delta\ge d^{-1}\sum_T m_T(1-m_T),\qquad d^{-1}\sum_T m_T=1.
$$
The labels with $m_T>1/2$ commute pairwise. Indeed for two anticommuting Hermitian Paulis the sum of their squared expectations is at most one in each state, by squaring any real linear combination. Extend this commuting set to a maximal isotropic subspace $H$ of the binary label space. The commutation pairing is nondegenerate, so an isotropic subspace of dimension less than $\log_2 d$ can be enlarged by any element of its orthogonal complement outside it. Thus $|H|=d$. Sign projections for independent generators have rank one by expansion and vanishing of every nonidentity Pauli trace. Write $\mathcal D$ for deletion of all off-diagonal entries in their common eigenbasis. Its range is precisely the span of the Paulis in $H$. Consequently
$$
\sum_i\|P_i-\mathcal D P_i\|_F^2
=\frac4d\sum_{T\notin H}m_T\le8\delta .
$$
In this basis the four-linear form on diagonal matrices is the binary sum formula. The possible signs between Pauli representatives and generator products cancel in the product of four traces.

Use the four leading projections to choose $H$. Then $\delta\le u$. For any eigenprojection on any side take the same index on a second side and the leading index on both other sides. The value is at least $1-16u$. The contribution off $H$ is at most $4u$ in absolute value by Cauchy-Schwarz on the two leading lists and the bound one on each remaining coefficient. On $H$ it is at most the largest diagonal entry of the chosen projection, since the four diagonal lists are probability vectors and the other three sum independently. Thus each eigenvector has a coordinate of squared modulus at least $1-20u$. These coordinates are distinct on each side by orthogonality and $1-20u>1/2$. Denote the four resulting permutations by $f_i$.

For any four indices with XOR zero, if the selected coordinates do not sum to zero, the diagonal contribution is at most $80u$ by the union bound. Each projection has squared off-diagonal norm at most $1-(1-20u)^2\le40u$. Cauchy-Schwarz on two of them bounds the remaining contribution by $40u$. This contradicts $1-16u\le120u$ for the assumed range of $u$. Therefore the permutations preserve all four-term relations. Taking four zeros gives the relation for $b_i=f_i(0)$. Taking two equal indices and two zeros makes $f_i(j)\oplus b_i$ independent of $i$. Taking indices $j,k,j\oplus k,0$ gives linearity, and bijectivity gives invertibility. At $u=0$ the vectors coincide up to phases with their matched basis vectors. Conversely the displayed permutations preserve the ordered binary sum, proving equality.

## An unrestricted-register region for prescribed spectra

We give a sufficient criterion depending on the four spectra alone. No assumption on the eigenvectors, their supports or the number of ancillary qubits enters this result.

Let each list have a simple top eigenvalue. Subtract its smallest eigenvalue and divide by its top gap, that is, the first eigenvalue minus the second. This preserves maximizers and divides the deficit by the product of the four top gaps. Write the normalized matrices as
$$
A_i=P_i+B_i,\qquad P_i\text{ the leading rank-one projection}.
$$
The decreasing spectrum of $B_i$ starts with two equal entries, ends at zero and has nonnegative successive drops. Put $t=\max_i\operatorname{tr}B_i$. Assume some $0<\eta\le1$ satisfies
$$
t<1/4,\qquad t^2<2\eta,\qquad
\beta_{jr}\ge\eta\beta_{ir}\quad
(1\le i,j\le4,\ 1\le r<d),
$$
where $\beta_{ir}$ is the difference of entries $r$ and $r+1$ of $B_i$ in one-based order. In particular identical spectra need no drop comparison beyond $\eta=1$. For arbitrary strictly decreasing lists in any fixed dimension, all sufficiently small positive tails with bounded ratios of corresponding drops meet this criterion.

**Theorem.** Under these assumptions the ordered diagonal lists attain the exact maximum in every dimension $d=2^s\ge2$. For the normalized inputs take $H,\mathcal D,\delta$ from the four leading projections as above and put
$$
U=\sum_i\|P_i-\mathcal D P_i\|_F^2,\qquad
V=\sum_i\|B_i-\mathcal D B_i\|_F^2.
$$
Then the normalized deficit satisfies
$$
G\ge (1-16t^2)\delta+
\left(\frac{3\eta}{2}-\frac{3t^2}{4}\right)V .
$$

### The diagonal comparison

For four nonnegative lists on binary strings the ordered decreasing lists maximize the sum of products over XOR-zero tuples under independent permutations. We include a two-point sorting proof. Fix any nonzero string $h$ and pair each string with its translate by $h$. Take the member with zero at the highest one-bit of $h$ as representative. In each list place the larger value in every pair at the representative. For four pairs, a zero sum is possible only if their representatives sum to zero, since the representatives all have zero at this bit. In that case the choices have even parity. Their contribution is half the sum of the product of the four pair sums and the product of the four oriented pair differences. Sorting cannot decrease it. If an inversion remains in some list choose $h$ to be the difference of its two positions. The sum of index times value over all four lists strictly decreases. There are only finitely many permutations, so the process ends with sorted lists.

The diagonals of four positive inputs are doubly stochastic images of their spectra by the squared moduli of the eigenvector entries. Decomposing each doubly stochastic matrix into permutations and using multilinearity proves the same upper bound for these diagonals. This is the classical part of the argument.

### Quantitative comparison for the terms with two tails

Expand the normalized deficit into sixteen terms. The term with no $B_i$ is $\delta$. Each term with one $B_i$ has nonnegative deficit by the product bound on the three pure projections and positivity of their convolution, whose trace is one. For two tails $B_i,B_j$ the ordered diagonal value is the dot product of their eigenvalue lists, because both leading projections are at zero. The diagonal contribution in the chosen basis is a convex combination of translated dot products of their diagonals.

For every translation this diagonal deficit is at least
$$
\frac\eta2\left(\|B_i-\mathcal D B_i\|_F^2+\|B_j-\mathcal D B_j\|_F^2\right).
$$
To prove this, let $b,c$ denote the two eigenvalue lists and let $M,N$ be the corresponding doubly stochastic maps, including the translation. Interpolate the pairs $(b_k,c_k)$ by a continuous increasing piecewise linear map $h$ on the line, with slope one outside the data range. The drop hypotheses imply that ties coincide, that $h(0)=0$, and that every slope lies in $[\eta,1/\eta]$. If both lists vanish use the identity map. Put
$$
F(x)=\int_0^x h(v)\,dv,\qquad
J(y)=\int_0^y h^{-1}(v)\,dv .
$$
For nonnegative arguments $F(x)+J(y)\ge xy$, with equality when $y=h(x)$, by area under inverse curves. Both functions remain convex after subtraction of $\eta$ times the squared argument divided by two. Jensen's inequality applied row by row gives
$$
\begin{aligned}
b^\top c-(Mb)^\top(Nc)
&\ge \sum_k [F(b_k)-F((Mb)_k)+J(c_k)-J((Nc)_k)]\\
&\ge\frac\eta2(\|b\|^2-\|Mb\|^2+\|c\|^2-\|Nc\|^2).
\end{aligned}
$$
This proves the asserted diagonal loss.

### Bounding the remaining Pauli coefficients

Write $p_i=\|P_i-\mathcal D P_i\|_F$ and $v_i=\|B_i-\mathcal D B_i\|_F$. These are the normalized Euclidean norms of the respective coefficient lists off $H$, by Pauli orthogonality. Each individual tail coefficient has modulus at most $t$. The six terms with two tails have total diagonal deficit at least $3\eta V/2$. Cauchy-Schwarz on the pure lists bounds the sum of absolute off-group contributions by $t^2\sum_{i<j}p_ip_j\le3t^2U/2$.

For the four terms with three tails the classical comparison gives nonnegative diagonal deficits. Pair the remaining pure index with the next index in cyclic order among the four inputs. Cauchy-Schwarz on these two lists and the bound $t$ for each other list give a total error at most $t^2\sum_i p_i v_{i+1}\le t^2(U+V)/2$. For the term with four tails the same classical comparison applies. Average the Cauchy-Schwarz bound over all six pairs to obtain error at most $t^2V/4$. Adding the inequalities and using $U\le8\delta$ proves the theorem.

Under the strict hypotheses equality requires all inputs to be diagonal in the same stabilizer basis and to attain the classical bound there. For simple spectra the earlier labeling description applies. Indeed after diagonalization all prefix deficits are nonnegative by the classical argument, even in large dimension. The finite-difference proof then gives the same binary linear map and translations. The general unrestricted maximum in larger dimensions outside these sufficient conditions remains undetermined here.

## Equality when the fourth spectrum has ties

Assume $2\le d\le8$, or more generally that all four-prefix bounds hold in this dimension. Let the first three spectra be strictly decreasing, with least gaps $g_1,g_2,g_3>0$. On the fourth side require only a simple top eigenvalue with first gap $g_4>0$. All lower multiplicities are allowed. Subtract the bottom eigenvalue from each input, keep the same symbols for the shifted matrices and let
$$
u=G/(g_1g_2g_3g_4).
$$
Write $\lambda_j$ for the shifted fourth eigenvalues in decreasing order, starting at $j=0$.

**Theorem.** At equality all four matrices have the common stabilizer basis and affine ordering described above, with arbitrary orthonormal choices inside a repeated eigenspace. For $u<1/40$ every eigenvector on the first three sides and the fourth leading eigenvector have squared overlap at least $1-6u$ with the corresponding basis vectors. There is a matrix $A_4^*$ with the prescribed fourth spectrum and the same affine ordering satisfying
$$
\|A_4-A_4^*\|_F\le
\sqrt{2u g_4\operatorname{tr}A_4}+\sqrt{36u}\,\|A_4\|_F .
$$
Thus small gaps below the fourth leading eigenvalue do not enter the estimate. In the all-simple case, with $g_4$ also taken as the least gap, the overlap estimate applies to all four lists.

**Proof.** In the prefix expansion keep the fourth rank fixed at one. Every resulting prefix deficit in the first three ranks lies in $[0,u]$, including full and empty prefixes. Three differences give a signed sum with four terms of each sign. Hence for any three individual eigenprojections and the fourth leading projection the error from the ordered value is at most $4u$. If only two indices vary and the others are zero, two differences suffice and the bound is $2u$.

The leading tuple again gives $\delta\le u$ and $U\le8u$ for the chosen maximal commuting group. For an arbitrary index on any of the first three sides use the same index on another of those sides and two leading projections. Its value is at least $1-2u$ and the absolute contribution outside the group is at most $4u$. This gives a squared coordinate of size at least $1-6u$. The fourth leading projection satisfies the same bound by the leading tuple. Dominant coordinates on each simple list are distinct.

For three indices with XOR zero the selected coordinates, including that of the fourth leading projection, must sum to zero. Otherwise the diagonal contribution is at most $24u$, and the off-group contribution at most $12u$, contradicting $1-4u>36u$. The same zero, double and triple tests as before now give
$$
f_i(j)=L_0 j\oplus b_i\quad(i=1,2,3),\qquad
b_4=b_1\oplus b_2\oplus b_3 .
$$
Define $R_j$ to be the projection at $L_0j\oplus b_4$ and $A_4^*=\sum_j\lambda_jR_j$. If all four lists are simple use the double test also with the fourth index varied. The same leading group and the same first three labelings then give the claimed fourth list.

Let $K_j$ be the convolution of eigenprojection $j$ on the first side with the leading projections on sides two and three. Each $K_j$ is positive with trace one and $\sum_j K_j=I$ by the identity-input formula. The binary sum of their three matched coordinates gives the location of $R_j$. Since $R_j$ is diagonal in the chosen basis,
$$
\operatorname{tr}(K_jR_j)\ge(1-6u)^3\ge1-18u .
$$
For the actual fourth matrix, keeping its whole spectral expansion, the deficit of a first prefix against the two leading projections and $A_4$ is between zero and $G/(g_1g_2g_3)=ug_4$. Indeed all its terms occur with the indicated first three drops in the full nonnegative sum. At the last prefix the deficit is zero. One difference therefore gives $|\lambda_j-\operatorname{tr}(K_jA_4)|\le ug_4$.

Set $Z=\sum_j\lambda_j K_j$. Its diagonal in an eigenbasis of $Z$ is a doubly stochastic image of the list $\lambda$, so $\|Z\|_F\le\|A_4\|_F$. The two preceding estimates give
$$
\begin{aligned}
\|A_4-Z\|_F^2&\le2ug_4\operatorname{tr} A_4,\\
\|Z-A_4^*\|_F^2&\le36u\|A_4\|_F^2 .
\end{aligned}
$$
In the second inequality the omitted cross terms are nonnegative because all $\lambda_j$ are nonnegative. The triangle inequality gives the asserted bound. At equality the fourth matrix is exactly $A_4^*$, with no distinguished basis within a repeated eigenspace. The converse follows from the binary sum formula.

## Two unrestricted simple spectra and two short residual lists

In any qubit dimension let the top eigenvalue of every input be simple. Use the earlier normalization by subtraction of the last eigenvalue and division by the first gap. Thus $A_i=P_i+B_i$ and $P_i$ is the top projection. Define
$$
t_i=\min_{z\in\mathbb R}\|B_i-zI\|_1,
$$
where the norm is the trace norm. This is the sum of the largest half of the residual eigenvalues minus the sum of the smallest half, by minimizing at a median. Every Pauli coefficient of $B_i$ off the selected commuting group has modulus at most $t_i$ because the corresponding Pauli is traceless and has operator norm one.

Require the drop comparison only on sides one and two. Write their residual drops as $\beta_{ir}$ as above and assume
$$
\eta\beta_{1r}\le\beta_{2r}\le\beta_{1r}/\eta,\qquad 0<\eta\le1.
$$
In particular any two strictly decreasing original lists permit some $\eta>0$, since the residual first drops both vanish. No alignment of the drops on sides three and four is required.

**Theorem.** Put
$$
\kappa=\max(t_3t_4,t_2t_4,t_1t_3).
$$
If some $0<\alpha\le1$ satisfies
$$
\begin{aligned}
&4\alpha t_1t_2<1,\quad t_3t_4<\alpha\eta,\\
&(1-4\alpha t_1t_2)(\alpha\eta-t_3t_4)>8\kappa^2 ,
\end{aligned}
$$
the ordered diagonal lists maximize the moment. In particular for any fixed first two simple spectra the conclusion holds for all sufficiently small $t_3,t_4$, uniformly over the patterns of their drops. For instance take $\alpha=1/(1+8t_1t_2)$ and let the last two residual sizes tend to zero. Either of the last lists may have an exactly vanishing residual.

**Proof.** Use the commuting group selected from the leading tuple, $U\le8\delta$ and the earlier norms $p_i,v_i$. Put $V_{12}=v_1^2+v_2^2$. Every term with exactly two residual matrices has nonnegative total deficit. Indeed
$$
\Phi(B_i,B_j,P_k,P_l)
=d^{-1}\sum_T\operatorname{tr}(P_kTP_lT)\operatorname{tr}(B_iTB_jT)
$$
is a convex average of traces bounded by the ordered dot product by trace rearrangement. This avoids paying for all six possible errors outside the group. For the pair $1,2$ the earlier two-list estimate also gives a deficit of at least $\eta V_{12}/2-t_1t_2p_3p_4$. Use a fraction $\alpha$ of this estimate and the nonnegative bound for the rest.

For the three-residual terms the diagonal contributions obey the classical comparison. For a pure input on side $1,2,3,4$, respectively, pair it with the residual on side $2,1,1,2$ in the off-group Cauchy-Schwarz estimate. The sum of the four errors is at most
$$
\kappa(p_1v_2+p_2v_1+p_3v_1+p_4v_2)
\le\kappa\sqrt{2U V_{12}} .
$$
The four-residual term costs at most $t_3t_4v_1v_2$. Combining with the leading deficit and the one-residual comparisons gives
$$
\begin{aligned}
G\ge{}&(1-4\alpha t_1t_2)\delta
+\tfrac12(\alpha\eta-t_3t_4)V_{12}\\
&-4\kappa\sqrt{\delta V_{12}} .
\end{aligned}
$$
The hypotheses are exactly the positive definiteness test for this quadratic form in the two square roots. Thus $G\ge0$.

At equality the leading projections and both first residuals are diagonal in the chosen basis. If the first two original spectra are simple, the remaining two residuals are diagonal as well. Indeed the two-residual deficits with one of the first two inputs must vanish, since all off-group errors then vanish. Equality in trace rearrangement against $B_1$ forces each other residual to be diagonal except possibly in the two-dimensional leading eigenspace of $B_1$, after the appropriate translation. This translation sends its own leading vector to the leading coordinate of side one, by the XOR relation of the leading tuple. The residual acts as a scalar on its leading vector, so the remaining one-dimensional direction is also invariant. For $d=2$ every residual is zero. If at least three original lists are simple, the preceding affine classification follows after diagonalization using the classical prefix inequalities.

The proof permits permuting the inputs before applying the criterion. It does not establish the unrestricted maximum for four large unrelated residual spectra.

## Equality for two simple lists and two lists with lower ties

Suppose all the prefix bounds hold in the ambient dimension, as proved here for at most three qubits. Assume that the first two spectra are simple and that the third and fourth have simple largest eigenvalues. Write $\lambda_i(j)$ for the ordered eigenvalues on side $i$ after subtracting the bottom eigenvalue. Use indices $0\le j<d$ and set
$$
C(j)=(\lambda_3(j),\lambda_4(j)).
$$
Consider the permutations $f$ fixing zero that satisfy
$$
C(f^{-1}(f(i)\oplus f(j)))=C(i\oplus j)\qquad(0\le i,j<d).
\tag{1}
$$
These are permutations preserving the two values assigned to each binary difference. The test is finite and depends only on the prescribed spectra.

**Theorem.** The maximizing matrices are exactly the following. Choose one stabilizer basis, four translations $b_i$ of XOR sum zero and a permutation $f$ as in (1). On side $i$ place $\lambda_i(j)$ at the coordinate $f(j)\oplus b_i$, then restore the scalar removed from that side. Only the matrices are specified inside a repeated eigenspace.

For a quantitative statement take $g_i$ to be the smallest strictly positive consecutive drop on side $i$, ignoring zero drops. If $u=G/(g_1g_2g_3g_4)<1/64$, the choices above can be made so that
$$
\|A_i-A_i^*\|_F\le8\sqrt u\,\|A_i\|_F,\qquad i=1,2,3,4 ,
$$
where both matrices in each comparison are shifted. The first two lists of eigenvectors and the last two leading eigenvectors have matched squared overlaps at least $1-6u$. The bound for one tied side proved earlier allows a different normalization using only its top gap.

**Proof.** Every prefix deficit with positive coefficient in the expansion is at most $u$. The empty and full prefixes have zero deficit. Keep the last two ranks equal to one. Taking a difference in each of the first two ranks gives an error bounded by $2u$, since two of the four summands have each sign. In particular, for identical indices on the first two sides the moment is at least $1-2u$. The leading tuple selects a group with $U\le8u$ by the pure-state estimate.

The contribution outside this group in each of these double tests is at most $4u$, by pairing the two leading projections in Cauchy-Schwarz. On the group the contribution is a probability of zero XOR. Thus each of the four projections in the test has a coordinate with mass at least $1-6u$. The dominant coordinates in each simple orthonormal list are distinct. The four dominant labels in a double test must have zero XOR, since otherwise the probability is at most $24u$, whereas it is at least $1-6u$. First take both indices zero to obtain the translations $b_i$. Removing them from the double tests gives a single permutation $f$ fixing zero on the first two sides.

Fix a strict prefix of rank $k$ on side three, with projection $\Pi$. Use a leading projection on side four and single projections at indices $i,j$ on sides one and two. The same two differences give
$$
\left|\operatorname{tr}(K_{ij}\Pi)-{\bf1}_{i\oplus j<k}\right|\le2u ,
$$
where $K_{ij}$ is the convolution of the three single projections. It is positive of trace one. Write $R$ for the coordinate projection at $f(i)\oplus f(j)\oplus b_3$. Since $R$ is diagonal, the binary formula gives
$\operatorname{tr}(K_{ij}R)\ge(1-6u)^3\ge1-18u$.

For any projection $E$ and unit vector $x$ spanning $R$,
$$
\|Ex\|\le\sqrt{\operatorname{tr}(K_{ij}E)}
              +\sqrt{1-\operatorname{tr}(K_{ij}R)} .
$$
Indeed for a unit eigenvector $y$ of $K_{ij}$ decompose $x$ parallel and perpendicular to $y$. The bound is $\|Ey\|+\sqrt{1-|\langle x,y\rangle|^2}$. Average with the eigenvalues and apply concavity of the square root to each term. Taking $E$ to be the unwanted side of the prefix gives error probability at most $(\sqrt{2u}+\sqrt{18u})^2=32u<1/2$.

Now take $j=0$. The coordinate at $f(i)\oplus b_3$ is thereby assigned to one side of each strict cut. For general $i,j$ the same coordinate cannot be assigned to opposite sides in two tests. Thus $f^{-1}(f(i)\oplus f(j))$ and $i\oplus j$ are on the same side of every strict cut of list three. Repeat with lists three and four exchanged. This proves (1), without taking any difference across a zero drop.

For each rank $k$ at a strict cut, write $\Pi_k^*$ for the proposed coordinate prefix. Every included coordinate has mass at least $1-32u$ in $\Pi_k$. Thus for any two such ranks
$$
\operatorname{tr}(\Pi_k\Pi_l^*)\ge(1-32u)\min(k,l).
$$
Weight by the two nonnegative drops and sum. This yields
$\operatorname{tr}(A_iA_i^*)\ge(1-32u)\|A_i\|_F^2$
on each of the last two sides. On the first two sides the individual overlap estimate gives the same conclusion with $6u$ in place of $32u$. Equal spectra now give the claimed distances.

Conversely, write the shifted lists on the translated basis as $a_i(f(j))=\lambda_i(j)$. For sides three and four, (1) says $a_s(f(i)\oplus f(j))=\lambda_s(i\oplus j)$. In their convolution at $f(i)\oplus f(j)$ substitute the summation variable $f(i)\oplus f(k)$. This gives
$$
\sum_k\lambda_3(i\oplus k)\lambda_4(j\oplus k).
$$
Multiplying by $\lambda_1(i)\lambda_2(j)$ and summing gives the ordered value. The translations cancel. Setting $u=0$ in the distance bounds proves necessity at equality.

**Linearity can fail.** If the pairs $C(j)$ are distinct, (1) forces binary linearity. If both trailing lists are constant below a simple top, (1) holds for every permutation fixing zero. In dimension eight, swapping labels one and two while fixing all others is nonlinear, as seen by adding one and four. With simple first and second spectra this is an actual additional maximizer. Another stabilizer basis for the first matrix must have the same rank-one projections by simplicity. Their diagonal Pauli group is then the same, and changing the independent generators can only change the coordinates by an affine map.

## An arbitrary second spectrum with a simple top

In any qubit dimension use the top-gap normalization, $P_i,B_i,t_i,\beta_{ir},p_i,v_i$ and $\delta$ of the residual argument above. All four largest eigenvalues must be simple. Take two positive numbers $a_2,a_3$ such that
$$
\beta_{1r}\ge a_j\beta_{jr}\qquad(j=2,3,\ 1\le r<d).
$$
There is no reverse inequality. Define
$$
\begin{aligned}
c&=1-4(a_2t_2^2+a_3t_3^2),\qquad b=t_1t_4/\sqrt{a_2a_3},\\
L^2&=\max\left\{
\frac{t_3^2t_4^2+t_1^2t_4^2+t_1^2t_3^2}{a_2},
\frac{t_1^2t_4^2}{a_3}\right\}.
\end{aligned}
$$

**Theorem.** If $c>0$, $b<1$ and $c(1-b)>4L^2$, the prescribed spectra attain their exact maximum on the ordered diagonal lists. Consequently one can fix a simple first spectrum and **any** second spectrum with a simple top. All sufficiently small $t_3,t_4$ then work, irrespective of which of the lower gaps vanish on the last three sides.

**Proof.** Put $V=a_2v_2^2+a_3v_3^2$. We claim
$$
G\ge c\delta+(1-b)V/2-L\sqrt{8\delta V}.
\tag{2}
$$
For $j=2,3$ take $C_j$ with the spectrum of $B_j$ in the ordered eigenbasis of $B_1$. The decomposition $B_1=a_j C_j+D_j$ has $D_j$ positive and decreasing in that same basis, since its successive drops are nonnegative and its bottom value is zero. These are two separate uses of the first list in two different terms of the multilinear expansion.

Consider the term having residuals on sides one and $j$. Its ordered value splits additively for the two pieces. The part with $D_j$ has nonnegative total deficit by the trace rearrangement argument for any pair of residuals. For $C_j,B_j$ use the equal-list diagonal estimate with comparison parameter one. Drop the nonnegative squared off-diagonal norm of $C_j$. Since both centered trace norms are $t_j$, the remaining lower bound after scaling is
$$
a_j v_j^2/2-a_j t_j^2 p_k p_l
\ge a_j v_j^2/2-4a_j t_j^2\delta ,
$$
where $k,l$ are the two pure sides. All other two-residual terms and all one-residual terms have nonnegative deficit.

The three-residual terms have nonnegative diagonal deficits. With pure input on sides one through four, respectively, the absolute errors outside the group sum to at most
$$
p_1v_2 t_3t_4+p_2v_3 t_1t_4+p_3v_2 t_1t_4+p_4v_2 t_1t_3
\le L\sqrt{8\delta V}.
$$
This follows by Cauchy-Schwarz and the bound on $U$. The four-residual term costs at most $t_1t_4v_2v_3\le bV/2$. This proves (2), whose right side is positive definite in the two square roots under the hypotheses.

For the stated consequence choose $a_2$ small enough that all its drop inequalities hold and $4a_2t_2^2<1$. This is possible even when the second residual vanishes, because the first residual has strictly positive drops from rank two onward and the rank-one drops vanish on both sides. Take $a_3=1$. Every drop of the third residual is at most its range, bounded by $t_3$. Thus its comparisons hold for all sufficiently small $t_3$. As both residual sizes tend to zero, $c$ has a positive limit while $b,L$ tend to zero. These arguments also cover dimension two, where the normalized residuals vanish.

At equality (2) forces the four leading projections and the second and third residuals to be diagonal in the selected basis. In the simple-first-spectrum consequence, the fourth residual is diagonal too. Indeed all off-group terms now vanish, including the four-residual term. Every diagonal deficit must therefore vanish. Apply the same decomposition to the pair consisting of sides one and four with any sufficiently small positive comparison coefficient. With the leading projections diagonal, the error term in that pair is zero. This forces the fourth off-diagonal norm to vanish. The first residual may still be free within common ties. For example if all three other residuals vanish, their leading coordinates constrain only the leading eigenvector of the first list.

## All lower multiplicities through three qubits

There is a complete finite description of equality when the largest eigenvalue in each of the four lists is simple. A maximizing input need not be diagonal in the basis of the other inputs. The description includes the resulting continuous families.

Assume $2\le d\le8$ is a power of two. Subtract each bottom eigenvalue. Let $g_i$ be the smallest strictly positive consecutive drop in list $i$, and put $u=G/\prod_i g_i$. Call a proper prefix active if its last eigenvalue strictly exceeds the next. The first prefix is active on every side. By a placement we mean a permutation from ordered eigenvalue indices to the coordinates of a fixed stabilizer basis. The binary labels of the coordinates are those of the commuting Pauli generators.

**Classification.** Use the following construction, allowing all choices of the stabilizer basis and of the distinguished side.

1. On one distinguished side put the prescribed eigenvalues on the diagonal in any placement.
2. On each remaining side divide the ordered indices into consecutive blocks and assign the blocks to disjoint coordinate sets of their respective sizes. The sets need not be intervals. Within each assigned subspace take any Hermitian matrix with the corresponding block spectrum.
3. Keep the choice only if every combination of independent placements within the three block partitions has the ordered value of the four-linear form. For this test keep the distinguished placement fixed. Equivalently, for every tuple of active ranks, count the zero-XOR quadruples in the four placed prefixes. This integer must equal the count for the four initial intervals.

After restoring the scalar parts, the construction gives exactly the maximizing quadruples. The test involves only the positions of positive drops. In particular two lists of the same size with identical drop positions can be interchanged in the test regardless of their gap sizes.

**Stability.** Write
$$
\begin{aligned}
\tau&=\sqrt{(1+4d^2+10d)u},\qquad
p=d^4(u+d^3\sqrt{2\tau}),\\
w&=(4p)^{1/3},\qquad \epsilon=d^2w .
\end{aligned}
$$
For $d^2\tau<1/2$ and $\epsilon<1$ there is a quadruple from the classification with
$$
\begin{aligned}
\|A_1-A_1^*\|_F&\le\sqrt{2d\tau}\,\|A_1\|_F,\\
\|A_i-A_i^*\|_F&\le\sqrt{(4d+4d^2)\epsilon}\,\|A_i\|_F\quad (2\le i\le4),
\end{aligned}
$$
after numbering the distinguished side first. These estimates refer to the shifted matrices. In particular the relative errors are $O_d(u^{1/24})$ near zero. The exponent is only a sufficient one. The estimates with two simple lists are much stronger in their own range.

### A distinguished side

Every deficit of a tuple of active prefixes is between zero and $u$, by the nonnegative expansion. Choose the group $H$ from the leading projections as in the simple-spectrum proof. The total leading off-diagonal squared norm is at most $8u$. The off-group part of their moment has modulus at most $4u$ by Cauchy-Schwarz on two lists. The probability of zero XOR from the four diagonal distributions is therefore at least $1-5u$. Each distribution has a largest atom of mass at least $1-5u$. Their labels $b_i$ have zero XOR, since otherwise the probability would be at most $20u$. Here $25u<1$ follows from the smallness assumptions. Translate the four coordinate systems by these labels for the following diagonal calculations.

Let $a_{ik}(x)$ be the translated diagonal of the rank-$k$ active projection on side $i$. For two different sides $i,j$ and active $k\le l$, the test with the remaining two ranks one gives
$$
\sum_x a_{ik}(x)(1-a_{jl}(x))\le\tau^2 .
$$
Indeed the ordered value is $k$. The off-group contribution is at most $4d^2u$ using the two pure lists and the trace bounds $k,l$ on the other coefficients. Replacing the two leading diagonal distributions by point masses changes the diagonal answer by at most $10du$, because each conditional overlap lies between zero and $d$. The remaining discrepancy is at most $u$.

At each coordinate, at most one side can have an active diagonal entry strictly between $\tau$ and $1-\tau$. Otherwise one summand in this inequality would exceed $\tau^2$, on ordering the two ranks. At the translated origin there is no such side since each active prefix contains the leading vector and $5u\le\tau$. Thus at most seven coordinates can be exceptional. Some side, say side one, has at most one exceptional coordinate.

For each active rank $k$ on side one, round the other $d-1$ entries to zero or one. The remaining entry is within $(d-1)\tau$ of the integer needed to make the sum $k$. That integer must be zero or one, since the original entry belongs to $[0,1]$ and $(d-1)\tau<1/2$. This also covers the case of no exceptional coordinate. The rounding is precisely thresholding at $1/2$, so the sets are nested. Write $R_k$ for these coordinate projections, undoing the translations. At most $d\tau$ mass of the original projection lies outside its rounded set, by the sum of the absolute rounding errors divided by two. Therefore
$$
\|\Pi_{1k}-R_k\|_F^2\le2d\tau .
$$
Summing with the positive drops proves the first distance inequality since the sum of the drops is bounded by the Frobenius norm. In particular the first side is diagonal when $u=0$. For this first stability estimate the counting argument is the only additional dimension restriction beyond the needed prefix inequalities.

### Retaining a product of optimal placement sets

On every side the squared coordinate moduli of an ordered orthonormal eigenbasis form a doubly stochastic matrix. By the Birkhoff theorem this is an average of placements. At most $d^2$ placements suffice by repeatedly subtracting from the remaining matrix a supported permutation matrix multiplied by the smallest entry on its support. Existence of such a permutation at each step follows from the row and column sums by the marriage theorem. Take the four distributions independently. For every active rank, membership probabilities in the random placed prefix are the actual diagonal entries of its projection.

The expected classical deficit at a tuple of active ranks is at most $u+d^3\sqrt{2\tau}$. In fact the first off-group list has normalized Euclidean norm at most $\sqrt{2d\tau}$ by the rounding just proved. Use the norm bound $\sqrt d$ for a second list and the individual bounds $d$ on both others. The diagonal contribution is exactly the expected classical count. The classical deficit is a nonnegative integer, so the probability of failing at least one count is at most $p$ by a union bound over fewer than $d^4$ tuples.

With probability at least $1-d^2\tau>1/2$, all first-side prefixes agree with the chosen rounded sets. Indeed the chance of any mismatch at a given rank is at most the expected number of elements outside its rounded set. Fix a placement giving these sets. On each other side retain the placements of probability at least $w$ in the chosen decomposition, retaining only positive weights if $w=0$. The discarded probability on each side is at most $\epsilon$. Any triple of retained placements must work with the fixed first sets. For $p>0$ a failing triple would give failure probability greater than $w^3/2=2p$, and for $p=0$ any positive failure probability is impossible. This proves the product assertion.

### Passing from placements to spectral blocks

Enlarge the retained placement sets one side at a time, keeping all combinations optimal. For the side being enlarged, each fixed choice of the other placements gives a diagonal score matrix for the linear functional on this side. Take the sum of those score matrices over all current choices of the other sides. A placement maximizes that sum exactly when it maximizes every summand, since the retained placements already realize all the maxima together. Replace the set on this side by all the maximizers of the sum. Subsequent enlargements use the sets already enlarged. This order ensures that the product remains optimal.

Order the coordinates by the summed score. By rearrangement the maximizing placements assign the ordered eigenvalues, in consecutive blocks, to the groups of equal score. Equal eigenvalues can be permuted across the boundaries without changing any matrix. The following estimate justifies passing from the approximate placement assertion to actual Hermitian matrices on these blocks.

Let $A$ denote one of the three shifted inputs. Write $B$ for its block diagonal part in the score groups just obtained. A random original placement is optimal for the summed score with probability at least $1-\epsilon$. For an active rank $k$, groups fully preceding the boundary block have all their coordinates included in the placed prefix on this event. Groups fully following it have none included. If the rank is a block boundary, no group needs to be left out of this description. These statements use the strict drop at $k$.

For the projection $\Pi_k$ the sum of the squared off-diagonal entries in a row of diagonal value $a$ is $a(1-a)$. Outside a possible boundary group each such value lies within $\epsilon$ of the required zero or one. Each entry between different blocks has at least one endpoint outside the boundary group. Hence the squared norm discarded by block diagonalization of the projection is at most $2d\epsilon$. Summing with the drops yields
$$
\|A-B\|_F^2\le 2d\epsilon\|A\|_F^2 .
$$

Diagonalize $B$ within the groups and repeat the doubly stochastic decomposition in this rotated basis. The sum of prefix diagonal entries over any whole group is unchanged. An optimal assignment across each strict score boundary of rank $l$ must put every eigenvalue strictly above $\lambda_l$ in the first $l$ places and no eigenvalue strictly below $\lambda_l$ there, using one-based eigenvalue indexing in this sentence. The corresponding two forbidden counts originally have total expectation at most $2d\epsilon$. Their expectations are unchanged by the rotation, because both are expressed by traces of spectral projections on whole score groups. These conditions are also sufficient, since they prescribe the correct multiset up to every boundary. A union bound gives probability at most $2d^2\epsilon$ of a nonoptimal placement after rotation.

The expected inner product of $A$ with a random diagonal placement in the rotated basis is $\|B\|_F^2$. Each inner product is nonnegative and at most $\|A\|_F^2$. Thus the best score-optimal placement has inner product at least $\|B\|_F^2-2d^2\epsilon\|A\|_F^2$. This conclusion also holds when the probability bound exceeds one. Returning to the original coordinates gives an allowed block matrix $A^*$ with
$$
\|A-A^*\|_F^2\le(4d+4d^2)\epsilon\|A\|_F^2,
$$
as claimed.

Finally, for any matrices in the construction the distinguished diagonal side annihilates every off-group summand. Each other diagonal is an average of the allowed placements by blockwise doubly stochasticity. Multilinearity proves attainment. Setting $u=0$ in the distance estimates proves necessity.

**Example of genuine freedom.** If three inputs are leading coordinate projections at zero, any fourth matrix with its largest eigenvalue at that vector attains the maximum. In dimension at least four one may rotate two distinct lower eigenvalues through a generic angle on the orthogonal complement. Such rotations need not preserve diagonality in any stabilizer basis, since there are only finitely many such bases up to phases and reordering.

## Using the union of two drop sets in arbitrary dimension

Use the top-gap normalizations and the notation $P_i,B_i,t_i,\beta_{ir},v_i,p_i,\delta$ introduced above. Require simple top eigenvalues. The next result allows the first two spectra to have arbitrary ties, provided their strict drops together cover the drops of the two short residuals.

Suppose that for $j=3,4$ there are numbers $a_j>0$ such that
$$
a_j\beta_{jr}\le\beta_{1r}+\beta_{2r}\quad(1\le r<d).
$$
Define
$$
\begin{aligned}
c&=1-4(a_3t_3^2+a_4t_4^2),\qquad b=\frac{2t_1t_2}{\sqrt{a_3a_4}},\\
L^2&=\max\left\{
\frac{t_2^2t_4^2+t_1^2t_4^2+t_1^2t_2^2}{a_3},
\frac{t_1^2t_2^2}{a_4}\right\}.
\end{aligned}
$$

**Theorem.** If $c>0$, $b<1$ and $c(1-b)>8L^2$, the exact maximum is the ordered diagonal value. The test is also available after interchanging the two short lists. In particular, fix the first two lists with simple tops. All sufficiently small $t_3,t_4$ work if each drop of the short residuals occurs in at least one of the first two residuals. When the first two have no common zero drop at ranks two and higher, small residual sizes alone suffice.

**Proof.** For each $j=3,4$ split the rank-$r$ drop $\beta_{jr}$ into two nonnegative parts bounded by $\beta_{ir}/a_j$, $i=1,2$, respectively. The displayed inequalities make this possible independently at each rank. In the eigenbasis of $B_j$ let $C_{1j},C_{2j}$ be the decreasing lists with these drops and bottom value zero. Then $C_{1j}+C_{2j}=B_j$ and the two centered trace norms sum to $t_j$ by the half-list formula.

For the pair of residual sides $i,j$ use $C_{ij}$ as the selected portion on side $j$. The other portion has nonnegative total deficit by trace rearrangement. The drops of $B_i$ dominate $a_j$ times the selected drops. Applying the equal-list comparison after splitting $B_i$ as in the one-sided proof gives the lower bound
$$
\frac{a_j}{2}\|C_{ij}-\mathcal D C_{ij}\|_F^2
-4a_j\left(\min_s\|C_{ij}-sI\|_1\right)^2\delta .
$$
These are four different pair terms. The selected portions need no simultaneous decomposition on the first two sides across different terms. For each $j$ the two squared off-diagonal norms sum to at least $v_j^2/2$. The two squared centered trace norms sum to at most $t_j^2$.

Set $V=a_3v_3^2+a_4v_4^2$. For the three-residual errors, with pure side in order from one to four, the sum of the absolute bounds is
$$
p_1v_3t_2t_4+p_2v_3t_1t_4+p_3v_4t_1t_2+p_4v_3t_1t_2
\le L\sqrt{8\delta V}.
$$
The four-residual cost is at most $t_1t_2v_3v_4\le bV/4$. The diagonal comparisons and the leading deficit therefore give
$$
G\ge c\delta+(1-b)V/4-L\sqrt{8\delta V}.
$$
The stated determinant condition makes this quadratic form positive definite in the square roots. For the limiting assertion fix $a_3=a_4$ large enough that $b<1$ and $8L^2<1-b$ at $t_3=t_4=0$. Every individual drop is at most the centered trace norm of its list. The finitely many positive combined drops thus dominate the scaled short drops for sufficiently small sizes, and continuity preserves the strict inequalities. This argument also covers identically zero residuals.

For example, in dimension four the first two residual lists may be $(1,1,0,0)$ and $(1,1,1,0)$. Each has a missing lower drop. Together they cover both lower ranks, so all sufficiently short third and fourth lists qualify. At equality the estimate forces the leading projections and the two short residuals to be diagonal in the selected basis. It imposes no general simultaneous diagonalization assertion on the remaining two residuals.

## A stronger stability estimate by aligning the leading vectors

In the classification with four simple leading eigenvalues, the exponent $1/24$ can be replaced by $1/6$. The improvement concerns the distance to the entire class of optimizers, with the same shift and Frobenius normalization as above. The examples below show that this exponent is best possible in dimension eight.

Put
$$
u_1=(2+1280d^5)u,\qquad
\tau_1=\sqrt{u_1},\qquad p_1=d^4(1+d^5)u_1,\qquad
\epsilon_1=d^2(4p_1)^{1/3}.
$$
For sufficiently small $u$ the two relative error bounds may be taken to be
$$
4\sqrt{5u}+\sqrt{2d\tau_1},
\qquad
4\sqrt{5u}+\sqrt{(4d+4d^2)\epsilon_1},
$$
respectively. It suffices that the preceding smallness conditions hold, $d^2\tau_1<1/2$ and $\epsilon_1<1$. The symbols with subscript one in this section are local to the estimate.

**A rotation with a quadratic cost.** Take the stabilizer basis and the four labels $b_i$ from the leading-vector argument. They have zero XOR. On each side choose the phase of the leading vector so that its inner product with the corresponding coordinate vector is nonnegative. Rotate the leading vector to that coordinate vector in their plane, fixing its orthogonal complement. Use the identity when the vectors agree. The four skew-Hermitian generators $K_i$ may be taken with operator norms at most
$$
\theta=\arcsin\sqrt{5u}\le2\sqrt{5u}.
$$
Apply the same rotation on each side to all its active projections.

For any one tuple of active ranks let $f(t)$ be the four-linear moment after conjugating the four projections by $\exp(tK_i)$. Its ordered upper bound $M$ holds for all $t$, and $f(0)\ge M-u$. Each Pauli trace is bounded by $d$, and its first and second derivatives by $2d\theta$ and $4d\theta^2$. Indeed the derivatives of a rotated projection are successive commutators, and a trace is bounded by $d$ times the operator norm. Differentiate the product of four traces twice, sum over $d^2$ Paulis and divide by $d$. This gives
$$
|f''(t)|\le64d^5\theta^2 .
$$
By the second difference formula, $f(1)+f(-1)\ge2f(0)-64d^5\theta^2$. Using $f(-1)\le M$ shows $M-f(1)\le u_1$. The estimate is simultaneous for all active tuples and requires no lower bound on the positive gaps beyond the normalization of $u$. The relative Frobenius cost of rotating any input is at most $2\theta$, by integration of the commutator.

**A repeated coordinate pair.** Use translated coordinates with each $b_i$ at zero and write $Q_i$ for any one of the aligned active projections. Every $Q_i$ contains the origin vector in its range. For two of these projections of ranks $k\le l$, taking rank one on the other two sides now eliminates all off-group terms exactly. Thus their diagonals satisfy
$$
\sum_x Q_i(x,x)(1-Q_j(x,x))\le u_1 .
$$
Here the matrices are expressed in their respective translated coordinate systems. The zero XOR of the translations preserves the classical convolution.

Each Pauli outside the commuting group sends every coordinate vector to another, up to phase, by addition of one fixed nonzero binary label $w$. Indeed the commutation signs with the generators specify the change of joint eigenvalues independently of the vector. Translation on each side preserves this displacement. Expand the product of the four traces for that Pauli into at most $d^4$ terms. Each factor of a term is, up to phase, a matrix entry along a pair $\{x,x+w\}$. Pairs containing zero give zero because each projection fixes the origin vector. There are only $d/2-1\le3$ other pairs, so two of the four factors in every surviving term use the same unordered pair.

Relabel those two sides $i,j$ so their ranks are ordered. For $y=x+w$ positivity of $Q_i$ and $I-Q_j$ gives
$$
\begin{aligned}
|Q_i(x,y) Q_j(y,x)|^2
&\le Q_i(x,x)(1-Q_j(x,x))\\
&\quad{}\cdot Q_i(y,y)(1-Q_j(y,y))\le u_1^2 .
\end{aligned}
$$
The orientations do not matter by Hermitian symmetry. The remaining entries have modulus at most one. The full off-group contribution in absolute value is therefore at most $d^5u_1$, including the normalization. This second use of the dimension bound is essential for the improvement.

The expected classical deficit of each active tuple for the rotated inputs is now at most $(1+d^5)u_1$. The argument for a distinguished side applies with threshold $\tau_1$ by the displayed two-side bound and exact inclusion of the origin. The failure probability in the independent placement argument is at most $p_1$. Use the same retention and score-group construction with these parameters. This gives the two distances for the rotated inputs without the first summand. Adding the rotation cost proves the stated estimates.

## Optimal stability exponents in the three dimensions

For a fixed quadruple of spectra with simple largest entries let $\rho$ be the infimum, over maximizing quadruples with those spectra, of the largest of the four relative Frobenius errors after subtracting the respective bottom eigenvalues. The largest exponent $\alpha$ valid for the whole class in $\rho=O_d(u^\alpha)$ is
$$
\alpha(2)=1/2,\qquad \alpha(4)=1/4,\qquad \alpha(8)=1/6 .
$$
The obstructions already occur at fixed spectra with all positive drops equal to one after scaling each input. Thus allowing the implicit constant to depend on the spectra cannot improve these exponents for the class.

### Upper bounds in the two smaller dimensions

For $d=2$ every shifted input is a multiple of its leading projection. Alignment alone suffices. For $d=4$ apply the aligned estimates with $\tau_1=\sqrt{u_1}$. Among the three coordinates other than the origin, each is exceptional on at most one side. At least three sides have at most one exceptional coordinate each. Round all three of these sides, using the integer trace argument on each. The relative cost on each is at most $\sqrt{2d\tau_1}$.

In the independent placement experiment the probability that all three rounded flags occur together is at least $1-3d^2\tau_1>1/2$ for sufficiently small $u$. On the last side retain the placements of weight at least $4p_1$, with the same convention at zero. A failure with one of these placements would have probability greater than $p_1$ when $p_1>0$. At zero it would have positive probability. Consequently the last side has discarded mass at most $4d^2p_1$ and all retained placements maximize the score against the three fixed flags. Apply the score-block estimate only to this last side. Its error is $O_d(\sqrt u)$. Adding the alignment costs gives the asserted upper bounds. In dimension eight the preceding aligned estimate applies directly.

### Fixed-spectrum lower bounds

Use binary labels written as integers. Let $P$ be the projection onto $e_0$ and use at least one input equal to $P$. An input specified below by a set $S$ containing zero and a move $i\to j$, with $i\in S$ nonzero and $j\notin S$, is
$$
A=(P+Q)/2 .
$$
Here $Q$ projects onto the span of the coordinate vectors in $S$ with $e_i$ replaced by $\sqrt{1-h^2}\,e_i+h e_j$, where $0<h<1$. The diagonal of $Q$ is the weighted average of the two set indicators before and after the move, with weights $1-h^2$ and $h^2$, respectively. The diagonal of $A$ is the half-sum of this vector and the indicator of the origin. The active projections of $A$ are $P$ and $Q$. The fixed pure input eliminates every off-group term, so the moment is exactly the average of the classical counts, expanded in the positive drops of each input.

In dimension eight take one fixed pure input and use
$$
\begin{array}{c|c|c}
 & S & i\to j\\ \hline
 X & \{0,1\} & 1\to2\\
 Y & \{0,1,2,3\} & 3\to4\\
 Z & \{0,1,2,3,4,5,6\} & 6\to7
\end{array}
$$
for the other three. For every choice of moves the three sets are nested. All counts involving at most two of the larger prefixes are therefore maximal. With all three larger prefixes the ordered value is eight, counting pairs in $X\times Y$ whose XOR belongs to $Z$. Before the last move the only possible missing label is seven, which no pair produces. After that move the missing label is six. The only possible pair giving six is $(2,4)$ and it occurs exactly when the first two moves are made. Thus $G=h^6/8$ and $u=h^6$.

For any exact maximizing quadruple sufficiently close to these inputs as $h\to0$, the four leading projections must be $P$. Indeed they must be stabilizer projections by the leading-prefix equality, there are finitely many such projections, and the top spectral gaps are fixed and positive. Equivalently, each leading projection is a fixed polynomial in its matrix by spectral interpolation. The first input is then exactly $P$. Write $Q_X^*,Q_Y^*,Q_Z^*$ for the other three larger prefixes of this maximizer. Equality in their count forces
$$
\|Q_X^*e_2\|^2\,\|Q_Y^*e_4\|^2\,\|(I-Q_Z^*)e_6\|^2=0.
$$
Indeed the eight minus the classical moment is a sum of nonnegative terms over all pairs of labels, one of which is this product. The corresponding three norms in the constructed inputs are all $h$. Hence at least one projection changes by at least $h$ in operator norm, costing at least $h/2$ in matrix Frobenius norm. Outside the fixed neighborhood the distance is bounded below by a positive constant for small $h$. This proves $\rho\ge c_8 h$ for some $c_8>0$, including comparison with maximizers in every possible basis.

In dimension four take two fixed pure inputs and the moves $1\to2$ from $\{0,1\}$ and $2\to3$ from $\{0,1,2\}$. Only the simultaneous moves lose one in the two-set overlap. Thus $G=h^4/4$ and $u=h^4$. At equality the product of the diagonal of the smaller projection at two and the complementary diagonal of the larger projection there vanishes. The same norm argument gives $\rho\ge c_4 h$.

In dimension two keep three inputs equal to $P$ and take the last to be the pure projection onto $\sqrt{1-h^2}\,e_0+h e_1$. Then $G=u=h^2$. The only nearby maximizing quadruple consists of four copies of $P$, and the changed projection has Frobenius distance $\sqrt{2}h$. These examples prove all three sharpness statements.

## Equality tests without a simple leading eigenvalue

The prefix method gives an alternative description by subspace incidences. It covers every multiplicity pattern in dimensions two, four and eight. It also identifies a family of spectra with an exact maximum in every qubit dimension. These are conditions on four independently specified spectra of positive matrices.

**Theorem.** Let $d\ge2$ be a power of two. On each side choose a nested flag of spectral projections at the active proper ranks. There is no choice of a subspace inside a tied block. If a list is constant, every quadruple is optimal. Otherwise apply the following rules to each of the finitely many active rank tuples.

Complement the selected projections of ranks above $d/2$. If this makes the number of changes odd and a rank $d/2$ is present, also complement one projection of that rank. Sort the resulting ranks as $a\le b\le c\le e$ and call the corresponding projections $A,B,C,E$. For every Hermitian Pauli label $T$ put
$$
w_T=\operatorname{tr}(ATBT)=\|ATB\|_F^2.
$$
Test the applicable case in the order listed.

1. **Odd number of changes.** For every $T$ with $w_T>0$ require $T\operatorname{ran} C$ orthogonal to $\operatorname{ran} E$.
2. **Product case.** If $I_a\oplus I_b\oplus I_c\subseteq I_e$, require $T\operatorname{ran} C\subseteq\operatorname{ran} E$ whenever $w_T>0$. Here $I_k$ is the binary initial interval of length $k$ and the sum denotes the set of all XORs.
3. **Odd common rank.** Suppose $c=e=r$ is odd and every nonzero $x\in I_a\oplus I_b$ satisfies $|I_r\cap(x\oplus I_r)|=r-1$. Use the three tests below.

If every tuple has a case, the exact maximum is the ordered diagonal value. The optimizing quadruples are precisely the nested flags passing all the indicated tests, with the prescribed eigenvalues on the successive differences. If a tuple has no case the criterion gives no assertion about the four lists. A scalar input needs no tests.

### The odd-rank tests

Let $U,V$ be frames for $C,E$. Form their unit alternating tensors and use the sum and difference coordinates of the odd-rank estimate. Flatten each tensor into a matrix, with its row indexed by the sum and its column by the differences. Call the matrices $F_C,F_E$. Require all three conditions.

- $F_C^*F_C$ and $F_E^*F_E$ are the same rank-one projection.
- For every $T$ with $\det(U^*TV)\ne0$, the range of $A$ is contained in $T\operatorname{ran} B$.
- For every $T$ with $w_T>0$, the dimension of $\operatorname{ran} C\cap T\operatorname{ran} E$ is at least $r-1$.

Changing the frames only multiplies their alternating tensors by unit scalars. The conditions are invariant under these choices.

**Proof.** Terms involving an identity have the same value for every flag. Thus after complementation the difference from the ordered value acquires exactly the parity sign. The complemented initial lists are translates by the common all-ones label. With odd parity all resulting ranks are strictly below $d/2$. An odd number of these translations puts the XOR outside the subgroup $I_{d/2}$, so the reference value of the transformed term is zero. With even parity it is the ordinary ordered count.

In all cases
$$
\Phi(A,B,C,E)=d^{-1}\sum_T w_T\|CTE\|_F^2,\qquad \sum_T w_T=dab .
$$
The squared norm is between zero and $c$. Its two endpoint conditions give exactly the first two tests, since Paulis are Hermitian involutions. In the third case there are $a$ zero translations among the $ab$ pairs. The ordered count is $(r-1)ab+a$. To have equality in the odd-rank estimate, the determinant squares must sum to $d$, their positive terms must occur where $w_T=a$, and the overlap inequality must be an equality at every positive weight. These are three independent nonnegative losses, with the first multiplied by $a>0$. In detail, writing $D_T=|\det(U^*TV)|^2$, the loss multiplied by $d$ is
$$
\begin{aligned}
&a\left(d-\sum_T D_T\right)+\sum_T (a-w_T)D_T\\
&\qquad+\sum_T w_T\left(r-1+D_T-\|CTE\|_F^2\right).
\end{aligned}
$$
The sum of determinant squares divided by $d$ is $\operatorname{tr}(F_C^*F_C F_E^*F_E)$ by the tensor calculation. The two Gram matrices are positive with trace one. Their trace pairing equals one exactly when they are the same rank-one projection, by Frobenius Cauchy-Schwarz and the equality case of the purity bound. The second loss vanishes precisely under the stated inclusion. For the last loss, the multiplicity of one among the singular values of $U^*TV$ is the intersection dimension, since orthogonal projection preserves the norm precisely on its range. This gives the last test. Expanding the four spectral flags with their positive drops proves necessity and sufficiency simultaneously.

### Which spectra are covered

For $1\le k<d$ put $m(k)=\min(k,d-k)$. All tuples are covered if every active proper rank on every side has $m(k)$ a power of two or one less than a power of two. Indeed in even parity let $p$ be the first power of two at least $c$. If $e\ge p$ the product case applies. Otherwise $c=e=p-1$. A nonzero translation in $I_p$ moves the sole missing element of $I_{p-1}$ to another element. The intersection has size $p-2$, as required. All ranks through dimension eight meet the hypothesis.

This is the largest common set of allowed ranks for which the three rules alone always suffice. To check necessity for this restricted assertion, take the same single drop on each side and let $r=m(k)$. For a nondyadic $r$ the product test fails since $I_r$ is not a subgroup. For odd $r>1$ with next power $p$ the two-set sum fills $I_p$, because $2r>p$. If every nonzero translation there had overlap $r-1$, summing overlaps would give $r^2=r+(p-1)(r-1)$, forcing $p=r+1$. Even nondyadic ranks fail the odd-rank test directly. This obstruction concerns the three tests. It gives no counterexample to ordered optimality.

## Stability with arbitrary leading multiplicities

The following weak rate applies whenever every active tuple is covered by the preceding theorem. For nonconstant lists put $u=G/\prod_i g_i$ as in the simple-top result. The distance $\rho$ uses the same shifted relative Frobenius convention. For fixed $d$ one has
$$
\rho\le C_d u^{2/R},\qquad R=16\cdot45^{8d^2-1}.
$$
This rate is only an existence estimate. In particular it carries no assertion of optimality for tied leading eigenvalues.

**Proof.** Use four complex $d$ by $d$ matrices $V_i$, each represented by its real and imaginary parts. For each active tuple $s$ write $H_s(V)$ for the ordered prefix count minus the moment of the four matrices $V_i P_{s_i}V_i^*$, using the standard coordinate prefixes $P_k$. On unitary inputs $0\le H_s(V)\le u$, by the prefix proof and the definition of the gaps. The real polynomial
$$
f(V)=\sum_i\|V_i^*V_i-I\|_F^2+\sum_s H_s(V)^2
$$
has degree at most sixteen in $8d^2$ real variables. Its zero set consists exactly of unitary frames for the maximizing flags. It is compact and nonempty. On the given frames $f\le(d-1)^4u^2$.

Apply the [polynomial gradient inequality of D'Acunto and Kurdyka](https://doi.org/10.4064/ap87-0-5) at each zero, which is critical by nonnegativity. A finite cover gives $\|\nabla f\|\ge c f^{1-1/R}$ on a neighborhood of the zero set with $0<f<1$. A smaller degree permits the same exponent there. For a sufficiently close starting point follow the unit negative gradient until the function vanishes. Along this curve $f^{1/R}$ decreases at rate at least $c/R$. The length is at most $Rf(V)^{1/R}/c$. To justify remaining in the neighborhood, start within half the radius of a compact tube around the zero set and require the length bound to be less than half that radius. Both requirements hold for unitary frames with sufficiently small $f$ by compactness. The path is Cauchy at finite limiting length and can be continued at every positive value of $f$. Thus the limiting frame belongs to the zero set.

For a shifted list $\Lambda$, changing the frame from $V$ to $W$ changes its matrix in Frobenius norm by at most $2\|\Lambda\|_F\|V-W\|_F$. This gives the asserted rate for small $u$. Bounded relative distance handles the remaining values. There are only finitely many active patterns at fixed dimension, so the constants can be chosen independently of the positive drop sizes.

**An improved rate by reflection.** Through dimension eight, if an even set of sides can be reversed to make all tops simple, the exponents $1/2,1/4,1/6$ in increasing dimension still hold as upper estimates for distance. Reverse a side by subtracting its input from the largest eigenvalue times the identity. Even reversal preserves the deficit and the positive gap minima. It preserves the absolute distances between matrices of the same spectrum, and the two shifted norms are within a factor $\sqrt{d-1}$ since each lies between the spectral range and $\sqrt{d-1}$ times that range. Apply the simple-top result, then undo the reversals.

## A square-root estimate for spectra with successive central gaps

For a nonincreasing list on $2^s$ positions impose the following condition. If the list is nonconstant its middle two entries differ strictly. Apply the same requirement to each half, stopping at constant lists. The condition allows ties at the top, at the bottom and in the interior. Strictly decreasing lists and lists with just two constant halves both qualify.

**Theorem.** Suppose every active prefix tuple has the ordered diagonal bound for arbitrary projections of those ranks. In particular the three incidence rules above suffice, and this hypothesis always holds through dimension eight. If all four lists satisfy the successive central gap condition, the distance to the full maximizing set obeys
$$
\rho\le C_d\sqrt{u},\qquad u=G/\prod_i g_i .
$$
As before, $g_i$ is the least positive drop on side $i$ and a scalar side is trivial. In this class the power cannot be increased uniformly, even with fixed two-level spectra. The central gaps supply extra information when the top eigenvalue is simple. They also allow a repeated leading block.

### A simultaneous rounding lemma

Work first with a finite collection of ordered quadruples of flags in a common dimension $m$. A flag may occur in several quadruples. Within a quadruple its four flags are distinct objects and their subspaces are free to vary independently. Assume on each quadruple that all its active proper prefix deficits are universally nonnegative, and on the given flags that each is at most $\varepsilon$. We will move each entire flag by a unitary within $O(\sqrt\varepsilon)$ of the identity in Frobenius norm so as to make every one of these deficits zero. Constants may depend on dimension and collection size. Tuples containing a constant list impose no conditions.

For a nonconstant flag write $X=2P-I$ for its middle projection $P$ of rank $m/2$. The real coefficients $a_T=m^{-1}\operatorname{tr}(XT)$ over nonidentity Paulis have Euclidean norm one. On a quadruple the middle deficit equals
$$
\frac{m^3}{16}\left(1-\sum_{T\ne I} a_{1T}a_{2T}a_{3T}a_{4T}\right).
$$
Indeed the ordered involutions are all the same coordinate sign. For $\delta=16\varepsilon/m^3$, absolute summation and Cauchy-Schwarz imply that each vector has some coordinate of magnitude at least $1-\delta$. More precisely the sum is bounded by $\max_T|a_{iT}a_{jT}|$ for every pair $i,j$. Hence for small $\delta$ all four maximizing labels coincide, since a unit vector cannot have two coordinates above $1/\sqrt2$. The four signs have positive product, as the absolute contribution away from the common label is at most $2\delta$ by Cauchy-Schwarz on any two residual vectors. At any shared flag both label and sign are unique.

For each flag the squared Frobenius distance of $X$ to its signed Pauli is at most $2m\delta$. Rotate its positive subspace to the corresponding eigenspace, moving the entire flag. The principal two-plane rotations have squared distance to the identity at most twice the squared distance between the projectors, by $1-\cos t\le\sin^2 t$ for acute angles. This can be done simultaneously since each flag has a unique target.

After rotation every tested deficit is still $O(\varepsilon)$. To justify the square in this assertion, each prefix deficit is a smooth nonnegative function on a compact unitary product, with uniformly bounded second derivative along unit-speed product geodesics. For a bound $K>0$, Taylor's upper estimate in the negative gradient direction for length $\|\nabla f\|/K$ gives $\|\nabla f\|^2\le2K f$. A second Taylor estimate over distance $O(\sqrt\varepsilon)$ proves the claim. The rotations have geodesic lengths of that order by the principal angle formula. There are finitely many ranks and no eigenvalues in these prefix functions.

### Descent to the two halves

In each connected component of the incidence system (quadruples meeting at shared flags) the common label is the same. Use a common Clifford change making it the first coordinate sign. Such a change preserves the Pauli moment and is undone at the end. In each flag name the higher half zero, irrespective of which physical bit it occupies. There are an even number of reversed names on each quadruple. For block diagonal inputs the moment is precisely the sum of the moments in dimension $m/2$ over four half choices with XOR zero. In fact the Paulis interchanging the blocks have zero trace, and summing the two first-bit modulation signs enforces the parity condition and gives the correct normalization. Reversing an even number of names does not change it.

A proper internal prefix of either half is represented at the parent by that prefix alone in the higher half, or by the full higher half together with that prefix in the lower half. Thus each tested parent prefix has at most one nonscalar child. Terms with a scalar input depend only on traces. In comparing with the ordered reference, which uses the same named halves, those terms cancel. The only possible deficit is the child deficit on the chosen four nonscalar halves, and this occurs precisely for even XOR. Conversely every such tuple of active internal prefixes comes from active parent prefixes. Its universal bound follows by inserting arbitrary child flags into the corresponding blocks of a parent tuple. This uses only the bound on that parent tuple.

Form the smaller simultaneous system from all these even choices, sharing each child when it occurs several times. Its size grows by a factor at most eight per level. The induction hypothesis, starting with dimension one, rounds all these flags by $O(\sqrt\varepsilon)$. Combine the two child unitaries block diagonally on each parent, then undo the common coordinate changes. This proves the lemma for sufficiently small $\varepsilon$.

In the original problem the expansion by positive spectral drops bounds each tested deficit by $u$. Apply the lemma and the frame-to-matrix norm estimate from the preceding proof. The distance is bounded for larger $u$. Dimension fixes the recursion depth and size, so the constant is independent of gaps. At zero the same argument describes all maximizers by compatible signed labels at each tested split. Untested children need no rounding.

### Sharpness in the class

Take four copies of the first half projection and rotate just one through angle $t$ on a coordinate plane spanned by one vector of each half. The first-sign coefficient of its involution becomes $1-4\sin^2(t)/d$. The other three involutions are unchanged. Hence $u=d^2\sin^2(t)/4$. At exact equality all four half projections must be signed Pauli eigenspaces by the middle formula. These form a finite set. Near the original tuple the distance to this set of maximizing tuples is therefore bounded below by a positive dimension-dependent multiple of $|\sin t|$. This proves sharpness.

## Three central flags and a fourth spectrum

There is a stronger form of square-root stability. Suppose all active proper rank tuples have the ordered diagonal bound. Keep the relative distance and the normalization $u$ of the preceding theorem. Omit constant lists, for which the deficit problem is trivial.

**Theorem.** Through dimension eight it suffices that three of the four lists satisfy the successive central gap condition. The fourth may have arbitrary ties, including across the center. In any qubit dimension the same conclusion holds under either of the following assumptions, still subject to the stated ordered bound.

- Three lists are strictly decreasing and the fourth is arbitrary.
- Three lists satisfy the successive central gap condition. On the fourth list every nonconstant dyadic sublist at depth at least two has a central gap. There is no requirement on its first two levels.

In all these cases $\rho\le C_d\sqrt u$. The power is best possible for the class through dimension eight by the two-level rotation. The statement concerns uniformity with respect to the lists within the class.

### Rounding when a central drop is missing

Use the simultaneous system of the preceding proof. At a node of dimension $m$ take the three active middle prefixes and any active proper prefix $P_r$ of the fourth flag. Write $a_{iT}$ for the three unit coefficient lists of their involutions and set $l=\min(r,m-r)$. Put
$$
b_T(r)=\operatorname{tr}(P_r T)/l\qquad (T\ne I).
$$
Each coefficient is real and has modulus at most one by the trace bound on $P_r$ or its complement. On ordered inputs the three central signs coincide and the fourth coefficient at that sign is one. The deficit equals
$$
\frac{m^2 l}{8}
\left(1-\sum_{T\ne I}a_{1T}a_{2T}a_{3T}b_T(r)\right).
$$
Indeed the identity term cancels, and each middle trace on a nonidentity label equals $m a_{iT}/2$.

If the deficit is at most $\varepsilon$, the sum is at least $1-O(\varepsilon)$. By Cauchy-Schwarz its absolute value is bounded by each $\|a_i\|_\infty$. The three unique large coordinates have the same label for small $\varepsilon$. If two differed, the sum of absolute products of those two lists would be $O(\sqrt\varepsilon)$ by separating their largest coordinates. The contribution away from the common label is $O(\varepsilon)$ by Cauchy-Schwarz on two residual lists. Thus at that label $T$ the fourth coefficient is within $O(\varepsilon)$ of the product $\sigma$ of the three leading signs, for every active $r$. In particular a shared fourth flag with a common target label has a unique target sign. This argument does not require the fourth list of coefficients to have norm one.

Let $Q$ be the positive eigenspace projection of $\sigma T$. For the largest active $r<m/2$ the shortfall $\operatorname{tr}(P_r(I-Q))$ is $O(\varepsilon)$. For the smallest active $r>m/2$ one has $\operatorname{tr}((I-P_r)Q)=O(\varepsilon)$. Missing ranks impose no constraints. If the middle rank is active, rotate its projection as before. Otherwise project the first of these subspaces into the range of $Q$ and the second into its orthogonal complement. Orthonormalize by the polar factors. These targets are orthogonal and their projectors differ from the originals by $O(\sqrt\varepsilon)$ by principal angles. There is a single unitary this close to the identity carrying both original subspaces to their respective targets. Indeed for the two projections and their remaining orthogonal summand, sum the products of each target projector with its source projector. This operator intertwines the decompositions and differs from the identity by $O(\sqrt\varepsilon)$. Its polar unitary has the same properties.

All active proper prefixes now lie inside or contain the higher half. The unused central split is allowed inside a constant eigenvalue block. Each tested prefix commutes with that split. The sign product is positive and the parity descent and the Taylor estimate in the preceding proof apply verbatim. In particular the internal child ranks used in the next tests come from actual active parent ranks. No test at an inactive central rank has been added.

### Compatibility across multiple quadruples

The only additional point is that a shared fourth flag might receive two target labels. At the root there is only one quadruple. At depth one, tuples containing the same fourth child have three binary choices of the other children constrained by parity. Two such triples agree in at least one place because they differ in an even number of places. The agreeing flag is nonconstant in every tested tuple. It has a unique central label. The fourth flag therefore gets just one target label. This proves the second higher-dimensional assertion, since deeper levels use the full central lemma. Through dimension eight the only deeper nontrivial split has size two and hence has a central gap whenever nonconstant.

When the first three lists are strictly decreasing, all their children of size at least two are nonconstant. At depth $k$, index the sublists by binary words of length $k$ using higher and lower names. Fix an active fourth word $y$. Every triple $(a,b,c)$ with $a\oplus b\oplus c=y$ occurs: each ancestor of that fourth word is nonconstant, and the first three have no constant ancestor. The incidence graph on these triples is connected by sharing a first, second or third word. To pass from $(a,b,c)$ to $(a',b',c')$ insert $(a,b',a\oplus b'\oplus y)$. Thus uniqueness on shared central flags again gives a single target label for the fourth flag. The common coordinate changes can be taken on each connected component, as in the preceding lemma. This proves the first higher-dimensional assertion.

All estimates concern finitely many rank tuples at fixed dimension. Combining the block unitaries and undoing the changes of coordinates gives the claimed distance estimate. The argument permits arbitrary ties on the fourth side in low dimension. The next sections consider weaker gap assumptions.

## Three successive central gaps in arbitrary qubit dimension

**Theorem.** Let $d$ be any power of two. Suppose every active proper rank tuple has the universal ordered diagonal bound for projections of those ranks. Assume that the first three lists have a central drop on each nonconstant dyadic sublist, including the original list. The fourth list is arbitrary. Then, with the normalization of the preceding two theorems,
$$
\rho\le C_d\sqrt{u}.
$$
The examples with four half projections show that the exponent is optimal for this class in every dimension $d\ge2$. The hypothesis on the rank tuples holds automatically through dimension eight. In larger dimensions it remains an explicit assumption.

The point to address is a repeated fourth flag subject to different target Pauli labels. A fourth spectrum tied across its midpoint need not select a unique middle space. We will temporarily give its different occurrences separate flags. The first three flags always retain their identifications.

### A finite family of inclusion constraints

A flag here records only subspaces $P_r$ at active ranks $0<r<d$. We identify a subspace with its orthogonal projection when taking norms. Write $P\preceq_\delta Q$ if $\|(I-Q)P\|_F\le\delta$. At each dyadic interval of ranks $[a,b]$ with midpoint $h$ one may specify several fixed subspaces $M$ of dimension $h$. Each imposes
$$
P_r\subset M\quad (a<r\le h),\qquad
M\subset P_r\quad(h\le r<b)
$$
at every active rank in that interval. Both conditions apply at the midpoint. Assume every ancestor of a specified interval is specified as well. All targets range over a finite collection. If every inclusion holds with $\preceq_\delta$ in place of containment, then for sufficiently small $\delta$ there is a flag satisfying all of them exactly within $O(\delta)$ of the given flag. The constant may depend on the collection and on $d$.

First, approximate containment in each of several fixed spaces gives approximate containment in their intersection with a constant loss. On the orthogonal complement of the intersection the sum of the complementary projections is positive definite, unless this complement is zero. Take its least eigenvalue there and use the trace against $P_r$. Taking complements gives the corresponding assertion for a span on the lower side. The constants are uniform over finitely many choices.

Start with lower space $A=0$ and upper space $B$ equal to the whole space. At each node all active ranks in its interior have inherited approximate bounds $A\preceq_{O(\delta)}P_r\preceq_{O(\delta)} B$ with fixed $A,B$. At a specified node pass to
$$
(A,\ B\cap\bigcap M)\quad\text{on the left},\qquad
(A+\operatorname{span}\{M\},\ B)\quad\text{on the right},
$$
where the span is that of all the target subspaces. The estimates just proved give the inherited bounds at the next level. At an active midpoint the targets must coincide, because they have equal dimension and each is within $O(\delta)$ of $P_h$. Finiteness excludes distinct choices. This common target satisfies the inherited inclusions exactly, again by finiteness. Assign it to $P_h$. At any split every left output is contained in every right output, by any one of the specified targets. This also handles a midpoint that is absent from the flag.

At an unspecified node with active ranks $r_1<\cdots<r_k$ there are no further targets. One has $A\subset B$ exactly by the approximate bounds and finiteness. The dimensions of $A,B$ bracket all these ranks, since a violation costs at least one in squared Frobenius norm. Rotate the smallest space by $O(\delta)$ so it contains $A$, moving the whole local flag. In fact project an orthonormal basis of $A$ into $P_{r_1}$, take its polar frame, and rotate that frame back to $A$ by the principal planes. Next project the largest rotated space into $B$ and rotate it to this image by $O(\delta)$, fixing $A$ pointwise. The latter is possible because the two spaces contain $A$ and projection onto $B$ fixes $A$. These operations are legitimate for sufficiently small $\delta$, since the restricted projections have smallest singular value at least $\sqrt{1-O(\delta^2)}$. All intermediate spaces are now between the required bounds. A node without active ranks needs no operation. This proves the assertion by finite descent.

The resulting close flag can be realized by one unitary $O(\delta)$ from the identity. Form the consecutive orthogonal differences of its subspaces, adjoining zero and the whole space at the ends. If these projections and the original ones are $Q_j$ and $R_j$, the polar factor of $\sum_j Q_jR_j$ intertwines the two decompositions and is $O(\delta)$ from the identity.

### Descent with separate fourth occurrences

Use the simultaneous descent of the preceding proofs on all tested tuples. At each node ignore tuples containing a constant list, whose deficits vanish identically. When the fourth flag occurs in several tuples make a separate copy in each, initially at the same position in the same physical space. For each tuple take the first three middle projections and each active fourth prefix. The coefficient estimate of the preceding section gives a unique common label for the first three and the required fourth sign. These labels agree across every shared one of the first three flags. Consequently a common Clifford can be used in each component connected through those flags. Choose all such changes from fixed finite lists.

Round the first three flags simultaneously, each just once at this level. For each fourth occurrence use the one-flag rotation of the preceding proof. Its tested prefixes now lie inside or contain the prescribed higher half according to rank. The change is $O(\sqrt u)$ at the root. Nonnegativity and the Taylor estimate keep all child deficits $O(u)$. The ordered bound for each child tuple follows by inserting its arbitrary flags into the corresponding parent blocks, exactly as in the descent to two halves. Repeat the copying operation after taking the even-parity children. At any shared child on the first three sides the coordinates inherited by that child are identical at all its occurrences, since its parent had been treated simultaneously. There are finitely many levels and at most a dimension-dependent number of copies.

Record every prescribed fourth higher half in the original register. More explicitly a node with interval $[a,b]$ has a physical block of size $b-a$ and a fixed preceding sum of blocks of size $a$ in the named order on that path. The target $M$ is that preceding sum plus the named higher half of the current block. Its rank is $h=(a+b)/2$. Use only the chosen Clifford identifications, block inclusions and signs to specify these spaces. The small rotations move flags to the prescribed blocks and never enter the definition of a target. Thus even if fourth occurrences use different charts, all the targets belong to a finite family. At each node all active fourth ranks in its interior were tested against the three middle ranks. Along any path the auxiliary fourth flag differs from the original one by $O(\sqrt u)$ after lifting back, because the block rotations on that path extend by the identity and there are only finitely many levels. Therefore every recorded inclusion holds on the original active flag with error $O(\sqrt u)$. A record at a descendant has records at all ancestors.

Apply the inclusion result with $\delta=O(\sqrt u)$ to obtain a **single** corrected fourth flag. Keep all the first three corrections. To check attainment, follow any original tested prefix tuple. At its first split, the four projections commute with the prescribed halves. The trace-only terms cancel against the ordered reference, and at most one child term can have a deficit. It must come from four nonscalar restrictions with even parity. In that case the corresponding fourth restriction is an active internal prefix. The recorded inclusions at the next node hold in its block after subtracting the preceding blocks. This follows from the ancestor inclusions, even when an ancestor midpoint was inactive. Thus the same argument repeats down the path. In dimension one no deficit remains. This proves simultaneous attainment for all tested tuples.

Finally apply the weighted expansion and relative distance comparison used in the simultaneous rounding lemma. Dimension bounds the number of choices of active ranks and the number of nodes, so a single constant suffices. For larger $u$ use boundedness of the normalized distance. The next argument treats two specified lists.

## Two central flags suffice

**Theorem.** Suppose all active proper rank tuples satisfy the universal ordered bound. In any qubit dimension it suffices for **two** of the four lists to have a central drop in every nonconstant dyadic sublist, including the whole list. The other two can have arbitrary ties. Under the same conventions as above,
$$
\rho\le C_d\sqrt u.
$$
The power is sharp for this class. For every $d\ge4$ one such list alone does not suffice, even for fixed spectra for which every tested rank tuple has the product bound. The ordered-bound hypothesis of the positive result is automatic through dimension eight. It is a separate assumption in higher dimensions.

Label the two specified sides 1 and 2. At the middle test their involutions need not concentrate on one Pauli. We first show how to replace the two involutions by balanced sign functions on a common binary space. A permutation of this space will then make them coordinate signs. We prove the invariance needed for these permutations only on tuples satisfying explicit containment constraints.

### Rounding the two middle involutions

Consider a nonconstant quadruple at a node of dimension $m$. Write $X_i=2P_{i,m/2}-I$ and $a_{iT}=\operatorname{tr}(X_iT)/m$ for $i=1,2$. For each active proper prefix $P_{j,r}$ of side $j=3,4$ put
$$
l_r=\min(r,m-r),\qquad b_{jT}(r)=\operatorname{tr}(P_{j,r}T)/l_r\quad (T\ne I).
$$
The two real vectors $a_i$ on the nonidentity labels have norm one. Each $b$ has entries of modulus at most one. For the tuple of ranks $m/2,m/2,r,s$ its deficit is
$$
\frac{m l_r l_s}{4}
\left(1-\sum_{T\ne I}a_{1T}a_{2T} b_{3T}(r)b_{4T}(s)\right).
$$
Indeed only the first sign contributes to the nonidentity sum of the ordered reference. This also proves the ordered bound for these tuples directly.

Assume every tested deficit is at most $\varepsilon$. For each $r,s$, writing $b=b_3(r)b_4(s)$ for the pointwise product, we have
$$
\|a_1-b a_2\|_2^2=O(\varepsilon),\qquad
\sum_T a_{iT}^2(1-b_T^2)=O(\varepsilon)\quad(i=1,2).
$$
Use the inner product bound, the norm bounds and Cauchy-Schwarz in both orders. Retain labels with $|b_{jT}(r)|\ge9/10$ for every prefix on both sides. The squared mass of either $a_i$ elsewhere is $O(\varepsilon)$ by summing the second estimate over the finitely many ranks. Retained labels commute in pairs. Use any one of the normalized small projections, meaning $P_{j,r}/l_r$ for $r\le m/2$ and $(I-P_{j,r})/l_r$ otherwise. Anticommuting observables have squared expectations of sum at most one.

Truncate the Pauli expansion of each $X_i$ to the retained labels. The error is $O(\sqrt\varepsilon)$ in Frobenius norm at fixed dimension. In a simultaneous stabilizer basis the truncated operator is diagonal. Its eigenvalues are within $O(\sqrt\varepsilon)$ of the signs of an involution with equal multiplicities. Rounding each to the nearer sign gives a balanced involution $Y_i$ at the same order of error, in the commuting algebra. The possible $Y_i$ form a finite set at fixed dimension. In particular a flag shared by several quadruples receives just one $Y_i$ for sufficiently small $\varepsilon$.

The two rounded Pauli coefficient vectors have identical support $S$ and identical absolute coefficients there. To see this, use $\|a_1-ba_2\|_2=O(\sqrt\varepsilon)$ and its reverse to compare the absolute coordinates, and then use finiteness. On $S$ their original coefficients are bounded away from zero, so every $|b_{jT}(r)|$ is $1-O(\varepsilon)$ there. For all ranks the sign of the product of the two rounded coefficients equals the sign of $b_{3T}(r)b_{4T}(s)$. Thus on each side the sign of $b_{jT}(r)$ is independent of its own rank. This uses the full Cartesian product of tested prefixes. The property persists in each retained quadruple of child lists. Every proper active prefix of a child lifts to a proper active prefix of its parent by adding the preceding half when needed. The parity of the four child blocks is fixed throughout this product.

### Joint eigenspaces and the coordinate changes

As in the simultaneous rounding lemma, connect quadruples sharing a flag on either of the first two sides. Give each occurrence of each of the other sides a temporary separate copy. The support $S$ is common in a connected component. Use a common Clifford to put its binary span into the first $h$ modulation coordinates, where $h$ is its binary dimension. Use standard signs for the resulting diagonal Paulis. The first $h$ bits label $N=2^h$ joint eigenspaces of dimension $m/N$. Each $Y_i$ is a balanced sign function on these labels, constant within each block.

On a copied side $j$ use orientation $\sigma=1$ for a rank at most $m/2$, and $\sigma=-1$ for one above it. The corresponding small projection is $P_{j,r}$ or $I-P_{j,r}$. For each orientation present it lies, up to squared leakage $O(\varepsilon)$, inside a single block $z_j^\sigma$. Indeed take a basis from $S$. Each of these commuting generators puts all but $O(\varepsilon)$ of the trace on its prescribed sign. Sum the shortfalls to pass to their intersection. Its character on a label $v\in S$ is
$$
(-1)^{v\cdot z_j^\sigma}=\sigma\,\operatorname{sign} b_{jv}(r).
$$
This holds for the other supported labels as well, by the same expectation estimate. The block is independent of rank for that orientation. Two orientations on one side give distinct blocks. In particular if the middle rank is active then $N=2$, since a rank-$m/2$ projection cannot have vanishing leakage outside a block of smaller dimension.

Rotate each of the first two flags to its rounded middle involution. On each copied side rotate the largest small projection of each orientation into the corresponding block, using the polar argument above. Two such projections are orthogonal by nesting of the original prefixes, and so are their targets. A single rotation on each copy therefore works for all its ranks. The rotations are $O(\sqrt\varepsilon)$ and all deficits remain $O(\varepsilon)$ by the nonnegative Taylor estimate. At this point, for every pair of orientations in a quadruple the exact rounded sign functions satisfy
$$
Y_2(y+z_3^\sigma+z_4^\eta)=\sigma\eta\,Y_1(y).
$$
This follows coefficient by coefficient from the sign rule. Here addition is binary.

Choose one balanced function $f$ in the component. By connectedness each specified flag has a representation
$$
Y_i(y)=s_i f(y+t_i),\qquad s_i\in\{1,-1\}.
$$
Choose one such representation per flag. The function $f$ has no nonzero translation period, since its Fourier support spans all $h$ coordinates. Thus at most one translation $w$ reverses its sign. Choose a permutation $\pi$ on the block labels whose first bit is zero precisely on $f=1$. If $w$ exists choose it so that $\pi(y+w)=\pi(y)+e$, where $e$ toggles the first bit. This is possible by pairing opposite signs. With $b(1)=0,b(-1)=1$, use on each specified flag the block permutation
$$
\pi_i(y)=\pi(y+t_i)+b(s_i)e .
$$
It takes its higher half to first bit zero. On each copy take any permutation sending the prescribed $z_j^\sigma$ to $b(\sigma)e$ for every orientation present. Each permutation acts identically on the internal block coordinates.

For every $y$ the displayed sign relation implies
$$
\pi_2(y+z_3^\sigma+z_4^\eta)=\pi_1(y)+(b(\sigma)+b(\eta))e .
$$
In fact $z_3^\sigma+z_4^\eta+t_1+t_2$ is a period or a sign reversal of $f$ according to the sign of $\sigma\eta s_1s_2$. In the former case it is zero and in the latter case it is $w$. This proves the identity even if the chosen representations differ along a cycle of the incidence system.

### Why the moment is preserved

For a tested tuple replace a large prefix on side 3 or 4 by the identity minus its small projection. Every term with an identity depends only on traces. For the other term the two small projections are supported in single blocks $z_3^\sigma,z_4^\eta$. Any Pauli translating a block label has zero trace against either of them. Summing the remaining modulation signs gives exactly
$$
\sum_{y\in\mathbb F_2^h}
\Phi_{m/N}\big(A_{yy},B_{y+z,y+z},C_{z_3^\sigma,z_3^\sigma},E_{z_4^\eta,z_4^\eta}\big),
\qquad z=z_3^\sigma+z_4^\eta.
$$
Here $A,B$ are the two specified prefixes and $C,E$ the small projections. The factor $N$ from summing signs changes $1/m$ to $1/(m/N)$. The permutation identity preserves this sum by reindexing. This proof allows arbitrary off-diagonal blocks on the first two sides. It uses the single-block condition on both other sides. It does not assert invariance under arbitrary independent permutations.

The flags now commute at every active prefix with the first-bit split and have the usual ordering of the two halves. Each prefix is either within the higher half or contains it. The parity argument of the simultaneous rounding lemma applies. Universal child bounds follow by inserting arbitrary child projections into standard first-bit halves of a parent rank tuple, independently of the preceding permutations. Continue with the even children, retaining all shared flags on the first two sides. Their nonconstant children still satisfy the required middle gap. Ignore quadruples with a constant flag. The number of nodes and choices of coordinate maps is bounded in terms of $d$.

### Returning from the copies

The copied flags need their single-block conditions when the permutations are undone. Record the ordinary half targets as before and also the following stronger constraints at each visited node of a copied side. For a node $[a,b]$ let $L$ be its preceding sum of blocks and $U$ its sum through the end of the current block. For all active ranks in the left interior up to the midpoint require
$$
P_r\subset L\oplus Z_+ .
$$
Here $Z_+$ is the specified positive-orientation block, in the original coordinates of this path. For ranks strictly between the midpoint and $b$ require
$$
U\ominus Z_-\subset P_r ,
$$
where $Z_-$ is the negative-orientation block. Use a condition only when that orientation occurs. The blocks are pulled back through the finite coordinate maps, with no small rotations in the targets. On either copied side every condition holds on its initial flag with $O(\sqrt\varepsilon)$ error, by following that path up to the node. Later operations on the copy need not preserve it. Every ancestor of a recorded node is recorded.

The inclusion lemma for one flag still applies. In its left step intersect the upper space also with all $L\oplus Z_+$, and in its right step add all $U\ominus Z_-$ to the lower space. The same fixed-space estimates apply, and the ordinary half targets still separate left from right. At an active midpoint the positive block is a whole half and the extra constraint is redundant. Thus obtain a single corrected flag on each of sides 3 and 4 within $O(\sqrt\varepsilon)$, satisfying every recorded condition. Keep the simultaneous corrections on sides 1 and 2.

Follow any tested tuple again. At the root both small projections meet the single-block condition, so the permutations preserve its value. The higher and lower half restrictions give only trace terms and a possible even child. At each such child subtract the fixed preceding blocks. The recorded inclusions for that child are then exactly the required conditions on its internal prefixes, because the ancestor inclusions put them between the preceding sum and the sum through the block. The same argument therefore applies until no deficit remains. The rotations and their inverses in the original coordinates have total cost $O(\sqrt\varepsilon)$ on each flag. In particular the fixed permutations serve only as changes of coordinates in this proof. Applying the spectral-drop expansion with $\varepsilon=u$ and the previous relative distance estimate gives the theorem.

### Why one specified list can fail

Two-level half projections give sharpness of the square-root power for the class just proved. For a different obstruction take $d=2m\ge4$, $P$ the first coordinate line and $P_j$ the ordered prefix of rank $j$, numbering coordinates from zero. Use two copies of $P$. On a third side use
$$
A=m^{-1}(P_1+\cdots+P_{m-1}+Q),
$$
where $Q$ is $P_m$ with $e_{m-1}$ replaced by $\sqrt{1-t^2}e_{m-1}+t e_m$. On the last side use $(P+R)/2$, where $R$ is $P_{m+1}$ with $e_m$ replaced by $\sqrt{1-t^2}e_m+t e_{m+1}$. Take $0<t<1$. The list of $A$ satisfies the successive central gap condition, since the first half is strictly decreasing and the second half constant. The other three lists fail it at the root.

All active tuples have two rank-one inputs and their ordered value is the smaller of the remaining ranks, by the product bound. The two fixed pure inputs give the dot product of the remaining diagonals. The sole positive deficit is for $Q,R$, with value $t^4$. Thus $u=t^4$. At a nearby exact maximizer all leading projections must still be $P$. Indeed the four rank-one test forces stabilizer lines by the unit Pauli moment argument and Hölder's inequality, and there are only finitely many such lines. The top gaps are fixed. Equality for the two larger prefixes forces either $Q^*e_m=0$ or $(I-R^*)e_m=0$, where stars denote the corrected projections. This follows by writing the deficit as a sum of nonnegative products of diagonal entries. Both corresponding norms before correction are $t$. Each active projection is a fixed interpolation polynomial of its input for these fixed spectra. Thus the relative distance is at least $c_d t$ for small $t$, also allowing maximizers outside the chosen neighborhood. This excludes a square-root estimate with just one specified list.

## Sharp bounds when some lists have just one leading line

Suppose every list has a simple largest entry. Subtract its bottom entry as before. Call a side pure if the resulting matrix has rank one. Suppose $a=1$ or $2$ specified sides are pure. Under the ordered upper bounds on active tuples,
$$
\rho\le C_d u^{1/(2(4-a))}.
$$
For $a=2$ these upper bounds are automatic in every dimension by the product bound. The exponent $1/4$ is optimal for this class for every $d\ge4$, even with one further list satisfying the successive central gap hypothesis. For $a=1$ the exponent $1/6$ is optimal for every $d\ge8$ within the stated class. With at least three pure sides the same proof gives the square-root bound.

### Proof

The four leading lines are active. The leading-line argument uses only the deficit of this tuple and works in every dimension. Rotate those lines to four coordinates of a common stabilizer basis with zero total XOR as in the alignment proof. Each rotation costs $O_d(\sqrt u)$ in relative distance. Applying the second difference estimate there to every tested tuple gives deficits at most $C_d u$ after alignment. The ordered upper bounds for the perturbed inputs are used in this step.

Each specified pure side now has just one active prefix. It is a coordinate projection, so all terms outside the commuting Pauli group vanish exactly. In particular no restriction on the number of disjoint pairs of a given displacement is needed. On each of the remaining $k=4-a$ sides take the independent distribution of at most $d^2$ placements from the proof for lower multiplicities. For each active rank tuple the expected deficit in the classical count is at most $C_d u$. Every count deficit is a nonnegative integer by the hypothesis applied to coordinate projections. Hence the probability of at least one failed count is at most $p=d^4 C_d u$.

When $p>0$, discard placements of probability less than $(2p)^{1/k}$ on each of the $k$ sides. For sufficiently small $u$ this leaves a nonempty set on each side and loses probability at most $d^2(2p)^{1/k}$ there. Every retained combination passes every test since its probability is at least $2p$. At zero keep all positive probabilities. Enlarge the sets in turn using the sums of the diagonal score matrices as in the proof for lower multiplicities. That argument only uses rearrangement, the product of retained sets and the discarded mass. The error in passing to a matrix with the required spectrum on the resulting score blocks is at most a dimension constant times the square root of the discarded probability. Every resulting combination is still optimal since a specified pure input stays diagonal. Adding the alignment cost proves the estimate for $k=1,2,3$. The large-deficit case follows by the trivial relative bound of two.

For two pure sides use the example at the end of the preceding section. It has $u=t^4$ and distance at least $c_d t$, including comparison with the full maximizing set. For one pure side take the eight-coordinate example with three moves from the proof of the optimal exponents and append zeros in all higher dimensions. Its ranks are still drawn from $1$, from $1,2$, from $1,4$ and from $1,7$ respectively. At every active tuple the first three ordered prefixes have their binary sumset inside the fourth when the latter has rank seven. Indeed the sumset is inside the first four positions. If the fourth has rank one, two sides have rank one and the other two ordered prefixes are nested. Thus all upper bounds used here follow from the product inequality. The counts, the deficit $h^6$ in normalized units and the forced zero product at coordinates $2,4,6$ are unchanged. The leading-line rigidity argument holds at each fixed dimension, giving the same lower order of distance. This proves both optimality assertions. The estimates leave open the optimal unrestricted powers beyond the stated classes.

## The exact exponent for each pair of remaining spectra

**Theorem.** Fix four nonconstant spectra in any qubit dimension $d\ge2$, each with a simple largest eigenvalue. Suppose that after subtracting their respective bottom eigenvalues the first two matrices have rank one. Write $I,J$ for the sets of active ranks of the third and fourth lists, respectively. Thus $1\in I\cap J$. Mark the ranks
$$
\{0,d\}\cup(I\cap J).
$$
Look between consecutive marked ranks. The largest exponent in a bound $\rho\le C u^\alpha$ for these fixed spectra is
$$
\alpha=
\begin{cases}
1/4&\text{if some open interval contains a rank of each list},\\
1/2&\text{otherwise}.
\end{cases}
$$
Here $\rho$ is the distance to the entire maximizing set in the shifted relative Frobenius metric and $u=G/\prod_i g_i$ uses the smallest positive drops. The upper constants can depend on dimension alone in this normalization. This gives a decision for each fixed pair of lists, including arbitrary repetitions below the top. The preceding class bound alone would not distinguish these alternatives.

### Common prefixes

Every active tuple has two rank-one inputs. Its ordered value is the smaller of the other two ranks, an upper bound by the product inequality. Thus every such tuple has deficit at most $u$. Apply the leading-line alignment and second difference estimate above. Their hypotheses hold at every rank tuple used here. In translated coordinates all four leading lines are at zero, the first two inputs are diagonal, and for the other two flags $P_k,Q_l$ we have
$$
0\le\min(k,l)-\sum_j P_k(j,j)Q_l(j,j)\le C_d u .
$$
The four translations have zero total XOR. From now on we work in these translated coordinates.

For each common active rank $k$, put $p_j=P_k(j,j)$ and $q_j=Q_k(j,j)$. Twice the deficit is
$$
\sum_j \big(p_j(1-p_j)+q_j(1-q_j)+(p_j-q_j)^2\big).
$$
Consequently for small enough $u$ the two diagonals round at $1/2$ to the same set $S_k$. Indeed every entry is within $2C'_d u$ of zero or one, and paired entries differ by at most $\sqrt{C'_d u}$. Summing and using integer ranks gives $|S_k|=k$. The sets are nested by monotonicity of the flags. For the coordinate projection $D_k$ on this set,
$$
\|P_k-D_k\|_F^2=2\sum_{j\notin S_k}p_j\le C''_d u ,
$$
and likewise for $Q_k$. Include the exact zero and identity projections at the endpoints.

On each side one unitary at distance $O_d(\sqrt u)$ from the identity aligns all these common prefixes. To see this, take the differences $B_j$ of successive original marked projections and the corresponding differences $D'_j$ of the target projections. The map $\sum_j D'_j B_j$ differs from the identity by $O_d(\sqrt u)$ in operator norm. It is invertible for small $u$. Its unitary polar factor intertwines the two decompositions since the positive factor commutes with all $B_j$. That unitary is also within $O_d(\sqrt u)$ of the identity by the singular value bounds. Conjugation has at most twice this relative Frobenius cost. In particular, the marked leading line is preserved.

If no interval has internal ranks of both lists, any two active ranks from different lists are separated by a marked rank, allowing either endpoint. The smaller prefix is then contained in a common coordinate projection which is contained in the larger prefix. Their diagonal dot product equals the smaller rank. All active tuples are therefore exact after alignment. Undo the translations to obtain the upper estimate. For large $u$ use the trivial relative bound of two. In the other case the preceding two-pure-side estimate gives the power $1/4$.

### Obstructions for the prescribed spectra

Start with all four ordered diagonal matrices, using coordinates $0,\ldots,d-1$. Suppose an open interval has ranks from both lists. In the ordered union of the two sets inside the interval choose consecutive ranks $p<q$ belonging to opposite lists. Interchange the lists if necessary so that $p\in I$ and $q\in J$. Then $p\ge2$, $q\le d-1$, neither rank is common and no active rank lies strictly between them.

Rotate the third flag from $e_{p-1}$ towards $e_p$ and the fourth from $e_p$ towards $e_q$, each with sine $t>0$. The rotations preserve both spectra. Only the active projections of ranks $p$ and $q$ change, respectively. In fact the second rotation can affect only ranks strictly above $p$ and at most $q$. Every unchanged opposite prefix still gives full overlap with the changed prefix. For rank $p$ an opposite rank is at most $p-1$ or at least $p+1$. For rank $q$ the unchanged opposite ranks are at most $p$ or at least $q+1$. The only loss is the product $t^2 t^2$ at coordinate $p$ in the comparison of the two changed prefixes. Hence $G$ is $t^4$ times the two pure drops and the positive drops at $p,q$.

For these fixed spectra every active spectral projection is a fixed polynomial of its matrix by interpolation at the distinct eigenvalues. It is Lipschitz on the corresponding compact orbit. At every sufficiently close maximizer all leading lines are exactly the original ones by the finite stabilizer-line condition for the rank-one tuple. The two pure inputs then force diagonal overlap at ranks $p,q$. Thus either the corrected rank-$p$ projection kills $e_p$ or the corrected rank-$q$ projection fixes $e_p$. Before correction the two relevant error norms are both $t$. This gives relative distance at least $c t$, with $c>0$ depending on the fixed spectra. Maximizers outside that neighborhood have distance bounded away from zero. No larger exponent is possible.

Finally, for every choice of the lists one may rotate just the first pure input from $e_0$ towards $e_1$ with sine $t$. The other three inputs are diagonal, so each tested deficit is at most $d t^2$ by linearity in the changed diagonal. The leading tuple loses exactly $t^2$. The same finite-line argument gives distance at least $c t$. This rules out an exponent above $1/2$ and completes the classification.

## Explicit lower constants for the two sharpness examples

Let $A_i$ be the four shifted matrices and put
$$
\delta=\min_i\frac{g_i}{\|A_i\|_F}
$$
with $g_i$ the smallest positive drop. In **both** sharpness constructions above one may take
$$
\rho\ge\delta t\qquad(0<t\le1/4).
$$
Here the comparison includes every exact maximizer. In particular a separate compactness argument for a neighborhood is unnecessary. The bound is uniform for normalized drops bounded below.

For any two isospectral matrices $A,\widetilde A$ write $P,\widetilde P$ for the projections above a drop of size $g$ at rank $k$. In respective ordered eigenbases $v_i,w_j$ with common list $\lambda$,
$$
\begin{aligned}
\|A-\widetilde A\|_F^2
&=\sum_{i,j}(\lambda_i-\lambda_j)^2|\langle v_i,w_j\rangle|^2\\
&\ge g^2\|P-\widetilde P\|_F^2 .
\end{aligned}
$$
Indeed the cross terms with exactly one index at most $k$ sum to the squared projection distance before multiplication by $g^2$.

The leading lines of every exact tuple are stabilizer lines. Any such line other than the coordinate origin has squared overlap with that origin at most one half. For a stabilizer state with a nondiagonal Pauli stabilizer, this follows by the nonzero binary translation pairing coordinates of equal modulus. Otherwise the line is a coordinate line. Thus a changed target line has projection distance at least one from the origin projection. Every perturbed leading projection in these examples has distance at most $\sqrt2 t$ from it, so the preceding comparison gives at least $\delta(1-\sqrt2 t)\ge\delta t$.

It remains to compare with exact tuples keeping all leading lines at the origin. In the example rotating a pure input, its leading projection alone gives $\sqrt2 t$ in projection distance. In the two-rotation example the two pure inputs are fixed. For the active ranks $p<q$ the equality of diagonal overlap says
$$
\sum_j P_p(j,j)(1-Q_q(j,j))=0
$$
for the corrected projections. Each summand is nonnegative. At coordinate $p$ this forces one of the two alternatives in the preceding proof, and the error on that coordinate vector alone is $t$. Applying the gap comparison finishes the estimate. This argument uses the simple tops and the two pure shifted inputs in the exponent classification.

## Exact distance along the two rotation families

For the example with just the first pure input rotated, put $b=1$. For the example with ranks $p<q$ put
$$
b=\min\left\{\frac{\lambda_p(A_3)-\lambda_{p+1}(A_3)}{\|A_3\|_F},
\frac{\lambda_q(A_4)-\lambda_{q+1}(A_4)}{\|A_4\|_F}\right\},
$$
where the eigenvalues are numbered from one and the coordinate vectors from zero. Interchange the last two inputs if necessary as in the construction. For both examples,
$$
\rho\ge\sqrt2\,\delta t\quad(0<t\le1/4),\qquad
\rho=\sqrt2\,b t\quad
\left(0<t\le\min\{1/4,\delta/(\sqrt2(b+\delta))\}\right).
$$

To see this, note that for equal-rank projections $P,R$,
$$
\|P-R\|_F^2=2\|(I-R)P\|_F^2=2\|(I-P)R\|_F^2 .
$$
For the rank-$p$ alternative, the corrected projection $R$ kills $e_p$. Hence $\|P(I-R)\|_F\ge\|P e_p\|=t$ for the rotated projection $P$. At rank $q$ the corrected projection fixes $e_p$, giving $\|(I-P)R\|_F\ge t$. In either case the gap comparison at the actual affected drop gives relative distance at least $\sqrt2\,bt$ when all leading lines are kept. For the pure rotation this follows from the distance between the leading projections alone.

When some leading line is changed from the original origin, the preceding lower bound is $\delta(1-\sqrt2 t)$. It dominates $\sqrt2\,\delta t$ throughout the first range and $\sqrt2\,bt$ in the second. For the matching upper bound undo the cheaper rotation, or the only rotation. At rank $q$ the mixed coordinates $p,q$ have eigenvalue difference exactly the drop at $q$, because there is no intervening active rank of that list. The change at rank $p$ mixes adjacent coordinates. Undoing either move restores every diagonal overlap, including that of the two changed prefixes, so the resulting tuple is exact. Its largest relative Frobenius change is precisely $\sqrt2\,bt$. This computes distance to the full equality set along these paths.

## Several disjoint rotations and distance to equality

Retain the two pure shifted inputs, the four simple tops and the active rank hypotheses of the exponent classification. Use the third and fourth lists in that order. Select any finite family of pairs $(p_i,q_i)$ of the type used in the two-rotation construction. Here $p_i$ is active only in the third list, $q_i$ only in the fourth, $2\le p_i<q_i\le d-1$, and neither list has an active rank strictly between them. Require $q_i<p_{i+1}-1$. Rotate the third flag in coordinates $p_i-1,p_i$ with sine $s_i$ and the fourth in $p_i,q_i$ with sine $t_i$, where all sines lie in $[0,1]$.

Write $a_i,b_i$ for the positive drops at these ranks in their respective lists, and put
$$
L^2=2\min_{E\subseteq\{1,\ldots,m\}}
\max\left\{\sum_{i\in E}\frac{a_i^2s_i^2}{\|A_3\|_F^2},
           \sum_{i\notin E}\frac{b_i^2t_i^2}{\|A_4\|_F^2}\right\},
$$
where $m$ is the number of pairs. Then
$$
\min(\delta,L)\le\rho\le L .
$$
In particular $\rho=L$ whenever $L\le\delta$. The gap in the ordered value is the product of the first two pure drops times $\sum_i a_i b_i s_i^2t_i^2$.

**Proof.** Each rotation changes just the one indicated active projection. In different coordinate intervals the smaller changed projection has its entire diagonal support where the larger one has diagonal one. For unchanged opposite prefixes the argument for a single interval applies verbatim. At the two indicated ranks of interval $i$ the sole overlap deficit is $s_i^2t_i^2$ at coordinate $p_i$. This proves the gap formula. Undo the third rotation on $E$ and the fourth on its complement. Every overlap is then exact. Disjoint supports make the squared Frobenius changes additive. At the fourth rotation the eigenvalue difference is exactly $b_i$ by the absence of intervening drops and of a fourth-list drop at $p_i$. This gives the upper bound.

All original leading lines stay at the origin. Changing any one to another stabilizer line costs at least $\delta$. With the lines fixed, at each interval the corrected third projection kills $e_{p_i}$ or the corrected fourth projection fixes it. Assign the index to $E$ in the first case and to its complement in the second, resolving any tie arbitrarily. To sum the individual lower bounds use the stronger gap comparison
$$
\|A-\widetilde A\|_F^2\ge
\sum_k g_k^2\|P_k-\widetilde P_k\|_F^2 .
$$
Here the sum runs over the positive spectral drops $g_k$ of one list. In the eigenbasis expansion above, the squared eigenvalue difference is the square of a sum of nonnegative drops and hence at least the sum of their squares. Each projection difference counts exactly the two directions across its drop. The single-coordinate tests now give at least $2s_i^2$ or $2t_i^2$ in squared projection distance as assigned. Taking the maximum of the two relative changes and then the minimum over assignments proves the stated lower bound. This also treats a zero sine, with no division by an angle.

## Interacting rotations and weighted vertex covers

The two endpoints of a comparison may each participate in other comparisons. The exact distance then involves a vertex cover, in the graph-theoretic sense of choosing vertices meeting every edge.

**Theorem.** Keep the hypotheses on the four lists and the active rank bounds of the preceding distance formula. Choose a chain of strictly increasing ranks $r_1,\ldots,r_m$ between $2$ and $d-1$. Each occurs in just one of the last two lists, denoted by $\ell(i)\in\{3,4\}$. These lists alternate along the chain. There are no other active ranks of either list strictly between consecutive ranks. Put $r_0=r_1-1$. In list $\ell(i)$ rotate coordinates $r_{i-1},r_i$ by a sine $s_i\in[0,1]$. This prescription uses disjoint coordinate pairs within each list. Several chains may be used if their closed coordinate intervals $[r_0,r_m]$ are disjoint and ordered.

Make a graph with the rotations as vertices and with an edge between successive vertices of each chain. Let $a_i$ be the positive spectral drop at $r_i$ in its own list and $b_1,b_2$ the two pure drops. Then the objective deficit is
$$
G=b_1b_2\sum_{\{i,j\}\text{ an edge}} a_i a_j s_i^2s_j^2 .
$$
For the distance define
$$
L^2=2\min_{E\text{ a vertex cover}}
 \max_{\ell=3,4}\sum_{i\in E,\ \ell(i)=\ell}
 \frac{a_i^2 s_i^2}{\|A_\ell\|_F^2} .
$$
As before $\min(\delta,L)\le\rho\le L$, giving equality $\rho=L$ for $L\le\delta$. A vanishing sine causes no exception. A vertex of weight zero may be included at no cost.

**Proof.** In its list a rotation can change only prefixes of ranks strictly greater than $r_{i-1}$ and at most $r_i$. The only active one is $r_i$. On the diagonal it loses $s_i^2$ at $r_{i-1}$ and gains the same at $r_i$. A smaller changed prefix has its support where the larger one has diagonal one unless the ranks are successive in the same chain. For successive ranks the only loss is the product of the two squared sines at the shared coordinate. An unchanged smaller opposite prefix has rank at most $r_{i-1}$ and an unchanged larger opposite prefix has rank above $r_i$. Both therefore retain the full overlap. This proves the deficit formula by the active projections expansion.

Undoing the rotations in any vertex cover restores all optimal overlaps. Disjointness within each list and the absence of intervening drops make the cost in that list the sum of the indicated squared changes. Conversely a maximizer changing one of the leading lines costs at least $\delta$. If it keeps them, take an edge $i,i+1$. At the shared coordinate $r_i$, full diagonal overlap requires the smaller corrected projection to kill that coordinate vector or the larger one to fix it. Select precisely those rotations for which the corrected projection kills its upper coordinate or fixes its lower coordinate. This gives a cover. Each selected rotation requires squared projection distance at least $2s_i^2$, using either condition once even if both hold. The sum over distinct drops is justified by the squared gap comparison above. This proves the lower bound without presuming that a closest maximizer is a product of rotations. In chains of length two the cover can be reduced to one endpoint per edge, recovering the previous formula.

## Several rotations at the same spectral drop

The distance formula extends to several simultaneous rotations at a single active rank. In that case lower bounds for individual coordinates must be combined before applying the spectral gap estimate.

**Theorem.** Keep the two pure shifted inputs, the four simple tops and the active rank bounds of the alternating-chain theorem. For each rotation $i$ in list $\ell(i)\in\{3,4\}$ choose coordinates
$$
1\le l_i<r_i\le u_i\le d-1 .
$$
The only rank active in either of the last two lists in $(l_i,u_i]$ must be $r_i$, active only in list $\ell(i)$. Within each list require the coordinate pairs $\{l_i,u_i\}$ to be disjoint. Ranks in one list may repeat. Rotate these pairs with squared sines $s_i^2\le1/2$.

Join $i$ to $j$ from opposite lists when $r_i<r_j$ and $u_i=l_j$. With these edges both formulas of the alternating-chain theorem hold, counting a separate vertex for every rotation. In particular the distance is exactly $L$ when $L\le\delta$.

**Proof.** At opposite active ranks $p<q$ the gains of the smaller prefix occur below $q$, and the losses of the larger occur at or above $p$. Each gain or loss has size equal to one squared sine. Thus an overlap deficit occurs precisely when a gain and a loss share a coordinate. If the ranks agree, neither prefix at this common active rank has changed. This proves the stated objective formula. A vertex cover restores all active overlaps by undoing the indicated rotations. Even at a repeated rank these changes have disjoint matrix supports. The eigenvalue difference across each rotated pair equals its one crossed drop, which proves the upper bound.

For the converse keep the leading lines fixed as before. Every edge forces the corrected smaller projection to kill the shared coordinate or the corrected larger projection to fix it. At each rank select all rotations meeting one of these requirements, choosing just one requirement on a rotation if it meets both. The selected rotations form a cover.

At a fixed rank let $P$ be the rotated projection of rank $r$ and $R$ an admissible correction. Suppose there are $f$ selected lower coordinates to fix and $k$ selected upper coordinates to kill. These conditions involve $f+k$ distinct planes. The fixed coordinates contribute $f-\sum_{\rm fix}s_i^2$ to $\operatorname{tr}(PR)$. On the remaining coordinates, after removing both the fixed and killed axes, the compression of $P$ has $r-f-k$ unit eigenvalues from unaffected lines, $k$ eigenvalues $1-s_i^2$ from the killed axes' planes and $f$ eigenvalues $s_i^2$ from the fixed axes' planes, with the rest zero. The largest $r-f$ values can therefore be taken to include the first two groups. By the projection variational principle,
$$
\operatorname{tr}(PR)\le r-\sum_{\rm selected}s_i^2,\qquad
\|P-R\|_F^2\ge2\sum_{\rm selected}s_i^2 .
$$
This step explains the restriction on the angles and allows equality at its endpoint. Summing over distinct ranks by the squared gap comparison proves the lower bound for fixed leading lines. The alternative cost $\delta$ for changing a line completes the argument.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
