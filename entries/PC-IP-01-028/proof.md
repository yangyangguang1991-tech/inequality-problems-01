# Supporting arguments

Section numbers serve as locators within the volume. The following result and its proof appear in the [article](article.md) and [typeset paper](article.pdf).

The fourth-moment curvature constant is fourteen. Actual Pauli data improve strictly on the scalar signed-measure bound at noninteger powers above one. The fourth-moment gap vanishes through rank eight and in a specified rank-nine region.

PC-IP-01-028 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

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

<a name="s145"></a>

## 145. Cube symmetries and deletion of a pair

<a name="s145-00"></a>

$P_i$ and $Q_i^{\mathsf T}$ are placed on two parallel planes of $V_0=\mathbb F_2^3$, with the same non-zero direction difference at corresponding positions. The eight matrices are written as $L_v$, and their rank is $r_v$. Direct expansion of (21.2) yields

$$
B=\sum_{f,g:V_0\to G\ \mathrm{affine}}\ \prod_{v\in V_0}
              (L_v)_{f(v),g(v)},\qquad
 N_{\rm CB}=\#\{f:V_0\to G\ \mathrm{affine},\ f(v)<r_v\ \forall v\}.
 \tag{21.3}
$$

Indeed, the four factor indicators in the trace are $(x,y),(y,z),(z,w),(w,x)$, $f=(y,x)$, and $g=(z,w)$ in order. The XOR of the four-tuple being zero precisely indicates that it is an affine value on an affine plane. Otherwise, only a global translation is required. The coefficients in (21.1) cancel out with $D^2$. For coordinate projection, only the term $f=g$ remains.

Thus, any reversible affine re-labeling can be performed. When reassembling back to (21.2), the new second surface is transposed, and a complex orthogonal projection is still obtained. By $\operatorname{tr}(J A J C)\ge0$, for any semipositive $A,C$, (21.2) is monotonic for each position under the semipositive order. Choose any two points, replace their matrix with $I$. Using the difference between the two points as the pairing direction, the other six positions are denoted as three pairs $(A_i,B_i)$ in (21.2), with rank $(p_i,q_i)$. Expand the two $J$ s. The removed pair yields $\operatorname{tr}(W_\gamma W_\tau)=D\mathbf 1_{\gamma=\tau}$. Thus

$$
B\le D^{-1}\sum_{\gamma\in\Gamma}\prod_{i=1}^3 t_\gamma(A_i,B_i),\qquad
 t_\gamma(A,B)=\operatorname{tr}(A W_\gamma B W_\gamma).
 \tag{21.4}
$$

$t_\gamma$ is the overlap of the two projections, ranging between 0 and the smaller of the two ranks, and is symmetric between the two matrices. The Pauli average yields $\sum_\gamma W_\gamma B W_\gamma=D\operatorname{tr}(B)I$, which can also be directly derived from the orthogonality of the characters in the next section. By summing any one of the three terms and taking the upper bound for the other two, we obtain

$$
B\le p:=\Big(\prod_{i=1}^3\min(p_i,q_i)\Big)\min_i\max(p_i,q_i). \tag{21.5}
$$

There is also a convenient consequence. For any affine basis, that is, four non-coplanar points, $B$ does not exceed the product of the four ranks of the basis. Take the difference between two points as the direction. The other two points fall into different corresponding pairs. Otherwise, the four points would be coplanar. After replacing the four matrices outside the basis with $I$, one pair becomes empty, and the remaining three pairs form a complete pair along with two single points. Substituting into (21.5) yields the required result.

<a name="s146"></a>

## 146. Triple correlations with Pauli coefficients

<a name="s146-00"></a>

The projection $A$ of the rank $a>0$ is defined

$$
\pi_A(\tau)=\frac{\operatorname{tr}(AW_\tau)^2}{D a}.
$$

The trace is a real number. By the Pauli orthogonal expansion and $A^2=A$, we have $\sum_\tau\pi_A(\tau)=1$. Also, $|\operatorname{tr}(AW_\tau)|\le a$, hence $0\le\pi_A\le a/D$. For $A,B'$ with rank $a,b$, let it be denoted as

