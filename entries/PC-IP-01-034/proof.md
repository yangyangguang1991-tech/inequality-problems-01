# Supporting arguments

Section numbers serve as locators within the volume. The following result and its proof appear in the [article](article.md) and [typeset paper](article.pdf).

At order two we classify all maximizing states through rank eight and in a rank-nine neighborhood up to local Clifford operations. For fixed majority overlap with a stabilizer vector we determine the Shannon minimum.

PC-IP-01-034 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

<a name="s263"></a>

## 263. Optimizers and sharp stability at all integral orders

<a name="s263-01"></a>

### Abstract

For every integer $\alpha\ge2$ and every dyadic staircase Schmidt spectrum, the local-unitary minimizers of the stabilizer entropy of that order form exactly the local Clifford orbit of the ordered computational-basis state. For fixed spectrum the distance to this orbit is at most a constant times the square root of the purity deficit. At fixed rank $R\ge8$ with no positive lower bound on the gaps or the smallest amplitude, the optimal uniform exponent is $1/(2\alpha+3)$. The constant is independent of both register sizes. The proof combines two mixed truncations with a quantitative test for stabilizer subspaces. The lower-bound example reverses the sign of just one coefficient.

Two further results concern blocks. Suppose each side splits into joint eigenspaces of commuting Pauli strings and each block's positive spectrum satisfies the staircase condition. Then the ordered bound holds at every integer order. The full spectrum may have no repeated values. At order two, one block of arbitrary size may accompany many blocks with at most two columns. All excess is then attributable to the large block. See [Sections 271](proof.md#s271)–273.

<a name="s263-02"></a>

### Set

The two registers have dimensions $d_A,d_B$. Let $D=d_A d_B$, $m=2\alpha$, and $\mathcal P_d$ be the Hermitian Pauli representation sets of $d$ dimensions constructed via the tensor product of $I,X,Y,Z$ tensors. Let $W=P\otimes Q$ denote the sum over all $P\in\mathcal P_{d_A},Q\in\mathcal P_{d_B}$. Define

$$
F_\alpha(\psi)=D^{-1}\sum_W|\langle\psi,W\psi\rangle|^{m},
 \qquad M_\alpha(\psi)=\frac{-\log_2 F_\alpha(\psi)}{\alpha-1}.
$$

Let the positive Schmidt amplitudes be $\mu_0\ge\cdots\ge\mu_{R-1}>0$, $\sum_i\mu_i^2=1$, $\mu_R=0$. Let

$$
\phi_\mu=\sum_{i<R}\mu_i|i,i\rangle,\quad
 \mathcal S=\{1\le s\le R:\mu_{s-1}>\mu_s\},\quad
 a_s=\sqrt{s}\,(\mu_{s-1}-\mu_s),\quad h=|\mathcal S|.
$$

The binary labels on the short register are padded with zeros in the high bits. The spectrum is called a dyadic ladder spectrum, provided that each term in $\mathcal S$ is a power of two. This includes the last descending $R$. For example, $(9,7,5,5,2,2,2,2)$ satisfies the condition after normalization. Let $\mathcal O_\mu$ be the orbit of $\phi_\mu$ after local Clifford unitary transformations on both sides and overall phase transformations, and the distance is calculated using the Euclidean norm of the unit vector. Clifford unitary is a unitary matrix that conjugates the Pauli group onto itself.

<a name="s263-03"></a>

### Theorem 30.1

Under the above step conditions, for any pure state with a given Schmidt amplitude and any integer $\alpha\ge2$, let

$$
g=F_\alpha(\phi_\mu)-F_\alpha(\psi),\quad
 p=m+3,\quad L=R^{\max(1,(m-3)/2)} h^{m-3},\quad K=32768 R L .
$$

Then $g\ge0$, and equality holds if and only if $\psi\in\mathcal O_\mu$, and

$$
\operatorname{dist}_2(\psi,\mathcal O_\mu)
 \le 2\sum_{s\in\mathcal S} a_s\min\left\{1,\sqrt{K g/a_s^p}\right\}
 \le 2h (K g)^{1/p}. \tag{AB1}
$$

Therefore, the minimum entropy is $M_\alpha(\phi_\mu)$. It can also be applied to a fixed spectrum.

$$
\operatorname{dist}_2(\psi,\mathcal O_\mu)
 \le 2\sqrt{K}\Big(\sum_{s\in\mathcal S}a_s^{1-p/2}\Big)\sqrt g . \tag{AB2}
$$

As long as there is at least one non-trivial local register, the exponent $1/2$ of the fixed spectrum cannot be improved. For fixed quadratic rank $R\ge8$ and $\alpha$, if the constant does not depend on the spectrum, then the exponent $1/p$ at the last term of (AB1) cannot be improved. This paper does not claim that $R=2,4$ represents the optimal unified exponent, nor does it claim that the numerical constant is optimal.

<a name="s263-04"></a>

### Existing works and the problem in this paper