$$
c_{A,B'}(\tau)=\frac{\operatorname{tr}(AW_\tau)\operatorname{tr}(B'W_\tau)}{D\sqrt{ab}},
 \qquad |c_{A,B'}(\tau)|=\sqrt{\pi_A(\tau)\pi_{B'}(\tau)} .
$$

If $\gamma=(\xi,\eta),\ \tau=(x,y)$, let $\chi_\gamma(\tau)=(-1)^{\xi\cdot y+\eta\cdot x}$. This is the commutation sign between $W_\gamma$ and $W_\tau$. Expand $B'$ to obtain

$$
t_\gamma(A,B')=\sqrt{ab}\sum_\tau c_{A,B'}(\tau)\chi_\gamma(\tau).
$$

The sum of the products of the three characters $\gamma$ is obtained when the three labels are XORed to zero, yielding $D^2$, and the rest are zero. Taking the upper bound on the absolute value of the sum obtained from (21.4) and applying Cauchy–Schwarz, we obtain

$$
B\le\sqrt{T(A_1,A_2,A_3)\,T(B_1,B_2,B_3)},\qquad
 T(A,C,E)=Dace\!\!\sum_{x\oplus y\oplus z=0}\pi_A(x)\pi_C(y)\pi_E(z).
 \tag{21.6}
$$

Here, $a,c,e$ represents the three ranks respectively. Since $t_\gamma$ is symmetric, each pair can be independently swapped in direction. The probability upper bound for any factor immediately gives $T\le ace\min(a,c,e)$. When the three ranks lie within the same binary interval, a stronger estimate is provided in the next section.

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

<a name="s149"></a>

## 149. Two estimates for separated ranks

<a name="s149-00"></a>

Let $M(t)=2^{\lfloor\log_2 t\rfloor}$, $M(b)=H$, $M(c)=2^iH$, $M(e)=2^{i+j}H$. Prove first.

$$
\begin{aligned}
 F_2^{\rm cnt}(u,v)&=\#\{x<u,\ y<v,\ x\oplus y<v\}\ \ge\ \tfrac34 uv,\qquad 0<u\le v,\\
 F_3(a,b,c)&=\#\{x<a,\ y<b,\ z<c,\ x\oplus y\oplus z<c\}\ \ge\ \tfrac23 abc .
 \end{aligned} \tag{21.10}
$$

In the first formula, $v=M+t$ and $M=M(v)$ are used. If $u\le M$ holds, each translation amount $x<u$ remains in the lower half. The number of overlaps in the tail equals the value of the indicator function $[0,t)$ at the size $M$ on the group. It decreases according to [Section 147](proof.md#s147), so the average of the first $u$ terms is at least the overall average $t^2/M$. Therefore $F_2^{\rm cnt}\ge u(M+t^2/M)\ge 3uv/4$. If $u=M+s$, it directly splits into higher levels to yield $M^2+t^2+2st$. The ratio with $uv$ decreases at $0\le s\le t$, and the lower bound at the endpoint is obtained from $4(M^2+3t^2)-3(M+t)^2=(M-3t)^2$.

In the second formula, $c=M+t$ and $M=M(c)$ are used. If $b\le M$ holds, the number of overlaps for each $x\oplus y$ is at least $M+\max(0,2t-M)\ge 2c/3$. If $a\le M$ and $b=M+v$ are true, then for a fixed $x$, the lower half of $y$ sweeps all lower translations, while the upper half contributes $2t$ each time, resulting in $F_3=a(M^2+t^2+2vt)$. This can be achieved using the first formula.

Finally, let $a=M+u,b=M+v$. Consider only the cases where zero or two most significant bits are 1 in the quartic number, and obtain

$$
F_3\ge M^3+M(uv+2ut+2vt+t^2).
$$

Normalize to 1 using $M$. The value three times the right-hand side of the above equation minus $2abc$ is affine for $u,v$. For the square $[0,t]^2$, there are only three values at its four corners: $1-2t+3t^2$, $1-4t+7t^2$, and $1-6t+12t^2-2t^3$. The last one is at least $1-6t+10t^2$, and all three are positive.

<a name="s149-01"></a>

### If $i\ge4$

, round down $c,e$ to a multiple of $2H$ $2Hu,2Hv$. Each value loses at most the factor $9/8$ compared to the original value. Due to $x,y<2H$, the quotient in (21.8) only needs to satisfy $Z<u,W<v,Z\oplus W<v$, leaving the lower bits of $z,w$ free. Therefore

$$
F_4\ge ab(2H)^2 F_2^{\rm cnt}(u,v),\qquad
 abce/F_4\le(9/8)^2(4/3)=27/16.
$$

<a name="s149-02"></a>

### If $j\ge4$

Only $e$ is rounded down to a multiple of $2M(c)$, $e'$. At this point, all constraints related to $w$ are ensured by $w<e'$. This yields $F_4\ge e' F_3(a,b,c)$, with the ratio at most $(9/8)(3/2)=27/16$. Both scenarios are strictly superior to $9/5$.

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

<a name="s153"></a>

## 153. Comparison with published and proposed bounds

<a name="s153-00"></a>

In the cited materials, the following represent the original data and corresponding conclusions discussed in this paper. Publicly available information, project self-reports, formalizations, and independent peer review are recorded separately.

<a name="s153-01"></a>

### General Boundary

Sierant, version two [R209](references.md#r209) obtains a four-bit upper bound using a binary ladder spectrum. The appendix discusses the eight-order counting. The parts connected to the projection method and Donahue’s fixed version [R234](references.md#r234) are [Sections 144](proof.md#s144)–145 and 148, as well as the basic idea of interval coverage. The progress of E27 and intermediate goals [R230](references.md#r230) are documented through formalized $3B_{20}\le7N_{\rm CB}$ and another integer-based factor calculation $2.2992$. The correction [R233](references.md#r233) explains that the lower bound of the auxiliary ratio cannot be transferred to physical quantities. The author’s AI statement [R235](references.md#r235) mentions Google Antigravity and Gemini.

<a name="s153-02"></a>

### Reordering and priority

Huczynska, Rakhmonov, and Yip’s Section 4 [R231](references.md#r231) already presents more general rearrangement results. Additionally, Nistal’s discussion on Schmidt labeling permutations and Rényi orders [R236](references.md#r236) can be compared. The improvements proposed in this paper include the combination of (21.6) and (21.7), the comparison between the six-rank and fourteen-plane structures, and the proof for any rank. The argument is self-contained. No priority is claimed for the permutation principle or the binary counting technique. The literature comparison does not establish priority for the uniform entropy bound.

<a name="s153-03"></a>

### Rank seven and rank eight

[Xiao](references.md#r224) reports a Lean proof for Schmidt rank seven on arbitrary registers with assistance from OpenAI Codex. [Left to Solve](references.md#r205) specifies a separate verification and acceptance process. We make no claim of acceptance there. Kang’s manuscript and verification code [R237](references.md#r237) cover up to three qubits on each side, and the v0.4 description outlines the division of labor between ChatGPT and Codex. [Donahue](references.md#r232) gives a conditional reduction with 119 constraints. [Study 026, Section 131](https://github.com/yangyangguang1991-tech/inequality-problems-01/blob/v1.0.0/entries/PC-IP-01-026/proof.md#s131) describes a separate check.

<a name="s153-04"></a>

### Local and global comparisons

Local optimality at a fixed integer order does not supply a maximum over both unitary groups. The comparison in this entry bounds the possible global gain by controlling the contribution from each group of affine planes.

<a name="s153-05"></a>

### Complex calculation method

The three JavaScript code blocks in Appendix S are saved as separate files, and executed one by one using Node.js without any third-party packages. S1 and S2 are two finite verifications required for the proof. S3 replaces the strict less-than condition with a bit comparison as $x\le r-1$, adds up all states at the least significant bit, and generates the entire plane using two types of fibers from seven non-zero linear functions. The number of quadruples is determined by how many trailing segments cross the half region. S3 First, enumerate all possible quadruples to verify $0\le a\le b\le c\le d\le16$, then recompute the two trees to determine the leaf count, depth, maximum size, and classification counts. S3 shares the same mathematical reduction and splitting criteria as the previous two steps. The finite tests check integer comparisons. The reduction to these comparisons is analytic.

<a name="s153-06"></a>

### Scope of the conclusions

This error estimate does not imply exact optimality. For order two the separate rank-eight result on arbitrary registers is due to Saturnboots. General rank nine remains open here. An entropy difference of less than one bit does not imply that the computational basis is exactly optimal in these cases.