Section 4 of the second edition of Sierant [R257](references.md#r257) has proven the second-order minimum of such spectra. [Section 163](proof.md#s163) presents the minimum for all integer orders. This paper aims to determine all equal states and find the optimal unified power when the spectrum degenerates. [Section 216](proof.md#s216), which deals with rank eight, allows other spectra, with the constant depending on the minimum positive amplitude. The proof here does not require rank seven input or finite linear programming.

<a name="s264"></a>

## 264. Expanding bipartite truncations

<a name="s264-00"></a>

Let the coefficient matrix $T$ represent the vector $|T\rangle=\sum_{ij}T_{ij}|i,j\rangle$, and take $T=U\operatorname{diag}(\mu)V^\dagger$. Let $U_s,V_s$ be the first $s$ columns, and set

$$
T_s=U_s V_s^\dagger,\qquad \Phi_s=|T_s\rangle/\sqrt s,\qquad
 P_s=U_sU_s^\dagger,\qquad \psi=\sum_{s\in\mathcal S}a_s\Phi_s .
$$

Each $\Phi_s$ is a unit vector, hence $1\le\sum a_s$, and also $\sqrt s\,\mu_{s-1}\le1$, thus $a_s\le1$. For the two columns of the index table $\mathbf r,\mathbf s$, each of length $m$, define

$$
b_{ij}(W)=\langle T_i|W|T_j\rangle,\qquad
 B(\mathbf r,\mathbf s)=D^{-1}\sum_W\prod_{\nu=1}^m b_{r_\nu s_\nu}(W).
$$

Let $N(\mathbf r,\mathbf s)$ be the $B$ obtained after replacing all $T_j$ by the initial $j$ terms equal to 1 in the diagonal matrix calculation. We prove that when all indices are powers of two,

$$
|B(\mathbf r,\mathbf s)|\le N(\mathbf r,\mathbf s). \tag{AB3}
$$

Generally, $B$ can be a plural.

<a name="s264-01"></a>

### Code and information set

For the binary labels of one qubit put

$$
C=\{(x_1,\ldots,x_m,y_1,\ldots,y_m):
       y_i=x_i+v,\quad \sum_i x_i=(\alpha\bmod2)v\}. \tag{AB4}
$$

The operations are performed in $\mathbb F_2$, and $v$ can also vary. $C_n$ denotes the label string for each binary bit that satisfies this equation, while $|C_n\rangle$ is the sum of all corresponding computational basis vectors, without normalization. According to Pauli's translation and character formulas, the matrix elements of $2^{-n}\sum_P P^{\otimes m}$ are precisely the counts in $C_n$. In fact $P=i^{\sum_j u_j w_j}X^u Z^w$, the translation yields $v=u$. The phase raised to the power of $m$ gives $(-1)^{\alpha u\cdot w}$. The sum over $w$ is then obtained. Thus

$$
B=\langle C_{n_A}|\bigotimes_{i=1}^{2m} L_i|C_{n_B}\rangle,\qquad
 (L_i)=(\bar T_{r_1},\ldots,\bar T_{r_m}, T_{s_1},\ldots,T_{s_m}).
$$

$N$ is the number of code words for each label that are less than the corresponding threshold. The above formula does not require the same eigenbasis for both sides of truncation.

The dimension of the code $C$ is $m$. The inner product of two words $(x,x+v),(z,z+w)$ is $w\sum x_i+v\sum z_i+mvw=0$, hence they are self-adjoint. The $m$ coordinates that uniquely determine the words are called the information set. Its complement is also an information set. Otherwise, there would be non-zero words supported only on the original information set, and due to orthogonality, it must be orthogonal to any value in that set. Therefore, the unnormalized reduction matrix of $|C_n\rangle$ on any information set is the identity matrix.

Each $L_i$ is partially isometric. Hence, by Cauchy–Schwarz, $|B|$ is at most the geometric mean of the two expectations after replacing $L_i$ with the respective support projections on the left and right sides. Raising the projection beyond any information set to an identity matrix immediately yields $|B|\le\prod_{i\in I}\operatorname{rank}L_i$. Linearly independent coordinates are selected greedily in a rank-increasing order to form $I$. Each omitted coordinate is the XOR of the previously selected coordinates. The labels less than the dyadic form a subspace, and each valid value of the coordinate in the selection makes the remaining thresholds automatically satisfied. This gives (AB3).

<a name="s264-02"></a>

### Individual deficit

Since $m$ is even, the real expectation of Pauli can be directly raised to the power of $m$ and expanded. After taking the real part, it becomes

$$
g=\sum_{\mathbf r,\mathbf s\in\mathcal S^m}
 (N-\Re B)\prod_{\nu=1}^m
 \frac{a_{r_\nu}a_{s_\nu}}{\sqrt{r_\nu s_\nu}} . \tag{AB5}
$$

Each addend is non-negative, so any of them is controlled by $g$. Retaining the mixed terms with possibly different truncation on both sides is crucial for obtaining a unified exponent later.

<a name="s265"></a>

## 265. Two mixed fourth moments

<a name="s265-00"></a>

Choose $t\in\mathcal S$ to maximize $a_t$, thus $a_t\ge 1/h$. For the rank $s$, define $P_s$ as a projection.

$$
E(P_s)=\frac1{d_A s^3}\sum_P(\operatorname{tr}P_s P)^4.
$$

If $W_s$ is a rank $s$ projection on either side, then $E(W_s)\le1$ can be derived from the $|\operatorname{tr}W_s P|\le s$ and Pauli orthogonality. Here, only $E$ on the first side is considered. Let

$$
w_s=\sqrt{2L g/a_s^p}.
$$

We prove

$$
1-F_2(\Phi_s)\le w_s^2\quad (s\ge t),\qquad
 1-E(P_s)\le w_s^2\quad (s<t). \tag{AB6}
$$

<a name="s265-01"></a>

### Large truncation

When $s\ge t$, three $b_{ss}$ are selected from the product of $B$, and the remaining $m-3$ are selected as $b_{st}$. At this point, $N=s^3 t^{m-3}$. In (AB4), there are $v$ ways to translate $s$ choices, and then $m-3$ selects one element less than $t$ from $y_i$. The first three pairs can freely select two more $x_i$, and the last one is determined by the equation. Due to the duality of the trace norm and the operator norm, $|b_{st}|\le\|T_t\|_1\|T_s\|_{\rm op}=t$. Here, $1$ norm refers to the kernel norm. Thus

$$
\frac{|B|}{N}\le D^{-1}\sum_W |b_{ss}(W)/s|^3
 \le \sqrt{F_2(\Phi_s)}.
$$

Finally, use $D^{-1}\sum |b_{ss}/s|^2=1$. This contribution in (AB5) is at least

$$
a_s^{m+3}a_t^{m-3}(t/s)^{(m-3)/2}
     (1-\sqrt{F_2(\Phi_s)}).
$$

Using $1-z\le2(1-\sqrt z)$, we obtain the first rule of (AB6). By making the $m-3$ positions have different left and right truncations, the number of $a_s$ occurrences is reduced to $m+3$.

<a name="s265-02"></a>

### Small truncation

When $s<t$, take two $b_{ss}$ and $m-2$ $b_{tt}$. Translation can only be performed among the first $s$ labels. Each of the first two pairs has $s$ options, and $m-3$ options are freely chosen for the remaining $m-2$ pairs, thus there are still $N=s^3t^{m-3}$ options. Let

$$
u_j(P)=\|U_j^\dagger P U_j\|_{\rm HS}^2,\qquad
 v_j(Q)=\|V_j^\dagger Q^{\mathsf T} V_j\|_{\rm HS}^2 .
$$

There is $|b_{ss}|^2\le u_s(P)v_s(Q)$, and $d_B^{-1}\sum_Q |b_{tt}|^2=u_t(P)\le t$. The same holds for swapping both sides. Additionally,

$$
d_A^{-1}\sum_P u_s(P)^2=s^3 E(P_s).
$$

According to $u_s(P)=\operatorname{tr}(P_s P P_s P)$, it is the normalized exchange character transformation of $(\operatorname{tr}P_s P)^2$. This transformation is an orthogonal matrix. See [Section 253](proof.md#s253) (AA5). Using $|b_{tt}|^2$ as a weight, apply Cauchy–Schwarz to $u_s v_s$, and estimate the remaining $m-4$ terms as $t$. Thus, we obtain

$$
|B|\le t^{m-4}\sqrt{t s^3 E(P_s)\cdot t s^3 E(V_s V_s^\dagger)}
 \le N\sqrt{E(P_s)}.
$$

Therefore $g\ge a_s^4 a_t^{m-2}(s/t)(1-\sqrt{E(P_s)})$. By $a_t\ge1/h$, this is presented first.

$1-E(P_s)\le 2R h^{m-2}g/a_s^4$. Using $a_s\le a_t$ again, also

$$
a_s^4 a_t^{m-2}\ge a_s^{m+3} a_t^{-1}\ge a_s^{m+3}.
$$

This gives the second theorem of (AB6).

<a name="s266"></a>

## 266. From high fourth moments to equal-rank codes

<a name="s266-01"></a>

### Lemma 30.2

Let $P_0$ be an orthogonal projection in a qubit space of dimension $d$, of rank $s$, where $s$ is a power of two. If $E(P_0)\ge1-\epsilon$ and $0\le\epsilon\le1/256$, there exists a stabilizer code projection $\widehat P$ of the same rank such that

$$
\frac{\|P_0-\widehat P\|_{\rm HS}}{\sqrt s}\le\sqrt{32\epsilon}. \tag{AB7}
$$

At rank one, after appropriately selecting the overall phase, the distance between the two unit vectors is at most at the right end.

<a name="s266-02"></a>

### Proof

Write $f(P)=\operatorname{tr}(P_0P)/s$, $q=d/s$. There

$\sum f^2=q$, $\sum f^2(1-f^2)\le q\epsilon$. On the binary label group of phase-modulated phases

$A=\{P:f(P)^2>15/16\}$, then $\sum_{P\in A} f(P)^2\ge(1-16\epsilon)q$. The unit labels belong to $A$. The square sum of two anti-commuting Pauli matrices in any state is at most 1, which can be verified by the square of any real linear combination of them. Therefore, the strings in $A$ are mutually anti-commuting. By adjusting the signs according to the expected signs, and using the upper bound on the mismatch probability when measuring simultaneously, the expected product of two signed strings is at least $2\sqrt{15/16}-1>7/8$. Thus

$$
|A+A|\le (64/49)q<\tfrac32|A|.
$$

For $u=a+b\in A+A$, the set $A+a,A+b$ is contained in $A+A$, hence $|A\cap(A+u)|>|A|/2$. For any $u,v\in A+A$, $x\in A$ can be chosen such that $x+u,x+v$ lies within $A$, thus $u+v\in A+A$. This shows that $H=A+A$ is a subgroup. Its size is a power of two, between $q/2$ and $2q$, and can only be $q$.

$H$ remains the commuting Pauli label space. By selecting independent generators and fixing the sign using their product, $q$ orthonormal joint eigenspaces are obtained. The trace of its projection is $d/q=s$, since the trace of a non-unitary Pauli matrix is zero. Let the probability of the state $P_0/s$ be $\pi_j$. Orthogonality of characters is established.

$$
\sum_j\pi_j^2=q^{-1}\sum_{P\in H} f(P)^2\ge1-16\epsilon .
$$

Take the projection of the space of maximum probability as $\widehat P$, then $\operatorname{tr}(P_0\widehat P)/s\ge1-16\epsilon$, yielding (AB7). When the rank is one, use $2-2|\langle x,y\rangle|\le2-2|\langle x,y\rangle|^2$. $\square$

<a name="s267"></a>

## 267. Discrete distances and nesting of stabilizer codes

<a name="s267-00"></a>

Here are the facts used for alignment, to avoid treating each truncation as a separate set of basis directly after rounding.

<a name="s267-01"></a>

### Overlap of projections

The stabilizer code projection $P,Q$ with rank $s\le b$ satisfies

$$
\operatorname{tr}(PQ)/s\in\{0,1,1/2,1/4,\ldots\}.
$$

Write each projection as an average over its signed stabilizer group. Only the intersection contributes to the trace. If signs disagree there, the sum of the nontrivial character vanishes. If signs agree, the result is the intersection size divided by the size of the stabilizer group of $Q$. Overlap greater than $1/2$ thus forces containment of $\operatorname{im}P\subseteq\operatorname{im}Q$. The stabilizer group of $Q$ is then contained, including signs, in that of $P$.

<a name="s267-02"></a>

### Bipartite stabilizer vectors

Taking the partial trace of the rank-1 stabilizer projection, only sequences that are identically zero on the trace-removed side are retained. Hence, its reducible matrix is a certain stabilizer code projection divided by its rank, with equal positive Schmidt amplitudes, and the number of such vectors is a power of two. Any two unit vectors with a flat Schmidt spectrum on their respective supports, if the ranks are two distinct powers of two, the inner product modulo is at most $1/\sqrt2$. This is derived from the maximum probability that the support projection on the other state is on the side with the smaller rank, which is proportional to the ratio of ranks.

<a name="s267-03"></a>

### Standard form

The dual stabilizer vector of the rank $b=2^j$ can be transformed into a $b^{-1/2}\sum_{i<b}|i,i\rangle$ with high-order complements at both sides by using the local Clifford. First, use the local Clifford to convert the support codes at both sides into the first $b$ coordinates. For independent commuting Pauli generators, successively send a nonidentity string to $Z$ on a fresh qubit using single-qubit Cliffords, swaps and controlled-NOT gates. Use the result to clear $Z$ on that qubit from the remaining strings and adjust the sign by $X$ as necessary. The remaining $j$ pairs of qubits have no local stabilizers. The stabilizer label space has dimension $2j$ and projects isomorphically onto each side. Thus it is the graph of a linear map preserving the commutation form. A Clifford implements this map. For a pair of anticommuting generators send the first to $Z$ on the initial qubit. The second has $X$ or $Y$ there. Turn this into $X$ with a phase gate and clear the remaining factors by a Pauli controlled by the initial qubit. The remaining pairs and this pair are exchanged, with the identity at the first position, allowing for recursion. Finally, local Pauli adjustments are applied to the symbols, resulting in the $X\otimes X,Z\otimes Z$ stabilizer states for each pair.

<a name="s267-04"></a>

### At the same time, a chain is arranged properly

If there is another nested stabilizer code chain on the left side that includes the first $b$ coordinates, removing the high-order common zero factor still results in a stabilizer code chain. Based on the proven group inclusion relation, the generators can be sequentially extended and exchanged in reverse order of the chain, so that each code corresponds to a segment of the initial generator. Using the same Clifford, these signed generation elements are transformed in order from high to low as $Z$. The complex conjugate is applied to the other side, maintaining the standard maximal entanglement vector. Thus, each left projection becomes the corresponding initial coordinate projection. When the zero position is removed, only the fixed high $Z$ needs to be eliminated from the remaining generation elements. After restoring the original space, this local Clifford can still be used for all coordinates above the maximum rank in the chain.

<a name="s268"></a>

## 268. One pair of local Clifford maps for all truncations

<a name="s268-01"></a>

### Theorem · Proof of Theorem 30.1

Retain the truncation of $w_s\le1/(128\sqrt R)$, and denote its index set as $\mathcal J$. The criterion depends only on the size of $a_s$. Thus, when $\mathcal J$ is non-empty, it includes $t$ selected in [Section 265](proof.md#s265), and $w_t\le w_s$. If no truncation is retained, any alignment works. The triangle inequality gives the first estimate of (AB1).

For each retained $s\ge t$, (AB6) and the rank-one case of Lemma 30.2 yield a bipartite stabilizer unit vector within distance $\sqrt{32}w_s$ of $\Phi_s$. Apply the lemma to a rank-one projection in the bipartite space, for which $E$ is $F_2$. By the gap between different ranks in [Section 267](proof.md#s267) this vector must have Schmidt rank $s$. Therefore, it can be written as $|\widehat T_s\rangle/\sqrt s$, where $\widehat T_s$ is a partial isometry of rank $s$, and the overall phase has been chosen. Let $\widehat P_s=\widehat T_s\widehat T_s^\dagger$. For the retained $s<t$, only the first-side projection $\widehat P_s$ given by Lemma 30.2 is taken. In summary,

$$
\|T_s-\widehat T_s\|_{\rm HS}/\sqrt s\le 6w_s\quad(s\ge t),\qquad
 \|P_s-\widehat P_s\|_{\rm HS}/\sqrt s\le12w_s\quad(s\in\mathcal J). \tag{AB8}
$$

The second formula is obtained by subtracting each factor of the two products at $s\ge t$.

If $s<b$ is retained, then $(I-P_b)P_s=0$, hence

$$
\|(I-\widehat P_b)\widehat P_s\|_{\rm HS}/\sqrt s
 \le12 w_s+12\sqrt{b/s}\,w_b\le24/128.
$$

Due to the discrete overlap in [Section 267](proof.md#s267), $\widehat P_s\le\widehat P_b$. This results in strict nesting.

Set $b=\max\mathcal J$. For the retained truncation of $t\le s\le b$ the simultaneous normal form of [Section 267](proof.md#s267) shows that $\widehat P_s\widehat T_b/\sqrt s$ represents a unit stabilizer vector. Its distance to $\widehat T_s/\sqrt s$ is at most

$$
12w_s+6\sqrt{b/s}\,w_b+6w_s\le24/128 ,
$$

Here we inserted $P_s T_b=T_s$. The absolute inner product between distinct stabilizer rays is at most $1/\sqrt2$, so the rays must coincide. First use a common phase to change $\widehat T_b$ to $\widetilde T_b$ so that $\widehat P_t\widetilde T_b=\widehat T_t$. For each retained $s\ge t$ write

$\widehat P_s\widetilde T_b=\omega_s\widehat T_s$. Due to nesting and $P_t T_s=T_t$,

$$
\begin{aligned}
 |\omega_s-1|
 &=\|\widehat P_t\widehat T_s-\widehat T_t\|_{\rm HS}/\sqrt t\\
 &\le 12w_t+6\sqrt{s/t}\,w_s+6w_t\le24\sqrt R\,w_s .
 \end{aligned}
$$

It is important to fix the phase using $t$. The largest retention rank $b$ may correspond to a very small weight, and its approximation error cannot be directly assigned to all truncation.

For the retention truncation of $s<t$, there is $\widehat P_s\widetilde T_b=\widehat P_s\widehat T_t$. Thus, the difference between it and $T_s$ divided by $\sqrt s$ is at most $12w_s+6\sqrt{t/s}\,w_t$. Combining the two cases gives

$$
\|\widehat P_s\widetilde T_b-T_s\|_{\rm HS}/\sqrt s\le30\sqrt R\,w_s.
$$

[Section 267](proof.md#s267)’s simultaneous standard form yields the same pair of local Clifford operators, and all retained standard truncations are sent to $|\widehat P_s\widetilde T_b\rangle/\sqrt s$. The non-retained standard truncations also use the same pair of transformations, with the distance between unit vectors directly estimated as 2. Summed up according to $a_s$, this yields the first equation of (AB1), since $\sqrt{K g/a_s^p}=128\sqrt R\,w_s$.

When $a_s\le(Kg)^{1/p}$, use the first term 1. For the rest, use square root terms. Each term, together with $a_s$ up to $(Kg)^{1/p}$, yields the second equation (AB2). Then the square root terms are taken square root at every point. For $g=0$, the closedness of the orbit gives the equality classification, while the opposite comes from the local Clifford permutation of the Pauli string.

For a fixed spectrum, select a Pauli string on a non-trivial local register such that $\phi_\mu$ is not an eigenvector of the string. This is always possible due to the existence of a anti-commuting pair. A parameter motion of a local unitary transformation is generated by this string. The orbits modulo the global phase are a finite set, and the motion has a non-zero projection velocity at the starting point. Thus, the distance is of the same order as the absolute value of the parameter. The smooth function $F_\alpha$ reaches its maximum at the starting point, and the deficit is $O(\theta^2)$. Therefore, the exponent of (AB2) cannot increase. The remaining unified exponent is proven in the following sections. $\square$

<a name="s269"></a>

## 269. The leading term after one sign change

<a name="s269-00"></a>

Take $R=2^n\ge8$, with $n$ positions on both sides. At position $c=7$, $z>0$ approaches zero, let

$$
\phi_z=\frac{|0,0\rangle+z\sum_{x\ne0}|x,x\rangle}{\sqrt{1+(R-1)z^2}},
 \qquad
 \psi_z=\frac{|0,0\rangle+z\sum_{x\ne0}(-1)^{\mathbf1_{x=c}}|x,x\rangle}{\sqrt{1+(R-1)z^2}}.
$$

The two step spectra have only two distinct positive amplitudes. Write

$$
G(z)=(1+(R-1)z^2)^m\big[F_\alpha(\phi_z)-F_\alpha(\psi_z)\big].
$$

This is a non-negative polynomial with coefficients, and

$$
G(z)=2^m m(m-1)(m-2)\,\frac{7(R/2-1)(R/2-2)}6\,z^{m+3}
       +O(z^{m+4}). \tag{AB9}
$$

<a name="s269-01"></a>

### Proof

According to (AB4), the diagonal coefficient matrix leaves only the same codeword. Each valid label group contributes twice a non-signless monomial when the negative sign appears an odd number of times, otherwise zero. The translation $v=0$ is always even. Fixing $v\ne0$, we consider $m$ conjugacy classes $[x_i]=[y_i]$ in the quotient space $H=\mathbb F_2^n/\langle v\rangle$. Their sum is zero, and $m$ is even. Let the distinct conjugacy classes appearing an odd number of times form $U$. Then $|U|$ is even, XOR equals zero, and a non-zero contribution is required for $[c]\in U$. Therefore, $|U|\ge4$. The zero conjugacy class contributes once per time $z$, and the remaining ones contribute twice per time. At least three non-zero conjugacy classes must appear, with a minimum frequency of $m+3$.

At the minimum number of occurrences, $m-3$ copies of the zero cosets must appear, and each of the three non-zero cosets appears once. Four cosets form a two-dimensional linear subspace containing $[c]$. Let $q=R/2$ be... When $v=c$ occurs, there are $(q-1)(q-2)/6$ choices, as can be determined by the ordered basis count. When $v\ne0,c$ occurs, there are $(q-2)/2$ choices. The total is $7(q-1)(q-2)/6$. The number of ordered arrangements of three distinct non-zero cosets is $m(m-1)(m-2)$. After specifying the cosets at each position, each $x_i$ has two types of enhancement, and the last bit constraint of (AB4) exactly retains $2^{m-1}$ types. Multiplying by the sign change of 2 yields (AB9). $\square$

<a name="s270"></a>

## 270. A phase that local Clifford operators cannot remove

<a name="s270-00"></a>

Let $e=|0,0\rangle$ and $u,u'$ be the two unnormalized vector coefficients of $z$ in [Section 269](proof.md#s269), respectively. After removing the overall phase, the local Clifford group is finite. For group elements that do not preserve the ray where $e$ lies, there exists a positive lower bound for the distance from $z=0$ to the target ray. The remaining group elements $C$ can first have their phases set so that $Ce=e$ occurs. If $Cu=u'$, the map $C$ takes the standard maximally entangled vector to the maximally entangled vector with the sign reversed only at $c$. The first is a stabilizer state. Use $m=4,z=1$ from [Section 269](proof.md#s269). The polynomial has nonnegative coefficients and strictly positive leading coefficient, so the sign-reversed state satisfies $F_2<1$ and cannot be a stabilizer state.

Therefore, all the above finite $C$ have $\|Cu-u'\|>0$. Even if the overall phase is further optimized, the square of the minimum distance between the two unit vectors remains

$$
2-2\frac{|1+z^2\langle u',Cu\rangle|}{1+(R-1)z^2}
 =z^2\|Cu-u'\|^2+O(z^4).
$$

The minimum value shows that the distance is of the same order as $z$, while (AB9) gives that puritydeficit is of the same order as $z^{m+3}$. Thus, the unified exponent in (AB1) is sharp. The term "unified" refers to all the ladder spectra and all local environments of the given rank. The sharpness can be illustrated only in the minimal environment. When $R=8,\alpha=2$ occurs, the first term is $2688z^7$, i.e., the unified exponent is $1/7$. This is compatible with the $1/4$ estimate of the inverse power with minimum amplitude in [Section 216](proof.md#s216).

<a name="s271"></a>

## 271. A block comparison for commuting Paulis

<a name="s271-01"></a>

### Theorem 30.3

Let $\alpha\ge2$ be an integer. On each side choose independent pairwise commuting Pauli strings that commute with the reduced matrix on that side. Decompose into joint eigenspaces. If the positive amplitudes within each nonzero block, that is, the square roots of the positive eigenvalues of the reduced matrix in the block, satisfy the staircase condition of [Section 263](proof.md#s263), then

$$
F_\alpha(\psi)\le F_\alpha(\phi_\mu). \tag{AB10}
$$

The number of blocks on both sides, the rank and amplitude assignment of each block are completely different. In particular, the rank of each block is at most two, and the internal amplitude is arbitrary. For any given spectrum, the minimum entropy when such a decomposition is allowed on both sides is the sorted value, since the full computational basis decomposition belongs to the allowed set. It is not claimed that equal assignments can still be chosen after the spectrum assignments of the individual blocks are determined.

<a name="s271-02"></a>

### Pairwise reduction

Analyze the positive matrix $N=U\operatorname{diag}(\mu)U^\dagger$ on one side. The original value does not exceed the geometric mean of the corresponding paired values on both sides. On the second side, use $V$, which is the complex conjugate of the physical reduced state. For odd-order cases, substitute $T=U\operatorname{diag}(\mu)V^\dagger$.

$\operatorname{tr}(K_A T^{\otimes m}K_B(T^\dagger)^{\otimes m})$, where $K_A=d_A^{-1}\sum_P P^{\otimes m}$, $K_B$, and so on. The transpose of the second side does not change the sum. Divide the square root of $\operatorname{diag}(\mu)^{\otimes m}$ equally between the left and right sides of the compression operators, and then apply the Hilbert–Schmidt inequality. The self-adjointness of the two operators is sufficient. The complex conjugate preserves the block condition.

Use the selected Pauli strings with Clifford to reach several high positions $Z$. Let $G$ be the binary label space composed of these high positions, and $N=\bigoplus_{a\in G}N_a$ be the blocks on low registers of the same dimension. Denote $N^\circ$ as the matrix obtained by diagonalizing the blocks in the low positions in a non-increasing order, while preserving the labels of the blocks.

<a name="s271-03"></a>

### Fix the high position

In the code representation in [Section 264](proof.md#s264), block diagonality forces the row and column heights to be equal at each position. Therefore, when summing over the high-bit codeword $f$, only the low-bit matrix $N_{f(i)}$ or its conjugate remains at each position. The low-bit evaluation is the tensor product matrix element between two identical code vectors. Each block is expanded into non-negative combinations of the initial eigenprojections based on the difference in adjacent amplitudes. Terms involving zero blocks disappear. The projection rank of each residual at the low bit is a power of two. [Section 264](proof.md#s264) does not require these projections to be nested within each other. Therefore, each remainder is bounded by the corresponding initial coordinate projection. Adding them together yields $F_\alpha(N)\le F_\alpha(N^\circ)$.

<a name="s271-04"></a>

### Merge and sort each block

For the computation of diagonal matrices, the goal is the sum of the non-negative function products at each position on (AB4). Along any non-zero binary direction, move the larger value in each pair to the smaller label. The smaller value represents a linear subspace, which can be described by setting the highest non-zero bit in that direction to zero. The values at each position of the fixed codeword in the quotient space form a valid codeword, and all enhancements are specified by a word in $C$. If the value of a pair is $a_i,b_i$, the total contribution of these enhancements is

$$
\frac{|C|}{2^{2m}}\sum_{\gamma\in C^\perp}
 \prod_{i:\gamma_i=0}(a_i+b_i)
 \prod_{i:\gamma_i=1}(a_i-b_i).
$$

This is the character expansion. Pairing and sorting turns each difference into its absolute value, thus the sum remains unchanged. When there is still reverse order, the XOR of these two labels serves as the direction. The sum of the labels multiplied by the function value strictly decreases, leading to full sorting in a finite number of steps. This is the formulation used by Jaime Nistal for two-point reordering [R258](references.md#r258) on codes in integer orders. Applying it on both sides yields (AB10). $\square$

<a name="s272"></a>

## 272. Appending a block of rank at most two

<a name="s272-00"></a>

Only the second order is discussed below. For the unnormalized positive matrix $A$, let

$$
E_*(A)=F_2(A)-F_2(A^\circ),
$$

Here, $A^\circ$ places all the eigenvalues in decreasing order on the diagonal. In this section, $A$ itself satisfies the E27 upper bound.

<a name="s272-01"></a>

### Lemma 30.4

Let $A,B$ be positive semidefinite matrices on the same qubit register, with $\operatorname{rank}B\le2$. Then

$$
F_2(A\oplus B)-F_2(A)-F_2(B)
 \le F_2(A^\circ\oplus B^\circ)-F_2(A^\circ)-F_2(B^\circ). \tag{AB11}
$$

In particular $E_*(A\oplus B)\le E_*(A)$.

<a name="s272-02"></a>

### Proof

Using the notation from [Sections 252](proof.md#s252)–255. Let the positive eigenvalues of $A$ be $u_i$, and $B$ be $v_0,v_1$, with insufficient zeros. For the non-increasing sequence of $A$, zeros can also be added at the end. From (AA4) and $a\le b$, the maximum on the left side is $14T+168b$, where $T=\operatorname{tr}(A^4)\operatorname{tr}(B^4)$. If the rank of $B$ is less than two, $b=0$. The remaining cases are defined by (AA9).

$$
c_{ij}=\int|p_Q(ij)|^2 |q_Q(01)|^2\quad(i<j),\qquad
 b=v_0^2v_1^2\sum_{i<j}c_{ij}u_i^2u_j^2 .
$$

We symmetrically extend $c$ and set the diagonal to zero. Each row is at most 1, and the sum of the upper triangular part within the first $j$ indicators is at most $\lfloor j/2\rfloor$. This is due to $\int |q_Q(01)|^2=1$, and $p_Q$ arises from the antisymmetric contraction. The rank of any antisymmetric principal block of any order is even. Hence, for $i\le j$,

$$
\sum_{x<i,\ y<j}c_{xy}\le
 \begin{cases}i,&i<j,\\2\lfloor i/2\rfloor,&i=j.\end{cases}
$$

Let $c_{xy}^0=\mathbf1_{y=x\oplus1}$, which is equal to each prefix rectangle. Expand $u_i^2$ according to the non-negative adjacent differences, and immediately we obtain

$$
b\le v_0^2v_1^2\sum_{i\ {\rm  even }}u_i^2 u_{i+1}^2 .
$$

In the sorted two diagonal blocks, the cross-block plane can only be used in the second block $0,1$. Therefore, the first block must also use a pair with a difference of 1. The above $b$ bound holds. The part involving mixed exterior powers is compressed into coordinate projection, as there are common points between different mixed planes using the same pair $0,1$, and they cannot be parallel. Hence $a=b$. Computing the two diagonal blocks yields (AA4) equality, proving (AB11). In the trivial case of dimension one, the formula for two amplitudes can also be directly used, or a same zero level is added to each of the two blocks.

Finally, $F_2(B)\le F_2(B^\circ)$ refers to the rank-1 and rank-2 cases, as well as homogeneity in [Section 264](proof.md#s264). The merged ordering uses the character expansion in [Section 271](proof.md#s271). Thus, $E_*(A\oplus B)\le E_*(A)$. $\square$

<a name="s273"></a>

## 273. Reduction of the excess to one large block

<a name="s273-01"></a>

### Theorem 30.5

In the second order, if $N$ is partitioned into combined eigenspaces according to [Section 271](proof.md#s271), and except for the designated block $A$, the rank of each block is at most two, then

$$
E_*(N)\le E_*(A). \tag{AB12}
$$

When no specific block is specified, a zero block can be used, or Theorem 30.3 can be directly applied. Thus, as long as the respective specified blocks on both sides have an ordered upper bound, the state satisfies (AB10). For example, each side may contain a six-column block with any positive spectrum, any complex frame, and any number of rank-1 or rank-2 blocks. The specified blocks can also be handled using the support of relevant parts, the spectral rank, or the Pauli decomposition theorem. For general seven-column blocks, the results of Xiao must be referenced additionally.

<a name="s273-02"></a>

### Proof

First, keep the high-level labels unchanged, and only replace the internal blocks with a non-increasing order of the computational diagonals. We compare $F_2(N)$ and $F_2(N^\circ)$. In (AB4), take $m=4$. The eight positions can be denoted as a binary three-dimensional cube. The first four points form one face, and the XOR value is zero. The last four points are the common translation of the first four points. Therefore, the high-level codeword $f$ is exactly the full affine mapping from the cube to the high-level space.

If $f$ is a constant value, the corresponding contribution is the purity of the block itself. The total difference of the constant terms is at most $E_*(A)$. If $f$ takes exactly two values, first fix these two high-level labels, and then sum over all mappings that take exactly these two values. This sum is precisely on the left side of (AB11), as the two labels correspond to a binary affine line. Removing the two constant mapping terms eliminates two terms of single-block purity. At least one element has a rank of at most two, so the contribution of this group will not decrease due to internal sorting.

If $f$ takes four or eight values, then at most two positions are specified for the large block. The eight lower-order matrices are expanded according to the spectral difference. There are at least six points outside the positions of the large block. If there is no zero projection, the corresponding rank is either 1 or 2. Any set of six points spans the three-dimensional space affinely, since the true affine subspace contains at most four points. Thus, all positions with rank at most two already contain the information set. The information set is selected in increasing rank order, and each selected rank is a power of two. If the omitted rank is greater than two, its threshold must satisfy a certain condition, as determining its XOR involves only 0 and 1. The remaining thresholds are handled directly in [Section 264](proof.md#s264). Therefore, these contributions are also controlled by the internal sorting matrix.

The sum of the three cases, followed by a full sort of $N^\circ$, yields (AB12). $\square$

<a name="s273-03"></a>

### Explanation

(AB12) It is allowed to use it recursively for specified blocks, provided each step has a corresponding decomposition. The inclusion of auxiliary blocks with weak occupation also preserves potential counterexamples on large blocks. In fact, by fixing large blocks and multiplying the remaining blocks by a positive parameter tending to zero, continuity implies that if the excess of the original large block is strictly positive, a sufficiently small parameter still maintains a strictly positive excess. Therefore, to cover all large blocks through such a generalization, the problems of the large blocks themselves still need to be resolved.

<a name="s274"></a>

## 274. Checks on dyadic truncations and open cases

<a name="s274-01"></a>

### Verification records

Appendix AB1 enumerates 69,888 configurations with one or two thresholds at $\alpha=2,3,4$. It directly enumerates valid words, calculates subset counts, and independently computes ranks via binary elimination. A total of 4,280 information sets are identified, and their complements are also considered as information sets. Additionally, using an XOR and recursion algorithm, two counting methods are applied to 150 input sets of $\alpha=2,\ldots,7$ and $s,t\in\{1,2,4,8,16\}$ in [Section 265](proof.md#s265).

AB2 computes the entire polynomial (AB9) for $R=8,16,32$ and $\alpha=2,\ldots,6$ using integer recurrences. Its state records the XOR sum, sign change parity, and polynomial degree. Another Python program, [check-dyadic.py](code/check-dyadic.py), directly calculates the Pauli and using the Walsh transform and binomial expansion of the shifted diagonal sequence. Both methods are identical in every coefficient across 15 polynomials. In rank eight the leading terms are, in order,

$$
2688z^7,\quad 53760z^9,\quad 602112z^{11},\quad
 5160960z^{13},\quad 37847040z^{15}.
$$

AB3 enumerates the sets containing a zero point in groups of at most four elements, and checks the small sum set criterion. It also examines 37 cube configurations with at most two positions removed, as well as 357,759 prefix rectangles for dimensions up to 128.

The independent Python program also computes $s,t=1,2,4,8$ and $\alpha=2,3,4$ on two complex reflection frames with local dimension 8 and 16, and directly calculates 16,384 Pauli pairs in each group. All 48 groups satisfy the square modulus bound in [Section 265](proof.md#s265), and among them, 18 groups have a non-zero imaginary part for $B$. Therefore, it cannot be assumed that a single $B$ is real without considering the diagonal basis. There are six additional block tests. A second-order example involves placing positive matrices of rank $4,2,2,1$ in four blocks, with a non-Clifford rotation applied to the first block. The remaining five examples use four blocks of rank two, and tests are performed for orders two to six. Three calculation methods are used: retaining the original matrix, performing only intra-block sorting, and performing full sorting, and the excess bounds for the specified blocks are verified when applicable. All above finite checks use integers or rational numbers. They do not replace general proofs.

<a name="s274-02"></a>

### Literature

[Open Quantum Problems E27](references.md#r230) distinguishes arbitrary embeddings from small registers. At order two the rank-eight theorem is credited to Saturnboots. General rank nine remains open. Theorem 1 in version two of Sierant’s preprint [R256](references.md#r256) solves the second-order optimal value of the ladder spectrum. The fixed version description [R258](references.md#r258) by Nistal clearly distinguishes between computational label rearrangement and continuous local unitary optimization. The integer-order rearrangement is provided by its work, and the necessary arguments are reproduced in [Section 271](proof.md#s271) of this paper. The seven-column problem in Left to Solve [R205](references.md#r205) should be read in conjunction with Xiao’s public project [R224](references.md#r224), OQM’s contributions, and the inspection notes [R208](references.md#r208). The stability main theorem and block reduction in this paper do not depend on this seven-column proof.

<a name="s274-03"></a>

### Role of the spectral gap

A deficit estimate in an eigenbasis controls a change of projections only after the relevant positive eigenvalue gap is included. At a repeated eigenvalue only the whole spectral subspace is determined.

<a name="s274-04"></a>

### boundary

[Section 263](proof.md#s263) discusses the entire optimal state and sharp stability only for cases with a full-spectrum quadratic stepped spectrum. [Section 271](proof.md#s271) provides only an upper bound under the block assumption. [Section 273](proof.md#s273), if no proven upper bound exists for a specified block, merely performs excess reduction. For general positive spectra and any complex unitary localization, gaps remain at the second and higher integer orders. No claim of publication priority is made.

<a name="s275"></a>

## 275. Binary spectra and all equality states

<a name="s275-01"></a>

### Abstract

Whether ordering the Schmidt basis maximizes even Pauli moments is central to the nonlocal stabilizer entropy problem E27 [R230](references.md#r230). We consider spectra having a high value of multiplicity $D-q$ and a low value of multiplicity $q$, where $D,q$ are powers of two. We use mass constraints on the binary affine subspace to control the properties of a complete commuting group, and then estimate the contributions of the remaining Pauli terms. Within the range of the following table, the exact optimal values for any complex local unitary are obtained, and it is shown that all optimal states precisely form a local Clifford orbit. In particular, when any number of auxiliary qubits is allowed, $D/q\ge16$ covers the entire interval from equal amplitude to zero value disappearance. The general spectral problem remains open.

Let $R_A,R_B\ge D$ and $G=R_A R_B$ be the dimensions of the two qubit registers. On each side take all Hermitian Pauli representatives formed from tensor products of $I,X,Y,Z$. Let $W$ range over tensor products of representatives from the two sides. Write

$$
m=2\alpha,\quad
 F(\psi)=G^{-1}\sum_W|\langle\psi,W\psi\rangle|^m,\qquad
 M_\alpha(\psi)=-\frac{\log_2 F(\psi)}{\alpha-1}.
$$

The parameter $\alpha\ge2$ is an integer throughout. Given the powers of two $D=Lq$, $L\ge4$, $0\le b\le1$, let

$$
C=2-b,\quad N=D-bCq,\quad f=1/L,\qquad
 \beta=b^2q/N,\quad y=1-\beta,\quad v=2bq/N,\quad w=bCq/N .
$$

Take the Schmidt amplitude as $D-q$ copies of $1/\sqrt N$ and $q$ copies of $(1-b)/\sqrt N$, and fill the rest with zeros. Let the ordered state be $\phi=\sum_{i=0}^{D-1}\mu_i|i,i\rangle$, and fill both high positions with zeros. The Clifford unitary representation preserves the Pauli group under conjugate action.

<a name="s275-02"></a>

### Theorem 31.1

When any row in the following table is established, there are pure states of the given Schmidt spectrum for the entire spectrum.

$$
\max F=F(\phi)= f[1+(L-1)w^m]+(1-f)[y^m+(L/2-1)v^m]. \tag{AC1}
$$

The minimum entropy is $M_\alpha(\phi)$. At each allowed order, equality holds if and only if the state is obtained via the respective Clifford unitary and overall phase on both sides, as given by $\phi$.

| Parameters | Integer order | Special coverage |
| --- | --- | --- |
| $\beta\le1/15$ | $\alpha\ge2$ | $L\ge16$ all $b$ |
| $\beta\le1/7$ | $\alpha\ge7$ | $L\ge8$ all $b$ |
| Without any additional conditions | $\alpha\ge12$ | $L\ge4$ all $b$ |

This is a sufficient condition table, and no optimal threshold is claimed. Due to $\beta\le1/(L-1)$, the last row only requires additional proof via $L=4,\ \beta>1/7$. The first row is also $14b^2+2b\le L$. For example, for any $n\ge4$, the flat spectrum of the rank $2^n-1$ satisfies the theorem for every integer order $\alpha\ge2$. The numbers of qubits on both sides can be different.

<a name="s275-03"></a>

### Relationship with related sections

[Section 178](proof.md#s178) yields (AC1) when the dimension on both sides is exactly $D$. [Sections 195](proof.md#s195)–196 extend the optimum to arbitrary registers for $b\le10^{-9}$ when $L=4$ and for $b\le10^{-13}L^{-8}$ in the general case. When $b>0$ occurs, the first amplitude decrease occurs at $D-q$, which is not a power of two. Thus, the conclusion on the stepped spectrum in [Section 263](proof.md#s263) cannot be directly applied. The following proof relies on the local canonical form in [Section 160](proof.md#s160) and the isometry comparison in [Section 178](proof.md#s178). Both sections are included in the supporting arguments. Symbols are subject to the local definitions in each section.

<a name="s276"></a>

## 276. Affine mass constraints from a Schmidt spectrum

<a name="s276-00"></a>

Ignore global phases of Pauli labels. Let $H$ be any maximal commuting label group. A maximal isotropic subspace of the binary symplectic space has dimension equal to the total number of qubits, so $|H|=G$. Choose signs for independent generators and index the joint eigenbasis by the binary dual space $H^*$. Write $p=(p_x)$ for the measurement probabilities. The absolute expectation of $h\in H$ equals

$$
|\widehat p(h)|=\left|\sum_x p_x(-1)^{h\cdot x}\right| .
$$

Write $\ell=\log_2 L$. For each dimension $j\le\ell$ in $H^*$, there exists an affine subspace $A$.

$$
p(A)\le1-\beta(1-2^j f). \tag{AC2}
$$

In fact, the corresponding projection is a joint eigen projection of the subgroup $H_A\le H$. This subgroup eliminates the direction space of $A$ and $g=|H_A|/G=2^{-j}$. According to the standard form in [Section 160](proof.md#s160), this space possesses a $B$-dimensional Bell factor, $d$ common label positions, and $u_1,u_2$ free positions on each side, $g=2^{-d-u_1-u_2}$. The eigenvalues are multiples of $B$, and the upper bound on the rank is $B/(g\,2^{\max(u_1,u_2)})$. If the upper bound is less than $D$, then at most $D/2$, the captured squared mass is at most $D/(2N)\le2/3$, and (AC2) on the right side is at least $2/3$.

Otherwise $B\ge Dg$, and $Dg$ is a power of two dividing $B,D$. The unnormalized projection’s non-increasing order singular values, after zero-padding, are equal across each long $Dg$ continuous alignment block. The Frobenius distance squared of the two matrices is at least the Euclidean distance squared of the non-increasing order singular values, which follows from the singular value inequality of the trace and the expansion of squares. The least squared distance from entries $D-Dg+1$ through $D$ of the original spectrum, indexed from one, to a constant vector is

$$
\frac{b^2}{N}\,\frac{q(Dg-q)}{Dg}=\beta(1-f/g).
$$

The projection error is precisely $1-p(A)$, hence (AC2) is obtained. $b=1$ is allowed here, and the trailing zero is also included in this vector.

<a name="s277"></a>

## 277. Majority signs of characters and affine spans

<a name="s277-01"></a>

### Lemma 31.2

On any finite binary vector space, let the probabilities $p$, $0\le\beta\le1/3$, and $t_0=(1-f)\beta\le1/4$ satisfy (AC2). Let $t=1-\max p_x$, $F_H=\mathbb E_h|\widehat p(h)|^m$, and $h$ use uniform characters, and $m\ge1$ be an integer.

$$
\begin{aligned}
 &F_H\le B_m:=f+(1-f)y^m,\\
 &t\le1/2\ \Longrightarrow\
 B_m-F_H\ge(t-t_0) S_m(t,y),\qquad
 S_m(t,y)=\sum_{i=0}^{m-1}(1-2t)^i y^{m-1-i},\\
 &t\ge1/2\ \Longrightarrow\
 F_H\le f+(3/4-f)y^{m-1}.
 \end{aligned} \tag{AC3}
$$

If the space dimension is at least $\ell$, let $e=1-\max_{\dim A=\ell}p(A)$. Also

$$
B_m-F_H\ge f\min(e,1/4)
 \left[1-\frac{1-f}{f}y^{m-1}\right]\qquad(m\ge2). \tag{AC4}
$$

<a name="s277-02"></a>

### Proof

For each character, select a symbol with a high probability under $p$. In case of a tie, choose arbitrarily. The probability of this symbol $M_h$ satisfies $2M_h-1=|\widehat p(h)|$. For a non-empty affine space $A$, let $V_k(A)$ be the average $|\widehat p|^k$ over all characters, but set to zero those terms that do not always take the selected symbol under $A$. It is conventional to define the zero power to be 1. Constant characters account for $J(A)=2^{-\dim A}$, hence $V_0(A)\le J(A)$.

When $j=\dim A<\ell$, $A$ is updated to $A'$.

- If $p(A)\ge1/2$, with a probability of $2p_x$, each external point $x$ is added and taken as an affine combination. The remaining probability is retained as $A$.

- If $p(A)<1/2$, select a point according to the original probability and take the affine embedding.

A qualifying character remains eligible with probability $1-2(1-M_h)=|\widehat p(h)|$ in the first case and $M_h\ge|\widehat p(h)|$ in the second. Constancy on the enlarged affine span is equivalent to agreement at the new point. Hence $V_k(A)\le\mathbb E V_{k-1}(A')$. Stopping at dimension $\ell$ preserves this inequality. Each dimension increase halves $J$. By (AC2) in the first case and because the probability outside exceeds $1/2\ge2t_0$ in the second, we obtain

$$
\mathbb E[J(A')-f\mid A]\le y[J(A)-f]. \tag{AC5}
$$

Both sides of the dimension $\ell$ are zero.

If $t\le1/2$, starting from the maximum mass point, all non-balanced characters are valid, hence $F_H=V_m(A)$. When the set of initial single points remains unchanged, (AC5) is reduced by $t-t_0$ each time, and the probability of being stationary for continuous $i$ times is exactly $(1-2t)^i$. Adding the additional loss for each step raised to the $y$ power of the remaining steps yields (AC3) in the second row.

If $t\ge1/2$, in the first step, change it to drawing twice independently to obtain an affine span of two points. The probability of a word conforming to $M_h^2\ge2M_h-1$ is obtained, so the exponent can also be reduced by one. At this point, $\mathbb E J=(1+\sum p_x^2)/2\le3/4\le1-t_0$. Using (AC5) yields the third row and a unified upper bound. For $t=1/2$, both starting methods are acceptable.

After $m-1$ steps we still have $\mathbb E(J-f)\le(1-f)y^{m-1}$. If dimension $\ell$ has not been reached, then $J-f\ge f$. Otherwise use the last step to estimate $V_1(A)$. When $p(A)\ge1/2$, orient the constant characters by their sign on $A$. Their mean expectation is $p(A)$ since each exterior point gives opposite signs equally often. Hence $V_1(A)=fp(A)$. When $p(A)<1/2$, add a little more to the original distribution, and the upper bound is $f(1+p(A))/2\le3f/4$. Here, even if the dimension of the configuration exceeds $\ell$, only $V_0\le J$ is used. Therefore, at least an additional loss of $f\min(e,1/4)$ occurs upon reaching the event. The lower bound of the combined arrival probability is (AC4). $\square$

On the $\ell$-dimensional linear space, by taking a mixture of point mass $1-\beta$ and uniform mass $\beta$, and using the external complement of zero in the space, we obtain $F_H=B_m$. Thus, relying solely on (AC2), the upper bound on the integral moments is already precise.

<a name="s278"></a>

## 278. Pairing and the contribution outside a maximal commuting group

<a name="s278-00"></a>

The unit vector to be optimized is represented by the coefficient matrix $T=U\Lambda V^\dagger$. The matrices $U,V$ have orthonormal columns spanning the left and right singular subspaces for the positive singular values, and $\Lambda$ is a diagonal matrix of positive singular values. Write $K_R=R^{-1}\sum_P P^{\otimes m}$ and $P$ as $R$-dimensional Hermitian Pauli matrices. Since $m$ is even, its transpose does not change this sum. On the side corresponding to $U$ put

$$
A_U=(\Lambda^{\otimes m})^{1/2}
 (U^\dagger)^{\otimes m} K_{R_A} U^{\otimes m}
 (\Lambda^{\otimes m})^{1/2}
$$

Define $A_V$ similarly. Expanding the trace gives $F(T)=\operatorname{tr}(A_U A_V)$. The Hilbert–Schmidt inequality yields

$$
F(T)\le\sqrt{F(U\Lambda U^\dagger)\,F(V\Lambda V^\dagger)}. \tag{AC6}
$$

Here, each pairing value is calculated on the two copies on the corresponding side. It is sufficient that the matrix is self-adjoint, without the requirement of $K_R$ positive semidefiniteness. When both pairing values are optimal and the original value is achieved, $A_U=A_V$ must hold.

Now, only the $R\times R$ pairing matrix $M\succeq0$, $\operatorname{tr}M^2=1$, $\|M\|_\infty=1/\sqrt N$, and $G=R^2$ are considered. Only the case of $F(M)\ge F(\phi)$ needs to be analyzed. (AC1) The value on the right side is the direct computation value in the sorted state. See [Section 178](proof.md#s178). Padding with zeros at higher positions does not affect $F$. In particular, $F(M)\ge B_m$. For $b=0$ we have $F(\phi)=1$. Each term is bounded by the second moment. Equality forces the paired state to be a stabilizer state and its local support to be a stabilizer code of dimension $D$. First suppose $b>0$.

The sum of squared expectations of the two anticommuting Pauli matrices is at most 1, which is obtained by taking their real linear combinations and squaring them. Therefore, all expectation moduli are strictly greater than $1/\sqrt2$. The labels correspond to pairwise commutation, and there exists a maximal commuting group $H$ that includes them. Let $p,t$ be as before. Due to Pauli orthogonality and binary character orthogonality, the normalized square sum equals 1 for all cases, and equals $\sum_x p_x^2$ within $H$. Set $u=1-\sum_x p_x^2$, then

$$
F_{\rm out}=F(M)-F_H\le 2^{1-m/2}u,\qquad
 1-F(M)\ge(1-2^{1-m/2})u . \tag{AC7}
$$

If $t\le1/2$, then every expectation module within the group is at least $1-2t$, and every label outside the group is anticommutation with some label within the group. Therefore

$$
2t(1-t)\le u\le2t-t^2,\qquad
 F_{\rm out}\le(2t-t^2)\min(1/2,4t(1-t))^{m/2-1}.
$$

Combining (AC3) and the competition assumption, we obtain

$$
(t-t_0) S_m(t,y)\le(2t-t^2)\min(1/2,4t(1-t))^{m/2-1}. \tag{AC8}
$$

<a name="s279"></a>

## 279. Two explicit overlap estimates

> For the interval checks use the Bernstein normalization and corrections in [Section 286](proof.md#s286).

<a name="s279-00"></a>

In this section, all finite decimals are represented as exact rational numbers. The first two lines of the theorem have the following bounds, $j$ being a non-negative integer.

| Conditions | Exponents | $t$’s upper bound | $t-t_0$ upper bound $E_j$ |
| --- | --- | --- | --- |
| $\beta\le1/15$ | $m=4+2j$ | $1/9$ | $(1/30)(0.46)^j$ |
| $\beta\le1/7$ | $m=14+2j$ | $0.135$ | $0.0033(0.64)^j$ |

<a name="s279-01"></a>

### The first row

Let $a=14/15$. If $t\ge1/2$, then $u\ge1/2$. In $m=4,6,8$, there is $1-a^m<(1-2^{1-m/2})/2$, which contradicts (AC7). In $m\ge10$, row 3 of (AC3) gives $B_m-F_H\ge(1/4-1/15)a^{m-1}>2^{1-m/2}$, which is also impossible. The latter comparison only requires substituting 10, and then using $a^2>1/2$.

On $1/9\le t\le21/50$,

$$
P(t)=(t-1/15)S_4(t,a)-(2t-t^2)/2>0 .
$$

For a rational certificate substitute $t=(1-z)/9+21z/50$. In the basis $\binom4i z^i(1-z)^{4-i}$ the successive coefficients are

$$
\frac{59987}{8201250},\quad \frac{5757761}{54675000},\quad
 \frac{48601129}{546750000},\quad \frac{15708607}{303750000},\quad
 \frac{3698021}{253125000}.
$$

Due to $S_m(t,y)\ge a^{m-4}S_4(t,a)$, this excludes (AC8). If $21/50\le t<1/2$, then $2t(1-t)\ge0.4872>2(1-a^4)$ at $m=4$. At $m\ge6$, $(21/50-1/15)a^{m-1}>(3/4)2^{1-m/2}$, both violate (AC7) and (AC8) respectively. Therefore, $t<1/9$.

<a name="s279-02"></a>

### Second line

Let $a=6/7$. At this point, $t_0\le1/8$, since $L=4,8$ implies $1-f\le7/8$, and the remaining ones are $\beta\le1/15$. In $m\ge14$, there is $a^{m-1}/8>2^{1-m/2}$; $t\ge1/2$ is excluded by (AC3) and (AC7). In $0.17\le t<1/2$, the ratio $(t-1/8)/(2t-t^2)$ is monotonically increasing, and it is already greater than $1/8$ on the left side, thus (AC8) does not hold.

<a name="s279-03"></a>

### Finally algebraic

Given $t\le T$, $t\le1/2$, and $y\ge a$, take $m=m_0+2j$ and $h=\min(1/2,4T(1-T))$. From (AC8)

$$
t-t_0\le \frac{(2T-T^2)h^{m_0/2-1}}{S_{m_0}(T,a)}
             (h/a^2)^j . \tag{AC9}
$$

In the first row, substitute $T=1/9,m_0=4$. The first factor is less than $1/30$, and the common ratio is less than $0.46$. In the second row, first use $T=0.17,m_0=14$. The first factor is less than $0.009$, and the common ratio is less than 1, hence $t<1/8+0.009<0.135$. Then use $T=0.135$. Both factors are respectively less than $0.0033$ and $0.64$, resulting in the table bound.

<a name="s280"></a>

## 280. Selecting a local code from a stabilizer overlap

<a name="s280-00"></a>

The maximum probability $1-t$ provides a stabilizer direction that has this overlap squared with the paired state. Its Bell dimension can only be $D$. If at most $D/2$, the overlap squared is at most $D/(2N)\le2/3$. If at least $2D$, due to the rank of the original spectrum, the overlap squared is at most $1/2$. Both are contradictory to [Section 279](proof.md#s279).

Let the coefficient matrix in this direction be $U_0/\sqrt D$, where $U_0$ is partially isometric, and both the left and right supports $P_1,P_2$ are $D$-dimensional stabilizers. Due to $M\succeq0$,

$$
D(1-t)=|\operatorname{tr}U_0^\dagger M|^2
 \le\operatorname{tr}(P_1M)\operatorname{tr}(P_2M).
$$

This requires writing $U_0$ as the product of two orthogonal column pairs and applying Cauchy–Schwarz under $M^{1/2}$. Select the side with a larger trace as $P$. Use a pair of conjugate Clifford operators to transform $P$ into a standard code with all high coefficients being zero, while keeping $M$ positive semidefinite. Let $X$ denote the compression of $PMP$ to the $D$-dimensional code. By the min-max principle its ordered eigenvalues are at most the corresponding $\mu_i$. Keep an orthonormal eigenbasis and raise each eigenvalue to $\mu_i$ to obtain $Y$. Set

$$
\begin{aligned}
 t'&=1-(\operatorname{tr}X)^2/D,\qquad
 \Delta=t'-t_0,\qquad \rho=\operatorname{tr}(Y-X)/\sqrt N,\\
 \delta&=1-\operatorname{tr}X^2,\qquad d=2\rho .
 \end{aligned}
$$

The direct summation yields $(\operatorname{tr}Y)^2/D=1-t_0$, hence $t_0\le t'\le t$. And

$$
0\le\delta\le d\le\tfrac54\Delta,\qquad 0\le\Delta\le E_j . \tag{AC10}
$$

Step 1 is $\|Y+X\|_\infty\le2/\sqrt N$. If $\Delta>0$,

$$
\frac d\Delta=\frac{2\sqrt{D/N}}{\sqrt{1-t'}+\sqrt{1-t_0}}
 \le \sqrt{\frac{4/3}{1-0.135}}<\frac54 .
$$

If $\Delta=0$, then $Y=X$ and $M$ are completely supported on the code. This derivation does not require division by the minimum amplitude.

<a name="s281"></a>

## 281. Eliminating ancillary qubits while preserving equality

<a name="s281-00"></a>

For logical Pauli $W_x,W_z$, denote

$$
T_{xz}=\operatorname{tr}(YW_xYW_z),\qquad
 t_{xz}=\operatorname{tr}(XW_xXW_z).
$$

The second side is represented by the transposed Pauli matrix, which does not affect the absolute moments. Due to the trace norm pairing and $Y-X\succeq0$,

$$
|T_{xz}-t_{xz}|\le d,\quad
 0\le T_{xx}-t_{xx}\le d,\quad
 D^{-2}\sum_x(T_{xx}-t_{xx})=\Delta .
$$

The diagonal non-negativity is represented by $W_xYW_x,W_x XW_x\succeq0$ in the two-term difference, and the average value is averaged via Pauli conjugation. [Section 178](proof.md#s178) presents $T_{xx}\ge y$, while the off-diagonal elements are $|T_{xz}|\le v$. Also $v\le2\sqrt{\beta/(L-1)}$.

Without flipping the labels of ancillary qubits, after fixing the logical parts, it is expected to be written as $t_{xz}+r$. On both sides, with a frequency of $Z$, there are $\mathbb E r=0$ and $|r|\le\delta$ on average. This is because such operators maintain the bilateral principal code. The square norm of the components outside the principal code is $\delta$, and the frequency average eliminates the remaining components. The normalized sum of all such labels is $D^{-2}\sum_{x,z}\mathbb E$.

<a name="s281-01"></a>

### Diagonal

By $t_{xx}\ge y-d>0$ and the second-order Taylor bound on $[-1,1]$,

$$
D^{-2}\sum_x(\mathbb E|t_{xx}+r|^m-T_{xx}^m)
 \le -m\Delta(y-d)^{m-1}+\tfrac12 m(m-1)\delta^2 .
$$

<a name="s281-02"></a>

### Non-diagonal

For $Y$, the non-diagonal normalized square sum is at most $2t_0$. Since the diagonal expectation is average $1-t_0$, the square average is at least $(1-t_0)^2$. For the non-flipping terms of $M$, similarly, the maximum is $2t'$. The modulus of the non-diagonal bases is at most $v+2d$, and the difference is at most $2d$. The termwise power differences are controlled by multiplying $2md(v+2d)^{m-3}$ with the squares of the two bases, so the total increment is at most

$$
4md(t_0+t')(v+2d)^{m-3} .
$$

<a name="s281-03"></a>

### The remaining tags

The operator for the flipped auxiliary state is antisymmetric with respect to a certain auxiliary $Z$, and the expectation of the latter is at least $1-2\delta$. Therefore, the expectation of the former is at most $2\sqrt\delta$. The square sum of the non-flipping terms is at least $(1-\delta)^2$, derived from the Pauli square sum by Jensen and $X$. Thus, the flipping terms contribute at most $2\delta(2\sqrt\delta)^{m-2}$.

<a name="s281-04"></a>

### Combined constant

If $\Delta>0$, let $D_j=5E_j/4$. Dividing all increments by $m\Delta$ according to (AC10) gives an upper bound of

$$
-(y-D_j)^{m-1}
 +\tfrac58(m-1)D_j
 +5(t_0+t')(v+2D_j)^{m-3}
 +\frac{5}{2m}(2\sqrt{D_j})^{m-2}. \tag{AC11}
$$

The first row parameters are $y-D_j\ge0.89$, $v\le0.30$, $t_0+t'\le1/15+1/9$, and $D_0=1/24$. The sum of the three positive numbers in $m=4$ is less than $0.53<0.89^3$. For each power of two, the three numbers respectively multiply by at most $(5/3)0.46$, $(0.30+2D_0)^2$, and $4D_0$, all of which are less than $0.89^2$.

The parameters in the second row are $y-D_j\ge0.85$, $v\le0.44$, $t_0+t'\le1/8+0.135$, and $D_0=0.004125$. The positive terms of $m=14$ are less than $0.04$, and they only decrease up to $m=18$, while $0.85^{17}>0.06$. Starting from $m=18$, the upper bounds of the three ratios are $(19/17)0.64$, $(0.44+2D_0)^2$, and $4D_0$, all of which are less than $0.85^2$.

Therefore, when $\Delta>0$, $F(M)<F(Y)\le F(\phi)$ is contradictory. Only $\Delta=0$ can compete. Here $M$ is already within the $D$-dimensional stabilizer code, and the required upper bound is given in [Section 178](proof.md#s178).

<a name="s282"></a>

## 282. A high-order estimate for four blocks

<a name="s282-00"></a>

Only $L=4,\ \beta>1/7,\ m\ge24$ remains, so $f=1/4$, $y<6/7$, $v\le2/3$, and $b>\sqrt{3/7}$. Use $H$ selected in [Section 278](proof.md#s278) instead. From (AC4), (AC7), and $F(M)\ge B_m$, we obtain

$$
\min(e,1/4)\le
 \frac{4\cdot 2^{1-m/2}}{1-3(6/7)^{m-1}}.
$$

At $m=24$, the value on the right is less than $0.0022$. Every increase of two halves at least halves the value. Therefore, $e<0.0022,\ me<0.053$.

Take the affine plane that achieves this mass. Denote the corresponding subgroups as $H_0$, $|H_0|=G/4$. The unnormalized projection onto the joint eigenspace assigned to the state yields $\psi_0$, with an error square of $e$. The upper bound on the rank in [Section 276](proof.md#s276) must be at least $D$, hence $B\ge q$. If $B\ge2q$, then the distance between the last $2q$ amplitude blocks yields $e\ge\beta/2$, which is a contradiction. Therefore $B=q$. The upper bound formula for rank also forces no free positions on either side, resulting in two common label positions. After the local Clifford transformation, $\psi_0$ is the product of the fixed auxiliary zero position, $q$-dimensional Bell factor, and the four-label state $\sum_i z_i|ii\rangle$.

<a name="s282-01"></a>

### The principal subgroup

$H_0$ The measurement has a probability of $1-e$. After fixing it, the group moments are convex with respect to the remaining probability, and the maximum value can be achieved when the excess is concentrated at a single point. Two different characters are identical in one half of the group and opposite in the other half. Thus, the contribution of the relative ordering state on such labels is $f$, and at least some loss occurs

$$
\frac f2[1-(1-2e)^m]\ge fme[1-(m-1)e]\ge0.947 fme .
$$

During comparison, the ordered states are also arranged in the same form as the ancillary qubits, Bell factors, and common labels. The labels that are not fully exchanged with $H_0$ at most yield $8e^2$ according to the method in [Section 281](proof.md#s281). Specifically, their expected modulus is at most $2\sqrt e$, and the normalized sum of squares within the centered subspace is at least $(1-e)^2$, because the conjugate average of $H_0$ precisely removes the blocks between different eigenspaces, preserving the principal block.

<a name="s282-02"></a>

### Projection spectrum

Apply a common tag for translation, so the smallest value in $s_i=|z_i|$ is at the end. Let it be

$$
a=\sqrt{q/N},\quad c=(1-b)a,\quad u=(a,a,a,c),\quad
 r=\sum_{i=1}^3(a-s_i),\quad h=s_4-c .
$$

There is $\|s-u\|_2^2\le e$. The projection is the average of a signed local Pauli tensor product. Viewed as a coefficient matrix, it is the average of left and right unitary multiplications. Hence, both the operator norm and the kernel norm do not increase, $s_i\le a$, $\sum s_i\le\sum u_i$. Therefore, $r\ge0,\ h\le r$, and

$$
2[(a-c)r+c(r-h)]=e+\|s-u\|_2^2\le2e,\qquad
 h_+\le r\le e/\sqrt\beta .
$$

Here, only the positive part $h_+=\max(h,0)$ is needed, thus covering $c=0$.

<a name="s282-03"></a>

### The remaining centralized nodes

The centered submodulus $H_0$ yields 16 logical Pauli operators for the four-label system in the specified space, with each class having a normalized count $f$. It can also be directly seen from the canonical form that the fixed zero state and the allowed parts on the Bell factors can be removed, and the common bit allows only equal translation on both sides $x$. The remaining part is the sum of the phase frequencies on both sides $\eta$. The expected modulus of the projection state is

$$
|Z_{x,\eta}(z)|=\left|\sum_i(-1)^{\eta\cdot i}\bar z_i z_{i+x}\right|.
$$

Each corresponding expected module of the original state is at most $e$, as these operators preserve the principal space. $(0,0)$ corresponds to the estimated principal group. For $u$, the trivial character values of non-zero translations are $y$, and the moduli of the other nonprincipal character values are at most $v$.

When $x=0,\eta\ne0$, $\sum_i|s_i^2-u_i^2|\le e+4a h_+\le(1+4/b)e$, and $e$ outside the principal space, the modulus increment is less than or equal to $9e$. There are three such cases in total.

When $x\ne0$, first raise each projection amplitude modulus to $\tilde s=(a,a,a,c+h_+)$. Each original projection expectation modulus is at most $Z_{x,0}(\tilde s)\le y+2ah_+\le y+3.1e$. Therefore, the total sum of the twelve types of errors from projection back to the original state is at most $12fme(y+4.1e)^{m-1}$. For the projection state itself, after fixing $x$, there is

$$
\sum_\eta |Z_{x,\eta}(z)|^m\le
 \sum_\eta |Z_{x,\eta}(\tilde s)|^m .
$$

Indeed, writing the $m$ th power of the modulus as a $\alpha$ th product multiplied by its conjugate, the sum of characters leaves only a set of indices with XOR zero, and the coefficients are non-negative. This can be obtained by taking the modulus of each term and increasing the amplitude. This step only compares the characters, without adjusting the phase for each character individually. Then, from $\tilde s$ to $u$, the base values change at most $2ah_+\le3.1e$ times. Three trivial characters are denoted by the upper bound $y+3.1e$, and nine non-trivial characters are denoted by $v+3.1e$.

Therefore, when $e>0$, the total increments outside the principal group divided by $fme$ are at most

$$
\frac{8e}{fm}+(12+3\cdot3.1)(0.867)^{23}
 +(3\cdot9+9\cdot3.1)(0.687)^{23}<0.82 .
$$

Here $y+4.1e<0.867$, $v+9e<0.687$. The loss of the principal group is strictly larger, leading to a contradiction. Thus $e=0$. At this point, the above comparison also directly provides an upper bound. In particular, the paired states are supported on a $D$-dimensional stabilizer code on each side, allowing the problem to be reduced to [Section 178](proof.md#s178). The numerical part of the theorem is thus proven.

<a name="s283"></a>

## 283. Two levels of support in paired optimizers

<a name="s283-00"></a>

As stated in [Sections 281](proof.md#s281) and 282, all optimal pairing matrices $M$ are supported by a $D$-dimensional stabilizer code. In [Section 282](proof.md#s282), only the left-hand code is needed, since $M$ is a positive matrix, and the right-hand matrix has the same support as the left-hand one. Take the conjugate Clifford pair to normalize the code. If $b=0$, then within the code it is $I/\sqrt D$. If $b>0$, there are $M=(I-bQ)/\sqrt N$ elements in the code, and $Q$ is a projection of rank $q$.

The function $g$ in [Section 178](proof.md#s178) is strictly convex in $h_0<h<h_1$. In fact, $h<D/2$. When $C^2\le2$, the difference between the second derivatives of the diagonal powers is strictly positive. When $C^2>2$, this section provides a strictly positive lower bound for $C^2 h\le16D/27$. Therefore, equality of the chord forces each $\operatorname{tr}(QW_xQW_x)$ to be either $q$ or 0. The former is equivalent to $W_xQW_x=Q$. Such labels consist of $Dq$ summation formulas that form a subgroup. $Q$ can be expressed as a Pauli linear combination, and its coefficients only support the symplectic orthogonal complement within this subgroup, thus there are at most $D/q=L$ terms. On the other hand

$$
\sum_z|\operatorname{tr}(QW_z)|^2=Dq=Lq^2,\qquad
 |\operatorname{tr}(QW_z)|\le q .
$$

Thus, all $L$ terms are saturated, and each corresponding Pauli matrix acts with a fixed sign on $Q$. They exchange pairwise, and the dimension of the combined eigenspace is $D/L=q$, which is $Q$. The logical Clifford sends $Q$ to the last $q$ coordinates. Thus, under the Clifford conjugate on one side, $M$ is exactly a sorted diagonal matrix. This argument includes $b=1$, where $Q$ is the zero space within the code.

<a name="s284"></a>

## 284. Clifford extension with a missing coset

<a name="s284-00"></a>

The following presents the independent lemma required to restore double equal signs from paired equal signs. Let $V=\mathbb F_2^n$, $S=V$, or $S=V\setminus E$, where $E$ is an affine subspace with residual dimension at least 2. Consider $S$ as a set of indices for the computational basis.

<a name="s284-01"></a>

### Lemma 31.3

Suppose a complex linear isometry $U$ from $\operatorname{span}\{|x\rangle:x\in S\}$ into a register of $n$ qubits sends every unit stabilizer vector in the subspace to a stabilizer state up to global phase. Then some Clifford unitary restricts to $U$ on that subspace, again up to a global phase.

<a name="s284-02"></a>

### Phases of stabilizer states

The non-zero amplitude support of the stabilizer state is an affine subspace with equal modules. Choose any affine coordinate $z$ in this space, and after removing the overall phase, the amplitude phase can be written as

$$
i^{\sum_j c_j z_j}(-1)^{\sum_{j<k}d_{jk} z_j z_k},\qquad
 c_j\in\mathbb Z/4,\quad d_{jk}\in\mathbb F_2 . \tag{AC12}
$$

Here is a direct proof. Stabilizers of pure $Z$ type impose linear constraints on the support. The dimension of the translation part is the number of qubits minus the dimension of the pure $Z$ part, so the translations act transitively on the candidate support. Choose a stabilizer realizing each basis direction. Starting at the origin, follow these directions in fixed order to $z$. Each step multiplies the phase by a fourth root of unity and a linear character of the coordinates already traversed. Their product gives the formula. Conversely, the uniform state in an affine space is defined by Hadamard and invertible affine transformations, and the phase is implemented using single-bit phase gates and controlled $Z$ gates. This also proves the required inverse statement.

<a name="s284-03"></a>

### Tags

Fix $x_0\in S$ and apply a Clifford and an overall phase on the output so that $U|x_0\rangle=|0\rangle$. Each $(|x_0\rangle+|x\rangle)/\sqrt2$ with $x\ne x_0$ is a stabilizer state. Its image has modulus $1/\sqrt2$ at zero, so it has exactly two nonzero coordinates. Thus $U|x\rangle=i^{k_x}|\pi(x)\rangle$ with $\pi$ injective. The uniform state on every affine plane in $S$ still maps to a state supported on a plane, so the XOR of the four image labels vanishes.

For the direction $d$, take $x,x+d\in S$, and define $A(d)=\pi(x+d)+\pi(x)$. Such points always exist. Any two pairs are identical or form a plane, hence they are independent of $x$. For $d,d'$, $x,x+d,x+d+d'\in S$ can also be taken simultaneously, as the union of three forbidden sets has at most $3|V|/4$ points. Thus $A$ is additive, and non-zero directions are non-zero. Thus, $\pi$ extends to a invertible affine transformation, and its inverse can restore the labels.

<a name="s284-04"></a>

### Phase

By (AC12), $k_x\bmod2$ is affine on every admissible plane. The same directional difference argument extends it to an affine function on the whole space, without requiring injectivity. Remove the corresponding single-qubit phase gates and global phase to leave $(-1)^{h(x)}$. The uniform state on each affine three-space in $S$ still maps to a stabilizer state. By (AC12), $h$ has degree at most two on each such space.

If $S=V$ or $|E|\le|V|/8$, for any $a,b$, there exists a four-point set $a,b$ such that all directions completely lie within $S$. Its second difference

$$
B(a,b)=h(x)+h(x+a)+h(x+b)+h(x+a+b)
$$

Independent of the starting point, because when two parallel planes are different, their union forms a complete three-dimensional affine space. When degenerate, the differences are zero. To verify $B(a,b+c)=B(a,b)+B(a,c)$, simply choose a starting point such that $x,x+a,x+b,x+a+b,x+b+c,x+a+b+c$ lies entirely within $S$. However, the six forbidden sets still cannot cover $V$. Due to symmetry, an alternating bilinear form exists. Take the quadratic polynomial $\sum_{i<j} B(e_i,e_j)x_ix_j$ and subtract it from $h$. The remaining quadratic difference on each plane is zero, hence it extends further as an affine function as described above.

If $|E|=|V|/4$, select affine coordinates such that $S$ consists of three fibers $\{a\}\times\mathbb F_2^{n-2}$, and $a$ traverses three points in the two-bit label. On each fiber, $h$ appears at most twice, since all third-order differences of the coordinates are zero. The quadratic terms for each fiber are identical. This is achieved by placing the same coordinate plane on any two fibers to form a three-dimensional space. Fibers below two dimensions do not have such terms at all. The specified values of each linear coefficient and constant on the three labels can be extended into an affine function of the labels, and the total number of extensions is at most two. In both cases, phase manipulation can be performed using Clifford to achieve the extension. $\square$

<a name="s285"></a>

## 285. Recovering all optimizers from equality on both sides

<a name="s285-00"></a>

Equality for a general complex state implies that both paired states in (AC6) are optimal. By [Section 283](proof.md#s283), local Clifford operations transform $U\Lambda U^\dagger$ and $V\Lambda V^\dagger$ to the same sorted diagonal matrix, padded with zeros in the high bits. On the physical state apply the conjugate Clifford on the right. Thus, the coefficient matrix is non-zero only on the positive spectral index $S$, and within the code it is of the form $\Lambda U_1$. On the support, $U_1$ is unitary. Its domain is indexed by $S$ and it commutes with $\Lambda$. $b<1$ corresponds to $S$, which is the entire $D$ point space. $b=1$ lacks a subgroup of size $q$.

Compressing $K_R$ to the all-zero state of the auxiliary qubits gives $K_D$. Each such qubit retains just the $I,Z$ terms, whose multiplicity cancels the normalization. Let $K_S$ be the compression of $K_D$ on the tensor power of order $m$ of the subspace spanned by $S$. For the coefficient matrix $\Lambda U_1$, choose the two isometries in (AC6) to be the standard embedding and its composition with $U_1^\dagger$. The equality gives $A_U=A_V$. On the positive support, the invertible weights are eliminated, yielding

$$
K_S=U_1^{\otimes m}K_S(U_1^\dagger)^{\otimes m}.
$$

Thus $U_1$ preserves the single-system Pauli moment of every unit vector in $S$. The moment equals 1 exactly for stabilizer states. Indeed the normalized sum of squares is 1. A higher even moment attains this value only if every absolute expectation is zero or one. Exactly $D$ labels then have absolute expectation one and form a maximal commuting group. Lemma 31.3 now supplies a Clifford extension to the entire logical system. Its transpose remains a Clifford matrix, and the required right multiplication is implemented on the second side. The inverse is immediately obtained via the signed Pauli matrix under the Clifford permutation. Theorem 31.1 is proven. $\square$

<a name="s286"></a>

## 286. Corrections to overlap estimates and scope of the result

<a name="s286-01"></a>

### Precise complex calculation

Appendix AC1 presents all probability distributions with denominator 8 on the four-point and eight-point binary spaces, taken from $L=4$ or $8$ and not exceeding the space size, along with three equal distribution patterns. For each distribution and each allowed $L$, the available $\beta$ not exceeding $1/3$ is computed using all affine subspaces (rounded down according to $1/672$). 13,038 input sets were subjected to 156,456 moment tests on $m=1,\ldots,12$, including all branches of (AC3) and (AC4) when $m\ge2$ is used. Among them, 41,085 final improvement terms are strictly positive. All three specified equalization examples achieve the upper bound on all twelve powers.

AC2 uses rational arithmetic for 45 comparisons and four polynomial evaluations at each of nine points. The Bernstein collocation matrix at interior points is generally dense. The homogeneous expansion agrees with the independent calculation by Newton differences. [Section 279](proof.md#s279) lists the five positive coefficients after correction. Both programs also verified item by item the three sets of leading factors and ratios in (AC9), as well as the rational upper bound in [Section 282](proof.md#s282).

AC3 generates all contained affine planes and three-dimensional spaces on 20 domain elements ranging from 2 to 6, totaling 51,396 planes and 43,178 three-dimensional spaces (counted separately by domain). After eliminating variables in the corresponding binary check matrix, the dimensions of the two kernels equal the dimensions of the linear and quadratic polynomial restrictions on the domain, verifying the two types of extensions used in [Section 284](proof.md#s284).

The independent program [check-affine.py](code/check-affine.py) uses ten spectra with three matrices per spectrum. At $m=4,6,14,24,32$ it applies a Walsh transform directly to products of translates to compute the Pauli sum. The dimensions on each side are $2D$, $D\in\{4,8,16\}$. First, take the sorting matrix, then mix the first and last logical coordinates with a unitary transformation where the off-diagonal elements are $4i/5$ and the diagonal elements are $3/5$. Finally, rotate another column into the auxiliary space using the sine function $40/401$. When global normalization is ignored, the coefficients can be uniformly scaled to Gaussian integers. All 50 spectral and power combinations have been verified against (AC1), the loss of the principal group moment, and the increment bound before the combined constant in [Section 281](proof.md#s281). In the sample, the direct moments strictly decrease after two transformations. When using the actual $d/\Delta$ as the upper bound for the increment, there are 35 terms that are strictly negative.

In the two groups of $L=4,b=1$, $d/\Delta$ are respectively $643204/481603$ and $643204/482003$, both of which are greater than $5/4$. These are counterexamples to the removal of (AC10) from the small $t$ range. They do not satisfy the conditions in [Section 279](proof.md#s279). [Section 282](proof.md#s282) deals independently with the large $\beta$ case. Finite complex calculations cannot prove propositions in arbitrary dimensions.

<a name="s286-02"></a>

### Public Progress and Ownership

[Open Quantum Problems E27](references.md#r230) lists questions about general spectra, higher integral orders and ancillary registers. [Sierant](references.md#r256) treats step spectra and rank at most six at order two. [Singh](references.md#r259) studies spectra with at least $d-2$ repeated amplitudes in equal local dimensions $d$. [Heming Xiao](references.md#r224) supplies a rank-seven argument on arbitrary registers and describes the role of Codex. The [problem page](references.md#r205) and [progress table](references.md#r30) are secondary pointers. This argument does not assume the rank-seven comparison.

OpenAI’s mathematical update [R260](references.md#r260) lists four manuscripts from the same group, one of which discusses absolute spectral height inequalities for projective lines. The accompanying Lean proof notes [R261](references.md#r261) explicitly state the conclusions of Beal and Fermat, and indicate that the formal proof approach differs from that in the first manuscript, while missing the main conclusions of the other three manuscripts. The [R252](references.md#r252) compiled data from Alpöge and Claude at Waterloo are presented in a separate form for proof, verification, and introduction. Page [R253](references.md#r253) on the Boolean symmetric stability paper describes the participation of Gemini in the research. This paper converts the directly usable binary character computation into the sampling lemma in [Section 277](proof.md#s277). None of the above cross-topic items serve as mathematical premises for this lemma or Theorem 31.1.

<a name="s286-03"></a>

### There is still a gap

For any large register, Theorem 31.1 does not cover $\alpha=2,\ldots,6$ when $L=8,\ \beta>1/15$, $\beta>1/15$ when $L=4$, $\alpha=2,\ldots,6$ and $\alpha=7,\ldots,11$ when $\beta>1/7$. Some low-rank, low-order, or equal-dimensional subcases already have independent results. This theorem cannot be extended to general amplitudes, non-power-of-two multiplicity parameters, or non-integer orders. The search has not confirmed global priority.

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

<a name="s253"></a>

## 253. An orthogonal decomposition of squared Pauli traces

<a name="s253-01"></a>

### Prerequisites for proving Theorem 29.2

For $P,Q\in\mathcal P_d$, the sign $\chi(P,Q)=\pm1$ distinguishes commutation and anticommutation. $H_{PQ}=\chi(P,Q)/d$ constitutes a real symmetric orthogonal matrix, since the distinct commutation characters on the binary Pauli labels are orthogonal. For any complex matrix $C$, write

$$
f_C(Q)=(\operatorname{tr} C Q)^2,\qquad
 e_C(Q)=\operatorname{tr}\Lambda^2(CQ).
$$

The square here is algebraic. Expand $C$ as $d^{-1}\sum_R(\operatorname{tr}CR)R$ and use $\operatorname{tr}\Lambda^2 M=((\operatorname{tr}M)^2-\operatorname{tr}(M^2))/2$ to obtain

$$
(H f_C)(Q)=\operatorname{tr}((CQ)^2),\qquad e_C=\tfrac12(1-H) f_C. \tag{AA5}
$$

This is the complex bilinear version of the Pauli transformation [R254](references.md#r254) from Sierant Appendix B. By taking the conjugate inner product with the first variable, $(1-H)/2$ is an orthogonal projection. Therefore

$$
\langle f_C,f_D\rangle=\langle f_C,Hf_D\rangle+2\langle e_C,e_D\rangle,\qquad
 |\langle f_C,Hf_D\rangle|\le d\|C\|_{\rm HS}^2\|D\|_{\rm HS}^2 .\tag{AA6}
$$

The second formula uses $|H_{PQ}|=1/d$ and $\sum_Q|f_C(Q)|=d\|C\|_{\rm HS}^2$.

In (AA6), take $C=A^2,D=B^2$ and divide by $d$. Here $e_C,e_D$ is all real, and its inner product is $d^2\operatorname{tr}(G^2\Pi)=2db$. Therefore

$$
L\le T+4b.
$$

Two equivalent $L$ expressions will also be used. Let $U_P=\|APA\|_{\rm HS}^2$, $V_P=\|BPB\|_{\rm HS}^2$, and $W_P=\|APB\|_{\rm HS}^2$ be defined. Then

$$
L=d^{-1}\sum_P U_P V_P=d^{-1}\sum_P W_P^2.
$$

The first formula is due to $U=Hf_{A^2},V=Hf_{B^2}$. The second formula is due to $W_P=\operatorname{tr}(A^2PB^2P)$. It is a $H$ transformation of the real function $Q\mapsto(\operatorname{tr}A^2Q)(\operatorname{tr}B^2Q)$.

<a name="s252"></a>

## 252. From a square root to two independent blocks

<a name="s252-00"></a>

$\psi=\sum_{ij}Z_{ij}|i,j\rangle$ is represented by the coefficient matrix $Z$, and $F(Z)$ is denoted as purity. Let $Z=U\operatorname{diag}(\mu)V^\dagger$, $N_U=U\operatorname{diag}(\mu)U^\dagger$, and $N_V=V\operatorname{diag}(\mu)V^\dagger$ be respectively the complex conjugate positive square root of the reducible matrix on the first side and the reducible matrix on the second side. The complex conjugate transforms each Pauli string into itself or its negative. Sierant’s paired reduction [R221](references.md#r221) or [Section 210](proof.md#s210) provides

$$
F(Z)\le\sqrt{F(N_U)F(N_V)}\le\tfrac12(F(N_U)+F(N_V)).
$$

Therefore, only one $N$ needs to be studied. The square root remains in a block structure. The given Pauli string is transformed into a $Z$-type string through Clifford conjugation, and if necessary, $X$ exchange is used on two blocks. Clifford conjugation only permutes the purity summation terms.

$$
N=A\oplus B,\quad A,B\succeq0\quad\text{ on  }\mathbb C^d\text{  on },\qquad
 \operatorname{rank}A=k,\quad\operatorname{rank}B=l .
$$

The dimension of the unilateral storage device here is $2d$. Let the positive eigenvalues be arranged in a non-decreasing order, which is denoted as $u,v$. After merging and sorting, we obtain $\mu$. Each block may contain zero eigenvalues, and there are no restrictions on the relative positions of the two eigenvectors.

Defined on $\Lambda^2\mathbb C^d\otimes\Lambda^2\mathbb C^d$

$$
\begin{aligned}
 \Pi&=d^{-2}\sum_{P\in\mathcal P_d}\Lambda^2 P\otimes\Lambda^2 P,& K&=(d/2)\Pi,\\
 G&=\Lambda^2 A\otimes\Lambda^2 B,&
 a&=\operatorname{tr}(KGKG),\qquad b=\operatorname{tr}(KG^2),\\
 T&=\operatorname{tr}(A^4)\operatorname{tr}(B^4),&
 L&=d^{-1}\sum_P(\operatorname{tr} A^2 P)^2(\operatorname{tr} B^2 P)^2 .
 \end{aligned} \tag{AA3}
$$

$\Lambda^j$ denotes the exterior power functor. [Section 255](proof.md#s255) will explain that $\Pi$ is a projection. Here, $a,b$ accounts for the contributions of two columns from each block. In [Section 239](proof.md#s239), the same notation also includes four columns per block. In this paper, $a_{\rm all},b_{\rm all}$ refers to the total amount in that case.

<a name="s252-01"></a>

### Theorem 29.2 (Intersection estimation for any rank)

For the above two blocks, the dimension and rank are not restricted by the range in the table, and there are

$$
\begin{aligned}
 F(A\oplus B)-F(A)-F(B)
 &\le14(L+8a)\\
 &\le14T+168b+112(a-b).
 \end{aligned} \tag{AA4}
$$

If $A,B$ are all diagonal in the computational basis, then two inequalities are equivalent. The advantage of estimating $F(A),F(B)$ separately is that it preserves all the deficit used in the low-rank upper bound. Even if the purity of a block is known, it cannot be directly concluded that its exterior power spectrum overlap holds.

<a name="s254"></a>

## 254. Separating the interaction of two blocks

<a name="s254-00"></a>

Let $r_{PQ}=\operatorname{tr}(APAQ)$, $s_{PQ}=\operatorname{tr}(BPBQ)$ and $z_{PQ}=\operatorname{tr}(APBQ)$ be defined. The first two numbers are real. Set

$$
X=d^{-2}\sum_{P,Q}r_{PQ}^2s_{PQ}^2,\quad
 Y=d^{-2}\sum_{P,Q}|z_{PQ}|^4,\quad
 R=d^{-2}\sum_{P,Q}\big((\Re z_{PQ})^4+(\Im z_{PQ})^4\big).
$$

When computing the Pauli expectation for the coefficient matrix, transposition on the second register introduces at most one overall negative sign. When both first bits of the two registers remain partitioned, each of the four terms appears twice for $r+s,r-s$. When both first bits are exchanged and partitioned, the absolute values of the four terms are each twice for $2|\Re z|,2|\Im z|$. When only one first bit is exchanged and partitioned, the trace is zero. Dividing by $(2d)^2$ yields

$$
F(A\oplus B)=F(A)+F(B)+6X+8R,\qquad R\le Y . \tag{AA7}
$$

Now fix $P$. Take $C=APA,D=BPB$ for $X$ in (AA6), and $C=D=APB$ for $Y$. The upper bound of the sum of the first terms of both is $L$ when divided by $d^2$. The two sums required for the second term are exactly the same.

$$
\begin{aligned}
 d^{-2}\sum_P\langle e_{APA},e_{BPB}\rangle
 &=d^{-2}\sum_P\|e_{APB}\|_2^2\\
 &=d^2\operatorname{tr}(G\Pi G\Pi)=4a.
 \end{aligned} \tag{AA8}
$$

To check the second line abbreviate $A_2=\Lambda^2 A$, and likewise for the other operators. The product in the first sum is

$\operatorname{tr}(A_2P_2A_2Q_2)\operatorname{tr}(B_2P_2B_2Q_2)$, can be directly added to the trace of the tensor product. The conjugate of the second and in the middle is obtained by taking the adjoint and cyclic shift, and the product is

$\operatorname{tr}(A_2P_2B_2Q_2)\operatorname{tr}(B_2P_2A_2Q_2)$. Therefore, after merging, the second $G$ is replaced by $B_2\otimes A_2$. The operator of the two exterior power factors is identity on the image of $\Pi$, as explained in [Section 255](proof.md#s255). Thus, this replacement does not change the result when sandwiched between two $\Pi$.

This gives $X,Y\le L+8a$. Substitute into (AA7) and apply $L\le T+4b$ to obtain (AA4). If the $A,B$ are all diagonal in the computational basis, the Pauli expansion of $A^2,B^2$ contains only commuting diagonal strings. When the displacement of $P$ is set to $h$, the non-zero Pauli coefficients of $APA,BPB$ are all at the same displacement $h$, and the corresponding strings commute with $P$. This latter fact can also be directly seen from $P(APA)P=APA$, hence these strings commute with each other. For $APB$, the displacement remains fixed at $h$. When the coefficients cancel out the phase of $P$, they become real or pure imaginary respectively, i.e., $\overline{z_{PQ}}=\chi(P,Q)z_{PQ}$. This is because the diagonal block is real, and when $P,Q$ has the same displacement, the product of the phase of the matrix elements is squared to be $\chi(P,Q)$. Two $Q,Q'$ with the same displacement satisfy $\chi(Q,Q')=\chi(P,Q)\chi(P,Q')$. Therefore, all non-zero terms in (AA6) have the same sign and $R=Y$. Both two-step estimates converge to the same value. $\square$

<a name="s255"></a>

## 255. Mixed exterior powers and an antisymmetric Bell basis

<a name="s255-00"></a>

Using the standard orthonormal exterior-power basis, $e_i\wedge e_j$ corresponds to $(e_i\otimes e_j-e_j\otimes e_i)/\sqrt2$ and $i<j$. For each Hermitian Pauli string $Q$ with $Q^{\mathsf T}=-Q$, put $b_Q=\operatorname{vec}(Q)/\sqrt d$. The vectors are arranged in matrix form with two indices. These vectors form a set of standard orthonormal bases for $\Lambda^2\mathbb C^d$. Because $P\otimes P$ transforms $Q$ into $PQP^{\mathsf T}$, and the eigenvalues of each $b_Q$ are $\chi(P,Q)$ multiplied by the transpose sign determined solely by $P$. The orthogonality of character exchange yields

$$
\Pi=\sum_{Q^{\mathsf T}=-Q}|b_Q\otimes b_Q\rangle\langle b_Q\otimes b_Q| .
$$

This not only proves the projection property, but also completes the exchange identities used in (AA8).

$\Lambda^4(\mathbb C^d\oplus\mathbb C^d)$ is decomposed according to the number of vectors in the selected two blocks. In [Section 239](proof.md#s239), the operator $K_{\rm all}$ acting on the entire $2d$-dimensional register is a $2d/4$ multiplied by a fourth power of the Pauli average. Its restriction on $(2,2)$ is precisely $K$ of (AA3). Indeed, the two vectors of the first block are written first. The first part $I,Z$ remains unchanged; $X,Y$ involves swapping two pairs, and both the wedge reordering signs and the phase product of $Y$ are positive. The exchange is identity on the image of $\Pi$. For odd assignments $(3,1),(1,3)$, $I,Z$ cancels out, and $X,Y$ also cancels out. The remaining direct sum composed of $(4,0),(0,4)$ is uncoupled from $(2,2)$.

Take the eigenframe of $A,B$ as $U,V$, and the eigenvalues are in order $u,v$. Consider the skew-symmetric matrices

$U^\dagger Q\bar U,\ V^\dagger Q\bar V$’s strictly upper triangular part is arranged as column vectors according to the index $p_Q,q_Q$. Here, $\int$ denotes the sum of antisymmetric Pauli strings, with each term weighted by $2/d$, and the total mass is not required to be one. Since each Bell vector carries a factor $\sqrt{2/d}$ in the exterior-power basis, compression $K$ yields

$$
M=\int (p_Qp_Q^\dagger)\otimes(q_Qq_Q^\dagger),\qquad
 \int p_Qp_Q^\dagger=I_{\binom k2},\qquad
 \int q_Qq_Q^\dagger=I_{\binom l2}. \tag{AA9}
$$

Let $X_u=\operatorname{diag}_{i<j}(u_i u_j)$, $X_v$ be similar, and $J=X_u\otimes X_v$. Then $a=\operatorname{tr}(MJMJ)$, $b=\operatorname{tr}(MJ^2)$. For any $j$-order principal block corresponding to $p_Q$, the sum of the modulus squares in the strict upper triangular part is at most $\lfloor j/2\rfloor$, because it is antisymmetric and has an even rank. The sum of the modulus squares for each specified row is at most 1. $q_Q$ also satisfies the same estimate.

If $l\le3$, then $0\preceq M\preceq I$ follows immediately from (AA9). Therefore

$a\le\operatorname{tr}(MJ I J)=b$. The following two sections discuss the excess in $l=4$.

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

<a name="s239"></a>

## 239. Separating spectral overlap from determinant estimates

<a name="s239-00"></a>

Fix one side. Let the local dimension be $d$, and the frame be the isometric matrix $V:\mathbb C^r\to\mathbb C^d$, $N=V\operatorname{diag}(\mu)V^\dagger$. Based on local Clifford invariance, it can be discussed directly in terms of computational bases. Let $B$ be the set of coordinates for accommodating the frame image. A four-element set is called planar when its XOR is zero, and its direction corresponds to a corresponding two-dimensional linear space. $e_A$ denotes the increasing-order normalized outer product. Define

$$
w_L=\sum_{\substack{A\subset B\\A\text{  is a plane with direction  }L\text{  plane }}}e_A,\qquad
 K_B=\sum_L w_Lw_L^\dagger,\qquad Y=\Lambda^4 N,
$$

Here, $\Lambda^k$ is the $k$ exterior power, and all matrices acting on $B$ can be supplemented with zeros externally. Let

$$
M=(\Lambda^4 V)^\dagger K_B\Lambda^4 V,\quad m_A=M_{AA},\quad
 a=\operatorname{tr}(K_B Y K_B Y),\quad b=\operatorname{tr}(K_B Y^2)=\sum_A m_A\prod_{i\in A}t_i .\tag{Z3}
$$

The subscript $m_A$ now denotes a set of columns. By the pairing reduction [R221](references.md#r221) of version two of Sierant’s preprint, proposition 2 [R222](references.md#r222), and appendices B and C [R254](references.md#r254), $K_B$ is a compression of $(d/4)\Pi_{\rm F}$. Consider $N$ as a coefficient matrix, then

$$
F(N)+\mathcal D(N)=\mathcal I_r+96a+72b,\qquad \mathcal D(N)\ge0 .
$$

The expression for non-negative deficit is provided in [Section 202](proof.md#s202) (W3). By the paired Cauchy–Schwarz inequality, the original purity is at most the geometric mean of the purities on both sides. A complex conjugate appears on the second side, and this complex conjugate preserves Cliffordness and the supporting conditions of this paper. Hence, they are proved separately.

$$
b\le C_8(t),\qquad a-b\le14D_8 \tag{Z4}
$$

That is sufficient, and the term "deficit" is retained. For the standard ordering frame, fourteen planes form seven pairs in complementarity, $M$ is a second-order whole block on each pair, and the rest is zero. When both expressions are equal, the deficit is zero. The rank-8 (Z2) and equalization classification are directly applied using Lemma 26.3 in [Section 216](proof.md#s216) and [Sections 223](proof.md#s223)–225.

<a name="s239-01"></a>

### Structure of the proof

[Sections 240](proof.md#s240) through 244 prove the first inequality of (Z4) for all complex frames on four qubits and give a more general criterion for a sign representation. [Sections 245](proof.md#s245) and 246 treat sparse supports. [Sections 247](proof.md#s247) and 248 prove the second inequality for sparse complex supports and for real matrices, respectively. [Section 249](proof.md#s249) discusses extensions and a counterexample to a further moment relaxation.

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

<a name="s240"></a>

## 240. Simultaneous sign representations for fourth-order weights

<a name="s240-00"></a>

Let $\mathcal H$ be the entire eight-point affine three-space in $B$. Introduce the condition

$$
|A\cap H|\ \text{ is even }\qquad
 (A\subset B\text{  is a plane },\ H\in\mathcal H). \tag{Z5}
$$

This is equivalent to no plane intersecting such a $H$ at exactly one point. The entire $\mathbb F_2^4$ satisfies (Z5), because the three-space within it is a hyperplane.

Consider the fermionic Fock space $\mathcal F_B=\bigoplus_{j=0}^{|B|}\Lambda^j\mathbb C^B$ with standard basis $|T\rangle$, $T\subset B$. For a unit vector $v$ let $a_v^\dagger$ be exterior multiplication and $a_v$ its adjoint, with $n_v=a_v^\dagger a_v$ and $Z_v=I-2n_v$. Then $n_v$ is the occupation projection and $Z_v$ has spectrum in $\{\pm1\}$. These observables commute for orthogonal directions.

<a name="s240-01"></a>

### Theorem 28.2 (Sufficient and necessary conditions for a unified representation)

Condition (Z5) is equivalent to the existence of a density operator $\rho$ independent of the frame, such that any orthogonal basis $v_i$ satisfies it

$$
\begin{aligned}
 \operatorname{tr}\left(\rho\prod_{i\in I}Z_{v_i}\right)&=0 &&(1\le |I|\le3),\\
 \operatorname{tr}\left(\rho\prod_{i\in I}Z_{v_i}\right)&=
 \left\langle\bigwedge_{i\in I}v_i,K_B\bigwedge_{i\in I}v_i\right\rangle
 &&(|I|=4).
 \end{aligned} \tag{Z6}
$$

In particular, every frame’s $m_A$ is also the fourth-order moment of a set of pairwise independent symbols with zero mean. The necessity applies only to the requirement of using a single Fock space density operator.

<a name="s240-02"></a>

### Necessity

The fourth moment of each coordinate plane is 1, so the image of $\rho$ supports all sets that satisfy $|T\cap A|$ being even. If (Z5) fails, take the corresponding $H$, which splits into two parallel planes $P,Q$. Two allowed sets cannot differ by exactly $H$, because flipping $H$ will change the parity of $A$.

Write $P,Q$ as $p_j,q_j$ incrementally, and take the four columns $v_j=(e_{p_j}+e^{i\theta_j}e_{q_j})/\sqrt2$. Take the Fourier coefficients of the frequencies at both ends of (Z6) as $(1,1,1,1)$. Only the cross terms of $P,Q$ contribute on the right side, with coefficients $1/16$. The term with $Z_{v_j}$ and that phase on the left side replaces $p_j$ with $q_j$. The four terms combined exactly reverse $H$, so the coefficients are zero, creating a contradiction. $\square$

<a name="s241"></a>

## 241. Occupation phases and interference between parallel planes

<a name="s241-00"></a>

$\rho$ required for the sufficiency of the following construction. The set addition uses symmetric difference. Let $\mathcal C$ be a binary linear code consisting of all subsets that are even intersections with each plane, and $\mathcal D_0$ is generated by the characteristic vectors in $\mathcal H$. (Z5) explains $\mathcal D_0\subseteq\mathcal C$. $\mathcal C$ includes the restrictions of all affine functions on $B$. Therefore, when $T\in\mathcal C$ is uniformly taken, $(-1)^{|T\cap I|}$ has a mean value of zero on the sets of one to three points, and a mean value of the planar indicator on the set of four points. For each $H$, $T|_H$ is uniformly distributed among its sixteen affine functions. Indeed, the intersection with all planar pairs implies that the second-order additive difference is zero. After subtracting the constant term, it becomes a linear function. Each affine function can also be extended to the ambient space.

<a name="s241-01"></a>

### Minimum weight

$\mathcal D_0$ has at least eight non-zero entries, and when equalized, it constitutes an affine three-space. The sum of all binary polynomials of degree at most two over each generator is zero, and the same property holds for any codeword $U$. In $U$, the constant 1 and the coordinate functions are arranged as rows of a matrix, and the row spaces are orthogonal to each other. If the rank of the matrix is $s$, then

$$
s\le |U|/2,\qquad |U|\le 2^{s-1}.
$$

The last equality holds because the affine span of these points has dimension $s-1$. Since $|U|$ is even, the possibilities $2,4,6$ are excluded. Eight points fill the entire three-dimensional span.

<a name="s241-02"></a>

### Phase compatibility

Defined according to the original binary numerical order

$$
\beta(S,T)=\sum_{\substack{s\in S,\ t\in T\\s>t}}1\pmod2 .
$$

Connect the three spaces that intersect in $\mathcal H$. Two distinct yet intersecting three spaces must intersect at four points, since when they intersect at one or two points, a plane that intersects the other only at one point can be found within one of them. For any two three spaces within the same connected component, their directional intersection is at least two-dimensional. Therefore, take the shortest path. The two intersecting planes given by two consecutive edges do not intersect in the middle three-space, otherwise there would be a shorter path. Thus, they are parallel, and by traversing along the path, a common two-dimensional direction can be obtained.

Thus, for any $H,H'$ in the same component, there is a $\beta(H,H')=0$. Classified by non-zero differences $z=s+t$, the available $s$ form $H\cap(z+H')$. If non-empty, the dimension is at least two. $s>t$ only requires that $s$ has 1 in the highest non-zero position of $z$, and the number of satisfying cases is even. The support of different components are disjoint, so their generating spaces form a direct sum, and the components are $\beta$ symmetric.

For each component, take a basis of the generating space, and combine them to form $d_1,\ldots,d_l$. In each $\mathcal D_0$ coset of $\mathcal C$, select one representative corresponding to $T_0$. For $T=T_0+\sum u_i d_i$, set

$$
\epsilon(T)=(-1)^{\,\sum_i u_i\beta(d_i,T_0)+\sum_{i<j}u_i u_j\beta(d_i,d_j)}.
$$

On $\mathcal D_0$, $\beta$ is symmetric and the diagonal elements are zero. The pairs of basis vectors within the same component are zero, and any $H$ expansion also has coefficients only in the same component. Therefore, taking the direct difference yields

$$
\epsilon(T+H)\epsilon(T)=(-1)^{\beta(H,T)} .\tag{Z7}
$$

<a name="s241-03"></a>

### Density operator

In each representation, take the superposition of the above symbols in the modular amplitude band, and let

$$
\rho=\frac1{|\mathcal C|}\sum_{T,T'\in\mathcal C:\,T+T'\in\mathcal D_0}
 \epsilon(T)\epsilon(T')\,|T\rangle\langle T'| .
$$

It is the sum of the rank-1 positive operators of the conjugacy classes, and its trace is 1. The diagonal part is computed using Cauchy–Binet in [Section 228](proof.md#s228): it yields zero at orders 1 to 3, and at order 4, it gives only the sum of squares of the modular forms of the plane subforms. Specifically, when the row set is $T$, the expectation value occupied by the sign product is

$\det(V_I^\dagger (I-2P_T)V_I)$, then expand it as a row determinant and average it on $T$.

Consider the off-diagonal part. The product of $k$ orthogonal directions' occupied projections moves at most $k$ particles, so at $k\le4$ only $16\prod_{i\in I}n_{v_i}$ in the fourth order may contribute. Let $T,T'$ be the contribution. Then there must be $T+T'=H$, $T=P\cup R,\ T'=Q\cup R$, where $P,Q$ is the complementary plane within $H$, and $R$ lies outside $H$. Here, the conservation of total occupation number, the minimum weight, and the affine property of $T|_H$ are used. Denote $\Delta_P=\det V_{P,I}$. Write the product of projections in four orthogonal directions as the product of the four wedge multiplication operators multiplied by its adjoint, resulting in

$$
\langle T|\prod_{i\in I} n_{v_i}|T'\rangle
 =(-1)^{\beta(P,R)+\beta(Q,R)}\Delta_P\overline{\Delta_Q}.
$$

The common observer coordinate can only be $R$. Also $\beta(H,P)=0$, because under the increasing sequence $0,\ldots,7$ in $H$, the plane remains a plane, and the sum of the four sequences is even. This sequence labeling is affine. Row elimination of the direction basis with the highest bit first reveals this. Therefore, (Z7) exactly cancels out the wedge reordering sign. The probability of each ordered plane pair occurring is $\Pr(T|_H=P)=1/16$, which cancels out 16 in the expansion. Different parallel planes always have a unique intersection $H$. The total contribution sums up to

$$
\sum_L\left|\sum_{P\parallel L}\Delta_P\right|^2,
$$

This is exactly the right-hand side of (Z6). $\square$

For $B=\mathbb F_2^4$, $\mathcal C=\mathcal D_0$ consists of the empty set, the universal set, and thirty affine hyperplanes, with all phases taken as positive. Appendices Z1 and Z2 are dedicated to examining this model.

<a name="s242"></a>

## 242. Odd-set inequalities with two columns fixed

<a name="s242-00"></a>

If (Z5) holds, fix two columns $x,y$, and take another column $m$ to form the set $S$. Then

$$
\sum_{\{i,j\}\subset S} m_{\{x,y,i,j\}}\le\lfloor m/2\rfloor .\tag{Z8}
$$

This formula includes all cross terms of parallel planes. The symbol $\sigma_i$ is measured simultaneously by (Z6), let

$L=\sum_{i<j,\ i,j\in S}\sigma_i\sigma_j$. Its mean value is zero, and it is composed of

$2L=(\sum_{i\in S}\sigma_i)^2-m$ There is $L\ge-\lfloor m/2\rfloor$. Since $\sigma_x\sigma_y$ the mean is also zero,

$$
\mathbb E(\sigma_x\sigma_y L)
 =-2\mathbb E\big[\mathbf1_{\{\sigma_x\sigma_y=-1\}} L\big]\le\lfloor m/2\rfloor .
$$

The equality requirement requires that the sign and the absolute value of the symbol at this event almost certainly take the minimum allowed by parity, and this condition is sufficient. Within the complete sixteen-point set, this can be achieved for every constant in $0\le m\le14$. Select $x,y$ as two computational labels differing by $h$, and then take a sufficient number of complete translations for $\{z,z+h\}$. When odd, add a single point. For general $B$, only an upper bound is asserted.

(Z8) and non-negativity provide the matching polyhedron constraints between the two fixed columns and all other columns. In particular, $m=5$ corresponds to [Section 229](proof.md#s229) (Y7). If $B$ does not contain an affine three-space, this proof reduces to a symbol average that does not require non-diagonal phases. If such a space is present, the diagonal formula in [Section 228](proof.md#s228) typically omits terms.

<a name="s243"></a>

## 243. A spectral shift from seven to nine columns

<a name="s243-00"></a>

Let the four elements of the weight come from a set of orthogonal columns. Use the three-element boundary and six-column constraints from Sierant Appendix C [R223](references.md#r223). Assume that each seven-column frame satisfies the $m=5$ case of (Z8). On the seven columns, the 210 rational-coefficient comparisons in [Section 131](proof.md#s131) provide an upper bound for the ordered computational basis. All the rows and certificates used in this step are reproduced in this section and Procedure Q4.

Expand for eight columns $t_i=(t_i-t_7)+t_7$. The terms containing $t_7$ at the first, second, third, and fourth orders are grouped according to the remaining indicators. The required upper bounds for triple, pair, singleton and total masses are respectively $1,3,7,14$. The standard frame attains equality. Its triple masses are one, and summing over extensions gives the other three values. For terms without common factors, there are only seven columns left, hence $b\le C_8(t)$ is obtained.

For nine columns, three additional boundaries are required. Let $W$ represent the nine column labels, and $x,y\in W$ be distinct.

$$
\sum_{A\subset W:\, A\supset\{x,y\}}m_A\le3,\qquad
 \sum_{A\subset W:\, x\in A}m_A\le7,\qquad
 \sum_{A\subset W}m_A\le14. \tag{Z9}
$$

All $A$ remain four-element sets. The first one is given by the $m=7$ case of (Z8). Expanded according to $t_i=(t_i-t_8)+t_8$, the zero-order terms use the eight-column conclusion. The remaining terms involve only triple, pair, singleton and total masses, with all fixed indices being less than 8. The upper bounds are also sequentially $1,3,7,14$. The standard nine labels contain fourteen planes, all contained in the initial affine eight-set. Hence all these upper bounds for indices below eight are attained simultaneously. Hence, there is also $b\le C_8(t)$. Here, it is necessary to prove the single point and total weight constraints for nine columns. Simply summing using binary bounds is insufficient.

<a name="s244"></a>

## 244. Spectral overlap on four qubits

<a name="s244-01"></a>

### Theorem 28.3

Let $N$ be an arbitrary complex Hermitian semidefinite matrix with rank at most nine on four qubits. Square its eigenvalues in decreasing order, and fill in zeros as necessary, denoted as $t$.

$$
\operatorname{tr}\big(K_{\mathbb F_2^4}\Lambda^4(N^2)\big)\le C_8(t). \tag{Z10}
$$

The diagonal matrix of standard ordering takes a fixed value. This conclusion also applies to supports contained in an affine four-space in any environment.

<a name="s244-02"></a>

### Proof

Using (Z5) and (Z8), simply add the last two equations of (Z9). Complete the frame into a full sixteen-column unitary matrix. In any three columns of the complete frame, the edge is exactly 1, as all directions in the single contraction identity are preserved. Here, we use $K$ over all dimensions. When two columns are fixed, there are fourteen third columns. Each four-element set is counted twice, hence the value is 7. The single-row edge is $15\cdot7/3=35$, and the total weight is $16\cdot35/4=140$.

Fix $x\in W$. The remaining fifteen columns are divided into eight columns of $U=W\setminus\{x\}$ and seven columns of $T=W^c$. The total weight containing $x$ and $U,T$ at the remaining three positions is $8\cdot7/2=28$. This is the sum of the triple marginal bound $\{x,u,t\}$ of $u\in U,t\in T$, with each mixed term counted twice. Therefore

$$
\sum_{A\subset W:\,x\in A}m_A+
 \sum_{\substack{A\ni x\\ A\setminus\{x\}\subset T}}m_A=7.
$$

The first term is at most 7. Then use the inclusion-exclusion principle to avoid $T$.

$$
\sum_{A\subset W}m_A
 =140-7\cdot35+\binom72\,7-\binom73+\sum_{A\subset T}m_A
 =7+\sum_{A\subset T}m_A\le14.
$$

The final step uses the sum of the seven columns' total weights, which can be obtained by summing all the specified pairs in (Z8) and then dividing by 6. [Section 243](proof.md#s243) completes the proof. $\square$

In particular, for the general complex frame on four qubits, (Z4) no longer requires separate estimation of the excess $b$. The complete purity conjecture still requires control of $a-b$ or its combination with other remaining excesses.

<a name="s245"></a>

## 245. Nine points with no affine three-space

<a name="s245-00"></a>

If $B$ does not contain an affine three-space, then (Z5) automatically holds, and $K_B$ selects only planar coordinates. For any number of environment labels, this section proves that (Z9) leaves two equations remaining.

<a name="s245-01"></a>

### Two counts

In a binary affine space, any nine points contain at most fourteen planes, and the planes passing through any given point contain at most seven. The first step is to take an affine linear function that is non-constant at the nine points and divide them. Let $k$ points lie on the smaller side, and $1\le k\le4$ points. The upper bound on the number of planes when there are at most eight points is arranged according to the number of points $0,\ldots,8$.

$$
f=(0,0,0,0,1,1,3,7,14).
$$

Indeed, the remaining points of each pair are paired according to the difference vector, and the planes containing each pair contain at most $\lfloor(n-2)/2\rfloor$ pieces. Summing over all pairs and dividing by 6, then taking the floor value, yields the listed bound. Two points are taken from each side of the plane. Therefore, the upper bound for the total number of nine points is

$$
f(k)+f(9-k)+\binom k2\left\lfloor\frac{9-k}2\right\rfloor
$$

the corresponding values, in order: $14,10,12,14$.

To prove the single-point bound, move the specified point to 0. Among the remaining eight non-zero points, find a triple set whose XOR is zero. Each point can participate in at most three such triples, hence at most eight in total. Assume there are exactly eight. Then for each point $x$, six of the remaining seven points form three pairs with a difference of $x$, leaving only one point $y$. The XOR of all eight points is $x+x+x+x+y=y$. Hence the omitted point in every $x$ must be the same $y$. Taking $x=y$ gives a contradiction.

<a name="s245-02"></a>

### Transfer to the complex frame

For the $k$-dimensional subspace $L$, the coordinate squares of the unit volume wedge extract the $k$-point set $S_L$. By Cauchy–Binet, $\Pr(A\subset S_L)=\det(P_L)_{A,A}$, thus the expectation of the number of planes in $S_L$ $c(S_L)$ equals the sum of all four-term weights on the frame of $L$. The diagonality of $K_B$ is utilized here. The general bound for the total weight of nine columns is directly established.

Let $L$ be a nine-column space. By removing the specified column $x$, we obtain $L'$. The required single point is the difference between two expectations. Below, we present a step-by-step proof of the Lyons projection determinant measure stochastic domination for [R255](references.md#r255) here. For any family of eight points $\mathcal A$, let $\mathcal A^+$ denote a nine-point family that contains one of its members. The volume wedge satisfies $\omega_{L'}=a_x\omega_L$, allowing overall phase. Let $P_{\mathcal A}$ denote the coordinate projection, then

$$
\Pr(S_{L'}\in\mathcal A)
 =\|P_{\mathcal A}a_x P_{\mathcal A^+}\omega_L\|^2
 \le\Pr(S_L\in\mathcal A^+).
$$

Let $\mathcal A$ be an eight-point set with at most $j$ planes. By the preceding count at one point, each nine-point set in $\mathcal A^+$ has at most $j+7$ planes. Hence, $c(S_L)$ is at most $c(S_{L'})+7$ in random order. Taking expectations yields the second formula of (Z9). $\square$

<a name="s246"></a>

## 246. Complex frames supported on eleven labels

<a name="s246-00"></a>

Now let $|B|\le11$ and it contains a three-dimensional space $H$. It must be unique, since the intersection of different three-dimensional spaces is at most four points. Write $R=B\setminus H$. Translate $H$ into a linear space, and consider the non-zero image of $R$ in the quotient space.

- If $R$ is empty or all external points belong to the same coset, then $B$ exists in at most four-dimensional affine space. [Section 244](proof.md#s244) applies directly. This includes the remaining three points in [Section 233](proof.md#s233) belonging to the same coset and the external projection having full rank three.

- If three points occupy two subgroups, the individual points do not lie on any plane. If two points belong to different subgroups, neither of them lies on any plane. The above statement still applies after removing these points.

- If three points belong to three cosets, it is impossible for there to be a plane that contains exactly two external points. If the XOR of the three quotient images is non-zero, all external points can be removed. If the XOR is zero, there is an additional plane $A$ containing all three external points and one internal point.

Here, irrelevant labels are removed, and only $b$ is retained. If the projection of the valid coordinates is $P$, then the support of $K_B$ lies within its fourth exterior power, so $N^2$ can be replaced by $PN^2P$. Each eigenvalue arranged in a non-increasing order does not exceed the corresponding $t_i$ originally. Using [Section 243](proof.md#s243) on an affine support of at most eight dimensions is sufficient, and a fixed zero position can also be added. $C_8$ Monotonic with each coordinate, thus the required upper bound is obtained.

<a name="s246-01"></a>

### The only additional plane

The remainder is denoted as $K_B=K_H+e_Ae_A^\dagger$. The operator is zeroed out in the other coordinates. The seven-column (Z8) has been proved in [Sections 231](proof.md#s231)–233. Two columns in the nine-column structure are designated as $X$, and the remaining seven columns are denoted as $S$. $W=[X,S]$ is completed as a basis. A third-order columnar matrix sampling is performed on the three external coordinate rows, and $i,j$ represents the number of elements falling into $X,S$, with a probability of $\pi_{ij}$. For $G=W^\dagger P_H W$, it is the same as (Y10).

$$
\sum\pi_{ij}u^iv^j=\det\big(G+(I-G)\operatorname{diag}(uI_2,vI_7)\big).
$$

The pair sum in the core is at most

$$
\sum_{j=0}^7\lfloor(7-j)/2\rfloor\,\pi_{0j}.\tag{Z11}
$$

Specifically, if $P_H X$ is reduced in rank, the left side becomes zero. Otherwise, take the Schur complement of $X$ with respect to $G$, and diagonalize it in seven columns. All eigenvalues belong to $[0,1]$, and there are at most six non-zero ones. The seven columns projected onto $H$ and after removing the $P_H X$ direction are orthogonal, and the square of their length is the eigenvalue. Each non-zero direction is retained with its corresponding eigenvalue as a probability, and the product of the two eigenvalues in the outer product modulus square is given by the retained probability. In the retained directions, use (Z8), and then multiply by $\det G_{XX}$. Substituting $u=0$ into the generating function and expanding in blocks yields exactly (Z11). There is no need to introduce seven unit vectors within the six-dimensional orthogonal complement.

The contribution of the additional plane is at most

$$
\det(P_W)_{A,A}\le\det(P_W)_{R,R}=\Pr(i+j=3)=p .
$$

The first term relaxes the column condition, and the second term uses a probability inclusion. At $i+j=3$, (Z11) has a coefficient of at most 2, and the rest are at most 3. The sum of the two parts is at most 3, yielding the first equation of (Z9).

<a name="s246-02"></a>

### Total weight and singleton sums

The projection of the nine-dimensional column space is denoted as $P_W$. Let $s=8-\operatorname{tr}(P_HP_W)\ge0$ be the compression of the three external coordinates. The eigenvalues of $P_RP_WP_R|_R$ belong to $[0,1]$, and their sum is $1+s$. One of them is 1, because the nine-dimensional space and the three-dimensional space share at least one dimension in the eleven-dimensional space. Therefore

$$
p\le s^2/4\le s/2 .
$$

Diagonalize $P_HP_WP_H|_H$. For any four eigenvalues $\ell_i$, use

$1-\prod\ell_i\ge\frac14\sum(1-\ell_i)$. In $H$, each single point in the complete eight-frame consists of 7, so the core part is at most $14-7s/4$. Even after adding $p$, it remains at most 14.

Fix a column $x$, and denote it as $t=\|P_H x\|^2$. At $t=0$, there is only an additional plane, and the single-point boundary is obvious. Otherwise, let $h=P_H x/\sqrt t$, $L=H\ominus\mathbb C h$. Here, $H$ is also used as its coordinate space. The core part is at most

$$
t(7-s'),\qquad s'=7-\operatorname{tr}(P_LP_W)\ge0 .
$$

The framework operator after projecting the remaining eight columns onto $L$ is $P_LP_WP_L|_L$. After diagonalization, using the three-factor version $1-\prod\ell_i\ge\frac13\sum(1-\ell_i)$, and with $h$ in $H$ specified as a binary sum in another direction equal to 3, this equation is obtained. From $\langle h,P_W h\rangle\ge t$, $s\le s'+1-t$ can be determined. If $t\ge1/2$, then

$$
t(7-s')+p\le7t+(1/2-t)s'+(1-t)/2\le7.
$$

If $t<1/2$, simply use $7t+1<7$. Thus, (Z9) holds entirely, and [Section 243](proof.md#s243) completes the spectral overlap proof for complex sparse cases. $\square$

<a name="s247"></a>

## 247. Disjoint affine three-spaces and determinants

<a name="s247-01"></a>

### Proposition 28.4

If all distinct affine three-spaces in $B$ are disjoint, then any complex $N$ of rank eight or nine exists.

$$
a-b\ \le\ 14\sum_{H,H'\in\mathcal H}|\det N_{H,H'}|\ \le\ 14D_8 . \tag{Z12}
$$

The sum is taken over ordered pairs, including $H=H'$. If $\mathcal H$ is empty, the upper bound of the first term is zero. If it contains only one $H$, with a midpoint of $14\det N_{H,H}$, it includes the octic correction from [Section 230](proof.md#s230).

<a name="s247-02"></a>

### Proof

The union of different parallel planes must form a three-dimensional space. Therefore, under the condition that no two intersect, let $I_H$ be the projection of $\Lambda^4\mathbb C^H$, and $S_H=K_H-I_H$.

$$
K_B=\sum_H K_H+\sum_{A\text{  in no  }H\text{  plane within }}e_Ae_A^\dagger,\qquad
 K_B-I\preceq\sum_H S_H .
$$

Tested with $Y K_B Y$. For additional planes, $Y e_A$ reduces to a decomposable quartic form or zero within $H$. $K_H$ yields a quadratic form on unit decomposable quartic forms of at most 1, as shown by the ternary boundary. Therefore, all additional terms are non-positive.

For $H,H'$, let $L=N_{H,H'}=U\Sigma V^\dagger$ be the singular value decomposition, and $X=\Lambda^4\Sigma$. Using $P,Q$, $K_H,K_{H'}$ is transformed into a basis via the fourth exterior power of $U,V$. The sum of ordered and reversed terms is

$$
2\operatorname{tr}(P X Q X)-\operatorname{tr}((P+Q)X^2).
$$

According to $\|X^{1/2}(P-Q)X^{1/2}\|_{\rm HS}^2\ge0$, the value of this expression is at most

$$
\big[\operatorname{tr}(PXPX)-\operatorname{tr}(PX^2)\big]+\big[\operatorname{tr}(QXQX)-\operatorname{tr}(QX^2)\big]
 \le28|\det L|,
$$

Here, even if the two items are identical, they are counted separately. In the final step, the Kang full-dimensional determinant is applied to each of the two eight-dimensional frames [R210](references.md#r210). [Section 222](proof.md#s222) reproduces the derivation using the scalar lemma in [Section 138](proof.md#s138). For singular cases, continuity is used. Summing all ordered terms and dividing by two yields the first equation.

To prove the second equation, let $V_H$ denote the eight rows of the original frame in $H$, and $c_H=\sqrt{\det(V_H V_H^\dagger)}$. By the operator norm of the eighth power,

$$
|\det N_{H,H'}|\le c_H c_{H'}D_8.
$$

Set $t_H=\operatorname{tr}(V_H^\dagger V_H)$, then $\sum t_H\le9$, $c_H\le(t_H/8)^4$. If each $t_H\le7$, then $\sum c_H\le9\cdot7^3/8^4<1$.

Otherwise, choose $H_0$ so that $t_{H_0}=8-\delta$, $0\le\delta<1$. Take an eight-dimensional subspace $E$ in the parameter space, which contains the image of $V_{H_0}^\dagger$. Then $\sum_{H\ne H_0}\operatorname{tr}(P_E V_H^\dagger V_H)\le\delta$. The codimension of $E$ is at most one. For all the remaining $H$, the sum of the seven smallest eigenvalues of $V_H V_H^\dagger$ is at most $\delta_H=\operatorname{tr}(P_E V_H^\dagger V_H)$. This can be derived from the minimal trace theorem. In nine dimensions, $V_H^\dagger V_H$ contains one more zero than an eight-order matrix. The largest eigenvalue is at most 1, hence

$$
\sum c_H\le(1-\delta/8)^4+\sum_{H\ne H_0}(\delta_H/7)^{7/2}
 \le 1-\delta/8+(\delta/7)^{7/2}\le1.
$$

This gives (Z12). For at most eleven points there is at most one $H$. Together with [Sections 245](proof.md#s245)–246 this proves the first part of Theorem 28.1. $\square$

<a name="s248"></a>

## 248. Decomposable eight-forms in dimension nine

<a name="s248-01"></a>

### Proposition 28.5

In any ambient dimension, a real symmetric positive semidefinite rank eight or nine $N$ satisfies $a-b\le14D_8$.

<a name="s248-02"></a>

### Proof

Take the real orthonormal feature frame $V$. In the real exterior power space, define a symmetric operator $J_\theta$ for the octuple form $\theta$.

$$
\langle u,J_\theta v\rangle=\langle u\wedge v,\theta\rangle,\qquad u,v\in\Lambda^4.
$$

Using the $\Theta=\sum_H e_H$ of the entire ambient space, here taking all affine three-spaces, in increasing order. The decompositions in [Sections 134](proof.md#s134) and 140 provide

$$
K-I=\sum_H(K_H-I_H)\preceq J_\Theta .
$$

Indeed, each nonplanar four-set spans a unique affine three-space. Each pair of distinct parallel planes also spans a unique affine three-space. In this space, the complementary planes are arranged with signs positive; $K_H$ is twice the orthogonal projection of the complementary plane pair and the formed space, hence $K_H\preceq I_H+J_{e_H}$. Derived from frame

$$
0\preceq M\preceq I+J_\theta,\qquad \theta=(\Lambda^8 V)^{\mathsf T}\Theta .\tag{Z13}
$$

For $r=8,9$ every eight-form is decomposable. In dimension nine its Hodge dual is a one-form. For nonzero $\theta$, orient its eight-dimensional support so that $J_\theta$ on its fourth exterior power equals $\|\theta\|$ times the Hodge star. It vanishes on the orthogonal complement. Since the star has both signs as eigenvalues, (Z13) implies $\|\theta\|\le1$.

Let $X=\Lambda^4\operatorname{diag}(\mu)$. The wedge pairing directly yields

$$
XJ_\theta X=J_\eta,\qquad \eta=(\Lambda^8\operatorname{diag}(\mu))\theta,\qquad
 \|\eta\|\le D_8 .
$$

If $\eta\ne0$, and take its support in the eight-dimensional space $E$, then $J_\eta\preceq D_8 P_{\Lambda^4 E}$. Test with $XMX$ (Z13).

$$
a-b\le\operatorname{tr}(M J_\eta)
 \le D_8\operatorname{tr}(M P_{\Lambda^4 E})\le14D_8.
$$

The last step uses only eight columns of total weight bounds. If $\eta=0$ is directly valid. $\square$

If the reduced density matrix is symmetric with respect to the chosen basis, its positive square root $N$ is also symmetric. Combined with Theorem 28.3, this yields the second statement of Theorem 28.1, completing the main theorem. Realness is used in the transpose congruence in (Z13). For general complex matrices, a conjugate transpose is required. This argument cannot be applied directly.

<a name="s249"></a>

## 249. Support extensions and limits of moment methods

<a name="s249-01"></a>

### Any number of separated three-spaces

At rank eight assume (Z5) and that distinct affine three-spaces in the support are disjoint. [Sections 242](proof.md#s242), 243 and 247 then imply (Z4) with no restriction on the number of labels. The conclusion also holds at rank nine if each plane either lies inside one of these three-spaces or avoids all of them.

To prove the latter statement, divide $B$ into individual $H$ blocks and the residual set $R$. $K_B$ is the sum of the operators in each block, and on the residual set, there are only planar diagonal terms. For the coordinate square distribution of the unit volume wedge of nine columns, let $k_J$ be the number of labels falling into block $J$. The compressed $P_J P_W P_J$ on a block, if it has eigenvalues $\ell_i$, then $k_J$ and the total number with independent retention at each direction and retention probability $\ell_i$ follow the same distribution. Both their generating functions are $\prod_i(1-\ell_i+z\ell_i)$, which is a direct result of determinant permutation and Cauchy–Binet methods. The total weight of the block is the expectation of the total weight of the retained sub-frame, since each term involves four eigenvalues. For any $k$ column within $H$, the sum over (Z8) yields the maximum total weight, which is $f(k)$ in [Section 245](proof.md#s245). When $k=5,6$, five or six boundary columns $1,3$ are used separately to avoid direct rounding of real weight values. In $R$, the coordinates and counts from [Section 245](proof.md#s245) are directly used. Let $f(9)=14$. Therefore, the total weight of nine columns is at most $\mathbb E\sum_J f(k_J)\le14$, where the last step holds for every partition with a total of nine. Only the edge distribution of the block counts is used here.

Fix the specified column $x$, project it within each block and normalize it to $h$. Blocks where the projection is zero can be omitted. The contribution within a block is at most $\|P_Jx\|^2$ times the upper bound of the single point for at most nine columns in that block. This is because after projecting the remaining columns into the orthogonal complement of $h$ within the block, the framework operator is a contraction of rank at most eight. Increasing all its positive eigenvalues to 1 would only increase the terms. Complete to eight columns in $H$ to obtain the singleton bound seven. Apply [Section 245](proof.md#s245) in $R$, padding with zeros for fewer than nine columns or using the triple marginal directly. The sum is still at most seven. The pair bound follows from (Z8), proving (Z9).

<a name="s249-02"></a>

### Sixteen-point embedding of the preservation plane

If an injection $g:B\to\mathbb F_2^4$ sends each plane to a plane, (Z10) applies also to $B$. Set $U_q e_x=(-1)^{q(x)}e_{g(x)}$ and choose $q$ uniformly from all polynomials of degree at most two on the original binary space. Then

$$
K_B\preceq\mathbb E_q(\Lambda^4 U_q)^\dagger K_{\mathbb F_2^4}\Lambda^4 U_q.\tag{Z14}
$$

For a cross term between distinct coordinate quadruples to survive averaging, their symmetric difference must be orthogonal to all polynomials of degree at most two. The minimum-weight argument of [Section 241](proof.md#s241) forces an eight-point affine three-space. On it $g$ preserves four-point additive relations and is therefore an affine injection. Complementarity of planes in this space is preserved in both directions, and the two exterior-ordering signs have positive product. This can also be seen from the fact that the complementary symbols under the increasing order in the source and image are both positive, and the eight-point affine permutation is an even permutation. The latter fact only requires checking the generators of translation, coordinate exchange, and adding one unit to another. All original off-diagonal terms are thus retained, with no additional off-diagonal terms. The diagonal terms may increase further, yielding (Z14). Testing with $\Lambda^4(N^2)$ and applying (Z10) proves this. If the conditions in [Section 247](proof.md#s247) are also satisfied, both bounds hold. Here, only the first boundary is transferred, and no direct positive operator replacement is performed for the quadratic expression $a$.

<a name="s249-03"></a>

### Counterexample · A counterexample to a higher-rank relaxation

When attempting to generalize [Section 244](proof.md#s244) to any sixteen terms, the spectrum can be shifted between the two middle values, and the coefficients of two columns per group of eight points can be studied separately. It is shown that some necessary symbolic conditions are insufficient to prove such comparisons item by item.

The sixteen symbols are divided into three groups $3,6,7$. According to the table below, the number of negative signs in each group is determined. Within each group, positions are randomly selected uniformly, and with a half probability, all signs are reversed.

| The first group | The second group | Third group | Probability multiplied by 160 |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 10 |
| 0 | 1 | 7 | 9 |
| 0 | 5 | 3 | 15 |
| 0 | 6 | 2 | 6 |
| 1 | 3 | 4 | 120 |

This law has mass only at zero, eight or sixteen minus signs. All signs have zero mean and all pair moments vanish. The fourth moments are nonnegative, so (Z8) also holds. Appendix Z5 checks these facts with integers. With $n$ positions and $a$ minus signs, the mean product of the signs on $k$ specified positions is

$\sum_j(-1)^j\binom aj\binom{n-a}{k-j}/\binom nk$.

Let the first set be $0,1,2$, and the second set be $8,\ldots,13$. Take a pair in the first set containing 0, and an ordered pair in the second set. The sum of their fourth moments is $2\cdot6\cdot5/5=12$. The planar count under standard labels is $6+4=10$, since the ordered pairs in the second set with differences of 1 and 2 are 6 and 4 respectively. This excludes a step-by-step proof using only the listed symbol conditions. In this example, no corresponding complex frame is constructed, and no complete spectrum inequality is violated.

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

<a name="s228"></a>

## 228. Pairwise uncorrelated signs from binary characters

<a name="s228-00"></a>

Fix $d=2^n$, and denote the computational basis as $\mathbb F_2^n$. Let $W$ be an arbitrary $d\times r$ isometric frame. For any subset of columns $I$, define

$$
p_I=\sum_{\substack{|A|=|I|\\\oplus_{x\in A}x=0}}|\det W_{A,I}|^2 .
$$

On the quadruples, only the square of the affine plane coordinates are included here. There are no cross terms between different planes.

<a name="s228-01"></a>

### Lemma 27.4

There exist $r$ symbols $\sigma_i\in\{1,-1\}$ in the same probability space, such that each $I$ satisfies the condition.

$$
\mathbb E\prod_{i\in I}\sigma_i=p_I . \tag{Y4}
$$

In particular, the distinct $i,j$ satisfy $\mathbb E\sigma_i\sigma_j=0$. There is no requirement that the mean of each symbol be zero.

<a name="s228-02"></a>

### Proof

Replace $W$ with a $d$-order unitary matrix $U$. Select characters uniformly $\chi_z(x)=(-1)^{z\cdot x}$, and write $D_z=\operatorname{diag}(\chi_z(x))$. Let $T$ be the set of rows where characters take negative values. The condition is stated in $z$. On all $|T|$ elements of the column set $J$, a random sampling is performed with probability $|\det U_{T,J}|^2$, and the zero determinant is taken as 1. Cauchy–Binet gives a probability sum of 1. Let $\sigma_i=(-1)^{\mathbf1_{i\in J}}$. For any set of sequences $I$, using Cauchy–Binet and $\det(I+AB)=\det(I+BA)$, we have

$$
\begin{aligned}
 \mathbb E\left[\prod_{i\in I}\sigma_i\mid z\right]
 &=\det\big(I_{|T|}-2U_{T,I}U_{T,I}^\dagger\big)\\
 &=\det(U_{:,I}^\dagger D_z U_{:,I})\\
 &=\sum_{|A|=|I|}|\det U_{A,I}|^2\,\chi_z\left(\bigoplus_{x\in A}x\right).
 \end{aligned}
$$

The first formula is to multiply each column in $U_{T,:}$ that belongs to $I$ by $-1$, and then multiply by the adjoint of the original matrix. Taking the average of the characters, and subsequently retaining only the columns of the original frame, yields (Y4). Since the XOR of two different labels cannot be zero, the binary moment is zero. $\square$

<a name="s228-03"></a>

### Theorem 27.5 (Reachable constants for any column number)

Fix two columns $x,y$, and take the $m$ column to form the set $S$. Then

$$
\sum_{\{i,j\}\subset S}p_{\{x,y,i,j\}}\le\left\lfloor m/2\right\rfloor .\tag{Y5}
$$

All $0\le m\le d-2$ constants are reachable.

Let $L=\sum_{i<j,\ i,j\in S}\sigma_i\sigma_j=((\sum_{i\in S}\sigma_i)^2-m)/2$. By parity $L\ge-\lfloor m/2\rfloor$, and $\mathbb E L=0$. The probability of event $\sigma_x\sigma_y=-1$ is $1/2$. Therefore

$$
\mathbb E(\sigma_x\sigma_y L)
 =-2\mathbb E\big[\mathbf1_{\{\sigma_x\sigma_y=-1\}} L\big]\le\lfloor m/2\rfloor .
$$

The equality merely requires that $|\sum_{i\in S}\sigma_i|$ attains the minimum value allowed by parity on that event almost surely. Let the difference between two calculation labels be $h\ne0$, and select exactly $\lfloor m/2\rfloor$ complete pairs from the remaining translation pairs $\{u,u+h\}$. When odd, add a single point to compensate, thereby achieving equality. Appendix Y1 provides auxiliary checks for the symbol distribution and parity calculations. $\square$

<a name="s229"></a>

## 229. Supports containing no affine three-space

<a name="s229-00"></a>

The following proves Theorem 27.3. The computational basis can be discussed directly via the Clifford transformation. Let $\Pi_{\rm F}=d^{-2}\sum_P\Lambda^4(P)$, $\Lambda^k$ represent the $k$ exterior power, and $K_B$ be the compression of $(d/4)\Pi_{\rm F}$ on $\Lambda^4\mathbb C^B$. Using the notation from [Sections 134](proof.md#s134) and 217,

$$
Y=\Lambda^4 N,\quad
 a=\operatorname{tr}(K_B Y K_B Y),\qquad b=\operatorname{tr}(K_B Y^2),\qquad
 F(N)+\mathcal D(N)=\mathcal I+96a+72b.\tag{Y6}
$$

Here, $N$ is zero outside $B$. The weight $m_A$ of the quadric set $A$ is a quadratic form of $K_B$ with respect to the corresponding outer product in the frame. According to Sierant's plane formula [R223](references.md#r223), the non-zero cross terms between different wedge coordinates can only arise from different parallel affine planes. The union of such two planes constitutes an affine three-space.

<a name="s229-01"></a>

### Seven-column criterion

If seven columns are selected from the current eight frames and two of them are specified $x,y$, then

$$
p(x,y;S):=\sum_{\{i,j\}\subset S} m_{\{x,y,i,j\}}\le2,\qquad |S|=5,\tag{Y7}
$$

Then $b\le C(t)$. In fact, 21 inequalities are sufficient for the first seven columns after sorting. Expanding $b=\sum_A m_A\prod_{i\in A}t_i$ according to $t_i=(t_i-t_7)+t_7$, the terms with positive powers of $t_7$ use only the triple, pair, singleton and total masses. Their upper bounds are respectively $1,3,7,14$. The standard affine eight-set attains all four bounds simultaneously. The remaining terms use only seven columns: (Y7) plus Sierant Appendix C Proposition 10 [R223](references.md#r223) and the triple marginal bound provide all 126 rows of [Section 131](proof.md#s131), which is proven by a per-coefficient comparison and procedure Q4 in that section.

If $B$ does not contain an affine three-space, then $K_B$ is the diagonal projection of the plane coordinates. In this case, $m_A=p_A$, and thus (Y5) directly yields (Y7). Also, $Y K_B Y\succeq0$, $K_B\preceq I$, so $a\le b\le C(t)$. Substituting into (Y6) gives the first term of Theorem 27.3.

The label set may grow with the ambient space. For instance, take linearly independent $h,e_1,\ldots,e_l$ and put $B=\{e_j,e_j+h:1\le j\le l\}$. In the quotient modulo $h$ the image has no four distinct points with zero XOR. Thus the original set contains no affine three-space. Yet the number of complete translation pairs along $h$ is unbounded. The sufficient condition in [Section 221](proof.md#s221) based only on the number of pairs does not cover this example. For $l\ge5$ there are already more than eight labels.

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

<a name="s231"></a>

## 231. Loss after projection onto the eight-dimensional core

<a name="s231-00"></a>

Take any seven-frame $W=[X,S]$. $X$ represents the two specified columns, and $S$ represents the other five columns. In this section, $X,S$ is also used as the name for the column block. Let

$$
G=W^\dagger P_H W,\qquad
 \sum_{i=0}^2\sum_{j=0}^5 \pi_{ij}u^i v^j
 =\det\big(G+(I-G)\operatorname{diag}(uI_2,vI_5)\big). \tag{Y10}
$$

$\pi_{ij}$ are non-negative numbers with a sum of 1. A direct interpretation is to complement $W$ into a unitary matrix in $\mathbb C^B$, and use determinant sampling from [Section 228](proof.md#s228) for the external row set $B\setminus H$. $i,j$ represent the number of selected columns in the two-column block and the five-column block, respectively. The remaining columns are not scored. By performing the Cauchy–Binet expansion on external rows and then swapping the determinants, we obtain (Y10). Therefore, if $\operatorname{rank}((I-P_H)W)\le2$ holds, the probability of $i+j>2$ is zero, which can also be seen from the degree of the polynomial on the right side.

Denoted as $p_H$, it represents the part in (Y7) obtained using only $K_H$. We prove

$$
p_H\le\sum_{j=0}^5\lfloor(5-j)/2\rfloor\,\pi_{0j}
 =2\pi_{00}+2\pi_{01}+\pi_{02}+\pi_{03}.\tag{Y11}
$$

If $P_H X$ does not satisfy the rank condition, then $p_H=0$. Otherwise, let $G_{XX}=X^\dagger P_H X$ and $L$ be the corresponding fifth-order Schur complements.

$$
L=G_{SS}-G_{SX}G_{XX}^{-1}G_{XS}.
$$

It is the Gram matrix obtained by removing the column $P_H S$ from $P_H X$ and performing an orthogonal projection, which satisfies $0\preceq L\preceq I$. Substituting $u=0$ into (Y10) and taking the block determinant, we obtain

$$
\sum_j\pi_{0j}v^j=\det G_{XX}\ \det\big(L+v(I-L)\big).
$$

Diagonalize $L$ and retain its five eigendirections independently, retaining direction $k$ with probability $\ell_k$. The coefficient $\pi_{0j}$ is $\det G_{XX}$ times the probability of deleting exactly $j$ directions.

Since (Y7) is unitary and invariant under mixing within five columns, $L$ can be diagonalized first. In $H$, $P_H X$ is orthogonalized, and the five remaining orthogonal directions are also normalized. The zero direction is optionally completed orthogonally. $b_{kl}$ represents the four-dimensional weight obtained from the first two columns and the $k,l$ th remaining direction among these seven columns. The outer product volume formula gives

$$
p_H=\det G_{XX}\sum_{k<l}\ell_k\ell_l b_{kl}.
$$

The sum of $b_{kl}$ in any subset of $r$ elements is at most $\lfloor r/2\rfloor$. When $r=2,4$, this is derived from the fact that the associated sum at each point is at most 1. When $r=3$, a five-element set boundary is used. When $r=5$, complete the seven columns to a basis of $H$. The pair marginal of the first two columns is three. Subtracting the triple marginal of one for this pair and the eighth column leaves two. $r=0,1$ is obvious. The expectation of the subsets independently retained is exactly (Y11). $\square$

<a name="s232"></a>

## 232. The cost of two external labels

<a name="s232-00"></a>

Let $R=B\setminus H$. Take the unordered pair $e=\{u,v\}\subset R$. The plane that shares exactly these two external points with it must have the other two points within $H$ to form a pair with direction $u+v$. Thus, these internal point pairs form a matching $\mathcal M_e$, meaning each pair does not intersect with the other. Let $q_e$ represent the total contribution of these plane pairs (Y7). Write

$$
A_e=\det[(WW^\dagger)_{e,e}],\qquad
 B_e=\det[(XX^\dagger)_{e,e}].
$$

Here, the subscript $e,e$ refers to the second-order principal submatrix. The key estimate is

$$
q_e\le A_e+B_e .\tag{Y12}
$$

<a name="s232-01"></a>

### Proof

Write the seven-dimensional parameter space as $E=\mathbb C^7$, with its first two dimensions being $X_0$. If $W^\dagger e_u,W^\dagger e_v$ are linearly dependent, then $q_e=0$. Otherwise, they form a two-dimensional space $T$, and its exterior norm is $\sqrt{A_e}$. Set $L=T^\perp$ with a dimension of 5. Choose the principal basis of $X_0,T$ such that the orthonormal basis of $X_0$ is

$$
x=\sqrt{\alpha}\,f_1+\sqrt{1-\alpha}\,g_1,\qquad
 y=\sqrt{\beta}\,f_2+\sqrt{1-\beta}\,g_2,
$$

Here, $f_1,f_2$ is the orthonormal basis of $T$, $g_1,g_2$ are the orthogonal unit vectors in $L$, and $\alpha,\beta\in[0,1]$. By second-order exterior projection, $B_e=A_e\alpha\beta$.

Let $Z=P_H W|_L$ be a compression mapping from five dimensions to eight dimensions. For each matching pair $j=\{a,b\}$, let $r_j=Z^\dagger e_a\wedge Z^\dagger e_b\in\Lambda^2 L$, and set $G=\sum_{j\in\mathcal M_e}r_jr_j^\dagger$.

$$
0\preceq G\preceq I,\qquad
 \operatorname{tr}G\le2,\qquad
 \sum_j\|a_g r_j\|^2\le1\quad(\|g\|=1,\ g\in L). \tag{Y13}
$$

The first transformation pulls the matching pair projection back along $\Lambda^2 Z$. The second transformation replaces all five singular values of $Z$ with 1, since the square of each second-order wedge coordinate is multiplied by the square of two singular values in the singular basis, thus the trace remains non-decreasing. For the resulting isometric mapping, by sampling five internal labels based on the modulus of the fifth-order subform, the probability that a pair is selected simultaneously is exactly its second-order leading minor. This probability formula is obtained from the Cauchy–Binet expansion in [Section 228](proof.md#s228). It can also be expressed as the second derivative of the probability generating function of the row variable, with the result set to one. A maximum of two matching pairs can be included in each of the five labels. In the third equation, $a_g r_j$ is the action of $Z^\dagger$ on a vector supported by $a,b$, and the square of the norm of this vector is $|(Zg)_a|^2+|(Zg)_b|^2$. This is proven using the non-intersection of each pair.

Pulling the product outside a plane back along $W$ equals $\sqrt{A_e}\, f_1\wedge f_2\wedge r_j$ multiplied by a phase. Take the four-dimensional column projection containing $X_0$. The squared norm is the squared norm after sequential internal contraction along $x,y$. Expand the principal basis. Contracting twice against $T$, once against each or twice against $L$ leaves different numbers of $T$ factors. The two middle terms leave orthogonal $f_1,f_2$, respectively. Therefore

$$
\begin{aligned}
 q_e/A_e
 &=\alpha\beta\operatorname{tr}G
 +(1-\alpha)\beta\sum_j\|a_{g_1}r_j\|^2
 +\alpha(1-\beta)\sum_j\|a_{g_2}r_j\|^2\\
 &\quad +(1-\alpha)(1-\beta)
      \langle g_1\wedge g_2,G(g_1\wedge g_2)\rangle\\
 &\le 2\alpha\beta+(1-\alpha)\beta+\alpha(1-\beta)
       +(1-\alpha)(1-\beta)=1+\alpha\beta .
 \end{aligned}
$$

This proves (Y12), including the endpoint of the principal degradation. $\square$

<a name="s232-02"></a>

### Summation

$H$ A 4-tuple with only one external point cannot be planar. If the rank of the seven external projections is at most 2, then the 4th-order minor containing at least three external points is zero. In this case, using (Y10) yields

$$
\sum_{e\subset R,\ |e|=2} A_e=\mathbb E\binom{i+j}2
   =\pi_{02}+\pi_{11}+\pi_{20},\qquad
 \sum_{e\subset R,\ |e|=2} B_e=\mathbb E\binom i2=\pi_{20}.
$$

The first formula’s first step also involves taking $u=v$, differentiating it twice with respect to (Y10), then dividing by 2, and applying Cauchy–Binet. For the second formula, use $v=1$. Therefore

$$
p(x,y;S)\le 2\pi_{00}+2\pi_{01}+2\pi_{02}+\pi_{11}+2\pi_{20}\le2 .
$$

The external rank of each seven-frame frame is at most the external rank of eight frames. Therefore, (Y7) holds, $b\le C(t)$. From (Y6) and (Y9), (Y3) follows, and Theorem 27.2 is thus established. The ten labels here can be located in a register much larger than four qubits. $\square$

<a name="s233"></a>

## 233. Restricting attention to labels on planes

<a name="s233-00"></a>

Several extensions are presented that do not require calculating the external rank of eight frames. Assume that there is exactly one affine three-space $H$.

<a name="s233-01"></a>

### Remove the labels that do not participate in any plane

Let $B_0$ be the union of all planes in $B$. If $|B_0|\le10$, then (Y3) holds. In fact, $K_B$ is supported only on $\Lambda^4\mathbb C^{B_0}$. After projecting the sevenframe onto these coordinates, only a compression map $Z$ may be obtained. Through singular value decomposition, each singular value $s_j$ is independently replaced by a random positive or negative sign with mean $s_j$, yielding an equivariant map $Z_\omega$. Due to $|B_0|\ge8$, all seven singular directions can be fully covered. Each singular value appears at most once in each wedge coordinate, hence $\mathbb E\Lambda^4Z_\omega=\Lambda^4 Z$. Using the convexity of the squared norm for the specified column of $K_{B_0}^{1/2}\Lambda^4 Z$, the left endpoint of (Y7) is at most the average in the random isometric case. [Section 232](proof.md#s232) has controlled the average; (Y9) is still calculated using the original eight-frame method.

<a name="s233-02"></a>

### There is only one external plane

If $\mathcal L$ consists of a single plane $A$, and $A$ has at least three points outside $H$, then any three of these points form $J$. The contribution of this plane to (Y7) is at most

$$
\det[(WW^\dagger)_{A,A}]\le\det[(WW^\dagger)_{J,J}]
 \le\Pr\{i+j\ge3\}.
$$

The first step is to ignore the constraint that the four-element column set contains two specified columns. The second step is the monotonicity of the inclusion probability for orthogonal projection. The last step involves sampling seven labels using the seventh-order submatrix of $W$, and if all $J$ are selected, at least three must be outside $H$. The generating formula for the external points in this sampling is $\det(G+v(I-G))$, which is identical to $u=v$ in (Y10). Adding to (Y11) results in at most 2, so (Y3) remains.

<a name="s233-03"></a>

### The range of the eleven-point set

If $B$ contains eleven points and includes $H$, the distribution of the remaining three points is discussed based on the quotient space modulo $H$. Three distinct cosets cannot produce a plane containing two external points. At most one plane can contain three external points. If exactly two cosets are present, a single point does not participate in any plane and can be removed. Therefore, the above method reduces the cases requiring additional study among the eleven points to the scenario where all three points belong to the same external coset and the external projection has full rank three. If the eleven-point set does not contain $H$, [Section 229](proof.md#s229) has been handled. No claim is made here that this remaining configuration will improve the optimal value.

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

<a name="s230"></a>

## 230. A determinant correction for one affine three-space

<a name="s230-00"></a>

Let $B$ be a single affine three-space $H$. The unit operator $I_H$ for $K_H$ and $\Lambda^4\mathbb C^H$ is zeroed out in other coordinates. Let $\mathcal L$ denote the set of planes in $B$ that are not fully contained in $H$, and $e_A$ denotes the ordered unit wedge. The plane formula gives

$$
K_B=K_H+\sum_{A\in\mathcal L} e_A e_A^\dagger,\qquad
 K_B-I\preceq K_H-I_H .\tag{Y8}
$$

In fact, the union of any pair of parallel planes must equal $H$. $K_H$, after affine labeling, is the same operator as a three-qubit operator.

<a name="s230-01"></a>

### Proposition

Let $N_H=P_H N P_H|_{\mathbb C^H}$. The size of $B\setminus H$ is not restricted. There is

$$
a-b\le14\det N_H=14D\gamma.\tag{Y9}
$$

The second variant of $Y K_BY$ test (Y8) yields

$$
a-b\le\operatorname{tr}[(K_H-I_H)Y K_H Y]
        +\sum_{A\in\mathcal L}\langle Y e_A,(K_H-I_H)Y e_A\rangle .
$$

Each vector in the sum, after being multiplied by $H$, becomes a wedge of four vectors, and may be zero. Therefore, each summand is non-positive. The reason is that the ternary boundary condition holds for any orthonormal frame, so $K_H$ yields a quadratic form on unit-decomposable quadforms of at most 1. This argument only requires handling $e_A$ individually. It does not require that different images remain orthogonal.

The first term can compress $Y$ at both positions to $H$, and the resulting compression is exactly $\Lambda^4 N_H$. [Section 222](proof.md#s222) provides an upper bound $14\det N_H$ for the full-dimensional comparison of three qubits. This comparison applies homogeneity to any non-negative scale, and continuity is used for singular matrices. Finally, considering $Z_H=P_H V$ as an eight-order square matrix, then $\det N_H=|\det Z_H|^2D=D\gamma$. $\square$

To obtain (Y3), only $b\le C(t)$ needs to be proved. In the next section, we will examine separately how many directions enter the space beyond $H$ for each of the seven columns in (Y7).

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